#!/usr/bin/env bash
# build_arxiv.sh -- assemble a self-contained arXiv source tarball from paper/.
#
# The output (submission/arxiv_submission.tar.gz) is REGENERABLE and gitignored
# (.gitignore SUBMISSION/). This script is the source of truth for how it is built.
# It rewrites \graphicspath from ../figs/ to figs/, ships the FROZEN main.bbl (so
# arXiv does not re-run bibtex), and includes only the 11 referenced figures.
#
# Usage:  bash tools/build_arxiv.sh            # builds + test-compiles the tarball
set -euo pipefail
cd "$(dirname "$0")/.."
ROOT="$(pwd)"
PAPER="$ROOT/paper"
OUT="$ROOT/submission"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

# main.bbl must exist and be current -- build the JINST PDF first if missing.
if [ ! -f "$PAPER/main.bbl" ]; then
  echo "== main.bbl absent; running make pdf to generate it"
  make -C "$PAPER" pdf >/dev/null
fi

mkdir -p "$STAGE/sections" "$STAGE/figs"
# main.tex: rewrite graphicspath ../figs/ -> figs/ for the flat tarball layout.
sed 's|{{../figs/}}|{{figs/}}|' "$PAPER/main.tex" > "$STAGE/main.tex"
cp "$PAPER"/sections/*.tex "$STAGE/sections/"
cp "$PAPER/jinstpub.sty" "$PAPER/JHEP.bst" "$PAPER/main.bbl" "$STAGE/"   # NO references.bib: arXiv uses the frozen .bbl
# only the figures actually \includegraphics'd (excludes fig_pipeline.pdf).
for f in $(grep -rhoE "includegraphics\[[^]]*\]\{[^}]*\}" "$PAPER"/sections/*.tex \
            | grep -oE "\{[^}]*\}" | tr -d '{}' | sort -u); do
  cp "$ROOT/figs/$f" "$STAGE/figs/"
done

# Test-compile standalone the way arXiv does: pdflatex passes, no bibtex.
export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:$PATH"
( cd "$STAGE" && for i in 1 2 3; do
    pdflatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null 2>&1
  done )
if grep -qE "LaTeX Warning: Reference|Citation .* undefined" "$STAGE/main.log"; then
  echo "!! standalone compile has undefined refs/citations -- aborting"; exit 1
fi
pages=$(grep -oE "main.pdf \([0-9]+ pages" "$STAGE/main.log" | tail -1)
echo "== standalone compile clean: $pages, 0 undefined refs"

mkdir -p "$OUT"
tar --disable-copyfile -czf "$OUT/arxiv_submission.tar.gz" \
  -C "$STAGE" main.tex main.bbl jinstpub.sty JHEP.bst sections figs
echo "== wrote $OUT/arxiv_submission.tar.gz ($(tar -tzf "$OUT/arxiv_submission.tar.gz" | grep -vcE '/$') files)"
