"""Reproduce the BLDC-LSEC run statistics and paper figures. No hardware access."""
import argparse
import csv
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, strict=True))

def write(path, data):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)

def read_signals(path, record):
    meta = json.loads((path / 'run.json').read_text(encoding='utf-8-sig'))
    f, m = rows(path / 'f280.csv'), rows(path / 'msp.csv')
    pi = rows(path / 'pi.csv') if (path / 'pi.csv').exists() else []
    if meta['run_id'] != record['run_id'] or meta['status'] != 'recorded':
        raise ValueError(f'Run identity or completion mismatch in {path}')
    if bool(pi) != (meta['command_kind'] == 'speed_rpm') or (pi and len(pi) != len(m)):
        raise ValueError(f'Incomplete PI join in {path}')
    for stream in (m, f, pi):
        if any(x['run_id'] != meta['run_id'] or int(x['sample_index']) != i for i,x in enumerate(stream)):
            raise ValueError(f'Run or sample index mismatch in {path}')
    for x in f:
        tag, ms, rpm, count, pos = x['raw'].split(',')
        if tag != 'ENC1' or list(map(int,(ms,rpm,count,pos))) != [int(x[k]) for k in ('ms','encoder_rpm','encoder_count_unwrapped','encoder_raw_position')]:
            raise ValueError(f'Encoder frame mismatch in {path}')
    return meta, m, f, pi

def average_at(f, a, b):
    v=[int(x['encoder_rpm']) for x in f if a <= float(x['host_elapsed_s']) < b]
    if not v: raise ValueError(f'No encoder data in [{a}, {b})')
    return st.mean(v)

def capture_metrics(path, record):
    meta, m, f, pi = read_signals(path, record)
    middle=[i for i,x in enumerate(m) if 55 <= int(x['timestamp_us'])/1e6 < 95]
    speed=[int(x['encoder_rpm']) for x in f if 55 <= float(x['host_elapsed_s']) < 95]
    cmd=meta['command_value']
    fault4=any(int(x['fault'])==4 for x in m)
    if pi and (fault4 != (record['outcome']=='Stall and restart') or any(int(x['target_rpm'])!=cmd for x in pi if int(x['control_mode'])==1)):
        raise ValueError(f'PI outcome or target differs from index in {path}')
    return dict(run_id=record['run_id'],campaign=record['campaign'],nominal_vdc_V=meta['nominal_vdc_V'],command=cmd,load=meta['load_condition'].split('_')[-1],outcome=record['outcome'],msp_rows=len(m),f280_rows=len(f),pi_rows=len(pi),encoder_baseline_rpm=round(average_at(f,25,38),3),encoder_middle_rpm=round(st.mean(speed),3),encoder_recovery_rpm=round(average_at(f,105,119),3),feedback_middle_rpm=st.median(int(pi[i]['filtered_rpm'] if pi else m[i]['rpm']) for i in middle),duty_middle_counts=st.median(int(m[i]['duty']) for i in middle),encoder_target_mae_rpm=round(st.mean(abs(v-cmd) for v in speed),3) if pi else '',fault4=int(fault4),dropped_frames=int(m[-1]['dropped_sample_counter']))

def summarize(index, folders, output):
    output.mkdir(parents=True, exist_ok=True)
    metrics=[capture_metrics(folders[r['run_id']],r) for r in index]
    write(output/'run_metrics.csv',metrics)
    groups=defaultdict(list)
    for r in metrics:
        if r['campaign']=='PI_Controller': groups[(r['command'],r['load'])].append(r)
    summary=[]
    for (rpm,load),g in sorted(groups.items(),key=lambda i:(i[0][0],0 if i[0][1]=='off' else float(i[0][1][:-1]))):
        ok=[r for r in g if not r['fault4']]
        summary.append(dict(target_rpm=rpm,load=load,runs=len(g),uninterrupted=len(ok),stall_restart=len(g)-len(ok),encoder_mean_uninterrupted_rpm=round(st.mean(r['encoder_middle_rpm'] for r in ok),2) if ok else '',feedback_median_uninterrupted_rpm=st.median(r['feedback_middle_rpm'] for r in ok) if ok else ''))
    write(output/'pi_conditions.csv',summary)
    return metrics

def figures(index, folders, output, metrics):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    blue,orange='#005875','#A3451C'
    fig, axes=plt.subplots(2,1,figsize=(7,3.9),sharex=True,layout='constrained')
    for ax,rep in zip(axes,['Run01','Run03']):
        r=next(x for x in index if 'PI500RPM_CC0p275A' in x['condition'] and x['repeat']==rep)
        meta,m,f,pi=read_signals(folders[r['run_id']],r)
        t=[int(x['timestamp_us'])/1e6 for x in m]
        ax.axvspan(40,100,color='#E9E9E3',zorder=0)
        ax.plot([float(x['host_elapsed_s']) for x in f],[int(x['encoder_rpm']) for x in f],color=blue,lw=.9,label='Encoder')
        ax.plot(t,[int(x['filtered_rpm']) if int(x['speed_valid']) else float('nan') for x in pi],color=orange,lw=.85,label='Valid PI feedback')
        ax.axhline(meta['command_value'],ls='--',lw=.8,color='black',label='Command')
        ax.set_title(rep.replace('Run','Run ')+'  |  '+r['outcome'],loc='left',fontsize=10)
        ax.set_ylabel('Speed (rpm)');ax.set_xlim(0,120);ax.grid(axis='y',alpha=.2)
    axes[0].legend(loc='lower right',ncol=3,fontsize=8,frameon=True);axes[-1].set_xlabel('Elapsed host time (s)')
    fig.savefig(output/'pi_traces.pdf');plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(7,2.85),layout='constrained',gridspec_kw={'width_ratios':[1,1.18]})
    for v,marker,c in [(17,'o',blue),(48,'s',orange)]:
        g=[r for r in metrics if r['campaign']=='No_Load' and r['nominal_vdc_V']==v]
        axes[0].scatter([r['command'] for r in g],[r['encoder_middle_rpm'] for r in g],s=16,marker=marker,color=c,label=f'{v} V')
    axes[0].set(xlabel='GUI duty command (%)',ylabel='Encoder speed (rpm)',title='Uncoupled shaft');axes[0].legend(frameon=False)
    g=[r for r in metrics if r['campaign']=='At_Load']
    cmds=range(18,26);loads=['off','0.050A','0.100A','0.150A','0.200A','0.250A','0.275A','0.300A']
    for i,ld in enumerate(loads):
        for j,cmd in enumerate(cmds):
            n=sum(r['command']==cmd and r['load']==ld for r in g)
            if n:axes[1].text(j,i,str(n),va='center',ha='center',color=blue,fontweight='bold')
    axes[1].set_xticks(range(8),cmds);axes[1].set_yticks(range(8),['OFF']+[x[:-1] for x in loads[1:]])
    axes[1].set(xlim=(-.5,7.5),ylim=(7.5,-.5),xlabel='GUI duty command (%)',ylabel='DL24 setting (A)',title='Coupled fixed duty | run counts')
    fig.savefig(output/'coverage.pdf');plt.close(fig)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dataset',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--figures',action='store_true')
    args=parser.parse_args()
    index=rows(args.dataset/'run_index.csv')
    folders={r['run_id']:args.dataset/r['relative_directory'] for r in index}
    metrics=summarize(index,folders,args.output)
    if args.figures:figures(index,folders,args.output,metrics)
    print(f'Summarized {len(metrics)} runs.')
if __name__=='__main__':
    main()
