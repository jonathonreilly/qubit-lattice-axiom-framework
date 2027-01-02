# FINISH row 2250 · Period response of the selected October Wilson couplings

Author: Claude (Opus 5.5) lane, 2026-12-05. Committee Phase H probe.
Sources read at the pinned revisions in my own fresh clones:
October `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464` (written O below),
Alpöge–Sussman release `ethanwsussman/Yang--Mills-LLM-experiment@3932084a9b82fc79466b4a2faad9ec032b637445` (AS).
Lane inputs: `library/cmteg-periodcal-astra62.md` (row 2227) and `library/cmteg-couplingwin-astra62.md` (row 2242).
Scratch: `cmteh-periodresp-opus/` beside this file (Lean file and its output).

## 0. Answer in brief

1. **No signed estimate on the actual histories, and no measured bracket.** The comparison is blocked by a definite source premise, given in §5. Each selected history at period p is the unique trajectory of step operators. These operators are picked **independently for each (N, m, period)** by `Classical.choice`. Nothing exported links the operator on side \(P_pD_m\) to the one on side \(P_qD_m\). The whole run is also `(constructionRun ..).choose`. Any bound on \(\beta_{N,p}-\beta_{N,q}\) must therefore hold for every admissible witness. For a single step, the exported cross-period control is only the absolute price \(|e^p_i-e^q_i|\le 2w_i\), which is not summable. (CITED; consequence ARGUED.)
2. **PROVED, abstract shooting lemma (Lemma A).** Suppose the step discrepancy splits as an input response \(\sum_{j>i}\kappa_{ij}D_j\) plus a same-input error \(\varepsilon_i\). If \(K=\sum_i\sum_{j>i}|\kappa_{ij}|\) satisfies \(Ke^K<1\), then \(|\beta_{N,q}-\beta_{N,p}|\le e^K\sum_i|\varepsilon_i|/(1-Ke^K)\). With \(\kappa=0\) the identity is \(\beta_{N,q}-\beta_{N,p}=-\sum_i\varepsilon_i\) exactly. A bounded signed sum is then necessary and sufficient, and no telescoping is available beyond that.
3. **PROVED, exact signed covariance (Lemma B).** Take the bare-Wilson-plus-kernel chain on the two tori and any local response \(O\) at level i. The discrepancy is the sum of two exact terms. The first is a coupling-retune covariance \(\sum_j D_j\int_0^1\mathrm{Cov}_s(O,-\partial_{b_j}\log k_B)\,ds\), and it carries the induced previous-level action. The second is a boundary-law covariance \(\int_0^1\mathrm{Cov}_t(O,\log G^q/G^p)\,dt\), the finite-period part.
4. **ARGUED, summability mechanism.** The constructor's reset reads the flat-field Hessian. In measure terms this is a response of the fine chain **pinned to the flat level-i field**, not of the free measure. Pinning freezes every mode coarser than \(a_i\). Suppose the pinned chain decorrelates on scale \(a_i\), with constants uniform in the history. Then \(|\varepsilon_i|\lesssim e^{-\kappa P_*D_i/B_i}\), the same rate as row 2227's far part (4). This is a UV property, with no mass gap needed. **PROVED, Lemma C:** even a power \(D_i^{-\theta}\) would be summable, since \(D_i\ge e^{16i}\) on the actual calendar.
5. **PROVED with a Lean-checked count, direct test infeasible.** Every October mesh with \(N\ge1\) has more than \(10^{30}\) sites, and \(\beta_{N,p}\) is a noncomputable choice. No primary Wilson datum on an actual history can be produced. The AS coupling is period-independent by construction, and that does not transfer.
6. **Cofinal extension (§6).** A favorable pair estimate extends along a mutually divisible chain \(P_{v(k)}=P_{p_0}\,k!\), imposed in the requested order *before* acceptance refines it. This assumes the run's period list is the `book` list \(4(M+p+1)\), which was not re-traced. A comparison of \(p_0\) with the release is still separately needed.

## 1. Conventions

**CITED.** \(b^p_i=C.\mathrm{path}.\beta(N,p,i)\), with \(i=0\) the coarsest level, \(b^p_0=\bar\beta\) and \(\beta_{N,p}=b^p_N\). Here \(e^p_i=b^p_i-b^p_{i+1}-\alpha_{N,i}\), coarse minus fine, and \(\alpha\) is common to all periods. Row 2227 eq. (2) gives \(e^p_i=\delta(A^p_{N,i})\). It is the anchored sum of nonwrapping diagonal affine-field Hessians of the **pre-projection** regular activities. Side \(n_{i,p}=P_pD_i\) (O `YM/RG/History.lean:201–240`, `YM/Lattice/Scale.lean:67`).

**PROVED (bookkeeping).** Put \(D_i=b^q_i-b^p_i\) and \(\Delta_i=e^q_i-e^p_i\). Then \(D_0=0\) and \(D_i=D_{i+1}+\Delta_i\), so
\[
 \beta_{N,q}-\beta_{N,p}=D_N=-\sum_{i<N}\Delta_i=\sum_{i<N}(e^p_i-e^q_i),
\]
which agrees with row 2242 (1).

**CITED (the push).** \(E^p_i(V)=\int K_{b^p_{i+1}}(U,V)\,E^p_{i+1}(U)\,dU\) against probability Haar, with \(E^p_N=\exp[-\beta_{N,p}W]\) (O `History.lean:221–238`, `YM/RG/Push.lean`). The kernel \(K_\beta(U,V)=\sum_t \mathrm{likelihood}(U,t)\prod_b Z_\beta^{-1}\exp[-\beta\,\mathrm{pen}\,\mathrm{price}(V_bQ_b(U,t)^{-1})]\) is a mixture over local tags of block heat-kernel noise. Its noise strength is the **finer** coupling, and it is local: frames, connectors and prediction read one block plus a patch (O `YM/RG/Block.lean:22–82`). So the composite chain \((U_N,\dots,U_i)\) with weight \(e^{-xW(U_N)}\prod_{j=i}^{N-1}K_{b_{j+1}}(U_{j+1},U_j)\) is a finite-range Gibbs system on each torus. The two tori share local factors except for the coupling values \(b^p_j\) and \(b^q_j\).

## 2. Lemma A — the shooting comparison (PROVED)

**Statement.** Fix N. Suppose real numbers \(\kappa_{ij}\) (\(0\le i<j\le N\)) and \(\varepsilon_i\) satisfy
\[
 \Delta_i=\sum_{j=i+1}^{N}\kappa_{ij}D_j+\varepsilon_i\qquad(0\le i<N),           \tag{A1}
\]
with \(D_0=0\) and \(D_i=D_{i+1}+\Delta_i\). Put \(r_i=\sum_{j>i}|\kappa_{ij}|\), \(K=\sum_{i<N}r_i\) and \(E=\sum_{i<N}|\varepsilon_i|\). If \(Ke^K<1\), then
\[
 |D_N|\le \frac{e^K E}{1-Ke^K}.                                                     \tag{A2}
\]
If all \(\kappa_{ij}=0\), then \(D_N=-\sum_{i<N}\varepsilon_i\) exactly.

**Proof.** The recursion \(X_i=X_{i+1}+\sum_{j>i}\kappa_{ij}X_j+s_i\) determines \(X_i\) from \(X_{i+1},\dots,X_N\). Let u solve it with \(s=0\), \(u_N=1\), and v with \(s=\varepsilon\), \(v_N=0\). Then \(D_Nu+v\) solves (A1) with the same top value, so it equals D. Set \(S_i=\max_{j\ge i}|u_j|\). Then \(|u_i|\le(1+r_i)S_{i+1}\), so \(S_i\le\prod_{k\ge i}(1+r_k)\le e^K\). Also \(|u_0-1|\le\sum_k|u_k-u_{k+1}|\le\sum_k r_kS_{k+1}\le Ke^K\), hence \(u_0\ge1-Ke^K>0\). Similarly \(T_i=\max_{j\ge i}|v_j|\) satisfies \(T_i\le(1+r_i)T_{i+1}+|\varepsilon_i|\), so \(T_0\le e^KE\). Finally \(0=D_0=D_Nu_0+v_0\) gives (A2). With \(\kappa=0\), \(u\equiv1\) and \(v_0=\sum\varepsilon_i\). ∎

**What this means for the brief.** The step discrepancy has a summable bound if (i) the input response has finite total \(K\) (small, or handled by a quantitative positive multiplier \(u_0\)), and (ii) the same-input error is summable. A telescoping cancellation could only enter through \(\sum\varepsilon_i\) when \(\kappa\) vanishes. **ARGUED (perturbative sizes).** The \(j=i+1\) response beyond the identity is a two-loop-type term of order \(\ell_i/h_i^2\). Since \(h_i\approx c\,s_i\) and \(\ell_i=s_{i+1}-s_i\), this sum telescopes: \(\sum_i\ell_i/(s_is_{i+1})=\sum_i(1/s_i-1/s_{i+1})\le1/s_1\). Responses to deeper levels \(j>i+1\) pass through irrelevant activities and should carry block-factor powers. Hence \(K<\infty\) is the expected behaviour, and \(K\) small after a fixed coarse prefix. **No source theorem supplies \(\kappa_{ij}\).** The October step is defined only on its own `Flight` inputs (O `YM/FullVolume/C/Songbook.lean:48`), so no interpolated incoming coupling exists on one side. The exported analyticity of \(\beta_i\) in the coarse target, \(\|B_i\|\le16\,\hat\beta_i\) on the unit disc (O `YM/FullVolume/Stage/Coup.lean:33,53–63`, `coupons`, `finite_coupling_arc`), gives only \(|d\beta_N/ds|=O(h_N)\) by Cauchy. That is far from the \(O(1)\) multiplier needed.

## 3. Lemma B — exact signed covariance for one local response (PROVED)

**Setting.** Fix a level i, an anchor and a coarse local observable O. O is bounded and measurable and reads \(U_i\) on a window X. Let B be a fine region of the chain containing every variable within interaction range of X, and \(\partial B\) its boundary shell of interaction width. B and \(\partial B\) must fit nonwrapping in both tori, which holds whenever their diameter is below \(n_{i,p}/2\) on every level. By finite range, the marginal density of \((\omega_B,\omega_{\partial})\) on torus \(a\in\{p,q\}\) factorizes as
\[
 f^a(\omega_B,\omega_\partial)=k_B(b^a;\omega_B,\omega_\partial)\,G^a(\omega_\partial).
\]
Here \(k_B(b;\cdot)\) is the product of the local Wilson and kernel factors that touch \(B\setminus\partial B\). It is a single function of the coupling vector \(b=(b_{i+1},\dots,b_N)\), the same on both tori. \(G^a>0\) integrates out everything outside \(B\) on torus a. Both factors are continuous and positive on compact spaces.

**Identity.** Let \(b(s)=b^p+s(b^q-b^p)\). Path 1 uses the densities \(\propto k_B(b(s))G^p\). Path 2 uses \(\propto k_B(b^q)(G^p)^{1-t}(G^q)^t\). Then
\[
 \langle O\rangle_q-\langle O\rangle_p
 =\sum_{j=i+1}^{N}D_j\int_0^1\mathrm{Cov}_{s}\big(O,\ \partial_{b_j}\log k_B\big)\,ds
 \;+\;\int_0^1\mathrm{Cov}_{t}\big(O,\ \log G^q-\log G^p\big)\,dt .            \tag{B}
\]
**Proof.** For a positive density \(e^{H_\tau}\) depending smoothly on \(\tau\), \(\frac{d}{d\tau}\langle O\rangle_\tau=\mathrm{Cov}_\tau(O,\partial_\tau H_\tau)\). On each path \(\partial_\tau H\) is \(\sum_jD_j\,\partial_{b_j}\log k_B\), respectively \(\log G^q-\log G^p\). Differentiation under the integral is justified because the integrands are bounded, continuous and positive on a compact space. The \(b\)-derivative of the kernel normalisations \(Z_\beta\) is a constant and drops out of the covariance. ∎

The first term is the **induced previous-level retuning**. It is a sum of local responses to the per-level coupling differences \(D_j\), which is exactly the \(\kappa D\) part of (A1). The second term is the **finite-period error at equal inner couplings**. It is a covariance between the local window and a function of the boundary shell. Both are signed. Neither has a sign fixed by these identities.

**From expectation to the reset (ARGUED).** The reset reads a flat-field Hessian, not an expectation. For \(E_i(V)=\int K(U,V)E_{i+1}(U)\,dU\), differentiate twice at \(V=\mathbf 1\) along a coarse direction A:
\[
 \partial_A^2\log E_i(\mathbf 1)=\big\langle\partial_A^2\log K(U,\cdot)\big\rangle_{\mathbf 1}
 +\mathrm{Var}_{\mathbf 1}\big(\partial_A\log K(U,\cdot)\big),
\]
under the **pinned** law \(\mu_{\mathbf 1}(dU)\propto K(U,\mathbf 1)E_{i+1}(U)\,dU\). This is the whole finer chain conditioned on a flat level-i field. Lemma B applies verbatim to \(\mu_{\mathbf 1}\), with O replaced by these local kernel derivatives. The Hessian reading of a gauge-invariant activity along affine fields depends only on the field strength (row 2227's isotropy citation). Expand \(-\log E_i=I_{\rm pred}+\sum_XA_X-\log\mathrm{gas}\) pointwise. The anchored sum \(\delta(A)\) then equals a per-volume pinned Hessian of the measure-defined \(-\log E_i\), minus the shared predictor part, up to three corrections. (a) The wrapping supports, priced by row 2227 eq. (4). (b) The forced/gas Hessians, priced by the forced allowance \(\exp(-P(i)^{1/5})\). (c) Edge terms of the localisation. A periodic way to read the coefficient, which has no localisation edge, is the minimal abelian flux on the lattice torus. Its plaquettes are all \(e^{iF\tau}\), with \(F=4\pi k/n^2\) for even \(k\), so \(F^2|\Lambda|=O(1)\) and the quartic Taylor remainder is \(O(n_{i}^{-4})\). I have **not** proved this identification for the October activity norms. It is the step that would make \(\delta\) a measure functional up to summable errors.

## 4. Where summability would come from

**ARGUED (mechanism).** In the pinned law every mode coarser than \(a_i\) is frozen by the flat level-i field. A Balaban-type small-field estimate then gives covariances that decay like \(e^{-c\,\mathrm{dist}/a_i}\) in fine lattice units scaled by the block. In the window lemma take \(\mathrm{dist}(X,\partial B)\asymp P_*D_i/B_i\) coarse units. The boundary term in (B) is then \(\lesssim\|\log G^q/G^p\|_{\rm loc}\,e^{-\kappa P_*D_i/B_i}\), where the sup is over boundary shells. This needs a ratio-mixing form, because \(\log G\) is extensive in \(|\partial B|\). It is the same exponential rate row 2227 proved for the far supports. It is a **UV statement about the pinned chain**, and it needs no mass gap at physical scale. **This uniform pinned-decay statement, transported across tori, is not exported by O.**

**PROVED (Lemma C, arithmetic).** On the actual calendar each block satisfies \(\log L_i\ge J(i+1)^2\ge16\). Indeed `kinetic` gives drift \(\ge1\) (O `YM/PCalc/Loop.lean:110`), `driftSmall` gives \(\mathrm{drift}/\log L_i\le J(i+1)^{-2}\) (O `YM/RG/History.lean:114`), and `adm` gives \(J\ge4\) (O `History.lean:73`). Hence \(D_i\ge e^{16i}\). For any \(\theta>0\) and \(C\ge0\),
\[
 \sum_{i\ge0}C\,D_i^{-\theta}\le \frac{C}{1-e^{-16\theta}} .
\]
So any power-law UV decoupling \(|\varepsilon_i|\le C(P)\,a_i^{\theta}\), with C uniform in N, would already make \(\sum_i|\varepsilon_i|\) bounded uniformly in N. A bounded spread (5) needs only this together with Lemma A. The coarse prefix \(i<i_0\) is bounded by \(2\sum_{i<i_0}w_i\) in any case.

## 5. The term and the source premise that prevent the comparison (CITED; consequences ARGUED)

**CITED, choice structure of the selected family.**
- `fundedRun hG hb := (constructionRun hG hb).choose` (O `YM/Independent/ConstructionRun.lean:30–31`). `Nonperturbative.existence` uses `R := Independent.fundedRun hG hb` (O `YM/Nonperturbative/Headlines.lean:21`).
- The arcs are chosen per pair (p, N) as `bought h X p N := Classical.choice (Arc.bought p N ...)`, and the bare point by `choose k ...` (O `YM/FullVolume/Rods.lean:48–49,64`).
- The step operators: `Lyrics.licenses` builds `prim := fun _ _ _ hm => Classical.choice (Chord.acquires h hm)`, one independent choice per (N, m, n), and `start` by `choose f he using Graces.hops R` (O `YM/FullVolume/C/Songbook.lean:68–69`). The reading operators are `halls := Classical.choice (opal T.gains)` per (N, n) (O `YM/FullVolume/Stage/Coup.lean:27`).
- Each Chord's moment uses its own `listing`, `source` and ordinal through `finish … shelves … branch` (O `Songbook.lean:43–47`). Each spring uses a further `Classical.choice (Tree.select …)` (O `Songbook.lean:57`).
- Uniqueness is proved only at fixed (N, n): `Lyrics.deterministic` (O `Songbook.lean:89–93`) and Contest uniqueness (row 2242).
- The only cross-period geometric file states “Patch continuity across periods geometry ONLY” and “no comparison proof on IO yet” (O `YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Slide/Bridge.lean:2,34`).

**ARGUED (metatheory).** A Lean theorem about `h.choose` holds in every model in which `Classical.choice` is interpreted by any choice function. So it holds for every witness of the existential. A two-period bound for the actual family therefore has to follow from the predicates that every admissible Chord, Arc and Lyrics satisfies on each side separately. The exported per-side predicates give \(|e^p_i|\le w_i\) (row 2227 eq. (3)), hence only \(|\Delta_i|\le 2w_i\). Its sum is \(\asymp N^{9/10}e^{-2(\log\log N)^2}\to\infty\). **This is a nonsummable majorant, not a proven nonsummable term.** No divergence of the actual signed sum is claimed. The scalar examples of rows 2227 and 2242 show that the scalar clauses permit log drift. They do not realize Wilson densities.

**The explicit missing input (one statement).** For nonwrapping supports at level i, the pre-projection activities on sides \(P_qD_i\) and \(P_pD_i\) must agree after the chart lift, up to an error \(\varepsilon_i\) with \(\sum_i\varepsilon_i\) bounded uniformly in N. This must hold for equal incoming data on a common chart. The step output must also be Lipschitz in the incoming coupling vector, with total response \(K\) as in Lemma A. Equivalently, the constructor's reading must equal a measure functional of the pinned chain (§3) up to summable errors, and that pinned chain must have the uniform UV decay of §4. The first unpriced coefficient is row 2227's: the nonwrapping diagonal affine Hessian of the small-support pre-reset activity on the two incoming histories. It already occurs at the first step \(N\to N-1\). At equal bare x, that first step is a pure finite-volume question for the Wilson chain. Lemma B then reduces it to the boundary covariance alone, except that the noise parameter \(b_N=x\) is common there.

## 6. Divisible covers and the cofinal extension

**CITED, not re-traced for the funded run.** The calendar builder `book` sets period \(i\) to `page (M+i)` \(=4(M+i+1)\) (O `YM/Price/Waits.lean:87,102`). The schedule interface exports only strictly increasing multiples of four (O `YM/Lattice/Scale.lean:32–34`).

**PROVED, assuming the `book` list.** For any \(p_0\), put \(v(k)=(M+p_0+1)\,k!-M-1\) for \(k\ge1\). Then \(P_{v(k)}=P_{p_0}\,k!\). The sequence v is strictly increasing with \(v(1)=p_0\), and \(P_{v(k)}\mid P_{v(k')}\) for \(k\le k'\). So every pair in this chain is a divisible cover. Without the `book` formula, the exported interface does not guarantee any divisible pair.

**What a divisible cover buys.** **CITED via row 2227:** the exact image identity holds only at the stationary/Gaussian level, where the period-n covariance is the k-fold periodisation of the period-kn covariance. **ARGUED:** there is no exact identity for the interacting push. The restriction of the kn-torus Wilson law to period-n configurations is singular, and on that subspace the action is \(k^4W_n\). So the divisible cover helps only the chart lift in §5. It does not supply an exact identity for the discrepancy.

**PROVED (extension of a pair estimate).** Suppose \(|\beta_{N,v(k)}-\beta_{N,p_0}|\le B\) for all k and all N in cutoff sets \(G_k\), and each \(G_k\) is cofinal in N. Then row 2227's (5) holds with \(b^{\rm ref}_N=\beta_{N,p_0}\) along \(k_j=j\). Any two chain members are within \(2B\). Two requirements remain for use. (i) The chain must be imposed in the **requested** order v before acceptance refines it (row 2227 §“What the Wilson limit actually needs”). A refinement of a subsequence of the chain stays in the chain. (ii) The reference \(\beta_{N,p_0}\) is an October calibration and not a preassigned physical one. The IR estimate must hold on \([\beta_{N,p_0}-B,\beta_{N,p_0}+B]\) at the jointly good meshes, or \(p_0\) must be compared once with the release root. If the bound holds for every N, the jointly good meshes are just the IR-good cutoffs of each chain period.

## 7. The direct reference-response test

**PROVED (infeasible on actual meshes; Lean-checked integer facts).** By Lemma C's inputs, every block factor satisfies \(L_i\ge e^{16}\). The Taylor partial sum gives \(e>1957/720>2718/1000\), and \(2718^{16}>8.86\cdot10^6\cdot1000^{16}\). Hence \(L_0\ge 8.86\cdot10^6\). With \(P_p\ge4\), the finest torus at \(N\ge1\) has \(\ge(4\cdot8.86\cdot10^6)^4>10^{30}\) sites. The AS reference cube at \(a=1/D_N\) has side \(2L^M D_N\) sites, which is larger still. Lean 4.36.0 on the Mini (`r2250/MeshSize.lean`, all by `decide`) printed:
```
'taylor_partial' does not depend on any axioms
'e_lower' does not depend on any axioms
'pow16' does not depend on any axioms
'sites4' does not depend on any axioms
```
The bound \(e>\sum_{k\le6}1/k!\) is the positive-term series and was not kernel-checked; the integer inequalities were. In addition, \(\beta_{N,p}\) is a `choose` value with no computable digits (§5), and the calendar constants come from `factorG`'s existential. **No primary Wilson datum at an actual October coupling can be produced.** A Monte Carlo of \(R_a\) on small lattices would test nothing about these couplings.

**CITED (why the release does not help directly).** AS calibrates on its fixed reference torus \(2L^M\). It then uses the same \(g(K_j)\) at **every** volume \(m_j\) and \(v_{j,t}\) (AS `YM4 Lean/Challenge.lean:116–123,233–250`). Its period spread is zero by construction. October calibrates separately at each period, so the release fixes no October period offset. The O(1) comparison among October periods (§2–§5) and one reference comparison (§6 (ii)) both remain. The bracket \(r_-\le U_a(\beta_{N,p})<r_+\) would need \(\beta_{N,p}\) to within O(1). That is the same open quantity.

## 8. Status table

| Claim | Status |
|---|---|
| Sign bookkeeping, \(D_N=-\sum\Delta_i\) | PROVED |
| Lemma A (shooting comparison, exact κ=0 identity) | PROVED |
| Lemma B (retune + boundary-law signed covariance) | PROVED for the finite-range chain at given couplings |
| Hessian = pinned-law covariance; δ = measure functional up to (4), forced, edge/flux terms | ARGUED, not proved for October norms |
| Pinned-chain UV decay ⇒ \(\varepsilon_i\lesssim e^{-\kappa P_*D_i/B_i}\) | ARGUED |
| Lemma C, \(D_i\ge e^{16i}\), power decay summable | PROVED from CITED calendar fields |
| Independent per-(N,m,n) choices; no cross-period IO comparison in O | CITED (lines above) |
| Any proof must hold for every witness | ARGUED (standard model-theoretic soundness of `choice`) |
| Divisible chain \(P_{p_0}k!\) | PROVED given the `book` period list; funded-run use not traced |
| Direct test infeasible (>10³⁰ sites, noncomputable β) | PROVED; integer parts Lean-checked |
| Kernel replay of O or AS | NOT DONE |

RESULT: PROVED a shooting-comparison lemma. If the cross-period reset discrepancy is an input response with total \(K\), \(Ke^K<1\), plus a same-input error \(\varepsilon_i\), then \(|\beta_{N,q}-\beta_{N,p}|\le e^K\sum|\varepsilon_i|/(1-Ke^K)\), with the exact identity \(-\sum\varepsilon_i\) when there is no input response. PROVED an exact signed-covariance decomposition (retune term plus boundary-law term) for any local response of the Wilson block chain on two tori. PROVED that on the actual calendar \(D_i\ge e^{16i}\), so any power-law UV decoupling is summable. PROVED (integer parts Lean-checked, no axioms) that every October mesh with \(N\ge1\) exceeds \(10^{30}\) sites, so no measured bracket on actual histories exists. FAILED to get a signed estimate on the selected histories. CITED as the blocking premise: the selected run is `(constructionRun ..).choose`, its step operators are independent `Classical.choice` picks per (N, m, period), and O has “no comparison proof on IO yet”. So the only exported cross-period control per step is the nonsummable \(2w_i\). First unproved step: a cross-torus lift theorem for the October step on nonwrapping supports — the pre-projection affine Hessians on sides \(P_qD_i\), \(P_pD_i\) agree at equal incoming data up to summable \(\varepsilon_i\), and are Lipschitz in the incoming coupling vector with finite \(K\). Equivalently, the reset must be a measure functional of the flat-pinned block chain, and that chain must have uniform UV decay. Any such theorem must hold for every admissible witness.
