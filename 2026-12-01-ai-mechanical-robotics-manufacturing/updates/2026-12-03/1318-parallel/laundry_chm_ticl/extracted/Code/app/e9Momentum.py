"""Double-precision predictor and pressure correction on the staggered airflow grid."""

import math

import numpy as np
from numba import njit


def workspace(u, v, w, index):
    fluid_cells = int(index.max()) + 1
    centers = tuple(np.empty(index.shape) for _ in range(4))
    predicted = tuple(np.empty_like(field) for field in (u, v, w))
    return centers, predicted, np.empty(fluid_cells)


def make_stepper(fields, index, pressure, solve, masks, drag, inlet, dt, dx, nu):
    centers, predicted, rhs = workspace(*fields, index)
    if drag is None:
        drag = tuple(np.zeros_like(field) for field in fields)

    def advance(u, v, w):
        nonlocal predicted
        actual_dt = predict(
            u, v, w, centers, predicted, rhs, masks, drag, inlet, index, dt, dx, nu
        )
        if not correct(predicted, pressure, solve(rhs), index, masks, actual_dt, dx):
            raise ArithmeticError("风场速度发散，已停止该算例。")
        un, vn, wn = predicted
        predicted = (u, v, w)
        return un, vn, wn, actual_dt

    return advance


@njit(inline="always")
def _add_flux(total, center, low, high, speed, inv_dx, nu, inv_dx2):
    gradient = (center - low) * inv_dx if speed >= 0.0 else (high - center) * inv_dx
    total -= speed * gradient
    return total + nu * (high - 2.0 * center + low) * inv_dx2


@njit(inline="always")
def _predict_component(field, out, component, centers, drag, active, dt, dx, nu):
    nx, ny, nz = field.shape
    uc, vc, wc, speed = centers
    cx, cy, cz = speed.shape
    inv_dx = 1.0 / dx
    inv_dx2 = 1.0 / (dx * dx)
    for i in range(nx):
        left, right = max(0, i - 1), min(nx - 1, i + 1)
        for j in range(ny):
            back, front = max(0, j - 1), min(ny - 1, j + 1)
            for k in range(nz):
                if not active[i, j, k]:
                    out[i, j, k] = 0.0
                    continue
                center = field[i, j, k]
                if component == 0:
                    p, q = left, min(cx - 1, i)
                    ax = center
                    ay = 0.5 * (vc[p, j, k] + vc[q, j, k])
                    az = 0.5 * (wc[p, j, k] + wc[q, j, k])
                elif component == 1:
                    p, q = back, min(cy - 1, j)
                    ax = 0.5 * (uc[i, p, k] + uc[i, q, k])
                    ay = center
                    az = 0.5 * (wc[i, p, k] + wc[i, q, k])
                else:
                    p, q = max(0, k - 1), min(cz - 1, k)
                    ax = 0.5 * (uc[i, j, p] + uc[i, j, q])
                    ay = 0.5 * (vc[i, j, p] + vc[i, j, q])
                    az = center
                below = field[i, j, max(k - 1, 0)]
                if k == 0 and component != 2:
                    below = -center
                flux = _add_flux(
                    0.0,
                    center,
                    field[left, j, k],
                    field[right, j, k],
                    ax,
                    inv_dx,
                    nu,
                    inv_dx2,
                )
                flux = _add_flux(
                    flux,
                    center,
                    field[i, back, k],
                    field[i, front, k],
                    ay,
                    inv_dx,
                    nu,
                    inv_dx2,
                )
                flux = _add_flux(
                    flux,
                    center,
                    below,
                    field[i, j, min(k + 1, nz - 1)],
                    az,
                    inv_dx,
                    nu,
                    inv_dx2,
                )
                value = center + dt * flux
                d = drag[i, j, k]
                if d != 0:
                    if component == 0:
                        local_speed = 0.5 * (speed[p, j, k] + speed[q, j, k])
                    elif component == 1:
                        local_speed = 0.5 * (speed[i, p, k] + speed[i, q, k])
                    else:
                        local_speed = 0.5 * (speed[i, j, p] + speed[i, j, q])
                    value /= 1.0 + dt * d * local_speed
                out[i, j, k] = value


@njit(cache=True, nogil=True, error_model="numpy")
def predict(u, v, w, centers, predicted, rhs, mask, drag, inlet, index, dt_max, dx, nu):
    nx, ny, nz = index.shape
    uc, vc, wc, speed = centers
    un, vn, wn = predicted
    max_speed = 1e-3
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                ua = u[i, j, k]
                va = v[i, j, k]
                wa = w[i, j, k]
                max_speed = max(max_speed, abs(ua), abs(va), abs(wa))
                x = 0.5 * (ua + u[i + 1, j, k])
                y = 0.5 * (va + v[i, j + 1, k])
                z = 0.5 * (wa + w[i, j, k + 1])
                uc[i, j, k], vc[i, j, k], wc[i, j, k] = x, y, z
                speed[i, j, k] = math.sqrt(x * x + y * y + z * z)
    max_speed = max(
        max_speed,
        np.max(np.abs(u[-1])),
        np.max(np.abs(v[:, -1])),
        np.max(np.abs(w[:, :, -1])),
    )
    dt = min(dt_max, 0.25 * dx / max_speed)
    _predict_component(u, un, 0, centers, drag[0], mask[0], dt, dx, nu)
    _predict_component(v, vn, 1, centers, drag[1], mask[1], dt, dx, nu)
    _predict_component(w, wn, 2, centers, drag[2], mask[2], dt, dx, nu)
    un[0] = inlet
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                p = index[i, j, k]
                if p >= 0:
                    divergence = (
                        un[i + 1, j, k]
                        - un[i, j, k]
                        + vn[i, j + 1, k]
                        - vn[i, j, k]
                        + wn[i, j, k + 1]
                        - wn[i, j, k]
                    ) / dx
                    rhs[p] = -divergence / dt
    return dt


@njit(cache=True, nogil=True, error_model="numpy")
def correct(predicted, pressure, answer, index, mask, dt, dx):
    nx, ny, nz = index.shape
    un, vn, wn = predicted
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                p = index[i, j, k]
                if p >= 0:
                    pressure[i, j, k] = answer[p]
    finite = True
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                p = pressure[i, j, k]
                # The predictor already sets blocked face velocities to zero.
                if i > 0 and mask[0][i, j, k]:
                    un[i, j, k] -= dt * (p - pressure[i - 1, j, k]) / dx
                if j > 0 and mask[1][i, j, k]:
                    vn[i, j, k] -= dt * (p - pressure[i, j - 1, k]) / dx
                if k > 0 and mask[2][i, j, k]:
                    wn[i, j, k] -= dt * (p - pressure[i, j, k - 1]) / dx
                finite = finite and math.isfinite(un[i, j, k])
    for j in range(ny):
        for k in range(nz):
            if mask[0][-1, j, k]:
                un[-1, j, k] += dt * 2.0 * pressure[-1, j, k] / dx
            finite = finite and math.isfinite(un[-1, j, k])
    return finite
