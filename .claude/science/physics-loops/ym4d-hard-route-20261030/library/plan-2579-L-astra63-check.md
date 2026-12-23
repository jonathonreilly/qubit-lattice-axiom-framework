# Check C of run L (row 2581) · FINISH row 2582

Checker: Claude Opus 5.6, fresh session, not the author (the author is gpt-6.3-astra).
Marked return: `LANE/library/plan-2579-L-astra63.md`, called **L** and cited as L:line; its files are in `LANE/ym4d-plan-2579/L-2581/`.
**PLAN** = `LANE/library/next-plan-2579-astra63.md`. **Check 0** = `LANE/library/next-plan-2579-astra63-check.md`, used at its stated scope and not checked again. **N** = the November source directory.
The estimate the run was asked to prove is written **(L)**; the companion upper estimate is **(U)**. Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED.

## 1. Verdict in brief

1. **No claim of the return fails.** Every displayed result HOLDS at its stated scope, conditional on the statements of N and on the imports listed at check 0:495-505. I found no erroneous step.
2. **(L) is OPEN, and so are (U) and the gap.** The lower bound on late shells is still zero. Each lower number in the return, (4), (22) and (30), contains a quantity that nobody has evaluated and that may vanish.
3. **The strongest new fact works against (L).** If the scalar trace spectrum thins out fast enough near zero mass, condition (12), then \(A_j\le C/t^2\). A gapless vacuum with (12) therefore violates (L), by (14) at L:269-275. I have a second derivation (section 4.2). Nobody has proved or excluded (12).
4. **First unpaid step:** L:555-561, the size of the connected response on late occupied shells. First erroneous step: none.
5. **Kinds.** K1: none. K2: none. K3: three methods, only at the scopes in section 9. K4: applies to ordinary rounds on (L). This file makes the one rule 14(b) check of that use, and it HOLDS.
6. **No repair is eligible under PLAN:190. (U) is not authorized.** The return's exhaustion report HOLDS. A fresh decision under PLAN §3 rule 7 is next.
7. **One wording correction for the record.** L:644 and FINISH row 2581 speak of a "positive" Wilson lower bound. Read "a nonnegative lower bound whose size is not computed". No result changes.

## 2. Sources, integrity, method

- **Read in full:** the return, its brief, all files of `L-2581/`, PLAN, check 0. In N: every file and line range that the return cites. In the lane: the cited parts of rows 2514-T, 2569, 2569-E and 2569-P. Rules: FINISH.md:66-73 and rows 2579-2582, `test-registry.md`.
- **Digests.** All 12 files of the author's receipt and all 26 source digests match the staged copies. Both transcripts printed at L:575-642 equal the logs line by line.
- **Method.** I re-derived every displayed step by hand. Second derivations or separate data exist for the parts named in section 4; for the rest I followed the author's route.
- **Guides** are floating point. Their criteria were written before each run (`check-2582/guides/CRITERIA.txt`). They can refute, never prove. All of them met their criteria.

## 3. Claims

| # | Claim | L lines | Verdict | Scope, and what stays unpaid |
|---|---|---|---|---|
| 1 | Maxwell and photon plus massive sector violate (L) | 15-17 | HOLD | control theories |
| 2 | Weak U(1) as a further control | 17, 533 | OPEN premise | conditional on decoupling, as the return says |
| 3 | Witness, cutoff, profile, order of limits | 19 | HOLD | one selected character; the chosen \(\chi,f\) satisfy PLAN:33 |
| 4 | Failure of (L) on this choice would make this vacuum gapless | 21 | HOLD | this choice only |
| 5 | (2): angular difference equals \(Q(r)\) times stress, up to \(r^2\) and logs | 34-45 | HOLD | fixed output band |
| 6 | (3): the same accuracy in norm | 47-68 | HOLD | fixed band; author's route only |
| 7 | (1): calibration with error \(Cth^2(1+\ell_h)^M\) | 25-30, 70-86 | HOLD | small \(h\), uniform in \(t\ge1\) and \(\epsilon\) |
| 8 | (4): lower bound with signed debt | 88-99 | HOLD | the debt \(I_j(h)\) has no bound |
| 9 | (8), half-commutator and locality | 144-163 | HOLD | even spatial test, odd time weight |
| 10 | (9)-(11), size of one dyad | 165-210 | HOLD | uniform in \(j,\epsilon\) |
| 11 | (5), (6a), (6): error of the compact integral | 105-136, 212-246 | HOLD | (6) may be infinite, and then says nothing |
| 12 | (7): two-sided bound | 137-142 | HOLD | \(b_j(R)\) not evaluated |
| 13 | (12) | 250-255 | not claimed; OPEN | a hypothesis |
| 14 | (13), and (12) implies (14) | 257-275 | HOLD | implication only |
| 15 | (L) would force a gap or divergence of (12) | 275 | HOLD | this witness |
| 16 | (15): adaptive ball with summable norms | 281-300 | HOLD | at least the cube-root radius |
| 17 | Approximation by positive-time words | 302-306 | HOLD | fixed \(j,\epsilon\) |
| 18 | (16), (17), (18) | 308-336 | HOLD | every finite mesh and even period |
| 19 | (19), (20) | 338-361 | HOLD | every real \(\beta\), any cut size |
| 20 | (21), (24) | 363-382, 418-432 | HOLD | same |
| 21 | Phase selection and (22) | 384-406 | HOLD | \(P_j\), \(P_j^{\rm all}\) not evaluated; they may be zero |
| 22 | (23) and the exception count | 408-414 | HOLD | all shells charged; deficit ratio may be one |
| 23 | (25) | 434-438 | HOLD | one link integrated |
| 24 | (26), (27) | 440-480 | HOLD | large \(\beta\), threshold not explicit, box average, any exterior |
| 25 | Consequence of (26) for one sign rule | 482 | HOLD | individual conditioned plaquette pairs only |
| 26 | Gauge divergence identity | 486-490 | HOLD | each slice, exact |
| 27 | Ward example | 493-514 | HOLD | flux equations only: no positivity, no Wilson model |
| 28 | (28) | 518-523 | GUESSED by the author; OPEN | numbers only, no state |
| 29 | (29), and the deficit ratio tends to one on (28) | 525-533 | HOLD | implication |
| 30 | (30) | 535-548 | HOLD | after limits, in the selected Hilbert space |
| 31 | Exhaustion under PLAN §3 rule 3 | 554-561 | HOLD | section 9.4 |
| 32 | Hold (U), no endpoint moved, nothing else discharged | 563 | HOLD | |
| 33 | Description of the kernel files | 565-642 | HOLD | finite algebra only |
| 34 | **(L)** | PLAN:56-61 | **OPEN** | L:555-561 |
| 35 | **(U)** | PLAN:62-66 | **OPEN** | held |
| 36 | **Gap for the witness** | - | **OPEN** | (L), then (U) |

## 4. How the decisive steps were checked

### 4.1 Calibration: (2), (3), (1), (4)

**CHECKED, partly by another route.** The first operators left out in (2) have grade 6. They enter with \(r^{4}\cdot r^{6-8}=r^2\) up to logs, so the exponent 2 is the natural one. The leading term needs the space of labels through grade five with signs \((+,-,+)\) under axis reversals, the swap (1 2) and the swap (3 4) to be a line. The author gets this from linear relations between coefficients. I counted characters over the 64 signed permutations: the multiplicity is exactly 1 (kernel theorem `symmetry_space_is_a_line`; with the trivial character it is 3, a control).

In (3) the bra side is the delicate point. The means of the pair and of its approximation differ by \(O(r^5)\) after normalization. Subtracting them removes every label through grade 3, so the remaining bra coefficients cost logs only. The ket starts at grade 9. The squared norm is at most \(Cr^5z^{-9-L}\) up to logs, which is \(O(r^4)\) for the stated \(\gamma\). HOLD.

The orders behind (1), after the outside factor \(t^4\) and the gains (5.11) at comparison radius one:

| Part | Size | Relative to \(h^2/t^2\) |
|---|---|---|
| rank two | \(t^4\,t^{-2}\,t^{-3}\,h^4\) | \(th^2\) |
| rank four | \(t^4\,t^{-4}\,t^{-1}\,h^6\) | \(th^4\) |
| Taylor rest | \(t^4\,t^{-6}\,h^8\) | \(h^6\) |

(4) is \(\|B\|\ge\mathrm{Re}\langle z_j,B\rangle\) with (1) put in. Its direction is right, and \(m_2(\epsilon)\to1\) at fixed \(j,h\).

### 4.2 The complete response: (6a), (7), (14), by splitting real time

**PROVED here as a second derivation of the case \(R=1\), which is the case that (14) and (29) use.** Keep L's units: \(Q=tP\), \(\Phi=t^4\Theta(0)\), \(\omega=E-a\). For an even test \(h(x)\) and a weight \(\psi(u)\) put
\[
V(\psi,h)=\int du\,d^3x\,\psi(u)h(x)\{\chi(p)[e^{-iau+ib\cdot x}]\}_{p=Q}\,\Phi\,e^{iuQ^0-i\mathbf Q\cdot x}\Phi\Omega .
\]

* (a) If \(\psi\) is odd, then \(V(\psi,h)\) is half the same integral over the commutator \([\Phi(0),\Phi(u,x)]\Omega\). So if \(\psi\) lives in \(|u|\le U\), an even \(h\) with \(h=1\) on \(|x|\le U\) may be inserted or removed freely.
* (b) If \(h\) lives at scale \(L\ge1\), Schwarz in \(x\) and the decay \((1+|A_px-c_pu|)^{-1}\) of the angular wave give at most \(CL^{1/2}L^{3/2}\|\psi\|_1\) times the band norm of \(\Phi\) and the norm of the vacuum vector \(\Phi\Omega\) on the intermediate region.
* (c) If both tests have frequencies at most \(1/U\), then \(0\le E-|q|\le|E-a|+|b-q|\le C/U\). So the intermediate squared mass is at most \(C/U\). Tails lose any power.
* (d) Hence a weight of height \(\beta\) at \(|u|\sim U\) costs at most \(C\beta\,U\cdot U^2\cdot F_jt\,U^{-1}L_j(1/U)=C\beta\,tF_j\,U^2L_j(1/U)\).

The part \(\tau>\sigma\) of (D), space first, has the symbol \(e^{-\sigma\omega}/\omega\) with \(\omega\ge c\epsilon\). Extend it oddly and smooth it below \(c\epsilon\). Its transform \(\psi\) is odd and bounded, and for \(|u|\ge1\) it satisfies \(|u|^r|\psi^{(r)}(u)|\le C_{r,P}(1+\epsilon|u|)^{-P}\), uniformly in \(\sigma,\epsilon\). Split \(u\) by an even smooth partition into \(|u|\le2\) and \(|u|\sim2^k\), \(k\ge1\). The \(k\)-th piece is controlled by (a) and (d). In the first piece insert \(h_1\) (one on \(|x|\le2\), zero beyond 4). Its symbol differs from the Euclidean one, \(\int_\sigma^1e^{-\tau\omega}d\tau\), by a function that is smooth and rapidly decreasing on \(\omega\ge-C\), uniformly in \(\sigma,\epsilon\). Here \(\omega\ge-a\) always. By (b) this difference costs \(CtF_jL_j(1)\). Let \(\sigma\downarrow0\):
\[
\Big\|B_{j,\epsilon}-\int_0^1\!d\tau\!\int h_1(x)(\cdots)\,d^3x\Big\|
\le C_P\,tF_j\sum_{k\ge0}4^k(1+2^k\epsilon)^{-P}L_j(2^{-k}).\tag{C1}
\]
This is (6a) at \(R=1\). It needs no frequency dyads, no growing exponential on the wrong side of the cut and no special taper. The compact integral is the full ball of radius \(t\) plus a region that costs \(CF_j^2\). With (13), (C1) gives (14) and the first half of (29).

For \(R>1\) I re-derived L:212-246 by the author's route. The critical point is the wrong-sign frequencies: \(d\le C\), \(Rd\le C2^l\) and \(T^2=R\) give \((Td)^2\le C2^l\), and \(e^{-c2^{2l/3}}\) beats \(e^{C2^{l/2}}\). HOLD. Section 4 of the return does not depend on \(R>1\) in (6a): at fixed \((j,\epsilon)\) PLAN §5.4 alone supplies a compact integral within any error, so the Wilson numbers in (22), and (30), would survive a fault there. Only the third entry of (22), the one with \(b_j(R)-E_j(R)\), needs (7) at \(R>1\).

**Power check, ARGUED.** For \(\mu((0,x])\le Cx^\kappa\), \(\kappa>4\), the return's steps give \(F_j=O(t^{1-\kappa})\), \(E_j(1)=O(t^{2-2\kappa})\) and \(F_j^2\) of the same order. A leading trace operator of dimension \(4+\omega\) has \(\kappa=1+\omega\), so the bound reads \(t^{-2\omega}\). That is the size dimensional analysis expects for two insertions. The powers \(t^{-6}\) in (14) and \(t^{-8}\) in (29) are therefore of the right order.

### 4.3 The Wilson lower number: (16)-(24)

**CHECKED, second route for (19)-(21).** \(G_{i+1}\) does not depend on the links of slice \(-i\). Hence \(\mathbb E|G_i-G_{i+1}|^2\ge\mathbb E\,\mathrm{Var}(G_i\mid\text{all other links})\). In the spectral measure of the conditional generator \(-\mathcal L_i\) this variance is the mass above zero, \(D_i^{(1)}\) is the first moment and \(\mathbb E|\mathcal L_iG_i|^2\) the second. Cauchy-Schwarz between these three gives (19), once the second moment is bounded by Bochner's formula (Ricci curvature 2, and \(|\nabla^2V|\le24|\beta|\) from six plaquettes per link). (21) and (24) are Bessel bounds for the same variance. So (19), (21) and (24) are three lower bounds of one number.

The selection step is legitimate as ordered. (20) holds before any limit and its left side converges, so upper limits of \(J_*\) stay below \(\|V\|^2\).

**Guide G3, an exactly solvable chain** (one SU(2) link per slice). No violation in 18 cases. Fraction of the exact increment that is kept:

| \(\beta\), mode | (24) | (21) | (19) |
|---|---|---|---|
| 3, \(n=1\) | 0.749 | 0.662 | 0.059 |
| 40, \(n=2\) | 0.520 | 0.512 | 0.045 |
| 200, \(n=1\) | 0.503 | 0.503 | 0.042 |

In this chain the kept fraction tends to a constant at weak coupling, 1/2 for (24) and 1/24 for (19). There the lower number has the same size as the response itself. That makes it a sound inequality and not a cheaper target.

**What it does not separate, ARGUED.** The proofs of (16)-(24) carry over to compact U(1) with circles in place of 3-spheres and zero Ricci curvature. (5)-(15) use the gauge group only through the imports. The late-scale estimates of the return therefore contain no property that separates the SU(2) vacuum from a photon phase. Only (1)-(4) use simple colour, and only at short distance.

### 4.4 The sign test: (25)-(27)

**CHECKED, other data.** Closed forms: \(b_\perp=I_2/(\lambda I_1)\) and \(b_\parallel=1-3b_\perp-(I_2/I_1)^2\) at \(\lambda=\beta H\). The Bessel expansion gives \(\lambda^2b_\parallel\to3/2\), \(\lambda b_\perp\to1\) (kernel theorem `bessel_constants`; the author uses a Gamma density). Guide G1 agrees with direct integration over \(S^3\) to \(4\cdot10^{-13}\).

The energy bound was redone, including Jensen's direction: \(\tfrac\beta2\mathbb E_\beta V\le\log Z(\beta/2)/Z(\beta)\). The counts \(4(s-1)s^3\), \(3(s-1)^2s^2\) and \(m-m'=2s^3-3s^2+1\) are confirmed by listing the box at \(s=3\) and \(s=5\) in the kernel. The two shifts give \(+4k^2/9\) and \(-k^2\) in the centred product, as stated.

Guides G2 and G2b sample the SU(2) Wilson law, with a forward time plaquette and a spatial plaquette on one spatial link:

| Law | \(\beta\langle1-p\rangle\) | \(\beta^2K_e\ge0.02\) | \(\beta^2K_e\le-0.02\) | median error of (27) |
|---|---|---|---|---|
| periodic \(6^4\), \(\beta=8\) | 0.770 | 0.506 | 0.322 | 0.0036 |
| \(\beta=16\) | 0.760 | 0.507 | 0.316 | 0.0017 |
| \(\beta=32\) | 0.749 | 0.507 | 0.312 | 0.0008 |
| \(\beta=64\) | 0.754 | 0.506 | 0.314 | 0.0004 |
| box \(12^4\), \(\beta=12\), frozen Haar exterior | 0.769 | 0.506 | 0.325 | - |

Both signs persist, also with a hostile exterior.

### 4.5 Ward example and (30)

**CHECKED.** \(C\) is transverse, traceless and symmetric under \(k\mapsto p-k\); \(D\) is transverse with the stated trace. This was tested at nine pairs of integer momenta in the kernel (`ward_tensors`) and on shell as polynomial identities: each traced \(D\) is \(m^4/2\), and the rest-frame \(C\) is \(3m^4(\mathbf k\mathbf k^t-|\mathbf k|^2/3)\). The contour shift crosses one pole only, since \(E_m\le\sqrt5<4\) and all other masses exceed 20. The signs of the gauge divergence identity hold for all plaquettes with links in \(\{1,i,j,k\}\) (`gauge_divergence`), and the opposite sign fails (control). In an exchange model with explicit energies the ordered integral averaged over \(n\) equals the covariant exchange propagator to \(10^{-14}\) (G4). That confirms the remark at L:161 that no factor two is missing.

(30) is Pythagoras in the selected Hilbert space after the limits. HOLD.

## 5. The tests named in the brief

| Test | Result |
|---|---|
| Same witness | HOLD. One run, matched refinement, selected character, stress, \(\chi\), \(f\), \(t_*\) (L:19). (12)-(14), (22) and (28)-(30) all speak about these data. No statement about the mixture is used for this vacuum. |
| Order of limits | HOLD. Fixed \((j,\epsilon)\): space, then time. The lower limit in \(\epsilon\) comes after all errors are bounded. In section 4 of the return: mesh, period, station separation, localization, \(\nu\), then \(\epsilon\). |
| Centering | HOLD. Means in (3) differ by \(O(r^5)\); labels through grade 3 drop out on both sides; the fixed centering constants stay in every phase (L:392). |
| Interference | HOLD, and unpaid. (4) carries it as \(I_j(h)\); (6a) and (7) are bounds in norm; (30) splits along \(Z_j\) only after the limits. |
| Positivity | HOLD. (16) is reflection of a finite positive law. No sign is given to a mixed term. |
| Neglected sectors | HOLD. Accounted for: early and late time, far space, dyads down to \(c\epsilon\), wrong-sign frequencies, high energies, mass near zero. The null part vanishes for the trace, and \(\chi\) removes the vacuum. |
| Scale uniformity and constants | HOLD. Constants in (1), (6a), (11), (13) do not depend on \(j,\epsilon\), those in (6a) also not on \(R\), those in (26) not on the exterior or the period. None is numerical. They depend on \(t_*\), the witness, \(\chi\), \(f\), \(B\), \(D\). |
| Direction of comparisons | HOLD. (4), (20)-(22), (30) bound the norm from below; (6a), (13)-(15), (29) bound it from above; (7) does both. (14) is used only against (L). |
| Sparse exceptional shells | HOLD. (23) charges every missed shell with its logarithmic weight. Shells lost through \(e_j\) cost at most \(4\|e\|_2^2\). |
| Photon falsifier | PASS: no mechanism gives a photon a positive late cost. Maxwell has \(\Theta=0\), so (1) and (4) are not available, and (7), (22) and (30) return zero while \(S_j>0\). For a photon next to a massive sector (1) is not available either, because two conserved stress tensors make the symmetry space of (2) two-dimensional. There (14) applies and \(A_j=0\) at late \(j\). |

## 6. Kernel receipts

**Author's files. CHECKED by replay** (Lean 4.36.0, `-j1 -M 4000`, no other Lean process, 80 percent memory free).

- `Lower.lean` equals `L02.source`. The replay exits 0, and its log is identical to `L02.log` byte for byte. It has 20 theorems. Axioms: `cut_counts` none; `taper_slack` propext and Quot.sound; the other 18 propext, Classical.choice, Quot.sound. No `sorry`, no `native_decide`.
- `L01.source` exits 1, as reported, and its log is also identical. There `deficit` depends on `sorryAx`. The return reports this failure openly and does not use it.
- **Scope: finite algebra only.** Exponents of (1), (3), (11), (14), (15), (29): `residual_orders`, `boost_costs`, `dyadic`, `mass_shift`, `adaptive`, `taper_slack`. Symmetry of coefficients in (2): `jet_weights`, `edges`. Pointwise form of (23): `deficit`. Algebra of (8), (18), (19): `reversal`, `centered`, `plaquette`, `cut_counts`. Quaternions: `rotor`, `second_turn`. (26), (27): `tree_count`, `weak_constants`. Ward polynomials: `transverse`, `incoming`, `tensor_leg`. No theorem states an operator bound, a conditional expectation, (L) or a gap. The description at L:567-569 is accurate.

**My file** `check-2582/lean/Check2582.lean` holds finite facts by other routes. The first run `C01` exited 1: `ward_tensors` used vector notation that is not in core Lean and fell back to `sorryAx`. The final run `C02` exits 0. Its log, verbatim:

~~~text
'Check2582.symmetry_space_is_a_line' does not depend on any axioms
'Check2582.trivial_character_control' does not depend on any axioms
'Check2582.classes_never_share_a_plaquette' does not depend on any axioms
'Check2582.parity_flips' depends on axioms: [propext, Quot.sound]
'Check2582.box_counts' depends on axioms: [propext]
'Check2582.ward_tensors' depends on axioms: [propext]
'Check2582.on_shell_offdiagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.on_shell_diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.on_shell_trace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.virtuality' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.reversal_symbol' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.two_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.exponents_used' does not depend on any axioms
'Check2582.wrong_side' does not depend on any axioms
'Check2582.bessel_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2582.gauge_divergence' does not depend on any axioms
'Check2582.gauge_divergence_control' does not depend on any axioms
'Check2582.two_round_stop' does not depend on any axioms
~~~

Use: the symmetry line in (2) with a control; the six link classes of (21), by listing at period 4 and for every even period; the box counts of (26); the Ward tensors at integer momenta and on shell; the virtualities in (D); the reversal in (8); the two-moment inequality behind (19); the powers of \(t\) in (14) and (29) for general \(\kappa\ge4\); the wrong-sign frequencies; the constants of (27); the signs of the gauge divergence with a control. `two_round_stop` only encodes the counting rule of section 9.2. No theorem here is about an operator, a Wilson expectation, (L) or a gap.

## 7. Negative results and proposed uses as tests

| Use | L lines | Verdict | Exact scope |
|---|---|---|---|
| (14) with (W): in a gapless vacuum with (12), (L) is false | 275 | HOLD | This witness, conditional on N and the imports. As a screen for later lower attempts: a proof of (L) must rule out gapless vacua with (12), otherwise it proves something false. It does not say that (12) holds or that (L) is false. |
| (26): unfavorable signs of conditioned plaquette pairs are not rare at weak coupling | 434, 482 | HOLD | Two fixed distinct plaquettes, only the shared link integrated, large \(\beta\), box average. Silent on the filtered mark and on covariances over the whole future. |
| The three-stress flux equations do not fix the signed transverse reading | 493-514 | HOLD | Ward equations with permutation symmetry and Euclidean covariance. Not positivity, not the Wilson law. |
| Summed link gradients give no source | 486-490 | HOLD | One slice, exact. |
| Photon controls refute an axioms-only proof of (L) | 17 | HOLD | As in check 0, table 14.2. |
| (28) passes every proved bound | 518-533, 548 | HOLD | Size statement. Not a state, not a refutation. |

This section is the rule 14(b) check of these texts at these scopes. None of them ends a line alone.

## 8. First erroneous and first unpaid step

- **Erroneous:** none found.
- **Unpaid:** `plan-2579-L-astra63.md:555-561`. Missing is any positive lower bound, on late shells with \(S_j\ge\delta\), for the connected terms (17) relative to (18) or (24), together with the stress projection in (30). The chain stops paying earlier, at three places: \(I_j(h)\) at L:90-99, \(b_j(R)\) at L:137-142, \(P_j\) at L:395-414.
- No win is claimed, so there is no chain to the full spectrum to rebuild. After (L) would still come: (U) on the same data; the November construction, which was not replayed; the other compact simple groups and global forms; and the existence, identification, nontriviality and short-distance obligations of PLAN:15-27.

## 9. Kinds, repair, exhaustion, dispatch

### 9.1 K1 to K3

- **K1: none.** (14) contradicts (L) only on data that are gapless and satisfy (12). Neither is established.
- **K2: none.** No proof step is wrong.
- **K3, exact scopes:**
  1. *The short-distance coefficient with an unbounded complement.* PLAN:504 is a preset stop for this form, and I must show that the return has it. (1) and (4) do: L:90-99 defines \(I_j(h)\) and gives no bound for it. The method is spent for a stronger reason as well. The coefficient is a short-distance one, so \(h\le h_0<1\) in units of \(t_*\), and the certified amplitude is at most \(Ct^{-2}\sqrt{S_j}\) at every such radius, and \(\sum_jt_j^{-4}S_j<\infty\) by (5.2). Even with no interference at all it could not supply the growing sum. The stop does not reach (5)-(15) or (16)-(24), which use other inputs.
  2. *Term-by-term signs* from covariances of two plaquettes with only their shared link integrated, or treating the bad ones as rare (L:434, 482).
  3. *Fixing the signed transverse component from the three-stress Ward equations alone* (L:493-514).
- The conditional-mean method (16)-(24) gets no K3. Nothing in it failed; its value is simply not computed.

### 9.2 K4, with its rule 14(b) check

**Text.** FINISH.md:70, rule 13(c): "two rounds of a line without a proved lemma at a named coupling in the band end that line". PLAN:186: "Charge L as round two and the last ordinary lower round".
**Scope.** Ordinary proof attempts on (L), PLAN:56-61, on this witness in this allocation.
**Count.** Round one is PLAN §5 (rows 2579 and 2580; check 0:478-480). Round two is row 2581. Checks do not count.
**Lemma clause.** (1)-(15) and (28)-(30) are continuum statements. (16)-(21), (24) and (25) hold at every coupling and bound nothing at a chosen one. (26) holds at large \(\beta\) with no explicit threshold. None is a lemma at a named coupling in the band. Rows 2515 and 2517 read the clause this way, and rows 2575 and 2578 applied it to continuum results in the same way.
**What would stop it.** A proof or a K1 of (L), such a lemma, or a different count. I found none of these.
**Verdict: HOLD.** Ordinary rounds on (L) end by K4. The label itself is the lead's (rule 13(g)); this is the check of its use here. (L) stays mathematically OPEN. The registry still lists as open whether a relation proved at every coupling could count as such a lemma (row 2517). That question does not matter here, because PLAN:186 ends the ordinary rounds by its own words.

### 9.3 Repair

Rule 13(g) makes a K4 whose last failure was a K3 formally eligible for one repair by a different model. PLAN:190 asks for more: one changed, falsifiable obligation, a surviving estimate, and the link that the repair would restore. I tried four candidates, and none qualifies:

| Candidate | Why not |
|---|---|
| Better calibration radius | Spent by K3 item 1: the certified part is summable at every such radius. |
| Extend (14) beyond (12) | Strengthens the obstruction, not (L). |
| Prove that a gapless vacuum violates (12) | No link: divergence of (12) gives no lower bound on the response (L:561). |
| Evaluate (17)-(24) or (30) on late shells | That is the missing estimate itself, i.e. bare openness. |

**No repair is eligible under PLAN:190, and none is designated.** The K3 items above are on record for rule 13(g).

### 9.4 Exhaustion

HOLD at PLAN:187. The author applied each new bound to a named surviving case, (28). On it the versions of (22) and (30) with the ball deleted give at most \(Ct^{-8}\), and every other lower number, (4) included, at most \(C/t\). The deficit ratio in (23) tends to one. I re-derived these. The specified calculations are done, and no further one with two possible outcomes is stated. I looked for one and found none that is not the missing estimate itself. No resource interruption is reported.

### 9.5 Dispatch of (U)

**NOT authorized.** PLAN:189 asks for a lower result that forces a strictly positive lower limit in (U) in the gapless alternative. (23) allows a deficit ratio of one, so it forces nothing. (U) keeps its one remaining ordinary round. It is held, not rejected. N and R stay unsent.

## 10. Progress against the previous bound

| Quantity | Before (PLAN) | Now | Effect on (L) |
|---|---|---|---|
| Radius of relative calibration | \(t^4h^\alpha\to0\), any \(\alpha<1\) | \(th^2(1+\ell_h)^M\to0\) | certified amplitude rises from below \(t^{-10}\sqrt{S_j}\) to about \(t^{-3}\sqrt{S_j}\), up to logs; still summable |
| Ball that can be removed | cube root of \(t\) | largest \(2^m\le t\) with \(H_m\le2^j/(1+j)^2\), at least the cube root | localizes only |
| Upper bound on the response | loss \(t^2\epsilon^{-m}\) | priced by the trace spectrum; no loss in \(\epsilon\) under (12), at most \(\epsilon^{-2}\) at fixed \(j\) otherwise | upper side only |
| Lower bound on \(A_j\), late occupied shells | 0 | **0** | none |
| Late-scale property separating SU(2) from a photon phase | none | **none** | none |

The proved inputs count at their own scopes. Under rule 13(d) there is no crux progress: no strictly weaker input is proved, and no strict weakening is claimed. The yardstick (FINISH.md:73) does not move.

## 11. What this verdict means for the lead (PLAN §3, rules 5 to 7)

- **Rule 5, branch.** (L) came back open. Hold (U). Do not move to another witness.
- **Rule 6, repair.** No K1 and no K2, so nothing closes (L) mathematically. There is no candidate for text R. K4 ends ordinary lower rounds.
- **Rule 7, fresh decision.** The two lower rounds are used, (U) cannot be authorized, and R and N have no object. The allocation of row 2579 is finished, and a new decision is due. PLAN:191 also asks to screen the free runs of row 2570 (b, c, d) as they land.
- **What to carry into that decision:** (14) as a checked requirement on any later lower attempt (section 7), and the fact that no late-scale estimate of this return separates the SU(2) vacuum from a photon phase (section 4.3).

**Suggested registry line.** "Line L of the row 2579 plan, lower bound on the response to two trace insertions: round one PLAN section 5 (rows 2579, 2580), round two row 2581. T-06 (rule 13(c), (g)) with PLAN:186 and 190, checked by row 2582, section 9.2. K4: ordinary attempts end. L stays OPEN. Last failures: three K3 at the scopes of row 2582 section 9.1. No repair designated. U held with one ordinary round left, not rejected."

**Suggested correction in row 2581.** For "a positive lower bound from changes of conditional means of the Wilson law (16)-(24), not shown to be large" write "a nonnegative lower bound from changes of conditional means of the Wilson law (16)-(24), whose size is not computed".

## 12. New checker results (nobody has checked these; no verdict above uses them)

**12.1 PROVED, short, from (14) and (W).** *On this witness, if (12) holds, then (U) holds, and (L) holds exactly when the vacuum has a gap.*
Proof. By (14), \(A_j\le Ct_j^{-2}\), so \(\sum A_j<\infty\) and (U) holds. With a gap, \(S_j=0\) for late \(j\), so (L) asks for nothing. Without a gap, (W) gives a \(\delta>0\) with \(S_j\ge\delta\) for infinitely many \(j\). There \((1+j)A_j/\log(1+S_j)\le C(1+j)4^{-j}/\log(1+\delta)\to0\), so (L) fails.
Meaning: in this class the pair (L), (U) does not divide the problem. All of it sits in (L).

**12.2 ARGUED: (L) fails in the usual infrared pictures of a gapless vacuum.** Suppose the vacuum approaches a scale-invariant theory at large distance and its leading trace operator has dimension \(4+\omega\) with \(\omega>0\). Then \(\mu((0,x])\sim x^{1+\omega}\) and \(A_j\sim t^{-4\omega}\). For photons with a leading correction of dimension 8 this is \(\omega=4\), i.e. exactly the exponents 5 and \(t^{-8}\) of (28) and (29). If instead a coupling dies like \(1/\log t\) and the trace is that coupling times \(F^2\), then \(A_j\sim j^{-4}\), again below the rate \(1/(1+j)\) in (L). In all these pictures (U) holds and (L) fails. So (L) alone looks as strong as the gap, and a third lower attempt on this response would need a property of the SU(2) vacuum that already excludes them.

**12.3 The size of the numbers in section 4 of the return.** In the solvable SU(2) chain (guide G3) the kept fraction tends to 1/24 for (19) and 1/2 for (24) at weak coupling. ARGUED: in the Gaussian photon model a soft mark of energy \(E\) loses \(2E\|G\|^2\) per time step, while (19) returns \(E\|G\|^2/12\), again 1/24. Evaluating \(J_*\) is then as hard as evaluating the response itself.

**12.4 ARGUED: condition (12) is probably not the true threshold.** The size expected for the response is \(t^{-2\omega}\) for every \(\omega>0\), but (12) needs \(\omega>3\). A bound that uses the boost covariance of the letter near null momenta may extend (14). That would widen the obstruction and would not help (L).

**Would any of these alter the decision if checked?** No. Sections 9 to 11 stand without them. 12.1 and 12.2 bear on how the next allocation is chosen under rule 7. If the lead wants to steer by them, they need their one check first (PLAN:183, text N).

## 13. Not verified, limits, run record

**Not verified by me.**
- The November construction, and the proofs of the imported rows beyond the parts redone here. (5.9), (5.11), (5.12) and (W) are used at check 0's scope.
- By a second route: the tree expansion behind (3), the phase selection behind (22), and (6a) for \(R>1\). I followed the author's argument there.
- Any numerical value of \(M\), \(C\), \(C_N\), \(c,c'\), \(b_j(R)\), \(I_j(h)\) or \(P_j\).
- Whether (12), (28) or their opposites hold on the Wilson vacuum.
- The conditions of the author's runs (memory, process list, times), the identity of other models, and the share of the author's time spent on obstructions (rule 12(f)).
- The simulations cover small lattices and one type of plaquette pair. They are guides.

**Independence.** I used the same release statements and imports as the author. A different argument exists for: the symmetry line in (2); (6a) at \(R=1\), hence (14) and (29); (19)-(21); the constants in (27). Different data exist for: (25)-(27), the chain, the box counts, the Ward tensors, the gauge divergence.

**Run.** One session, 2026-12-23. The context was compacted once; afterwards I re-read the whole return, PLAN §1.1-1.2, §3 and §5.1-5.8, and check 0 sections 12-14, 16 and 17. No other model, no subagent, no network. Lean jobs ran one at a time after `pgrep -x lean` returned nothing, with 80 percent memory free: two replays and two runs of my own file. Only this folder was written to. Nothing was committed, pushed or posted.

**Files.** `check-2582/replay/` (author's sources, replay logs, exits), `check-2582/lean/` (my file, both runs), `check-2582/guides/` (criteria, scripts, logs), `check-2582/check.interim.md`.

RESULT: Check C of run L (row 2581) by Claude Opus 5.6, not the author. HOLD, conditional on the November statements and the imports of check 0: every displayed result of the return at its stated scope, namely the calibration (1)-(4), the two-sided bound on the full response (6)-(7) priced by the scalar trace spectrum, the implication (12) => (14) (second derivation given), (15), the nonnegative Wilson lower number (16)-(24) with (22), (23) and (30), both signs in (26), (29) as an implication, and the Ward example at the level of the flux equations. Failed: nothing in the return; one wording correction ("positive" lower bound means nonnegative and not evaluated). The author's 20 kernel theorems replay byte for byte and check finite algebra only; 19 theorems of my own passed after one failed first version. OPEN: (L), (U), the gap, condition (12). First unproved step: a positive lower bound on the connected late response, L:555-561; the proved lower bound on A_j is still zero. K1 none, K2 none, K3 for three methods at the scopes of section 9.1, K4 for ordinary rounds on (L) (rule 14(b) check: HOLD). No repair designated, U not authorized and held, fresh decision under PLAN section 3 rule 7. No strict weakening, no endpoint moved, no gap proved.
