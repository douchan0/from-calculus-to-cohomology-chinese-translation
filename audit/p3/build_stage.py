#!/usr/bin/env python3
"""Build the stage PDF using the workspace's existing book toolchain."""
import argparse
import runpy
from pathlib import Path
from tempfile import TemporaryDirectory

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
options = parser.parse_args()
output = options.output.resolve()
reading = Path(__file__).resolve().parents[2]
if output == reading / "从微积分到上同调.pdf":
    parser.error("choose a separate output path to preserve the baseline")

builder = runpy.run_path(str(reading.parent / "work" / "build_book.py"))
combine = builder["build_combined"]
combine.__globals__["TRANSLATOR"] = "中文译注版 · P3 阶段"
with TemporaryDirectory(prefix="cohomology-p3-") as directory:
    source = combine(pdf=True, intermediate=Path(directory) / "book.md")
    builder["build_pdf"](source, str(output), cached=True)
