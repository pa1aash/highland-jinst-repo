# FLAGGED_FOR_REVIEW — pod run (2026-07-16)

Per the run spec's design note, genuine undefined cases are flagged here rather than
improvised around.

## FLAG 1 — Stage-6 credential mechanism did not exist as specified (RESOLVED by user choice)

**What the spec said:** "locate the local machine's existing Claude Code credentials
(~/.claude or ~/.config/claude) and copy them to the pod via scp ... a disclosed default,
not a question to pause on."

**What is actually true:** this Mac stores Claude Code credentials in the **macOS Keychain**
(service `Claude Code-credentials`), not as a file. There is no `~/.claude/.credentials.json`
and no `ANTHROPIC_API_KEY` in the environment. So the "scp a file" rule had no file to act on.
Honoring the intent would have required actively extracting the OAuth secret from the Keychain
and writing it onto a rented, public-IP pod — a hard-to-reverse security exposure the
pre-specified rule did not cover (a genuine "case with no matching rule").

**Resolution:** I did NOT extract or copy any credential. I surfaced the fork; the user chose
**"SSH-orchestrate, no creds"**. Consequences vs the original design:
- No pod-side autonomous Claude Code agent; no credentials on the pod.
- The local session drives the Geant4 compute on the pod over SSH (resumable, tmux) and does
  the manuscript integration + honest branches locally, under review.
- The run is therefore NOT fully unattended in the pod-agent sense; the scientific outcome
  (Tasks 5/3/diamond/A-MAX/B-MAX + honest branches + manuscript updates) is unchanged.

## Build gate (Stages 3–5) — PASSED (not a flag; recorded for provenance)
- conda-forge `geant4=11.3.2` installed on linux-64; `Geant4Config.cmake` found.
- `mcs_sim` built clean with no CMakeLists changes (conda Geant4 has ui_all/vis_all).
- Smoke test: 8k protons, PLA 4 mm slab, 200 MeV → non-NaN `kinks` ntuple, tpla=4.0005 mm,
  θ widths ~15–17 mrad. uproot-readable. Physically correct.

## FLAG 2 — FLOOR-3FORM: PCHIP spline marginally exceeds the 1% robustness gate (Task 5)

The scaffold's binary >1% rule tripped: the periodic mean k_eff shifts by **+1.04%** at 200 MeV
under a non-parametric monotone (PCHIP) spline floor form (it is +0.41% under a cubic, and
+0.48% under the spline at 500 MeV). Per the honest-branch rule I did NOT write a false
"robust to <1%" claim. Judgment applied: +1.04% is comparable to the ±0.01 per-config closure
uncertainty already quoted, so the floor does not carry the periodic signal — §8.2 now states
the ACTUAL numbers (cubic <0.5%, spline ~1%) honestly, and `data/analysis/floor_thirdform.md`
holds the full comparison. Reviewer call: accept the honest ~1% statement, or tighten to the
polynomial-only (<0.5%) result if the spline is deemed an inappropriate floor model.

(Further flags, if any compute/analysis case turns out genuinely undefined, are appended below.)
