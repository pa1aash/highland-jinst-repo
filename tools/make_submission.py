#!/usr/bin/env python3
"""make_submission.py -- assemble SUBMISSION/: the JINST-format PDF, an arXiv-ready
source tarball (comments stripped, .bbl included, builds standalone), figures, and the
cover letters.

Comment stripping: full-line comments are removed; trailing comments of the form
" % ..." (percent preceded by whitespace, followed by whitespace/text) are removed;
a bare line-ending "%" (space suppression) is preserved.
"""
from __future__ import annotations
import os, re, shutil, subprocess, sys, tarfile, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, "paper")
SUB = os.path.join(ROOT, "SUBMISSION")
ARX = os.path.join(SUB, "arxiv")

FIGS = ["fig_geometry", "fig_pipeline", "fig_mechanism", "fig_pt", "fig_validation",
        "fig_width_invariance", "fig_neff_collapse_3energy", "fig_boundary",
        "fig_rocking", "fig_impact", "fig_affordability", "fig_systematics"]


def strip_comments(text: str) -> str:
    out = []
    for line in text.splitlines():
        if re.match(r"^\s*%", line):
            continue
        line = re.sub(r"(?<![\\])\s%\s.*$", "", line)
        out.append(line.rstrip() if line.strip() else line)
    # collapse runs of blank lines left by removed comment blocks
    txt = "\n".join(out)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt + "\n"


def main():
    if os.path.isdir(SUB):
        shutil.rmtree(SUB)
    os.makedirs(os.path.join(ARX, "sections"))

    # cleaned sources; figures flattened next to main.tex for arXiv
    main_tex = open(os.path.join(PAPER, "main.tex")).read()
    main_tex = main_tex.replace("\\graphicspath{{../figs/}}", "\\graphicspath{{./}}")
    open(os.path.join(ARX, "main.tex"), "w").write(strip_comments(main_tex))
    for f in sorted(os.listdir(os.path.join(PAPER, "sections"))):
        if f.endswith(".tex"):
            s = open(os.path.join(PAPER, "sections", f)).read()
            open(os.path.join(ARX, "sections", f), "w").write(strip_comments(s))
    for f in ("jinstpub.sty", "JHEP.bst", "references.bib"):
        shutil.copy(os.path.join(PAPER, f), ARX)
    for f in FIGS:
        shutil.copy(os.path.join(ROOT, "figs", f + ".pdf"), ARX)

    # standalone build test (also produces the .bbl that ships in the tarball)
    env = dict(os.environ)
    env["PATH"] = os.path.expanduser("~/Library/TinyTeX/bin/universal-darwin") + ":" + env["PATH"]
    rc = subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                         "main.tex"], cwd=ARX, env=env,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
    if rc != 0:
        print("FATAL: cleaned arXiv source does not build"); return 1
    log = open(os.path.join(ARX, "main.log"), encoding="latin-1").read()
    bad = [k for k in ("undefined", "Overfull") if k in log]
    print("arXiv-source build: OK" + (f"  (log flags: {bad})" if bad else "  (clean log)"))
    shutil.copy(os.path.join(ARX, "main.pdf"), os.path.join(SUB, "main_jinst.pdf"))

    # tarball (sources + bbl + figures; no build detritus)
    tar = os.path.join(SUB, "arxiv_source.tar.gz")
    keep = {".tex", ".sty", ".bst", ".bib", ".bbl", ".pdf"}
    with tarfile.open(tar, "w:gz") as t:
        for dirpath, _, files in os.walk(ARX):
            for f in sorted(files):
                ext = os.path.splitext(f)[1]
                if ext in keep and f != "main.pdf":
                    p = os.path.join(dirpath, f)
                    t.add(p, arcname=os.path.relpath(p, ARX))
    # clean build detritus from the arxiv dir, keep sources
    subprocess.run(["latexmk", "-C", "main.tex"], cwd=ARX, env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # latexmk -C removes the bbl; regenerate a fresh copy for inspection convenience
    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "main.tex"],
                   cwd=ARX, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for f in ("cover_letter_jinst.md", "cover_letter_nima.md"):
        shutil.copy(os.path.join(PAPER, f), SUB)
    shutil.copy(os.path.join(PAPER, "main_nima.pdf"), os.path.join(SUB, "main_nima_fallback.pdf")) \
        if os.path.exists(os.path.join(PAPER, "main_nima.pdf")) else None
    print("SUBMISSION/ assembled:", sorted(os.listdir(SUB)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
