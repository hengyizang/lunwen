"""One-second Windows hardware samples shared by all dashboard requests."""
from __future__ import annotations

import ctypes as c
import os
import re
import threading
import time

from .computePolicy import cpu_threads


class Utilization(c.Structure):
    _fields_ = [('gpu', c.c_uint), ('memory', c.c_uint)]


class Memory(c.Structure):
    _fields_ = [('total', c.c_ulonglong), ('free', c.c_ulonglong), ('used', c.c_ulonglong)]


class CounterValue(c.Structure):
    _fields_ = [('status', c.c_uint32), ('value', c.c_double)]


class CounterItem(c.Structure):
    _fields_ = [('name', c.c_wchar_p), ('counter', CounterValue)]


class Nvidia:
    def __init__(self):
        self.lib = c.WinDLL('nvml.dll')
        self.device = c.c_void_p()
        if self.lib.nvmlInit_v2() or self.lib.nvmlDeviceGetHandleByIndex_v2(0, c.byref(self.device)):
            raise OSError('NVIDIA telemetry unavailable')
        name = c.create_string_buffer(96)
        self.lib.nvmlDeviceGetName(self.device, name, len(name))
        self.name = name.value.decode(errors='replace')

    def sample(self):
        util, mem = Utilization(), Memory()
        values = {'gpu_name': self.name}
        if not self.lib.nvmlDeviceGetUtilizationRates(self.device, c.byref(util)):
            values['gpu_percent'] = util.gpu
        if not self.lib.nvmlDeviceGetMemoryInfo(self.device, c.byref(mem)):
            values.update(gpu_memory_used_mb=mem.used//2**20, gpu_memory_total_mb=mem.total//2**20)
        return values


class ProcessGpu:
    """Report the busiest WDDM engine on the CUDA adapter for this process tree."""
    def __init__(self):
        driver = c.WinDLL('nvcuda.dll')
        luid, mask = c.create_string_buffer(8), c.c_uint()
        if driver.cuInit(0) or driver.cuDeviceGetLuid(luid, c.byref(mask), 0):
            raise OSError('CUDA adapter identifier unavailable')
        high = int.from_bytes(luid.raw[4:], 'little')
        low = int.from_bytes(luid.raw[:4], 'little')
        self.adapter = f'_luid_0x{high:08x}_0x{low:08x}_'
        self.lib = c.WinDLL('pdh.dll')
        self.query, self.counter = c.c_void_p(), c.c_void_p()
        if self.lib.PdhOpenQueryW(None, 0, c.byref(self.query)):
            raise OSError('GPU performance counters unavailable')
        path = r'\GPU Engine(*)\Utilization Percentage'
        if self.lib.PdhAddEnglishCounterW(self.query, path, 0, c.byref(self.counter)):
            self.lib.PdhCloseQuery(self.query)
            raise OSError('GPU engine counters unavailable')
        self.lib.PdhCollectQueryData(self.query)

    def percent(self, pids):
        if self.lib.PdhCollectQueryData(self.query):
            return None
        size, count = c.c_uint32(), c.c_uint32()
        read = self.lib.PdhGetFormattedCounterArrayW
        read(self.counter, 0x200, c.byref(size), c.byref(count), None)
        if not size.value:
            return None
        buf = c.create_string_buffer(size.value)
        if read(self.counter, 0x200, c.byref(size), c.byref(count), buf):
            return None
        engines = {}
        observed = False
        items = c.cast(buf, c.POINTER(CounterItem))
        for i in range(count.value):
            item = items[i]
            name = (item.name or '').lower()
            if self.adapter not in name or item.counter.status not in (0, 1):
                continue
            observed = True
            match = re.match(r'pid_(\d+)_.*?_phys_(\d+)_eng_(\d+)_', name)
            if match and int(match[1]) in pids:
                key = (match[2], match[3])
                engines[key] = engines.get(key, 0.) + item.counter.value
        return round(min(100., max(engines.values(), default=0.)), 1) if observed else None


def _system_ticks():
    idle, kernel, user = (c.c_ulonglong() for _ in range(3))
    if not c.windll.kernel32.GetSystemTimes(c.byref(idle), c.byref(kernel), c.byref(user)):
        raise OSError('GetSystemTimes failed')
    return idle.value, kernel.value + user.value


class ResourceMonitor:
    def __init__(self):
        self.defaults = dict(cpu_percent=None, gpu_percent=None, gpu_name=None,
                             process_cpu_percent=None, process_gpu_percent=None,
                             gpu_memory_used_mb=None, gpu_memory_total_mb=None,
                             cpu_threads=os.cpu_count() or 1, cpu_budget_threads=cpu_threads(),
                             target_percent=90, sampled_at=None)
        self.latest = self.defaults.copy()
        self.stop = threading.Event()

    def run(self):
        gpu = engines = None
        try:
            gpu = Nvidia()
            engines = ProcessGpu()
        except (OSError, AttributeError):
            pass
        previous_ticks = previous_time = None
        previous_process = {}
        try:
            while not self.stop.is_set():
                values = self.defaults.copy()
                now = time.monotonic()
                try:
                    idle, total = _system_ticks()
                    if previous_ticks and total > previous_ticks[1]:
                        usage = 100*(1-(idle-previous_ticks[0])/(total-previous_ticks[1]))
                        values['cpu_percent'] = round(max(0., min(100., usage)), 1)
                    previous_ticks = idle, total
                    if gpu:
                        values.update(gpu.sample())
                except (OSError, AttributeError):
                    pass
                try:
                    import psutil
                    root = psutil.Process()
                    times = {}
                    for process in [root, *root.children(recursive=True)]:
                        try:
                            cpu = process.cpu_times()
                            times[(process.pid, process.create_time())] = cpu.user + cpu.system
                        except (psutil.NoSuchProcess, psutil.AccessDenied):
                            continue
                    if previous_process and previous_time is not None:
                        used = sum(max(0., val-previous_process.get(key, val)) for key, val in times.items())
                        values['process_cpu_percent'] = round(min(100., used*100/((now-previous_time)*values['cpu_threads'])), 1)
                    if engines:
                        values['process_gpu_percent'] = engines.percent({pid for pid, _ in times})
                    previous_process = times
                except (ImportError, OSError, AttributeError):
                    pass
                previous_time = now
                values['sampled_at'] = time.time()
                self.latest = values
                self.stop.wait(1)
        finally:
            if engines:
                engines.lib.PdhCloseQuery(engines.query)
            if gpu:
                gpu.lib.nvmlShutdown()
