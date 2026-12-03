"""CPU capacity available to independent research computations."""
import math
import os


def cpu_threads():
    return max(1, math.ceil((os.cpu_count() or 1) * 0.90))


def apply_desktop_cpu_budget():
    """Let foreground applications preempt the research host and its workers."""
    if os.name != "nt":
        return
    import ctypes
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    current = ctypes.c_void_p(-1)
    below_normal_priority_class = 0x4000
    if not kernel.SetPriorityClass(current, below_normal_priority_class):
        raise ctypes.WinError(ctypes.get_last_error())
    process_mask, system_mask = ctypes.c_size_t(), ctypes.c_size_t()
    if not kernel.GetProcessAffinityMask(current, ctypes.byref(process_mask), ctypes.byref(system_mask)):
        raise ctypes.WinError(ctypes.get_last_error())
    allowed = [i for i in range(process_mask.value.bit_length()) if process_mask.value & (1 << i)]
    budget = cpu_threads()
    if len(allowed) > budget:
        # Release low-numbered SMT siblings in pairs and any odd spare CPU at the high end.
        first = (len(allowed) - budget) // 2 * 2
        mask = sum(1 << i for i in allowed[first:first + budget])
        if not kernel.SetProcessAffinityMask(current, ctypes.c_size_t(mask)):
            raise ctypes.WinError(ctypes.get_last_error())


def memory_limited_workers(task_count, bytes_per_worker):
    import psutil

    # Keep room for the research server, Windows and shared input data.
    available = psutil.virtual_memory().available
    by_memory = max(1, int(available * 0.7) // bytes_per_worker)
    return max(1, min(task_count, cpu_threads(), by_memory))
