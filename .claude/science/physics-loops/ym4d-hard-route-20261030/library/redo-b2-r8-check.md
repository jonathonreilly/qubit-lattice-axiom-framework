Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2387; copied unchanged from ~/ym4d-lead/grok-check-b2/check.md (home and tmp paths masked); not an audit.

# Check of row 2376 (`library/redo-b2-r8.md`)

Provenance: Grok 4.7, effort as launched, commit c037c6cd266dd0866af3a80dadccb6d201aac75d, not an audit.

Checker, not author. The four claims below were re-derived from the redo's own definitions, the Wilson specification, and Theorem L before the earlier checks were opened. Those checks were read afterwards, only to test citations. Lane folder read only. No repository edit, commit, push, or post.

## Verdicts

1. **Degree 1,640,000 suffices on the original box, by hand. HOLDS.** On the box of check 1501 (time extents 10 and 20, spatial side 20, \(\beta=23/10\), \(t=1/10082\)), this Taylor degree makes the truncation error strictly smaller than \(\delta=2^{-20}\). That is enough for row 1501's margin: \(R\le 1+t/2\) forces every valid window for \(Q^+\) to pass, and a passing window proves \(R<1+t\). The band \(1+t/2<R\le 1+t\), and equality, stay inconclusive at this fixed degree. The sign is not evaluated.

2. **A second encoding has an explicit Ward dual identity with a single rational positivity block. HOLDS.** For either sign, \(F^\pm-A_\pm=\sum_j\mathcal W_j\) and \(\mu(F^\pm)=A_\pm\), with every multiplier given by a finite recursion. The only nonvanishing block in \(-t/8-F^+=( -t/8-A_+)-\sum_j\mathcal W_j\) is the rational scalar \(-t/8-A_+\). "Explicit" means that recursion, not an expanded polynomial.

3. **The restricted Ward/Gram attempt fails. HOLDS.** On the stated pinned configuration, \(S_1-S_2=12b^3=96000\). After at most 3999 join links move, the difference stays at least 24, so the conditional Wilson state on that \(J\) has \(\mu_J(Q^+)>0\) while obeying every Ward row marked in \(J\) and ordinary Gram positivity. Scope is exactly the author's: the state is pinned, not a translation-invariant Wilson DLR state, and the example does not touch translated identities, other marked links, or reflection positivity.

4. **A pass would give fixed-coupling periodic-limit decay at lattice rate at least \(\log 2/10\). HOLDS.** A pass gives \(S(10;20^3)<t=1/(2\cdot 5041)\), hence \(5041\,S<1/2\). Theorem L then gives rate \(m_0=\log(1/(5041 S))/10>\log 2/10\) in its periodic-limit states at this fixed \(\beta\). Continuum rate and the neutral purity carry are not part of this claim; the redo already leaves both open.

**First unproved step.** Stated correctly. It is an equivalent restatement of fixed-box (KER), not a strictly weaker crux. The identity \(\mu(e^{Y_1})/\mu(e^{Y_2})=R\) makes the sign of the untruncated Wilson observable the sign of \(R-(1+t)\). The Haar values \(A_\pm\) are the same comparison after a proved truncation. At this degree the tests are sufficient for the strict seed and necessary on \(R\le 1+t/2\); sending \(\delta\downarrow 0\) and raising the degree covers every strict gap and not equality. Neither formulation is easier than the torus ratio.

No claim failed, so there is no first failing line.

## What was re-derived

**PROVED (written).** Let \(W=\tfrac12\operatorname{tr}\). The sketch weight is \(e^{-\beta\sum a_p}\) with \(a_p=1-W\) (`YM4_sketch_500.tex` 254, 427–433, 2100). Two short tori and one long torus each have \(P=960000\) plaquettes, so the shift \(W\mapsto 1-W\) cancels in \(R=Z_a^2/Z_{2a}\). The conditional weight is proportional to \(e^{\beta S_D}\). Right invariance gives \(\gamma_D(e^{Y_i}\mid\tau)=Z_{\mathrm{graph}}/Z_D(\tau)\) for every exterior, hence \(\mu(e^{Y_1})/\mu(e^{Y_2})=R\) for every Wilson DLR state. The observables are bounded and continuous, as the DLR proposition requires.

**PROVED (written).** With \(b=2a\), \(P=96a^4\), \(D_p=P+120a^3\), \(I=P-120a^3+36a^2\), and \(L=(P-I)+(D_p-I)=360a^3-72a^2\). At \(a=10\): \(P=960000\), \(D_p=1080000\), \(I=843600\), \(L=352800\), \(C=\beta L=811440\), and \(|Y_i|\le C\). Internal faces cancel because both abstract graphs and \(S_D\) use the same four physical links. Anchor sets of the two boxes are disjoint: the boxes meet in every spatial coordinate and are separated by two time layers, and a unit shift cannot bridge that gap. Each \(|W|\le 1\).

**PROVED (written).** For \(r=129/128\) and \(u\ge 0\),
\[
0\le 1-e^{-u}p_d(u)\le r^{-(d+1)}e^{(r-1)u}.
\]
The omitted terms are at most the full series after multiplying by \(r^{k-d-1}\ge 1\). Also \(\log(1+1/128)=\int_1^{129/128}dx/x\ge 1/129\), so the second bound is at most \(\exp(u/128-(d+1)/129)\). Since \(e>1+1+1/2=5/2>2\), one has \(e^{-20}<2^{-20}\). The integer gates below put \(u\le 2C\) inside this estimate, strictly below \(e^{-20}\). Thus \((1-\delta)e^{u_i}\le p_d(u_i)\le e^{u_i}\).

**PROVED (written).** If \(R\le 1+t/2\), then
\[
R-(1+t)(1-\delta)^2<-t/2+4\delta<-3t/8<-t/4,
\]
using \(t<1\) and \(\delta<t/32\), so \(\mu(Q^+)<-t/4\). If \(R\ge 1+3t/2\), then \(\mu(Q^-)>(t/2-5\delta)\mu(e^{u_2})>t/4\). The same algebra applies to the Haar integrals of the second encoding because \(\int e^{v_2}\,dH=e^{\beta P}Z_{2a}\ge 1\). Half-width \(t/(16B_0)\) then forces the stated centre thresholds \(\pm t/8\).

**PROVED (written).** \(1/k!\le 2^{1-k}\) for \(k\ge 1\), by equality at \(k=1,2\) and \(1/(k+1)\le 1/2\) thereafter. Hence \(e\le 3<4\), and the coefficient absolute sum is strictly below \(B_0=3\cdot 4^{1622880}\). Cayley–Hamilton \(W_AW_B=(W_{AB}+W_{AB^{-1}})/2\) does not raise that sum. Word length at most \(868d\) is a separate cost, not the Taylor degree.

**PROVED (written).** Routing. Legs run through \(o=(-1,-1,-1,-1)\). Every wrap endpoint has either a spatial coordinate outside \([0,b)\) or a time coordinate outside both box intervals. Hold the first exterior spatial coordinate, move the other coordinates to \(-1\), then move the witness; if only time is exterior, first move one spatial coordinate to \(-1\) while holding time. The witness keeps every intermediate point outside \(\Lambda\), so every tail on the path lies outside \(D\). Length equals \(\ell^1\) distance to \(o\), at most \(2a+3b+3\le H=2a+3b+6\). At \((10,20)\) this is at most 83, and \(10H+8=868\).

**PROVED (written).** Spherical Laplacian. Left translation by \(i,j,k\) gives an orthonormal tangent frame. \(\Delta_e\) is the Laplace–Beltrami operator on \(S^3\), with eigenvalue \(-k(k+2)\) on harmonics of degree \(k\). Thus \(B_h(\Delta_e)=\prod_{k=1}^h(1+\Delta_e/(k(k+2)))\) kills degrees \(1,\ldots,h\) and fixes constants, and each factor preserves the Haar integral. So \(B_h(\Delta_e)\) is normalized Haar integration on one link for polynomials of degree at most \(h\). The polynomial identity \(1-B_h(z)=zG_h(z)\) gives \(f_{j-1}-f_j=\Delta_{e_j}u_j\). Integration by parts on the compact group, with no boundary term, gives \(\mu(\Delta u+\beta\Gamma(S_D,u)\mid\tau)=0\). Therefore \(\mu(F^\pm)=A_\pm\). The constants \(A_\pm\) are rational and independent of the exterior: each \(S_i\) is a function of right-translated Haar variables. At degree one, \(\Delta_e W=-3W\), \(G_1=-1/3\), and \(\beta=23/10\) gives \(30\mu(W)=23\mu(\Gamma_e(S_D,W))\). The contractions \(\sum_s sBs=B-4W_B I\) and \(\sum_s W_{sA}W_{sB}=W_AW_B-W_{AB}\) are quaternion arithmetic. The scalar tests are \(A_+\le -1/80656\) and \(A_-\ge 1/80656\), i.e. \(-80656 N_+\ge D_+\) and \(80656 N_-\ge D_-\) when the denominators are positive.

**PROVED (written), given the positive transfer trace.** `gap-transfer.md` (1b) and (4), for spatial side \(N\ge 3\) and time extent \(T\ge 2\), give \(Z_T=\operatorname{Tr}(T_P^T)=\lambda_0^T(1+S(T))\) with ratios in \([0,1]\), for \(S=\beta\sum(1-W)\). The common plaquette count removes the difference between that normalization and \(\int e^{\beta\sum W}\). Hence \(R=(1+S(a))^2/(1+S(2a))\ge 1+S(a)\). A pass yields \(S(10;20^3)<1/(2\cdot 5041)\).

**CITED, not re-proved.** Theorem L of `gap-seed-limit.md` 246–266: the seed \(S(n;(2n)^3)<1/5041\) gives periodic-limit decay at rate \(m_0=\log(1/(5041 s))/n\). Here \(n=10\) and \(s<1/(2\cdot 5041)\), so \(m_0>\log 2/10\). Check 703, read after this derivation, says Theorem L holds and that symmetric four-tori of every large integer side are included (lines 102–104 and 183–190). That citation matches.

**CITED, matched after the derivation.** Check 1501, lines 121–137: same box, same \(t=1/(2\cdot 5041)\), margin "ratio at most \(1+t/2\)", and truncation rule \(d+2\ge 2C\) with \(C=11040000\), which forces \(d\ge 22079998\). Its line 137 already calls the untruncated sign algebraically equivalent to fixed-box (KER). The redo's smaller degree uses a different remainder, on \(u=C+Y\in[0,2C]\), not that rule.

**CHECKED (this reviewer, exact integer Python, guide).** Independent enumeration, one thread, peak RSS 93732864 bytes: 640000 links, 40000 wraps on each graph, anchor overlap 0, 1080000 incident plaquettes, 843600 interior plaquettes, longest leg 83, and, on the pinned example, 0 negative plaquettes on the short graphs and 48000 on the long graph. The written proofs do not use the run.

## Lean 4.36.0

Started only after `memory_pressure` reported system-wide free memory 74 percent. Invocation: `~/.elan/bin/lean -j1 -M 4000 R2387.lean` in the assigned replay folder. Lean reported version 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9. Plain `decide` only. No `native_decide`, no `sorry`.

Kernel output, verbatim:

```
'R2387.faceCounts' does not depend on any axioms
'R2387.certificateBudgets' does not depend on any axioms
'R2387.quadraticHaarProjection' does not depend on any axioms
'R2387.linkAndPeriod' does not depend on any axioms
'R2387.lengthAndOldDegree' does not depend on any axioms
'R2387.seriesSlack' does not depend on any axioms
```

Those theorems are the face counts \(960000,1080000,843600,352800\), the identity \(23\cdot 352800=10\cdot 811440\), both truncation gates, \(32\cdot 10082<2^{20}\), the word length \(868\cdot 1640000=1423520000\), both degrees against \(22079998\), the link count \(640000\), \(2\cdot 5041=10082\), \(8\cdot 10082=80656\), the join drop \(12\cdot 20^3-24\cdot 3999=24\), \(H=86\), the old budget \(23\cdot(480\cdot 10^4)=10\cdot 11040000\), and the quadratic composition \((1,0,0)\mapsto(24,0,0)\), \((0,1,0)\mapsto(0,0,0)\), \((0,0,1)\mapsto(6,0,0)\). From the slack theorem, \(2\cdot 811440=1622880\) and \(128\cdot 34500=4416000\). The factor \(6/24=1/4\) is the Haar mean of one squared coordinate and is the written normalization, not a seventh theorem.

The kernel did not see the series, the logarithm bound, the Ward identity, or any signed comparison. Those remain written arguments or open, as labelled above.

## Not claimed

The sign of \(R-(1+t)\) is open. No Wilson moment was bounded and no Haar contraction was evaluated. Transport of this one box to the neutral threshold \(457/625\) on infinitely many calibrated cutoffs is open, as the redo says.

RESULT: All four claims hold. Proved by hand, and the integer gates by Lean 4.36.0 with no axioms: degree 1,640,000 puts the truncation below \(2^{-20}\) on the original box, enough for the margin \(R\le 1+t/2\) to pass and for a pass to give \(R<1+t\); the second encoding's Ward identity reduces the certificate to one rational scalar; the restricted pinned Ward/Gram class fails because the conditional expectation of \(Q^+\) stays positive. Nothing in the four claims failed. A pass would give Theorem L's fixed-coupling periodic-limit decay at lattice rate greater than \(\log 2/10\). The first unproved step is stated correctly and is an equivalent restatement of fixed-box (KER): the sign of the Wilson observable, equivalently the sign of the specified Haar contraction. That sign was not computed.
