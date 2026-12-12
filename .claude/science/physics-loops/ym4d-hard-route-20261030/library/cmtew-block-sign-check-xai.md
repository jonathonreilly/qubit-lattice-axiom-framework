Landed by the lead 2026-12-12 from `committee/codex-W/return-block-check-xai.md` (written 2026-12-10, grok-4.7 --reasoning-effort xhigh, laptop; unedited apart from masked home paths). FINISH row 2427.

# Check 2427 — Wilson stiffness, first side-three block (xAI)

Provenance: Grok 4.7, effort not stated in the launch brief, clone commit 771e8e95d33fe0d3941944ca2a449b89acb01498, not an audit.

Scope of this file: independent check of `return-block-sign.md` (copy of `library/cmtew-block-sign.md`, FINISH row 2425) against primary definitions in `library/gap-wpar-astra62.md` (2189.12) and `library/redo-2022-1.md` (2a), (3a), (4), (6). Earlier checks and the numerical guide are not read until a verdict is derived from those sources and from a separate computation.

Status: complete. The upper bound and the one-block decrement were rebuilt on a separate real-space path. The printed lower endpoint was not rebuilt.

## Score normalization and sign

CITED from `gap-wpar-astra62.md` lines 567–579, tag (2189.12). For the identity-output law at pin strength \(s\),
\[
\frac{H(p)-H(0)}{w(p)}=\frac{s^2}{w(p)}(\operatorname{Var}Z_0-\operatorname{Var}Z_p),\qquad w(p)=4\sin^2(p/2).
\]
The direct second derivative contributes the same diagonal \(s\,\mathbb E\operatorname{Re}M\) at every momentum. The negative-log Hessian contributes the negative score covariance. Those diagonals cancel, so the momentum difference is the variance difference above. Variance is the complex second moment \(\mathbb E|Z-\mathbb EZ|^2\).

CITED from `redo-2022-1.md` lines 20–25 and 132–136, tags (3a) and (4). At \(s=y=Y=2^{2^{41}}\), with both the Wilson and pin coefficients equal to \(Y\),
\[
D_Y=Y+J+R_Y,\qquad |R_Y|\le\rho=\frac{2b^{-2}h^{-6}}{Y},\quad b=2^{-63},\; h=2^{-2^{30}}.
\]
CHECKED (this check, exact powers). \(\rho=2^{127+6\cdot 2^{30}-2^{41}}\) and the exponent \(127+6\cdot 2^{30}-2^{41}+2^{40}=127-1018\cdot 2^{30}<0\), so \(\rho<2^{-2^{40}}\). The factor \(1/Y\) is required: the scaled covariance remainder in (1) is \(O(\varepsilon^4)\), the score covariance remainder is \(O(\varepsilon^6)\), and \(Y^2\varepsilon^6=1/Y\).

The stiffness change is \(Y-D_Y=-J-R_Y\). A positive decrement is \(Y-D_Y>0\).

- If an enclosure \(J\in[l,u]\) has \(u<-\rho\), then \(Y-D_Y\ge -u-\rho>0\).
- If \(l\ge\rho\), then \(Y-D_Y\le -l+\rho\le 0\), so a strict decrement is refuted.
- If \(l<\rho\le -u\) fails, the enclosure does not decide the sign. Any proved one-sided piece is recorded separately.

PROVED in `redo-2022-1.md` (6), and used here as an imported bound: \(-1/4-1/50\le J_\parallel\le -20/81+1/50=-919/4050<0\). The charged sum \(J_\perp\) is what row 2389 left open. Periods: untwisted tori, coarse periods even and at least 4, fine periods three times as large. Limit order: bulk limit at fixed nonzero compatible \(p\), then \(p\to 0\).

## What the submission asserts

The submission, lines 17–22, asserts, conditional on row 2389,
\[
-24961272/10^6\le J\le -344717/10^6,
\]
\[
Y-D_Y\ge 344717/10^6-\rho>344716/10^6.
\]
CHECKED (this check, exact fractions). With the printed \(T\), \(\varepsilon=154/100000\), \(c_L\), \(i_*=2715764769/3906250000\), ghost \(-77/20736\) and neutral upper \(-246671/10^6\), the sum equals the printed numerator \(-6662468701884755209242829/19327352832000000000000000\), which is \(\le -344717/10^6\). The same pieces without the neutral term are \(\le -98046/10^6\). Adding the imported \(-919/4050\) gives exactly \(-13160863/40500000<0\). The root comparisons \(\sqrt N<301481/250000\), \(\sqrt{E_F}<16489/500000\) and \(\sqrt{E_IE_A}<11/100000\) hold by cross-multiplication, and \((301481/250000+14\cdot 16489/500000)^2/4=i_*\).

The archive embedded in the submission has SHA-256 `513c0e5840fca2a47ea3eaa48b5b7189d9b45d074b5caaecda7b001181668d7e`, matching the claimed digest. It was extracted under `check-xai/dl/replay/`.

These fraction checks do not certify the interval. The sign is carried by the trace centre \(T\), the quadratic price \(i_*\), the spin constant \(c_L\) and the stability constant 14 in the residual. A stability constant twice as large would move the charged upper bound across zero.

## Independent word table

CHECKED (this check, a separate real-space accumulator in `check-xai/dl/work/spin_indep.py` and `stencil_indep.py`). The marks are the face words of weight 25, the straight pin of weight 13, the six detours of weight 2, and the eight-mark divergence of weight 25 off the root. The angle jet on a direction-2 link (axis index 1) is \(s(18,6v_0,v_0^2)\), using the pre-step coordinate. This is the submission's integer jet at lines 409–416 and 827–833, reimplemented without importing the replay builders.

The two spin integers match the submission at lines 830–832 exactly:
\[
\sum |405000 D_{0,ij}(z)|^2=1301474140704,
\]
\[
-\sum H_{ij}(z)H_{ji}(-z)=85528850243413063680,\qquad H=(1250K')(405000D_0).
\]
Hence
\[
c_L=(3/128)^2\cdot\frac{85528850243413063680}{(1250\cdot405000)^2}-2\cdot(3/128)\cdot\frac{1301474140704}{405000^2}
=-318290781191359/1687500000000000.
\]
That equality is the polarization identity for the trial \(\mathcal T=C'^{-1/2}(3D_0/128)C'^{-1/2}\). Dropping \(\|Y-\mathcal T\|^2\ge0\) is the only inequality in this step.

The same accumulator matches the replay's unreduced fields entry for entry: \(K'\) 6596 nonzeros, \(G_1\) 2924, \(G_2\) 2924, \(F\) 4624, \(D_0\) 1848, \(U\) 2316, \(L\) 1774, with zero disagreements. After the same gcd reduction the denominators are \(625,22500,22500\).

CHECKED (this check, `a_pipeline.py` and `a_bare.py`). Replaying the reduction on these independent fields reproduces the certificate's reduced \(A\) at denominator \(5062500000000\), entry for entry, 251028 nonzeros. The bare integer identity holds at all 251172 positions that either side occupies:
\[
288a=640000(U+U^*)+50000000(L+L^*)-3\{G_2(DG_1)-G_1(DG_2)\},
\]
with \(U,L,G_i,D\) the unreduced numerators. A first comparison that scaled each term to the common denominator and then multiplied by the same coefficients was wrong and is withdrawn. The coefficients are already the scalings: \(640000=1458000000000000/(2\cdot625^2\cdot54^2)\) and \(50000000=1458000000000000/(2\cdot14580000)\), and \(1458000000000000=64\cdot7500^2\cdot405000=288\cdot5062500000000\). The commutator therefore enters as \(-3/64\) times the physical product, which is the factor stated in the submission at line 828.

## Cosine table and the factor 14

CHECKED (this check, rational Taylor). \(\pi/4=4\arctan(1/5)-\arctan(1/239)\) with an alternating remainder gives a rational enclosure of \(\pi\) inside \((333/106,355/113)\). The cosine Taylor polynomial of degree 34, with the next-term remainder, places \(S(2-2\cos(j\pi/24))\) inside every positive-width entry of `Cells.lean` for \(S=65536\). The five exact anchors are identities: \(j=0,8,12,16,24\) give \(0,S,2S,3S,4S\).

CHECKED (Lean 4.36.0 kernel on the mini, this check's replay, not the original receipt). `R2425.lean` was replayed alone. A direct `lean EllipticGap.lean` then stopped because the kernel did not find a compiled `Cells` import (`elliptic.log`). `Cells.lean`, `R2425.lean` and `EllipticGap.lean` were therefore replayed as one file `GapAll.lean` under `"/Volumes/SANDISK SSD/lean-replay/r2427"`, with `-j1 -M 4000`, after the free-memory reading 80 percent. Exit status 0. No `sorry` and no `native_decide`. The axiom lines, verbatim, are:

```
'Cell2425.cosTable' does not depend on any axioms
'Cell2425.band7' depends on axioms: [propext]
'Cell2425.band6' depends on axioms: [propext]
'Cell2425.band5' depends on axioms: [propext]
'Cell2425.band4' depends on axioms: [propext]
'Cell2425.band3' depends on axioms: [propext]
'Cell2425.band2' depends on axioms: [propext]
'Cell2425.band1' depends on axioms: [propext]
'Cell2425.band0' depends on axioms: [propext]
'Cell2425.cellsTotal' does not depend on any axioms
'R2425.axialControl' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.transversePoisson' does not depend on any axioms
'R2425.haarMoment' does not depend on any axioms
'R2425.finiteComparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.neutralBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.stripConstants' does not depend on any axioms
'R2425.externalBounds' does not depend on any axioms
'R2425.jets' does not depend on any axioms
'R2425.momentBudget' does not depend on any axioms
'R2425.residualBudget' does not depend on any axioms
'R2425.matchedIntervals' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.chargedZero' does not depend on any axioms
'R2425.affineTraces' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.matchedBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.completedBudget' does not depend on any axioms
'R2425.originArithmetic' depends on axioms: [propext, Classical.choice, Quot.sound]
'R2425.patchBudget' does not depend on any axioms
'EllipticGap2425.slabs0' depends on axioms: [propext]
'EllipticGap2425.slabs1' depends on axioms: [propext]
'EllipticGap2425.slabs2' depends on axioms: [propext]
'EllipticGap2425.slabs3' depends on axioms: [propext]
'EllipticGap2425.slabs4' depends on axioms: [propext]
'EllipticGap2425.slabs5' depends on axioms: [propext]
'EllipticGap2425.slabs6' depends on axioms: [propext]
'EllipticGap2425.slabs7' depends on axioms: [propext]
'EllipticGap2425.scalar4' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The eight `slabs` theorems are the 330 sorted boxes for \(K'\succ I/14\). The predicate matches the three cross-multiplied inequalities in the submission at lines 777–787, with outward rounding, once the cosine table is granted. `scalar4` is the arithmetic identity \(2\cdot4\cdot(8\cdot77)/(81\cdot4\cdot8^4)=77/20736\). The band theorems are the neutral box numerators. They are not required for the sign if the charged upper bound and the imported \(-919/4050\) are used.

The identification of the symbol of \(K'\) with the Schur form in lines 751–775 is analysis in the submission. The kernel checks the inequalities for that form. It does not by itself derive the symbol.

## Column residual

CHECKED (this check, `residual_indep.py`). The 32 isometries that fix axes 0 and 1, reflect all four axes and may swap the last two, produce 40 orbits. The representative list and the multiplicities are exactly the list in the submission at lines 821–825, and the multiplicities sum to 324.

The untrusted dyadic proposer in the certificate (`fey_inttrial.py`, exit 0, ten batches) wrote the forty columns. They were multiplied by a CSR matrix built from the independent reduced stencil, with \((Ka)(x)=\sum_z K(z)a(x+z)\), on the radius-6 ball of 1289 cells. The cleared residuals are the submission's formulas
\[
v_F=4194304\,f-9b_F,\qquad v_I=625\cdot2^{24}\,i-b_I,\qquad v_A=65536\,a-31640625\,b_A,
\]
where \(b_X=(625K')a_X\) and the physical trial is \(a_X/2^{24}\). The prose line \(b_X=(625K')(2^{24}a_X)\) is one factor \(2^{24}\) larger than the clearing that the denominators \(L_F,L_I,L_A\) actually implement. The six weighted integers match the submission at lines 846–852 exactly:
```
409335077716706
9685468335266927882
566000668651166044
256796938659885393399050645776
-51142926819832632136
-61108956282276
```

CHECKED (this check, exact fractions, `close_bound.py`). Dividing by \(D^2\), \(L_F^2\), \(L_I^2\), \(L_A^2\), \(5062500000000\,D\) and \(D L_I\) reproduces the printed
\[
\begin{aligned}
N&=204667538858353/140737488355328,\\
E_F&=4842734167633463941/4453022092492800000000,\\
E_I&=141500167162791511/27487790694400000000,\\
E_A&=16049808666242837087440665361/6879707136000000000000000000000000,\\
T&=-838409094408605067181849/1391569403904000000000000.
\end{aligned}
\]
Cross-multiplication gives \(\sqrt N<301481/250000\), \(\sqrt{E_F}<16489/500000\) and \(\sqrt{E_IE_A}<11/100000\). Therefore the trace error is at most \(154/100000\) and the quadratic cost is at most \(i_*=2715764769/3906250000\), once \(K'\succ I/14\) is granted for the symbol used in the column test. The charged price is
\[
T+\frac{154}{100000}+i_*+c_L-\frac{77}{20736}
=-\frac{1894971251462483209242829}{19327352832000000000000000}
\le-\frac{98046}{10^6}.
\]
Adding the imported neutral upper \(-919/4050\) gives exactly \(-13160863/40500000\). Adding \(2^{-40}\) still leaves a negative number. Adding the sharper neutral upper \(-246671/10^6\) reproduces the printed numerator
\[
-\frac{6662468701884755209242829}{19327352832000000000000000}\le-\frac{344717}{10^6}.
\]
Replacing the ghost term \(-77/20736\) by zero and then adding \(-919/4050\) still gives the negative value \(-18626522632467449627728487/57982058496000000000000000\).

The constant 14 is sign-critical for the quadratic term. The ghost constant is not: dropping it leaves a margin near \(3/10\).

## What the enclosure gives

Let \(u\) be an upper bound for \(J\) and keep \(|R_Y|\le\rho\). Then \(Y-D_Y=-J-R_Y\ge -u-\rho\).

- At the primary neutral upper, \(u=-13160863/40500000<-\rho\), so
  \[
  Y-D_Y\ge\frac{13160863}{40500000}-\rho>0.
  \]
  This is a volume-independent decrement of the first side-three block at \(s=y=Y\), in the order fixed in (2189.12): bulk limit at fixed compatible \(p\neq0\), then \(p\to0\).
- At the submission's sharper endpoint, \(u=-344717/10^6<-\rho\), so \(Y-D_Y\ge344717/10^6-\rho>344716/10^6\), if the sharper neutral box is granted.
- The printed lower endpoint \(-24961272/10^6\) was not rebuilt. The killed-walk constant \(\gamma\) and the four Schur screens \(s_D,s_E,s_Z,s_T\) were not recomputed. They are not used by the upper bound. No lower bound \(l\ge\rho\) was found, so nothing here refutes the decrement.
- Inside an unresolved interval the sign of \(Y-D_Y\) would remain open and only the bound-consistent range \([-u-\rho,-l+\rho]\) would survive. That range is not the situation for the upper bound above.

## Scope, and the other claims

CITED from the submission, line 40: "The second induced law, iteration, crossover and a spectral gap require separate estimates." The same limitation is repeated at line 405. The RESULT line at line 7131 claims the two-sided interval and the decrement conditionally on row 2389, and names a stiffness estimate for the second induced law as the first unproved continuation. No endpoint of a flow and no physical gap is claimed as proved.

There is no adverse test in the submission. A search for that word returns nothing. Rule 14 is not triggered. The sign obtained here is the decrement asked for in (2189.12), so it does not refute that blocking rule.

Colour split, CITED from `redo-2022-1.md` lines 160–169: \(J=J_\parallel+J_\perp\) is one real colour along the score direction \(T\) plus the two perpendicular colours together. The complex score variance is the sum of the real and imaginary Fourier components. The elliptic price is the submission's expression for \(J_\perp\). The Haar term in (2a) is part of the imported expansion. The submission's statement that the same Haar term sits inside the regrouped determinant, rather than being added again, was read and not recalculated from the chart.

The constant-mode charged square is recorded in the submission at lines 264–278 and bounded by the replayed theorem `R2425.chargedZero`. The submission says it cancels against its determinant partner and supplies no \(p^2\) bound. That cancellation was not recomputed. The sign uses the momentum-subtracted elliptic price.

Gauge count, as written in the submission: 324 oriented links, 80 nonroot divergences, and \(81\cdot4-80=244\) free links, with \(\log\det K_{\mathrm{tree}}=\log\det(H+GG^*)-2\log\det(G^*G)\). This is analysis. The finite stencil includes those divergence marks; that part was rebuilt.

Connectedness of the seven Wick terms in (2a) is replaced, in the decisive route, by the second derivative of the log determinant. The algebraic passage from that derivative to \(T+14\sqrt{E_IE_A}+(\sqrt N+14\sqrt{E_F})^2/4+c_L-77/20736\) was checked as a chain of loosenings: the nonnegative squares are dropped, \(q'(F)\le\|C'F\|_F^2\), and the spin trial contributes \(c_L\). The determinant identity itself is the submission's analysis.

Lean, in this check, verified the finite comparisons in `R2425.lean`, the cosine-box bands, the 330 stability boxes, and the arithmetic identity for \(77/20736\). It did not verify the 23,009 projected-word receipts. Those integers were recomputed by the convolution above instead. The original full axiom transcript was not replayed.

## Verdicts

| Claim | Verdict |
|---|---|
| \(D_Y=Y+J+R_Y\), \(\|R_Y\|\le\rho<2^{-2^{40}}\), at Wilson and pin strength \(Y\), limits as in (2189.12) | CITED from `redo-2022-1.md` (4) and (2189.12). The exponent was checked here. |
| \(-1/4-1/50\le J_\parallel\le-919/4050\) | CITED from `redo-2022-1.md` (6). |
| Spin integers and \(c_L\) | CHECKED, independent word table. |
| Reduced \(K',F,D_0,A\) and the bare identity \(288a=\cdots\) | CHECKED, independent word table. |
| Six residual integers, \(N,E_F,E_I,E_A,T\), and the root bounds | CHECKED, independent convolution. |
| \(K'\succ I/14\) for the stated Schur form, on all real momenta up to sign and permutation | CHECKED, Lean replay of the 330 boxes, after the cosine table was enclosed. The Schur form itself is analysis. |
| Charged price \(\le-98046/10^6\) | CHECKED as rational arithmetic from the pieces above, conditional on the elliptic completion and on the ghost tail being nonpositive. |
| \(J\le-13160863/40500000<-\rho\) and \(Y-D_Y\ge13160863/40500000-\rho>0\) | CHECKED on those conditions, using (6). |
| Sharper neutral \(-246671/10^6\) and \(J\le-344717/10^6\) | Finite box arithmetic CHECKED by the Lean replay. The integrand identification is the submission's argument at lines 180–182 and 247–253. |
| Printed lower endpoint \(-24961272/10^6\) | Not rebuilt. First missing piece: \(\gamma\) and \(s_D,s_E,s_Z,s_T\). |
| Second induced law, iteration, crossover, spectral gap, physical endpoint | Not claimed as proved. Lines 40, 405 and 7131. |
| Adverse test | None is proposed. |

No failing inequality was found in the upper bound.

The surviving statement is conditional on row 2389's expansion (4) and on the submission's elliptic completion, including a nonpositive ghost tail past length 4. With the primary neutral bound (6),
\[
J\le-\frac{13160863}{40500000},\qquad
Y-D_Y\ge\frac{13160863}{40500000}-\rho,
\]
where \(\rho=2^{127+6\cdot2^{30}-2^{41}}<2^{-2^{40}}\). The same finite data also give the submission's upper endpoint \(-344717/10^6\) once the sharper neutral box is granted. The error beyond \(\rho\) in the decrement is zero at the level of these inequalities: the displayed room is already \(-\,u-\rho\).

RESULT: The one-block decrement survives: conditional on redo-2022-1 (4) and (6) and on the written elliptic completion, \(J\le-13160863/40500000<-\rho\) and \(Y-D_Y\ge13160863/40500000-\rho>0\), with the six residual integers, \(c_L\) and the factor-14 boxes checked on a separate path. Nothing failed in that upper bound. The printed lower endpoint was not rebuilt; its first missing piece is the killed-walk tail. The first unproved continuation is a stiffness estimate for the second induced law.

