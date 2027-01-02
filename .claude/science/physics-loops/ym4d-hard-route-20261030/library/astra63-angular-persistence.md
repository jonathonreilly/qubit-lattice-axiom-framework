# Can the stress response return?

**Expert prompt · David Brydges (imagined, not a quotation)**

> Start with the exact signed transfer-matrix identity. Find what the Wilson interaction adds to reflection positivity, and test that contribution against a spectrum that actually returns through the proposed level. Separate contraction bounds lose the sign. The proposed finite shift can fail even when the eventual margin holds. Derive the sharp local test, keep the common spatial weight, and identify the first estimate that must survive removal of the cutoff.

## Current summary

**ARGUED · Question.** Keep the Jaffe–Witten target. There is no evident defect in asking for the gap above the vacuum together with existence and nontriviality. A uniform gap for the mixture and a statement about almost every component are different conclusions. The first-return requirement is too strong for A. Even a positive mass edge and the specified short-distance anomaly allow a first dip in the shell model of §9. I would ask how much of the momentum density a pair of walls can still predict after a further quarter of the original distance. This tests late doublings directly. A alone still permits a massless scalar.

**PROVED on paper · Best new sufficient test, (54)–(57).** Predict all three momentum-density components on the same walls. At height \(5r/8\) remove the best spatial gradient. If the residual norm is at most **one fifth** of the full norm at height \(r/2\), in the weighted direct sum on each late doubling, A follows with \(\delta=1/8\). The minimum is finite lattice least squares. Its passage to the ordered limits is proved in §10.2. It fails at short physical distances even on the intended refinement. This test needs a later onset. For bare SU(2) clovers §11 proves strict finite loss with the spatial action intact, then shows that strict loss can coexist with failure of the one-fifth test and a downward crossing in the same fixed cube.

**PROVED on paper · What a bad annulus needs.** If \((7P+Z)[R]/V[R]\le 8+1/16\), **more than half** of \(V[R]\) comes from spin-two masses in \((1/(2R),9/R)\), under the positive shell hypothesis. Equations (39)–(42) test this with odd marks alone. The scaled spatial curl ratio \(k_R\) of (49)–(53) must lie strictly between \(9/10\) and \(21/4\). Once A holds with margin \(\delta\), a lower bound \(k_R\ge3-7\delta/12+\eta\) with fixed \(\eta>0\) on the same doublings gives a gap under VT in a tested phase, or almost everywhere for the mixture.

**PROVED on paper · Contact.** Equations (20)–(24) do the signed bridge calculation and bound the finite shift cost. One lattice step with both spatial weights suffices for the coefficient without a convergence rate, (25)–(28). By (36) the sign needs an upper bound on one squared odd difference plus a positive trace cost. Section 7 rules out a particular way of proving it for the implementing stress. Even keeping the subtraction inside the Wilson average, using Jensen with at most four fifths of the propagation distance left gives too large a price. In a fixed weak Wilson cube a bare reflected clover actually crosses down through levels above 8, (30)–(31), conditional on the cited fixed-box input. Section 9 gives continuum shell counterexamples with the short-distance anomaly, with and without eventual recovery. Neither is a harmful contact proved for the physical Yang–Mills law.

**PROVED on paper · Gap boundary.** For the separate one-sign proposal, (45) proves the conjectured strict threshold \(P/V>13/7\) with a fixed margin under ordinary VT. Even **equality** in the eventual weak inequality suffices with the additional curl theorem (AT.3). The statements also hold on late doubling integrals. The threshold theorems and the analytic construction are inputs here. No general equivalence between an almost-sure gap and the signs on a mixture is claimed.

**FAILED · Physical persistence.** The actual Wilson law has not been shown to suppress the indicated mass window, to satisfy the contact bound or to have the late margin. B and the mass gap remain open. No purchase, account or external action is needed.

**Checkpoint.** [Source revisions](work/sources.sha256). Stop this attack after the common-weight trial in §11.3. A new estimate would have to control the relative size of the transported transverse norm at physical distance. The [Lean draft](work/Response.lean) is unrun. See §12 for the exact checks and their limits.

## 1. One bridge, all signs kept

**CITED · Scope of inputs.** All references to the November interface are to the supplied [source directory](_releases/OpenAI-YM-20261104/lean/YangMills/). Take Construction.Realizes and ContinuumLimit in Existence.lean as inputs on one refinement for fundamental SU(2). Use the coefficients of this family, including WilsonTrajectory.periodFour and bare in CutoffTrajectory.lean. The positive finite law is wilsonLaw in WilsonLattice.lean. Use WilsonRegularity, Reconstructed.represents and mixture in CorrelationHierarchy.lean, WilsonData.translate and reflection and AdjointOn in LatticeFields.lean, TableLaws, wickAxis, PhaseSource.stressAdjoint and commonAdjoint in VacuumReconstruction.lean, and StressWardLaws in StressTensor.lean. Point limits use FixedPointReturns.fixedPeriod in FiniteVolume.lean, then ContinuumLimit.pointwise. These are assumptions here. I have not reconstructed the theory. I take the common starting annulus as given by [2730 §3.2](drafts/push/2730.md) conditional on its inputs. My comparison does not need the threshold theorem.

**PROVED under these inputs.** Write the time axis as 0. Choose three fixed tokens lifting respectively
\[
 F^1=J_{00}-J_{11},\quad F^2=J_{11}-J_{22},\quad F^3=2J_{01}.
\]
Here and below \(F\) also denotes a lifted insertion when the law is finite. The label involution has signs \(+,+,-\) on these Euclidean entries since \(iJ_{01}\) is Hermitian in Minkowski conventions. This sign is already in the reflected token. Do not put a further minus sign in a norm. Rotation of the separated pair of \(X=J_{11}-J_{22}\) onto the time axis gives the three reflected pairs \(P,Z,V\) of the brief, including the minus for the bisector. Each one-point function is zero in each continuum phase by orthogonal covariance. No centering or continuum conditioning on a character is needed at finite cutoff. If separately subtracting a finite mean, it cancels in every loss below.

Let the mesh be \(\epsilon\), the period in steps \(2H\). For \(D=(x,y)=(X_0,X_H)\), the two complete spatial walls, put
\[
 p^i_n(D)=\mathbf E(F^i_n\mid D),\qquad C_i(2n\epsilon)=\mathbf E|p^i_n|^2 .
\]
An integer subscript on a token is its height in steps. Choose a common half-width \(b\ge1\) containing every stencil, with slack. All marked slabs lie inside the same arm. Every plaquette after pinning the walls belongs to one side or lies in a wall. The arms are independent mirrors, so \(C_i\) is the reflected pair by conditional multiplication, also for complex insertions. This is the mechanism of [2710 (4)–(6)](drafts/push/2710.md#L193), without taking a difference on the token. In particular the norm pairs separated marks even when the two positions compared within the arm are very close.

**PROVED · The finite signed expression.** Use a fixed positive quadrature with nodes \(r_\ell\) and weights \(w_\ell\) including \(r_\ell^8\) in the log integral on \([R,2R]\). Round \(r_\ell/(2\epsilon)\) and the two shifted heights to \(n,n_-,n_+\) at each node. Let \(V_Q=\sum w_\ell C_3(2n\epsilon)\). Set
\[
 L_i(u,v)=\mathbf E\,\mathrm{Re}\{(\bar p^i_u+\bar p^i_v)(p^i_u-p^i_v)\},\qquad
 S_Q=\sum_\ell w_\ell\{\lambda L_3(n,n_+)-7L_1(n_-,n)-L_2(n_-,n)\}.       \tag{20}
\]
No contact equality at cutoff has been used. This order avoids dividing a possible mismatch in \(Y-\lambda V\) by a small shift. The common normalization is \(\lambda V_Q\) when positive.

Write \(K\) for the tensor product of the normalized-Haar temporal convolutions with kernel \(e^{-\beta(1-\operatorname{tr}(uv^{-1})/2)}\), including the slice gauge projection, and
\[
 B(x)=e^{-\beta S_{\rm sp}(x)/2},\quad T=BKB,\quad T_j=T^j,\quad
 {\cal Z}=\operatorname{Tr}T^{2H}.
\]
Here \(S_{\rm sp}\) is the sum of all spatial Wilson plaquette costs on one slice without \(\beta\). Integration of time links is the independent vertex gauge average on the next slice, commuting with the product of central convolutions. Thus the slice formula follows by splitting the spatial action evenly. In particular \(T_j(x,y)>0\) for \(j>0\). Let \(N_i=B H_i B\) be the integral on the \(2b\)-step slab with \(F^i\) at its center, all interior action factors included and the two outer half weights factored off in \(H_i\). This definition uses the whole Wilson insertion even for a token depending on several time links. Then
\[
 A_{i,n}=T_{n-b}N_i T_{H-n-b},\quad
 p^i_n(x,y)=A_{i,n}(x,y)/T_H(x,y),\quad
 d\Pr_D=T_H(x,y)^2\,dx\,dy/{\cal Z}.                              \tag{21}
\]
The measures \(dx,dy\) are product Haar.

For either pair \(u,v\) in (20) take an intermediate integer \(k\) between the slabs, for example the rounded midpoint. This is possible eventually for fixed physical \(h>0\). At a shared draw \(z=X_k\) set
\[
 \begin{split}
 d\nu_D(z)&=T_k(x,z)T_{H-k}(z,y)\,dz/T_H(x,y),\\
 m_u(z)&=(T_{u-b}N_iT_{k-u-b})(x,z)/T_k(x,z),\\
 m_v(z)&=(T_{v-k-b}N_iT_{H-v-b})(z,y)/T_{H-k}(z,y).
 \end{split}
\]
Use the same cut for both backward labels. Forward and backward cuts in the same arm may be sampled jointly, by multiplying the three consecutive kernels and dividing by \(T_H\). Only their respective marginals enter the expectation. Define
\[
 Q(a,b)=\mathrm{Re}((\bar a+\bar b)(a-b)),\qquad
 D_i(u,v)=\int Q(m_u,m_v)d\nu_D
 -\tfrac12\iint Q(m_u(z)-m_u(z'),m_v(z)-m_v(z'))d\nu_D(z)d\nu_D(z').
                                                                    \tag{22}
\]
The subtracted integral with its factor is exactly \(\operatorname{Var}_{\nu_D}m_u-\operatorname{Var}_{\nu_D}m_v\), with its sign. Independence of the two draws given \(D\) and convolution give \(D_i=Q(p^i_u,p^i_v)\). Hence (20) is the expectation of the same signed sum with \(D_i\) in place of \(L_i\). This integrates the intervening slice in (13) of 2730. In particular no individual variance needs a continuum limit. Multiplying back by \(T_H^2\) eliminates both denominators exactly and leaves
\[
 L_i(u,v)={1\over{\cal Z}}\mathrm{Re}\langle A_{i,u}+A_{i,v},\,
                                            A_{i,u}-A_{i,v}\rangle_{\rm HS}.
                                                                    \tag{23}
\]
This also holds for overlapping translates within the arm by (21), with no attempt to put a cut between them.

**PROVED · First coefficient and finite cost.** In the ordered limits at fixed \(R,h\), including quadrature last, put \(Y=7P+Z\), \(a=Y[R]/V[R]\) with \(B_0[R]=\int_R^{2R}r^8B_0(r)\,d\log r\) for any reading \(B_0\). The numerator tends to \(S=\lambda(V[R]-V_+[R])-(Y_-[R]-Y[R])\), where the argument alone is shifted by \(1\pm h\). At contact \(a=\lambda\) the required sign is \(S>0\). Assume positive Laplace measures \(\mu_J\) for \(J=Y,V\), finite after any positive heat time, and \(V>0\). Use probability averages \(\langle\cdot\rangle_J\) with weight \(r^8e^{-rE}\,d\log r\,d\mu_J(E)/J[R]\), \(x=rE\). Then exactly
\[
 \begin{split}
 {S\over\lambda V[R]}&= h\,c-h^2 D_h,\qquad
 c=\langle x\rangle_V-\langle x\rangle_Y
 = {\big[r^8(Y(r)-\lambda V(r))\big]_{r=R}^{2R}\over\lambda V[R]}
 = {1\over\lambda}{d a\over d\log R},\\
 D_h&=\int_0^1(1-t)\{\langle x^2e^{-thx}\rangle_V+
                          \langle x^2e^{thx}\rangle_Y\}\,dt,\\
 0\le D_h&\le\tfrac12\{\langle x^2\rangle_V+
                              \langle x^2e^{x/2}\rangle_Y\}\quad(0<h<1/2).
 \end{split}                                                       \tag{24}
\]
Indeed the exact differences are \(1-e^{-hx}\) and \(e^{hx}-1\). Taylor's formula with integral remainder gives the first two lines, with the upper bound finite by reserving a quarter of the heat. Integration of the log derivative in \(r\) cancels both weight derivatives at contact. Thus for a strict pass one needs and suffices to have \(c>0\). For Maxwell both means equal 8 and the exact answer is \(2-(1-h)^{-8}-(1+h)^{-8}<0\). A first contact from above has \(c\le0\). Here a prospective proof would have to show \(c>0\) from some other property satisfied at *every candidate*, producing a contradiction.


## 2. One time step really does give the physical coefficient

**PROVED · No rate of convergence of the insertions is needed.** One can compute (24) by (23) with a single step in height even though the labels may depend on the cutoff. At each quadrature node form
\[
 {\cal C}_{\epsilon,Q}=
 {1\over\lambda V_Q}\sum_\ell w_\ell\,{r_\ell\over 2\epsilon}
 \{\lambda L_3(n,n+1)-7L_1(n-1,n)-L_2(n-1,n)\}.                   \tag{25}
\]
In the mesh, volume, quadrature order this tends to \(c\) at contact. The meaning can also be iterated upper and lower limits. For (25) it is enough that they agree in the end. The node shifts here have different fractional sizes. This is a coefficient formula, not a common finite \(h\) in (12).

To prove it, the single-link eigenvalues of the temporal convolution on dimension \(d\) are
\[
 c_d={2e^{-\beta}\over\pi d}\int_0^\pi e^{\beta\cos t}\sin t\sin(dt)\,dt
     ={2e^{-\beta}\over\beta}{\rm I}_d(\beta)>0.
\]
The first equality uses the SU(2) character divided by \(d\) and the Haar class density \(2\sin^2t/\pi\). Integrate by parts and take the \(d\)-th Fourier coefficient of \(e^{\beta(z+z^{-1})/2}\) for the second equality and positivity. Thus \(T\) is positive as an operator. In its orthonormal eigenbasis with eigenvalues \(t_j\) on the invariant space,
\[
 {\cal Z} C_i(2n\epsilon)
    =\sum_{j,k}|(N_i)_{jk}|^2 t_j^{\,2n-2b} t_k^{\,2H-2n-2b}.       \tag{26}
\]
The operators are Hilbert–Schmidt by bounded kernels at fixed cutoff. Zero eigenvalues can be omitted for interior exponents. Every term is convex in \(n\), even if it increases due to the far wall. No assumption that \(N_i\) is self-adjoint is needed.

For a convex mesh sequence, each of the two adjacent slopes at the rounded node is between the chord slopes to nodes rounding \(r_\ell-\eta,r_\ell+\eta\) from that node, for fixed \(0<\eta<r_\ell/2\) and fine enough mesh. This follows by ordering the successive differences. Pass the two separated chord bounds first to fixed period, then to infinite volume. Let \(\eta\) decrease to zero. Smoothness at a positive distance squeezes **each** slope to \(C_i'(r_\ell)\) of the limiting pair. Negative slopes give the losses in (25). The finite number of nodes and the eventual positivity of the limiting denominator allow their joint use. Improve the quadrature by ordinary continuity. This proves (25) and avoids using a bare-coupling derivative. Dividing an individual estimate for a pair's cutoff error by \(\epsilon\) would not prove it.

**PROVED · Where the action enters.** Inside (23) one finds, exactly,
\[
 A_{i,n}-A_{i,n+1}
   = T_{n-b} B\{H_i B^2 K-K B^2 H_i\} B T_{H-n-b-1}.              \tag{27}
\]
The two inner spatial weights are the very same multiplication. For example the braces at \(x,y\) equal
\[
 \int e^{-\beta S_{\rm sp}(z)}
   \{H_i(x,z)K(z,y)-K(x,z)H_i(z,y)\}\,dz .
\]
For the backward terms take \(n-1\) in place of \(n\). The sum in (23) has a plus in the braces. This is a fully signed expression on the original Wilson measure. For any finite jump \(v-u\) the braces before factoring off \(B\)'s come from \(N_i T^{v-u}-T^{v-u}N_i\), equivalently the telescoped one-step formula.

For a diagonal bare difference in the plaquette convention of 2730 §4 use \(b=1\) and
\[
 N_i=T B_i T + T_i T+T T_i,\qquad
 T_i=B\left(K\sum_e w_e b_{d_e}\right)B,\qquad
 b_d=-\beta c'_d/c_d=\beta+1-\beta{\rm I}'_d/{\rm I}_d .           \tag{28}
\]
Here \(B_i\) multiplies by the middle spatial part and \(w_e\) is the signed clover weight \(1/4\) of each outgoing time face, with multiplicity. The incoming list is identical. This follows by marking a single factor of the product convolution with \(\beta(1-\operatorname{tr}U_p/2)\), differentiating just its kernel, and summing the three possible placements. Retain the product in parentheses. Neither this multiplier nor a derivative of \(\beta\) is appropriate to an arbitrary implementing token. The odd entry will have its own mark below.

**FAILED · A first attempt at the sign.** The terms in (26) contributing to \(L_i(n,n+1)\) have common factors
\(t_j^{2n-2b}t_k^{2H-2n-2b-2}(t_k^2-t_j^2)\).
Dropping the mark or comparing identical attenuation factors between channels gives no advantage. Even with the magnetic weight kept, for spatial inversion even \(F^{1,2}\) and odd \(F^3\), a common eigenbasis of \(T\) and spatial inversion makes the nonzero matrix elements of the two kinds disjoint. Inversion commutes with \(B,K\), and conjugates each slab to its parity times itself. On equal parities only the even marks contribute, and on unequal parities only the odd one can contribute. This rules out a pointwise payment of a positive even loss by the odd mark on the same transition. The parity condition holds for the bare marks below. It can also be arranged for continuum labels by averaging a token with its spatial inversion with the desired sign **provided** the needed mixed separated limits of such lifts are supplied. I make no such extra assumption in (25).


## 3. A downward contact with the Wilson spatial weight retained

**PROVED, fixed-box control under the cited weak-limit input.** There are arbitrarily large but finite lattice windows in sufficiently large **fixed** periodic SU(2) Wilson cubes, at every sufficiently large \(\beta\) for that cube, with the following properties for the bare reflected experiment below.

* On the window the annular ratio is strictly above 8 and strictly **decreasing**. The derivative here uses the positive transfer interpolation of the actual reflected pairs. There is also an integer-only comparison.
* Every sufficiently small prescribed \(\lambda-8>0\) can be bracketed by the ends of such a window. At the crossing the first coefficient is strictly adverse. The finite inequality fails for every admissible \(h>0\).
* The gain above 8 is a lattice correction. There is no claim of a harmful contact on the physical refinement, or for unknown microscopic lifts of the implementing stress.

### 3.1 Marks and weak law

Use \(F^1_{\rm pl}=\beta\sum_{b=2,3}(p_{0b}-p_{1b})\), \(F^2_{\rm pl}=\beta\sum_{b=0,3}(p_{1b}-p_{2b})\). Each \(p\) averages \(1-\operatorname{tr}U_p/2\) over the four incident faces in its plane. For the odd mark, in unit quaternion notation, use
\[
 Q_{\mu b}(x)={1\over4}\sum_{\sigma,\tau=\pm1}\sigma\tau\,
          \operatorname{Im} U_{\sigma\mu,\tau b}(x),\qquad
 F^3_{\rm pl}=\beta\sum_{b=2,3} Q_{0b}(x)\cdot Q_{1b}(x).           \tag{29}
\]
The oriented loop starts at \(x\), takes the indicated two steps then the two opposite steps in order. The imaginary quaternion is a three-vector. Both factors rotate together under a gauge transformation at the base. Reflection flips the first factor and preserves the second. This normalization compares the product with differences of **half** squares. In particular the reflected entry is minus the ordinary odd-odd pair. The three means vanish by symmetry of the cube.

Use (28) for the even marks. If \(T_o\) is the one-step Wilson kernel with the outgoing part (\(\sigma=+\) on the temporal plane) of (29) at the initial slice including its spatial clover, the odd two-step mark is \(T T_o-T_o^* T\). Reflection turns the outgoing term into minus the incoming one. This proves the formula directly by the Haar integral. In particular this test uses the same spatial half weights, not a free temporal convolution substituted for the transfer.

**CITED input and extension.** Use the fixed-box SU(2) Laplace calculation of [2667 §2.2 steps 2–3 and §2.4b, Theorem F](drafts/push/2667.md#L145). For clarity, the squared-plaquette assertion alone would not justify (29). Here is how the underlying change of variables there gives the needed joint vector limit. Work near the central orbits in the stated transverse chart, removing center sheets, which do not affect based plaquettes. At fixed side \(N\), the constant link coordinates \(a\) tend to zero in probability by the logarithmic dominance of every fixed small central neighborhood. The nonconstant transverse link coordinates \(A'\) scaled by \(\sqrt\beta\) converge to the Gaussian with inverse covariance the nonzero-mode curl form on the transverse space. Indeed the gradient at \(A'=0\) vanishes for each constant \(a\), the Hessian is uniformly positive for small \(a\) at fixed \(N\), and the rescaled integrand on a sufficiently small chart is dominated by a Gaussian times a bounded smooth Jacobian after factoring off the constant action. The limiting conditional Gaussian is independent of \(a\) as \(a\to0\). Contributions outside the central charts vanish by the cited partition asymptotics.

At a fixed face the linear term from \(A'\) in the imaginary plaquette is therefore the oriented Gaussian curl in the limit, since its coefficient tends to the linearization at identity and \(\sqrt\beta\,|A'|^2\to0\) in probability. The constant part is controlled by \(2\sqrt\beta\,|M_\mu\times M_b|\), with \(M\) the imaginary constant links, by the quaternion commutator norm. In the cone variables of step 3 the transverse rescaling is \(\sqrt{\beta N^4}\,\rho\,w\), with limiting Gaussian density proportional to \(e^{-2|\,\cdot\,|^2}\) in the six transverse coordinates at equal couplings. Thus the limiting constant contribution has moments of order \(O_k(N^{-2k})\) for absolute moments \(k\). More explicitly on \(\rho>L\beta^{-1/4}\) in the cone the rescaled density is bounded by a fixed Gaussian times the radial \(d\rho/\rho\) and bounded angular factors after common constants are removed. The products in the commutator are bounded by a constant times \(\rho|w|\) there. The complement has vanishing relative mass at fixed \(N,L\) by step 3. The chart rotation cancels in each same-site dot product. Moment passage at fixed \(N\) follows from
\[
 \beta|\operatorname{Im}U_p|^2\le2\beta(1-\operatorname{tr}U_p/2),\qquad
 \mathbf E e^{\beta S_{\rm tot}/2}={\cal Z}_{\beta/2}/{\cal Z}_\beta ,
\]
bounded there as \(\beta\to\infty\) by the same asymptotics, with \(S_{\rm tot}\) the unscaled action. One may use subsequential limits for the constants. The nonzero-mode curl covariance tends by bounded Riemann sums to the infinite free lattice covariance as \(N\) grows. This proves the approximation needed for any **finite** list of marked pairs to any prescribed absolute tolerance by choosing \(N\) large and then \(\beta\) sufficiently large at that \(N\). No large-volume uniformity in the coupling has been inferred.

### 3.2 Computation on the time axis

**PROVED.** Divide all three covariances by the same \(3/(2\pi^4)\) in the free lattice limit. At separation \(r\) in steps the answers are
\[
 \begin{array}{c|rr}
 &r^{-8}&r^{-10}\\\hline
 P&4&52\\
 Z&4&60\\
 V\ \text{from (29)}&4&40\\
 Y&32&424\\
 I&0&104
 \end{array}
 \qquad\text{with errors }O(r^{-12}).                            \tag{30}
\]
The value of \(V\) differs from the extrapolation in (11) of 2730. It is obtained from an actual odd mark on the time axis.

Here are details. Suppress \(1/\pi^2\) in each curl covariance. For the same plane \(\mu b\) the centered-face covariance is \(K_{\mu b}=T_{\mu\mu}+T_{bb}\) with symbol for \(T_{ij}\) proportional to \(\hat k_i\hat k_j/\hat k^2\), \(\hat k_i=2\sin(k_i/2)\). Its leading term is
\[
 K^0_{\mu b}(x)=|x|^{-4}-2(x_\mu^2+x_b^2)|x|^{-6}.
\]
On the time axis the second coefficients of \(T_{00},T_{jj}\) for spatial \(j\) are \(-15/2,5/2\). To derive them, the degree-two part of the diagonal symbol is
\(-k_i^4/(12|k|^2)+k_i^2\sum_l k_l^4/(12|k|^4)\).
Apply \(-\partial_i^4/12\) to \(1/(4|x|^2)\) and \(+\partial_i^2\sum_l\partial_l^4/192\) to \(\log|x|^2\). These inverse transforms follow by radial flux and a second inversion of the Laplacian. In the second term \(\sum_l\partial_l^4\log|x|^2=48|x|^{-4}-96\sum_l x_l^4|x|^{-8}\), obtained by summing \(-12|x|^{-4}+96x_l^2|x|^{-6}-96x_l^4|x|^{-8}\).


This gives the pairs of contributions \((-5/2,-5)\) and \((-1/2,3)\). For the expansion at the finitely many displaced centers the error in a curl covariance is \(O(r^{-8})\). Indeed localize the Fourier integral at zero. The Taylor remainder has degree at least four with derivative bounds \(O(|k|^{4-j})\) through every fixed order \(j\). On a dyadic shell of radius \(s\) integration by parts gives \(O_m(s^8(1+sr)^{-m})\), summable to the stated order for \(m>8\). The smooth complementary symbol with the lattice phase included is periodic. The cutoff on the homogeneous transforms can be removed to arbitrary inverse order away from the origin by taking sufficiently many integrable derivatives. This also treats off-diagonal symbols, with their half-step phases assigned to the centers.

For the even labels Wick contraction squares the curl kernel **before** averaging the face centers. Each of the four diagonal squares contributes 1 and then 10 from the centered kernel. The additional second coefficient is \((\partial_\mu^2+\partial_b^2)(K^0_{\mu b})^2/4\) at \(e_0\) by the two independent center offsets. This gives \(16\) per temporal and \(-8\) per spatial plane. There are two of each. The only off-diagonal squares contributing at this order have leading curl entry up to sign \(-2x_0 x_j|x|^{-6}\) with one spatial direction \(j\) in the symmetric difference of the faces. The \(j\)-offset has mean square \(1/4\), hence coefficient 1 per ordered pair. There are four, with negative sign for \(P\) (different first indices \(0,1\)) and positive for \(Z\) (different second indices \(0,3\)). This gives \(40+16\mp4\), agreeing with 2730 §4.1.

For (29) average **before** multiplication. Reflection of a spatial coordinate kills each mixed covariance of different planes in the Wick contraction on this axis. For a fixed \(b=2,3\) the corrections to the two same-plane kernels from averaging are
\[
 \tfrac14(\partial_0^2+\partial_b^2)K^0_{0b}=(-20+4)/4=-4,\qquad
 \tfrac14(\partial_1^2+\partial_b^2)K^0_{1b}=(-8-8)/4=-4 .
\]
The two kernels including the centered corrections are therefore \(r^{-4}(-1-9/r^2+O(r^{-4}))\) and \(r^{-4}(1+1/r^2+O(r^{-4}))\). The negative of their product has second coefficient 10. Two values of \(b\) and a factor two from the stated normalization give 40. The independent offsets have zero odd moments in all these Taylor expansions.

### 3.3 A sign at a level, including the slope

**PROVED.** Fix any finite positive rule with nodes \(x_\ell\in[1,2]\) and weights \(d_\ell>0\) for \(d\log x\). For each \(R\) use \(r_\ell=R x_\ell\), \(w_\ell=d_\ell r_\ell^8\). Put \(D_0=\sum d_\ell\), \(D_2=\sum d_\ell x_\ell^{-2}\), \(A_*=26D_2/D_0\). On \([L,2L]\) in steps one has, in the indicated sufficiently large fixed cube at sufficiently large coupling,
\[
 a_Q(R)=8+{A_*\over R^2}+O(L^{-4}),\qquad
 {d a_Q\over d\log R}=-{2A_*\over R^2}+O(L^{-3}).                 \tag{31}
\]
The error constants are independent of \(L\) in this choice procedure. The second assertion does not follow merely by differentiating an error at integer nodes.

Proof. Use (26) with \(2n=r\) real, \(\epsilon=1\), to interpolate. Only its values at even integer \(r\) need a weak limit. Choose those in \([L/2,6L]\), a finite list. Choose \(N\) divisible by four much larger than \(12L\), then \(\beta\) so that the errors from the free infinite lattice values there are at most \(L^{-12}\) in the common normalization, possible by §3.1. Thus the difference from the two-term polynomial in inverse powers in (30) is \(O(L^{-12})\) on that grid. On the real interval interior, (26) is a positive sum of exponentials \(e^{\alpha r}\) with real \(\alpha\) of either sign. Convexity bounds the values by \(O(L^{-8})\) between grid nodes. On \([L-8,4L+8]\) the fourth derivative is \(O(L^{-12})\) by
\[
 |\alpha|^4 e^{\alpha r}\le 4!(8/L)^4
          (e^{\alpha(r-L/8)}+e^{\alpha(r+L/8)}).
\]
This also justifies termwise differentiation locally, by leaving slack in the shifts. Subtracting the explicit polynomial preserves the derivative bound. Taylor expand that difference about any \(r\in[L,4L]\) at four consecutive nearby even grid points. The cubic coefficients are all \(O(L^{-12})\), since the four offsets are bounded with spacing two, and the fourth order remainders are \(O(L^{-12})\). Thus the value and the ordinary first derivative of the error are both \(O(L^{-12})\) everywhere on the window. Substitute into the quotient. The leading numerator after subtracting \(8V_Q\) is \(104D_2/R^2\) and the denominator is \(4D_0+O(L^{-2})\). This proves (31).

Take \(L\) close to \(\sqrt{A_*/(2(\lambda-8))}\) for sufficiently small \(\lambda-8>0\). Then \(a_Q(L)>\lambda>a_Q(2L)\). The interpolated contact has negative derivative by (31). Convexity of the two shifted integrals in the fraction \(h\) gives \(S_Q/(\lambda V_Q)\le h\,d\log a_Q/d\log R<0\) there, with the old weights, for all \(0<h<1/2\) within the transfer domain. The proof uses only finitely many integer weak-limit readings.

For a purely integer version take rational nodes and a sufficiently large common multiple \(L\) giving even separations. Take the actual level \(\lambda=a_Q(2L)>8\), below \(a_Q(L)\). Every \(h>0\) giving admissible even shifted separations fails the strict inequality at \(2L\) by the same bound, which is about the integer values themselves. Alternatively \(a_Q(R)\) strictly decreases on the grid of common multiples throughout the window, by (31). Only the interpolated version asserts hitting an independently specified real level. In this example the sign is adverse even after removing the quadratic cost in (24).

**FAILED as a refutation of A.** The counterexample excludes a scale-free all-box contact comparison for this reflected clover, including one that uses both spatial half weights. The ratio excess in (31) tends to zero when the tested lattice radii grow. The calculation does not identify (29) or the even bare clovers with the November tokens, and the fixed cube eventually contains no prescribed physical annulus as the mesh goes to zero.


## 4. A different calculation of the coefficient, using one moving mark

**PROVED under the continuum hypotheses below.** The comparison between two mean energies is avoidable. One can instead ask about the square of a single difference of the odd prediction, with an explicit trace cost. In this section \(d=-r\partial_r\), and \(A=G_{00,00}\), \(L=G_{00,\operatorname{tr}}\), \(T_\Theta=G_{\operatorname{tr},\operatorname{tr}}\) are pairs centered **within** each phase then integrated in the mixture. \(I=Y-8V\). Use the two positive conserved shell measures of [2730 §§3.1, 4.3](drafts/push/2730.md) as an explicit hypothesis. They need not describe isolated particles. In particular no application of a theorem for an implementing stress to an arbitrary choice of shell measures is made.

### 4.1 A direct shell check

Write \(s\) for squared mass and \(q=|\mathbf p|^2=E^2-s\). Suppress the common shell factor \(e^{-rE}d^3\mathbf p/(2E)\) and the corresponding positive mass measure. Adopt \(R=pp^\top-s\eta\), \(\eta=\operatorname{diag}(1,-1,-1,-1)\), with the two projectors \(R_{ab}R_{cd}\) and \((R_{ac}R_{bd}+R_{ad}R_{bc})/2-R_{ab}R_{cd}/3\). Include a longitudinal null contribution in column 0. The angular means are
\[
\begin{array}{c|cc}
 &0&2\\\hline
 A&q^2&2q^2/3\\
 L&-3sq&0\\
 T_\Theta&9s^2&0\\
 V&4(q^2+sq)/3&(8q^2+20sq)/9\\
 P&s^2+8sq/3+28q^2/15&2s^2/3+4sq/9+56q^2/45\\
 Z&4q^2/15&2s^2+4sq/3+8q^2/45\\
 I&7s^2+8sq+8q^2/3&20s^2/3-40sq/3+16q^2/9 .
\end{array}                                                       \tag{32}
\]
Indeed the physical diagonal test for \(P\) is \(T_{00}+T_{11}\). On column 0 its square is \((q+s+p_1^2)^2\). On column 2 take \(q^2+(s+p_1^2)^2+2E^2p_1^2\) and subtract one third of the column 0 square. For \(Z\) the respective contractions are \((p_1^2-p_2^2)^2\) and \((s+p_1^2)^2+(s+p_2^2)^2-2p_1^2p_2^2\) minus a third of that square. For \(V/4\) use \(E^2p_1^2\) and \(q(s+p_1^2)/2+E^2p_1^2/6\). The trace of \(R\) is \(-3s\). Use the means \(q/3,q^2/5,q^2/15\) of \(p_1^2,p_1^4,p_1^2p_2^2\), from the uniform direction cosine and squaring \(\sum p_i^2=q\).

On the shell integral, with angular averaging already done, integration by parts in \(E\) yields for \(j=1,2\)
\[
 d(q^j)=(2j+2)q^j+(2j+1)s q^{j-1}.                             \tag{33}
\]
This notation means acting on the heat integral, not on the polynomial. The radial measure is proportional to \(q^{1/2}dE\). Differentiate \(E q^{j+1/2}\), whose boundary term at the lower edge vanishes. The heat controls the other end and permits mass integration and differentiation by reserving some heat. It follows term by term that
\[
 (d-4)L=-T_\Theta,\quad (d-4)A=3V/2-L,\quad
 I=\tfrac23(d-8)^2 A-\tfrac13(T_\Theta+28L).                     \tag{34}
\]
In particular \(I_0\ge 2V_0\) on every shell, with excess \(7s^2+16sq/3\). The spin-two square is not sign definite in \(I\).

### 4.2 A positive trace cost and the direction of the inequality

**PROVED.** Eliminate \(A\) from (34) by applying \(d-4\). Since \((d-8)^2L=(12-d)T_\Theta+16L\), the result is
\[
 \boxed{(d-4)I=(d-8)^2 V+\tfrac13\big((d+8)T_\Theta-32L\big).}       \tag{35}
\]
Write \(\delta=\lambda-8\), \(b_\delta=(17+\delta)/2\), \(K_\delta=(33+18\delta+\delta^2)/4\). Use \(d\mu_V\) for the positive energy measure of \(V\). Define at each \(r>0\)
\[
 \begin{split}
 Q_\delta(r)&=\int e^{-rE}(rE-b_\delta)^2\,d\mu_V(E),\\
 C_\Theta(r)&=\tfrac13\big((d+8)T_\Theta(r)-32 L(r)\big)\ \ge0,\\
 D_\delta(r)&=Q_\delta(r)+C_\Theta(r)-K_\delta V(r).
 \end{split}
\]
The inequality uses \(L\le0\) from (32) and positivity of the trace measure. The polynomial of \((d-8)^2-\delta(d-4)\) on a heat kernel is
\(x^2-(17+\delta)x+64+4\delta=(x-b_\delta)^2-K_\delta\). The extra \(-x\) comes from differentiating \(x=rE\). Thus
\[
 (d-4)(I-\delta V)=D_\delta,\qquad
 \boxed{\ \lambda c=K_\delta-{Q_\delta[R]+C_\Theta[R]\over V[R]}
                    \quad\text{at contact}.\ }                    \tag{36}
\]
Indeed \((dJ)[R]=8J[R]-\partial_{\log R}J[R]\) for any reading \(J\). The factor \(4(I-\delta V)[R]\) vanishes at contact. The **upper** bound on a square needed for (12) must also pay the trace cost. This sign is significant. Increasing the scalar response helps \(I\) itself in (32), but at fixed contact and fixed odd reading it makes the needed slope harder to obtain.

The tail question has the other sign. For any \(R\) one has exactly
\[
 (I-\delta V)[R]=\int_0^\infty e^{-4u}D_\delta[Re^u]\,du .          \tag{37}
\]
To see the absence of a growing homogeneous solution, each polynomial in (32) is bounded in absolute value by a multiple of \(E^4\). For \(r\ge1\), after reserving half the heat, the radial integral is at most \(C r^{-6}e^{-r\sqrt s/2}\), using \(q^{1/2}\le E\). The mass measures are locally finite with any fixed positive exponential damping integrable, as is also obtained by restricting the finite \(A\) integral to \(\sqrt{s}+1<E<\sqrt{s}+2\) with a smaller heat time. The same estimate holds for each finite power of \(rE\) with slightly less reserved heat. Thus \(r^4(I-\delta V)\to0\). Solve the first-order equation at infinity and integrate on the annulus. In particular \(D_\delta[R]\ge0\) for every sufficiently large **real** \(R\) suffices for A. A bound only at dyadic points cannot be inserted into (37) without further work.

**PROVED · Wilson realization of the square.** At a node \(r\) use the actual odd mark and rounded height \(n\) of §1. Then
\[
 Q_\delta(r)=\lim
 \left\|{r\over\epsilon}(p^3_n-p^3_{n+1})-b_\delta p^3_n\right\|^2,\qquad
 p^3_n-p^3_{n+1}=
 { \big[T_{n-b} B(H_3 B^2 K-K B^2 H_3) B T_{H-n-b-1}\big](x,y)
     \over T_H(x,y)} .                                            \tag{38}
\]
Here the expectation in the squared norm is over \(D\), and the limit is ordered as in (25). There is **no factor two** on \(\epsilon\) in this formula. The mixed product by gluing is the pair at separation \((2n+1)\epsilon\). Equivalently in (26) each term at \(2n\epsilon\) is multiplied in the norm by
\(\big((r/\epsilon)(1-t_j/t_k)-b_\delta\big)^2\). This proves the finite formula even if the backward thermal terms have \(t_j/t_k>1\).

For passage of the second difference one needs more than convexity. On a fixed small interval about \(r\), interpolate (26) as in §3.3 in physical distance. At endpoints chosen slightly farther out, rounded separated readings are bounded in the iterated limits. Positivity and the exponential formula therefore bound the first three derivatives on the smaller interval by constants in those same limits, using \(|\alpha|^j\le j!\eta^{-j}(e^{\eta\alpha}+e^{-\eta\alpha})\) with fixed \(\eta>0\). The interpolants have the same ordered point limits by these bounds and rounding. Replace the second difference at mesh spacing by one at any small fixed physical spacing \(l\) with error \(O(l+\epsilon)\), by Taylor's theorem with the third derivative bound. For the first difference use the second derivative bound. Pass the fixed-spacing readings, then let \(l\downarrow0\). The norm tends to \(r^2 V''+2b_\delta r V'+b_\delta^2V\), as claimed. This proof also shows why pointwise convergence of the tokens alone, without the positive transfer, would leave a problem.

For an implementation of \(C_\Theta\), take the trace token and subtract its translate further into the arm by a **fixed physical** \(M>0\), rounded before the limits. Gluing yields \(T_\Theta(r)-2T_\Theta(r+M)+T_\Theta(r+2M)\) after the limits, with every phase's constant canceled. Let \(M\to\infty\) to recover \(T_\Theta\), using (32) and the large-distance bound just proved. Use ordinary separated finite differences in physical distance for \(dT_\Theta\) and
\[
             -L(r)=\int_0^\infty e^{4u}T_\Theta(re^u)\,du
\]
by (34), first truncated and quadrature approximated, then exhausted. A single subtraction of a mixture mean need not do this. Here the temporary time difference is removed before any late-distance test. No summability of the original trace from that of its time difference has been used.


## 5. A different target for Wilson's law

### 5.1 A necessary mass window for every bad doubling

**PROVED under the shell hypothesis.** Denote by \({\cal B}[R]\) the part of the positive \(V[R]\) carried by **spin two** and
\[
                         \frac1{2R}<m<\frac9R,\qquad m=\sqrt{s}.
\]
It is enough to count all spins in this window for the sufficient bound below, though the sharper conclusion uses spin two. For every \(R\) with \(V[R]>0\),
\[
 \boxed{\quad {I[R]\over V[R]}>
        {9\over8}-{17\over8}\,{{\cal B}[R]\over V[R]} .\quad}        \tag{39}
\]
Consequently any annulus with \(a(R)\le8+1/16\) puts **more than one half** of \(V[R]\) in that window. If A fails, then on a sequence of late dyadic annuli the limsup of that fraction is at least \(9/17\). A uniform upper bound strictly below \(9/17\) on the late limsup proves A. This is a sufficient test and does not require locating or protecting a particular first crossing.

*Proof.* The scalar estimate in (32) is enough for column 0, including a null pole. An estimate before radial integration on column 2 would lose much of the result. At fixed \(m>0\) put
\[
 J_j=\int_m^\infty e^{-rE}(E^2-m^2)^{j+1/2}\,dE,\quad
 z=mr,\quad b=5m^2J_1/J_2 .
\]
This \(b\) is local to the proof. Write
\[
 K_\nu(z)=\int_0^\infty e^{-z\cosh t}\cosh(\nu t)\,dt,\qquad
 c=zK_1/K_2 .
\]
Integration of the derivative of \(e^{-z\cosh t}\sinh(\nu t)\) gives \(K_{\nu+1}-K_{\nu-1}=2\nu K_\nu/z\). Substituting \(E=m\cosh t\) in \(J_0,J_1,J_2\) gives \(m^{2j+2}\) times the integral of \(\sinh^{2j+2}t\) with that heat. The three hyperbolic expansions are \((\cosh 2t-1)/2\), \((\cosh 4t-4\cosh 2t+3)/8\), and \((\cosh 6t-6\cosh 4t+15\cosh 2t-10)/32\). By the recurrence the results are \(m^2 K_1/z,\ 3m^4 K_2/z^2,\ 15m^6 K_3/z^3\). Hence
\[
 b=zK_2/K_3,\qquad 15m^4J_0/J_2=bc,\qquad
 z^2=b(4+c),\qquad c={z^2\over2+zK_0/K_1}> {z^2\over 2+z}.
\]
Also \(c>b>0\) by strict Cauchy–Schwarz on \(K_\nu=\tfrac12\int_{\mathbb R}e^{-z\cosh t+\nu t}dt\). On this mass shell \(V_2=(4J_2/9)(b+2)\) up to the common angular constant, and
\[
               {I_2\over V_2}={4-6b+bc\over b+2}
                              ={z^2-10b+4\over b+2}.              \tag{40}
\]

First \(I_2/V_2>-1\) everywhere. Adding the denominator to the first numerator gives
\((b-2)(b-3)+b(c-b)\). Only \([2,3]\) needs attention. With \(v=\sqrt{b(b+4)}<z\), monotonicity of \(z^2/(2+z)\) gives
\[
 b(c-b)> {b^2(b+2-v)\over2+v}
        ={4b^2\over(b+2+v)(2+v)}
        > {2b^2\over(b+2)(b+4)}\ge 1/3
\]
there, whereas the quadratic is at least \(-1/4\).

Second, subtracting \(9/8\) times the denominator from the first numerator gives
\[
                 b^2-\tfrac{57}{8}b+\tfrac74+b(c-b).
\]
The quadratic is positive for \(b\le1/4\) or \(b\ge7\) by its endpoint values and slopes. Thus a ratio at most \(9/8\) would require \(1/4<b<7\). Then \(z^2>b(4+b)>1\), and by the second numerator in (40), \(z^2\le(89/8)b-7/4<81\). A null column, if assigned here, gives 2 directly. Therefore the stronger bound \(I_2/V_2>9/8\) holds outside \(1<mr<9\). On a doubling, membership in that interval requires \(1/2<mR<9\). Integrate the global bound on the whole indicated mass window and the stronger one on its complement. The strictness survives because the positive denominator is nonzero. This proves (39).

**PROVED · A bound even at an isolated scale.** For any fixed \(\eta>0\), a prospective level \(8+\eta\) needs \({\cal B}[R]/V[R]>(9-8\eta)/17\) at contact. In particular a half bound from a later anchor excludes all dips down to \(8+1/16\) on the scales where it holds. A high spin-two share by itself does not imply a dip.

### 5.2 This band can be tested with just odd predictions

**PROVED.** Put \(F_j=2J_{0j}\) for \(j=1,2,3\), with reflection and conjugation as in §1. Let \(d\Sigma\) be their positive matrix spectral measure. Its trace divided by three gives \(V\) after inserting the heat. Write \(\Pi=1-\mathbf p\mathbf p^\top/q\) at \(q>0\). At fixed \((s,\mathbf p)\) the scalar column is longitudinal. For spin two the matrix before the shell measure is
\[
 4\left\{ \tfrac q2(s\,1+\mathbf p\mathbf p^\top)
                     +\tfrac{E^2}{6}\mathbf p\mathbf p^\top\right\}.
\]
Its projected trace divided by three is \(4qs/3\). The **full** trace divided by three is \(V_2\) in (32). Therefore
\[
 {\cal B}[R]=
 \int_R^{2R}{r^8\over3}\,d\log r\int e^{-rE}
       {\bf1}_{1/2<R\sqrt{s}<9}
       \left(1+{2E^2\over3s}\right)\operatorname{tr}(\Pi\,d\Sigma\,\Pi).
                                                                    \tag{41}
\]
Set the multiplier to zero outside its window and the projection to zero at \(q=0\), which carries no odd norm. The factor in parentheses matters. Dropping it would count only a transverse fraction of the desired spin. No scalar subtraction, even token or bare tensor matching appears here.

To implement (41), approximate the open indicator from below by continuous cutoffs supported inside the window and increasing to one there. Multiply also by increasing cutoffs away from \(q=0\) and large \(E\). Take the matrix \(\Pi\) times the square root of the resulting scalar multiplier. The heat integral of its squared norm increases to (41) by monotone convergence, including in the presence of mass atoms at the two excluded endpoints. For any one cutoff and radius, keep \(e^{-rE/4}\) as a factor on the amplitude, putting the other \(e^{-rE/4}\) in the approximated multiplier. Use \(u=e^{-rE/4}\) and trigonometric polynomials in \(\mathbf p\) on a momentum cube large enough that for energies in support the cone meets no periodic image. Extend the residual continuously by zero around the cut boundaries, with periodic momentum and zero beyond the energy cutoff. On \([0,1]\) times this torus, polynomials in \(u\) and the spatial characters approximate each entry uniformly by the separating self-adjoint algebra theorem. An amplitude error at most \(\xi\) in operator norm costs at most \((2C\xi+\xi^2)V(r/2)\) in the squared reading, where \(C\) bounds the target residual matrix. This estimate includes the outside of the compact cone because of the reserved heat.

Every resulting term is a finite norm of a sum of actual odd predictions,
\[
 {1\over3}\sum_{i=1}^3
 \left\|\sum_{j,k,y} a_{ijky}\ p^{\,j}_{\,\operatorname{round}((k+1)r/(4\epsilon)),\,y}
                                                  \right\|^2 .     \tag{42}
\]
Here the second subscript is a spatial displacement rounded on the mesh. The \(p^{\,j}\) now denote the three vector marks. The powers \(u^k\) give the indicated heights because two arm heights add in a glued pair. For each choice take a sufficiently large period and insert **(21) with the same \(BKB\)** before forming the square. All translated pairs are separated in time. Pass mesh then volume on each finite list, then improve the approximation and exhaust cutoffs, using positive quadrature refined last at fixed \(R\). This provides a Wilson observable for the half bound. The construction gives no estimate by replacing the sum inside the norm by the sum of its absolute values.

**FAILED · Size.** Projection contractivity with the full spin restoration in (41) proves at most \({\cal B}\le V\), using the shell identity. In Maxwell, (39) forces \({\cal B}/V>9/17\). Thus a successful bound here has to distinguish the dynamics from Maxwell at a physical scale. The narrower window (41) localizes the required failure to timelike spin-two mass, even for a mixture. This argument has not bounded its share by one half in Yang–Mills.


## 6. What can and cannot be gained for the gap

### 6.1 The cumulative trace requirement for A

**PROVED.** Put \(t=\log r\), \(f=r^8 A\), \(g=-r^8 L\), \(v=r^8 V\), \(\theta=r^8 T_\Theta\). Dots denote \(t\) derivatives. From (34),
\[
 \dot f=4f-g-3v/2,\qquad \dot g=4g-\theta,\qquad
 {\cal H}=(2\dot f+7g)/3=(8f+5g)/3-v.
\]
Thus \(r^8 I=\dot{\cal H}+2\theta\). Equivalently
\[
 I[R]={\cal H}(2R)-{\cal H}(R)+2T_\Theta[R],
 \qquad -v\le{\cal H}\le(11/4)v .                                \tag{43}
\]
Here the argument of \({\cal H}\) is radius. The bound follows from (32). The shell coefficients of \({\cal H}/r^8\) are \((4q^2+11sq)/3\) and \((8q^2-20sq)/9\). This is another check on the sign of the trace. It is the **undifferenced**, phase-centered trace pair.

Suppose A holds from \(R_0\) onward on doublings, relabeling the starting radius if necessary. Put \(S_n=\sum_{j<n}V[R_j]\), \(T_n=\sum_{j<n}T_\Theta[R_j]\). If \(S_n\to\infty\) but has no eventual positive exponential lower bound in \(n\), then necessarily
\[
                         \limsup_n{2T_n\over S_n}\ge\delta.         \tag{44}
\]
In fact, if \(2T_n\le(\delta-\sigma)S_n+O(1)\) with \(\sigma>0\), (43) implies \(\sigma S_n\le(11/4)v(R_n)+O(1)\). Monotonicity of \(V\) gives \(v(R_n)\le 8(S_n-S_{n-1})/(1-2^{-8})\). Once the additive constant is absorbed, \(S_n-S_{n-1}\ge c S_n\) for some \(0<c<1\), giving the excluded growth. Thus a subexponential cumulative response and a strictly smaller cumulative trace share, together with A, suffice for summability of \(V[R_j]\). The latter gives \(v(r)\to0\) by the same monotonicity argument on \([r/2,r]\). No boundedness of \(v\) in the infrared has been presumed in (43).

**CITED, conditional consequence.** [VT §3.1 and Corollary 3](record/library/opus56-free-e.md#L132) turn this summability into a gap in a phase where the spectrum, clustering, domain, locality, polynomial energy corner and charge hypotheses there hold. The momentum-density pair is \(V/4\). For a mixture first use Tonelli for summability in almost every phase, then apply the phase theorem there. In particular the hypotheses of VT do not follow here just from the names of the November declarations. The small-trace condition in (44) has not been proved. A finite integral of the time-differenced trace would not provide it.

### 6.2 The one-sign boundary, including equality

**PROVED on paper relative to the stated inputs.** The \(13/7\) suggested in [one-sign §3](drafts/push/one-sign.md) admits a direct positive remainder. No hypothesis of infrared homogeneity is needed. There is a family of such remainders. Put \(U=P+Z-2V\), \(W=(6V-4A+L)/15\) and let \(F\) be the spin-two reading alone with kernel \(2s^2+8sq/7\). Then for \(0\le u<1\)
\[
 \boxed{\quad P+uZ-\tfrac{13+u}{7} V
 =(d-8)\left(W+\tfrac{4(1-u)}{105}A\right)-(1-u)F .\quad}         \tag{45}
\]
Indeed (32)–(33) give \(U=(d-8)W\) and
\[
 7Z-V=\tfrac4{15}(8-d)A+7F .
\]
For the second identity the scalar side is \(8q^2/15-4sq/3\). In spin two, subtracting \((4/15)(8-d)A\) leaves \(14s^2+8sq\). For the first, \(15W\) has columns \(4q^2+5sq\) and \((8q^2+40sq)/3\), and applying (33) gives \(15U\). This also gives \(W\ge V/5\).

For \(u=0\), \(P[R_j]\ge(13/7+\eta)V[R_j]\) with any \(\eta>0\) on late doublings therefore suffices for a gap under VT as in §6.1. The nonnegative primitive on the right of (45), multiplied by \(r^8\), drops by at least \(\eta V[R_j]\) each time. In particular a ray of angle \(\gamma\) to axis 1 in the 12 plane with \(13/7<\tan^2(2\gamma)<\infty\) and eventually nonnegative correlation suffices. Rotating \(X\) gives \(G=P\cos^2(2\gamma)-V\sin^2(2\gamma)\), the cross term vanishing by a transverse flip. A common positive shell mass edge implies \(P/V\to\infty\). For example on each shell \(P\ge c s^2\) in (32) and \(V\le C(q^2+sq)\), and under the common \(E^4\) heat measure \(q/E^2\to0\) in probability at a positive lower edge. The latter follows by bounding the mass above any slightly higher energy by an exponential using a fixed reserve of heat, and using \(s\) at least the square of the edge. Hence all such non-diagonal signs hold eventually. An almost-sure phase gap with no common lower bound has no such converse here.

**PROVED with a separate curl input, even at equality.** Suppose just
\[
          (P+uZ)[R_j]\ \ge\ \tfrac{13+u}{7} V[R_j]
                    \quad\text{eventually, for fixed }0\le u<1.
\]
Then (45) gives \(\sum F[R_j]<\infty\). For the spatial curl of the physical momentum density let
\[
 Q_L(r)=\| e^{-rH_{\rm phys}/2}(\partial_1 T_{02}-\partial_2 T_{01})(0)\Omega\|^2
\]
or use its phase integral. Its sole kernel is \(sq^2/3\) in spin two. Indeed the sum over the three antisymmetric pairs gives \(q\) times the transverse trace of the ordinary momentum-density matrix, one quarter of the matrix in §5.2. Rotations give one third per pair. Thus \(r^2 Q_L(r)\le C F(r/2)\) by \(q\le E^2\) and boundedness of \(x^2e^{-x/2}\). It follows that \(\int^\infty r^9 Q_L(r)\,dr<\infty\).

**CITED input for this endpoint only.** Use [AT.2–AT.3, with hypotheses there](record/ym4d-fresh-attack-b-astra63/build.md#L4145) as an additional conditional theorem, including compact charge implementation for derivatives, the energy and domain estimates, and the curl threshold comparison. That theorem gives a gap from this last integral. As before the mixture gives the conclusion almost everywhere by positivity. Alternatively the conclusion of (45) through curl summability needs no threshold theorem. A bounded cumulative negative error in the displayed annular hypothesis is also allowed, by the same sum. For \(u=1/7\) this criterion reads \(I[R_j]\ge(36/7)V[R_j]\), substantially stronger than A. For \(u=0\) it covers the exact angular boundary \(13/7\). At \(u=1\) the curl remainder vanishes and Maxwell exhibits the failure of a non-strict test.

**PROVED · Scope of sharpness.** The homogeneous scalar shell measure \(d\rho_0=ds\) alone has \(Z/V=1/7\), \(P/V=13/7\) by (45) and its two identities (the primitive has degree \(-8\)). Adding a sufficiently small positive homogeneous spin-two part beats any lower strict threshold for the linear combination, while the curl pair is then a nonzero constant times \(r^{-10}\). This is sharpness for shell tests of this form. A pure scalar shell example with no curl cannot be assumed to be an implementing stress in a nontrivial gapless theory.


## 7. Trying the upper bound with the common spatial kernel

**PROVED · An obstruction for the actual stress, not restricted to the weak cube.** Fix \(0\le\delta\le1\), a physical quadrature node \(r\) and a fixed step \(l\ge1\) in height. For the odd mark put
\[
 G_n={r\over l\epsilon}(F^3_n-F^3_{n+l})-b_\delta F^3_n .
\]
By (38), also valid for fixed \(l\) by the same divided-difference argument, the squared norm of \(\mathbf E[G_n\mid D]\) tends to \(Q_\delta(r)\). Try to bound this by retaining a nearer slice \(X_u\), \(0<u\le n-b\), as well as the far wall \(X_H\). In the best case integrate everything else exactly. Both marks remain in the same arm and in the same signed expression. Put
\[
 M_u=\mathbf E[G_n\mid X_u,X_H].
\]
The attempted estimate is \(\|\mathbf E[G_n\mid D]\|^2\le\mathbf E|M_u|^2\). It follows from the Markov property and Jensen, because conditioning additionally on \(X_0\) does not change \(M_u\).

Even if \(2(n-u)\epsilon\to s\) with \(0<s\le4r/5\), the **right side** in the ordered lower limit is at least
\[
              {5\over2}(r/s)^8 V(r)>13V(r)\ge K_\delta V(r).       \tag{46}
\]
Thus applying that upper bound at all nodes cannot prove (36) at contact, even with zero trace cost. If the retained distance goes to zero, the ordered lower limit is infinite. The failure is of the estimate. It does not assert that \(Q_\delta\) itself is large.

### 7.1 Which Wilson integration this rules out

**PROVED.** Take \(l=2b\), let \(U,X,W\) be the three consecutive slab endpoints at \(n-b,n+b,n+3b\), and use \(h_i=N_i/T_l\) for the pointwise kernel quotient. The signed function before the outer conditioning is
\[
             {r\over l\epsilon}\{h_3(U,X)-h_3(X,W)\}
                       -b_\delta h_3(U,X).
\]
The conditional density of the triple given \(D\) is
\[
 {T_{n-b}(x,U)T_l(U,X)T_l(X,W)T_{H-n-3b}(W,y)\over T_H(x,y)}
                                                     \,dU\,dX\,dW .
\]
In particular the two kernels meeting at \(X\) contribute exactly a full common spatial weight \(e^{-\beta S_{\rm sp}(X)}\). The squared conditional average is the desired quantity, with the two **actual** marked operators. One can integrate \(X,W\) before using Jensen in \(U\). Even that version has right side \(\mathbf E|M_{n-b}|^2\) and fails by (46), with the vanishing-distance conclusion. Applying Jensen earlier to this triple only increases its price by the projection identity. Integrating farther back to \(u\) gives precisely the more general estimate just stated. This trial has made no spin truncation or comparison of coefficients in different symmetry types.

To see the lower bound on that price, \(M_u\) is also the conditional expectation given the **entire exterior** of the interval \((u,H)\), with both tangential walls. The exterior contains \(X_u,X_{u+H}\) on the \(2H\) circle. Project once more onto those two variables. Translation now gives the same full half-period norm as in (38), at separation \(s\) but with \(r\) still multiplying the difference. Thus for \(s>0\)
\[
        \liminf\mathbf E|M_u|^2\ \ge\
           \int e^{-sE}(rE-b_\delta)^2\,d\mu_V(E).                 \tag{47}
\]
For a retained distance tending to zero one can instead project onto \(X_{u'},X_{u'+H}\) for any earlier \(0<u'<u\) with \(2(n-u')\epsilon\to s'\in(0,r)\), then take \(s'\downarrow0\). This uses only separated limiting readings at every step of the proof.

### 7.2 Two lower bounds in the odd channel

**PROVED.** From (32)–(33) the columns of \((d-6)V\) are \(4(sq+s^2)\) and \(20s^2/3\) in **mass-squared** notation. Consequently \(V(t)\ge(r/t)^6 V(r)\) for \(0<t\le r\). In the probability law \(e^{-tE}d\mu_V(E)/V(t)\),
\[
                         \operatorname{Var}(tE)\ge5/2.             \tag{48}
\]
Indeed at each mass \(m\) the radial weight is a positive sum of \(q^{3/2}\) and \(q^{5/2}\) times heat, with mass-dependent coefficients. For either term let \(x=t(E-m)>0\), \(z=tm\), and \(p=3/2\) or \(5/2\). The density is proportional to \(e^{-x} x^p(x+2z)^p\). For \(g(x)=p+p x/(x+2z)\), integration of the derivatives of \(x\) and \(x^2\) times the density gives
\[
 \mathbf E x=1+\mathbf E g,\qquad
 \operatorname{Var}x=\mathbf E x+\operatorname{Cov}(x,g(x)).
\]
The boundary terms vanish. The covariance is nonnegative by applying the increasing function to two independent draws and multiplying differences. Therefore the conditional variance is at least \(1+p\). Adding the constant \(tm\) within the component and mixing preserves the lower bound by total variance. These computations include the massless limit.

Apply (48) at distance \(t=s\) in (47), discard the square of the bias, then use the bound for \(V(s)\). This gives (46), since \(5(5/4)^8/2>13\) and \(K_\delta\le13\). It also proves the infinite lower limit in §7.1. More generally any version which retains at most a fraction \(\rho\) of the distance at every node pays at least \(5/(2\rho^8)\) times the denominator before the trace cost. This calculation identifies a specific loss of distance that a putative positive proof must avoid.

**PROVED · Related warning about (22).** For a single mark to the left of a midpoint cut, the prediction given \(X_0,X_k\) is a projection on the exterior of \((0,k)\). This contains the two opposite walls \(X_k,X_{k+H}\), with the mark now in their backward arm. For the three labels one may use the reflected token on the forward arm, which has the same squared continuum reading. The right mark uses the exterior of \((k,H)\) and the same opposite walls. Hence each of the two raw squared predictions in (22) costs at least the reflected reading at separation \(hr/2\) in the ordered limit. The Maxwell short-distance law makes these of order at least \(h^{-8}\) at fixed \(r\) as \(h\downarrow0\). Their conditional variances averaged over \(D\) differ from those squared norms by bounded separated pairs. This is why keeping the signed subtraction in (22) was essential.


## 8. A shorter Wilson test with one spatial difference

**PROVED · A necessary interval for a bad annulus.** There is no need to invert a spectral measure to get a useful obstruction. Define the dimensionless number
\[
                   k_R={(r^2 Q_L)[R]\over V[R]} .
\]
Then
\[
 \boxed{\quad {I[R]\over V[R]}\ge
               4\sqrt{9+k_R^2}-10-\frac83 k_R .\quad}             \tag{49}
\]
In particular
\[
 a(R)\le8+1/8\quad\Longrightarrow\quad
                         9/10<k_R<21/4 .                          \tag{50}
\]
This gives a disjunctive sufficient test for A. The side of the excluded interval may be different on different doublings.

Proof. On the probability obtained by weighting each spin, mass and radius on the annulus by its radial-integrated contribution to \(V[R]\), write \(k\) for the corresponding \(r^2 Q_L/V\) ratio. In spin two (40) gives
\[
 k={3 z^2\over4(b+2)},\qquad
 {I_2\over V_2}=\tfrac43 k-10+24u,\qquad
              k\ge\tfrac34(1/u-4u),\qquad u=1/(b+2).
\]
Indeed \(Q_L\) there is \(s J_2/3\) up to the common factor and \(z^2\ge b(b+4)\). On the scalar part use \(k=0,u=1/2\), with the equality for \(I/V\) now a lower bound by (32). The bound on \(k\) implies \(u\ge(\sqrt{9+k^2}-k)/6\). Substitution and Jensen for the convex function \(\sqrt{9+k^2}\) give (49). Its right side decreases up to \(k=6/\sqrt5\) and increases thereafter. At \(9/10\) and \(21/4\) it exceeds \(1/8\), by squaring the two positive sides of \(4\sqrt{9+k^2}>81/8+8k/3\). This proves (50).

**PROVED · A telescope that also addresses the gap.** Directly from the same calculation,
\[
 \boxed{\quad 7 I+12(r^2 Q_L-3V)=(d-8)(25W+6V).\quad}               \tag{51}
\]
To check this without a Bessel calculation, (33) gives \(r^2 Q_L=5s^2+20sq/3\) on spin two after radial integration. Indeed \(r^2 s J_2=20sJ_1+15s^2J_0\) by §5.1. The scalar column vanishes. Substitution into (32) gives
\[
               2r^2 Q_L=(d-1)V-4P+3Z .
\]
Now use \(U=(d-8)W\). On each doubling the left side of (51) integrates to the drop of \(r^8(25W+6V)\), a nonnegative quantity before taking the drop.

Thus a sufficient pair of tests, with any \(\delta,\eta>0\), is
\[
          a(R_j)\ge8+\delta,\qquad k_{R_j}\ge3-7\delta/12+\eta   \tag{52}
\]
eventually. Summation pays at least \(12\eta\sum_j V[R_j]\), so ordinary VT gives the conclusion of §6.1. Only the sum of the two margins is needed, with bounded cumulative debt also allowed. For example (49) shows that \(k_R\ge21/4\) on every late doubling by itself suffices. Maxwell has \(k_R=3\) and a canonical massless scalar has \(k_R=2/3\), from (51) and the constant scaled pairs in [2730 §3.3](drafts/push/2730.md). The latter is on the favorable side for A but at equality for the combined telescope. For a stress with a massive scalar threshold well below the spin-two threshold, it would be a mistake to require a large curl alone.

**PROVED · Measurement.** In the notation for odd marks in (42), use the one common-wall square
\[
 {1\over4\ell^2}\left\|p^{\,2}_{n,\ell e_1}-p^{\,2}_{n,0}
                         -p^{\,1}_{n,\ell e_2}+p^{\,1}_{n,0}\right\|^2,
                  \qquad n=\operatorname{round}(r/(2\epsilon)).
                                                                    \tag{53}
\]
For fixed physical \(\ell>0\) all products across the reflection plane are separated. Take the two limits before sending \(\ell\) to zero. The Fourier difference quotients converge to the two momentum multipliers and are bounded in modulus by \(|\mathbf p|\), with square integrable against the heat measure. The factor four removes the two factors of two in the odd labels. Thus (53) tends to \(Q_L(r)\). Multiply by \(r^2\) and use the prescribed quadrature and denominator. This realizes both (49) and (51) through positive Wilson norms without assuming convergence of a spatial difference divided by the mesh. The cutoffs and translations inside each norm must agree.

**FAILED · Remaining interval.** Inequality (49) alone permits Maxwell and does not put the actual Wilson \(k_R\) outside (50). A curl **upper** bound good enough for the small side in (50) would still leave the scalar example for the gap. Equation (52) is a sufficient comparison, not an assertion about the Yang–Mills curl.


## 9. An actual return for positive continuum stress spectra

**PROVED · Two-point counterexample.** The leading Maxwell ultraviolet pair, the positive logarithmic anomaly with the coefficient of 2730, the common annular start and the two conserved positive shells together do not give A. One can also retain a positive mass edge and produce an intermediate downward contact. The following are covariance measures only. I do not assert they have an implementing stress, the Yang–Mills field algebra, or Wilson approximants.

In the normalization of (32) take a single phase, \(v_*,b_*>0\) prescribed as the Maxwell \(r^8V\) and the anomaly coefficient, and take
\[
 d\rho_2=c_2\,ds,\qquad
 d\rho_0=c_0\,{\bf1}_{s\ge e^2}{ds\over(\log\sqrt{s})^2}.
\]
For the two unit densities \(ds\), the constants \(r^8 V_2\) and \(r^8 T_\Theta\) are \(2\pi\,7!\,(32/63)\) and \(2\pi\,7!\,(48/35)\) respectively. Indeed the angular radial measure is \(2\pi\sqrt{E^2-s}\,dE\), and with \(w=s/E^2\) the remaining integrals are
\[
 \int_0^1\!\sqrt{1-w}\,\frac{8(1-w)^2+20w(1-w)}9\,dw,\qquad
 \int_0^1\!\sqrt{1-w}\,9w^2\,dw .
\]
Choose \(c_2,c_0\) to give \(v_*,b_*\) after multiplication by the respective constants. The homogeneous spin-two column has \(P_2=Z_2=V_2\) by (45) or direct integration. The scalar perturbation has, for \(u=\log(1/r)\to\infty\),
\[
           u^2 r^8 T_\Theta(r)\longrightarrow b_*,
 \qquad    u^2 r^8 I(r)\longrightarrow 2 b_* .
\]
For this, rescale \(s'=r^2s,E'=rE\). Above \(s'=r\) the extra weight \(u^2/(u+\tfrac12\log s')^2\) is at most four and tends to one at each positive \(s'\). Below \(r\) on the support it is at most \(u^2\), with total cost \(O(r u^2)\) since the rescaled heat radial integral of each kernel is bounded there. The argument also permits fixed powers of \(E'\) from derivatives. In the limiting homogeneous scalar column (43) gives \(I_0=2T_\Theta\) because the endpoint function is constant. All three scaled readings and their fixed rescaled derivatives therefore have the Maxwell leading answer. There is no massless atom. This example even has the positive sign of \(I\) at **every** radius by (32).

Now \(a(R)=8+I_0[R]/(v_*\log 2+V_0[R])\). The scalar numerator and the correction in the denominator, with their first log derivatives, vanish exponentially at large \(R\), by the support \(E\ge e\) and a reserve of heat. More precisely
\[
               \partial_{\log R}\log I_0[R]\le 8-eR
\]
by differentiating at fixed quadrature variable \(r/R\) inside the integral with the positive scalar \(I_0\) kernel. The denominator has logarithmic derivative tending to zero. Thus the ratio returns strictly down to 8. Given any fixed short start, every sufficiently small positive level excess gives a **first** downward crossing: choose the onset of strict decrease, use the positive minimum excess on the compact interval from the start to that onset, and take a smaller excess. Formula (24) excludes every \(h\) at that contact. The eventual margin fails on every dyadic sequence.

For an intermediate dip followed by recovery, first fix such a level and a compact interval from the start through a point strictly below it. Delete \(0<s<m_0^2\) from the spin-two measure. The readings and first derivatives converge uniformly on this compact interval as \(m_0\downarrow0\), by the same bounded heat estimate. On a small closed neighborhood of the old crossing the derivative remains strictly negative and the endpoint signs persist. The earlier compact part remains above the level. Thus a first harmful contact survives for sufficiently small \(m_0>0\). This change of low masses preserves all the ultraviolet limits. The positive edge now forces \(P/V\to\infty\) as in §6.2, so A holds. This separates the failure of (12) from the truth of the tail statement even in the presence of the short-distance anomaly.


## 10. A two-height test requiring no derivative or mass filter

**PROVED · The most direct remaining target found here.** Use only the three odd marks of §5.2. Put \(V_{\rm tr}(r)\) for the spatially transverse part of \(V\), without the mass window and **without** the spin restoration factor in (41). In this section “tr” means transverse, not stress trace. Write \(V_{{\rm tr},+}[R]\) for the integral of \(V_{\rm tr}(5r/4)\) with the old weights. Then
\[
 \boxed{\qquad
  25 V_{{\rm tr},+}[R]\le V[R]\quad\Longrightarrow\quad
                           I[R]\ge V[R]/8 .\qquad}                \tag{54}
\]
In fact every bad annulus at this level requires a surviving transverse **norm** strictly greater than one fifth of the earlier full norm. The right side is the full prediction at height \(r/2\), the left uses height \(5r/8\) on the very same walls. Both heights are physical and rounded independently. The test can be made by subtracting the best spatial gradient at the farther height. There is no angular contact level to tune and the flow need not be monotone.

### 10.1 Why the constants work

From §5.2 the transverse kernel is \(4sq/3\) in spin two, zero in spin zero. Therefore by (32)–(33)
\[
 \begin{split}
 r^2 Q_L&=\tfrac54 d V_{\rm tr},\\
 I&=2V+\tfrac53(d-12)V_{\rm tr}+(7T_\Theta-16L)/9 .              \tag{55}
 \end{split}
\]
For example, the last two contributions in the second line have nonzero columns \(20s^2/3-160sq/9\) in spin two and \(7s^2+16sq/3\) in spin zero. The scalar remainder is positive. This step keeps the actual transverse norm, rather than replacing the full vector by a scalar of the same length.

The function \(F(r)=r^2 V_{\rm tr}(r)\) is itself a positive Laplace transform. Indeed its radial energy integral before multiplication by \(r^2\) uses a positive multiple of \(s(E^2-s)^{3/2}\,dE\). Integrate twice by parts for each \(s>0\). The function and first derivative vanish at the lower edge, and the second derivative of \((E^2-s)^{3/2}\) is \(3(2E^2-s)/\sqrt{E^2-s}\), nonnegative and locally integrable at that edge. There is no transverse null component. Use positivity to integrate in mass. For \(x\ge0\) the maximum of \((10-x)e^{x/4}\) occurs at 6. Hence
\[
 (12-d)V_{\rm tr}(r)=r^{-2}(10-d)F(r)
       \le 4e^{3/2}r^{-2}F(5r/4)
       =\tfrac{25}{4}e^{3/2} V_{\rm tr}(5r/4).
\]
One has \(e^{3/2}<9/2\) by summing terms through order four and bounding the rest by \(4/3\) times the fifth term (the subsequent ratios are at most \(1/4\)). Thus
\[
             I[R]\ \ge\ 2V[R]-\tfrac{375}8 V_{{\rm tr},+}[R].
\]
Substitution gives (54). In fact the slightly smaller coefficient \(125 e^{3/2}/12\) works. This is an estimate **away from** the Maxwell identity, with a definite price for the finite translation.

### 10.2 Exact finite spatial minimization, including the zero mode

**PROVED under the ordered interface of §1.** Let \(\Lambda\) be the spatial sites in the finite cube. At fixed walls \(D\) regard the three \(p^j_{n,y}\) as a vector array in \(y\in\Lambda\). Define
\[
 {\cal V}_{\epsilon}(n)=\mathbf E_D {1\over3|\Lambda|}
              \sum_{y,j}|p^j_{n,y}|^2,\qquad
 {\cal P}_{\epsilon}(n)=\mathbf E_D\min_{g:\Lambda\to\mathbb C}
          {1\over3|\Lambda|}\sum_{y,j}
            |p^j_{n,y}-(g(y+e_j)-g(y))|^2 .                       \tag{56}
\]
The minimizer may depend on **both** walls. It is unique with mean zero because the gradient kernel consists of constants. It is a fixed finite linear map of the data in that convention, hence measurable. Taking any trial \(g\) gives an upper bound in the direction needed. Insert (21) for every array and cancel the common factor \(T_H^{-2}\) against the wall law, rescaling \(g\) by \(T_H\) inside the minimum. Thus (56) is exactly a squared residual of marked Wilson kernels with the \(BKB\) spatial weights intact, all divided by the same \({\cal Z}\).

For \(2n\epsilon\to t>0\), \({\cal V}_\epsilon(n)\to V(t)\) and \({\cal P}_\epsilon(n)\to V_{\rm tr}(t)\) in the mesh then volume order, allowing iterated upper and lower limits. Here are details for the nonlocal minimum, since separated convergence alone should not be used as convergence of a sum over the whole box.

1. Take Fourier coefficients normalized by \(1/|\Lambda|\). The expectation of their vector outer products defines a positive matrix measure on the physical spatial frequencies \(p\) in the half-open cube \([-\pi/\epsilon,\pi/\epsilon)^3\). Its trace integrates to \(3{\cal V}_\epsilon\) by Parseval. The Fourier transform on lattice translates equals the matrix of glued pairs at those displacements, by spatial translation invariance. Its ordered limits on compact sets of displacements, rounded to the grid, are the continuum Fourier transform of the spatial measure with heat \(e^{-tE}d\Sigma\). Uniformity follows by the compact-set point estimates in §1, first at a sufficiently large fixed period, then along the refinement.
2. These measures are tight in the iterated limit. Average the trace of the transform over the displacement cube \([-\ell,\ell]^3\) on the grid and subtract its real part from the trace at zero. For small fixed \(\ell\) the limiting difference is arbitrarily small by continuity at zero. The multiplier subtracted from 1 is a product of normalized Dirichlet sums of absolute value at most one. With \(m=\lfloor\ell/\epsilon\rfloor\) each one is at most
\[
 \min\{1,\,[(2m+1)|\sin(\epsilon p_i/2)|]^{-1}\}
\]
in modulus, with the obvious convention at zero. Since \(|\sin(\epsilon p_i/2)|\ge\epsilon|p_i|/\pi\), the product has modulus at most \(1/2\) when \(\max|p_i|>2\pi/\ell\) and the mesh is sufficiently fine. Thus the tail mass is bounded by twice the difference. Positivity bounds all entry variations by the trace. Tightness allows rounded characters to be replaced by exact characters. Weak convergence now follows from uniqueness of Fourier transforms, or by approximating compactly supported continuous functions with trigonometric polynomials on a larger periodic cube and controlling the tails. These arguments are in iterated limits, since each tolerance requires only finitely many separated comparisons after the compact sets are fixed.
3. On a nonzero frequency the least-squares residual is orthogonal projection off the vector with entries \(e^{i\epsilon p_j}-1\). At zero it is identity. On compact annuli this matrix converges uniformly to \(\Pi\), and all the projection norms are at most one. The limiting measure gives zero mass to \(\mathbf p=0\) by the radial shell law. Cut off the small ball and the tails, pass on the compact annulus, then remove the cutoffs by the trace bound. This proves the stated limit including treatment of any finite-volume constant vector.

Thus (54) is the following precise Wilson question. With the original weights \(w_\ell\), can one make
\[
       25\sum_\ell w_\ell {\cal P}_\epsilon
              \big(\operatorname{round}(5r_\ell/(8\epsilon))\big)
       \ \le\ \sum_\ell w_\ell {\cal V}_\epsilon
              \big(\operatorname{round}(r_\ell/(2\epsilon))\big)    \tag{57}
\]
hold in the ordered limits on all late doublings? A vanishing additive error at each fixed physical annulus suffices before increasing the radius. A fixed positive slack at cutoff is unnecessary.

### 10.3 Testing the proposed bound

**PROVED · Controls.** In Maxwell, \(V_{\rm tr}/V=3/10\), by (55) and homogeneity. The ratio of the left side of (57) to the right tends to
\[
                     {15\over2}(4/5)^8>1 .
\]
In fact (57) fails at **all sufficiently short physical** doublings of the actual refinement under the Maxwell pair limit. To justify transferring this spatial projection, rescale the continuum momenta by \(r\) and the measures by \(r^8\). The transforms at each fixed scaled translation converge by MaxwellLimit.mixed, applied to the stress components at separated scaled points. Tightness follows as in step 2, now with a continuous cube average and its sinc factors. The limiting Maxwell spatial measure has no zero atom. Step 3 gives convergence of the transverse fraction. This proof works on the unselected law. Thus (57) cannot propagate directly from the short start. For the canonical massless scalar (55) and \(k_R=2/3\) give \(V_{\rm tr}/V=1/15\), which passes (57). Under a common positive mass edge \(m_*\), \(V_{\rm tr}(5r/4)\le e^{-m_*r/4}V(r)\), so (57) eventually holds.

**FAILED · Wilson estimate.** Choosing zero gradient, or bounding by the full later norm without the projection, gives at best the immediate bound \((4/5)^6 V(r)\) from §7.2. Even \(V_{\rm tr}\le3V/5\) from the exact shell coefficients leaves \(3(4/5)^6/5>1/25\). The optimal gradient itself misses the target at short physical scales as just shown. The change needed is therefore in a specific part of the propagated odd field at large physical distance. Neither the spatial minimization nor the common temporal convolution has established that change.


## 11. Acting on the farther prediction with the SU(2) weight

**PROVED · A bare Wilson identity and strict finite loss.** A further trial of (57) is possible for (29), rotated to each spatial component. One can remove the temporal plaquette from the mark exactly. At **every** \(\beta>0\) in a finite periodic cube of side \(2H\ge 4\) the optimal transverse residual \({\cal P}_\epsilon(n)\) of these bare marks is nonzero and strictly decreases as the integer height increases toward \(H/2\), for interior heights \(1\le n\le H/2\) when \(H\) is even. The result is for the full magnetic weight. There is no uniform rate in the proof.

### 11.1 An infinitesimal spatial change of variables

For each spatial site \(x\), direction \(j\), spatial \(b\ne j\), orientation \(\tau=\pm1\), and imaginary quaternion basis element \(a\in\{\mathbf i,\mathbf j,\mathbf k\}\), let \(D_{x,\tau b}^a\) differentiate the **oriented** link \(U_{\tau b}(x)\) by left multiplication by \(e^{ta}\). For a negative link this means right multiplication by \(e^{-ta}\) on the positive variable. Each derivative has zero Haar divergence. Use the spatial clover in (29), and define on a spatial slice
\[
 D_{x,j}=\tfrac14\sum_{b\ne j,\tau,a}\tau\,Q_{jb}^a(x)D_{x,\tau b}^a,\qquad
 {\mathscr L}_{x,j}=D_{x,j}-D_{x,j}^*=2D_{x,j}+\operatorname{div}D_{x,j}.
\]
The adjoint here is the formal product-Haar adjoint. The vector field is smooth and gauge equivariant because both the based curvature and the tangent generator transform by the adjoint at \(x\). In particular it acts on smooth gauge-invariant functions.

Drop the subscripts on \(D,{\mathscr L}\) momentarily. With \(D\) acting at the **initial** slice, the outgoing kernel of §3 is
\[
       T_o=B(DK)B=(D-D\log B)\,T .
\]
In the last expression \(D\log B\) multiplies. Indeed in the time-step integral the indicated spatial link occurs in just one temporal face. Orient that face as \(+0,\tau b\), so the last factor is the inverse of the varied link. Its scalar part has derivative \(\operatorname{Re}(-U_p a)=\operatorname{Im}_a U_p\). The exponential supplies \(\beta\), with exactly the weights in the outgoing part of (29). Orientation changes and cyclic changes of base of a single face preserve the scalar kernel. Differentiation under compact Haar integration is legitimate. The incoming part is the negative adjoint. Since \(D\log B\) is a real multiplier, the entire two-step mark and difference are
\[
 \begin{split}
       N_{x,j}&=T T_o-T_o^*T=T{\mathscr L}_{x,j}T,\\
       A_n&=T^n{\mathscr L}_{x,j}T^{H-n},\\
       A_n-A_{n+1}&=T^n[{\mathscr L}_{x,j},T]T^{H-n-1}.
 \end{split}                                                       \tag{58}
\]
This cancels a pair of drift terms, not the action. In particular with \(u,v\) slice configurations, integration by parts gives
\[
 [\mathscr L,T](u,v)=B(u)B(v)
 \left((\mathscr L_u+\mathscr L_v)K(u,v)
   -\beta\big(DS_{\rm sp}(u)+DS_{\rm sp}(v)\big)K(u,v)\right).       \tag{59}
\]
The second term is present with the same sign from both ends. These equations are kernel identities with smooth positive-length transfers on both sides as needed. They require no assumption of boundedness of \(\mathscr L\) on \(L^2\).

### 11.2 A transverse matrix element which cannot vanish at finite cutoff

Directly,
\[
 \operatorname{div}D_{x,j}
   ={3\over16}\sum_{b\ne j,\sigma,\tau}
          \sigma\,\big(1-\operatorname{Re}U_{\sigma j,\tau b}(x)\big).
                                                                    \tag{60}
\]
For each imaginary direction, differentiating its component of the based imaginary plaquette gives \(\operatorname{Im}_a(-U_p a)=-\operatorname{Re}U_p\). Only the faces ending with the varied inverse link occur. The factor \(\tau\) cancels the matching orientation in \(Q_{jb}\), and the sum of the signed constants vanishes. Here \(\operatorname{Re}\) means the scalar quaternion part.

Let \(\phi\) be a real normalized top eigenfunction of \(T\). It is smooth and strictly positive everywhere. Indeed the compact positive operator has positive top eigenvalue. Replacing a real maximizer by its absolute value cannot decrease its quadratic form and strictly increases it if both signs have positive measure, since the kernel is strictly positive. Its eigenfunction equation gives strict positivity and smoothness. A second orthogonal real maximizer would have to change sign, so the top eigenvalue \(t_0\) is simple. The operator is injective on the invariant space because \(B\) is invertible at fixed cutoff and all the temporal convolution eigenvalues on it are positive.

Take the forward spatial curl combination
\[
 {\mathscr L}_{\rm c}={\mathscr L}_{e_1,2}-{\mathscr L}_{0,2}
                         -{\mathscr L}_{e_2,1}+{\mathscr L}_{0,1}.
\]
At the configuration with just the positive link \((0,1)\) equal to \(-1\) and all other links 1, every \(Q_{jb}\) vanishes. In (60) the signed cost sums in the displayed order are \(0,0,2,8\). At either endpoint the two faces parallel to the link and extending to opposite sides along axis 2 cancel for \(j=2\). At \(e_2\) just one forward 1-face contains the link, and at zero four do. Thus
\[
             ({\mathscr L}_{\rm c}\phi)(U)=(9/8)\phi(U)\ne0 .
\]
By continuity and full support it is a nonzero vector. It is orthogonal to \(\phi\) by real skew symmetry. Hence some transfer eigenspace with \(0<t<t_0\) has nonzero projection of \({\mathscr L}_{\rm c}\phi\). A spatial gradient has zero forward curl, so this particular matrix element survives the minimization in (56). No appeal to the probability of sampling exactly this configuration is involved.

Finally by (58), Parseval in a real transfer eigenbasis and the denominator cancellation in (56), the residual has the form
\[
 {\cal P}_\epsilon(n)={1\over{\cal Z}}\sum_{i,k}
                      w_{ik} t_i^{2n}t_k^{2H-2n},\qquad
 w_{ik}={1\over3|\Lambda|}
  \left\|\Pi_{\rm lat}
        \big(\langle\phi_i,{\mathscr L}_{x,j}\phi_k\rangle\big)_{x,j}
  \right\|_{\ell^2}^2=w_{ki}.
\]
Here \(\Pi_{\rm lat}\) is the finite residual projection of (56). Skew symmetry gives the equality of weights. The sums converge by the smooth slab kernels. Pair the terms \(ik,ki\). Each is nonincreasing up to \(H/2\), since their sum apart from a nonnegative coefficient is
\(2(t_it_k)^H\cosh((H-2n)\log(t_i/t_k))\).
At least one term is strictly decreasing there by the identified matrix element. This proves the claim.

**FAILED · Size and matching.** The argument proves strict loss on the actual Wilson transfer for the chosen **bare** vector. It has no lower bound on the share of the norm in that transition, or on the physical energy difference. Strict loss also occurs for a continuum photon. Even a matched theorem of strict decrease would not prove (57). A proof using these bare formulas for the physical goal would additionally require separated-pair matching including the rotated vector and its spatial translates. Neither a small neighborhood near the center link nor an arbitrary conditional configuration has been taken as typical.


### 11.3 The two finite conclusions coexist in the same cube

**PROVED, conditional only on the fixed-box input of §3 for the Wilson approximation.** The bare transverse residual can decrease strictly, the ratio in (31) can cross downward and (57) can fail strictly, in **one and the same** fixed Wilson cube. In particular the strict transition found in §11.2 cannot be upgraded to (57) by an estimate that applies to all such cubes and all sufficiently large finite lattice windows at weak coupling.

First work in the infinite free lattice limit of §3. At fixed positive integer heights the spatial covariance of the vector of reflected clovers is absolutely summable on \(\mathbb Z^3\): each cross-position Wick term is a product of two displaced curl kernels of order \(O((1+|y|)^{-4})\) at large spatial displacement. The Fourier localization argument of §3.2 is uniform in direction (one may integrate by parts along a largest coordinate). There is no disconnected part by reflection. Thus the spatial matrix measure on the frequency torus has a continuous density, in particular no atom at zero. Its positivity also follows by taking limits of each finite translated Gram matrix. The finite-box projected reading tends to this infinite free lattice projected reading in the following precise sense. For any tolerance, fix a small ball about zero of small limiting trace mass. Bound the part of the integral there by a continuous majorant of the ball times the trace. Outside a slightly smaller ball use the continuous discrete gradient projection with a cutoff. Both continuous tests are uniformly approximable by trigonometric polynomials on the torus. The trace masses are bounded by the fixed-separation comparisons at zero shift. Thus finitely many translated pairs from §3.1 suffice to achieve the tolerance in a sufficiently large fixed cube for every sufficiently large \(\beta\). This argument does not interchange a sum over all sites with a fixed-list limit.

Next take the free lattice separations \(r\) large in steps. Under the scaling \(y\mapsto y/r\), momentum \(p\mapsto rp\), and multiplication of the matrix measure by \(r^8\), its transforms at bounded physical translations converge uniformly on compact sets to the Maxwell ones, up to the common bare normalization. Indeed the leading curl symbol in §3.2 gives \(T_{ij}^0=\delta_{ij}/2-2n_i n_j\) in direction \(n\), from differentiating \(1/(4|x|^2)\). The finite center offsets disappear in the leading term. Wick contraction of the two curls in each mark gives exactly the Maxwell vector pair. The scaled time component is bounded away from zero. Apply the tightness and projection argument of §10.2 with mesh \(1/r\) to these infinite free lattice measures. Thus in lattice units
\[
 \frac{{\cal P}_{\rm free}(5r/8)}{{\cal V}_{\rm free}(r/2)}
                    \longrightarrow \frac3{10}(4/5)^8>1/25
\]
along multiples of eight. This requires the squared norm, not the trace of a single inverted plaquette.

Use a fixed rational quadrature and take the common multiple \(L\) in the integer version of §3.3 large enough for this strict inequality at the finite list of nodes of both doublings. Choose \(N\) for **both** finite comparisons just described and (31), then take \(\beta\) large enough at that \(N\). The ratio of the sums in (57) violates the desired bound at the integer contact while the strict finite loss holds by §11.2. No lower bound on \(\epsilon(2H)\) or physical \(R\) persists when shrinking the mesh in this cube. This is the stopping control for the retained spatial weight trial.


## 12. Evidence and stopping decision

**CITED inputs.** The [source manifest](work/sources.sha256) identifies the supplied brief, declarations, notes and theorem sources used for the stated dependencies. The fixed-cube asymptotic, the ordered hierarchy, the shell law, ordinary VT and its curl variant have distinct roles. None was kernel-verified here. The fixed-cube control uses fundamental SU(2) and (29). Only the actual implementing labels enter the unconditional-in-stencil calculations of §§1–2, 4–10. All physical implications there remain conditional on their stated inputs.

**PROVED means a written argument with those inputs.** [Response.lean](work/Response.lean) is an **unrun** Mathlib draft for finite parts, including the two-draw subtraction, noncommutative mark algebra, shell polynomials, conditional window inequalities and constants. Lean was unavailable. No kernel result is claimed. In particular the analytic Ward and projection limits, the weak-cube analysis and the gap implications are not formal proofs in that file.

**Checks.** [Exact coefficient script](work/exact.py) evaluates the two tensor contractions on an angular rule with the exact second and fourth moments and checks the homogeneous polynomial coefficients. The [first run](work/exact-initial.log) stopped because the checker attempted to differentiate a bare \(s^2\) term outside its polynomial basis. I moved all such terms to the same side before differentiation using \((d-8)^2=(d-4)(d-12)+16\). The [corrected run](work/exact.log) passed. [Marks script](work/marks.py) and [log](work/marks.log) check the new transverse coefficients, the exponential majorant and a direct oriented-face enumeration of the center curl. Only exact rational bookkeeping was run, serially with thread settings of one, no BLAS calls or simulation. Peak memory was not measured. No independent referee or release replay. Changes are confined to this file and the listed files in work/. No repository or record edits, commits, external submissions, purchases or account changes.

**ARGUED · Stop.** The exact bridge has now been tried with the common spatial integration retained, both directly and through a skew spatial derivative of the SU(2) transfer. A short-distance sign supplies no estimate of the surviving transverse amplitude. Jensen on a shortened bridge provably overpays even for the physical labels. The fully optimized finite clover trial still admits the adverse fixed-cube behavior. Further iterations of these comparisons have no identified source of a physical gain. A new dynamical estimate such as (57) would justify reopening. It is sufficient, not a necessary condition for A. Its violation on a short annulus is expected and no numerical strong scale has been chosen.

RESULT: PROVED on paper the signed contact coefficient and finite cost, necessary spin-two and curl windows for a bad annulus, the one-fifth sufficient test, and strict bare Wilson loss compatible with a fixed-cube downward crossing. FAILED to prove A or a mass gap. The first unproved step on the new route is (57) for the actual implementing odd predictions on all late physical doublings of the unselected refinement. B remains open. No Lean kernel check.
