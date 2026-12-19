Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2404; copied unchanged from ~/ym4d-lead/grok-check-r1/check.md (home and tmp paths masked); not an audit.

# Check r2404 — redo-2022-1 (row 2389) against test-registry-2022-check item (1) (row 2388)

Provenance: Grok 4.7, effort as launched (not separately named in the brief), clone commit `613208b1cd81a1f62edd14c599443a25742b4e0d`, not an audit.

This file is the checker record. Claims below are labeled PROVED, CHECKED, ARGUED, GUESSED, or CITED. The author text is evidence of what was claimed, not evidence that it is true. No earlier check of row 2389 was read. Item (1) of `library/test-registry-2022-check.md` was read as the assignment, after the primary note `library/gap-wpar-astra62.md` and `library/redo-2022-1.md`.

## Assignment and rule

CITED, FINISH.md line 71, rule 14, owner text: "If we find our completion tests were wrong we need to redo everything they rejected. We should have the highest possible bar on a test." Clause (a): a test is any text used to reject, discard, kill, park or deny credit. Clause (d): when a test is found wrong, every item it rejected is reopened and redone under the corrected test.

CITED, `library/test-registry-2022-check.md` line 78, item (1): prove or refute the volume-independent decrement of the interacting long-wavelength Hessian in (2189.12), for one changed block at \(s=y=2^{2^{41}}\).

CITED, `library/gap-wpar-astra62.md` lines 573–577 and 605: (2189.12) is
\[
\frac{H(p)-H(0)}{w(p)}=\frac{s^2}{w(p)}(\operatorname{Var}_{\pi_I}Z_0-\operatorname{Var}_{\pi_I}Z_p),
\]
and the first unproved step named there is a positive volume-independent decrement of that Hessian on one changed bare block at \(s=y=2^{2^{41}}\). The changed block is the seven-path polar mean with straight weight \(13/25\) and six detour weights \(2/25\) (source lines 469–473).

CHECKED: the redo's law \(\pi_I\) (redo lines 20–26) is the bare Wilson weight times the soft pin, both at coefficient \(Y\), which is the bare-parent reading of (2189.12) at \(s=y=Y\).

## Finite constants (Lean 4.36.0)

CHECKED: replay started at 71 percent free memory, in the folder named in the brief, with `lean -j1 -M 4000` on Lean 4.36.0 (commit `611c117bfaf7`, Release). Source: the author's six theorems, plus four theorems for constants the note uses and does not isolate. Exit 0. No `sorry`, no `native_decide`. Axiom prints, verbatim:

```text
'W10Redo.cellBounds' does not depend on any axioms
'W10Redo.chartBounds' does not depend on any axioms
'W10Redo.covarianceBounds' does not depend on any axioms
'W10Redo.clusterBounds' does not depend on any axioms
'W10Redo.colourBounds' does not depend on any axioms
'W10Redo.wickBounds' does not depend on any axioms
'W10Redo.rhoExponent' does not depend on any axioms
'W10Redo.returnInduction' does not depend on any axioms
'W10Redo.decaySlot' does not depend on any axioms
'W10Redo.neutralEndpoints' does not depend on any axioms
```

PROVED in that kernel run:

- Cell arithmetic: \(3^4=81\), free links \(4\cdot81-80=244\), loss count \(6\cdot81+4=490\), weights \(13+12=25\) and \(13-12=1\), \(24<25\), \(3(36^2+1)<2^{12}\), \(8\cdot244\cdot81\cdot2^{12}<2^{32}\), \(490\cdot81\cdot5^2<2^{24}\).
- Covariance and cluster ceilings used for \(H_0\), \(H_T\), \(N_R\), \(bR<513\), and the closure \(2(4+513)+2^{27}+1400+310<2^{30}\).
- Colour arithmetic: \(40/81\) from \(81(244-4)=40\cdot486\), \(\|R\|_2^2=11352/25^4<(9/50)^2\), and \(4(3+2)\cdot6=5\cdot24\) (the integer form of \(20/24=5/6\)).
- Truncation: \(2^{70}/2^{58}=4096\) and \(1800+58+2048<4096\), so the Cauchy tail is below \(2^{-2048}\).
- Remainder exponent: \(127+6\cdot2^{30}<2^{40}\). This is \(\rho=2^{127+6\cdot2^{30}-2^{41}}<2^{-2^{40}}\).
- Gaussian return ceiling used by (2189.7): \(3\cdot13^2+18\cdot2^2=579\), \(25^2=625\), and \(625+28\cdot579\le27\cdot625\).
- Neutral endpoints: \(-20/81+1/50=-919/4050\), \(-1/4-1/50=-27/100\), \(27/100>919/4050\), and \(20/81>1/50\).

## Real estimates used as proof steps

PROVED by hand, this checker. On \((0,\pi]\), \((1-\cos\theta)/\theta^2\) decreases from \(1/2\) to \(2/\pi^2\). The numerator of its logarithmic derivative is \(\theta\sin\theta-2+2\cos\theta\), whose second derivative is \(-\theta\sin\theta\le0\). Since \(2/\pi^2>1/8\), \(q(\exp v)=1-\cos|v|\ge|v|^2/8\) for \(|v|\le\pi\), with the quaternion exponential \(\operatorname{Re}\exp(v)=\cos|v|\).

PROVED by hand. \(K\) has range at most 4 and \(mI\preceq K\preceq M_*I\) with \(m=2^{-32}\), \(M_*=2^{24}\), so
\[
|C_{ij}|\le m^{-1}(1-2^{-56})^{\lceil d/4\rceil}\le m^{-1}\exp(-d\cdot2^{-58})\le m^{-1}\exp(-d\cdot2^{-60}).
\]
The constant \(\sigma=2^{-60}\) holds. The integer slot \(32+24+2=58\le60\) is the kernel theorem `decaySlot`.

PROVED by hand. For \(t\ge0\), \(e^t\ge1+t+t^2/2\), so \(z_1^2/2\le b^{-2}e^{bd_\infty(0,z)}\) with \(b=\sigma/8=2^{-63}\). Combined with (1) at \(\varepsilon=Y^{-1/2}\), the interacting remainder satisfies \(|\mathcal R_Y|\le\rho\) with \(\rho\) the power of two above, hence \(|\mathcal R_Y|<2^{-2^{40}}\).

PROVED by hand. Homogeneous Taylor component \(k\) has parity \((-1)^k\). In the two-point function of \(\xi\), an integrand of odd total degree is odd under \(X\mapsto-X\) and has Gaussian expectation zero, so only even powers of \(\varepsilon\) survive. The action need not be an even function. The conclusion at redo line 99, that odd coefficients through degree three vanish, holds. A direct sample of the seven-path mean shows \(q(M(X))\ne q(M(-X))\) and a nonzero even degree-2 piece of \(\xi\); that does not put odd powers into the covariance.

PROVED by hand. For three independent colours of variance \(v\), the expected Hessian of \(|F|^4\) is \(20v\,I\). For centered Gaussians, \(\operatorname{Cov}(L_0L_z,|F|^4)\) equals the contraction of that Hessian against the two cross-covariances. Dividing by 24 gives the factor \(5/6\). The symbol in redo line 149 has the right coefficient.

PROVED by hand. If \(C^{-1}=Q^*Q+d^*d\), then the block operator with off-diagonal \(QCd^*\) is an orthogonal projection, and \(2P-I\) is an involution, so \(\|QCd^*\|\le1/2\).

PROVED by hand. On a direction-2 edge, the two direction-1 detours have phase factors \(e^{\pm ip/3}\) against the straight path, and the other four detours are unshifted at this order. With \(Q_{\mathrm{mean}}=S+w\sum c_k\),
\[
\sum_{i=\pm1}w\,\delta_i=w(1-2w)(c_{+1}+c_{-1})-2w^2\sum_{\mathrm{other}}c_k.
\]
The strip coefficients at redo line 191 are the ones this identity produces. With three unit faces on each disjoint strip, \(\|R_{\mu\nu}\|_2^2=11352/25^4<(9/50)^2\). Two pairs, the prefactor \(1/9\), and \(\|QCd^*\|\le1/2\) give modulus at most \(1/50\).

PROVED by hand. The trial curl on the \(81N\) faces of type 12 has squared modulus \((2-2\cos(p/3))/(9N)\). Division by \(w(p)=4\sin^2(p/2)\) tends to 1, so the first term of (7) tends to \(-\bar v_{12}/2\). The trace bounds \(N+3\le\operatorname{Tr}(QCQ^*)\le4N\) give \(40/81\le\bar v_{12}\le1/2\). The upper bound is the rank bound: \(QCQ^*\preceq I\) and \(\operatorname{rank}(Q)\le4N\). Redo line 156 says the upper bound "uses \(Q^*Q\preceq K\)". That comparison alone yields \(\operatorname{Tr}\le244N\), not \(4N\). The rank bound repairs the sentence. The inequality \(40/81\le\bar v_{12}\le1/2\) stands, and with the \(1/50\) modulus it is (6):
\[
-\frac{27}{100}\le J_\parallel\le-\frac{919}{4050}<0.
\]

PROVED by hand, small-momentum input from the source. For the principal alias \(\theta=p/3\), each \(D_i=2-2\cos\theta_i\le1\). The source bound \(1-B_\nu^2\le(2w+2/3)|p|^2/9\) follows from \(1-B\le D_\nu/3+wD\) and \(1+B\le2\). Inversion of \(|p|^{-2}+O(1)\) is \(|p|^2+O(|p|^4)\). The tree contribution to \(D_Y\) is exactly \(Y\). The induction ceiling \(1+28c\le27\) is the kernel theorem `returnInduction`; the limit coefficient does not need the global 27.

## Verdict on each PROVED claim

1. Redo lines 11–15 and 32–48, local coercivity, \(m=2^{-32}\), \(M_*=2^{24}\), \(\sigma=2^{-60}\). **HOLDS.**
2. Redo lines 52–101, expansion (1), including vanishing of odd orders and the polymer smallness \(e^{4+bR}H_1 h\max(1,H_T)<2^{-310}\). **HOLDS.** The integer closure is `clusterBounds`; the parity step is the homogeneity argument above.
3. Redo lines 104–138, ordered limits exist and \(D_Y=Y+J+\mathcal R_Y\) with \(|\mathcal R_Y|<2^{-2^{40}}\). **HOLDS.** The exponent is `rhoExponent`.
4. Redo lines 142–158, identity (5) and \(100/243\le(5/6)\bar v_{12}\le5/12\). **HOLDS.** Line 156 is completed by the rank bound above; the displayed inequalities are unchanged.
5. Redo lines 162–195 and 197–205, neutral interval (6), including the scalar Wick check of (7). **HOLDS.**
6. Redo lines 207–213, the charged-square shortcut is already nonzero on the constant probe. **HOLDS.** The cross derivative of the plaquette at the stated pair of links has \(t\)-derivative of modulus \(2/\sqrt N\) at \(t=0\). For a symmetric matrix \(A\) and \(C\succeq\lambda I\), \(\operatorname{Tr}(CACA)\ge\lambda^2\operatorname{Tr}(A^2)\), so the squared Hilbert–Schmidt norm is at least \(4/M_*^2\), uniformly in volume.
7. Redo lines 216–239, \(|F_n-J|<2^{-2048}\) with \(n=2^{70}\), and the two sufficient tests at \(2^{-2047}\). **HOLDS** as an error bound. The signed sum is unevaluated, as the note says.
8. Redo lines 341–343, scope: a proved sign on this block would still need an interacting return before an explicit weak endpoint; the pinned floors \(y_F>2^{2800}\) and \(816009490/10^9\) do not move; no bearing on \(E(r)\)/SeedSA, the October entrance, or \(N(r)\). **HOLDS** as a scope statement. CITED from the yardstick paragraph after FINISH rule 13 and from item (1), lines 38–42 and 78.

No PROVED claim fails, and none holds only on a strictly smaller set than the sentence states.

## Negative results and rule 14

CHECKED. The note contains one negative mathematical result: dropping the charged Hilbert–Schmidt square, while subtracting the full zero-mode response, loses an order-one term on the constant probe (lines 207–213). The tested statement is that shortcut. The same paragraph says the failure is no counterexample to the charged coefficient or to the Wilson exit. The result is not used to stop the line.

CHECKED. The rational test \(F_n\) is stated as sufficient in both directions (line 238). A value between the thresholds is said to call for a tighter enclosure, not to decide the sign. The sentence that failure to prove \(J_\perp<919/4050-\rho\) has no exclusion force (line 341) matches the logic: that bound is sufficient for the decrement and stronger than the exact comparison.

CHECKED. No negative result in the note rejects, discards, kills, parks, or denies credit beyond the statement it tests. The decrement itself is left unproved and unrefuted (lines 11 and 343).

## First unproved step

CHECKED. Given \(D_Y=Y+J_\parallel+J_\perp+\mathcal R_Y\), which is claim 3 and claim 5 above, \(Y-D_Y>0\) is the same statement as \(J_\perp<-J_\parallel-\mathcal R_Y\). The note's first unproved step (lines 16 and 343) is that comparison. It is stated correctly. It is an equivalent restatement of the assigned decrement. It is not a side step. It is not a lane crux: item (1) already separates this Hessian decrement from \(E(r)\)/SeedSA, the October entrance, and \(N(r)\), and the redo does not claim those.

The sufficient bound \(J_\perp<919/4050-\rho\) is strictly stronger than the exact comparison. The note labels it as sufficient and gives it no exclusion force. That labeling is right.

## Did the redo do what item (1) asked?

CHECKED. Item (1) asks for a proof or a refutation of the volume-independent decrement on this block at this coupling. The redo works on that block, that coupling, and (2189.12). It proves the ordered limit, the remainder bound, and the neutral interval. It does not prove the decrement, and it does not refute it. The assigned decision is not reached. Because the remaining comparison is equivalent to that decision, the note does not replace the target by a weaker one.

RESULT: PROVED claims in `library/redo-2022-1.md` hold for one changed bare block at \(s=y=2^{2^{41}}\): the ordered limit \(D_Y\) exists, \(|\mathcal R_Y|<2^{-2^{40}}\), and the neutral term lies in \([-27/100,-919/4050]\); Lean 4.36.0 replayed the finite certificates with no axioms. No proved claim failed. No negative result rejects more than the statement it tests. The first unproved step is stated correctly and is an equivalent restatement of the assigned decrement \(Y-D_Y>0\), namely \(J_\perp<-J_\parallel-\mathcal R_Y\). The redo does not prove or refute that decrement, which is what item (1) of row 2388 asked.
