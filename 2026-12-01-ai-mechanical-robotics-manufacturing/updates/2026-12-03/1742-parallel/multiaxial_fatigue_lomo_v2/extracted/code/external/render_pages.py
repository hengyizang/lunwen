# Render selected PDF pages (1-based) to PNG. Usage: python -I render_pages.py <pdf> <out_dir> <prefix> <zoom> <page> [<page> ...]
import os
import sys

import fitz

pdf, out, prefix, zoom = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
os.makedirs(out, exist_ok=True)
doc = fitz.open(pdf)
for p in [int(x) for x in sys.argv[5:]]:
    pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
    fn = os.path.join(out, "%s_p%03d.png" % (prefix, p))
    pix.save(fn)
    print(fn, pix.width, pix.height)
