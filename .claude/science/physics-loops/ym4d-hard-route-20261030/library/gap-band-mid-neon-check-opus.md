# Check of library/gap-band-mid-neon.md (Neon, claimed edge 253/500)

Checker: Claude Opus 5.5 (laptop subagent). Date 2026-11-29.
Status: COMPLETE. Findings were written as they were made.

## Plan

1. Read the whole note. List each load-bearing step.
2. Extract the replay script. Run a copy from a scratch folder with `python3 -I`, `nice`.
   Say what it tests: the exhaustive certification and weight bound, or only downstream arithmetic.
3. Check each item: Prop 2.1, Prop 2.2, Lemmas 3.1-3.2, Prop 3.3, Lemmas 3.4-3.5,
   Prop 3.6, Section 4 (Theorem A), Section 5 (Theorem B, FP 2007 citation), seed and gap claims.
4. Recompute the decisive inequalities with exact rationals and proved Bessel enclosures
   (scripts under neon-check-opus/).
5. Check uniformity on [0, 253/500], the FP incompatibility graph, winding clusters for L >= 1024
   and both twists, and the seed step against library/gap-purity-crux-card.md.
6. Check consistency with row 1886 (library/gap-strong-cluster-astra62.md and its check).
7. Verdict line.

## Findings

### F0. Scope of the note (read lines 1-465 and the recorded output, lines 1399-1428)

The decisive claim is Theorem B: the Fernandez-Procacci (FP) sum
`sum_{gamma ni l} |w(gamma)| e^{|L(gamma)|/40} <= 0.0236659 < e^{47/2000}-1 = 0.0237783`
on [0, 253/500]. The margin is 0.5 percent. Everything in Section 6 follows from Theorem B by
standard steps. So the check concentrates on the weight bound (Prop 3.3, Prop 3.6) and on the
entropy certificate (Section 4, Checks 3-4).

### F1. Prop 2.1 (centre-parity polymer gas, twist invariance) - HOLDS. PROVED.

I re-derived each line. `e^{eps b x} = c0 (1 + eps g_h + g_i)` is exact. The character
coefficients `u_j = I_{2j+1}/I_1` follow from `I_{n-1}-I_{n+1} = (2n/b) I_n`. Link-connected
components of H u I have disjoint link sets, so the Haar integral factors and the hard-core
condition is "share a link". (S1) follows from U_l -> -U_l. (S2) follows from Haar
invariance. `|w_eps| = |w_+1|` is trivial because eps is a constant sign per plaquette.

### F2. Prop 2.2 (non-short clusters have >= 8n links) - HOLDS. PROVED.

The union M has no degree-1 link because each polymer satisfies (S2). In each slab the graph
G_t has minimum degree 2 on its vertex set. The spatial graph is bipartite and simple (even sides
>= 4), so G_t has a cycle of length >= 4. The 2n link sets are disjoint. The Lambda_{2n} case
picks one slab per residue class. This is correct. It needs n >= 4 and even b_i >= 4; the note
uses it with n, b_i >= 1024.

### F3. Lemma 3.1 (monotone character ratios on (0,2)) - HOLDS. PROVED.

`r' = 1 - (2n+1) r/b - r^2` is the Riccati form of the two recurrences. The strict bound
`r < b/(2(n+1))` holds termwise. The positivity window is b < sqrt(2(n+1)), which covers (0,2)
for n >= 1. This is what makes "evaluate at beta_hi" legitimate for u_j and u_j/u_{1/2}.

### F4. Lemma 3.2 (L^{3/2} -> L^3 norms) - HOLDS. PROVED.

(1): `P_{1/2} f = 4 <v,x>`, Hoelder gives `4 ||x_0||_3^2`, and `||x_0||_3^3 = 8/(15 pi)` (I
recomputed the integral by two substitutions). (2): the SO(3) fourth-moment computation is
right: `E R11^4 = 1/5`, `E chi_1^4 = 3`, so `E R11^2 R22^2 = 2/15` and the maximum 3 occurs at
equal singular values. (3) is Riesz-Thorin between L^2 -> L^2 (norm 1) and L^1 -> L^inf
(norm d_j^2). (4): `||phi||_3^2 <= d_j^{1/3}` and d_j^2 terms give d_j^{7/3}.

### F5. Prop 3.3 (transfer-operator weight bound) - HOLDS for the SIGNED integrand. ARGUED (careful sketch).

I checked the steps. The trace formula over L^2(SU(2)^{E_3}) is the standard transfer form.
Empty spatial links in a slab give the rank-one Haar projector. For p <= q the L^p -> L^q norm
is multiplicative on tensor products (Minkowski), and the V-integral is handled by the triangle
inequality. The trace is bounded by one nuclear factor at the slab chosen by weighted pigeonhole.
The (4/3, 4) Hoelder split, the ring (Schur) formula and the torus (Migdal) formula are right,
and so is the counting "each plaquette is parallel to 2 of 4 directions mu, and to 2 of 3
directions nu inside a slice".
The proof uses `T_{f_p} = sum_j u_j(f_p) P_j` with the SIGNED character coefficients of
g_h (half-integer spins only) and g_i (integer spins >= 1). So the constant
`K_h/u ~ 4(8/(15 pi))^{2/3} = 1.2265` is valid only when every factor is the signed g_h or g_i.
See F8 for why this matters.

### F6. Lemma 3.4 (bubble factorization, patch collapse) - HOLDS. PROVED.

(1): fix all links but U_{l*}; the inner integral F(U_{l*}) is invariant under left
multiplication by a gauge transformation at one endpoint, because the other C-links at that
endpoint are integrated. So F is constant and equals w(C). (2), (3): a dual spanning tree of
pure degree-2 links merges the patch into one convolution `g_h^{*k}`, and
`||g_h^{*k}||_inf = sum_j d_j^2 u_j^k <= C_h u^k` for k >= 2. The L^q bounds follow from the
triangle inequality and `||d_j chi_j||_q <= d_j^2`. On a torus a wrapping patch still collapses
to one convolution of a word in the remaining links, so the sup bound stays valid.

### F7. Lemma 3.5 (patch boundary classes) - HOLDS. PROVED (k <= 5 by the replayed enumeration; k >= 6 by hand).

For k >= 6 the argument is right: a non-closed patch has a nonempty Z_2 boundary cycle (>= 4
links in a girth-4 graph, also on the torus); a closed patch in a core polymer has >= 2 boundary
links, each with even degree >= 2. Check 1 replays with the stated minima.

### F8. Prop 3.6 (two-phase discharging weight bound) - FAILS (broken step). This is the load-bearing defect.

The proof first removes patches by sup norms (Phase 1, Phase 3) and by Hoelder in one link
variable (Phase 2). Each such step needs absolute values:
`|int F G| <= ||F||_inf int |G|`. After the first removal the remaining integrand is
`prod |g_h(U_p)| prod |g_i(U_p)|` over the surviving plaquettes. Phase 3 then "applies
Proposition 3.3 to bound the remaining integral by W_{1,H}^{|H_surv|} W_{1,I}^{|I|}". But
Prop 3.3 is proved only for the signed product (F5). Its constant K_h uses the signed character
coefficients (half-integer spins only). It does not apply to |g_h|.

The gap is not a constant-swap issue:
- For f >= 0 the convolution operator satisfies `||T_f||_{3/2->3} >= ||T_f 1||_3 = ||f||_1`
  (test function 1). So any bound of the Prop 3.3 form for |g_h| has
  `W_abs/u >= sqrt(||g_h||_1/u * ||g_h||_4^{2/3}||g_h||_12^{1/3}/u)`.
- With `|sinh y| >= |y|`, `E|x| = 4/(3 pi)`, `E x^4 = 1/8`, `E x^12 = 33/1024` and a proved upper
  bound on I_2, script `neon-check-opus/indep_check.py` proves in exact rationals that
  `W_abs/u > B_1 = rho eta_4^4 = 1.90765` at beta = 1/100, 1/4, 1/2, 253/500 and 13/25
  (GUIDE values 2.089, 2.078, 2.046, 2.045, 2.043). The note's signed value is
  W_{1,H}/u <= 1.79490 (Check 2).
- So condition (D1), `W_{1,H}/u < B_1`, FAILS for the absolute integrand. The surplus
  S_1 = (B_1/(W/u))^{1/4} drops below 1. Phase 3 then has no surplus to pay the deficit patches.
- A Hoelder removal of a single plaquette also cannot pay: it costs
  `||g_h||_q/u >= n_2 = 2 > B_1` for every q >= 2.
- The integer sector has the same defect. `||g_i||_1/u_1 -> 3 E|chi_1| = 9 sqrt(3)/(2 pi) = 2.481`
  as beta -> 0, while the signed constant is `K_i/u_1 -> 3^{1/3} = 1.442`.

What survives: Prop 3.6 holds for core polymers in which nothing is removed, that is, all
patches have k <= 2 and Phase 2 never fires. Prop 3.3 then applies to the signed product. Every
polymer with a pure degree-2 patch of size >= 3 uses the broken step. That covers almost every
polymer that the entropy certificate counts.

Counterexample status: I did not find a polymer whose true weight violates the final inequality
of Prop 3.6. For disjoint plaquettes the absolute integral is `(1.69 u)^n < (1.908 u)^n`, so the
inequality may be true. What fails is the proof, and the certified constants cannot be reused.
A repair needs a new proved bound for products of |g_h| and |g_i| with per-plaquette constant
below B_1 u, or new (rho, eta) and a new run of Checks 3-4. See F13 for a probe.

### F9. Lemmas 4.1-4.2 and the 3^24 / 2^24-1 certificate (Checks 3) - HOLDS as combinatorics. PROVED by replayed exact computation.

The queue argument is the standard one. Each plaquette has exactly two even corners, so the
budget M is paid at the first corner and used at the second. The polymer sum is then
`sum prod_v [z^{|B\A|} omega M^{-|A|}]`, and (Q) at each pop with backward induction bounds it.
The weight factors of Prop 3.6 do factor over even vertices, because each link has one even end.
I read the Check 3 code. The Moebius transform matches Lemma 4.2. The B_4 orbit averaging for
A_H = empty is exact. The merged-state suffix bound is a valid upper bound for every R of size r.
Rounding goes up on weights and down on thresholds. Fixing e_0 is allowed because B_4 is
edge-transitive and the weights are orbit functions. The certificate is only as good as its
input weight bound, which F8 breaks.

### F10. Section 5.2-5.3 and Check 4 (bubble bootstrap, root decomposition) - 5.2 HOLDS; 5.3 NOT CHECKABLE AS WRITTEN.

5.2: the bubble pruning, the forest exponentials and the continuity bootstrap
(S_tot continuous on a finite torus, S_tot(0) = 0, the gap (0.02367, 0.024] is never entered)
are correct. 5.3: the prose describes a modified queue (Layer-1 exact sums, "safe-far" sets,
infinite cone chains with "zero interference"). It does not state the inequality each modified
step must satisfy, nor prove the geometric non-adjacency claims. Those live only inside about
350 lines of Check 4 code, which I did not audit line by line. This is moot after F8.

### F11. Prop 5.1 (FP criterion) and the citation - HOLDS. PROVED (standard) / CITED correctly.

The incompatibility graph is "share a link". This matches the compatibility of Prop 2.1. In
Penrose trees, vertices at the same depth are pairwise compatible, so the children of a vertex
are pairwise link-disjoint. Each child can be assigned to a distinct link of its parent, which
gives `prod_l (1 + sum_{eta ni l} ...)`. The condition (FP) is then exactly what the induction
needs. Citation: R. Fernandez and A. Procacci, "Cluster expansion for abstract polymer models.
New bounds from an old approach", Comm. Math. Phys. 274 (2007) 123-140. The note's (FP) is a
special case of their Theorem 1, and the note also proves it in full, so the citation carries
no load. Margin check (exact, my script): e^{47/2000} - 1 in (0.0237783, 0.024), and
0.0236659 < e^{47/2000} - 1. The margin is 0.47 percent.

### F12. Winding clusters, twists, and the uniformity in beta - HOLDS conditional on F8.

- Twists: |w_eps| = |w_+1| polymer by polymer, so (FP) does not see eps. Correct.
- Wrapping polymers on L >= 1024: Prop 3.3 has explicit ring and torus factors
  (9^{1/(2L)}, 28^{1/(2L)}), asserted in Check 2. Lemma 3.4 and Lemma 3.5 hold for wrapping
  patches (F6, F7). The local K_{2,2,2,2} structure is the same on any even torus.
- Uniformity on [0, 253/500]: by Lemma 3.1 the constants are monotone, and Check 2 evaluates
  them at beta_hi on [1/2, 253/500] and separately on [0, 1/2] with R_h for M_h. The queue uses
  t_eff = rho u_{1/2}(beta_hi). This is uniform. (On [0, 1/2] W_{1,H}/u is larger, 1.81279, but
  (D1)-(D2) are checked there separately, and only t_eff, W_{1,I} and reqS enter the queue.)
- Winding in Cor 6.1: short clusters lift and cancel; non-short clusters have >= 8n links and
  >= 4 direction-1 links in the cut slab(s). The counting |B|/4 + 2|B|/4 per term is right.

### F13. GUIDE probe: does the certificate survive a repair? (not a proof)

Script `neon-check-opus/make_probe.py` rebuilds Checks 1-4 of the note with OPTIMISTIC
absolute-integrand constants (W_{1,H}/u raised to the proved lower bounds of F8, W_{1,I} scaled
by sqrt(2.481/1.442) as a GUIDE estimate; both favour the note) and with new (rho, eta_4, eta_6)
that satisfy (D1). Results are in the next entry.

### F14. Replay script - REPRODUCES; it tests arithmetic, not the analytic weight bound.

I extracted the fenced block (936 lines) to `neon-check-opus/replay_extracted.py` and ran a copy
from a scratch folder with `nice python3 -I`. Exit 0, 140 s wall, 118 MB peak. The output
matches the recorded output line for line (timings differ).
What it tests:
- Check 1: the k <= 5 patch classes (combinatorics; load-bearing for Lemma 3.5).
- Check 2: rigorous enclosures of the constants, and the arithmetic of (D1)-(D2). It does NOT
  test Prop 3.3 or Prop 3.6 on any polymer. It takes their form as given.
- Checks 3-4: the exhaustive entropy certificate and the root sum (load-bearing for
  Theorems A and B), with the per-plaquette weights of Prop 3.6 as inputs.
- Checks 5-6: downstream arithmetic and twin readings of the same certificate.
So the script does test the exhaustive certification, but it tests the weight bound only as
arithmetic on its constants. The broken step of F8 is in the analytic proof, which no check
touches. Bessel values in the script are enclosed rigorously (positive series plus geometric
tail; pi by Machin with alternating remainders); I found no float in an assertion.

### F15. Section 6 consequences - HOLD conditional on Theorem B; no longer proved after F8.

My exact script recomputes: Phi(3072) <= 32 * 3072^3 (e^{47/2000}-1) e^{-3*3072/250}
<= 2.1566e-6 < 1/5041; s <= e^Phi - 1; `5041 s e^{3072/700} <= 1` (gap 1/700 for L >= 6144 by
Cor S3'); Phi(4096) <= 2.355e-11 and `5041 s e^{4096/260} <= 1` (gap 1/260 for L >= 8192);
8 delta = 3/250; purity at u = 4096 has D <= 9.9e-5. The citations are used correctly: Theorem D(b)
and Corollary S3' of `library/gap-crux-restate.md` need tori with sides >= 3, untwisted (true
here), and Cor 6.1 needs all sides >= 1024 and even (true for n = 3072, 4096 and all sides 2n).
Cor 6.3 (direct gap 3/250 on even cubes, static twists) follows from Cor 6.1 and Lemma A(b) by
T -> infinity; the twisted transfer matrix is positive because spatial twists only change the
multiplication part. Cor 6.4 follows from P0 psi0 = psi0 and Tr(P0 T^u) <= Tr T^u.

### F16. Seed / purity step against the crux card - HOLDS AS STATED; it does not touch (PUR-io).

The card's target is purity >= 457/625 at beta = betaAt(L, M, k, g0) for infinitely many k,
that is, on the asymptotically free trajectory with beta above 2^2800. The note proves (given
Theorem B) purity > 0.9998 only at fixed beta <= 253/500. The note says so itself (Cor 6.4,
"Honest scope caveat"). The purity formula matches the Lean definition (neutral projector,
time u = n/512, 1024 | n). Under the card's test for "new" it fails item 1 (no estimate uniform
in K on the trajectory). Equivalent-strength fixed-beta results already exist (row 1854 and the
ledger edges), so even if repaired this moves the strong endpoint only.

### F17. Consistency with row 1886 (library/gap-strong-cluster-astra62.md and its check) - CONSISTENT.

Row 1886 proves, for the elementary link-connected gas (the same gas as Prop 2.1 here),
that no KP weights pass from beta = 4/3 and that the absolute connected log series diverges from
beta = 3/2 on periods >= 4096 (from 2 for the regrouped gas). The note's claim is at 0.506,
below both, and the note's own Prop 1.1 ceiling for its queue class is beta < 0.955. No
contradiction. Note, however, that row 1886's fully proved bare estimate reached only beta <= 1/6
for this gas, and its partial estimates reach 4/7 to 13/20. A complete proof at 0.506 would
therefore be a large step for this gas; F8 shows the present proof does not supply it.

### F18. Prop 1.1 and Section 7 twins - HOLD as statements about the certificate; inherit F8 where they claim PROVED positives.

The MacWilliams necessary condition `Phi_d(t) <= 1` for this queue class is derived correctly
from (Q) with A_H a single edge and with an Eulerian A_H. The "PROVED on [0, 1/4]" U(1) twin
reuses Prop 3.6 and so inherits F8. The twin FAILS are failures of a sufficient criterion. They
show the certificate reads d and the action; they do not show any property of the theories.

### F13 (results). GUIDE probe outcomes

All runs from a scratch copy, `nice python3 -I`, about 60-90 s each, under 200 MB.
- (rho, eta_4, eta_6) = (117/100, 113/100, 115/100), the note's values: Check 2 stops at its own
  assertion `B1 > W1H` (D1 fails), as F8 predicts.
- (117/100, 117/100, 119/100), (13/10, 113/100, 115/100), (6/5, 23/20, 117/100), all with the
  note's z_H = 49/250: Check 2 passes; the 2^24-1 branch-and-bound for Theorem B at 253/500 FAILS.
- (117/100, 117/100, 119/100) with z_H = 9/50 or 21/100: branch-and-bound FAILS; with
  z_H = 23/100 or 1/4: the A_H = empty test FAILS (max 1.745 and 3.045).
GUIDE reading: with optimistic repaired constants, the same certificate does not reach 253/500
for any of these seven parameter sets. This is not a proof that no parameter set works. It does
show that 253/500 is not "the same proof with new numbers".

## Item table

| Item | Verdict | Label |
|---|---|---|
| Prop 2.1 (polymer gas, twist invariance, S1-S2) | HOLDS | PROVED |
| Prop 2.2 (non-short clusters >= 8n links) | HOLDS | PROVED |
| Lemma 3.1 (monotone ratios on (0,2)) | HOLDS | PROVED |
| Lemma 3.2 (L^{3/2}->L^3 and nuclear norms) | HOLDS | PROVED |
| Prop 3.3 (transfer bound, signed product, winding factors) | HOLDS for signed g_h, g_i only | ARGUED (careful sketch) |
| Lemma 3.4 (bubble factorization, collapse) | HOLDS | PROVED |
| Lemma 3.5 (patch classes) | HOLDS | PROVED (k <= 5 by replayed enumeration) |
| Prop 3.6 (discharging weight bound) | FAILS: Phase 1-3 take absolute values, then apply Prop 3.3, which is proved only for signed products; for the absolute product the method's constant is > B_1 (exact, F8), so (D1) fails | broken step; no counterexample to the final inequality |
| Lemmas 4.1-4.2, Check 3 certificate | HOLDS as combinatorics given its weight input | PROVED by replayed computation |
| Theorem A ([0, 13/25] summability) | FAILS (rests on Prop 3.6) | - |
| Section 5.2 bootstrap | HOLDS | PROVED |
| Section 5.3 / Check 4 root decomposition | NOT CHECKABLE AS WRITTEN: the modified queue steps and their geometric claims are stated only in code; prose gives no inequality per step | - |
| Prop 5.1 (FP criterion; incompatibility = share a link) and FP 2007 citation | HOLDS; citation correct (CMP 274, 123-140) and not load-bearing | PROVED / CITED |
| Theorem B ([0, 253/500] FP expansion) | FAILS (rests on Prop 3.6) | - |
| Winding clusters, L >= 1024, both twists | HOLDS conditional on Theorem B | PROVED |
| Uniformity on [0, 253/500] | HOLDS for the constants as defined | PROVED |
| Cor 6.1-6.4 (Phi(3072) < 1/5041, gaps 3/250, 1/700, 1/260, purity) | HOLD as implications from Theorem B (arithmetic re-proved exactly); not proved | PROVED conditional |
| Seed / purity vs crux card | Fixed beta only; does not touch (PUR-io); the note says so | ARGUED |
| Consistency with row 1886 | CONSISTENT | - |
| Replay script | Reproduces (exit 0, 140 s, 118 MB); tests the exhaustive certificate and constant arithmetic, not the analytic weight bound | - |

## Files

- `neon-check-opus/replay_extracted.py`: the note's script, extracted verbatim (lines 461-1396).
- `neon-check-opus/indep_check.py`: my exact checks (F8 lower bounds, FP margin, seed arithmetic).
- `neon-check-opus/make_probe.py`: builds the GUIDE repair probes of F13.
Note on baselines: the note quotes the strong edge as 0.50212; the ledger update of
2026-11-29T21:07:06Z already has 12/25 (wide scope) and 5041/10000 (untwisted, planar periods
>= 2^40+2). Those checked edges are not affected by this note.

VERDICT: FAILS - Prop 3.6 applies the signed transfer bound (Prop 3.3) to an absolute-value integrand, and the corrected constant exceeds B_1 (exact), so Theorems A and B and the 253/500 edge (with the seed Phi(3072) < 1/5041 and the gaps 3/250, 1/700) are not proved; Props 2.1-2.2, Lemmas 3.1-3.5, signed Prop 3.3, the queue combinatorics, Prop 5.1 and the Section 6 implications survive as tools; the strong edge stays at the ledger's 12/25 (all tori, periods >= 10, either twist) and 5041/10000 (untwisted, planar periods >= 2^40+2).
