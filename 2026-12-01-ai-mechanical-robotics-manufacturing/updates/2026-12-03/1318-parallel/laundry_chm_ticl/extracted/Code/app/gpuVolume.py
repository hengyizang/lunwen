"""Resident FP64 staggered velocity and pressure updates for E9."""

import ctypes as c
import math
import os
from functools import lru_cache
from contextlib import ExitStack
from pathlib import Path
import numpy as np
from . import cudss as _cudss

P, I, U, Z = c.c_void_p, c.c_int, c.c_uint, c.c_size_t
A = P * 3


class Grid(c.Structure):
    _fields_ = (
        [(name, I) for name in ("nx", "ny", "nz")]
        + [(name, c.c_double) for name in ("dx", "nu", "base_dt")]
        + [
            ("index", P),
            ("mask", A),
            ("drag", A),
            ("inlet", P),
            ("vel", A),
            ("next", A),
            ("pressure", P),
            ("rhs", P),
            ("solution", P),
            ("speed", c.c_double),
            ("dt", c.c_double),
            ("nonfinite", I),
        ]
    )


@lru_cache(maxsize=1)
def _kernels():
    path = _cudss._TORCH
    with os.add_dll_directory(str(path)):
        builtins = c.CDLL(str(path / "nvrtc-builtins64_124.dll"))
        nvrtc = c.CDLL(str(path / "nvrtc64_120_0.dll"))
        driver = c.WinDLL("nvcuda")
        source = Path(__file__).with_name("momentum.cu").read_bytes()
        prog = P()
        make = _cudss._bind(nvrtc, "nvrtcCreateProgram", c.POINTER(P), c.c_char_p, c.c_char_p, I, P, P)
        make(c.byref(prog), source, b"momentum.cu", 0, None, None)
        try:
            options = (c.c_char_p * 2)(b"--gpu-architecture=compute_75", b"--fmad=false")
            compile_ = _cudss._bind(nvrtc, "nvrtcCompileProgram", P, I, c.POINTER(c.c_char_p))
            try:
                compile_(prog, len(options), options)
            except _cudss._CudaFailure as error:
                length = Z()
                nvrtc.nvrtcGetProgramLogSize(prog, c.byref(length))
                message = c.create_string_buffer(length.value)
                nvrtc.nvrtcGetProgramLog(prog, message)
                raise _cudss._CudaFailure(message.value.decode()) from error
            length = Z()
            _cudss._bind(nvrtc, "nvrtcGetPTXSize", P, c.POINTER(Z))(prog, c.byref(length))
            ptx = c.create_string_buffer(length.value)
            _cudss._bind(nvrtc, "nvrtcGetPTX", P, P)(prog, ptx)
        finally:
            nvrtc.nvrtcDestroyProgram(c.byref(prog))
    module = P()
    _cudss._bind(driver, "cuModuleLoadData", c.POINTER(P), P)(c.byref(module), ptx)
    get_func = _cudss._bind(driver, "cuModuleGetFunction", c.POINTER(P), P, c.c_char_p)
    launch = _cudss._bind(driver, "cuLaunchKernel", P, U, U, U, U, U, U, U, P, P, P)
    functions = {}
    for name in ("step_size", "momentum", "form_rhs", "scatter", "projection", "advance"):
        handle = P()
        get_func(c.byref(handle), module, name.encode())
        functions[name] = handle
    return functions, launch


def solve(solid, index, factor, dx, reference_wind, max_steps, tolerance, checkpoint, drag_coefficient):
    from .flow import _face_masks, _cell_to_face

    api = factor.api
    kernels, launch = _kernels()
    masks = _face_masks(solid)
    nx, ny, nz = solid.shape
    profile = reference_wind * np.log(((np.arange(nz) + 0.5) * dx + 0.1) / 0.1) / math.log(101)
    inlet = np.ascontiguousarray(np.broadcast_to(profile, (ny, nz)) * masks[0][0])
    initial = [
        np.broadcast_to(profile, (nx + 1, ny, nz)).copy() * masks[0],
        np.zeros((nx, ny + 1, nz)),
        np.zeros((nx, ny, nz + 1)),
    ]
    nu = max(0.02, 0.04 * reference_wind * dx)
    base_dt = min(0.22 * dx / max(reference_wind, 1e-3), 0.12 * dx * dx / nu)
    state = Grid(
        nx=nx,
        ny=ny,
        nz=nz,
        dx=dx,
        nu=nu,
        base_dt=base_dt,
        speed=max(abs(initial[0]).max(), 1e-3),
        solution=factor.x,
        rhs=factor.b,
    )
    with ExitStack() as resources:

        def block(size):
            pointer = P()
            api.malloc(c.byref(pointer), size)
            resources.callback(api.free, pointer)
            return pointer

        def upload(array):
            array = np.ascontiguousarray(array)
            ptr = block(array.nbytes)
            api.copy(ptr, array.ctypes.data, array.nbytes, 1)
            return ptr

        state.index = upload(index.astype(np.int32))
        state.inlet = upload(inlet)
        state.pressure = block(solid.size * 8)
        for j, v in enumerate(initial):
            state.mask[j] = upload(masks[j])
            state.vel[j] = upload(v)
            state.next[j] = block(v.nbytes)
            if drag_coefficient is not None:
                state.drag[j] = upload(_cell_to_face(drag_coefficient, j))
        device = block(c.sizeof(state))
        api.copy(device, c.addressof(state), c.sizeof(state), 1)
        args = (P * 1)(c.cast(c.byref(device), P))
        face_blocks = (max(x.size for x in masks) + 127) // 128
        cell_blocks = (solid.size + 127) // 128

        def call(name, count=1, components=1):
            threads = 1 if name in ("step_size", "advance") else 128
            launch(kernels[name], count, components, 1, threads, 1, 1, 0, None, args, None)

        def fields(ptrs):
            host = [np.empty_like(v) for v in initial]
            for dst, ptr in zip(host, ptrs):
                api.copy(dst.ctypes.data, ptr, dst.nbytes, 2)
            return host

        def centers(faces):
            u, v, w = faces
            return 0.5 * (u[:-1] + u[1:]), 0.5 * (v[:, :-1] + v[:, 1:]), 0.5 * (w[:, :, :-1] + w[:, :, 1:])

        logs = []
        probes = []
        converged = False
        center = (
            slice(max(0, nx // 2 - 2), nx // 2 + 3),
            slice(max(0, ny // 2 - 2), ny // 2 + 3),
            slice(0, min(nz, 3)),
        )
        for step in range(max_steps):
            if checkpoint is not None and step % 10 == 0:
                checkpoint()
            call("step_size")
            call("momentum", face_blocks, 3)
            call("form_rhs", cell_blocks)
            factor._execute(1008)
            call("scatter", cell_blocks)
            call("projection", face_blocks, 3)
            call("advance")
            if step % 20 != 0 and step + 1 != max_steps:
                continue
            api.copy(c.addressof(state), device, c.sizeof(state), 2)
            if state.nonfinite:
                raise ArithmeticError("风场速度发散，已停止该算例。")
            faces = fields(state.vel)
            uc, vc, wc = centers(faces)
            if step % 20:
                continue
            prev = fields(state.next)
            rel = float(np.sqrt(sum(np.mean((a - b) ** 2) for a, b in zip(faces, prev)))) / max(
                reference_wind, 1e-9
            )
            probe = float(np.mean(np.sqrt(uc[center] ** 2 + vc[center] ** 2 + wc[center] ** 2)))
            probes.append(probe)
            variation = (
                float(np.std(probes[-10:]) / max(1e-5, np.mean(probes[-10:]))) if len(probes) >= 10 else 1.0
            )
            u, v, w = faces
            residual = (u[1:] - u[:-1] + v[:, 1:] - v[:, :-1] + w[:, :, 1:] - w[:, :, :-1]) / dx
            maximum = float(abs(residual[~solid]).max())
            flux_in = float(u[0].sum() * dx * dx)
            flux_out = float(u[-1].sum() * dx * dx)
            logs.append(
                dict(
                    iteration=step + 1,
                    dt_s=state.dt,
                    velocity_relative_change=rel,
                    divergence_max_s_1=maximum,
                    probe_m_s=probe,
                    probe_recent_cv=variation,
                    boundary_flow_relative_error=abs(flux_in - flux_out) / max(1e-9, abs(flux_in)),
                )
            )
            if step >= 200 and maximum < 1e-7 and (rel < tolerance or variation < 0.01):
                converged = True
                break
        pressure = np.empty(solid.shape)
        api.copy(pressure.ctypes.data, state.pressure, pressure.nbytes, 2)
    return dict(
        u=uc,
        v=vc,
        w=wc,
        _u_face=faces[0],
        _v_face=faces[1],
        _w_face=faces[2],
        solid=solid,
        pressure_kinematic=pressure,
        converged=converged,
        iterations=step + 1,
        log=logs,
        dx_m=dx,
        viscosity_m2_s=nu,
        reference_wind_m_s=reference_wind,
        model="3D staggered finite-volume momentum + pressure projection; constant effective viscosity",
        last_divergence_max_s_1=logs[-1]["divergence_max_s_1"],
        boundary_flow_relative_error=logs[-1]["boundary_flow_relative_error"],
    )
