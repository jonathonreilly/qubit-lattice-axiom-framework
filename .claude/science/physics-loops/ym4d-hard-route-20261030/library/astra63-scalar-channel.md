# Scalar transmission and the stress angle

**Expert prompt · my reconstruction for Jürg Fröhlich**

> Start with the exact scalar and spin-2 spectral kernels. Optimize the signed inequality over positive measures, then identify the weakest constraint that pure Yang–Mills must add. Velocity bins lose cancellations, frozen staples lose the gauge average, and a fixed stencil can manufacture a sign. Test every proposed constraint on Maxwell theory, a massless scalar, and a gapless continuum. Prove what survives the ordered limits and isolate the first missing dynamical estimate.

## Current summary

**FAILED to establish the late Wilson sign or a gap.** No owner action or purchase needed. **ARGUED.** Keep the Jaffe–Witten problem. Strict B asks for more than the proposed gap proof needs. The better question is how much scalar loss can be paid on all physical annuli together. I find an exact scalar measurement from the same X, a sharp allowance, and a stronger short-distance starting signal for a single test. Persistence remains the physics problem.

**PROVED on paper under the stated inputs.** Use the original unselected readings \(P,Z,-V\) of \(X=J_{11}-J_{22}\), brackets \(Y[R]=\int_R^{2R}r^8Y(r)\,d\log r\), \(I=7P+Z-8V\) and \(M=P+3Z-4V\). Assume the positive conserved stress shells of [2730 §3](drafts/push/2730.md). First read **§§12,17,20**. With \(d=-r\partial_r\), the exact subtraction is
\[
 M=(d-8)V-dH,\qquad
 S(r)=V(r)-V(2r)-\int_r^{2r}(P+3Z+4V)(t)\,d\log t=H(r)-H(2r).
\]
Here H is the scalar-shell heat integral of \(s|\mathbf p|^2\), with \(s\) the mass squared. The inner integral in S has **no** eighth power. The timelike scalar contribution \(dH\) subtracts strictly at every radius when the supplied anomaly holds. S cancels spin two exactly. A possible longitudinal null pole stays in V.

**The sharp allowance.** For any fixed \(0\le c<2048/255\), the relaxed inequality
\[
                  M[R]+c S[R]\ge0
\]
on late doublings implies bounded total negative M, independently of A. It follows from the exact telescope (47). A homogeneous massless scalar passes by equality at the critical constant, with infinite debt. With A and the phasewise vacuum threshold hypotheses even a reduction from the critical coefficient on sparse indices suffices if the reductions have divergent sum, §18. No comparison between different phases or common gap value has been inferred.

**A common start and one test.** Fix any physical \(h>0\), \(\Delta_h Y(r)=Y(r)-Y(r+h)\), and let
\[
 Q_h[R]=\sqrt{\tfrac{1024}{85}(\Delta_h^4 V)[R]\,(\Delta_h^2 S)[R]} .
\]
The sum of these payments on every infrared doubling tail is finite, including with a null pole. One may add any fixed multiple to the allowance. Under the supplied ultraviolet assumptions, \(I>0\) in brackets and \(M[R]+\kappa Q_h[R]>0\) start on the **same** arbitrarily short physical doublings in every phase for any fixed \(\kappa>0\), §§10–12. Thus
\[
       (P[R]+Z[R]+Q_h[R])/V[R]
\]
starts above 2 by order at least \(1/\log(1/R)\). **GUESS.** Keep any fixed positive margin above 2 on late doublings. This alone would give a gap almost surely under VT. No separate A would be required. It is a compensated test. Actual M can be negative at every radius for positive shells matching the leading ultraviolet coefficients and passing A, as proved in §14. Those spectra are not Wilson models.

**Other results.** §3 proves the \(13/7\) one-angle threshold of [one-sign](drafts/push/one-sign.md), including equality with the explicit curl detector inputs. §§5–9 give the three velocity bins, finite translation filter, one-transfer and two-staple calculations. The common action estimate fails at the signed cross term (30). §19 gives a sharp low-mass scalar concentration requirement under a separate spin-two upper bound. §21 gives the limit order and explains why bare matching is still needed for the clover route.

**Evidence.** The corrected exact finite algebra script passed. The Mathlib file is unrun. No Lean kernel or independent review result is claimed. The source manifest, failure log, checks and stopping decision are in §22.

## Derivation

### 1. Scope and an exact accounting for B

**CITED.** [Jaffe and Witten §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) asks for existence for each compact simple group, with the field and short-distance requirements there and a finite positive mass. I see no defect that would remove the spectral problem. An estimate on one qualifying vacuum can suffice for a given group. In this calculation use the requested unselected mixture, with the same refinement throughout. Denote by \(P,Z,-V\) the connected pairs of \(X=J_{11}-J_{22}\) on axes 1, 3 and the 12 bisector, respectively, by \(I=7P+Z-8V\), \(M=P+3Z-4V\). Write \(Y[a,b]=\int_a^b r^8Y(r)\,d\log r\), \(Y[a]=Y[a,2a]\), \(\widehat Y(r)=r^8Y(r)\), \(d=-r\partial_r\).

**Inputs throughout.** Assume the positive stress representation in [2730 §3.1](drafts/push/2730.md) for the centered tensor, including the mixture when used. Use Minkowski metric \((+---)\), \(s=m^2\), \(q=|\mathbf p|^2\), \(E=\sqrt{s+q}\). The shell integration convention is
\[
 \mathcal H_i[f]\,(r)=\int_{[0,\infty)}d\rho_i(s)
 \int_{\mathbb R^3} e^{-rE} f(s,q)\,\frac{d^3\mathbf p}{2E},\qquad i=0,2 .
\]
The tensor kernels are \(R_{ab}R_{cd}\) and \((R_{ac}R_{bd}+R_{ad}R_{bc})/2-R_{ab}R_{cd}/3\), with \(R=pp^t-s\eta\). Assign any longitudinal null weight to 0. Assume local finiteness and finiteness of separated heat moments at all positive radii. All trace readings below are centered **within phases** before mixing. Differencing a trace at two radii also removes a possible constant from between-phase variance.

**PROVED under these inputs.** The following are identities with no discarded signed range. In a column a polynomial denotes its \(\mathcal H_i\). Write \(T\) for the trace pair and \(H=\mathcal H_0[sq]\), so \(L=-3H\) in 2730. Here H has a different meaning from §2 of that note.
\[
\begin{array}{c|cc}
 &0&2\\ \hline
 V &4(q^2+sq)/3 &(8q^2+20sq)/9\\
 M &s^2-8(q^2+sq)/3 & (60s^2-40sq-16q^2)/9\\
 I &7s^2+8sq+8q^2/3 & (60s^2-120sq+16q^2)/9\\
 T &9s^2&0
\end{array}                                                     \tag{1}
\]
For the contraction use \(R_{00}=q,R_{11}=s+p_1^2,R_{01}^2=E^2p_1^2\). The reflected P is the 00 plus 11 square, Z the 11 minus 22 square, V four times the 01 square. In spin zero P and Z before averaging are \((q+s+p_1^2)^2,(p_1^2-p_2^2)^2\). In spin two the first is \(q^2+(s+p_1^2)^2+2E^2p_1^2\) less one third the corresponding spin-zero square, the second is \((s+p_1^2)^2+(s+p_2^2)^2-2p_1^2p_2^2\) less one third the spin-zero square. For V the spin-two square before multiplying by four is \(q(s+p_1^2)/2+E^2p_1^2/6\). Averaging uses \(q/3,q^2/5,q^2/15\) for \(p_i^2,p_i^4,p_1^2p_2^2\) by the uniform direction cosine and the square of \(q\). This gives (1).

For either measure, in the same polynomial notation,
\[
 (d-8)q^2=5sq-2q^2,\qquad (d-8)sq=3s^2-4sq.                       \tag{2}
\]
Indeed the radial density is \(2\pi\sqrt q\,dE\) above \(\sqrt{s}\). Integrate \(-E\partial_E e^{-rE}\) by parts, with the boundary terms zero. The resulting operator is \(1+E^2/q+2E^2\partial_q\) before subtracting 8. A smaller positive heat time dominates differentiations.

Subscripts 0 and 2 on readings mean the contribution of the indicated spin. **In particular**
\[
 M_2=(d-8)V_2,\qquad M_0=T/9-2V_0,\qquad I_0\ge 2V_0,
 \qquad I_2=(d-8)D_2,\quad D_2=\mathcal H_2[(20sq-8q^2)/9].
                                                                    \tag{3}
\]
Thus \(|D_2|\le V_2\). Put \(D_0=\mathcal H_0[-(4q^2+11sq)/3]\). Equations (1)–(2) also give
\[
\boxed{\begin{aligned}
 M[a,b]&=\widehat{(V+H)}(a)-\widehat{(V+H)}(b)-\tfrac23 T[a,b],\\
 I[a,b]&=\widehat{(D_0+D_2)}(a)-\widehat{(D_0+D_2)}(b)+2T[a,b].
\end{aligned}}                                                     \tag{4}
\]
These hold for every \(0<a<b\). In particular \(V\le V+H\le 7V/4\). In the first line both charges against the initial endpoint are nonnegative. A null atom grows as \(r^2\) in the hatted endpoint even though T misses it completely. A direct check on the signs is to add three times the first line to the second. The endpoint divided by ten has columns \((4q^2+5sq)/15,(8q^2+40sq)/45\), hence lies between \(V/5\) and \(2V/5\) and reproduces W of 2730 without using the component Ward calculation.

**PROVED, independent of A.** B on a given doubling is exactly the first line of (4) having a positive right hand side. B eventually implies both a bounded \(\widehat V\) and a finite fourth radial moment \(T[a,\infty)\) on its tail. For intermediate radii use monotonicity of V and the factor \(2^8\). Even the weaker assertion \(\inf_{n>j} M[R_j,R_n]>-\infty\) at a fixed starting j is equivalent to these two bounds, by (4). This identifies the cost of the bounded-debt strategy. The lower bound for a sum concerns the **signed** sum, not the sum of negative parts.

### 2. A threshold input that sees no scalar

**CITED with extra hypotheses.** See [VT §3.1, Lemmas 4–7, Corollary 6](record/library/opus56-free-e.md#L132) and the earlier transverse detector [run 2456, CCXLII (1698)](record/ym4d-method-transfer-astra63/transfer.md#L29500). I give the curl adaptation needed here so the detector need not import the latter paper's further results. Take VT (S), (G), (N), (Q2) in each tested phase, the local rotation law on derivatives specified below, and the local preparation estimate of VT Lemma 4 as hypotheses. These include clustering, the dense common smooth energy domain with continuity and locality there, cyclicity, polynomial point-corner bounds and local implementation of translations. I have not verified them for the November construction. There is no uniformity assumption on the constants across phases.

**PROVED under those hypotheses.** In any gapless such phase
\[
 \liminf_{b\to\infty} V_2[a,b]/\log(b/a)>0\qquad (a>0).              \tag{5}
\]
Here are details of the threshold argument. Write \(p_j=T_{0j}\) for the physical momentum densities and \(C=\nabla\times p\). Its corner norm \(N(u)\) and vacuum corner norm \(F(u)\) are the maxima over the three components between energy cuts through u, respectively with vacuum input. Differentiation on a cut is a commutator with a bounded momentum of norm at most u. Thus the corners exist with polynomial bound \(C_*(1+u)^k\), increasing k from the bound on p as necessary. The vacuum scalar column of p is longitudinal, so C kills it even on the null cone. On the remaining column taking the spatial curl costs at most \(|\mathbf p|\le E\) in vector norm. In particular
\[
 F(u)^2\le (3e/4)u^2 V_2(1/u).
\]
The factor 3 counts components and the 4 is in the definition of V.

For integers \(l>\max(k,5)\) put \(N_* = \sup_u N(u)/(1+Ru)^l\), and likewise \(F_*\). The envelope bound \(N_*\le c_l F_*\) uses no charge property. For clarity, choose u attaining at least half the supremum if positive, rescale energy by u and divide C by \(N(u)\). The rescaled corners at v are at most \(2(1+v)^l\), on the vacuum at most \(2(1+v)^l F_*/N_*\). Smear the maximizing component at cut one against a real smooth probability bump inside \(|t|+|x|<1/8\). This changes that corner by at most \(1/4\) by the spectral cone bound, so some unit input there has output norm at least \(1/2\). Its output energy norm is bounded by a constant depending on l and the bump. Indeed on output bands \([j,j+1)\), \(j\ge 2\), the time-frequency gap is at least \(j-1\). Use a smooth multiplier vanishing for \(|\omega|<(j-1)/2\) and one above \(j-1\), divided by \((i\omega)^n\), on the nth time derivative of the test. Its inverse transform has \(L^1\) norm \(O_n((j-1)^{-n})\) by scaling and two integrations by parts. Sum with \(n>l+3\). The same argument bounds the vacuum norm by a constant times \(F_*/N_*\). VT Lemma 4, which bounds output by a function of the relative energy norm times the adjoint vacuum norm, proves the envelope assertion.

For a constant unit axis e use the tests
\[
 f_S(t,x)\, (e\times x)/2,\qquad -f_S(t,x)|x|^2 e/2,\qquad
 f_S=S^{-1}\alpha(t/S)\chi(x/S).
\]
Here \(\alpha\) is a smooth time probability bump in \((-1,1)\), and \(\chi\) a smooth compact spatial cutoff equal to one on the ball of radius 3. Smear C against these vector tests. Moving the curl to the test gives p smeared against \(f_Se\) and \(f_S(e\times x)\), respectively, plus terms supported on the spatial cutoff derivative. Those commute with insertions in \(|t|+|x|\le S\) by spacelike separation. Use (Q2) on the first. On the second require the usual rotation commutator on C smeared with a spatially radial test near zero, rotating either transverse component into the other up to sign. This follows from the full local rotation law by differentiation and integration by parts, with the orbital action zero on the radial test. It is an explicit input beyond a law stated only on radial smears of p.

For the rotation test the \(L^1\) cost with n time derivatives is \(O_n(S^{5-n})\). Sandwich the rotation commutator for the component attaining \(N(u)\) on the output side between cuts through u, and let the radial probability test shrink to zero. Insert an intermediate cut through \(u+h\) and the higher bands from \(u+2^j h\) to \(u+2^{j+1}h\). The preceding multiplier estimate on the rotation test gives
\[
 N(u)\le c S^5 N(u+h)^2+
 c_n S^5\sum_{j\ge0}(2^j h S)^{-n} N(u+2^{j+1}h)^2 .
\]
The shrinking smear has norm cost one on each cut. For \(n>2k\) the sum dominates the limit and on a fixed cut the point limit holds in norm.

Let \(u_i=(1+2^{-i})/(2R)\), \(x_i=R^5N(u_i)\), \(a_*=R^5 N_*\). Use \(u=u_{i+1}, h=2^{-i-2}/R, S=4^iR, n=2l+24\). Since \(1+R(u+2^{j+1}h)\le 3\cdot 2^j\),
\[
 x_{i+1}\le A_l4^{5i}(x_i^2+a_*^2 4^{-12i}).
\]
For sufficiently small \(a_*\), induction gives \(x_i\le 2^l a_*4^{-6i}\). Indeed the upper bound for the next term is \(A_l(4^l+1)a_*^2 4^{-7i}\). Thus \(N(1/(2R))=0\). The translation tests now tend strongly to zero on each cut strictly below \(1/(2R)\), since the low corner is zero and across the fixed energy separation the same estimate costs \(O(S^{4-n})\) summably over dyadic output bands for large n. In the commutator against a polynomial applied to the vacuum, move this symmetric test onto the low vector and the vacuum on the two sides. By (Q2) all matrix elements of spatial momentum from those polynomial vectors to the low vector vanish. Density makes the low vector spatially invariant, hence a vacuum multiple by clustering. This proves a gap whenever \(R^5 F_*\) is sufficiently small.

For a gapless phase this implies, for every R, with \(v_2(t)=t^8 V_2(t)\),
\[
 0<c\le \sup_{t>0}\frac{(R/t)^{10}}{(1+R/t)^{2l}}v_2(t)
 \le v_2(R)+256\sum_{j\ge0}2^{-(2l-10)j}v_2(2^{-j-1}R).
\]
The last bound uses decreasing \(V_2\). Integrate in \(d\log R\) from a to b. The terms below a cost a bounded amount by taking l sufficiently large, since \(V_2\le V\) has at worst a power singularity at zero by the point bound for p and band summation. The other terms cost at most a fixed multiple of \(V_2[a,b]\). This proves (5). For the mixture use Tonelli and Fatou along any minimizing sequence. Positive probability of gapless phases forces (5) also for the mixture, with a possibly different constant, assuming measurability of the phase readings and gap event.

### 3. The exact one-angle threshold

**PROVED.** There is a sharper conclusion than the suggested Mellin argument in [one-sign §3](drafts/push/one-sign.md). Set
\[
 Q=P-\tfrac{13}{7}V,\qquad
 D=\mathcal H_0[32q^2/105+sq/3]+\mathcal H_2[2sq/9].
\]
Then
\[
 Q=(d-8)D-\mathcal H_2[128q^2/315+176sq/63]
       \le (d-8)D-\tfrac{16}{35}V_2.                              \tag{6}
\]
Indeed the scalar coefficients of Q in descending powers of s are \(1,4/21,-64/105\), exactly (2) applied to its D. In spin two they are \(2/3,-232/63,-128/315\). Subtract the derivative of \(2sq/9\) to get (6). In particular D is positive. For one phase, or the mixture under §2,
\[
 \boxed{\quad
 \limsup_{b\to\infty} \frac{Q[a,b]}{\log(b/a)}\ge 0
 \quad\Longrightarrow\quad
 \text{a gap in the phase, respectively almost surely}.\quad}       \tag{7}
\]
This follows by integration and (5). For an angle \(\tan^2(2\theta)=13/7\), the pair on the ray is \(Q\cos^2(2\theta)\) by rotation and the spatial flip of the crossed component. Thus at equality of the critical coefficient one may even allow sublinear accumulated loss along a subsequence. If the coefficient is increased by any fixed positive amount, the same proof with the additional negative multiple of V uses just VT Corollary 6 in place of the curl argument. For an eventual nonnegative sign at a strictly larger coefficient even Corollary 3 suffices, since then V is summable on log scale and \(V[r/2]\ge (1-2^{-8})\widehat V(r)/8\).

**PROVED, sharpness.** For a homogeneous scalar measure \(d\rho_0=c\,ds\), (2) gives \(\mathcal H_0[sq]=(2/5)\mathcal H_0[q^2]\) and \(\mathcal H_0[s^2]=(4/3)\mathcal H_0[sq]\). Therefore \(P_0/V_0=13/7, Z_0/V_0=1/7\). This alone need not implement translations. Even an implementing gapless field can approach the ratio from below. Add to the canonical free massless scalar stress an arbitrary real multiple g of \((\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box){:}\phi^2{:}\). This is identically conserved and has zero translation and spatial rotation charges by integration by parts against plateau tests (the spatial derivative paired with the infinitesimal rotation gives zero divergence). The boost charge also has zero improvement since the 00 component is a spatial Laplacian and the weight is affine. Cutoff derivatives commute with local fields for sufficiently large plateaus. The square at order \(g^2\) has exactly the homogeneous scalar kernel, since Wick's rule gives \(2\langle\phi(x)\phi(0)\rangle^2\propto |x|^{-4}\) at separation, also the scalar propagator integrated against constant \(ds\) by scaling. Its V coefficient is strictly positive. The lower powers of g have the same r scaling. Thus any smaller coefficient admits a strict positive sign in a gapless field. This example concerns the angular inference, not the Wilson law or a proof of every analytic input of a particular reconstruction.

**PROVED, extension.** For \(-1/3<\lambda<1\) the sharp corresponding threshold on \(P+\lambda Z\) is \((13+\lambda)/7\) times V. For \(0\le\lambda<1\) use \((1-\lambda)Q+\lambda U\) with \(U=(d-8)W\) as above. For \(-1/3<\lambda<0\) interpolate Q with \(P-Z/3-38V/21\). Its scalar part is \((d-8)\mathcal H_0[20q^2/63+sq/3]\). Its spin-two part is \(-\mathcal H_2[80q^2/189+760sq/189]\), by (1) and the contractions before (1). These give a positive endpoint and strict spin-two cost. The same improved free field proves lower sharpness. At \(\lambda=1\) this strict cost disappears and Maxwell has equality. In particular for A alone the critical coefficient on \(7P+Z\) is \(92/7\), a margin of \(36/7\) above 8. The much smaller ultraviolet margin has a real problem with scalars.

### 4. Replace the B comparison by just two positive readings

**PROVED under §1, independently of A.** On positive radii put
\[
 J(r)=\widehat V(r)-\widehat P(2r),\qquad
 \mathcal J(a,b)=\int_a^b J(r)\,d\log r
                  = V[a,b]-P[2a,2b].
\]
In this section J with no indices denotes this difference only. The new test on two successive annuli is
\[
                  P[R_{j+1}]\le V[R_j].                          \tag{8}
\]
The exact critical factor is one on the **weighted** readings. With point values the corresponding factor is \(2^{-8}\). Equality holds for Maxwell. At the far end of a gapped theory the farther reading is exponentially cheaper, even if the lightest state is scalar.

Here is a quantitative reason to use (8). Write \(D_P=\mathcal H_2[-8q^2/45+2sq/9]\) and \(C_0=P_0-V_0\). Directly from the shell contractions,
\[
 P-V=(d-8)D_P+C_0,\qquad
 C_0=\mathcal H_0[s^2+4sq/3+8q^2/15]\ge\tfrac25 V_0,\qquad
 -V_2/5\le D_P\le V_2/10 .
\]
Thus with \(E_J(r)=V[r]-\widehat D_P(2r)\),
\[
 \boxed{\quad \mathcal J(a,b)=E_J(a)-E_J(b)-C_0[2a,2b],
 \qquad E_J(r)\ge\tfrac{11}{40}\widehat V(2r).\quad}              \tag{9}
\]
Indeed \((d-6)V\ge0\) in both columns, with residuals \(4\mathcal H_0[sq+s^2]\) and \((20/3)\mathcal H_2[s^2]\) by (2). Hence \(V[r]\ge(3/8)\widehat V(2r)\) by integration of the sixth-power bound. The integral of \(\widehat V(r)-\widehat V(2r)\) supplies precisely the two V annuli in (9). In particular **all scalar shells pay strictly into the same loss**, including the null pole. The numerical coefficient \(2/5\) is attained on that pole.

There is an explicit transfer of debt. Since \(M_0\ge-2V_0\), (3) and (9) give
\[
 M[2a,2b]\ \ge\ 5\mathcal J(a,b)-5E_J(a)
            +\widehat V_2(2a)+\tfrac38\widehat V(2b).             \tag{10}
\]
Here \(5(11/40)-1=3/8\). The factor five cannot be decreased in this particular shell comparison \(M_0\ge-5C_0\). There is no claim that every prefactor of a summed bound is optimal. The conclusion controls signed sums even when individual intervals have the wrong sign.

In fact at fixed a the following three properties are equivalent on the doubling endpoints \(b=2^n a\).

* \(M[2a,2b]\) is bounded from below uniformly in n.
* \(\mathcal J(a,b)\) is bounded from below uniformly in n.
* \(\sup_{r\ge 2a}\widehat V(r)<\infty\) and \(V_0[2a,\infty)<\infty\).

The second gives the third by (9), and (3) gives the first from the third. From the first get the bounds in (4) including finite \(T[2a,\infty)\). Equation (3) gives a lower bound on the integrated \(M_0\) after paying at most \(\widehat V_2(2a)\). Thus \(2V_0=T/9-M_0\) integrates to a bounded quantity. This also bounds the integrated \(C_0\) by its displayed formula, hence gives the second by (9). These implications do not pass from a bounded signed loss to a pointwise strict B.

**PROVED under A, with much greater slack.** Let \(E_*(r)=6V[r]+\widehat W(2r)\). There is an exact second way to combine the new test with A,
\[
              I[2a,2b]+6\mathcal J(a,b)=E_*(a)-E_*(b).           \tag{11}
\]
Indeed \(I-6(P-V)=U=(d-8)W\). Consequently, under A with margin \(\delta>0\), it suffices for unbounded doubling endpoints b that
\[
 \mathcal J(a,b)\ge-\eta I[2a,2b]-C,\qquad \eta<1/6.              \tag{12}
\]
Only this subsequence is needed since \(I[2a,2b]\ge\delta V[2a,2b]\) for a late start. The latter positive integral is then bounded, so VT Corollary 3 applies phasewise by Tonelli and monotonicity. Even replacing C by \(o(\log b)\) suffices under VT Corollary 6, by its lower bound and Fatou. Equivalently the positive gain in (11) leaves strictly less than a third of I as allowed negative M, up to bounded debt on the tested prefixes. More explicitly, \((1-6\eta)I\le E_*(a)+6C\) there, which gives a uniform bound on \(V[2a,2b]\) and hence on the negative M sum by \(M\ge-4V\). On the canonical massless scalar \(P/V=5/3, Z/V=1/3\) (differentiate the propagator and contract the two gradient squares, as in [2718 §11](drafts/push/2718.md#L145)). Then \(\mathcal J=-2V[a,b]/3=-I[2a,2b]/6\) exactly. Thus the endpoint of the allowance is false as a gap inference. A massless photon plus a massive component has bounded debt and no A margin.

**PROVED, what is sharp about scalar contamination.** The scalar column obeys
\[
 I_0=\tfrac{36}{7}V_0+(d-8)\mathcal H_0[44q^2/21+7sq/3],\quad
 M_0=-\tfrac{12}{7}V_0+(d-8)\mathcal H_0[4q^2/21+sq/3].
                                                                    \tag{13}
\]
Thus if \(\widehat V\) is bounded, the two accumulated signs are respectively \(36/7\) and \(-12/7\) times the accumulated scalar V, up to bounded endpoints, by (3). No spin-two distribution at finite distance has been fitted. In particular if A holds and a positive fraction of phases is gapless, then along the doublings
\[
 \liminf_{b\to\infty}\frac{V_0[a,b]}{V[a,b]}\ge\frac{7\delta}{36}
                                                                    \tag{14}
\]
under this boundedness and VT Corollary 6. The constant is sharp for homogeneous mixtures of the two columns, including the free scalar control at \(\delta=4\). This proposes a scalar target with a **strictly positive tolerance**. B by itself would require the scalar integral to be finite. Boundedness of \(\widehat V\) is not assumed in (8)–(12).

**PROVED, limits of the ordinary trace argument.** Integrating a single positive-mass shell with \(r^8 d\log r\) over all radii gives \(\pi\,7!\,s^{-1}\int_0^1\sqrt z\,f(z)\,dz\) for kernel \(E^4 f(z)\), using \(z=q/E^2\). Thus for the trace, \(f=9(1-z)^2\), the infrared price is a constant times \(\int_{(0,1]}d\rho_0(s)/s\). Restricting r to \([a,\infty)\) keeps a fixed positive fraction of that integral for \(s\le1\) by the heat integral on \(rE\ge aE\), for example on \(z\le1/2\). The high masses are harmless there by reserving half the heat. The same statement holds for \(V_0\) with \(f=4z/3\), and the latter also sees any null atom. The time-differenced estimate in [2718 §1](drafts/push/2718.md#L90) only requires finite \(\rho_0((0,1])\). The constant density near zero separates the two requirements. The fourth moment in [Procházka and Zwicky, abstract and §2](https://arxiv.org/abs/1703.01239) involves endpoint hypotheses. I do not import infrared conformality or finiteness of that moment.

### 5. The three velocity ranges with the error retained

**PROVED.** The cut that matters can be taken on the positive momentum-density reading V alone. It has an explicit nonzero tolerance if A holds. Here is the derivation, including the signed middle in the original proposal.

Use \(z=q/E^2\), write \(v_i(z),m_i(z)\) for V and M in (1) divided by \(E^4\). Thus
\[
 v_0=4z/3,\quad v_2=(20z-12z^2)/9,\qquad
 m_0=1-14z/3+z^2,\quad m_2=(60-160z+84z^2)/9.
\]
The masses of \(\sqrt z v_i\) on the unit interval are \(N_0=8/15,N_2=32/63\), with cumulative fractions
\[
 C_0^v(x)=x^{5/2},\quad C_2^v(x)=x^{5/2}(7-3x)/4.
\]
For \(\sqrt z m_i\) the signed primitives from zero are
\[
 B_0(x)=x^{3/2}(2/3-28x/15+2x^2/7),\quad
 B_2(x)=8x^{3/2}(1-x)(5-3x)/9.
\]
For each column the three integrated coefficients in units of its total V are exactly
\[
 \frac1{N_i}\left(B_i(1/5),\ B_i(3/5)-B_i(1/5),\ B_i(1)-B_i(3/5)\right).
                                                                    \tag{15}
\]
The first entry is positive and the last negative. The middle is negative in spin zero and positive in spin two by substitution. Indeed \(B_2(1/5)=704/(1125\sqrt5)\) and \(B_2(3/5)=256\sqrt{3/5}/375\). The sums are \(-12/7,0\) respectively. These coefficients describe a constant mass-squared density at each energy, and arbitrary measures **with the following endpoints**.

For a bounded piecewise continuous kernel g on the unit interval write \(k_i=\int_0^1\sqrt z\,g(z)dz/N_i\), \(f=g-k_iv_i\), and
\[
 d_f(z)=\frac{\int_0^z\sqrt y f(y)\,dy}{2\sqrt z(1-z)}.
\]
For an interval use \(g=m_i 1_{\rm interval}\). Then
\[
 \mathcal H_i[E^4g][a,b]=k_i V_i[a,b]
       +\widehat{\mathcal H_i[E^4 d_f]}(a)
       -\widehat{\mathcal H_i[E^4 d_f]}(b).                       \tag{16}
\]
Indeed the radial operator in (2) on \(E^4 d_f\) divided by \(E^4\) is \(2(1-z)d_f'+(1/z-3)d_f=f\). Integrate by parts piecewise, using continuity of the primitive at the cuts. At z=1 use the one-sided value, \(d_f(1)=-f(1)/2\) for the kernels here, consistent with \((d-8)=-2\) on a null shell. At zero the primitive is \(O(z)\). A specific bound on the absolute endpoint error in (16) is \( (3/2)\|f\|_\infty (\widehat V_i(a)+\widehat V_i(b))\). For \(z\le1/2\) use the lower integral, giving \(|d_f|\le2z\|f\|_\infty/3\). Above that use the negative upper integral, giving \(|d_f|\le\|f\|_\infty/(2\sqrt z)\). Both \(v_i\ge8z/9\), with \(9\sqrt2/8>3/2\), so on the upper half use also \(v_2\ge8/9\) there by concavity and \(v_0\ge2/3\). In the sum use the exact endpoints (3), (13) instead of adding absolute errors. For the homogeneous Maxwell measure the hatted endpoints in each range are constant and (15) cancels exactly. Neither positivity of the low bin nor the favorable tensor middle gives a gain by itself.

**PROVED, a comparison using just a velocity fraction.** Let \(0<x<1\), \(V^{\le x}\) use the same indicators on the actual reflected momentum pair, and put
\[
 L_x=V^{\le x}-C_2^v(x)V,\qquad
 \Delta_x=C_2^v(x)-C_0^v(x)=\tfrac34 x^{5/2}(1-x)>0.
\]
Then
\[
 L_x=(d-8)D_x-\Delta_x V_0,
\quad D_x=\sum_i\mathcal H_i\!\left[
 E^4\frac{N_i\, C_i^v(\min(z,x))(1-C_i^v(\max(z,x)))}
             {2\sqrt z(1-z)}\right].                              \tag{17}
\]
This is (16) on \(g=v_i1_{[0,x]}\), with the scalar mean retained. In particular \(D_x\ge0\). Its spin-two kernel is at least \((16/63)\Delta_x q^2\). For \(z\le x\) use \(C_2^v(z)\ge z^{5/2}\) and \(1-C_2^v(x)\ge1-x\ge\Delta_x\). For \(z\ge x\) use \(C_2^v(x)\ge\Delta_x\) and \(C_2^v(z)\le z\), the latter by differentiating \(z^{3/2}(7-3z)/4\).

With \(k_x=36/(7\Delta_x)\), (3), (13), (17) now give
\[
 I+k_x L_x=(d-8)\big(\mathcal H_0[44q^2/21+7sq/3]+D_2+k_x D_x\big).
                                                                    \tag{18}
\]
The endpoint on the right is nonnegative, since \( (36/7)(16/63)>8/9\). Under A it suffices to show on all late annuli
\[
 \boxed{\quad
   V^{\le x}[R]/V[R]\ \ge\ C_2^v(x)-\eta\Delta_x,
                \qquad \eta<7\delta/36 .\quad}                    \tag{19}
\]
The same cumulative version as (12) holds by integrating (18). No boundedness of \(\widehat V\) has been used. At the requested upper cut \(x=3/5\), the right side is \((13-3\eta)(3/5)^{5/2}/10\). The permitted shortfall from Maxwell is positive. The largest separation between the two reference fractions is at \(x=5/7\) by differentiation. Equality at the limiting tolerance is attained by homogeneous mixtures with scalar fraction \(7\delta/36\). Thus the slack is sharp in that class. This replaces comparing the three signed M bins by a **single positive fraction** with explicit tolerance. Its value for Wilson theory remains unknown.

**PROVED, direct test for strict B without A.** At a single node or annulus there is also a useful positive invariant-mass square and an exact control on the adverse bin:
\[
           M+2V=P+3Z-2V=\mathcal H_0[s^2]+\tfrac{20}{3}\mathcal H_2[s^2].
\]
This follows immediately from (1). In particular one can retain the entire signed middle and charge only twice the fast V,
\[
 M\ge \tfrac25 V_{\rm slow}+M_{\rm middle}-2 V_{\rm fast}.
\]
Indeed the ratios \((m_i+2v_i)/v_i\) are \(3(1-z)^2/(4z)\) and \(15(1-z)^2/(z(5-3z))\) for the two columns. The second is at least the first. The first decreases to zero and is \(12/5\) at the slow cut. The two constants are sharp as polynomial bounds, attained at the scalar cut and the null endpoint. More generally, for the mean \(\bar z\) under the **total** positive V weight, convexity of \(1/z-2+z\) gives
\[
                 M/V\ \ge\ 3(1-\bar z)^2/(4\bar z)-2 .
\]
No mass of the V weight lies at \(z=0\). Hence \(\bar z<(7-2\sqrt{10})/3\) suffices independently. These coarse bounds lose the Maxwell cancellation. In (16)–(19) it is retained. No such small mean has been proved for the Wilson law.

### 6. A finite translation calculation and its limits

**PROVED.** Keep a fixed time axis until after applying the filter. Write \(P^t,Z^t,V^t\) for the reflected square readings of \(J_{00}-J_{11},J_{11}-J_{22},2J_{01}\) at time t, allowing spatial displacement. The last includes a minus sign. Use the common multiplier
\[
              \phi(\mathbf p)=\tfrac13\sum_{j=1}^3\cos(3t p_j/4).
\]
It averages the six shifts of length \(3t/4\) along the spatial axes. Put \(u=5t/4\). At these shifts the output is
\[
 \begin{split}
 625 M_\phi(t)&=1117P(u)+2175Z(u)-1708V(u),\\
 625 V_\phi(t)&=283V(u)-192P(u)-150Z(u).                            \tag{20}
 \end{split}
\]
To derive the result let A be a traceless symmetric test matrix and n the direction of separation. At an axial separation the scalar, spatial vector and spatial traceless parts of A are orthogonal by rotations and reflection. Their coefficients give the unreflected pair
\[
 (P+V)(n^t A n)^2-(V+Z)n^t A^2 n+Z\operatorname{tr}(A^2)/2.
\]
Indeed at the axis the traceless spatial block has square coefficient \(Z/2\), the time-space vector has coefficient \(-V\) and the scalar coefficient is \(P-Z/3\) on the square of the time entry, by the three defining readings. Use \(w=9/25\) for the squared spatial part of n. The averages of \((n^t A n)^2\) for the three tests are \((1-w)^2-2w(1-w)/3+w^2/3,\ 2w^2/3,\ 4w(1-w)/3\). The averages of \(n^t A^2n\) are \(1-2w/3,2w/3,1-2w/3\), and all three traces of squares are 2. In M the unreflected coefficients are \(1,3,4\). This gives (20) with the original time axis held fixed. It would be incorrect to apply the unfiltered ray conversion (11) of 2730 to a spatially filtered pair.

The raw filter produces \(1584V(u)/625\) for Maxwell even though its unfiltered M vanishes. In fact \(M_\phi>0\) for **every** nonzero law in §1. In units of \(625M_\phi\) the scalar polynomial has positive coefficients \(1117,2104/3,5816/15\) in \(s^2,sq,q^2\), and the tensor has coefficients \(15284/3,-3592/9,11632/45\). The latter has negative discriminant and positive leading coefficient. This explains why counting a positive filtered result alone would be misleading. The exact residual after Maxwell subtraction is \(1117(P-V)+2175(Z-V)\) at u. Adding \(3/529\) times this residual to I at u gives \(7054U/529\). No positive bound on the subtracted result follows.

A second finite filter realizes (8) directly on one label. For the 01 test a spatial shift along 1 equal to the time turns the rotated tensor into a diagonal difference with the Wick minus sign left over. Hence
\[
 J(r)=r^8\{V^r(0)+256 V^{\sqrt2 r}(\sqrt2 r e_1)\}.                \tag{21}
\]
Its transfer multiplier relative to the first heat is
\(1+256 e^{-(\sqrt2-1)rE}\cos(\sqrt2 r p_1)\).
This is an exact signed expression, not a claim of positivity of the multiplier. It is at least \(1/2\) for \(rE\ge \log(512)/(\sqrt2-1)\) or at least 1 for \(r|p_1|\le\pi/(2\sqrt2)\). At \(rE=3,rp_1=\pi/\sqrt2\) it is strictly negative, inside the cone. A bound by the negative part alone loses the cancellation, already on Maxwell. Alternatively the rational shifts in (20) give the test
\[
 K(r)=59\widehat V(r)+625(2r)^8 V_\phi(8r/5).
\]
In units \(r=5n\) it uses only 5, 8 and 6 times n as time or shift. It too is exactly zero on Maxwell. To see the available margin let \(D_Z=\mathcal H_2[16q^2/45+2sq/3]\). Then \(Z-V=(d-8)D_Z-(V_0-Z_0)\) and \(V_0-Z_0\ge4V_0/5\). Substitution gives
\[
 \int_a^b K\,d\log r=E_K(a)-E_K(b)-42(V_0-Z_0)[2a,2b],
 \quad E_K(r)=59V[r]-192\widehat W(2r)+42\widehat D_Z(2r).
\]
Here the endpoint need **not** be positive from this estimate. For example the sixth-power lower bound only supplies \(59\cdot3/8\), while the W cost can reach \(192\cdot2/5\) before paying the last term. A rigorous correction is to add \(153(\widehat V(r)-\widehat V(2r))\) to K. The new endpoint is at least \((212\cdot3/8-192\cdot2/5)\widehat V(2r)>0\). This finite variant therefore suffices for bounded B debt by §4. It does not itself prove that debt.

**PROVED, implementing the sharp cuts.** Use continuous ramps of width \(\epsilon\) about \(1/5,3/5\) forming a nonnegative partition, applying each multiplier identically to the three reflected labels. The error on M is at most the two strips in \(P+3Z+4V\), which go to zero by dominated convergence. Indeed the interior cuts have zero shell weight by radial integration, also for mass atoms. A null atom lies at 1. Cut \(rE\) continuously to a compact interval away from zero, at cost the omitted positive heat weight. Reserve \(e^{-rE/2}\). On the product of \(e^{-rE/4}\in[0,1]\) and a periodic cube in \(r\mathbf p\), extend the remaining weight continuously by a spatial cutoff equal to one on the retained cone, with cube large enough to avoid periodic images there. The extension vanishes outside the energy support. Approximate uniformly by a polynomial in the time variable times a finite trigonometric sum in the spatial variables, by the separating self-adjoint algebra theorem. A uniform error \(\tau\) costs at most \(\tau(P+3Z+4V)(r/2)\), or \(\tau V(r/2)\) for (19). All times in this finite formula are positive. For a fixed physical annulus the integrated costs go to zero by the same bounds. If testing a proposed strict margin, take the total integrated error below that margin for each fixed annulus. There is no claim of an error uniform in arbitrarily large radii for one fixed stencil.

### 7. A two-axis comparison that stays on one transfer

**PROVED.** For the actual Wilson calculation there is a better version of §4. It uses no 01 label and no oscillating translation in the comparison. For **any** fixed \(c\ge1\) set
\[
 Y_c(a,b)= Z[a,b]-P[ca,cb].
\]
The useful trial is \(c=2\), i.e. \(P[R_{j+1}]\le Z[R_j]\). With
\[
 D_{ZP}=\mathcal H_2[8q^2/15+4sq/9],\quad
 B_{PZ}=\mathcal H_0[s^2+8sq/3+8q^2/5],\quad
 E_c(r)=Z[r,cr]+\widehat D_{ZP}(cr)
\]
the exact formula and one-sided estimate are
\[
 \begin{split}
 Y_c(a,b)&=E_c(a)-E_c(b)-B_{PZ}[ca,cb],\\
 E_c(r)&\ge \tfrac15\widehat V_2(cr),\qquad
 B_{PZ}\ge\tfrac65 V_0,\\
 M[ca,cb]&\ge 5Y_c(a,b)-5E_c(a)+\widehat V_2(ca).                 \tag{22}
 \end{split}
\]
Indeed \(D_{ZP}=D_Z-D_P\), and \(Z-P=(d-8)D_{ZP}-B_{PZ}\) by the shell polynomials. The inequalities follow columnwise and from (3), leaving even \(5B_{PZ}-2V_0\ge4V_0\) unused in the last line. For \(c=1\) this proves a particularly direct fact. The **upper** debt of the signed excess \((P-Z)[a,b]\) is bounded exactly when the lower B debt is bounded. The reverse follows from §4 since \(B_{PZ}\le T/9+2V_0\), and the same equivalence holds at \(c=2\). The first sign of B need not hold pointwise in either implication.

With A the best allowance is at once visible:
\[
 I[ca,cb]+3Y_c(a,b)=
 [4\widehat W(ca)+3 Z[a,ca]]-[4\widehat W(cb)+3 Z[b,cb]].         \tag{23}
\]
Thus \(-Y_c\le\eta I[ca,cb]+O(1)\) for \(\eta<1/3\) on unbounded prefixes suffices for the gap inference when A covers the shifted annuli. Use \(c=1,2\) on the fixed grid. The scalar saturates \(1/3\). At \(c=1\) this is algebraically the original slack strategy. At \(c=2\) the proposed **individual** comparison is different. It passes eventually in a gapped phase even if the scalar dominates P. To verify this last assertion, Z and P have the same lower energy edge in the shell model. Both polynomials are strictly positive for \(q>0\) on either column. An interval just above the positive edge gives an exponential lower bound on Z there, and a slightly smaller exponent an upper bound on P. This proves \(2^8P(2r)/Z(r)\to0\), and likewise for V in §4, by choosing the two exponents with ratio less than two. The argument applies to an unselected law with a common positive edge.

### 8. The two marked Wilson experiments

**PROVED, finite periodic law.** Use an isotropic SU(2) Wilson cube of even side L in sites, real fundamental normalized trace and weight \(\exp(-\beta\sum p)\), \(p=1-\operatorname{tr}U_p/2\). This part concerns the specified clover. The stress application needs the separate common matching stated in §21. Take direction 1 as transfer time, write i for one of the three other axes, and use
\[
 X_i=\beta\sum_{b\ne1,i}(p_{1b}-p_{ib})
\]
with the four incident faces averaged in each plane. Thus \(X_i-X_j\) is the spatial difference with the appropriate sign. The one-point means vanish by cube symmetry.

Use D, the product of the spatial half weight, the independent temporal convolutions and the spatial half weight, restricted to slice gauge invariants. This is the transfer of [2730 §4.4 (17)–(18)](drafts/push/2730.md). Integrating temporal links inserts the common slice gauge projection, commuting with all three factors. A temporal face with \(\beta p\) replaces its link convolution by \(-\beta\partial_\beta\) of that convolution, keeping the other factors fixed. On dimension d the eigenvalue is \(2e^{-\beta}\mathrm I_d(\beta)/\beta>0\), by integration of \(\sin t\sin(dt)e^{\beta\cos t}\) against the character normalization and integration by parts. The cosine coefficients \(\mathrm I_d\) are positive by the exponential series. The relative mark is \(\beta+1-\beta\mathrm I_d'/\mathrm I_d\), always used multiplied by the link kernel. The spatial terms at the middle slice give the multiplication \(B_i\), and the signed temporal marks on one step with both half weights give \(D_i\). The incoming step is the adjoint copy. Therefore
\[
                  N_i=D B_i D+D_i D+D D_i .
\]
All cross terms are retained. This also follows directly by separating faces in the two steps meeting the marked site in the Haar integral. D is a positive injective compact operator on this space (positive coefficients and an everywhere positive spatial factor), Hilbert–Schmidt by compactness of the slice and bounded kernels. The marked operators are self-adjoint and Hilbert–Schmidt. Simultaneously diagonalize D and the commuting spatial translations, with eigenvalues \(\lambda_\alpha>0\) and momenta \(p_\alpha\). For each ordered pair \(\alpha,\gamma\) define
\[
 d_k=\lambda_\alpha^{L-k-2}\lambda_\gamma^{k-2},\quad
 x_i=(N_i)_{\alpha\gamma},\quad
 A_x=\tfrac13\sum_i x_i,\quad
 S_x=\tfrac13\sum_i |x_i-A_x|^2,\qquad
 \mathcal Z=\operatorname{Tr}D^L .
\]
Use \(2\le k\le L-2\). Expanding the trace with the two marks and the two unmarked intervals gives these weights divided by \(\mathcal Z\), with a translated square acquiring the cosine of the momentum difference after taking real parts. Absolute convergence follows from the Hilbert–Schmidt norms. Average over the three spatial choices at **the level of the sum**. Averaging \(|x_i|^2\) gives \(|A_x|^2+S_x\). Averaging \(|x_i-x_j|^2\) over different axes gives \(3S_x\), by expanding squares. Thus
\[
 \mathcal Z P_k=\sum d_k(|A_x|^2+S_x),\qquad
 \mathcal Z Z_k=\sum 3d_k S_x.                                   \tag{24}
\]
The scalar under spatial permutations in (24) is a cubic-group projection, not a spin-zero spectral projection.

For the requested **unfiltered** combination put \(t=(\lambda_\gamma/\lambda_\alpha)^n\), \(c_i=\cos(3n(p_\gamma-p_\alpha)_i)\). Exchange 1 and i in the off-axis reading to use time \(4n\). The two sign changes of X cancel. Then
\[
\boxed{\quad
\mathcal Z(95P_{5n}+432Z_{5n}+625 C_{34})
 =\sum d_{4n}\left\{\tfrac13\sum_i(1391t+625c_i)|x_i|^2
                                -1296t|A_x|^2\right\}.\quad}      \tag{25}
\]
This keeps the magnetic weight and has only one subtraction after diagonalizing the three marks. For \(h_i=1391t+625c_i>0\) the exact lower bound at fixed \(A_x\) in braces is
\[
        \left(\frac{3}{\sum_i h_i^{-1}}-1296t\right)|A_x|^2 .
\]
Weighted Schwarz proves it, with equality for \(x_i\) proportional to \(h_i^{-1}\). In particular modes with all \(c_i\ge-95t/625\) are safe. The inequality can fail on the constant triple with all \(c_i=-1,t=1\). This is a test of the algebraic estimate, with no assertion that an eigenpair of this kind carries a Wilson mark. Replacing the three cosines by their absolute worst values loses the comparison.

For (22) with \(c=2\), **no cosine remains**. At a quadrature node k the numerator of the two-axis test after removing the common weight of the first radius is
\[
 \boxed{\quad
 \mathcal Z(Z_k-256P_{2k})=
 \sum d_k\{(3-256t_k) S_x-256t_k|A_x|^2\},
 \qquad t_k=(\lambda_\gamma/\lambda_\alpha)^k.\quad}              \tag{26}
\]
Combine reversed pairs if desired by replacing \(d_k\) by the sum of the two weights and \(t_k\) by the ratio of the sums at \(2k,k\). On \(2k\le L/2\) that ratio is at most one. This follows from the decreasing cosh of the distance to the midpoint as k increases. It must not be replaced by a vacuum ratio at finite L. In (26) the whole spatial variance at ratio below \(3/256\) is favorable. Above it even an omission of the scalar square would leave an adverse term. The desired estimate compares these contributions with their actual weights. There is no modewise positive certificate in the free variables of (26).

### 9. The remaining Wilson correlation is off diagonal

**PROVED, precise tolerance.** Keep time 1 and let i,j,k denote the other three distinct axes. Form the complementary contrasts
\[
 Y_i=\tfrac12(J_{11}+J_{ii}-J_{jj}-J_{kk}),\qquad
 Y_i^{\rm pl}=\beta(p_{1i}-p_{jk}).
\]
Indeed \(X_i=Y_j+Y_k\) and \(Y_i=(X_j+X_k-X_i)/2\), also exactly on the bare stencil. At axial separation let \(A_Y\) be the pair of one such mark and \(B_Y\) the pair of two distinct marks. By permutation of the spatial axes
\[
 P=2(A_Y+B_Y),\quad Z=2(A_Y-B_Y),\quad
 I=4U+12B_Y,\qquad M=2U-4B_Y.                                     \tag{27}
\]
The first two equalities hold on the bare cube as well. For every \(0\le\eta<\delta/6\), A and
\[
                 B_Y[a,b]\le\eta A_Y[a,b]+O(1)                   \tag{28}
\]
along unbounded dyadic prefixes suffice. Indeed \(A_Y=V/2+U/4\), so
\[
 (\delta-6\eta)V[a,b]\le(4+3\eta)(\widehat W(a)-\widehat W(b))+O(1).
\]
VT applies as in §4. Again \(o(\log b)\) additive cost works with Corollary 6. For Maxwell \(B_Y=0\) exactly. For the canonical massless scalar \(B_Y/A_Y=2/3=\delta/6\) at \(\delta=4\). In fact for any homogeneous combination with margin exactly \(\delta\) the ratio equals \(\delta/6\). This comparison tolerates a strictly positive cross term, with a sharp coefficient.

**PROVED, an unconditional bound short of (28).** Directly,
\[
 4(7B_Y-6A_Y)=P-13Z
  =(d-8)\mathcal H_0[4q^2/5+sq/3]
     -\mathcal H_2[76s^2/3+152sq/9+16q^2/15].
\]
The subtracted kernel is at least \(6V_2/5\). Thus \(B_Y[a,b]\le(6/7)A_Y[a,b]+C(a)-(3/70)V_2[a,b]\). This uses the full signed correlation and improves the Schwarz factor 1. It is **insufficient** for a small A margin, with \(6/7\) sharp as a universal leading constant by §3.

**PROVED, both ends integrated.** Here is the action version of (27)–(28). For each b transverse to 1 and i and each of the two incident b-links, let \(S_1,S_i,S_c\) be its two-staple sums for the other axes, c the remaining spectator. Orient to the same link quaternion, put \(S=S_1+S_i+S_c\), and define
\[
 h=-\frac\beta4\frac{g(\beta|S|)}{|S|},\quad
 \ell=|S_1|^2-|S_i|^2,\quad o=S_c\cdot(S_1-S_i).
\]
The quotient at zero is \(\beta/4\). The Haar conditional on this link is proportional to \(e^{\beta u\cdot S}\), so its mean is \(g(\beta|S|) S/|S|\), where g is the logarithmic derivative of the normalized sphere integral of \(e^{tu_1}\). The value at zero follows from the coordinate variance on the unit three-sphere. The constant pieces of the two face sums cancel and the full conditional mark is \(h(\ell+o)\). Sum \(h\ell,ho\) separately over the four links to give \(L_i,O_i\). For each separated term the two integration links meet no common plaquette and neither belongs to the other's staples. Thus conditioning **term by term** gives the exact pair
\[
 \left\langle L_iL'_j+L_iO'_j+O_iL'_j+O_iO'_j\right\rangle
       =\langle X_i X'_j\rangle.                                    \tag{29}
\]
Primes denote the far end. The law in brackets is the original normalized Wilson probability. There is no simultaneous independence assertion within a mark. For example the finite unfiltered numerator divided by \(\mathcal Z\) in (25) is the sum of (29) with coefficients 95, 432, 625 at the stated displacements, using the difference of the two spatially exchanged marks in the 432 term. The individual summands in (29) must not be assigned the two-step operator of the *unsplit* mark, since their supports can be larger.

Let \(l_i=(L_j+L_k-L_i)/2\), \(o_i=(O_j+O_k-O_i)/2\). For two walls perpendicular to 1 at half-period separation, put one mark at height k/2 for even k well inside one arm. Use \(f_i=\mathbb E[l_i\mid\text{walls}]\), \(g_i=\mathbb E[o_i\mid\text{walls}]\). The arms are conditionally independent mirror copies because no plaquette crosses the two open arms. For sufficiently separated supports the unsplit predictor is exactly \(f_i+g_i\) by the same one-link conditioning. All these contrasts are even under time reflection. Consequently the integrand of the Wilson task in (28), averaged over i and different j, is precisely
\[
 \frac16\sum_{i\ne j}\mathbb E[f_i f_j+f_i g_j+g_i f_j+g_i g_j]
       -\frac{\eta}3\sum_i\mathbb E[f_i^2+2 f_i g_i+g_i^2].          \tag{30}
\]
The wall marginal is common to the four terms. This formula can also be evaluated with distinct height choices k and 2k in (26). A bound on the cross term itself after expectation would use a feature absent from arbitrary transfer spectra.

**FAILED, spectator estimate.** The exact geometric decomposition
\[
       \ell+o=\tfrac32\ell+
          \tfrac12\big(|S_c-S_i|^2-|S_c-S_1|^2\big)
\]
retains both bent and planar loops. In particular \(S_1=a e,S_i=0,S_c=b e\) gives \(\ell=a^2,o=ab\) for a fixed unit quaternion e. For \(0<a<1\) take \(b=0,-a,-2a\). These give no payment, exact cancellation and reversal. Each vector of length at most two is a sum of two unit vectors, and the six three-link paths outside a fixed link have independent assignable edges on a sufficiently large cube. Open neighborhoods of the strict examples have positive probability for every finite \(\beta\) by the strictly positive density. This defeats the frozen-staple estimate only. Treating the two mixed terms in (30) by separate absolute values allows \(f_i+g_i\) identical across i and hence factor 1 in (28). Even exchange symmetry and an exactly fixed diagonal norm permit this. I did not bound their joint average on the Wilson measure. I stop that estimate here. A sign of order two additional inverse lattice lengths in the fixed-cube test of [2730 §4.1](drafts/push/2730.md) is not an estimate of (28).

### 10. A B test with an actual ultraviolet start and finite total extra cost

**PROVED under §1 and the short-distance inputs below.** There is a use for the time difference of 2718 §1 that does not discard it in the infrared. Fix any physical length \(h>0\), independently of the testing radius. Write
\[
 \Delta_h^n Y(r)=\sum_{i=0}^n(-1)^i {n\choose i}Y(r+ih).
\]
Use the pair differences **before** the annulus integral, with the old weights. Define
\[
 D_h[R]=(\Delta_h^4 V)[R],\qquad T_h[R]=(\Delta_h^2 T)[R],
 \quad q_h[R]=\sqrt{D_h[R]\,T_h[R]},\qquad
 \boxed{\quad B_h[R]=M[R]+q_h[R].\quad}                            \tag{31}
\]
This is a proposed replacement for B. It uses the momentum and trace labels of the same stress. It introduces no adjustable running coefficient. A different positive constant multiplying the square root would also work. I chose one. It would be wrong to interpret the product of norms as a mixed matrix element.

**Finite cost, independent of A.** In every doubling sequence starting at \(a>0\)
\[
 0\le\sum_{j\ge0}q_h[2^ja]\le
 \sqrt{(\Delta_h^4 V)[a,\infty)\,(\Delta_h^2 T)[a,\infty)}<\infty.  \tag{32}
\]
The heat multipliers are \((1-e^{-hE})^4,(1-e^{-hE})^2\). Use positivity, Cauchy–Schwarz and Tonelli. Above unit energy reserve the heat at \(a/2\) to bound both tails. Below unit energy the annulus sum costs at most \(7!E^{-8}\), and the shell density at most \(2\pi E\,dE\). For V the polynomial costs at most a constant times \(E^4\) and the fourth difference contributes at most \(h^4 E^4\), leaving an integrable \(E\,dE\) even for a null atom. For T the integral is bounded by a constant times \(h^2s^2\int_{\sqrt s}^1 E^{-5}dE\), uniformly bounded for positive s. At zero the trace vanishes. Integrate against the locally finite measures. This is why there are four differences on the V side. Two there would leave a logarithm on a null atom. No flat-space trace sum rule was assumed.

In particular, if \(B_h[R_j]\ge0\) eventually, the **entire negative part** of the actual M on those doublings is summable. This is stronger than a bound on signed prefixes. Under A one may instead lose \(\eta I[R_j]\) in (31) with any \(\eta<1/3\), or the corresponding cumulative loss plus bounded error. Indeed
\[
 (1-3\eta)\delta\sum V[R_j]\le
 10\widehat W(a)+3\sum q_h[R_j]+O(1)
\]
from the telescope, starting sufficiently late. No weight has been moved across a large-volume or continuum limit.

**A genuine common start.** Use [CorrelationHierarchy.lean, TraceTest and Reconstructed](_releases/OpenAI-YM-20261104/lean/YangMills/CorrelationHierarchy.lean#L117), [ShortDistance.lean, MaxwellLimit and FixedFieldLaws](_releases/OpenAI-YM-20261104/lean/YangMills/ShortDistance.lean#L42), and [FieldMeasurements.lean, PhaseBound](_releases/OpenAI-YM-20261104/lean/YangMills/FieldMeasurements.lean#L19) as assumptions of the given refinement. Specifically in the selected vacuum, writing \(u=\log(1/r)\) in construction units,
\[
 u^2\widehat T(r)\to b_*=3\dim\mathfrak g/\pi^4>0,\qquad
 \widehat V(r)\to v_*>0.
\]
For the latter the free-field normalization of [2730 §3.2](drafts/push/2730.md) gives \(v_*=8\dim\mathfrak g/\pi^4\), but only a nonzero finite Maxwell coefficient is needed. The h-shifted terms are bounded as \(r\downarrow0\), so for \(l=\log 2\)
\[
 T_h[R]\sim b_* l/\log^2(1/R),\qquad D_h[R]\to v_*l .
\]
These assertions hold uniformly in the phases and in the unselected pair. Apply PhaseBound with exponent loss \(1/2\) to the fixed grade-four trace centered in the selected phase and to each fixed V label at the unit separation. The phase error in the leading hatted terms is \(O(\sqrt r)\). The constant due to centering in a different phase disappears in the difference, by linearity, the unit law and translation invariance. The fixed positive shifts are uniformly bounded by positivity and the separated values at h, bounded on the compact character space by character continuity. For the centered-in-selected trace the extra square of the phase mean is constant and nonnegative. The same argument applies to the finite angular list for M. These uses of the interface assume the physical phase representation of §1.

In the selected vacuum \(\widehat H\to0\) by \(H^2\le (T/9)\mathcal H_0[q^2]\le TV/12\). Take any fixed doubling grid extended backwards and all complete annuli whose log inverse radii lie within \([L,2L]\). Then
\[
 \sum M[R]=o(1),\qquad \sum q_h[R]\to\sqrt{b_*v_*}\log 2
                  \qquad (L\to\infty).                            \tag{33}
\]
Indeed (4) gives the first assertion since both endpoints tend to \(v_*\) and the trace integral is \(O(1/L)\). The second is the Riemann sum of \(\sqrt{b_*v_*}/u\) with step l. The errors in transferring the M sum are \(O(L e^{-L/2})\) by PhaseBound, so (33) is uniform. There are common arbitrarily short whole doublings with
\[
     B_h[R]/V[R]\ \ge\ \frac{\sqrt{b_*/v_*}}{2\log(1/R)}.         \tag{34}
\]
For example, in the selected phase take the constant \(3/4\) in place of \(1/2\) by summing the proposed upper bounds and using (33). The uniform phase errors at that same R allow the stated constant. This gives a gain of first inverse logarithmic order for the **modified** test. It gives no positive lower bound on M itself, even at short distance. It does not require the unproved perturbative conversion following (16) of 2730. The start need not coincide with any particular good interval for A.

**Controls.** Maxwell gives zero in (31). The canonical massless scalar has \(M[R]/V[R]=-4/3\) at every radius and \(q_h[R]/V[R]\to0\) by (32). A gapped theory passes eventually by exponential concentration at the positive shell edge. For detail, in the heat integral the mass range is bounded away from zero. For every fixed \(z_0>0\), \(z\ge z_0\) costs energy at least \(\mu/\sqrt{1-z_0}>\mu\), where \(\mu\) is the common lower mass in support. Relative to the total \(E^4\) heat weight this range is exponentially small by reserving one fixed positive heat time and using a positive amount of weight just above \(\mu\). At \(z=0\) both M polynomials are strictly positive. The annulus claim follows. A photon plus a gapped theory still fails A. The correction neither removes a photon nor asserts the original sign.

### 11. The two starts can be simultaneous

**PROVED under the same inputs.** For every fixed \(h>0\) and **every** \(\kappa>0\) there are arbitrarily small physical R, common to all phases and the unselected law, such that with \(u=\log(1/(2R))\)
\[
 \frac{I[R]}{V[R]}\ge\frac{b_*}{v_* u^2},\qquad
 \frac{M[R]+\kappa q_h[R]}{V[R]}\ge
        \frac{\kappa}{2u}\sqrt{\frac{b_*}{v_*}}.                  \tag{35}
\]
Here the starting radius is freely chosen before fixing its doubling grid. The proof does not extract simultaneous signs from two unrelated positive averages.

Let \(A=\mathcal H_0[q^2]+\tfrac23\mathcal H_2[q^2]\) be the centered energy density pair. From (1) and (2)
\[
 I=\tfrac23(d-8)^2 A-T/3+28H,\qquad
 M-I=\tfrac83(d-8)A-\tfrac23T-24H .
\]
For instance \((d-8)^2 q^2=15s^2-30sq+4q^2\) on either column. Work in the selected vacuum and put \(f(u)=\widehat A(e^{-u})\), \(g(u)=f(u+l)-f(u)\). The Maxwell limit gives convergence of f. The mixed constant of centering is harmless after multiplication by \(r^8\). From \((d-8)H=T/3-4H\) the hatted H solves \(y'+4y=\widehat T/3\) in u, so \(y\sim b_*/(12u^2)\). This follows by the integrating factor, separating a fixed initial interval and bounding the tail between multiples of \(e^{4u}/u^2\) in the integrand. There is no differentiation of an unknown small remainder. On the moving interval \([u,u+l]\),
\[
 \begin{split}
 I[R]&=\tfrac23g'(u)+(2b_*+o(1))l/u^2,\\
 M[R]&=\tfrac23g'(u)+\tfrac83g(u)-(2b_*/3+o(1))l/u^2 .
 \end{split}                                                       \tag{36}
\]
The improper integral of g converges since \(\int_v^w g=\int_w^{w+l}f-\int_v^{v+l}f\). Also \(g\to0\).

For any \(c,d_0>0\) there are arbitrarily large real u with \(g(u)\ge-c/u\) and \(g'(u)\ge-d_0/u^2\) together. An eventual strict upper bound \(g<-c/u\) contradicts integral convergence. If there are arbitrarily late points below that curve, use first contacts from below with the curve, which exist by the preceding observation. At such points \(g'\ge c/u^2\). Otherwise \(g\ge-c/u\) eventually. A strict derivative bound \(g'<-d_0/u^2\) throughout a tail would then imply \(g(u)\ge d_0/u\) by integration to infinity, again impossible.

Take \(d_0=b_*l\) and \(c=3\kappa\sqrt{b_*v_*}\,l/32\). Equation (36) gives an I coefficient at least \((4/3+o(1))b_*l\) and a coefficient of \(1/u\) for \(M+\kappa q_h\) at least \((3/4+o(1))\kappa\sqrt{b_*v_*}\,l\), by §10. The spare constants absorb the phase errors and the replacement of \(v_*l\) by \(V[R]\), proving (35). The quantifier on \(\kappa\) precedes the choice of R. Setting it to zero in this conclusion would be unjustified.

**GUESS for persistence.** Keep the same physical h, for example one in construction units, as the walls recede. Test
\[
          (4V[R]-P[R]-3Z[R])_+^2\le D_h[R]T_h[R]                  \tag{37}
\]
on late doublings. The right side is the product of the two reflected squares of a second and a first time difference. This is exactly the non-strict relaxed B with multiplier one. If (37) holds, (32) gives a bounded absolute debt for the original comparison without invoking A. The proof of (35) already supplies strict (37) at some common starting doublings for which A also starts. No propagation in R follows from a first success.

### 12. Extract the scalar cost on just one annulus, with X alone

**PROVED.** Neither a trace token nor a velocity cutoff is needed in the final version of (35)–(37). In fact the scalar correction has a definite sign relative to the radial fall of V at **every** radius. From \((d-4)H=T/3\) and (4),
\[
 \boxed{\quad M=(d-8)V-dH,\qquad dH=4H+T/3\ge0.\quad}             \tag{38}
\]
The scalar subtraction is strictly positive for every \(r>0\) if the timelike scalar measure is nonzero, forced here by the stated trace anomaly. A direct shell check uses \((d-8)V_2=M_2\) and \((d-8)V_0-M_0=4sq+3s^2\) in column notation. Thus at fixed radial response, the scalar **does** subtract. The unproved comparison is whether the radial fall more than pays this subtraction.

Define the following unweighted angular integral with **no radial derivative**:
\[
 \boxed{\quad
 S(r)= V(r)-V(2r)-\int_r^{2r}(P+3Z+4V)(t)\,d\log t
     = H(r)-H(2r).\quad}                                           \tag{39}
\]
The equality follows from \(d(V-H)=P+3Z+4V\). It uses just the three original X readings at separations in a factor of two, and exactly kills spin two, even far from homogeneity. Moreover
\[
                 \tfrac{15}{16}H\le S\le H
\]
**in the order of Laplace measures**. At fixed s the density for H is \(2\pi s(E^2-s)_+^{3/2}\) in \(dE\), and for \(H(2r)\) the density is \((2\pi/16)s(E^2-4s)_+^{3/2}\). This proves the order also after every common nonnegative energy weight, including time differences. A null pole is invisible to S. It is still present in V and in the endpoint of (38).

In (31)–(37) replace \(T_h[R]\) throughout by
\[
                  C_h[R]=\tfrac{1024}{85}(\Delta_h^2 S)[R].        \tag{40}
\]
The fourth difference on V is unchanged. The total cost remains finite. For (40) use the measure majorant H. At low energies the price is at most a constant times \(h^2s\int_{\sqrt s}^1 E^{-3}dE\), uniformly bounded, with zero weight at s zero. At high energies use the reserved heat. In the ultraviolet \(u^2\widehat H\to b_*/12\) by §11. Thus the leading coefficient of \(u^2\widehat S\) is \((1-2^{-8})b_*/12\). The prefactor in (40) restores \(b_*\) exactly. The differences of the three angular readings in (39) between phases are uniformly \(O(\sqrt r)\) after rescaling, by PhaseBound on the compact set of rescaled axes and bisectors at radii 1 through 2. The shifted pieces are bounded as before. This proves every use of (40) in §11, simultaneously and on the same law.

**GUESS, angular version.** For one fixed physical h and all sufficiently late doublings try
\[
 \boxed{\quad
     4 V[R]-P[R]-3 Z[R]\ \le      \sqrt{\tfrac{1024}{85}\,(\Delta_h^4 V)[R]\,(\Delta_h^2 S)[R]} .
       \quad}                                                     \tag{41}
\]
This starts strictly on the same short physical annuli as A, by (35). It is a relaxation of B with a **proved summable payment**, even if A fails. There is no ultraviolet-to-infrared inference in this step. Multiplying the right side by any finite positive constant leaves both results intact.

**PROVED, an alternative cost test with no differences.** Identity (38) gives
\[
 M[a,b]=\widehat{(V-H)}(a)-\widehat{(V-H)}(b)-8H[a,b],
 \qquad V/4\le V-H\le V .
\]
Consequently bounded lower M debt is **equivalent** to bounded \(\widehat V\) and finite \(S[a,\infty)\). There is also a sharp sublinear test. If \(\widehat V\) is bounded on the tail, then
\[
 M[a,b]=-\tfrac{2048}{255} S[a,b]+O(1),\qquad
 I[a,b]=\tfrac{2048}{85} S[a,b]+O(1).
\]
Indeed \(S[a,b]=H[a,b]-2^{-8}H[2a,2b]\), and the two mismatched end annuli are bounded. Use \(I=10U-3M\). Thus under A, bounded \(\widehat V\), and the gapless-mixture hypothesis of (5), necessarily
\[
           \liminf_{b=2^na\to\infty} S[a,b]/V[a,b]
                    \ge 85\delta/2048 .
\]
This is a positive, directly angular measurement of how much timelike scalar response a failed gap proof must face. Bounded \(\widehat V\) is a real hypothesis in this last application only.

### 13. One arbitrarily sparse sequence can suffice instead of a tail sign

**PROVED, conditional on A and a bounded normalized V.** Suppose \(K=\sup_{r>0}\widehat V(r)<\infty\) for the mixture, and use the phasewise VT hypotheses of [§3.1 and Corollary 1](record/library/opus56-free-e.md#L132). A then has this alternative to the entire B task:
\[
                   \liminf_{r\to\infty}r^8 S(r)=0
              \quad\Longrightarrow\quad
                   \text{a gap almost surely}.                    \tag{42}
\]
The radii need not be on the grid. In fact either all but a null set of phases are gapped or the scalar angular difference (39) is bounded below in normalized units at **every** sufficiently large radius. No uniform lower gap is concluded. A bound on K is not a consequence of the ultraviolet normalization. The ultraviolet part of the supremum is finite by that normalization.

Here is a proof including the local-in-scale step. If the probability of gapless phases is positive, then there exist \(c_1>0,c_2<\infty\), independent of a and b, such that
\[
                  V[a,b]\ge c_1\log(b/a)-c_2 .                    \tag{43}
\]
For a gapless phase, VT Corollary 1 and \(V=4\langle p_1 p_1\rangle\) with the reflected sign give a strictly positive lower bound at every R on
\[
 v_\chi(R)+256\sum_{j\ge0}2^{-(2l-8)j}v_\chi(2^{-j-1}R),
 \qquad v_\chi(t)=t^8 V_\chi(t).
\]
This uses the splitting in §2 with exponent 8. For each phase some integer \(l>4\) and some positive rational lower bound suffice. For a measurable version use the supremum in the VT condition on rational t, which equals the full supremum by continuity. The dyadic bound holds for every R with the same constant in each gapless phase. Equivalently one can take the countable union of the sets where the displayed dyadic lower bound holds for almost every R, checked by integration of the indicator of failure on compact intervals. Thus one can fix l and a lower bound on a set of positive phase measure. Integrate over phases and \(d\log R\) on \([a,b]\). Each shifted integral costs at most \(V[a,b]+K(j+1)\log 2\). This proves (43) by two convergent geometric sums. The extra step is needed because a lower bound only for prefixes starting at a fixed a would not suffice.

Now choose \(a\in[r,2r)\) on the A grid and \(b=2^n a\), with n a **fixed** sufficiently large integer. By §12 there is a universal constant C such that
\[
 \delta(c_1 n\log2-c_2)\le I[a,b]
   \le C K+\tfrac{2048}{85}S[a,b]
   \le C K+\tfrac{2048}{85}\,2^{8(n+1)}r^8 S(r)/8 .
\]
The first upper bound follows directly from the two bounded endpoint pairs there and the unmatched H annuli. The last uses that S is decreasing. Choose n so the left side exceeds \(CK+1\), proving the asserted uniform floor. This proof needs only existence of such an n. It gives no numerical Wilson threshold.

One may even replace S in (42) by the ordinary phase-centered T. For \(b>r\) integration of \((d-4)H=T/3\) gives
\[
 \widehat H(r)=(r/b)^4\widehat H(b)+
       \tfrac13\int_r^b (r/t)^4\widehat T(t)\,d\log t .
\]
First choose \(b/r\) large, using \(\widehat H\le3K/4\), then use decreasing T to make the second term small on the given sequence. This shows \(\liminf\widehat H=0\) and hence the desired liminf for S. The case of a massless longitudinal pole is already excluded by K here. No application of (42) to Wilson theory is claimed without this additional bound.

### 14. Countercheck with the prescribed leading short-distance coefficients

**PROVED as a two-point construction only.** The ultraviolet starts, even together with A on every later scale, do not prove B from the positive shell data. Let \(N=2\pi\,7!\) in the convention of §1. Choose
\[
 d\rho_2=\frac{v_*}{N(32/63)}\,ds,\qquad
 d\rho_0=\frac{35 b_*}{12N}\,\frac{ds}{\log^2(e+s)}.              \tag{44}
\]
There is no null pole. A constant density has normalized pair \(N\int_0^1\sqrt z f(z)dz\) for kernel \(E^4f(z)\), per unit density. This follows by \(s=E^2(1-z)\), with radial measure \(2\pi E^3\sqrt z\,dE\,dz\). In particular the trace integral uses \(9\int_0^1\sqrt z(1-z)^2 dz=48/35\).

At small r, put \(y=rE\). Then \(u^2/\log^2(e+y^2(1-z)/r^2)\to1/4\) almost everywhere. For \(y^2(1-z)\ge r\) this ratio is bounded by one. The complement in the \(y^7 e^{-y}\sqrt z\) integral costs \(O(r u^2)\) by using \(1_{y^2(1-z)<r}\) and z-length at most \(r/y^2\). This proves \(u^2\widehat T\to b_*\), \(\widehat V\to v_*\), and the leading Maxwell angular ratios. In fact \(u^2\widehat I\to 2b_*\) by (13) evaluated on the homogeneous scalar column, or by the same polynomial integral. At large r the scalar tends in rescaled variables to the positive constant-density law by dominated convergence. In particular \(\widehat V\) stays bounded everywhere.

Here \(I_2=M_2=0\), and the hatted scalar V increases with r since its density is decreasing in s. Thus from any prescribed \(R_0>0\) we have A with a strictly positive fixed margin, by \(I_0\ge2V_0\) and constant \(\widehat V_2\). Yet **M is strictly negative at every radius**. At each fixed E the scalar density as a function of z is increasing. The polynomial \(m_0\) is strictly decreasing on \([0,1]\), with negative mean in \(\sqrt z\,dz\). Weighting by an increasing positive function only lowers that mean, as follows by integrating the product of their opposite-signed differences at two independent points. This proves the sign without a small-error expansion. The infrared ratio tends to \(-12/7\) times the nonzero scalar fraction. The corrected test (41) therefore fails eventually as well, despite (35). The strict starts cannot be continued by shell positivity alone.

A second example separates the strict sign from bounded loss. Keep the constant tensor, take \(d\rho_0=1_{0<s<1}s\,ds\). The scalar contribution to the normalized large-r M is asymptotic to
\[
 r^{-2}\,2\pi\,9!\int_0^1\sqrt z(1-z)m_0(z)\,dz<0.
\]
Indeed the integral equals \(2/3-34/15+34/21-2/9\), and the limit follows by dominated convergence. The scalar V has order \(r^{-2}\) after normalization, so its total infrared log integral is finite. The signed debt test holds by §4, though the late sign fails. This example has no A margin. Neither example is claimed to be a full implementing stress, a Wilson model or a counterexample to the Clay statement.

### 15. Localizing the finite allowance to favorable velocities

**PROVED, conditional in the same sense as the start.** In (31) it suffices to permit payment only from \(1/10<z<1/5\), strictly inside the favorable part of (15). Take one continuous \(0\le f\le1\) supported there and positive on an open subinterval. Apply it in the fixed time frame to both positive readings in the square root, **without filtering M**. Denote the resulting term by \(q_{h,f}\). Then
\[
 \sum_{j\ge0}q_{h,f}[2^ja]\le\sum_{j\ge0}q_h[2^ja]<\infty,\qquad
 \liminf_{R\downarrow0}\log(1/R)\ q_{h,f}[R]/V[R]>0.              \tag{45}
\]
This version uses the trace token. The angular version (40) is unfiltered. In particular the signed middle and the entire unfavorable part are still charged at full size. On this band \(m_i\ge 2v_i/5\) for both columns by substitution (the scalar equality is at \(1/5\)). The allowance can alternatively use the fourth difference of the favorable band M in place of that of V, since on the support their ratio is bounded above and below by positive constants.

For the second assertion of (45) consider the hatted T and V measures. At fixed mass m their contributions have the form \(r^2 F(mr)\,d\rho_i\) by rescaling momentum. For each V column, F is continuous and strictly positive on \([0,1]\), by the polynomial kernel and exponential domination. For T, \(F(y)=y^4 F_*(y)\) with the same property for \(F_*\). Therefore the part \(mr\le1/A\) is at most a constant times \(A^{-2}\widehat V(Ar)\), respectively \(A^{-6}\widehat T(Ar)\), for \(A>1\). The part \(mr\ge B\) costs at most \(2^8e^{-B/2}\) times the hatted reading at \(r/2\). For each fixed dilation the ratio of that hatted reading to the original tends to one at the ultraviolet end. For the trace use phase centering, which changes the hatted result by \(O(r^8)\) uniformly since the one-point function is bounded on the compact phase space. First choose A, B sufficiently large and then r small. At least half of each total lies on \(1/A\le mr\le B\). On that compact interval the fraction retained by f is positive and continuous in mr for each relevant column. Its minimum is strictly positive, and the difference multipliers tend to one uniformly there since \(E\ge1/(Ar)\). This proves (45) by the two short-distance asymptotics. The proof also works with the phasewise representation integrated first.

Consequently the crossing argument in (36) with c sufficiently small gives simultaneous A and a strict compensated B start of order \(1/\log(1/R)\) using only that band for the extra cost. For the phase-uniform statement use the same lower bound on the retained fraction for every phase and transfer only the unfiltered I and M. The actual unmodified M can be negative even in this argument, as (44) shows. Thus this is a localized allowance with controlled total cost, not an assertion of unmodified Maxwell improvement.

### 16. A finite-interval bound on the original scalar subtraction

**PROVED.** There is an explicit two-sided error for reading the scalar loss without a derivative. Put \(v=\widehat V\) and
\[
             F(R)=v(R)-v(2R)-\widehat S(R)-8S[R] .
\]
Then
\[
 F(R)+\tfrac{225}{256}\widehat S(2R)
     \le M[R]\le
 F(R)+\tfrac{17}{16}\widehat S(2R).                                \tag{46}
\]
Indeed \(M[R]-F(R)=255R^8 H(2R)-8\int_R^{2R}t^8H(2t)\,d\log t\).
Since \((d-4)H\ge0\), the subtracted term is between zero and \(30 R^8H(2R)\). Apply \(S\le H\le16 S/15\). If the remaining interval is too wide one may substitute the exact expansion \(H(r)=\sum_{j=0}^{n-1} S(2^jr)+H(2^nr)\) in the endpoint and integral formula of §12. The last term is at most \(2^{-4n}H(r)\), with H itself bounded by \(16S/15\). This gives a certified error at any fixed radius. Inequality (46) recovers Maxwell equality and leaves a positive lower bound eventually with a common gap, since \(\widehat S(2R)\) is exponentially smaller than the signal there. To justify the latter comparison when M changes sign at high velocity use the positive low-velocity coefficient and exponential suppression in §10, on any fixed short subinterval at the near end of the annulus with upper endpoint less than \(2R\).

### 17. Sharp recurring allowance for the scalar channel

**PROVED.** The square root in (41) is not the whole available payment. A multiple of the **undifferenced** scalar S can also be spent at every scale. Write
\[
 L[R]=\frac{1024}{85} S[R],\qquad
 e(R)=\widehat{(V-H)}(R)+\tfrac{8}{255}H[R],\qquad
 Q_h[R]=\sqrt{D_h[R] C_h[R]} .
\]
Here L with brackets is a new normalized reading, distinct from the trace cross term in 2730. Then
\[
 \boxed{\qquad M[R]+\tfrac23 L[R]=e(R)-e(2R),\qquad
                        e(R)\ge\tfrac14\widehat V(R).\qquad}      \tag{47}
\]
For the proof insert \(S[R]=H[R]-H[2R]/256\) in §12. The H integral remaining is \((8/255)(H[R]-H[2R])\). In particular for any fixed \(0\le\alpha<2/3\), any finite \(\kappa\ge0\), the following is sufficient for bounded B debt, **without A**:
\[
         \boxed{\quad 4V[R]-P[R]-3Z[R]\le
                               \alpha L[R]+\kappa Q_h[R].\quad}   \tag{48}
\]
It need only hold on signed prefixes with an additional bounded error. Indeed summing from a to b gives
\[
       e(b)+(2/3-\alpha)L[a,b]\le e(a)+\kappa\sum Q_h+O(1).
\]
Here and below extend L to prefixes by addition. Both terms on the left are nonnegative and (32) with (40) makes the right side bounded. Thus the sum of L is bounded, and substituting it back pays the signed M loss. For individual inequalities with summable additive errors, even the negative parts of M are summable. At \(\alpha=2/3\), \(\kappa=0\), the homogeneous massless scalar gives equality in (48) with linearly divergent M debt. Positive \(\kappa\) even gives strict success there. Hence \(2048/255\) is the sharp upper endpoint of the credit on raw S in this class. This is an implication once the comparison holds. There is no assumption that S is small to begin with.

**PROVED, a scale-invariant alternative conditional on A.** No time difference is needed for this version. There is a sharp tolerance
\[
     \boxed{\quad 4V[R]-P[R]-3Z[R]\le c\sqrt{V[R] L[R]},\qquad
                        c\ge0,\quad c^2<2\delta/9 .\quad}         \tag{49}
\]
One can add the finite \(\kappa Q_h\) term to it. To prove the claim, on each annulus use
\(3c\sqrt{V[R]L[R]}\le (9c^2/4)V[R]+L[R]\).
The identity \(I+3M=10U\) and (47) give
\[
 I[a,b]=2L[a,b]+F(a)-F(b),\qquad F=10\widehat W-3e .
\]
Therefore on the tested prefixes
\[
 (\delta/2-9c^2/4)V[a,b]+5\widehat W(b)+3e(b)/2
                 \le 5\widehat W(a)+3e(a)/2+3\kappa\sum Q_h+O(1).
\]
This follows also by subtracting half of the I identity above from the inequality for \(I+3M\). The endpoint signs require no growth assumption. At equality of the numerical threshold a homogeneous mixture with \(I=\delta V\) has \(L=\delta V/2\), \(M=-\delta V/3\), so it passes. In particular at \(\delta=4\) this is the genuine canonical massless scalar.

One can avoid inserting \(\delta\) into the test by using \(c\sqrt{I[R]L[R]}\) in (49) on the A tail, with \(c^2<2/9\). The same proof then gives a coefficient \(1/2-9c^2/4\) on the sum of I. These tolerances allow the loss to vary with the actual measured scalar contribution. They do not require the scalar sign to be good on each annulus. The nonnegative \(Q_h\) term is useful for starting all these versions with (35).

**PROVED, a variant with relative displacements only.** For \(0<\epsilon<1/4\) let
\[
 B_nY(r)=\sum_{i=0}^n(-1)^i {n\choose i}Y((1-i\epsilon)r),
 \quad c_n=\sum_{i=0}^n(-1)^i {n\choose i}(1-i\epsilon)^{-8},
 \qquad n=2,4 .
\]
These are backward differences with positive heat multipliers. A sufficient right side under A is
\[
 \sqrt{ (B_4V)[R]\, (1024/85)(B_2S)[R]},\qquad c_2c_4<2\delta/9.  \tag{50}
\]
Indeed for either positive Laplace law Y here one has \((B_nY)[a,b]\le c_nY[a,b]+O_{a,\epsilon}(1)\) with no unknown upper endpoint. To see this use the multiplier
\[
 (\epsilon rE)^n\int_{[0,1]^n}e^{-\lambda rE}\,d^nu,
 \qquad \lambda=1-\epsilon\sum u_i .
\]
In the annular integral change variables to \(t=\lambda r\). Integrate by parts n times, reducing \((tE)^n\) to the rising product \(8\cdots(7+n)\) times the original heat integral. Every upper boundary is subtracted and every lower one added, as is seen at each step from \(tE e^{-tE}=-t\partial_t e^{-tE}\). The lower endpoint stays above \((1-n\epsilon)a\). Extending the upper integral to b and absorbing the initial extra interval is valid by positivity. All lower costs are finite by the reserved heat argument. The coefficient is \(\epsilon^n 8\cdots(7+n)\int\lambda^{-8-n}d^nu=c_n\), by repeated finite differences of the inverse eighth power. Apply Young's inequality on each annulus in the form \(3\sqrt{XY}\le (9c_2/4) X+Y/c_2\) for these two readings X and Y, then the proof of (49). The numbers \(c_n\) tend to zero with \(\epsilon\). The same homogeneous controls give the sharp equality obstruction. There is no exchange of a vanishing lattice spacing with a fixed number of sites in this test.

### 18. Under A the tolerance can approach the sharp endpoint

**PROVED.** A uniform margin below the coefficient \(2/3\) in (48) is unnecessary for the gap implication. In fact let \(\epsilon_j\ge0\) with \(\sum_{j\ge j_0}\epsilon_j=\infty\), even on an arbitrarily sparse subsequence, and require only
\[
 \inf_{n>j_0}\sum_{j=j_0}^{n-1}
       \{M[R_j]+(2/3-\epsilon_j)L[R_j]\}>-\infty .                \tag{51}
\]
Under A and the hypotheses of (42), **with no prior bound on normalized V**, this implies a gap almost surely. By (47), (51) is an upper bound on
\[
                 e(R_n)+\sum_{j=j_0}^{n-1}\epsilon_j L[R_j].
\]
Thus \(\widehat V\) is bounded on the grid and hence between grid points by monotonicity of V. Boundedness on earlier radii follows from continuity and the ultraviolet limit. Also \(\liminf_j L[R_j]=0\). Since S is decreasing, \(S[R]\ge(1-2^{-8})\widehat S(2R)/8\). Apply (42). One may include the finite total allowance \(\kappa Q_h\) in (51) without changing the conclusion. For instance the scalar payment can be the full critical value except at the squares of positive integers, with a reduction of \(1/k\) at index \(k^2\). If the sum of the reductions is finite, the canonical scalar passes (51) with A and has no gap. This proves sharpness for this family of cumulative tests. Unlike (48) this variant uses A and VT and need not give a uniform numerical bound on the total negative part of M.

### 19. What A would force in the low-mass scalar spectrum

**PROVED.** There is a spectral characterization of the independent bounded-debt goal. At any fixed positive starting radius it is equivalent to the conjunction
\[
 \boxed{\quad
 \rho_0\{0\}=0,\qquad \int_{(0,1]}\frac{d\rho_0(s)}s<\infty,
               \qquad \rho_2((0,x])=O(x)\quad(x\downarrow0).\quad} \tag{52}
\]
Indeed §4 characterizes the scalar integral and puts the only null atom in column 0. A finite log integral of \(\widehat V_0\) bounds that function on the tail by decreasing \(V_0\). For spin two write \(\widehat V_2(r)=r^2\int F_2(r\sqrt s)d\rho_2(s)\). The positive continuous shell function is bounded below for argument in \([0,1]\) and bounded by \(C e^{-y/2}\) at argument y, by the scaled momentum integral, keeping half the heat. This proves necessity at \(r=x^{-1/2}\). For sufficiency split \(r\sqrt s\) in unit intervals up to a fixed small mass. The resulting series is bounded by a constant times \(\sum_{k\ge0}(k+1)^2e^{-k/2}\). The fixed higher masses are exponentially negligible by reserving a positive heat time. This proves (52). The spin-two bound resembles [run 2456, (2446)](record/ym4d-method-transfer-astra63/transfer.md#L43615), which needs substantial extra hypotheses. I do not import it as an established property of this refinement.

**PROVED, necessary scalar concentration.** Retain only that last spin-two upper bound, A, the hypotheses of §2, and a positive probability of gapless phases. Then for some \(c>0\), at all sufficiently large r and all sufficiently small positive x, respectively,
\[
         \boxed{\qquad
          \widehat V_0(r)\ge c,\qquad
          \rho_0([0,x])\ge c\,x/\log^2(1/x).\qquad}                \tag{53}
\]
No bound on normalized scalar V is assumed. By the proof of (52) and the ultraviolet bound, \(\sup\widehat V_2=K_2<\infty\). Apply the argument for (43) to the curl inequality of §2 with this bound, changing the exponent 8 in the weights to 10. It gives \(V_2[a,b]\ge c_1\log(b/a)-c_2\) uniformly in \(a,b\). Now take \(a\in[r,2r)\) on the grid and \(b=2^n a\). From (3), (13),
\[
 \delta(c_1 n\log 2-c_2)
 \le I[a,b]\le 2K_2+\tfrac{36}{7}V_0[a,b]+\tfrac74\widehat V_0(a).
\]
The last two terms are at most a constant depending on n times \(\widehat V_0(r)\) by monotonicity of \(V_0\). Take n fixed so the left side exceeds \(2K_2+1\). This proves the first assertion.

For the second, use the same shell estimates as for \(F_2\) on \(F_0\) and take \(r=6\log(1/x)/\sqrt x\). The contribution of \(x<s\le1\) is at most \(C r^2 x^3\rho_0((0,1])=o(1)\), and the higher masses cost \(o(1)\) as before. The remainder is bounded above by \(C r^2\rho_0([0,x])\). This proves (53). In particular, just one sequence with mass \(o(x/\log^2(1/x))\) suffices for the gap inference under the other hypotheses. If the scalar also obeys a linear upper bound, the same unit-interval estimate as in (52) makes the contribution of \(r\sqrt s>B\) uniformly small for B large, and that of \(r\sqrt s<\epsilon\) small for \(\epsilon\) small. Taking \(r=B/\sqrt x\) yields \(\rho_0([c'x,x])\ge c''x\) for some fixed \(0<c'<1,c''>0\).

**PROVED, sharpness at the level of positive spectra.** The squared logarithm in (53) cannot in general be removed with only the spin-two upper bound. Take constant tensor density and put \(t_n=4^n\), \(s_n=e^{-t_n}\), with scalar atom of weight \(w_n=s_{n-1}/t_{n-1}^2\) at \(s_n\) for \(n\ge1\). One may add the part of (44) above mass squared one for the ultraviolet trace coefficient. There is no null atom. On
\[
 [r_n,r_{n+1}],\qquad r_n=t_{n-1}e^{t_{n-1}/2}/4,
\]
the nth atom alone keeps \(\widehat V_0\) above a positive constant for large n. Up to \(r=e^{t_n/2}\) use \(r^2w_n\ge1/16\) and the compact lower bound on \(F_0\). Beyond this use \(F_0(y)\ge c e^{-2y}\) for \(y\ge1\), by restricting the scaled momentum norm to \([1,2]\) in the shell integral. Then \(y\le t_n/4\) and \(r^2w_n e^{-2y}\ge e^{t_n/2-t_{n-1}}/t_{n-1}^2\). Therefore A holds eventually since \(I_0\ge2V_0\) and \(I_2=0\). Yet at \(x_n=s_n/2\) the scalar mass below \(x_n\) is at most \(2s_n/t_n^2\) for large n, by the geometric bound on the remaining weights. This example proves sharpness of the spectral estimate with the uniform spin-two log lower bound as input. It makes no assertion of realizability as a local implementing stress.

### 20. One test to carry forward, without A

**PROVED under the inputs of §§1,10 and VT.** A more direct question for the mass gap is whether the following **single ratio of angular measurements** keeps any of its initial margin:
\[
 \boxed{\quad
 \mathcal R_h(R)=\frac{P[R]+Z[R]+Q_h[R]}{V[R]},\qquad
 Q_h[R]=\sqrt{\tfrac{1024}{85}(\Delta_h^4 V)[R]\,(\Delta_h^2 S)[R]} .
 \quad}                                                          \tag{54}
\]
Use (39) for S, and any one fixed positive physical h. All terms use X alone. No prior infrared amplitude or strong scale occurs.

1. By (35) with \(\kappa=10/3\), (40) and \(10U=I+3M\), on common arbitrarily short physical doublings
\[
 \mathcal R_h(R)\ge 2+\frac{1}{2u}\sqrt{b_*/v_*},
                      \qquad u=\log(1/(2R)).
\]
Thus the guaranteed margin is of first inverse logarithmic order. It includes an allowance. No such first-order claim is made for uncorrected U or M.
2. If \(\mathcal R_h(R_j)\ge 2+\delta'\) with any fixed \(\delta'>0\) on a late doubling tail, then
\[
       \delta' V[a,b]\le\widehat W(a)-\widehat W(b)+\sum Q_h[R_j]
                            \le \widehat W(a)+\sum_{j\ge j_0}Q_h[R_j]<\infty .
\]
Hence VT gives a gap almost surely under its hypotheses, by Tonelli and decreasing V in each phase. This uses no A. The same proof allows bounded accumulated loss. Conversely a common positive stress edge makes the ratio diverge by the same cone concentration as in §10, since P has nonzero coefficients at rest and V vanishes there. This converse for the mixture requires a common edge.
3. Maxwell gives the ratio 2 exactly. An unimproved massless scalar has \(P+Z=2V\), with the additional normalized term tending to zero. In (44) the normalized additional term vanishes by (32) and the remaining ratio tends to 2. There is no general continuation principle from the ultraviolet start alone.

**PROVED, exact contact test.** Take a putative contact \(\mathcal R_h(R)=\lambda>2\) approached from above. In this paragraph write \(D=D_h[R]\), \(C=C_h[R]\), \(s=\sqrt{C/D}\). Both D and C are positive by the nonzero spectral weights. For an integrated reading \(X\), write \(X_\pm\) for the same annular integral after shifting the base argument r to \((1\pm t)r\), retaining the original \(r^8\) and keeping h fixed inside the differences. A sufficient inequality excluding this contact is
\[
       P_-+Z_-+\tfrac12(sD_-+C_-/s)+\lambda V_+
                                      <2\lambda V[R]
                         \quad\text{for some }0<t<1/2.           \tag{55}
\]
Indeed D and C come from positive Laplace measures by §§10,12. At the base point the tangent of the square root product agrees in value and derivative with the displayed fixed linear combination. For each positive reading the integrated \(-r\partial_r\) derivative at fixed h is at most the backward increase divided by t, and at least the forward decrease divided by t, by the exponential inequalities. The common homogeneity term 8 cancels in the quotient derivative. Thus (55) makes the log-radius derivative of the ratio positive. A first contact from above must have nonpositive derivative. Conversely strict positivity of the derivative gives (55) for sufficiently small t. This treats neither tangencies nor dips before a possible eventual tail. The square root at the shifted radius should not be substituted for its tangent in (55) without an error estimate.

**FAILED as a proof of persistence.** The finite Wilson predictors are positive squares separately. That gives the tangent bound used in (55) but no favorable inequality between the rates of loss. At a contact the energy mean of V must exceed that of the positive tangent combination. A channel-independent contraction allows equality. The proof for the auxiliary correction spends its entire large-distance integral at most once. It does not generate a monotonicity law for the remaining difference.

### 21. Ordered limits and one remaining action estimate

**CITED as inputs, not a reconstruction audit.** In the supplied [November Lean directory](_releases/OpenAI-YM-20261104/lean/YangMills/) use [WilsonLattice.lean, wilsonLaw and finiteMoment](_releases/OpenAI-YM-20261104/lean/YangMills/WilsonLattice.lean#L29), [LatticeFields.lean, WilsonData and AdjointOn](_releases/OpenAI-YM-20261104/lean/YangMills/LatticeFields.lean#L52), [FiniteVolume.lean, FixedPointReturns.fixedPeriod](_releases/OpenAI-YM-20261104/lean/YangMills/FiniteVolume.lean#L32), [Existence.lean, Construction.Realizes and ContinuumLimit.pointwise](_releases/OpenAI-YM-20261104/lean/YangMills/Existence.lean#L19) and the representation, mixture and short-distance clauses in §10. The gauge group for the finite experiments is SU(2) in the defining representation. Keep the prescribed family of couplings and **one** refinement. No derivative with respect to its running coupling is taken.

**PROVED under those inputs and §1, implementation.** Use a grade-four token projecting to X. At each fixed physical node use the three original integer rays of 2730, with n rounding the desired radius divided by five meshes. In the ordered limit define \(V=(49P-625C_{34})/576\) by rotation. The finite expressions may use this same linear combination before the limit without assuming continuous rotations there. This implements (39), (40), (48) and (54) with X alone. On the reflected version choose the corresponding tokens and their lattice OS adjoints. Put the two walls at separation half the period and choose heights near half the relevant separations. The pair of a predicted field with its reflected conjugate equals its squared norm by conditioning. If using time differences in §10, take the binomial combination of heights with steps h at the two ends. A cross pair with shifts i and j then has separation \(r+(i+j)h\). The sums of coefficients give exactly the indicated second and fourth differences. A time difference annihilates constant phase means before mixing. Direct angular V in §12 requires differences on the **functions of radius** after forming each indicated angular pair. For (20) the time direction stays fixed while translating. All finite lattice pair means are taken with one normalized Wilson weight.

For each finite prefix, fixed h and fixed nested quadrature, there are finitely many separated nodes. First take the mesh limit at each sufficiently large fixed physical period by fixedPeriod, then take the period to infinity along the chosen refinement by pointwise convergence. Spatial and temporal rounding, including the even-height choice, tends to zero in physical units. Only then remove filter and quadrature errors for that fixed list of annuli. For (39) the inner integration uses a compact factor-two interval and the outer integration likewise. Continuity on the resulting compact separated sets suffices. Products and square roots in inequalities are taken after the linear readings. For a finite estimator with inferred signs one may take the positive parts of the two radicands separately before multiplying, since that continuous operation has the right limit. The radicands' limiting positivity does not prove positivity of the inferred finite signs. No integration of unbounded lattice errors over an infinite tail is used. To pass to unbounded prefixes a uniform debt in the ordered physical statements is required, or a summable bound such as (32). The spectral bin limits in §6 use this same order.

The clover versions (25)–(30) would additionally require convergence of the indicated separated marks with one common nonzero normalization per insertion. Homogeneous comparisons cancel its square, including the product of norms in (41). No such identification of the physical stress with a chosen clover follows just from the token interface. For (30) one needs matching of the total marks only, never of the length and spectator terms independently.

**FAILED, last attempt on the corrected inequality.** In the trace-label variant (37) let \(a_i(r)\) denote the three reflected conditional means on the same walls and \(a_\Theta(r)\) the trace mean. In a direct sum over quadrature nodes, including square roots of weights, the left side before taking its positive part is
\[
          4\|a_3\|^2-\|a_1\|^2-3\|a_2\|^2
\]
if \(a_3\) denotes the undoubled 01 mark. The unsquared cost on the right is \(2\|a_3(r)-2a_3(r+2h)+a_3(r+4h)\|\,\|a_\Theta(r)-a_\Theta(r+2h)\|\), where r indexes the full separation, so the indicated shifts change the single-arm height by h at a time. The two difference vectors are odd and even respectively under flipping spatial axis 1. In the symmetric continuum their inner product vanishes at zero spatial shift. Thus Schwarz on this literal pairing has no signed cross term that pays the deficit. Replacing the two norms by their old undifferenced values would destroy (32). The alternative direct calculation (30) retains both mixed terms and all spatial weights, but likewise provides no upper bound of the required size. These are failures of the estimates tried. The counterexample (44) cannot decide a verified inequality on the actual Wilson conditional distribution.

The first missing input for the original B is a bound on the marked Wilson average, for instance strict positivity of (25) after physical integration and normalization for the actual X. For the more economical gap route one could instead prove (54) stays above \(2+\delta'\) on a late tail, or, with A, prove (51). I have no estimate on the joint magnetic and temporal matrix elements that does this. Replacing this estimate by another decomposition of the positive shell kernels would still permit (44).

### 22. Evidence and scope of the negative checks

**CITED, files.** [Source fingerprints](work/sources.sha256) identify the local inputs. The named record results are used only with their specified hypotheses. [ScalarAngle.lean](work/ScalarAngle.lean) is a Mathlib draft for finite identities, inequalities and a finite sum. **It was not run.** The continuum proof, the representation, the VT and charge hypotheses, the actual Wilson estimates and the construction have no new kernel check here.

**PROVED on paper is the standard used above.** For bookkeeping [polynomial_check.py](work/polynomial_check.py) contracts the projectors by a separate angular quadrature. Equal weight on each coordinate axis within a total mass \(2/5\) and equal squared components within the remaining \(3/5\) reproduce the second and fourth moments. Three evaluations determine a homogeneous quadratic in s and q. A direct matrix rotation also checks (20). The [first attempt](work/initial.log) caught a floating zero from dividing an integer in the spin-two projection. Its output is discarded. The [corrected run](work/polynomial_check.log) uses rational coordinates throughout, with no simulation or BLAS. It reported peak RSS of 16,793,600 bytes on this platform. These are limited algebra checks. No independent referee or kernel result is claimed.

## No-Go Discipline Gate

**ARGUED, scope only.** This is a partial attack with counterexamples to particular implications. It makes no claim that a Wilson proof is impossible. The local physics-loop and no-go-discipline skills informed the checks. The repository-specific workflow and freshness documents are absent from this job snapshot. The owner's local-only rule excludes their PR and registry workflow. No workflow certification is claimed.

* **N1.** The implication actually tested is from the positive shell formulas, the leading ultraviolet stress and trace coefficients, and eventual A to B or its bounded-debt version. The spectrum (44) violates both conclusions. Attempted fixed-time filtering (20), transfer comparison (25)–(26), and conditioning (29)–(30) also leave the signed Wilson average open. The spectral example has no Wilson law.
* **N2.** No independence claim concerning the physical gaps in the proof. A common spectral gap implies the late signs. The angular criteria give at most almost-sure gaps in the mixture under the extra hypotheses. In the two-point class (44) separates A from B. The photon plus massive control separates strict B from A. Bare matching is an obligation only for the bare implementation.
* **N3.** Representation and convergence are explicit inputs in §§1,10,21. The point-corner and charge assumptions for the detector are in §2. The canonical scalar is a control. Neither it nor a choice of a stress improvement is a construction input. The extra boundedness in §§13,19 is identified where used.
* **N4.** The time-difference example of 2718 §1 concerns the ordinary trace moment, exactly the moment priced in §4. The stencil reversal of 2730 §4.1 concerns fixed-box signs only. The failure of persistence in §14 is established here by (44), without transferring either prior negative result to Wilson theory.
* **N5.** There are separate checks on the sign of a shell polynomial, a filtered angular average, free transfer matrix elements, a conditioned pair of staples and a phase-integrated spectrum. A counterexample at any one of these levels need not be an example averaged over all links. No transfer-only model is used to rule out that average.
* **N6.** The change of question retires the strict B requirement for a gap proof. Equations (47)–(51) give cheaper sufficient comparisons and (54) uses a single test. This removes a requirement of the proposed proof, without asserting that a new physical principle is necessary.
* **N7.** A Wilson-specific proof could exploit correlation of the three entries in (25) with the same spatial half weights and the measured staple responses in (30). In particular, proving (28) after the actual joint average with \(\eta<\delta/6\) would suffice. Neither the arbitrary matrix-element example nor the frozen staples confront that mechanism.
* **N8.** The relevant prior checks are 2718 §§1,11 and 2730 §§3.3,4.1,4.3–4.4. The loss from the time difference is used constructively in (31)–(32). The single-angle threshold left as a conjecture in one-sign §3 is treated in §3 above. The earlier full spin-two bound mentioned in §19 has separate hypotheses. No local negative-claim ledger was available.

**Decision.** Stop the requested comparison here. New decompositions of the same two positive measures will still allow (44). The clover calculation has reached the signed, normalized joint Wilson expectation and no estimate of it survived. An actual estimate using the joint law, or new information on the low-mass scalar weights, would justify reopening. No repository, record, remote branch or external service was changed.

RESULT: PROVED on paper under the specified stress and ultraviolet inputs the angular scalar identity (39), the sharp bounded-loss allowance (47)–(48), and simultaneous short-distance starts for A and compensated B, with a single-test gap implication (54) conditional on VT. FAILED to prove or refute eventual strict B for pure Wilson SU(2), or a Yang–Mills mass gap. The first unproved step on the proposed route is a persistent positive margin above 2 in (54) for the actual unselected Wilson stress. The finite Lean draft was not run.
