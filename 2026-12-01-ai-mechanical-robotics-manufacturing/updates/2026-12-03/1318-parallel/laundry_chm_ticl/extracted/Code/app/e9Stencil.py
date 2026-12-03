"""Fused upwind momentum transport on a single staggered velocity field."""

import numpy as np
from numba import njit


@njit(inline="always")
def _axis_flux(result, value, low, high, velocity, dx, nu, dx2):
    gradient = (value - low) / dx if velocity >= 0.0 else (high - value) / dx
    result -= velocity * gradient
    return result + nu * (high - 2.0 * value + low) / dx2


@njit(cache=True, nogil=True, error_model="numpy")
def transport(field, advector, dx, nu, component):
    nx, ny, nz = field.shape
    ax, ay, az = advector
    result = np.empty_like(field)
    dx2 = dx * dx
    for i in range(nx):
        left, right = max(i - 1, 0), min(i + 1, nx - 1)
        for j in range(ny):
            back, front = max(j - 1, 0), min(j + 1, ny - 1)
            for k in range(nz):
                center = field[i, j, k]
                lower = field[i, j, max(k - 1, 0)]
                if k == 0 and component != 2:
                    lower = -center
                upper = field[i, j, min(k + 1, nz - 1)]
                flux = _axis_flux(0.0, center, field[left, j, k], field[right, j, k],
                                  ax[i, j, k], dx, nu, dx2)
                flux = _axis_flux(flux, center, field[i, back, k], field[i, front, k],
                                  ay[i, j, k], dx, nu, dx2)
                result[i, j, k] = _axis_flux(flux, center, lower, upper, az[i, j, k], dx, nu, dx2)
    return result
