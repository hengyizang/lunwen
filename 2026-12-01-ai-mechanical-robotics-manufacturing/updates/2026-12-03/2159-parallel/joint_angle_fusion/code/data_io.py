# Reads the de-identified package files into the recording dictionary used by the analysis scripts.
# Paths: the package root is the parent folder of code/ unless SENSORS_FUSION_DATA is set;
# results are written to <package root>/results unless SENSORS_FUSION_OUT is set.
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('SENSORS_FUSION_DATA', os.path.dirname(HERE))
OUT = os.environ.get('SENSORS_FUSION_OUT', os.path.join(DATA, 'results'))
os.makedirs(OUT, exist_ok=True)
SIDE = {'L': 'LEFT', 'R': 'RIGHT'}


def load_T(classes=('valid',)):
    """Dictionary keyed by ('<JOINT> <SIDE>', '<code>_<joint>_<side>') with, per recording:
    joint ('Knee'/'Shoulder'/'Elbow'), part (participant code), side, t (s), o / a / i (OMC / MMC / IMU angle, deg),
    w (inside the OMC movement window), anc (rest-level percentiles of o, a, i used by the stress test), cls.
    Only samples where all three angles exist are kept, as in the analysis."""
    R = pd.read_csv(os.path.join(DATA, 'recordings.csv'))
    R = R[R['class'].isin(classes)].sort_values(['code', 'joint', 'side'])
    T = {}
    for _, r in R.iterrows():
        rid = f'{r.code}_{r.joint}_{r.side}'
        S = pd.read_csv(os.path.join(DATA, 'signals', rid + '.csv'))
        S = S.dropna(subset=['omc_deg', 'mmc_deg', 'imu_deg'])
        joint = r.joint.capitalize(); pc = 95 if joint in ('Knee', 'Elbow') else 5
        o, a, i = (S[c].to_numpy(float) for c in ('omc_deg', 'mmc_deg', 'imu_deg'))
        T[(f'{joint.upper()} {SIDE[r.side]}', rid)] = dict(
            joint=joint, part=r.code, side=SIDE[r.side], t=S.t_s.to_numpy(float), o=o, a=a, i=i,
            w=S.in_window.to_numpy() == 1, anc=[np.percentile(x, pc) for x in (o, a, i)], cls=r['class'])
    return T
