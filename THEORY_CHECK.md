# THEORY_CHECK.md — S2 independent verification of the supplied derivation

**Role.** The derivations are supplied as ground truth (S2 prompt, verbatim). This file is
a *checker's log*: each equation is re-derived independently and marked **PASS** (the
supplied step is correct and follows) or **FAIL/GAP** (does not follow → flagged
`\needswork` in `theory.tex`, listed as a blocker). **No step was silently corrected.**

**Verdict (summary).** Every load-bearing equation **PASSES**. Zero invented steps. Zero
`\needswork` blockers. Three items are *deferred external cross-checks / stated
approximations* (not derivation gaps; the prompt itself schedules them) and are logged in
§D below so they are not lost.

Convention: `E[·]=⟨·⟩` expectation over the beam ensemble; `Var`, `Cov`, `κ_n` as usual.

---

## A. Dimensional analysis (per quantity)

| Quantity | Expression | Units check | Verdict |
|---|---|---|---|
| `a` | `(13.6 MeV/(βcp))² z²/X₀` | `βcp ≡ β·(pc)` is energy ⇒ `13.6MeV/(βcp)` dimensionless (it is the *angle* scale, rad); `z²` dimensionless; `/X₀` ⇒ `length⁻¹`. So `[a]=angle²·length⁻¹` | **PASS** |
| `v=at` | `a·t` | `angle²·length⁻¹ · length = angle²` | **PASS** |
| `κ₂=a⟨t⟩` | `a·fL` | `angle²·length⁻¹·length = angle²` | **PASS** |
| `κ₄=3a²Var(t)` | — | `(angle²·length⁻¹)²·length² = angle⁴` | **PASS** |
| `γ₂=κ₄/κ₂²` | — | `angle⁴/angle⁴ = 1` (dimensionless) | **PASS** |
| `ℓ_int` | `(1/C(0))∫C du` | `(1/1)·length = length` (C(0)=f(1−f) dimensionless) | **PASS** |
| `N_eff` | `f(1−f)L²/Var(t)` | `1·length²/length² = 1` (dimensionless) | **PASS** |
| `⟨t⟩` | `fL` | `length` | **PASS** |
| `b` | `κ_M/t` ⇒ `κ₄^solid/⟨t⟩` | `angle⁴/length` | **PASS** (so `κ_M=bt` is `angle⁴` ✓) |

All dimensional identities in the prompt's "DIMENSIONAL CHECKS" block reproduce. **PASS.**

---

## B. Per-equation algebraic verification

### B1 — Gaussian scale-mixture cumulants (point a)  — **PASS**
`X|v ~ N(0,v)` ⇒ `E[X²|v]=v`, `E[X⁴|v]=3v²`, odd moments 0.
- `κ₂(θ)=E[X²]=E[E[X²|v]]=E[v]`. ✓
- `E[θ⁴]=E[E[X⁴|v]]=3E[v²]`. ✓
- `κ₄(θ)=E[θ⁴]−3(E[θ²])²=3E[v²]−3E[v]²=3(E[v²]−E[v]²)=3 Var(v)`. ✓
- With `v=at`: `Var(v)=a²Var(t)` ⇒ `κ₄=3a²Var(t)`; `κ₂=a⟨t⟩`. ✓
- `γ₂=κ₄/κ₂²=3a²Var(t)/(a⟨t⟩)²=3Var(t)/⟨t⟩²=3 CV²(t)`. ✓
- Homogeneous (`Var(t)=0`) ⇒ `γ₂=0`. ✓

### B2 — Intrinsic floor κ_M(t)=bt linearity (point e)  — **PASS** (+residual carried)
Stationary independent increments along the (thin) path ⇒ the conditional angle is a Lévy
process in path-length; for such a process `κ_n(t)=t·κ_n^{(unit)}`, hence
`κ_M(t)=κ₄(θ|t)=b t` to first order in `t/X₀`. ✓ (`b` = solid-material unit-length 4th-cumulant rate.)
**2nd-order residual (special-attention item i), verified exactly:** Taylor-expand `κ_M` about `⟨t⟩`:
`κ_M(t)=κ_M(⟨t⟩)+κ_M'(⟨t⟩)(t−⟨t⟩)+½κ_M''(⟨t⟩)(t−⟨t⟩)²+…`
`⇒ ⟨κ_M(t)⟩−κ_M(⟨t⟩)=½κ_M''(⟨t⟩)Var(t)` (the linear term vanishes in expectation). ✓
This is **exactly** the prompt's residual `≈½κ_M''(⟨t⟩)·Var(t)`; it is `∝Var(t)` and vanishes
iff `κ_M''=0` (linearity). Carried as a flagged subtraction systematic, not dropped.

### B3 — Law of total cumulants for κ₄ with the floor (point e)  — **PASS**
Conditional: `κ₁(θ|t)=0`, `κ₂(θ|t)=v(t)`, `κ₃(θ|t)=0`, `κ₄(θ|t)=κ_M(t)`.
Direct (most transparent) route, `θ` zero-mean:
- `μ₄(θ|t)=κ₄(θ|t)+3κ₂(θ|t)²=κ_M(t)+3v(t)²` (identity `μ₄=κ₄+3κ₂²` for any zero-mean law). ✓
- `E[θ⁴]=⟨κ_M(t)⟩+3E[v²]`; `E[θ²]=E[v]`.
- `κ₄(θ)=E[θ⁴]−3(E[θ²])²=⟨κ_M(t)⟩+3E[v²]−3E[v]²=⟨κ_M(t)⟩+3Var(v)=⟨κ_M(t)⟩+3a²Var(t)`. ✓

Cross-check via the general law of total cumulance: with conditional `κ₁=κ₃=0` all
cross-covariance terms (`4Cov(κ₁,κ₃)`, etc.) vanish, leaving the standard reduction
`κ₄(θ)=E[κ₄(θ|t)]+3Var(κ₂(θ|t))=⟨κ_M(t)⟩+3Var(v)`. **Agrees with the direct route.** ✓

### B4 — κ₄ additivity over independent scatterers (point b, RESULT 3)  — **PASS**
`θ_meas=θ_target+θ_tel+θ_air`, mutually independent ⇒ cumulants add:
`κ_n(θ_meas)=κ_n(θ_target)+κ_n(θ_tel)+κ_n(θ_air)`. ✓ (Standard: cumulant of a sum of
independents = sum of cumulants.) **Excess kurtosis does NOT add** — `γ₂=κ₄/κ₂²` is a ratio
of two additive quantities, hence not itself additive. ✓ (This is the reason the analysis
lives in cumulant space, not kurtosis space — confirmed correct.)

### B5 — κ₄-subtraction identity (point b, RESULT 3)  — **PASS**
`Δκ₄ ≡ κ₄(struct) − κ₄(solid@⟨t⟩)`, both through the same telescope+air.
- (i) `κ₄(θ_tel⊕air)` identical in both runs ⇒ cancels in the difference. ✓
- (ii) Floor: structured `⟨κ_M(t)⟩`; solid control deterministic `t=⟨t⟩` ⇒ `κ_M(⟨t⟩)`.
  Linearity (B2): `⟨κ_M(t)⟩=b⟨t⟩=κ_M(⟨t⟩)` identically ⇒ cancels to first order. ✓
- Solid control geometric term: `Var(t_solid)=0` ⇒ `3a²Var(t_solid)=0`. ✓
- `Δκ₄=[⟨κ_M(t)⟩+3a²Var(t)]−[κ_M(⟨t⟩)+0]=3a²Var(t)`. ✓
Material consistency: same `b` for both (identical solid phase; voids contribute zero floor),
and `b=κ₄^solid/⟨t⟩` is the self-consistent calibration of the solid control. ✓

### B6 — Mean and the triangular-weight Var(t) identity (point c)  — **PASS**
- `⟨t⟩=∫₀^L⟨χ⟩dz=fL`. ✓
- `Var(t)=⟨(∫₀^Lχ dz)²⟩−⟨t⟩²=∫₀^L∫₀^L C(z,z') dz dz'`. ✓ (`C=Cov(χ(z),χ(z'))`.)
- Stationarity `C(z,z')=C(u)`, `u=z−z'`. Change of variables: for fixed `u∈[−L,L]` the
  Lebesgue measure of `{(z,z')∈[0,L]²: z−z'=u}` is `(L−|u|)`, giving
  `∫₀^L∫₀^L g(z−z')dz dz'=∫_{−L}^{L}(L−|u|)g(u)du`. ✓
  ⇒ `Var(t)=∫_{−L}^{L}(L−|u|)C(u)du=2∫₀^{L}(L−u)C(u)du` (C even). **EXACT, finite L.** ✓
- `C(0)=Var(χ)=f(1−f)` (Bernoulli indicator, mean f). ✓
- `ℓ_int≡(1/C(0))∫₀^∞C(u)du=(1/(f(1−f)))∫₀^∞C(u)du`. ✓ (definition)

### B7 — N_eff exact definition + shape law (point c, RESULT 2)  — **PASS**
- `N_eff≡f(1−f)L²/Var(t)` (definition). ✓
- `γ₂=3Var(t)/⟨t⟩²=3Var(t)/(fL)²`; substitute `Var(t)=f(1−f)L²/N_eff`:
  `γ₂=3 f(1−f)L²/(N_eff f²L²)=3(1−f)/(f N_eff)`. ✓
- `Δκ₄=3a²Var(t)=3a²f(1−f)L²/N_eff`. ✓
- `γ₂∝N_eff⁻¹` ⇒ predicted log-log exponent of `Δκ₄`(or `γ₂`) vs `N_eff` is **−1**. ✓

### B8 — Many-cell limit `N_eff=L/(2ℓ_int)` (point c)  — **PASS**
`L≫ℓ_int`: over the `~ℓ_int` support of `C`, `(L−|u|)≈L`, so
`Var(t)≈L∫_{−∞}^{∞}C(u)du=2L∫₀^∞C(u)du=2 f(1−f) ℓ_int L`. ✓
`⇒ N_eff=f(1−f)L²/(2f(1−f)ℓ_int L)=L/(2ℓ_int)`. ✓

### B9 — (d1) Extruded/binary cell, EXACT N_eff=1 + factor-of-2 note (special-attention item ii) — **PASS**
`χ(r⊥,z)=χ(r⊥)` ⇒ `t=L·Bernoulli(f)`.
- `⟨t⟩=fL`; `Var(t)=L²·f(1−f)`. ✓
- `γ₂=3Var(t)/⟨t⟩²=3L²f(1−f)/(f²L²)=3(1−f)/f`. ✓
- `N_eff=f(1−f)L²/(L²f(1−f))=1` **(EXACT)**. ✓
- **Factor-of-2 consistency note verified:** here `C(u)=f(1−f)` constant over the target
  `|u|≤L` ⇒ `ℓ_int=L`, so the *asymptotic* `L/(2ℓ_int)=½` — which **disagrees** with the
  exact `1`. Correctly attributed: `L≫ℓ_int` *fails* (here `ℓ_int=L`), so the asymptotic
  form is out of regime. The exact `N_eff≡f(1−f)L²/Var(t)` is primary and gives `1`;
  `L/(2ℓ_int)` is its many-cell asymptote only. ✓ **No error — the two are consistent once
  the regime of validity is respected.**

### B10 — (d2) Exponential-chord / telegraph finite-L Var(t) + both limits (special-attn item iii) — **PASS**
`C(u)=f(1−f)e^{−|u|/λc}`, `λc=ΛsΛv/(Λs+Λv)=1/(1/Λs+1/Λv)`, `f=Λs/(Λs+Λv)`.
- `ℓ_int=(1/(f(1−f)))∫₀^∞f(1−f)e^{−u/λc}du=∫₀^∞e^{−u/λc}du=λc`. ✓
- Finite-L variance — carried the integral independently. With `I≡∫₀^L(L−u)e^{−u/λc}du`:
  `∫₀^L L e^{−u/λc}du=Lλc(1−e^{−L/λc})`;
  `∫₀^L u e^{−u/λc}du=−Lλc e^{−L/λc}+λc²(1−e^{−L/λc})`;
  `I=Lλc(1−e^{−L/λc})−[−Lλc e^{−L/λc}+λc²(1−e^{−L/λc})]=Lλc−λc²(1−e^{−L/λc})`.
  `⇒ Var(t)=2f(1−f)·I=2f(1−f)[Lλc−λc²(1−e^{−L/λc})]`. ✓ **Matches the supplied form.**
- `L≫λc`: `e^{−L/λc}→0`, `Var(t)→2f(1−f)(Lλc−λc²)≈2f(1−f)Lλc` ⇒ `N_eff→L/(2λc)`. ✓
- `L≪λc`: expand `1−e^{−L/λc}=L/λc−L²/(2λc²)+L³/(6λc³)−…`
  `⇒ Var(t)=2f(1−f)[L²/2−L³/(6λc)+…]=f(1−f)L²[1−L/(3λc)+…]→f(1−f)L²` ⇒ `N_eff→1`. ✓
  Interpolates correctly to the extruded limit (B9). ✓
- **λc parametrization (item iii):** the two-state Markov (telegraph) process has switch
  rates `1/Λs` (solid→void), `1/Λv` (void→solid); its autocovariance decays at rate
  `1/Λs+1/Λv`, i.e. correlation length `λc=1/(1/Λs+1/Λv)=ΛsΛv/(Λs+Λv)`, and stationary
  solid fraction `f=Λs/(Λs+Λv)`. This is the **standard Pomraning/Levermore binary
  stochastic-media telegraph parametrization** and is internally exact. ✓
  *(External numerical match to Kiedrowski–Vu's transit-length cumulants is the
  prompt-scheduled E1/S4 cross-check — see §D, item D2. Not a derivation gap.)*

### B11 — (d3) Gyroid/TPMS suppression chain (point d3)  — **PASS** (inference) / premise is a S4 measurement
`C(u)=S₂(uẑ)−f²`, `S₂`=two-point both-in-solid. `C(0)=S₂(0)−f²=f−f²=f(1−f)` ✓
(consistent with B6, since `S₂(0)=P(point∈solid)=f`).
Inference chain is valid: *if* `S₂` along `ẑ` oscillates (decaying) for a smooth periodic
TPMS, the `±` lobes partially cancel in `∫₀^∞C(u)du` ⇒ smaller `ℓ_int` ⇒ larger
`N_eff=L/(2ℓ_int)` ⇒ suppressed `γ₂=3(1−f)/(fN_eff)`. Each implication follows monotonically. ✓
**Premise** (`S₂` oscillates) is a geometric *prediction*, to be measured by the S4
ray-tracer — flagged as such, not assumed as a theorem (§D, item D3). When `C` changes sign,
the robust operational quantity is the exact `N_eff≡f(1−f)L²/Var(t)` (always `>0`); the
`ℓ_int`-form is the many-cell proxy.

---

## C. The three numbered results — consistency

- **RESULT 1 (width-invariance lemma):** `κ₂(θ)=a⟨t⟩=afL`. Follows from B1 (`κ₂=E[v]=aE[t]`),
  which depends on `p(t)` *only through its mean* ⇒ topology-independent. **PASS, leading
  order** (constant `a`; the Highland-log `t`-dependence of `a` is the residual that S3's
  "Highland-validation residual" row quantifies — see §D item D1).
- **RESULT 2 (N_eff shape law):** `Δκ₄=3a²Var(t)`, `γ₂=3(1−f)/(fN_eff)`,
  `N_eff≡f(1−f)L²/Var(t)` `= L/(2ℓ_int)` [many-cell] `= 1` [extruded]. **PASS** (B1,B7,B8,B9).
- **RESULT 3 (κ₄-subtraction identity):** additivity + frame/floor cancellation (floor to
  1st order by linearity). **PASS** (B4,B5).

---

## D. Deferred cross-checks & stated approximations (NOT blockers)

These are carried in `theory.tex` as explicit validity flags. The prompt itself schedules
each; none is a gap in the present derivation.

- **D1 — Highland-log weak `t`-dependence of `a`.** `a` carries the slowly-varying factor
  `[1+0.038 ln(t z²/(X₀β²))]`, treated constant at leading order. Effect: RESULT 1 is exact
  only at leading order; the residual is the **Highland-validation residual** (STATE row,
  filled S3 from Geant4 σ_meas vs Highland on the solid slab). *Higher-order, flagged.*
- **D2 — Kiedrowski–Vu numerical cross-check.** The telegraph `p(t)` cumulants (B10) must
  reproduce Kiedrowski–Vu's transit-length `⟨t⟩=fL` and `Var(t)` and their `λc`
  parametrization. Internally consistent here; **explicit numerical match is the E1/S4
  free cross-check** (prompt, point d2).
- **D3 — TPMS `S₂` oscillation premise.** The suppression chain (B11) is valid; its premise
  (oscillatory `S₂` along `ẑ`) is **measured by the S4 ray-tracer** (E1), then tested vs
  Geant4 `Δκ₄`.
- **D4 — 2nd-order floor-subtraction residual.** `½κ_M''(⟨t⟩)Var(t)` (B2). Carried as the
  leading systematic on the `Δκ₄` subtraction; quantified once `κ_M` curvature is measured.

---

## E. GATE 2 status

- Per-equation: **all PASS** (A, B1–B11, C). ✓
- `\needswork` blockers: **none**. ✓
- Invented steps: **zero** (every step traced to the supplied derivation). ✓
- Deferred items D1–D4 are stated approximations / scheduled cross-checks, logged above.

**GATE 2 (math): PASS.** (Remaining gate conditions — `theory.tex` compiles with all symbols
defined; `theory.py` passes the limit-tests — are recorded in STATE.md after their checks.)
