# A working news-image-20261203 entry (Python 3.13, standard library only):
# the image is the entry.png beside this file, and the program copies it to
# /output/entry.png. The gate takes a whole PNG of at most 1 MiB and
# 1024 by 1024 pixels, and the judge sees exactly the bytes copied.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import sys

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
# Fail loudly if the image ever grows past the gate's limits, so a local
# run shows the problem before the entry is submitted.
size = os.path.getsize(src)
if size > 1048576:
    sys.exit(f"entry.png is {size} bytes, over the 1 MiB gate limit")
shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
