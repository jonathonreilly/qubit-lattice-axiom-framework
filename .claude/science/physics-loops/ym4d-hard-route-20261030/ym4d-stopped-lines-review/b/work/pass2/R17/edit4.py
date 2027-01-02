"""Second edit: small corrections in sections 2 and 3, then the overview, Candidates and Near misses."""
import io

P = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/R17.md"
s = io.open(P, encoding="utf-8").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


# 2.l wording
rep(
    "For a free photon the response of the middle slice is a linear map with spectral radius 1/2 for every slab length, and a contraction constant is never "
    "below the spectral radius, whatever the metric.",
    "For a free photon the response of the middle slice to one pin is a linear map whose spectral radius tends to 1/2 in large boxes, for every slab length, "
    "and a contraction constant is never below the spectral radius, whatever the metric.",
)
# 2.k: what the sign would add today
rep(
    "and \"a sign alone gives no rate\" (gap-mini-neutral2-fable.md:188).\n",
    "and \"a sign alone gives no rate\" (gap-mini-neutral2-fable.md:188). CS:784 asks for \"a refutation-only GUIDE first\"; not run later. After rows 2299 and 2306 "
    "the sign would add one thing only: a bound on Φ₂ that does not grow with the physical size (the known bound grows like the fourth power of the size, "
    "cmtev-skeleton-r1.md:108). That is not the seed.\n",
)
# 3.f: NE's mechanism
rep(
    "So the doubling step gives nothing until some slab is already below 1/2, and that is the gap at that length: the seed under another name. Killed.",
    "So the doubling step gives nothing until some slab is already below 1/2, and that is the gap at that length: the seed under another name. "
    "NE:267 names the mechanism that should do better, \"couples the transverse zero-momentum magnetic mode into higher-frequency non-abelian modes\"; it writes "
    "no inequality, and such a mixing would have to produce the mass. Killed.",
)
# 3.j
rep(
    "- 3.j *Centre-flux scale doubling* (from Neon's evaluation, row 2019). Dropped in CS:1024–1028 because it reads the centre, and G₂, F₄, E₈ have none. "
    "Mine: the reason concerns other groups. For SU(2) alone it is no objection. The idea was in fact used later for SU(2): twist ratios are the main quantity "
    "of rows 2325, 2336, 2482 (cmtey-crux-fable.md:640–644).",
    "- 3.j *Centre-flux scale doubling* (from Neon's evaluation, row 2019, gap-approach-eval-neon.md:258–259). Dropped for the universal path in CS:1024–1028 "
    "because it reads the centre (G₂, F₄, E₈ have none) and because the published vortex inequality is disputed; CS:1028 allows \"an SU(N)-only side lane\". "
    "Mine: the first reason concerns other groups and is no objection for SU(2). Later: row 2163 proves a twist bound at fixed β = 0.71 (FINISH.md:2252). "
    "Row 2431 works out the doubling map for one twist ratio u: if all sector purities are 1 it has an unstable fixed point at u = 0.19907, so an order-one twist "
    "ratio would be enough for the electric part. It stops because \"a theorem needs lower bounds on the purities P_+ and P_v on the intermediate shapes\" "
    "(cmtew-crux-fable-5-2.md:236), that is, neutral control in every twisted box. Twist ratios are also the main quantity of rows 2336 and 2482. Not lost.",
)

s = s.rstrip("\n") + """

## 13. Overview: what the merged skeleton did not keep

CS gives a reason for dropping only a few ideas (CS:539–549, 1015–1028). For most of the ideas below neither CS nor its check CK says why; they are simply absent.

| Idea | Source | Reason given | Tried later | Judgement (mine) |
|---|---|---|---|---|
| Size of the one-cell norm on a guessed coarse law; numerical contraction to choose b | AS:299, AS:155 (1.b, 1.c) | none | no | the only physical-length number of form L; a guide, near miss N1 |
| Gray-order wiring; order of limits; removal of a known topological factor | AS:94, 108, 194 (1.d–1.f) | none | no | bookkeeping, no loss |
| Covariance written as a sum over scales | CB:259–260 (2.f) | none (CS:917–919 comments on the use) | no | needs decay for every coarse field and, at the last scale, the gap; no loss |
| Convergence without a rate is enough at a fixed physical length | CB:343 (2.h) | dropped with Alt-B, "a restatement" | no | true, but without use until a lower function is known |
| Zeros on a strip; sign of the action density (Alt-A, Alt-B) | CB:336–345 (2.g, 2.h) | restatements (CS:545–546) | Alt-A at fixed bare coupling (rows 2142, 2151, 2152) | rightly dropped |
| Roughness weight as Lyapunov function | CB:320, 445 (2.l) | none | no | cannot beat the massless mode; no loss |
| Casimir/Ricci drift for the block stiffness | CB:442 (2.m) | none | no | weak coupling only |
| Trial measure from filled Landau modes | NE:261–264 (3.d) | none; one general phrase kept (CS:875) | no (other trial states: rows 2090, 2482) | near miss N2 |
| Mixing on the middle slice of a doubled slab | NE:267 (3.f) | "not yet stated exactly" (CS:823–824) | no | killed: would have to produce the mass |
| Gauge-covariant heat flow on the orbit space | NE:269–271 (3.g) | none; three words kept (CS:875) | single-scale curvature only (rows 2114, 2476, 2481) | no first lemma; along the flow the bound is a mass statement |
| Doubling of centre-flux free energies | CS:1024–1028 (3.j) | reads the centre, fails for G₂, F₄, E₈; published inequality disputed | yes, for SU(2) (rows 2163, 2431, 2482) | the first reason is not valid for SU(2); not lost |

Result: the merge lost no idea that would move the seed. The two it should have listed as tests at the physical length are N1 and N2.

## Candidates

**None.**

How each step of this batch was sorted (section numbers in brackets):
- *Physical length and β_K → ∞, but the seed, its neutral half or something stronger:* one-cell norm (1.b), LEAF-4 at order-one x_cross (2.a), LEAF-5 (2.c), CORE-L2, CORE-L3 (3.b, 3.c), doubled slab (3.f), velocity bound at β_K (5, 7), condition (F) (9), Alt-B lower function (2.h).
- *Ultraviolet only (true or false already for reasons of asymptotic freedom, blind to a gap):* (A), (P), (14), (S), (6) with all their parts (4.a–4.e, 8.a–8.e), shell bound (7) of form L (1.a), LEAF-3 (2.e), CORE-L1 (3.a), box coupling (1.l), lock of the trajectory (12).
- *Consumer or existence side:* SLAB-PER (2.i), quotients (1.k), collar test (1.h), general G (2.j, 3.l), cutoff extraction (12, closed).
- *Fixed bare coupling:* averaging over a block with the pin spins (5.a), certified computation without a known coarse law (2.d).
- *Answered here:* the failure channel of (F) for U(1) (3.e): all transverse modes with wavelength longer than the slab, response 1/(2 cosh(bω)) → 1/2.

## Near misses

- **N1. One-cell norm on a guessed coarse law** (AS:151, 155, 299; CS:807–809). Physical length, never looked at. Fails: (i) it is a stronger form of the seed, not a step towards it; (ii) no basis and no coarse law are specified, so it cannot start today without choices that decide the answer; (iii) product references over registers and shells are excluded in the weak shells (rows 2256, 2273, 2290), only shared noise registers pass the free part (rows 2276, 2293). A guide at best: it would say how large the box must be for form L, compared with r√σ of about 3 for the cubic seed.
- **N2. Trial measure from filled Landau modes** (NE:261–264). Never tried. Group-specific in the right way: U(1) has no such mode. Fails: (i) the bound is needed relative to the interacting measure without flux at the physical length, which is unknown (NE:264); (ii) where it can be computed (weak coupling) it returns the one-loop number; (iii) for a centre flux a trial state good enough at the physical length is the electric half of the seed. Precise relatives that were tried: transport by left translations, no constant one beats half the thin sheet (row 2482, cmtey-crux-fable.md:222); one finite-range family at β = 2 (row 2090).
- **N3. Exact local change of variables for one fine shell of form L** (row 2276, FINISH.md:2362: "an exact, local, non-perturbative transport of each fine shell's conditional Wilson law to the product reference, with $L^{16}$ error $o((n/b)^2)$ per block"). Fails: ultraviolet only, and equally hard for U(1) and for SU(2) in five dimensions.
- **N4. Complete fitted sums for (F) at a useful length** (FG:93, 97–125). The runs used b√σ of 0.36 to 0.40, where (F) must fail; about 0.65 is needed (section 9). Fails: a guide only, for a condition that is stronger than the neutral half of the seed. It would show whether the budgets 1/16 are met at all at some b₀.
- **N5. LEAF-4 for Σ at large x_cross** (CB:438–442). False for U(1), so it sees the group. Fails: ultraviolet only (one-loop flow in another variable); compatible with a gapless theory (CB:314).
- **N6. Gaussian coupling of the action law of the two auxiliary boxes** (AA:259–289). Precise, not tried. Fails: ultraviolet only, and the signed sum remains.
- **N7. Pinned two-sided comparison for the periodic torus, SLAB-PER** (CK:53; CS:149–150). Precise, not written, holds at every coupling and length. Fails: a consumer step, true as an implication for every group, so it cannot see a gap; without a slab contraction at the physical length it has no input, and row 2055 already gives another exit for (F).
- **N8. Block average that contains the pin spins** (DV:506–508). Precise, not tried. Fails: fixed bare coupling only.
"""
io.open(P, "w", encoding="utf-8").write(s)
print("ok", len(s))
