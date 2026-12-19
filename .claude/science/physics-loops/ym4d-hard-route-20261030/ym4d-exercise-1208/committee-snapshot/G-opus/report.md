# Phase G report (Opus synthesizer): what the bake-off settles, where the committee agrees, what runs next

Written 2026-12-05 by the Phase G synthesizer (Claude Opus 5.5, laptop subagent). I did not open `committee/codex-G/`, so this answer is independent of the Codex Phase G answer. The briefs and their order are in `index.md`.

## 0. Provenance and labels

- Record: `~/ym4d-lead/clone` at `669ff2347`. That commit adds row 2222, a reading row. The lead found no relevance of OpenAI's monopole preprints (ARGUED by the lead).
- Read in full or by the sections named:
  - the notes of rows 2198, 2204, 2211, 2212 and 2218;
  - row 2200 L9-185;
  - row 2203 L19-60 and L691-800;
  - row 2205 sections 0-2 and 7-8;
  - row 2209 L8-56 and L125-133;
  - row 2220 L10-31 and L268-277;
  - row 2078's note `gap-p4-band-carbon.md` L91-152 and L256-296;
  - row 2082's check of it, `gap-p4-band-carbon-check-astra62.md` L52-135;
  - both Phase F syntheses.
- For rows 2199, 2201, 2202, 2206, 2207, 2208, 2210, 2213, 2214, 2215, 2216, 2217, 2219 and 2221 I read the FINISH row and the note's RESULT line. For 2202 and 2208 I also read their source tables.
- Labels:
  - CITED: a file and line, or a FINISH row.
  - CHECKED: I compared the claim with the primary file.
  - ARGUED: my reasoning, not a proof.
  - RECALLED: from memory, not re-read.
  - "Both providers": an Anthropic note and an OpenAI note reached the same statement by different derivations. That is independent agreement, not a line-by-line check (FINISH rule 7).
  - Unless I say otherwise, no second model has checked a result.
- Authors:
  - OpenAI, Codex gpt-6.2-astra max: 2199, 2200, 2201, 2203, 2204, 2211, 2212, 2213, 2216, 2217.
  - Claude Fable 5.2 high: 2198, 2205, 2218.
  - Claude Opus 5.5 high: 2202, 2206, 2207, 2208, 2209, 2210, 2214, 2215, 2219, 2220, 2221.

## 1. Result

1. No band endpoint moved, and no row claims a move. The strong endpoint stays at 0.8160 (FINISH yardstick).
2. Every first unproved step of the 24 rows is one statement in different forms: control of the SU(2) Wilson measure where the effective coupling is of order one, at a fixed physical size.
   - The engine meets it as its interacting remainder and its exit.
   - The neutral half meets it as its low-energy term.
   - The strong side meets it as entry.
   - The carry meets it as two-observable universality.
   - The rows priced everything else.
3. Settled at Gaussian order, by both providers:
   - The long step has the full one-loop rate.
   - Its response must reach about the parent height.
   - A doubling that ends at a cube, and a tall slab, miss the threshold.
   - Long steps with spatial side at least the height are needed.
4. Settled for the 2D template, by both providers:
   - OpenAI's argument is sound as read.
   - Its closure class is a Gibbs-averaged positive-excess class.
   - The gain is the non-Abelian bracket term, which U(1) and O(2) lose.
5. The record holds one worked proof that crosses an order-one coupling window: OpenAI's 2D O(4)/O(3) induction.
   - It carries upper bounds only.
   - Its variance lower bound comes from an exact Ward identity through a Cauchy-Schwarz quotient.
   - Nobody has tried its 4D port.
   - Both Phase F decision rules, applied to these results, send the engine there (C9).
6. The port has three open steps, one brief each: `long-step`, `short-step` and `exit`.
   - Rule 12 requires three cross-provider checks before briefs lean on Anthropic-only results: `check-twist`, `check-junction` and `check-wide`.
   - `lit-crossover` covers the literature for the new path.
   - `coupling-window` follows its check.

## 2. What the results settle

### 2.1 Engine: the one-wall stiffness

Object (CITED, `gap-p4-band-carbon.md` L91-104, L131-150): on the slab of height d and spatial torus side n, one wall's direction-1 spatial links are set to exp(θX). H_1w is (d/n³) times the θ-curvature of −log Z at θ = 0.

Proved and checked (row 2082, a Codex check of row 2078):
- the bare start H_1w ≤ β at height one;
- the vanishing first derivative;
- the exact sewing identity (3.6).

Composition (row 2078 Theorem 5.2, corrected in row 2082 section 5): long steps on one fixed spatial box at net rate κ > (2/3)g1, plus an exit and a UV carry, give CubicSeedAlong.

Settled at Gaussian order (both providers, unchecked):
- **E1. Full rate.**
  - The best leading long-step fraction on n ≥ bd is 1 (2212 L465).
  - The Gaussian ceiling's doubling slopes approach g1 = 0.37151 from above (2218, numerical).
- **E2. Range.**
  - Radius 4h+6 keeps at least 1 − [2/(9π) + 1/128]/(g1 log 2) = 0.695 in the wide-doubling limit (2212 (16a), PROVED by its author; I recomputed the number).
  - Range 3d keeps 0.76-0.78 (2198, numerical and ARGUED).
  - No range below c*·d works, with c* = 0.7122 b/log b (same source).
  - Range 2d is undecided: 0.647-0.676 at b = 3 (same source).
- **E3. Geometry.**
  - A doubling that ends at a cube has exact limiting gain below 13/80, which is under (2/3)g1 log 2 = 0.1717 (2212 (16c)).
  - The cube value lies about 0.42 above the wide value (2218 section 9, numerical).
  - Tall slabs fail through the constant sector 4h³/(5n³) (2212 (18); 2218 section 9).
  - So the fixed-box recurrence needs n ≥ h and long steps.
  - The last step needs ratio s ≥ 27-28 as η0 → 0, or s ≥ 88-89 at η0 = 1/12, so r0 ≥ 2 at L = 13 (2218 section 9, ARGUED from Gaussian numbers).
  - Row 2078's Theorem 5.2 leaves r0 free, so its statement survives. Row 2082 item 5 with ratio 2 does not.
- **E4. Bracket.**
  - For SU(2) the first θ-derivative vanishes pointwise (2218 Lemma 1).
  - For U(1) it does not, every gain term vanishes, and H ≤ β holds (same source).

Open:
- **E5. No interacting decrement at any height D ≥ 2.**
  - Proved range d* = 1; proved net gain 0 (2218).
  - Row 2212's conditional (CHECKED, L429-450): a bound (21), R^U ≤ C0 + ε g1 log h with ε < 1/3, on 2 ≤ h ≤ β^γ and even n ≥ h, gives H_1w ≤ β − (1 − ε) g1 log h + C.
  - Row 2218 needs the one-point terms of its Theorem B to relative accuracy o(D⁻³), uniformly in n. Its power count stops near D ~ β^(1/4).
  - Even β E|Im E|² ≤ Ct is open.
- **E6. Second cut.**
  - With cut-fixing fields, the matched-pin gain is a tautology (2218 section 7, PROVED by its author).
  - A response that decreases must move the cut. It then meets an interface commutator term that fails the flat-wall premise (ARGUED).
  - In 2D the reflected matched-pin gain averages to zero (2204). Both providers.
- **E7. Reach.**
  - A result up to D ≤ β^γ saves only order log β against a start of order β (codex-F consensus).
  - The step lemma must hold on a class of measures the step reproduces. No 4D class has been proposed.

### 2.2 The 2D template

- **T1. Sound as read, with corrections.**
  - Codex proved the chain from OpenAI's cited estimates (2200).
  - Opus re-derived the O(4) long step and checked the O(3) carry (2219): bound 64⁻¹·2^(−2^k); size loss λ < 2 − υ/2, which is λ < 3/2 in 4D.
  - Row 1009's phrase "log-concave-in-p-type density" is false (2219).
  - OpenAI's (3.28) and (3.45) were not re-derived by either row. 2219 cites them; 2200 marks them CHECKED against the paper's text.
- **T2. Mechanism** (CHECKED against 2200 L36-125).
  - The stiffness is exactly v|A|² − Var J(A).
  - Var J is bounded below by a Cauchy-Schwarz quotient.
  - The numerator is an exact Ward identity in which the non-Abelian rotation contributes a factor two.
  - The denominator uses only a Hessian upper bound on a good event, moment bounds and a weighted current estimate (3.42).
  - The long step gains (log ℓ)/π − C.
  - The short step gains c_sh·min(v, 1), uniformly down to h ≥ B^(−D).
  - The crossed-term bound (3.45) uses a frequency sum that is bounded only in two dimensions.
- **T3. Closure class.**
  - The positive-excess class under one ambient Gibbs law replaces the bound for all pins.
  - It gives two consecutive O(4) long steps (2204).
  - It transfers with tolerance loss 8BL^(q+2) per step (2215).
  - Signed-mean and first-law-only premises fail (2204; 2215 gives a finite ferromagnet, Lean replayed). Both providers.
- **T4. Controls.** O(2) loses the bracket numerator (2204, 2215).
- **T5. What 4D must supply** (2204 L210; 2200):
  - a physical twist with a uniform pinned response;
  - integrable moments for rotations and currents;
  - the cost on exceptional parents. In 2D the crude bound H_Q ≤ bI pays it. In 4D the record has only H(D) ≤ β + (8/3)D²(D²−1)(9 log β + 40) (2218 Proposition F);
  - an exit. The 2D exit uses ferromagnetic correlation inequalities (2219 (c)).
- **T6. The physical twist exists** (ARGUED from 2218 section 9).
  - The one-wall twist is a global rotation of the wall-to-wall transporter, an SU(2)-valued field on the 3D wall.
  - Its rotation algebra is the left rotation of the O(4) template.
  - But 3D is the dimension where O(4) orders at large stiffness. So (3.45) is where a 4D port can fail, and a 4D short step must use gauge structure that a 3D O(4) model lacks.

### 2.3 Neutral half and consumers

- **N1. The entrance is checked.**
  - Φ_2(D) = 16 log Z(D⁴) − log Z((2D)⁴) ≤ 1/100 on the full untwisted torus gives CubicSeedAlong after a fixed number of doublings.
  - Proved by Codex in row 2080. Checked by Opus in row 2206: HOLDS for β ≥ 0, D ≥ 3, full Z only.
  - Row 2206: "a looser number, not an easier problem".
  - Row 2214 adds a purity route at Q = 512 (unchecked).
- **N2. The UV parts cost o(τ).**
  - Specified pieces cost 3τ/32 and leave τ/32 (2199).
  - High spin, tail, compression and pinning are o(τ) (2211).
  - Row 2214's split agrees. Both providers.
- **N3. What is left is the low-energy term.** Each row names it differently:
  - L_J in 2211's (7);
  - (19) and (21) in 2199;
  - R-E in 2214;
  - far-apart off-diagonal blocks in 2203 (near pairs carry at most e^(−cn³), PROVED);
  - λ1/λ0 through a periodic cylinder in 2209;
  - (15) in 2216;
  - (15) in 2213;
  - (18) and (16) in 2217.

  Each is the gap at physical size. Rule 13(d) forbids separate reformulation rows.
- **N4. Counting and absolute values do not fit the budget.**
  - Sector counting costs q⁴ log 8 (2211).
  - Absolute plaquette differences miss by (12a) (2213).
  - Absolute fine-support estimates fail on bent tubes (2217).
  - Which multiplicity dominates is undetermined (2211 (13)).
- **N5. Blind spots.**
  - A massless spectator keeps the wall response and adds at least (q⁴ − q²)D² log(3/2) to the defect, so no wall-only exit holds in product-closed classes (row 2076 item 2, cited in row 2082 section 4).
  - Excited wall singlets exist at every β > 0 (same place).
  - Rows 2210 and 2214 agree. Both providers.
  - Purity does not imply pressure (2214).

### 2.4 Positivity, frustration, junction

- **P1. Frustration.**
  - Frustrated cubes have density at least e^(−144β)h*/16 at every finite β (2210 Lemma CF).
  - A single cube defeats uniform ferromagnetic relifting (2213). Both providers.
  - No GKS or FKG structure holds in any variable set on file.
- **P2. Positivity alone gives no gap.** U(1) has termwise character positivity and a massless phase (2210 Lemma U1C).
- **P3. Junction.**
  - The cell operator is positive, so signed sums over invariant channels give no saving in reflection-symmetric amplitudes (2205 Lemma 2).
  - The circle-junction kernel is a positive-definite Gram matrix (2209).
  - The junction weighs 1.85× the product of two paths at β = 2; 4D U(1) does as well (2205).
  - The row-1948 twin shares every finite-collar amplitude (2205; ARGUED from cited limits).
  - These are Anthropic-only results, and the scopes differ:
    - Row 2209 excludes the 4D exterior, where 6j weights can be negative.
    - Row 2205 claims transfer to any reflection-positive blocked action.
  - Rule 12(g) keeps the route alive until `check-junction` reports.

### 2.5 Strong and weak sides

- Row 2194's effective-action KP class holds (row 2197 check), and entry into it contains the whole crossover.
- Row 2195's twin enters only with |β| ≤ 7/10 and ε = 10⁻²²; no source supplies such an action.
- Row 2193 moved no endpoint.
- Both Phase F syntheses treat the class as a terminal lemma.

### 2.6 Wide target

- **W1. D1 is settled by reading** (2208, CITED JW p.6 and p.12 fn 2; matches my memory of the text, RECALLED). The problem asks for:
  - all gauge-invariant local composite fields;
  - a stress tensor and an OPE;
  - short-distance agreement with asymptotic freedom;
  - OS or Wightman axioms with a unique vacuum;
  - a gap on the full Hilbert space.

  A gap on one field's cyclic subspace is not enough. Codex F agrees.
- **W2. D2 points to OpenAI's family.**
  - No common limit is on file: subsequential limits are not unique, and the mesh sets are disjoint (2202).
  - Bridge 2 costs as much as the infrared estimate itself (2202).
  - First open steps: P2, the coupling window, and P3, a thermal-torus spectral step.
  - Codex F's rule points the same way.
  - Anthropic-only, so `check-wide` comes first.
- **W3. Stress words.**
  - The finite word, reflection rule, cost and two-window bound are proved (2221, Lean 4.33.1; 2201, replay blocked).
  - The bare-normalized limiting norm tends to zero (ARGUED).
  - C1-C5 are open.

### 2.7 UV carry and exact blocking

- **U1. The carry.**
  - The signed integral (12) is the original adjacent-cutoff problem, not a reduction (2220).
  - Only the trivial bound exists.
  - A proof needs O(a²) two-observable universality.
- **U2. Exact blocking.**
  - Exact lifts and a straight-sheet price are proved (2217).
  - Absolute estimates fail on bent tubes.
  - The signed (18) is open.
- Both wait for a crossover result. Codex F's rule found no trigger.

## 3. Consensus now

- **C1.** The target is the Jaffe-Witten problem with its full field content, SU(2) first. The crux is field-free. It serves either construction if stated on a coupling window and on all large boxes (2208 L108-110, ARGUED).
- **C2.** The crux is the order-one window at fixed physical size. No route avoids it.
- **C3.** Bare-β increments and lower weak floors do not move the crux.
- **C4.** Engine at Gaussian order: full rate, range about the parent height, long steps, n ≥ h.
- **C5.** All gains in 2D and 4D are non-Abelian; U(1) and O(2) lose exactly that term.
- **C6.** Matched pins give zero average gain.
- **C7.** The 2D template is sound as read. Its closure class is the averaged positive-excess class.
- **C8.** The neutral UV parts are priced. The low-energy term is the gap. Reformulations of it are not progress.
- **C9.** Both Phase F decision rules give the same next engine step.
  - Codex F: "If the only evidence is Gaussian and the proposed averaged hypothesis fails at the second cut, change that hypothesis. A successful spin proof establishes a template."
  - My D3 rule: "An averaged 2D step that holds for O(4), fails for O(2) and reproduces itself under the next cut law gives the engine's closure a template; the long step then starts with its second step stated."
  - The results meet both conditions.
  - So the next probe states the 4D long step on a closure class.
- **C10.** Positivity alone gives no gap, and no ferromagnetic variables are known. The exit must use input that is not closed under spectator products.
- **C11.** The UV carry and exact blocking wait for a crossover result.
- **C12.** Row 2194's class is terminal, not an entry class.

## 4. Disagreement that remains

- **R1. Engine method.**
  - Rows 2212 and 2218 use a variational ceiling. They must then evaluate terms whose leading parts cancel from order D³ to order D, and the power count stops near β^(1/4).
  - The template uses upper bounds plus an exact identity.
  - My view (ARGUED): only the second kind can work near order one.
  - `long-step` leaves the method free and runs a Gaussian GUIDE first.
- **R2. Neutral allocation.**
  - Codex F gave the direct pressure route "an independent way to win". The results gave it no mechanism.
  - I propose the neutral half runs as the exit. The direct lines (2199, 2211, 2213, 2216, 2217) stay repair-eligible.
  - This orders the work; it closes nothing.
- **R3. The exit's hypothesis.** One homogeneous stiffness number versus a class bound. The spectator and coexistence twins argue for more than one number. `exit` tests the models first.
- **R4. Junction scope.** Anthropic-only, with conflicting scopes. Goes to `check-junction`.
- **R5. Target family.** Anthropic-only. Goes to `check-wide`, then `coupling-window`.
- **R6. Short-step timing.** Both Phase F plans put it after the long step. I run it now, in parallel (owner: hardest first). If (3.45) has no 4D analogue, the template route ends at the crossover.

## 5. Next probes

### 5.1 Band lemma in template form

ARGUED; this changes no proved statement. Split at a fixed constant h1:

1. Long step while H ≥ h1, at net rate above (2/3)g1.
2. Short step while ε0 ≤ H ≤ h1: H(s'd) ≤ H(d) − c·min(H(d), 1).
3. Exit below ε0 to the checked entrance.

The short steps cost a cutoff-independent factor in side. In row 2082's carry, the exponent of n_(*,j) is unchanged and so is the tail bound, so the composition survives. This is a short argument by me, unchecked.

### 5.2 Briefs

| Order | Brief | Provider |
|---|---|---|
| 1 | long-step | OpenAI |
| 2 | short-step | Anthropic |
| 3 | exit | either |
| 4 | check-twist | OpenAI |
| 5 | check-junction | OpenAI |
| 6 | lit-crossover | OpenAI |
| 7 | check-wide | OpenAI |
| 8 | coupling-window | either |

### 5.3 What wave A decides

- **`short-step` passes its controls:** the route is live end to end. Run second rounds of `long-step` and `exit`.
- **`short-step` finds K3** (a required input fails in 4D for every class containing the Wilson slabs): stop the template route at the crossover. Write two briefs:
  - a tool brief: a rigorous, finitely parametrized blocking step across the window, as the repair of row 2217's line, on Anthropic;
  - an open brief on the window, with no method named.
- **`long-step` fails its GUIDE:** K3 for that method, then one repair round on the other provider. If it proves no lemma, a second round follows, then 13(c).
- **`exit` finds a model that defeats every hypothesis the induction could deliver:** K1 for stiffness-only exits. The induction must then carry the extra quantity `exit` names.
- **`check-junction`:**
  - confirms: close the junction route within the checked scope;
  - narrows: one repair round on the surviving form, on OpenAI;
  - finds an error: the route reopens.
- **`check-twist` finds an error:** tell the runners of `long-step` and `short-step`.

### 5.4 Proposed kill labels (the lead decides)

| Row(s) | Proposed kind |
|---|---|
| 2218 (dressed flat-wall ceiling) | K3, ARGUED; `long-step` can serve as repair |
| 2204 (signed-mean construction) | K2/K3, repaired in-row |
| 2215 (first-law premises) | K1 |
| 2205, 2209 | K1, pending `check-junction` |
| 2210 | K3 per tool; "positivity alone" K1 by U(1) |
| 2213 | K3 |
| 2214 (direct entrance) | K3 |
| 2216 | K3 |
| 2217 | K3 |
| 2220 | K3, ARGUED |
| 2202 (Bridge 1) | K3, pending `check-wide` |

No kill: 2198, 2199, 2200, 2201, 2203, 2206, 2207, 2208, 2211, 2212, 2219, 2221.

### 5.5 Owner decisions

1. Approve the form in 5.1, or ask for a check of the composition step first.
2. O0 is settled by the problem text. Timing of the wide port: after `check-wide`.
3. Strong side: row 2194's class becomes the exit's terminal form; no bare-β rows.
4. Weak lanes fold into `long-step`.
5. Rule 13(c): `long-step`'s minimum deliverable is set to an interacting lemma at a named coupling.

## 6. The charter's questions after the bake-off

- **Shape:** UV construction (done) → flow of the coupling to order one at fixed physical size (open) → strong coupling (done for bare β ≤ 0.8160). The field content and the composition are bookkeeping.
- **Difficulty:** the order-one window. Every tool on file needs weak coupling, strong coupling, or a hypothesis equivalent to the gap.
- **Route:** the stiffness induction, which has a worked 2D precedent. Briefs 1-3 are its 4D form. If brief 2 closes it, the next route is a tool built for the window.
- **First steps:** wave A.
- **Early signs of a wrong route:**
  - U(1) and O(2) (the bracket);
  - 3D O(4) (dimension);
  - 5D (no logarithm);
  - the spectator;
  - the coexistence twins;
  - the critical-endpoint candidate.
- **Not worth effort now:**
  - bare-β increments and weak floors;
  - neutral reformulations;
  - Gaussian-only screens;
  - the UV carry before a crossover result;
  - release stress words before `check-wide`.

## 7. What I did not check

- I re-derived no proof in the 24 rows. Each "PROVED" is the author's label.
- I read several notes only at their row and RESULT line (listed in section 0).
- I opened rows 1948, 1953, 2076 and 2080 only through quoted passages.
- The 5.1 composition step is mine and unchecked.
- From memory, not read:
  - the critical endpoint (Bhanot and Creutz 1981; Heller 1995);
  - 3D O(4) ordering (Fröhlich, Simon and Spencer 1976).
- I ran no Lean and no numerics.