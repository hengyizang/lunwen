"""FEM Q4 plane-strain AT2 phase field with FIS 73 (Vu 2025) strain-orthogonal (Amor, D=2) split, hole = void with prescribed radial displacement.
usage: python fem2d.py NAME "x,z,D;..." [--h 0.5 --du 1e-4 --umax 0.012 --nonuni --cont 0.002]
Same t1/t2 definitions and npz/json layout as corr2d.py (plot with tools/plot_dk.py). Staggered, tension/compression sign of tr(eps) taken from previous iterate.
"""
import argparse, json, os, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from pypardiso import spsolve as pardiso
from scipy.ndimage import label, binary_dilation

p = argparse.ArgumentParser()
p.add_argument('name'); p.add_argument('rebars')
p.add_argument('--size', type=float, default=100.0); p.add_argument('--h', type=float, default=0.5)
p.add_argument('--E', type=float, default=25000.0); p.add_argument('--nu', type=float, default=0.25)
p.add_argument('--Gc', type=float, default=0.005); p.add_argument('--l', type=float, default=0.5)
p.add_argument('--umax', type=float, default=0.012); p.add_argument('--du', type=float, default=1e-4)
p.add_argument('--dufine', type=float, default=0.1); p.add_argument('--stag', type=int, default=100)
p.add_argument('--cont', type=float, default=0.0); p.add_argument('--nonuni', action='store_true')
p.add_argument('--sym', action='store_true'); p.add_argument('--seed', default=''); p.add_argument('--elastic', action='store_true'); p.add_argument('--split', default='amor', choices=['amor', 'stress', 'hybrid', 'amorH']); p.add_argument('--nr', type=int, default=6); p.add_argument('--half', action='store_true'); p.add_argument('--hstep', action='store_true'); p.add_argument('--pstress', action='store_true'); p.add_argument('--out', default='Results'); p.add_argument('--scipy', action='store_true'); p.add_argument('--stop2', action='store_true'); p.add_argument('--stopall', action='store_true'); p.add_argument('--lit', action='store_true'); p.add_argument('--ambati', action='store_true'); p.add_argument('--radial', action='store_true'); p.add_argument('--rigid', action='store_true'); p.add_argument('--kc0', action='store_true'); p.add_argument('--beta', type=float, default=0.0)
a = p.parse_args()
if a.scipy: from scipy.sparse.linalg import spsolve as pardiso

h, L, l = a.h, a.size, a.l
n = int(round(L / h)); nn = n + 1
rebars = [tuple(map(float, r.split(','))) for r in a.rebars.split(';')]
lam = a.E * a.nu / ((1 + a.nu) * (1 - 2 * a.nu)); mu = a.E / (2 * (1 + a.nu))
if a.pstress: lam = 2 * lam * mu / (lam + 2 * mu)
kap = lam + mu; k_res = 1e-8
xc = (np.arange(n) + 0.5) * h
EX, EZ = np.meshgrid(xc, xc, indexing='ij')
void = np.zeros((n, n), bool)
for cx, cz, D in rebars: void |= (EX - cx) ** 2 + (EZ - cz) ** 2 < (D / 2) ** 2
halfm = (np.arange(n)[:, None] >= n // 2) | (not a.half) | np.zeros((n, n), bool)   # --half: only x>=L/2 (symmetric layout, u_x=0 on x=L/2)
act = ~void & halfm                                  # active elements (i,j)
ei, ej = np.nonzero(act); ne = len(ei)
nid = lambda i, j: i * nn + j
conn = np.stack([nid(ei, ej), nid(ei + 1, ej), nid(ei + 1, ej + 1), nid(ei, ej + 1)], 1)  # node order ccw (x,z)
nodes_used = np.zeros(nn * nn, bool); nodes_used[conn.ravel()] = True
# hole-boundary nodes: used nodes that touch a void element
vi, vj = np.nonzero(void & halfm); hole = np.zeros(nn * nn, bool)
for di in (0, 1):
    for dj in (0, 1): hole[nid(vi + di, vj + dj)] = True
hole &= nodes_used
NX, NZ = np.meshgrid(np.arange(nn) * h, np.arange(nn) * h, indexing='ij'); NX, NZ = NX.ravel(), NZ.ravel()
# shape-function data (2x2 Gauss)
g = 1 / np.sqrt(3); gp = [(-g, -g), (g, -g), (g, g), (-g, g)]
def shape(s, t): return np.array([(1 - s) * (1 - t), (1 + s) * (1 - t), (1 + s) * (1 + t), (1 - s) * (1 + t)]) / 4
Ns = np.array([shape(s, t) for s, t in gp])                                       # (4gp,4)
dNs = np.array([[[-(1 - t) / 4, (1 - t) / 4, (1 + t) / 4, -(1 + t) / 4], [-(1 - s) / 4, -(1 + s) / 4, (1 + s) / 4, (1 - s) / 4]] for s, t in gp])  # (4gp,2,4)
dNx = dNs * (2 / h)                                                                # physical gradients (square elements): (4gp,2,4)
B = np.zeros((4, 3, 8))
for q in range(4):
    for k in range(4):
        B[q, 0, 2 * k] = dNx[q, 0, k]; B[q, 1, 2 * k + 1] = dNx[q, 1, k]
        B[q, 2, 2 * k] = dNx[q, 1, k]; B[q, 2, 2 * k + 1] = dNx[q, 0, k]
w = (h / 2) ** 2                                                                   # Gauss weight x detJ
Cvol = kap * np.array([[1, 1, 0], [1, 1, 0], [0, 0, 0.]]); Cdev = mu * np.array([[1, -1, 0], [-1, 1, 0], [0, 0, 1.]])
eid = -np.ones((n, n), int); eid[ei, ej] = np.arange(ne); mel = eid[n - 1 - ei, ej]
if a.sym: assert (mel >= 0).all()   # mirror about x=L/2 (rebar layout must be symmetric)
edof = np.zeros((ne, 8), int); edof[:, 0::2] = 2 * conn; edof[:, 1::2] = 2 * conn + 1
rows = np.repeat(edof, 8, 1).ravel(); cols = np.tile(edof, (1, 8)).ravel()
# node numbering for solve: active dofs
NT = 2 * nn * nn + 3 * len(rebars)   # + (tx, tz, theta) per rebar for --rigid
used_dof = np.zeros(NT, bool); used_dof[edof.ravel()] = True
# boundary conditions: supports (lower-left: both, lower-right: z) -- FIS Fig.1
nl = nid(0, 0); nr = nid(n, 0)
RAD = []; RIG = []
def prescribed(u):
    RAD.clear(); RIG.clear()  # hole-node radial displacement (+ supports)
    idx, val = [], []
    for k in np.nonzero(hole)[0]:
        cx, cz, D = min(rebars, key=lambda r: (NX[k] - r[0]) ** 2 + (NZ[k] - r[1]) ** 2)
        dx, dz = NX[k] - cx, NZ[k] - cz; r = np.hypot(dx, dz)
        if a.nonuni:
            al = np.arctan2(dz, dx); R_ = D / 2; fc = [np.pi / 2] + ([np.pi if cx < L / 2 else 0.0] if len(rebars) > 1 else []); uu = 0
            for b in fc:
                gam = np.mod(al - b + np.pi / 2, 2 * np.pi); u2 = u / 30
                A = (R_ + u) ** 2 * np.cos(gam) ** 2 + (R_ + u2) ** 2 * np.sin(gam) ** 2
                uu += ((R_ + u2) if a.lit else (R_ + u)) * (R_ + u2) / np.sqrt(A) - R_ if gam <= np.pi else u2
        else: uu = u
        if a.rigid: RIG.append((k, rebars.index((cx, cz, D)), dx, dz, uu * dx / r, uu * dz / r)); continue   # rim = prescribed radial u + rigid-body motion of the bar (free)
        if a.radial: RAD.append((k, dx / r, dz / r, uu)); continue   # normal-only rim constraint (penalty), tangential free
        idx += [2 * k, 2 * k + 1]; val += [uu * dx / r, uu * dz / r]
    if a.half: idx += [2 * nid(n // 2, j) for j in range(nn)] + [2 * nr + 1]; val += [0] * (nn + 1)
    if a.rigid and a.half: idx += [b for m_, (cx_, _, _) in enumerate(rebars) if abs(cx_ - L / 2) < 1e-9 for b in (2 * nn * nn + 3 * m_, 2 * nn * nn + 3 * m_ + 2)]; val += [0] * (len(idx) - len(val))
    else: idx += [2 * nl, 2 * nl + 1, 2 * nr + 1]; val += [0, 0, 0]
    return np.array(idx), np.array(val, float)
fixed_all = np.zeros(NT, bool)
pi0, _ = prescribed(0.0); fixed_all[pi0] = True
if a.rigid:
    prescribed(0.0)
    for k, mi, *_ in RIG:
        if used_dof[2 * k]: used_dof[2 * nn * nn + 3 * mi: 2 * nn * nn + 3 * mi + 3] = True
free = np.nonzero(used_dof & ~fixed_all)[0]; fdx = -np.ones(NT, int); fdx[free] = np.arange(len(free))
def assemble_pen():
    prescribed(0.0)
    kp = 1e4 * assemble(np.broadcast_to(C0, (ne, 4, 3, 3))).diagonal().mean()
    if a.rigid:
        r_, c_, v_ = [], [], []
        for q, (k, mi, dx, dz, _, _) in enumerate(RIG):
            m0 = 2 * nn * nn + 3 * mi
            for row, ent in ((2 * q, ((2 * k, 1), (m0, -1), (m0 + 2, dz))), (2 * q + 1, ((2 * k + 1, 1), (m0 + 1, -1), (m0 + 2, -dx)))):
                for c, v in ent: r_.append(row); c_.append(c); v_.append(v)
        G = sp.csr_matrix((v_, (r_, c_)), shape=(2 * len(RIG), NT)); return kp * (G.T @ G), kp, G
    rr, cc, vv = [], [], []
    for k, nx, nz, _ in RAD:
        for p, q, v in ((0, 0, nx * nx), (0, 1, nx * nz), (1, 0, nx * nz), (1, 1, nz * nz)): rr.append(2 * k + p); cc.append(2 * k + q); vv.append(kp * (v + a.beta * ((p == q) - v)))   # beta: tangential rim spring, 0 = radial only, large = clamped
    return sp.csr_matrix((vv, (rr, cc)), shape=(NT, NT)), kp, None

def Cfield(d, tr_pos):  # per element per gp: C (ne,4,3,3)
    gd = (1 - d) ** 2 + k_res                                               # (ne,4)
    Ct = gd[..., None, None] * (Cvol + Cdev)
    Cc = Cvol + gd[..., None, None] * Cdev
    return np.where(tr_pos[..., None, None], Ct, Cc)
C0 = Cvol + Cdev
def Cfield_stress(d, st):  # Shao stress split: sigma = sum_i w_i sigma_i n_i n_i, w=g if sigma_i>0 else 1; eigenvectors/signs frozen from previous iterate (secant, nonsymmetric)
    th, p1, p2 = st; g_ = (1 - d) ** 2 + k_res; c, s_ = np.cos(th), np.sin(th)
    w1 = np.where(p1, g_, 1.0); w2 = np.where(p2, g_, 1.0)
    m1 = np.stack([c * c, s_ * s_, c * s_], -1); q1 = np.stack([c * c, s_ * s_, 2 * c * s_], -1)
    m2 = np.stack([s_ * s_, c * c, -c * s_], -1); q2 = np.stack([s_ * s_, c * c, -2 * c * s_], -1)
    P = np.eye(3) - (1 - w1)[..., None, None] * m1[..., :, None] * q1[..., None, :] - (1 - w2)[..., None, None] * m2[..., :, None] * q2[..., None, :]   # =I when undamaged, whatever the frozen eigenvectors
    return P @ C0
def psi_stress(eps):
    exx, ezz, gam = eps[..., 0], eps[..., 1], eps[..., 2]
    sxx = (lam + 2 * mu) * exx + lam * ezz; szz = lam * exx + (lam + 2 * mu) * ezz; sxz = mu * gam
    mean = (sxx + szz) / 2; R_ = np.hypot((sxx - szz) / 2, sxz); s1, s2 = mean + R_, mean - R_
    th = 0.5 * np.arctan2(2 * sxz, sxx - szz); c, sn = np.cos(th), np.sin(th)
    a1, a2 = np.maximum(s1, 0), np.maximum(s2, 0)
    pxx = a1 * c * c + a2 * sn * sn; pzz = a1 * sn * sn + a2 * c * c; pxz = (a1 - a2) * c * sn
    return 0.5 * (pxx * exx + pzz * ezz + pxz * gam), (th, s1 > 0, s2 > 0)
def sigma_stress(eps, d):  # exact degraded stress (Voigt xx,zz,xz) of the Shao split for the current strain
    exx, ezz, gam = eps[..., 0], eps[..., 1], eps[..., 2]
    sxx = (lam + 2 * mu) * exx + lam * ezz; szz = lam * exx + (lam + 2 * mu) * ezz; sxz = mu * gam
    mean = (sxx + szz) / 2; R_ = np.hypot((sxx - szz) / 2, sxz); s1, s2 = mean + R_, mean - R_
    th = 0.5 * np.arctan2(2 * sxz, sxx - szz); c, sn = np.cos(th), np.sin(th); g_ = (1 - d) ** 2 + k_res
    a1, a2 = np.where(s1 > 0, g_, 1.0) * s1, np.where(s2 > 0, g_, 1.0) * s2
    return np.stack([a1 * c * c + a2 * sn * sn, a1 * sn * sn + a2 * c * c, (a1 - a2) * c * sn], -1)
def assemble(C):
    Ke = np.einsum('qia,nqij,qjb->nab', B, C, B, optimize=True) * w
    return sp.csr_matrix((Ke.ravel(), (rows, cols)), shape=(NT, NT))
# phase-field matrices
Kgrad = sum(dNx[q].T @ dNx[q] for q in range(4)) * w                              # (4,4) element Laplace
Mq = np.array([np.outer(Ns[q], Ns[q]) for q in range(4)]) * w                      # (4gp,4,4)
prow = np.repeat(conn, 4, 1).ravel(); pcol = np.tile(conn, (1, 4)).ravel()
used_n = np.nonzero(nodes_used)[0]; pmap = -np.ones(nn * nn, int); pmap[used_n] = np.arange(len(used_n))
def solve_d(H, dprev):
    Me = np.einsum('nq,qab->nab', 2 * H + a.Gc / l, Mq)
    Ke = a.Gc * l * Kgrad[None] + Me
    A = sp.csr_matrix((Ke.ravel(), (pmap[prow], pmap[pcol])), shape=(len(used_n),) * 2)
    rhs = np.zeros(len(used_n)); np.add.at(rhs, pmap[conn], np.einsum('nq,qa->na', 2 * H, Ns) * w)
    dn = pardiso(A.tocsc(), rhs)
    dnode = np.zeros(nn * nn); dnode[used_n] = dn
    return np.einsum('qa,na->nq', Ns, dnode[conn])                              # d at gauss points
def strains(u):
    ue = u[edof]; return np.einsum('qia,na->nqi', B, ue)
def psi_plus(eps):
    tr = eps[..., 0] + eps[..., 1]; dv = np.stack([eps[..., 0] - tr / 2, eps[..., 1] - tr / 2, eps[..., 2] / 2], -1)
    return 0.5 * kap * np.maximum(tr, 0) ** 2 + mu * (dv[..., 0] ** 2 + dv[..., 1] ** 2 + 2 * dv[..., 2] ** 2), tr > 0

# t1/t2 helpers on a nodal grid
def d_nodal(dq):
    dn = np.zeros(nn * nn); cnt = np.zeros(nn * nn)
    np.add.at(dn, conn, dq.mean(1)[:, None] * np.ones((1, 4))); np.add.at(cnt, conn, 1)
    return (dn / np.maximum(cnt, 1))
ed = np.zeros((n, n), bool); ed[:2] = ed[-2:] = True; ed[:, :2] = ed[:, -2:] = True; ed &= act      # free outer faces
rim = binary_dilation(void, iterations=2) & act; rims = [binary_dilation((EX - cx) ** 2 + (EZ - cz) ** 2 < (D / 2) ** 2, iterations=2) & act for cx, cz, D in rebars]; band = binary_dilation(void, iterations=6)
def cell_field(dq):
    f = np.zeros((n, n)); f[ei, ej] = dq.max(1)
    if a.half: f[:n // 2] = f[n // 2:][::-1]   # mirror for plotting
    return f

def save():
    np.savez(f"{a.out}/{a.name}.npz", dk=cell_field(d), log=np.array(log), phase=np.where(void, 2, 1).astype(np.int8), h=h, rebars=np.array(rebars), eps=strains(uvec).astype(np.float32), u=u)
    cx0, cz0, D0 = rebars[0]; an = np.linspace(0, 2 * np.pi, 90, endpoint=False); fH = np.zeros((n, n)); fH[ei, ej] = Hh.max(1)
    if a.half: fH[:n // 2] = fH[n // 2:][::-1]
    ringH = fH[np.clip(((cx0 + (D0 / 2 + 2 * h) * np.cos(an)) / h).astype(int), 0, n - 1), np.clip(((cz0 + (D0 / 2 + 2 * h) * np.sin(an)) / h).astype(int), 0, n - 1)].tolist()
    json.dump({'ring_H': ringH, 't1_u': [t1, t1], 't1_out': t1b, 't_bridge': tb, 't95': t95, 't_rad1mm': trad, 't2_u': [t2, t2], 't_all': tall}, open(f"{a.out}/{a.name}.json", 'w'))
d = np.zeros((ne, 4)); Hh = np.zeros((ne, 4)); uvec = np.zeros(NT)
tr_pos = (np.zeros((ne, 4)), np.zeros((ne, 4), bool), np.zeros((ne, 4), bool)) if a.split == 'stress' else np.zeros((ne, 4), bool)
if a.seed:  # pre-crack d=1 along segment x0,z0,x1,z1 (test of a possible FIS trick, not for the dataset)
    x0, z0, x1, z1 = map(float, a.seed.split(',')); cx_, cz_ = EX[ei, ej], EZ[ei, ej]; t_ = np.clip(((cx_ - x0) * (x1 - x0) + (cz_ - z0) * (z1 - z0)) / ((x1 - x0) ** 2 + (z1 - z0) ** 2), 0, 1)
    d[np.hypot(cx_ - x0 - t_ * (x1 - x0), cz_ - z0 - t_ * (z1 - z0)) < 0.3 * h * 2] = 1.0
if a.radial or a.rigid: Kpen, kpen, Gm = assemble_pen()
t1 = t1b = t2 = tb = t95 = trad = tall = None; rmin = np.min([np.hypot(EX - cx, EZ - cz) - D / 2 for cx, cz, D in rebars], 0); u = 0.0; dcur = a.du; t0 = time.time(); log = []
print(f"[fem2d] {n}x{n} h={h} ne={ne} dofs={len(free)} rebars={rebars}")
os.makedirs(a.out, exist_ok=True)
while u < a.umax and not (a.stop2 and t2 is not None):
    mx = d.max(); du = a.du if mx <= 0.05 else dcur
    H0 = Hh.copy(); u += du; idx, val = prescribed(u); ub = np.zeros(NT); ub[idx] = val; d0 = d.copy()
    if a.rigid: fp = kpen * (Gm.T @ np.array([c for t in RIG for c in t[4:6]]))
    elif a.radial:
        fp = np.zeros(NT)
        for k, nx, nz, uu in RAD: fp[2 * k] += kpen * uu * nx; fp[2 * k + 1] += kpen * uu * nz
    for it in range(a.stag):
        dprev = d.copy()
        K = (Kpen if (a.radial or a.rigid) else 0) + assemble(((1 - d) ** 2 + 0.1)[..., None, None] * C0 if a.kc0 else Cfield_stress(d, tr_pos) if a.split == 'stress' else (((1 - d) ** 2 + k_res)[..., None, None] * C0 if a.split == 'hybrid' else Cfield(d, tr_pos)))
        Kff = K[free][:, free].tocsc(); rhs = -(K[free][:, fixed_all.nonzero()[0]] @ ub[fixed_all]) + (fp[free] if (a.radial or a.rigid) else 0)
        uvec = ub.copy(); uvec[free] = pardiso(Kff, rhs)
        if a.split == 'stress':  # modified Newton: frozen secant K, residual from the exact split stress
            def resid(uv):
                fi = np.zeros(NT); np.add.at(fi, edof, np.einsum('qia,nqi->na', B, sigma_stress(strains(uv), d)) * w)
                if a.radial or a.rigid: fi = fi + Kpen @ uv - fp
                return -fi[free]
            r = resid(uvec); r0 = np.abs(r).max()
            for _ in range(a.nr):
                if np.abs(r).max() < 1e-6 * max(r0, 1e-12): break
                dv = pardiso(Kff, r); al = 1.0
                for _ls in range(8):   # backtracking: accept only a step that lowers the residual
                    ut = uvec.copy(); ut[free] += al * dv; rt = resid(ut)
                    if np.linalg.norm(rt) < np.linalg.norm(r): break
                    al *= 0.5
                uvec, r = ut, rt
        eps = strains(uvec); pp, st_new = (psi_stress if a.split in ('stress', 'hybrid') else psi_plus)(eps)
        if a.split == 'amorH': pp, st_new = psi_stress(eps)[0], (eps[..., 0] + eps[..., 1]) > 0   # Amor equilibrium (keeps volumetric compression), H from stress-split psi+
        if a.ambati:  # H=0 where psi+ < psi- (Ambati): total psi from the same eps
            sx = (lam + 2 * mu) * eps[..., 0] + lam * eps[..., 1]; sz = lam * eps[..., 0] + (lam + 2 * mu) * eps[..., 1]; pt = 0.5 * (sx * eps[..., 0] + sz * eps[..., 1] + mu * eps[..., 2] ** 2); pp = np.where(pp < pt - pp, 0.0, pp)
        if a.split in ('amor', 'amorH'): tr_pos = st_new   # stress split: eigenvectors/signs frozen over the step (avoids chatter), updated below
        if a.elastic:  # d=0 check: peak psi+ at r=R+2h from the first rebar, per unit u (u=1e-4)
            cx, cz, D = rebars[0]; rr = np.hypot(EX - cx, EZ - cz)[ei, ej]; m = (rr > D / 2 + 1.5 * h) & (rr < D / 2 + 2.5 * h)
            print('ELASTIC psi+ max', pp[m].max(), 'sqrt', np.sqrt(pp[m].max())); raise SystemExit
        Hh = np.maximum(H0 if a.hstep else Hh, pp)
        if a.sym: Hh = np.maximum(Hh, Hh[mel][:, [1, 0, 3, 2]])   # mirror-symmetric H: gp s -> -s
        d = np.maximum(np.clip(solve_d(Hh, d), 0, 1), dprev)
        if np.abs(d - dprev).max() < (1e-3 if d.max() < 0.95 else 1e-2) and it >= 1: break
    if np.abs(d - d0).max() > 0.3 and du > a.du * a.dufine * 1.01 and mx > 0.05:   # reject a snap step, retry with a smaller increment
        u -= du; d = d0; Hh = H0; dcur = max(du / 4, a.du * a.dufine); continue
    if a.split == 'stress': tr_pos = st_new
    chg = np.abs(d - d0).max()
    if mx > 0.05: dcur = max(dcur * 0.5, a.du * a.dufine) if chg > 0.05 else (min(dcur * 1.5, a.du) if chg < 0.01 else dcur)
    mx = d.max(); cf = cell_field(d)
    if t1 is None and mx > 0.5: t1 = u
    if t95 is None and mx >= 0.95: t95 = u
    if trad is None and (cf[act & (rmin > 1.0)] > 0.9).any(): trad = u
    if t1b is None and cf[~band & act].max() > 0.5: t1b = u
    if t2 is None and cf[ed].max() > 0.9:
        lab, _ = label((cf > 0.9) & act, structure=np.ones((3, 3))); hit = set(np.unique(lab[rim])) & set(np.unique(lab[ed])); hit.discard(0)
        if hit: t2 = u
    if tb is None and len(rims) > 1 and not a.half:
        lab, _ = label((cf > 0.9) & act, structure=np.ones((3, 3))); hs = [set(np.unique(lab[r])) - {0} for r in rims]
        if set.intersection(*hs): tb = u
    elif tb is None and a.half and len(rebars) > 1:
        lab, _ = label((cf > 0.9) & act, structure=np.ones((3, 3))); sl = np.zeros((n, n), bool); sl[n // 2:n // 2 + 2] = True
        rr_ = [rims[k] for k, r in enumerate(rebars) if r[0] > L / 2][0]
        if (set(np.unique(lab[rr_])) & set(np.unique(lab[sl & act]))) - {0}: tb = u
    log.append((u, mx, it + 1)); print(f"u={u:.5f} dk_max={mx:.3f} stag={it+1} t={time.time()-t0:.0f}s", flush=True)
    if len(log) % 10 == 0: save()
    if a.stopall and t2 is not None:   # stop when every bar's crack cluster touches a free face (or via cracks to another bar that does)
        lab, _ = label((cf > 0.9) & act, structure=np.ones((3, 3))); el = set(np.unique(lab[ed])) - {0}
        if all((set(np.unique(lab[r_])) - {0}) & el for r_ in rims): tall = u; break
    if t2 is not None and u > t2 + a.cont: break
save()
print("t1:", t1, "t1_out:", t1b, "t2:", t2, "t_bridge:", tb)
