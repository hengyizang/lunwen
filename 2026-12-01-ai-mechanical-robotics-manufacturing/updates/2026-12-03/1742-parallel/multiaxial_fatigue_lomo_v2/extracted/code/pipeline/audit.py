# -*- coding: utf-8 -*-
"""Shared audit rule for the study2 pipeline.

The dataset audit (10_check_defects.py) compares the amplitude stored in every
per-test file with the nominal amplitude encoded in its filename. Twelve records,
all from one source, fail: eleven pure-axial / pure-torsion files of the 5%Cr
work-roll steel store amplitudes at exactly pi/2 times the nominal value (up to
1571 MPa on a steel with UTS 1400 MPa) and one file (2-850) is a constant path
with zero amplitude. These records are kept in the released data and in every
TRAINING set (they are 1% of the pool), but the headline metrics are computed on
the AUDITED evaluation set that excludes them; the as-released metrics are
reported as a sensitivity.
"""
import re
import numpy as np

DEFECT_PATTERN = re.compile(r"^5% chrome work roll steel-[12]-")

def defective_mask(files):
    """boolean array, True for the 12 physically inconsistent records"""
    return np.array([bool(DEFECT_PATTERN.match(str(f).strip())) for f in files])

def audited_mask(files):
    return ~defective_mask(files)
