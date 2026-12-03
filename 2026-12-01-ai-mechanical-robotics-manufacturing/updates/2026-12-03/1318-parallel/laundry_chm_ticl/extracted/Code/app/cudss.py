"""Double-precision Cholesky projection for a single E9 GPU worker."""
import ctypes
from contextlib import ExitStack
from functools import lru_cache
import logging
import os
from pathlib import Path
import sys
import weakref


_POINTER = ctypes.c_void_p
_INT = ctypes.c_int
_INT64 = ctypes.c_int64
_SIZE = ctypes.c_size_t
_OUT = ctypes.POINTER(_POINTER)
_VENDOR = Path(__file__).resolve().parent / "vendor" / "cudss"
_TORCH = Path(sys.executable).resolve().parent / "Lib" / "site-packages" / "torch" / "lib"


def is_available():
    if os.name != "nt" or not (_VENDOR / "cudss64_0.dll").is_file():
        return False
    from .nvidiaBackends import cuda_available
    return (_TORCH / "cudart64_12.dll").is_file() and cuda_available()


class _CudaFailure(RuntimeError):
    pass


def _bind(dll, name, *types):
    func = getattr(dll, name)
    func.argtypes = types
    func.restype = _INT

    def call(*args):
        code = func(*args)
        if code:
            raise _CudaFailure(f"{name} returned {code}")
    return call


class _Interface:
    def __init__(self):
        with os.add_dll_directory(str(_TORCH)), os.add_dll_directory(str(_VENDOR)):
            self.runtime = ctypes.CDLL(str(_TORCH / "cudart64_12.dll"))
            self.library = ctypes.CDLL(str(_VENDOR / "cudss64_0.dll"))
        self.malloc = _bind(self.runtime, "cudaMalloc", _OUT, _SIZE)
        self.free = _bind(self.runtime, "cudaFree", _POINTER)
        self.copy = _bind(self.runtime, "cudaMemcpy", _POINTER, _POINTER, _SIZE, _INT)
        self.sync = _bind(self.runtime, "cudaDeviceSynchronize")
        self.create = _bind(self.library, "cudssCreate", _OUT)
        self.destroy = _bind(self.library, "cudssDestroy", _POINTER)
        self.config_create = _bind(self.library, "cudssConfigCreate", _OUT)
        self.config_destroy = _bind(self.library, "cudssConfigDestroy", _POINTER)
        self.data_create = _bind(self.library, "cudssDataCreate", _POINTER, _OUT)
        self.data_destroy = _bind(self.library, "cudssDataDestroy", _POINTER, _POINTER)
        self.matrix_destroy = _bind(self.library, "cudssMatrixDestroy", _POINTER)
        self.dense_create = _bind(self.library, "cudssMatrixCreateDn", _OUT, _INT64, _INT64, _INT64,
                                  _POINTER, _INT, _INT)
        self.csr_create = _bind(self.library, "cudssMatrixCreateCsr", _OUT, _INT64, _INT64, _INT64,
                                _POINTER, _POINTER, _POINTER, _POINTER, _INT, _INT, _INT, _INT, _INT)
        self.execute = _bind(self.library, "cudssExecute", _POINTER, _INT, _POINTER, _POINTER,
                             _POINTER, _POINTER, _POINTER)
        self.data_get = _bind(self.library, "cudssDataGet", _POINTER, _POINTER, _INT,
                              _POINTER, _SIZE, ctypes.POINTER(_SIZE))


@lru_cache(maxsize=1)
def _interface():
    return _Interface()


class _Factor:
    def __init__(self, matrix, *, positive_definite=True):
        import numpy as np
        from scipy.sparse import triu

        self.api = api = _interface()
        csr = triu(matrix, format="csr") if positive_definite else matrix.tocsr()
        csr.sort_indices()
        n = csr.shape[0]
        self.handle, self.config, self.data = _POINTER(), _POINTER(), _POINTER()
        self.matrix, self.solution, self.rhs = _POINTER(), _POINTER(), _POINTER()
        with ExitStack() as resources:
            def upload(host):
                device = _POINTER()
                api.malloc(ctypes.byref(device), host.nbytes)
                resources.callback(api.free, device)
                api.copy(device, host.ctypes.data, host.nbytes, 1)
                return device

            starts = upload(csr.indptr.astype(np.int32, copy=False))
            columns = upload(csr.indices.astype(np.int32, copy=False))
            values = upload(csr.data.astype(np.float64, copy=False))
            zeros = np.zeros(n, dtype=np.float64)
            self.x, self.b = upload(zeros), upload(zeros)
            api.create(ctypes.byref(self.handle))
            resources.callback(api.destroy, self.handle)
            api.config_create(ctypes.byref(self.config))
            resources.callback(api.config_destroy, self.config)
            api.data_create(self.handle, ctypes.byref(self.data))
            resources.callback(api.data_destroy, self.handle, self.data)
            # CUDA_R_32I / CUDA_R_64F and zero-based indices.
            matrix_type, view = (3, 2) if positive_definite else (0, 0)
            api.csr_create(ctypes.byref(self.matrix), n, n, csr.nnz, starts, None, columns, values,
                           10, 1, matrix_type, view, 0)
            resources.callback(api.matrix_destroy, self.matrix)
            for descriptor, device in ((self.solution, self.x), (self.rhs, self.b)):
                api.dense_create(ctypes.byref(descriptor), n, 1, n, device, 1, 0)
                resources.callback(api.matrix_destroy, descriptor)
            self._execute(3)   # CUDSS_PHASE_ANALYSIS
            self._execute(4)   # CUDSS_PHASE_FACTORIZATION
            api.sync()
            info, size = _INT(), _SIZE()
            api.data_get(self.handle, self.data, 0, ctypes.byref(info), ctypes.sizeof(info), ctypes.byref(size))
            if info.value:
                raise _CudaFailure(f"cuDSS factorization info {info.value}")
            self.close = weakref.finalize(self, resources.pop_all().close)

    def _execute(self, phase):
        self.api.execute(self.handle, phase, self.config, self.data, self.matrix, self.solution, self.rhs)

    def __call__(self, rhs):
        import numpy as np
        rhs = np.ascontiguousarray(rhs, dtype=np.float64)
        result = np.empty_like(rhs)
        self.api.copy(self.b, rhs.ctypes.data, rhs.nbytes, 1)
        self._execute(1008)  # CUDSS_PHASE_SOLVE for cuDSS 0.7
        self.api.copy(result.ctypes.data, self.x, result.nbytes, 2)
        return result


def pressure_solver(matrix, cpu_factor):
    """Reuse a GPU factorization; an unavailable device resumes on the CPU."""
    try:
        factor = _Factor(matrix)
    except (OSError, _CudaFailure) as error:
        logging.warning("E9 GPU pressure factorization unavailable, using CPU: %s", error)
        return cpu_factor(matrix)

    def use_cpu(error):
        nonlocal factor
        logging.warning("E9 GPU airflow unavailable, using CPU: %s", error)
        try:
            factor.close()
        except _CudaFailure:
            pass
        factor = cpu_factor(matrix)

    def solve(rhs):
        try:
            return factor(rhs)
        except _CudaFailure as error:
            use_cpu(error)
            return factor(rhs)

    def volume(solid, index, dx, reference_wind, max_steps, tolerance, checkpoint, drag):
        from .gpuVolume import solve as solve_volume
        try:
            return solve_volume(solid, index, factor, dx, reference_wind, max_steps,
                                tolerance, checkpoint, drag)
        except (OSError, _CudaFailure) as error:
            use_cpu(error)
            return None

    solve.on_device = volume
    return solve


def solve_tracer(matrix, rhs, tolerance, cpu_solve):
    """Solve conservative tracer transport and check its full residual."""
    import numpy as np
    try:
        factor = _Factor(matrix, positive_definite=False)
        try:
            concentration = factor(rhs)
            if np.linalg.norm(matrix @ concentration - rhs) <= tolerance:
                return concentration
        finally:
            factor.close()
    except (OSError, _CudaFailure) as error:
        logging.warning("E9 GPU tracer solve unavailable, using CPU: %s", error)
    return cpu_solve(matrix, rhs)
