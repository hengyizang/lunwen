# -*- coding: utf-8 -*-
"""v5 audit rule (IJF revision): 15 physically inconsistent records.
The 12 5%Cr records of the v4 audit (11 stored at pi/2 x nominal, 1 zero amplitude)
and 3 SNCM630 records (R01-R03) whose strain amplitudes are stored in percent."""
import re
import numpy as np

DEFECT_PATTERN = re.compile(r"^5% chrome work roll steel-[12]-")
REVISION_DEFECTS = {"SNCM630-R01.csv", "SNCM630-R02.csv", "SNCM630-R03.csv"}


def defective_mask(files):
    return np.array([bool(DEFECT_PATTERN.match(str(f).strip())) or str(f).strip() in REVISION_DEFECTS
                     for f in files])


def audited_mask(files):
    return ~defective_mask(files)
