// Staggered velocity components use the same C-order layout as the CPU projection.
struct Grid {
    int nx, ny, nz;
    double dx, nu, base_dt;
    const int *index;
    const unsigned char *mask[3];
    const double *drag[3];
    const double *inlet;
    double *vel[3], *next[3], *pressure, *rhs, *solution;
    double speed, dt;
    int nonfinite;
};

__device__ int clampi(int a, int b) { return max(0, min(a, b - 1)); }
__device__ int ci(const Grid *g, int x, int y, int z) { return (x * g->ny + y) * g->nz + z; }
__device__ int fi(const Grid *g, int c, int x, int y, int z) {
    return (x * (g->ny + (c == 1)) + y) * (g->nz + (c == 2)) + z;
}
__device__ double centered(const Grid *g, int c, int x, int y, int z) {
    return .5 * (g->vel[c][fi(g, c, x, y, z)] + g->vel[c][fi(g, c, x + (c == 0), y + (c == 1), z + (c == 2))]);
}

extern "C" __global__ void step_size(Grid *g) {
    g->dt = fmin(g->base_dt, .25 * g->dx / fmax(g->speed, .001));
    g->speed = .001;
}

extern "C" __global__ void momentum(Grid *g) {
    const int c = blockIdx.y, id = blockIdx.x * blockDim.x + threadIdx.x;
    const int sx = g->nx + (c == 0), sy = g->ny + (c == 1), sz = g->nz + (c == 2);
    if (id >= sx * sy * sz)
        return;
    int z = id % sz, y = (id / sz) % sy, x = id / (sy * sz);
    if (!g->mask[c][id]) {
        g->next[c][id] = 0.;
        return;
    }
    if (c == 0 && x == 0) {
        g->next[c][id] = g->inlet[y * sz + z];
        return;
    }
    int lx = clampi(x - (c == 0), g->nx), ly = clampi(y - (c == 1), g->ny), lz = clampi(z - (c == 2), g->nz);
    int rx = clampi(x, g->nx), ry = clampi(y, g->ny), rz = clampi(z, g->nz);
    const double a = g->vel[c][id], dx = g->dx;
    double total = 0., speed_l = 0., speed_r = 0.;
    for (int j = 0; j < 3; j++) {
        const double l = centered(g, j, lx, ly, lz), r = centered(g, j, rx, ry, rz);
        speed_l += l * l;
        speed_r += r * r;
        const double adv = (c == j) ? a : .5 * (l + r);
        double lo =
            g->vel[c][fi(g, c, clampi(x - (j == 0), sx), clampi(y - (j == 1), sy), clampi(z - (j == 2), sz))];
        if (j == 2 && c != 2 && z == 0)
            lo = -a;
        const double hi =
            g->vel[c][fi(g, c, clampi(x + (j == 0), sx), clampi(y + (j == 1), sy), clampi(z + (j == 2), sz))];
        total -= adv * ((adv >= 0) ? (a - lo) / dx : (hi - a) / dx);
        total += g->nu * (hi - 2 * a + lo) / (dx * dx);
    }
    double value = a + g->dt * total;
    if (g->drag[c])
        value /= 1 + g->dt * g->drag[c][id] * .5 * (sqrt(speed_l) + sqrt(speed_r));
    g->next[c][id] = value;
}

extern "C" __global__ void form_rhs(Grid *g) {
    int id = blockIdx.x * blockDim.x + threadIdx.x;
    if (id >= g->nx * g->ny * g->nz)
        return;
    int f = g->index[id];
    if (f < 0)
        return;
    int z = id % g->nz, y = (id / g->nz) % g->ny, x = id / (g->ny * g->nz);
    double d = g->next[0][fi(g, 0, x + 1, y, z)] - g->next[0][fi(g, 0, x, y, z)] +
               g->next[1][fi(g, 1, x, y + 1, z)] - g->next[1][fi(g, 1, x, y, z)] +
               g->next[2][fi(g, 2, x, y, z + 1)] - g->next[2][fi(g, 2, x, y, z)];
    g->rhs[f] = -(d / g->dx) / g->dt;
}

extern "C" __global__ void scatter(Grid *g) {
    int id = blockIdx.x * blockDim.x + threadIdx.x;
    if (id >= g->nx * g->ny * g->nz)
        return;
    int i = g->index[id];
    g->pressure[id] = i < 0 ? 0. : g->solution[i];
}

extern "C" __global__ void projection(Grid *g) {
    __shared__ double block_speed[128];
    const int c = blockIdx.y, id = blockIdx.x * blockDim.x + threadIdx.x;
    const int sx = g->nx + (c == 0), sy = g->ny + (c == 1), sz = g->nz + (c == 2);
    double speed = 0.;
    if (id < sx * sy * sz && g->mask[c][id]) {
        int z = id % sz, y = (id / sz) % sy, x = id / (sy * sz);
        double value = g->next[c][id];
        if (c == 0 && x == g->nx) {
            value += g->dt * 2 * g->pressure[ci(g, x - 1, y, z)] / g->dx;
        } else if ((c == 0 && x > 0) || (c == 1 && y > 0 && y < g->ny) || (c == 2 && z > 0 && z < g->nz)) {
            value -=
                g->dt *
                (g->pressure[ci(g, x, y, z)] - g->pressure[ci(g, x - (c == 0), y - (c == 1), z - (c == 2))]) /
                g->dx;
        }
        g->next[c][id] = value;
        speed = fabs(value);
        if (!isfinite(value))
            atomicExch(&g->nonfinite, 1);
    }
    block_speed[threadIdx.x] = speed;
    __syncthreads();
    for (int stride = blockDim.x / 2; stride; stride /= 2) {
        if (threadIdx.x < stride)
            block_speed[threadIdx.x] = fmax(block_speed[threadIdx.x], block_speed[threadIdx.x + stride]);
        __syncthreads();
    }
    if (threadIdx.x == 0)
        atomicMax((unsigned long long *)&g->speed, __double_as_longlong(block_speed[0]));
}

extern "C" __global__ void advance(Grid *g) {
    for (int c = 0; c < 3; c++) {
        double *last = g->vel[c];
        g->vel[c] = g->next[c];
        g->next[c] = last;
    }
}
