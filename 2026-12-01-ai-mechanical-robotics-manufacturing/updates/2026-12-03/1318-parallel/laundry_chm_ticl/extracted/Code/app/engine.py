"""Durable local jobs. The browser polls state; scientific jobs run in one worker."""
from __future__ import annotations
from collections import deque
import datetime as dt
import hashlib
import importlib
import json
import os
from pathlib import Path
import shutil
import sys
import threading
import time
import traceback

from .common import VERSION, StageError, StopRequested, atomic_json, json_safe, load_json, run_process, safe_path, utc_now

DESCRIPTORS = [
 ('environment','准备便携科学计算环境',0),
 ('prep_inventory','574项下载盘点与文件质控',1),
 ('prep_spatial','空间数据清理与栅格索引',1),
 ('prep_samples','住宅样区、候选微空间与需求索引',1),
 ('prep_weather','十年逐时气象融合与连续天气窗口',1),
 ('prep_observations','地面观测质控与独立气象验证',1),
 ('prep_costs','工程成本与材料来源整理',1),
 ('materials','织物称重、物性标定与独立验证',1),
 ('physics_geometry','建筑遮挡与局部环境响应',2),
 ('physics_initial','E1–E2：初始物理实验与性能基线',2),
 ('physics_detailed','详细流场、网格与时间步验证',2),
 ('model_active','主动采样与物理训练集扩充',2),
 ('model_train','E3：三类AI模型与空间时间验证',2),
 ('model_explain','E4：特征贡献与阈值',2),
 ('model_mechanisms','E5：配对物理干预与交互机制',2),
 ('model_spatial','E6：多尺度与城市空间异质性',2),
 ('model_robustness','E7：数据源、尺度和参数敏感性',2),
 ('optimize_designs','E8：26示范住区鲁棒设计优化',2),
 ('verify_optimized','E9：优选方案物理复算与服务验证',2),
 ('research_report','汇总研究结果与14幅Figure数据索引',2),
]


def _step_completion(steps):
    """Equal-weight completion of the supplied research steps."""
    total = len(steps)
    done = sum(step['status'] == 'done' for step in steps)
    reported = sum(step.get('progress') or 0 for step in steps if step['status'] in ('running', 'error'))
    percent = round((done * 100 + reported) / total, 1) if total else 0.0
    if done < total:
        percent = min(percent, 99.9)
    return {'done': done, 'total': total, 'percent': percent}


class Context:
    def __init__(self, engine, step_id):
        self.engine = engine; self.step_id = step_id
        self.root = engine.root; self.out = engine.out; self.package = engine.package
        self.config = engine.config
        self._last_disk = 0
    def update(self, progress=None, message='', **extra):
        self.checkpoint()
        with self.engine.lock:
            item = self.engine.state['steps'][self.step_id]
            item['progress'] = None if progress is None else max(0.0,min(100.0,float(progress)))
            if message: item['message'] = str(message)
            item.update(json_safe(extra)); item['updated_utc'] = utc_now()
            self.engine._changed = True
        self.engine.save_throttled()
    def checkpoint(self):
        if self.engine.stop_event.is_set(): raise StopRequested('任务已停止，已完成批次保留。')
        while self.engine.pause_event.is_set():
            self.engine.paused_at_checkpoint = True
            if self.engine.stop_event.wait(.2): raise StopRequested('任务已停止，已完成批次保留。')
        self.engine.paused_at_checkpoint = False
        if time.monotonic()-self._last_disk>20:
            self._last_disk=time.monotonic()
            free=shutil.disk_usage(self.root).free
            if free < self.config.get('minimum_free_GB',5)*1e9:
                raise StageError('G盘剩余空间少于配置保留量，请释放空间后继续。')
            self.engine.check_project_size()
    def log(self, message):
        self.engine.log(message, self.step_id)
    def artifact(self, path):
        path=Path(path).resolve()
        if self.out not in path.parents and path != self.out:
            raise StageError('结果文件须保存在本项目研究输出目录。')
        with self.engine.lock:
            rel=str(path.relative_to(self.out)).replace('\\','/')
            if rel not in self.engine.state['artifacts']:
                self.engine.state['artifacts'].append(rel)
                self.engine._changed=True
    def run_process(self, args, **kwargs):
        return run_process(self,args,**kwargs)


class Engine:
    def __init__(self, root, package):
        self.root=Path(root).resolve(); self.package=Path(package).resolve()
        self.config=load_json(self.package/'config.json')
        override=self.root/'research_config.json'
        if override.exists():
            self.config=_merge(self.config,load_json(override))
        self.out=self.root/self.config.get('output_folder','01_research')
        self.root.mkdir(parents=True,exist_ok=True)
        self.out.mkdir(parents=True,exist_ok=True)
        self.lock=threading.RLock(); self.pause_event=threading.Event(); self.stop_event=threading.Event()
        self.worker=None; self.paused_at_checkpoint=False; self._changed=False; self._saved_at=0.; self._disk_at=0.
        self._project_bytes=None; self.logs=deque(maxlen=160)
        self.state_file=self.out/'reports/pipeline_state.json'
        self.state=load_json(self.state_file, {})
        config_hash=hashlib.sha256(json.dumps(self.config,sort_keys=True).encode()).hexdigest()
        scientific_modules=['spatialPrepare','sampleCities','weatherPrepare','materials','physics','physicsKernel','flow','analysisModels','activeFeatures','optimization','costs','e9CpuPressure','e9Stencil','cudss','e9DirectionPool','verificationCheckpoints','gpuVolume','e9Momentum','verificationReplay','e9Trajectories']
        code_hash=hashlib.sha256(b''.join((self.package/'app'/f'{name}.py').read_bytes() for name in scientific_modules) + (self.package/"app/momentum.cu").read_bytes()).hexdigest()
        changed_code=self.state.get('code_hash') and self.state['code_hash']!=code_hash
        if self.state.get('config_hash') and (self.state['config_hash']!=config_hash or changed_code):
            # Retain all old outputs together when configuration changes; never mix runs.
            archive=self.root/'01_research_history'/dt.datetime.now(dt.timezone.utc).strftime('%Y%m%d_%H%M%S')
            archive.parent.mkdir(parents=True,exist_ok=True)
            self.out.rename(archive);self.out.mkdir(parents=True);self.state={}
        self.state.setdefault('steps',{})
        self.state.setdefault('artifacts',[])
        self.state.update(version=VERSION,root=str(self.root),out=str(self.out),config_hash=config_hash,code_hash=code_hash,status='idle',current=None)
        for step_id,title,phase in DESCRIPTORS:
            self.state['steps'].setdefault(step_id,dict(id=step_id,title=title,phase=phase,status='pending',progress=0,message='等待开始'))
            step=self.state['steps'][step_id]
            if step['status'] in ('running','paused','stopping'):
                step.update(status='pending',message='将从已保存批次继续')
        (self.out/'logs').mkdir(parents=True,exist_ok=True)
        atomic_json(self.out/'reports/effective_config.json',self.config)
        self.handlers={}
        self.save(force=True)

    def check_project_size(self):
        if time.monotonic()-self._disk_at<45:return
        self._disk_at=time.monotonic()
        total=0
        pending=[self.root]
        while pending:
            directory=pending.pop()
            try:
                with os.scandir(directory) as entries:
                    for entry in entries:
                        try:
                            if entry.is_dir():
                                if not entry.is_symlink():
                                    pending.append(entry.path)
                            else:
                                total+=entry.stat().st_size
                        except OSError:
                            continue
            except OSError:
                continue
        self._project_bytes=total
        self._disk_at=time.monotonic()
        if total>self.config.get('storage_limit_GB',200)*1e9:
            raise StageError('项目占用已达到200GB配置上限，当前批次已暂停写入；请查看存储统计后再继续。')

    def log(self,message,step='system'):
        entry=dict(time=utc_now(),step=step,message=str(message)[-2400:])
        with self.lock:self.logs.append(entry)
        with (self.out/'logs/pipeline.log').open('a',encoding='utf-8') as f:
            f.write(f"{entry['time']} [{step}] {entry['message']}\n")

    def save_throttled(self):
        if time.monotonic()-self._saved_at>1:self.save()
    def save(self,force=False):
        with self.lock:
            if not self._changed and not force:return
            self.state['saved_utc']=utc_now()
            atomic_json(self.state_file,self.state);self._saved_at=time.monotonic();self._changed=False
    def snapshot(self, dashboard=False, artifacts_after=None):
        with self.lock:
            state = self.state
            if dashboard:
                state = {k: v for k, v in state.items() if k != 'artifacts'}
            copy=json.loads(json.dumps(json_safe(state),ensure_ascii=False))
            if dashboard:
                paths = self.state['artifacts']
                copy['artifact_count'] = len(paths)
                if artifacts_after is not None:
                    start = artifacts_after if 0 <= artifacts_after <= len(paths) else 0
                    copy['artifact_offset'] = start
                    copy['artifacts'] = paths[start:]
            copy['logs']=list(self.logs)[-25:]
            copy['steps']=[copy['steps'][i] for i,_,_ in DESCRIPTORS if i in copy['steps']]
            steps = copy['steps']
            copy['completion'] = {
                'overall': _step_completion(steps),
                'preparation': _step_completion([s for s in steps if s['phase'] <= 1]),
                'experiments': _step_completion([s for s in steps if s['phase'] == 2]),
            }
            copy['paused_at_checkpoint']=self.paused_at_checkpoint
            copy['project_bytes']=self._project_bytes
            copy['free_bytes']=shutil.disk_usage(self.root).free
            copy['running']=bool(self.worker and self.worker.is_alive())
            copy['poll_ms']=1000 if dashboard else 100
            return copy

    def start(self,mode='all'):
        if mode not in ('all','clean','experiments'):raise StageError('未知运行模式。')
        with self.lock:
            if self.worker and self.worker.is_alive():
                self.pause_event.clear();self.state['status']='running';return
            self.stop_event.clear();self.pause_event.clear();self.state.update(status='running',mode=mode,error=None)
            self.worker=threading.Thread(target=self._work,args=(mode,),daemon=True,name='research-pipeline')
            self.worker.start()
    def pause(self):
        self.pause_event.set()
        with self.lock:self.state['status']='pausing';self._changed=True
        self.save(force=True)
    def resume(self):
        if self.worker and self.worker.is_alive():
            self.pause_event.clear()
            with self.lock:self.state['status']='running'
        else:self.start(self.state.get('mode','all'))
    def stop(self):
        self.stop_event.set();self.pause_event.clear()
        with self.lock:self.state['status']='stopping'

    def _register(self):
        modules=['inventory','preprocess','costs','physics','analysisModels','optimization','reporting']
        self.handlers={}
        for name in modules:
            module=importlib.import_module('app.'+name)
            for step in module.register_steps():
                self.handlers[step['id']]=step
        missing=set(i for i,_,_ in DESCRIPTORS)-set(self.handlers)-{'environment'}
        if missing:raise StageError('程序包步骤未完整安装：'+', '.join(sorted(missing)))

    def _environment(self,ctx):
        marker=self.package/'runtime/environment_ready.json'
        req=self.package/'requirements.lock.txt'
        digest=hashlib.sha256(req.read_bytes()).hexdigest()
        if load_json(marker).get('requirements_sha256')==digest:
            try:
                self._verify_imports();ctx.update(100,'便携计算环境已就绪');return
            except Exception as exc:ctx.log('自动修复运行环境：'+str(exc))
        ctx.update(None,'安装科学计算组件（所有缓存保存在G盘）')
        wheels=self.package/'vendor/wheels'
        # pythonw.exe must not launch pip without a standard output stream.
        exe=Path(sys.executable)
        python=exe.with_name('python.exe') if os.name=='nt' else exe
        target=exe.parent/'Lib/site-packages' if os.name=='nt' else self.package/'runtime/site-packages'
        target.mkdir(parents=True,exist_ok=True)
        args=[python,'-X','utf8',self.package/'vendor/pip.pyz','install','--disable-pip-version-check','--no-warn-script-location',
              '--only-binary=:all:','--target',target,'--upgrade','--find-links',wheels,'-r',req]
        if (self.package/'vendor/wheelhouse_complete.json').exists():args.insert(5,'--no-index')
        else:args+=['--extra-index-url','https://download.pytorch.org/whl/cpu']
        run_process(ctx,args,env={'PIP_CACHE_DIR':str(self.package/'cache/pip'),'TEMP':str(self.package/'temp'),'TMP':str(self.package/'temp')})
        if str(target) not in sys.path:sys.path.insert(0,str(target))
        importlib.invalidate_caches();self._verify_imports()
        atomic_json(marker,dict(requirements_sha256=digest,created_utc=utc_now()))
        ctx.update(100,'科学计算环境安装完成')

    def _verify_imports(self):
        for name in ('numpy','pandas','pyarrow','scipy','sklearn','numba','geopandas','pyogrio','rasterio','shapely','osmium',
                     'xarray','netCDF4','h5netcdf','cfgrib','pyamg','pypdf','openpyxl','lightgbm','xgboost','shap','pygam','mgwr','tabicl','torch'):
            importlib.import_module(name)

    def _valid_completed(self,step):
        state=self.state['steps'][step['id']]
        return state.get('status')=='done' and all((self.out/p).exists() and ((self.out/p).is_dir() or (self.out/p).stat().st_size>0) for p in step.get('outputs',[]))

    def _run_one(self,step):
        step_id=step['id'];ctx=Context(self,step_id)
        with self.lock:
            self.state['current']=step_id
            item=self.state['steps'][step_id]
            item.pop('error',None)
            item.update(status='running',started_utc=utc_now(),progress=0,message='开始处理')
            self._changed=True
        self.save(force=True);ctx.checkpoint();self.log('开始：'+step['title'],step_id)
        step['handler'](ctx)
        missing=[p for p in step.get('outputs',[]) if not (self.out/p).exists()]
        if missing:raise StageError('步骤未生成所需结果：'+', '.join(missing))
        with self.lock:
            self.state['steps'][step_id].update(status='done',progress=100,finished_utc=utc_now())
            self._changed=True
        self.log('完成：'+step['title'],step_id);self.save(force=True)

    def _work(self,mode):
        try:
            self._run_one(dict(id='environment',title='准备便携科学计算环境',handler=self._environment))
            self._register()
            wanted=[i for i,_,phase in DESCRIPTORS if i!='environment' and (mode!='clean' or phase<=1)]
            # experiments automatically fills any missing stage-one prerequisites.
            pending=set(wanted)
            while pending:
                progressed=False
                for step_id,_,_ in DESCRIPTORS:
                    if step_id not in pending:continue
                    step=self.handlers[step_id]
                    if any(self.state['steps'].get(d,{}).get('status')!='done' for d in step.get('depends',[])):continue
                    if not self._valid_completed(step):self._run_one(step)
                    pending.remove(step_id);progressed=True
                if not progressed:raise StageError('前置步骤未完成：'+', '.join(sorted(pending)))
            with self.lock:self.state.update(status='complete',current=None,finished_utc=utc_now())
            self.log('选定研究流程全部完成。')
        except StopRequested as exc:
            with self.lock:
                current=self.state.get('current')
                if current:self.state['steps'][current].update(status='pending',message=str(exc))
                self.state.update(status='stopped',current=None)
            self.log(str(exc))
        except Exception as exc:
            error=str(exc) or type(exc).__name__
            with self.lock:
                current=self.state.get('current')
                if current:self.state['steps'][current].update(status='error',message=error,error=error)
                self.state.update(status='error',error=error)
            self.log(traceback.format_exc(),current or 'system')
            (self.out/'logs/last_error.txt').write_text(traceback.format_exc(),encoding='utf-8')
        finally:self.save(force=True)


def _merge(a,b):
    result=dict(a)
    for k,v in b.items():result[k]=_merge(result[k],v) if isinstance(v,dict) and isinstance(result.get(k),dict) else v
    return result
