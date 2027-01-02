Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2413; copied unchanged from ~/ym4d-lead/grok-check-r6/check.md (home and tmp paths masked); not an audit.

Provenance: Grok 4.7 (xAI), reasoning effort xhigh as launched, clone commit 747eddd26567119ab8a8d0855ace235d064e1a45 (lead-wmix, 2026-12-09), not an audit.

# Check of row 2394 (`library/redo-2022-6.md`)

Role: cross-provider checker. Author of the redo is gpt-6.2-astra max (OpenAI), row 2394. This file is opened before the verdict. Primary sources are read first. Earlier checks of this redo are not read until the verdict is written.

Task: rule 14 (d) redo run (6) of row 2388. For each PROVED claim: HOLDS, HOLDS WITH NARROWER SCOPE, or FAILS with the first failing line. Re-derive every exact constant (Lean 4.36.0 where finite). Ask whether any negative result rejects more than the exact statement tested. Ask whether the first unproved step is stated correctly, and whether it is the crux, an equivalent restatement, or a side step. Ask whether the redo did what item (6) of row 2388 asked.

Rule 14, FINISH.md line 71, owner text: "If we find our completion tests were wrong we need to redo everything they rejected. We should have the highest possible bar on a test." Clause (a): a test is any text used to reject, discard, kill, park or deny credit. Clause (d): when a test is found wrong, every item it rejected is reopened and redone under the corrected test.

Item (6) of row 2388, `library/test-registry-2022-check.md` lines 88 and 105: exact redo is one exact certificate whose quantifiers are the consumer's, with no size floor taken from the DIM count. F7's basis-count limitation is left as stated in row 1331. Bearing: the old plaquette-shift seed box (rows 1326 and 1331). That box is not SeedSA.

Lane verdict: CORRECT-NO-ADVANCE. The two PROVED mathematical claims hold at the scope written in the note. F6 is not closed, and no band endpoint or crux statement moves.

## Kernel

CHECKED by this reviewer, Lean 4.36.0, commit 611c117bfaf7, arm64-apple-darwin24.6.0, `lean -j1 -M 4000`, plain `decide`, no `native_decide`, no `sorry`. Free memory before the job: 73 percent. The eight theorems are the note's integer statements, replayed in namespace `R2413`. Exit 0. Verbatim `#print axioms`:

```text
'R2413.star_counts' does not depend on any axioms
'R2413.star_margins' does not depend on any axioms
'R2413.seed_budgets' does not depend on any axioms
'R2413.local_tail' does not depend on any axioms
'R2413.temporal_tail' does not depend on any axioms
'R2413.box_roundoff' does not depend on any axioms
'R2413.seam_counts' does not depend on any axioms
'R2413.seam_values' does not depend on any axioms
```

Source and log: `/Volumes/SANDISK SSD/lean-replay/r2413/F6.lean` and `F6.log`. The analytic steps (`log(1+x)\le x`, the exponential series, the Ward identities, the character expansion, and the Dirichlet moment formula) are written proofs, not kernel steps.

## Verdicts on the PROVED claims

1. Two-copy ISO-SD integral, lines 21–65. **HOLDS.** Every majorant forced by two independent copies of the eight blocks, the two Schwinger–Dyson equations, the central-link Ward identities and the value at \(s=0\) satisfies \(\int_0^\beta b\ge 5/2^{26}\) for \(\beta\ge 5/4\). The shift is \(u_Q-u=5\varepsilon uv/(1+15\varepsilon u^2)\). On \([1,5/4]\) the bounds \(\varepsilon\ge 1/8192\), \(u\ge 1/16\), \(v\ge 1/64\) and denominator \(\le 2\) give \(5/2^{24}\) on an interval of length \(1/4\). Both budget comparisons hold:
   \[
   12\cdot 10\cdot 20^3\cdot 5/2^{26}>1/1650\ge\log(1651/1650),
   \]
   \[
   96\cdot 8^4\cdot 5/2^{26}>1/449\ge\log(450/449).
   \]
   The integers are the theorems `star_margins` and `seed_budgets`. This rejects only a bound deduced from those constraints. Line 65 says it gives no lower bound on the two Wilson means. That limit is required, and it is stated.

2. Reduction to the rational comparison (1), lines 67–113. **HOLDS** as a sufficient test. The parity integration, the series for \(G\), the degree-32 tails at \(D=10^{14}\), the factor \(e^{9sV}\), and \(C_M<1+6/10^9\) for \(M=560000\) were re-derived and the integers are `local_tail`, `temporal_tail` and `box_roundoff`. A proof of (1) would prove \(1650 Z_A(23/10)^2\le 1651 Z_B(23/10)\). A failure of (1) would not refute it. The opposite inequality \(1650(D-560000)H_A^2>1651 D H_B\) would refute it, and was not proved. The dense-monomial count is an upper cost of one evaluator. It is not a rejection.

3. Pointwise comparison after parity integration, lines 114–116. **HOLDS.** On the stated seam field the integrand ratio is \([G(6s)/G(4s)]^{800}\) with \(s=23/10\). The kernel gives a truncated ratio above 51 and, with the tail, a true ratio above 50, and \(50>1651/1650\). The same ratio at the identity field is 1. Theorems `seam_counts` and `seam_values`. This rejects the pointwise sufficient test only. The averaged Wilson inequality stays open, as line 118 says.

4. F7 sentence, line 16 and the RESULT line. **HOLDS** as a citation of row 1331, not as a new proof. The count \(2^{2v+1}\) is the kernel size of the mod-two incidence map on a connected periodic slice. The note keeps that bound on the explicit spin-\(0,1/2\) vector and does not extend it to every certificate.

No PROVED claim fails. No claim needs a narrower scope than the note already writes.

## Rule 14

No. Each negative result rejects only the sufficient test that was run: the two-copy ISO-SD majorant, and the pointwise integrand comparison after this integration. Neither is used to stop F6, to move a band endpoint, or to deny the averaged Wilson inequality. The monomial cost is not used as a test. F7 is not rejected beyond the explicit basis named in row 1331.

## First unproved step

Stated correctly. Inequality (1),
\[
1650\cdot 10^{14}\,H_A(23/10)^2\le 1651(10^{14}-560000)\,H_B(23/10),
\]
is uncomputed. It is the remaining step of this certificate. A proof of it would prove the row 1326 rectangle at \(\beta=23/10\). It is strictly stronger than that rectangle by the factor \(C_M<1+6/10^9\), so it is not an equivalent restatement. It is not the lane crux. Row 2388’s crux items, \(E(r)\)/SeedSA, the October entrance and \(N(r)\), are different statements, and this finite box does not decide them. It is not a side step: it is the consumer inequality of item (6), up to a stated truncation window.

## Item (6) of row 2388

Yes, up to that step. The consumer quantifiers are the rectangle \(A=10\times 20^3\), \(B=20^4\), \(\beta=23/10\), ratio \(1651/1650\). The redo attacks that inequality, imports no size floor from the DIM count, and leaves F7 as the row 1331 basis bound. It does not deliver a passing certificate. The symmetric Grover comparison at \(s=11/5\) is extra and is also unproved. Both band endpoints stand: \(816009490/10^9\) and existential \(y_F>2^{2800}\).

RESULT: HOLDS for both PROVED claims: the two-copy ISO-SD integral is at least 5/2^26 for β≥5/4 and overspends both displayed budgets, and the seam integrand ratio at β=23/10 exceeds 50>1651/1650 while the identity field has ratio 1. Every integer constant in those claims was replayed in Lean 4.36.0 with an empty axiom list. Nothing in the PROVED text failed. No negative result rejects more than the sufficient test it names; F6 and the averaged Wilson inequality stay open. The first unproved step is correctly the signed comparison (1) at β=23/10: sufficient for the row 1326 rectangle, not equivalent to it, not the lane crux, and the direct remaining step of item (6). The redo did that item through this step, with no DIM size floor and with F7 left as the row 1331 basis bound. The certificate was not proved. E(r)/SeedSA, the October entrance and N(r) remain open.

## What was read before the verdict

CITED, FINISH.md line 71: rule 14 (a) and (d), owner sentence as in the provenance block.

CITED, `library/test-registry-2022-check.md` lines 88 and 105: item (6).

Read in full: `library/redo-2022-6.md` (241 lines).

Read for the constraints and the consumer, not as a prior verdict on this redo: `library/gap-sk-dual-neon.md` lines 304–337 (ISO-SD blocks and (7.1)); `lean/isosd/IsoSD.lean` lines 29–80 (`sd₁`, `sd₂`, `Feasible`); `library/gap-verified-compute-sizing-fable.md` lines 29–39 and 98–129; `library/gap-verified-compute-sizing-check-astra.md` lines 26–40 and 52; `library/gap-band-mid-fable.md` lines 118–119; `library/gap-obscheck-strong-astra62.md` lines 83–84. The carbon derivation comment in `carbon/bgsd_finite_loop_sdp.py` lines 64–92 was used only as a coefficient check of (SD1).

No earlier check of row 2394 was read.

## Hand re-derivation (before the kernel)

The consumer inequality, re-derived: on a 4-torus, \(N_p=6V\). For \(A=10\times20^3\) and \(B=20^4\), \(V_B=2V_A\) and \(N_B=2N_A\), so
\[
\partial_s(2\log Z_A-\log Z_B)=12\cdot10\cdot20^3\,(p_A-p_B).
\]
At \(s=0\), normalized Haar gives \(Z=1\). Thus \(1650 Z_A(\beta)^2\le1651 Z_B(\beta)\) is exactly the row 1326 rectangle at \(\beta=23/10\). The symmetric identity \(\partial_s(16\log Z_{n^4}-\log Z_{(2n)^4})=96 n^4(p_n-p_{2n})\) is the same counting. Both match the note.

`log(1+x)\le x` for \(x>0\) is the integral \(\int_0^x dt/(1+t)\le x\). It is not in the Lean file. It is the step from \(1/1650\) and \(1/449\) down to the logarithms.

The exponential comparison \(e^s\le(1-s/8)^{-8}\) for \(0\le s\le5/4\) follows from the series: with \(t=s/8\), \(e^t(1-t)=1+\sum_{k\ge2}t^k(1-k)/k!\le1\). Then \(e^s\le(1-5/32)^{-8}\), and \((32/27)^8<4\) is an integer statement in `star_margins`. The density bound \(d\nu_s/dq>1/16\) on \([1,5/4]\) follows: \(z_s<4\) and \(e^{sc}\ge e^{-s}>1/4\).

From that density, \(1-u\ge1/16\) and \(v\ge1/64\). From \(c\sinh(sc)\ge s c^2\) and \(\int c^2\,dq=1/4\), \(u\ge s/(4z_s)\ge1/16\). Hence \(\varepsilon=u(1-u)/32\ge1/8192\) and \(1+15\varepsilon u^2\le2\). The displayed shift is \(u_Q-u=5\varepsilon u v/(1+15\varepsilon u^2)\ge5/2^{24}\) on an interval of length \(1/4\), so the integral is at least \(5/2^{26}\). The factor \(4\cdot2\cdot8192\cdot16\cdot64=2^{26}\) is the integer form of that denominator.

(SD1) and (SD2) were re-derived for any density (left-invariant function) times \(\exp(s\sum c_i)\) on six unit quaternions. With \(X_\xi c=-\xi\cdot v\) and \(\Delta c=-3c\),
\[
3u=s(1-q_2+v_p+Kv_c),
\]
and the test \(g=c_1^2\) gives
\[
-1-su+4q_2+sq_3-sw_p-Ks w_c=0.
\]
These are Lean’s `sd₁` and `sd₂` at \(K=4\). The factor \(1+\varepsilon S\) is invariant under \(q_i\mapsto h q_i\), so both laws satisfy both equations. The eight blocks were checked as moments of \(Q_s\): ordinary Grams from the random quaternions; the reflection kernel \(1+\varepsilon S=1-\varepsilon(2+|V|^2/2)+\varepsilon(q_1+V)\cdot(q_2+V)\) with nonnegative constant (\(\varepsilon\le1/128\), \(|V|\le4\)); spin \(3/2\) by nonnegative character multiplicities; chair and `mono_R` by \(0\le m\le u^2+15\varepsilon\le u\le u_Q\), using \(|S|\le15\) so \(\mathrm{Var}(S)\le225\). Permutation symmetry identifies the opposite and perpendicular pairs. This is the feasible set of `Feasible` at slack \(t=0\), hence also at the finite-cube slack.

The budget arithmetic is the comparison of \(960000\cdot5/2^{26}\) with \(1/1650\) and of \(393216\cdot5/2^{26}\) with \(1/449\). It is an obstruction to a majorant that depends only on two independent ISO-SD copies. It is not a lower bound on the Wilson means. The note says this at lines 64–65.

The parity count is consistent. Each temporal plaquette meets exactly one even-spatial-parity temporal link. Integrating those \(V/2\) links produces \(G(r)=\sum_j(r^2/4)^j/(j!(j+1)!)\) with \(r=s|W_e|\). The factor \(e^{9sV}Z\) matches \(3V\) spatial factors \(\exp(s(1+x_p))\) times these stars. Truncation at degree 32 with \(D=10^{14}\) and \(C_M=D/(D-M)\) gives the sandwich in lines 96–102. Inequality (1) is sufficient for the rectangle and not necessary. The opposite polynomial inequality would refute it. Neither was evaluated.

The seam configuration: two time blocks, direction-1 links from \(x_1=19\) to \(x_1=0\) set to \(-I\) only on times \(10,\ldots,19\). Spatial plaquettes stay at trace \(+1\). On the long torus the even-parity stars with one negative staple are exactly the 800 links at the two time joins (2 joins \(\times\) 400 transverse sites). The Lean skeleton `marked` / `starLoss` / `parityCount` matches that count: 4 time-site pairs times 200 even transverse sites. The quotient of integrands is \([G(6s)/G(4s)]^{800}\). The order-32 integer recurrence is the cleared truncation, and the tail comparison \(51 D/(D+1)>50>1651/1650\) is the right sufficient step for a pointwise failure. At the identity field the same quotient is 1. The averaged inequality is not decided.

F7’s sentence matches row 1331: the count \(2^{2v+1}\) is the kernel size of the mod-two incidence map (\(3v-(v-1)=2v+1\)), for the spin-\(0,1/2\) basis only. The redo does not turn it into a general cost rejection.

Item (6) asked for one exact certificate with the consumer’s quantifiers and no DIM size floor, leaving F7 as that basis bound. The rectangle inequality is the consumer. (1) has those quantifiers and was not proved. No DIM floor is used to stop the line.
