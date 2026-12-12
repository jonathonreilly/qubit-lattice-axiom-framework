Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2424; copied unchanged from ~/ym4d-lead/grok-check-2421/check.md (home and tmp paths masked); not an audit.

Provenance: Grok 4.7, reasoning effort xhigh as launched (FINISH row 2424), commit 2c20e7f824bc486ded18796b631ef772e51789d6, not an audit.

Verdict: **HOLDS.** The new comparison in `library/cmtev-crux-grok-4.7-check.md` (row 2421), lines 51–120, holds at the quantifiers it states. The repair of row 2418 lines 172–174 holds, and the doubled side needs \(C_*\ge 4C_0\). First failing line of the new proof: none. The integer skeleton was re-derived in Lean 4.36.0 (exit 0). The Wilson integral itself is a written proof, not a kernel proof.

Labels: PROVED means a complete written derivation in this check; CHECKED means this reviewer verified the cited step; CITED names the file. No step below uses a floating-point value.

## What was read before the verdict

Primary files, in order: FINISH rules 13 and 14; row 2418 (`library/cmtev-crux-grok-4.7.md`); the text under review (`library/cmtev-crux-grok-4.7-check.md`); contract r8 section 0, especially 0.2 and 0.3; `ym4d-exercise-1208/CRUX_STATEMENTS.txt` lines 23–48; `library/cmtev-skeleton-r1.md` lines 89–91; `lean/gapchain/GapChain/Stage0.lean` lines 150–151 and 302–309; `library/cmteh-thermalport-astra62.md` line 7; a search of `library/test-registry.md` for rows 2418 and 2421. No earlier check of row 2421 was read. The author's replay file was not used.

## The comparison, line by line

Claim (1), lines 53–57. There exist absolute \(C_0,K_E\) such that for every integer \(n\ge 3\) and every real \(\beta\ge e^{C_0 n^2}\),
\[
\bigl|\log Z_\beta(n^4)-\log Z^G_\beta(n)\bigr|\le K_E n^2.
\]
\(Z^G\) is the model at row 2418 lines 138–142. **HOLDS.**

**Lines 60–61. HOLDS. PROVED.** \(a(q)=|q-1|^2/2\) for a unit quaternion, because \(|q-1|^2=2-2\operatorname{Re} q\) and \(a=1-\operatorname{tr}(q)/2\). On the comb background \(B(h)\), only the \(n^2\) doubly wrapping plaquettes of each pair are nontrivial, and each equals the commutator, so \(E(B(h))=n^2 W(h)\). The rectangle decomposition, the chord triangle inequality and Cauchy–Schwarz give \(a([h_i,h_j])\le n^2\sum a(U_p)\) on that rectangle. Distinct pairs use disjoint orientations, so \(W(h)\le n^2 E(U)\).

**Lines 62–65, display (2). HOLDS. PROVED.** After the comb gauge of row 2418 line 46, tree edges are the identity. An interior non-tree edge reaches a tree edge in at most \(3(n-1)\) decrements, each of chord cost at most \(q=\max_p|U_p-1|\), because the two transverse edges of the decrement square lie on the tree. A wrapping edge reaches the kept edge in at most \(3(n-1)\) transverse decrements. Each transverse edge of those squares is interior, hence within chord \(3(n-1)q\) of the identity. For unit quaternions with plaquette product \(A\,V\,B^{-1}\,U^{-1}\),
\[
|V-U|\le |A-1|+|B-1|+|P-1|,
\]
so one wrapping decrement costs at most \((1+6(n-1))q\). The product of the two counts is \(3(n-1)(1+6(n-1))\). Lean `chordProduct` and `chordLe` give
\[
3(n-1)(1+6(n-1))=18(n-1)^2+3(n-1)\le 18 n^2
\]
for every integer \(n\ge 1\). Thus \(\max_e|U_e-B_e(h)|\le 18 n^2 q\).

**Lines 66–70, display (3). HOLDS. PROVED.** At a commuting tuple the background is flat, so (2) linearizes. The chord derivative at the identity matches the Lie-algebra norm. With \(M=3n^4-3\) free links, \(\|X\|_2\le\sqrt M\cdot 18 n^2\|DX\|_2\). Lean `fluctuationDim` gives \(M\le 4n^4\), so \(\sqrt M\le 2n^2\), and the product is \(36 n^4\). Lean `lipschitzSlack` gives \(36\le 40\). The constant 40 in (3) is a valid upper bound, including at the identity windings.

**Lines 72–90, display (4). HOLDS. PROVED**, with one absolute constant left existential in the usual way (any larger constant is absorbed later).

The flat covariant shifts commute. On each joint mode the curl has eigenvalues \(\mu\) three times and \(0\) once, so \(\det K=(m^2)^p(\det L)^3\) with \(p=3V\), including modes whose differences all vanish. Closed-walk traces of the adjoint transport are at most 3, the identity value, and each enters \(\log\det L\) with a negative coefficient, so \(\det L\ge\det L_I\). One colour contributes at least \(m^2 P\), and three colours give \(\det L\ge (m^2)^3 P^3\).

The column change \([d',F,J]\) is the tree-gauge volume used in the note's section 1: triangular tree incidence of determinant \(\pm 1\), free-coordinate inclusion, and twelve kept colour-direction columns. CHECKED against that section's volume count; not re-certified here as a \(45\)-column matrix. Successive Schur complements then give
\[
\det A_H\ge e^{-1}25^{-12}(m^2)^{12}P^6
\]
once \(m^2\operatorname{tr} A_H^{-1}\le 1\) and the last complement is at most \(25I\). Both numerical inputs hold: (3) gives eigenvalues of \(A_H^{-1}\) at most \((40 n^4)^2\), the rank is at most \(9n^4\), and Lean `traceTune` gives \(9\cdot 40^2=120^2=14400\), so the choice \(m=(120 n^6)^{-1}\) yields trace weight at most 1. Four edge terms and six plaquettes per edge give \(\|C\|^2\le 24\); with \(m^2\le 1\) the form \(K\) is at most \(25I\), and the kept columns are orthonormal coordinate inclusions, so the Schur complement on those twelve coordinates is at most \(25I\).

Inverse square roots, \(\det A_I=V^{-3}P^6\) and \(V^{3/2}=n^6\) produce exactly the printed factor \(e^{1/2}5^{12}120^{12}n^{66}\). Lean `twentyFivePower` and `inverseSqrtDegree` check \(25^6=5^{12}\) and \(72-6=66\). Injectivity (3) keeps \(A_H\) invertible on the free links when the unrestricted kernel changes, which is the content of line 90.

**Lines 91–101, the small-action chart and display (5). HOLDS. PROVED.** On \(E\le t^2\) with \(t=\beta^{-9/20}\), one plaquette can carry the whole action, so \(q\le\sqrt2\, t\). For chords at most 1 the angle is at most twice the chord, and large \(C_0\) puts every free logarithm in that ball: \(\|X\|_\infty\le C n^2 t\) and \(\|X\|_2\le C n^4 t\). The winding bound and \(a([h,k])=2|u\times v|^2\) give \(\max|u_i\times u_j|\le nt/\sqrt2\). The three-case projection onto a common circle (already commuting; all vector parts at most \(\sqrt d\); or perpendicular parts at most \(\sqrt d\)) moves each holonomy by at most \(2\sqrt d\), hence by at most \(C(nt)^{1/2}\).

Display (5) is the Taylor remainder of a four-edge plaquette. The second derivative contributes \(C\|X\|_\infty\|X\|_2\) after summing six plaquettes per edge. Moving the flat background by \(\max|h_i-H_i|\) contributes the same shape with that distance in place of \(\|X\|_\infty\). The remaining factor is an absolute incidence constant. The printed powers follow: the right-hand side is at most \(C n^6 t^{3/2}\), and \(\|b+D_H X\|_2\le C n^4 t\) after \(C_0\) kills \(n^{4.5}t^{1/2}\). Subtracting squares costs at most \(C n^{10}\beta t^{5/2}\). Lean `actionExponent` is the cleared form of
\[
1-\frac9{20}\cdot\frac52=-\frac18,
\]
so that quantity is \(C n^{10}\beta^{-1/8}\), at most 1 for large \(C_0\).

**Lines 103–107, the upper bound. HOLDS. PROVED.** Split \(\beta E=\eta\beta E+(1-\eta)\beta E\) with \(\eta=n^{-2}\). The inequality \(W\le n^2 E\) pays the seam on the first piece at scale \(\eta\beta/n^2=\beta/n^4\) (Lean `etaSeam`). On the second piece the error of 1 and completion of the square drop a nonnegative residual and leave the centred Gaussian of precision \((1-\eta)\beta\). Its normalization is \((1-\eta)^{-r/2}\) times the identity Gaussian, and (4) contributes \(n^{66}\). For \(\eta\le 1/9\),
\[
-\log(1-\eta)\le\frac{\eta}{1-\eta}\le\frac98 n^{-2},
\]
so \((r/2)(-\log(1-\eta))=O(n^2)\). The ratio of winding integrals is at most \(C n^{18}\): Lean `seamPower` gives \((n^6)^3=n^{18}\), and \(\log(2+\beta/n^4)\le\log(2+\beta n^2)\). Thus the small-action integral is \(Z^G\exp(O(n^2))\).

The complementary integral is at most \(e^{-\beta t^2}=e^{-\beta^{1/10}}\) (Lean `tailExponent`). From \(\lambda_k\le 16\), \(\det A_I=V^{-3}P^6\) and the lower bound on \(J_+\), one has \(Z^G\ge\exp(-C n^4\log\beta)\). With \(x=\log\beta\ge C_0 n^2\) and \(C_0\ge 1\), Lean `tailAbsorb` gives \(n^4 x\le x^3\), and \(e^{x/10}\) dominates \(C x^3\) uniformly in \(n\ge 3\) after increasing \(C_0\). Hence \(\log Z-\log Z^G\le K_+ n^2\).

**Lines 109–118, the lower bound. HOLDS. PROVED.** Restrict to positive scalar part, \(|u_i|\le\delta=\beta^{-1/8}\), and to the ellipsoid \(\|D_I X\|_2^2\le 2r/\beta\). Differentiating (2) and applying (3) gives \(\|X\|_\infty\le C n^4/\sqrt\beta\) and \(\|X\|_2\le C n^6/\sqrt\beta\). Large \(C_0\) puts the coordinates in the injective chart and makes the Haar density at least \(e^{-1}\rho_0^M\), because \(2\log(\sin\theta/\theta)\ge -C\theta^2\) for \(\theta\le 1\) and \(C\|X\|_2^2\le 1\).

Display (5) at \(H=I\), fed through (3), has error at most \(C n^4(\delta+n^4/\sqrt\beta)\|DX\|_2\). Large \(C_0\) makes the coefficient at most \(\eta=n^{-2}\). The elementary expansion
\[
\|b+z\|^2\le\bigl(1+\eta^{-1}\bigr)\|b\|^2+(1+\eta)\|z\|^2,
\]
with \(\|Y+R\|\le(1+\eta)\|Y\|\), is exactly the printed bound
\[
E(U)\le(1+\eta^{-1})n^2 W(h)+\tfrac12(1+\eta)^3\|D_I X\|_2^2.
\]
The centred Gaussian of precision \(\beta(1+\eta)^3\) has mean \(r/(\beta(1+\eta)^3)\). Markov's inequality keeps at least half of its mass on \(\|DX\|_2^2\le 2r/\beta\), since \(1/(2(1+\eta)^3)\le 1/2\). The seam coefficient is \(1+\eta^{-1}=1+n^2\), so the restricted winding integral is \(J_{\mathrm{cap}}(s')\) at \(s'=\beta n^2(1+n^2)\). This is the displayed lower bound.

The logarithm survives inside the cap. The positive-scalar branch is exactly half of the radius density \(4r^2/(\pi\sqrt{1-r^2})\) at every radius, because \(\theta\) and \(\pi-\theta\) contribute equally: the factor is \(2^{-4}\). The change of variables \(x=s'r^4\) converts \(r^{11}\,dr\) into \(x^2\,dx/(4(s')^3)\). For \(1\le x\le s'\delta^4\) and \(r\le 1/2\), the integrand is at least a constant times \((s')^{-3}/r\). Lean `logEighth` is the cleared form of \(1/4-1/8=1/8\): with \(\delta=\beta^{-1/8}\) and \(s'\ge\beta\),
\[
\log\bigl(\delta(s')^{1/4}\bigr)\ge(\log\beta)/8.
\]
Lean `sPrimeRoom` gives \(1+n^2\le 2n^2\) for \(n\ge 1\), so \((s')^{-3}\log\beta\ge c\, n^{-6} J_+(\beta n^2)\) on this half-line, using the two-sided bound \(J_+(s)\asymp\log(2+s)/(1+s)^3\). The Gaussian width \((1+\eta)^{-3r/2}\) costs \(O(n^2)\) in the logarithm because \(r\eta=O(n^2)\). Therefore \(\log Z-\log Z^G\ge -K_- n^2\).

**Line 120. HOLDS.** Each smallness requirement is of the form \(A n^j\beta^{-\varepsilon}\le 1\), or is the exponential tail above. For each one,
\[
\sup_{n\ge 3}\frac{\log^+ A+j\log n}{\varepsilon n^2}
\]
is finite, so one \(C_0\) dominates them all. Then \(K_E=\max(K_+,K_-)\) is an absolute constant. The constants are existential: the note does not evaluate a numeral for \(C_0\) or \(K_E\).

Together with the repaired implication, this is the unconditional bound \(\Phi_\beta(n)\ge 1\) for \(\beta\ge e^{C_* n^2}\). **HOLDS** at those quantifiers.

## The repair of row 2418 lines 172–174

**CHECKED.** Line 172 of row 2418 replaces a two-sided expansion by an equality with fixed negative remainders. That displayed equality is not valid. Read as a lower bound, line 174 still fails on the whole half-line: \(\log\log(2+\beta n)=\log(C_* n^2)+O(1)\) is false for fixed \(n\) as \(\beta\to\infty\). The hypothesis at side \(2n\) also needs \(\beta\ge\exp(C_0(2n)^2)=\exp(4 C_0 n^2)\), so \(C_*\ge C_0\) is not enough. If line 208's phrase "on that window" means the same \(C_0\), that sentence **HOLDS WITH NARROWER SCOPE**: the defect bound holds for a possibly larger \(C_*\).

The repaired identity, lines 37–44, **HOLDS. PROVED.** Set \(s=\beta n^2\), \(H(s)=\log J_+(s)+3\log s-\log\log s\), and \(\Phi^G=16\log Z^G_\beta(n)-\log Z^G_\beta(2n)\). The two-sided bound on \(J_+\) makes \(H\) bounded for \(s\ge e\). Lean `linkCount` and `dimCount` give
\[
16M(n)-M(2n)=-45,\qquad 16r(n)-r(2n)=-135
\]
for every volume \(v\), with \(M=3(v-1)\) and \(r=9(v-1)\). The determinant contribution is \(-3[16S(n)-S(2n)]+90\log n-6\log 2\): Lean `detLogN` checks the coefficient 90, and `log2Cancel` together with `logNCancel` check that the explicit \(\log n\) and \(\log 2\) terms cancel against \(-45\log s=-45\log\beta-90\log n\) and \(3\log 4=6\log 2\). Lean `holonomyLog` and `holonomyLogLog` check \(-48+3=-45\) and \(16-1=15\). Lean `betaNumerator` is the cleared form of \(135/2-45=45/2\). The identity
\[
\Phi^G=\tfrac{45}{2}\log\beta+15\log\log s-3[16S(n)-S(2n)]+c_H+R(s)
\]
follows, with \(R\) bounded for all large \(\beta\), not only on the threshold curve \(c_H=-45\log\rho_0-(135/2)\log(2\pi)\).

The eigenvalue bound \(|S(m)-Im^4|\le K m^2\) gives \(|16S(n)-S(2n)|\le 20 K n^2\), so the scalar bracket costs at most \(60 K n^2\). Lean `bracket` and `bracketThree` check \(16n^2+(2n)^2=20n^2\) and the factor 3. The same arithmetic with \(K_E\) bounds the two comparison errors by \(20 K_E n^2\) (`comparisonError`). Lean `doubledSide` checks \((2n)^2=4n^2\). Dropping the positive \(15\log\log s\) and taking
\[
C_*\ge\max\bigl\{1,\ 4C_0,\ (2/45)(60K+20K_E+|c_H|+\|R\|_\infty+1)\bigr\}
\]
yields \(\Phi_\beta(n)\ge 1\) for every integer \(n\ge 3\) and every \(\beta\ge e^{C_* n^2}\). The statement quantified at row 2418 lines 145–153 therefore **HOLDS**. Its original writeup does not.

## Lean 4.36.0

CHECKED by this reviewer, on the worker, in the replay folder named in the brief. Free memory was 67 percent and 68 percent at the two runs. The source is `R2424.lean`, SHA-256 `3c032c6f7f7614d0d2eba5f4510917260df34960d3f43a0741a60f36019d34c6`. The log is `lean.log`, SHA-256 `c5599aac9b83ea3a1c20d3532ff7ef2b42087147fa5d180e8e29118d49e2c83a`. Command: `lean -j1 -M 4000`, exit 0. Closed numerals use `decide`. Linear identities use `omega`. Polynomial identities use `grind`, which builds a proof term. No `native_decide`, no `sorry`, no `sorryAx`.

The kernel output, verbatim:

```text
'linkCount' depends on axioms: [propext, Quot.sound]
'dimCount' depends on axioms: [propext, Quot.sound]
'betaNumerator' does not depend on any axioms
'holonomyLog' does not depend on any axioms
'holonomyLogLog' does not depend on any axioms
'detLogN' does not depend on any axioms
'log2Cancel' does not depend on any axioms
'logNCancel' does not depend on any axioms
'bracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'bracketThree' depends on axioms: [propext, Classical.choice, Quot.sound]
'comparisonError' depends on axioms: [propext, Classical.choice, Quot.sound]
'doubledSide' depends on axioms: [propext, Classical.choice, Quot.sound]
'chordProduct' depends on axioms: [propext, Classical.choice, Quot.sound]
'chordLe' depends on axioms: [propext, Classical.choice, Quot.sound]
'pow4_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'fluctuationDim' depends on axioms: [propext, Classical.choice, Quot.sound]
'lipschitzSlack' does not depend on any axioms
'traceTune' does not depend on any axioms
'twentyFivePower' does not depend on any axioms
'inverseSqrtDegree' does not depend on any axioms
'actionExponent' does not depend on any axioms
'actionSign' does not depend on any axioms
'tailExponent' does not depend on any axioms
'logEighth' does not depend on any axioms
'seamPower' depends on axioms: [propext, Classical.choice, Quot.sound]
'etaSeam' depends on axioms: [propext, Classical.choice, Quot.sound]
'sPrimeRoom' depends on axioms: [propext, Classical.choice, Quot.sound]
'tailAbsorb' depends on axioms: [propext, Classical.choice, Quot.sound]
'ranks' depends on axioms: [propext, Classical.choice, Quot.sound]
'momentumCount' does not depend on any axioms
'momentumProduct' does not depend on any axioms
'smallCubeDet' does not depend on any axioms
'shell' depends on axioms: [propext, Classical.choice, Quot.sound]
```

`smallCubeDet` checks the \(n=2\) arithmetic stated in the note: multiplicities \(1,4,6,4,1\) sum to 16, \(P=4^4\cdot 8^6\cdot 12^4\cdot 16=2^{38}3^4\), and \(P^2/16=2^{72}3^8\). It does not re-check the 45-column curl matrix. `shell` checks the shell count \((2m+1)^4-(2m-1)^4=64m^3+16m\) used by the \(O(n^2)\) eigenvalue bound the repair cites. The Gaussian integral and the uniform Wilson comparison remain written proofs.

## What the bound rejects

The proved statement rejects \(\Phi_\beta(n)\le 1/100\) exactly on the pairs it names: integers \(n\ge 3\) and \(\beta\ge\exp(C_* n^2)\), with \(C_*\) the existential constant above. It does not reject that entrance for any smaller \(\beta\). A use of this pair-wise incompatibility to stop, kill, park or deny credit is a test under FINISH rule 14 (a). Rule 14 (b) requires two providers other than the author, each at highest effort, before such a use rejects anything. This note is one such provider. The author is OpenAI. A search of `library/test-registry.md` found no row-2418 or row-2421 rejection. Nothing previously rejected by this comparison was found, so rule 14 (d) opens no redo from this check.

\(C_0\), \(K_E\) and \(C_*\) are not numerical. The window cannot be applied to a named numerical pair until some explicit upper bound on \(C_*\) is proved. Treating a smaller explicit threshold as already excluded would reject more than the proved window.

## Sussman–Alpoge and October

**SA. The bound does not reach the seed.** CITED: `Stage0.lean` line 151 defines `betaAt` as the reciprocal square of `renormalizedBareCoupling`, and lines 302–309 state
\[
\beta_j\big/\bigl(K_j\log L\bigr)\to 11/(3\pi^2).
\]
CITED: skeleton S1b and `CRUX_STATEMENTS.txt` lines 34–37. The side is \(D=r L^k\) and \(\beta_k\) grows like a constant times \(k\log L\). Then \(\log\beta_k=O(\log k)\) while \(D^2=r^2 L^{2k}\), so \(\beta_k\ge\exp(C_* D^2)\) fails for all large \(k\). SeedSA stays open. PROVED as a scale comparison from those definitions; the limit itself is CITED from `Stage0.lean`, whose body was not re-proved here.

**October. The existential stays open.** CITED: skeleton S1a, line 90, and `CRUX_STATEMENTS.txt` lines 29–33. The entrance asks for some integer \(D\) with \(3\le D\le\min(r\cdot d_N,X_{N,P})\) and \(\Phi_2(D;\beta_{N,P})\le 1/100\), at the family's own coupling, for cofinally many periods and arbitrarily fine meshes. The same bare law \(\beta/\log(1/a)\to 11/(3\pi^2)\) is CITED from `CRUX_STATEMENTS.txt` lines 37–38. On that law the new bound excludes only sides
\[
D\le\sqrt{\log\beta_{N,P}/C_*},
\]
a range that grows like the square root of \(\log\log(1/a)\). The admissible upper end \(r/a_N\) is much larger on the fine meshes. The hypothesis of S1a can still choose a side above the excluded range. Every fixed \(D\) does fall inside the excluded range once \(\beta\) exceeds \(\exp(C_* D^2)\); S1a does not require the side to stay fixed. The neutral entrance S1c is a different predicate and is not addressed.

The inverse-norm majorant of row 2418 lines 188–194 remains a bound on that estimate. An upper bound larger than the budget does not force the cost itself to be large. The new proof does not use the guide eigenvalues. Those floating-point values stay guides.

## Credit under r8 sections 0.2–0.3 and rule 13 (d)

CHECKED against the contract text.

- **0.2 (b).** The comparison (1) and the bound \(\Phi_\beta(n)\ge 1\) for \(\beta\ge\exp(C_* n^2)\) are proved statements about the untwisted periodic Wilson \(SU(2)\) four-cube. They are credited at that finite-lattice scope. The missing transfer to a continuum theory, to Osterwalder–Schrader axioms, and to a physical mass is open. This credit is not progress under rule 13 (d).
- **0.2 (d).** \(\Phi_\beta(n)\ge 1\) falsifies the entrance \(\Phi\le 1/100\) on that window and on no other pairs. It does not disprove the Jaffe–Witten target. A use that steers or closes a line also needs rule 12 (g), and a use that rejects work needs rule 14 (b) first. Until then the adverse decision waits.
- **0.2 (a) and rule 13 (d).** The conditional theorem's new input, the comparison, is now proved, so that implication meets the proved-input branch for its own conclusion: no small defect on \(\beta\ge\exp(C_* n^2)\). That conclusion is not SeedSA and not \(E_{\mathrm{Oct}}(r)\). It was not shown to be a strict weakening of either. Rule 13 (d) and 0.3 (a) therefore do not record progress on the physical entrance. The implication and the comparison keep their own scope under 0.2 (b).
- **0.3 (b), (c), (g).** The result is a bare-coupling bound on one family of finite tori. It is not a crossover, not an effective-action endpoint, not (G), and not a statement about \(\mathbb R^4\). The yardstick strong endpoint, \(816009490/10^9\) at bare \(|\beta|\) of that size, is a different regime. No endpoint moves.
- **0.3 (f).** No floating-point value enters the proof.
- **Milestones.** No MS1–MS6. The bound says the four-cube defect is large, which is the opposite direction from a volume-uniform gap, so 0.2 (c) does not apply.

Row 2418's finite-lattice statements that this argument uses (the fluctuation determinant's exponent, the \(O(n^2)\) eigenvalue sum, and the two-sided order of \(J_+\)) remain credited at their scope. This check re-derived the identities the new argument and the repair consume. It is not a fresh line-by-line audit of every sentence of row 2418 sections 1–3.

RESULT: HOLDS. The comparison \(|\log Z_\beta(n^4)-\log Z^G_\beta(n)|\le K_E n^2\) is proved for all integers \(n\ge 3\) and all \(\beta\ge\exp(C_0 n^2)\), with \(C_0,K_E\) absolute and existential; first failing line none. The repair of row 2418 lines 172–174 holds, and the doubled side requires \(C_*\ge 4C_0\); the original displayed equality at line 172 fails, while the theorem at lines 145–153 holds with that larger \(C_*\). Thus \(\Phi_\beta(n)\ge 1\) for \(\beta\ge\exp(C_* n^2)\). This rejects the entrance \(\Phi\le 1/100\) only on that window (rule 14: one provider, so it defers and does not yet reject). It does not reach the Sussman–Alpoge seed or close the October existential. It earns finite-lattice credit under r8 0.2(b) and falsifier credit under 0.2(d) on that window only; it is not progress under rule 13(d) on the physical entrance, and it moves no milestone or endpoint. The Gaussian comparison is a written proof; Lean 4.36.0 checked the integer skeleton and depends on the axioms printed above. The first unproved physical step is a small-defect entrance on the Sussman–Alpoge cutoffs or the October period-by-period meshes.
