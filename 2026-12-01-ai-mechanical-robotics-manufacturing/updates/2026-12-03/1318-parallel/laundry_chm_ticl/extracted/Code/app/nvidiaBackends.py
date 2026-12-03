"""Locate CUDA and OpenCL compute devices exposed by the Windows display driver."""
import ctypes
from functools import lru_cache
import os


@lru_cache(maxsize=1)
def cuda_available():
    if os.name != "nt":
        return False
    try:
        driver = ctypes.WinDLL("nvcuda")
        count = ctypes.c_int()
        return (driver.cuInit(0) == 0 and
                driver.cuDeviceGetCount(ctypes.byref(count)) == 0 and count.value > 0)
    except OSError:
        return False


@lru_cache(maxsize=1)
def nvidia_opencl_device():
    if os.name != "nt":
        return None
    try:
        cl = ctypes.WinDLL("OpenCL")
    except OSError:
        return None
    nplatform = ctypes.c_uint()
    if cl.clGetPlatformIDs(0, None, ctypes.byref(nplatform)) != 0:
        return None
    platforms = (ctypes.c_void_p * nplatform.value)()
    if cl.clGetPlatformIDs(nplatform, platforms, None) != 0:
        return None
    for pi, handle in enumerate(platforms):
        platform = ctypes.c_void_p(handle)
        ndevice = ctypes.c_uint()
        all_devices = ctypes.c_ulonglong(0xffffffff)
        if cl.clGetDeviceIDs(platform, all_devices, 0, None, ctypes.byref(ndevice)) != 0:
            continue
        devices = (ctypes.c_void_p * ndevice.value)()
        if cl.clGetDeviceIDs(platform, all_devices, ndevice, devices, None) != 0:
            continue
        for di, device in enumerate(devices):
            vendor_id = ctypes.c_uint()
            if cl.clGetDeviceInfo(ctypes.c_void_p(device), 0x1001, ctypes.c_size_t(4),
                                  ctypes.byref(vendor_id), None) == 0 and vendor_id.value == 0x10de:
                return pi, di
    return None
