**Proposed expert prompt • David Brydges** (my choice of expert, in my own words)

> Start with the exact loss of dependence under heat flow. Keep the two copies coupled and exploit gauge symmetry before summing over links. A count of observed links loses the continuum scale, and a balanced comparator alone gives no upper bound on the information that survives. Find a volume-uniform estimate or isolate the precise positive cost still missing. Test every inference against the order of limits and the possibility of massless radiation.

# What survives a fixed heat observation of a Wilson row?

**ARGUED • Question selection.** I keep the Clay existence and gap question. The issue with this intermediate question is the inference one might hope to draw from it. Erasing the part of the row dependence visible through one channel could be a property of that channel even in a gapless theory. For the gap I would ask which local physical excitations can be detected with a controlled loss as the regulator is removed, and whether their correlations then decay exponentially in physical time with a common positive rate. For the present step I ask how much dependence can survive a fixed noise time per physical volume, including any collective effect of many weak observations. This is a meaningful test even without such a detection theorem. No paid or account-gated input is assumed.


**PROVED here, with the thermal count (1) conditional where used.** The fixed-time Wilson conclusion remains open. My strongest test is (26). If positive density survives, then on arbitrarily large physical boxes the ordinary Wilson law has exponentially many separated events, measured using only short closed walks and forgetting even the order of the time slices. The bound is uniform over earlier observation masks. A second route gives the explicit remaining cost (20)–(22) using only slow fluctuations of an operator on the unobserved torus. Section 7 proves disappearance of the signal for a free transverse field with arbitrarily small physical frequencies. No detection or gap theorem follows for SU(2).

## 1. Objects and evidence boundary

**CITED.** Paths below are relative to the staged lane `.claude/science/physics-loops/ym4d-hard-route-20261030` (owner pin `dc14c3b74`). Write Bld for `ym4d-fresh-attack-astra63/build.md`. Under `library/` write P, Pc for `next-plan-astra63.md` and its `-check.md`, W for `plan-F-astra63.md`, Rc for `plan-repair-F-fable-check.md`, S, Sc for `prior/openai-dec-methods-astra63.md` and its `-check.md`. I use W:510–545, Rc:15–25,89–109 and S:338–387,486–539, Sc:72–95,150–185 to locate questions and compare methods. I derive the comparisons used below. No unverified pressure, mixing or fixed-signal assertion from these files is an input.

**CITED, conditional setting.** Bld:8408–8427,8727–8754,8884–8894,8896–8933,8935–8986,8988–9015,9023–9047,18212–18224,34500–34520,52497–52507, P:46–57 and Pc:23–54,519–525. Take the reselected matching witness retaining the extra properties of Lemma 198. Choose an allowed tuning period at each refinement. No identification with arbitrary classical choice, another release, or an arbitrary trajectory in a band. Put \(d=d_N\), with mesh \(1/d\), \(\beta=\beta_N\asymp\log d\) on the selected run (Bld:45677–45684, Pc:361–362). The lattice is periodic with even compatible sides \(n,n,n,B\), \(n/d\to L,\ B/d\to t\). Its companion has literally twice the period at identical coupling and identical section. Use the common pressure, full lists and field extraction of (3459), with energy from the ground. I use the following upstream count only conditionally, without an audit of the construction,
\[
 M(s)=\operatorname{Tr}(T/\lambda_1)^s,\qquad
 \log M(s)\le C_Q(n/d)^3\quad(s,n\ge Qd).                  \tag{1}
\]
Here \(T\) is the physical Wilson transfer, \(\lambda_1=\|T\|\), and \(Q,C_Q\) are fixed. Where a shorter period is needed I take \(L,t>4Q\). There is no requirement to change the tuning or to extract another subsequence depending on the display.

**CHECKED by Claude Opus 5.5 in Pc:271–362,417–441,519–541, for P:268–412,479–490.** Use product probability Haar and action \(\beta\sum_p(1-\operatorname{ReTr}(U_p)/2)\). \(X,Y\) are the spatial rows at 0 and \(B/2\). Each positive link on \(Y\) is observed independently by round unit-\(S^3\) heat at time \(a\), generator \(\Delta\), yielding \(Z\). Set \(q=e^{-3a}\). Write \(D(a)=-\log A(a)\), with the two wirings in the question, and \(G=\log M\). Then
\[
 0\le D(a)\le 2 I(X;Z),\qquad
 D(0)=2G(B)-G(2B),\qquad
 D(a)=\int_a^\infty \partial_\tau\log A(\tau)\,d\tau .
\]
The integrand is nonnegative. With the prescribed limits the normalized zero-time cost is \(2\Pi(t)-\Pi(2t)/8\), \(\Pi(t)=t^4p_1(t)\), whenever taken on (3459). The factor on the second term comes from \((B/n)^3=(2B/n)^3/8\). No existence of a noisy pressure limit is assumed. The checked high-noise bound \(I\le C\,3n^3q^8\beta^{-2-1/512}\) makes the normalized cost vanish at \(q_B^8=\beta^{2+1/1024}B^{-3}\). At a fixed \(q>0\) its normalized right side grows. No result relying on the outside force estimate (3) is used.

**ARGUED • Choice of comparison.** S:(8),(10)–(11) puts the earlier observations into a paired weight. The insertion there is positive, but even for an isolated square the remaining components can change the covariance. Replacing it by the zero-pin covariance would require a proof. I instead bound the entire paired sum through a vector test of the observation, using time averaging on the ordinary Wilson torus.


## 2. A test on the unobserved four-dimensional torus

**PROVED below.** The comparison in this section does not require an auxiliary quadratic form. It underlies both the spectral test of §4 and the geometric one of §8. All Hilbert spaces can be taken real. All formulas until a limit is specified are on one finite lattice.

Let \(\mathbb P\) denote the four-dimensional Wilson probability, \(\mu\) its row law, and \(\nu\) the law of the reading. Write \(Y_s\) for the exact row at time \(s\). Define
\[
 S b(y)=\mathbb E[b(Z)\mid Y=y],\quad
 K g(x)=\mathbb E[g(Y)\mid X=x],\quad
 Jg=B^{-1}\sum_{s=0}^{B-1}g(Y_s).
\]
Here \(S\) may include a fresh row gauge before the heat. It will do so below. A change of all incident links by the row gauges leaves \(X\) unchanged and preserves the Wilson law. Thus \(KS\) is always the actual conditional expectation from the display to \(X\). In formulas \(S\) denotes the channel operator, distinct from the source file S. The time average is an operation on test functions in the proof. It uses no extra readings in the experiment.

### 2.1 Positivity gives an operator comparison

**PROVED.** On \(L^2(\mu)\)
\[
             0\le K^2\le K\le J^*J\le 1.                         \tag{2}
\]
In fact the one-step electric factors are positive kernels by expansion of \(\exp(\beta x\cdot y)\) on unit quaternions in tensor powers. The spatial half-weights are a congruence. The temporal link integrals insert the commuting orthogonal projection to invariants, by simultaneous gauge symmetry of the unprojected step. The projected operator \(T\) is compact, real self-adjoint and positive, with a strictly positive continuous kernel. These facts also give the transfer formula by multiplying the steps and integrating the common slices. Work with all its positive eigenvalues \(\lambda_i\), including multiplicity, with Haar-orthonormal real eigenfunctions \(\phi_i\). Positive powers in the traces below are trace class in the stated period range by Hilbert–Schmidt factorization. Put
\[
 c_i=\lambda_i^{B/2}/\sqrt{\operatorname{Tr}T^B},\quad
 w=\sum_i c_i^2\phi_i^2,\qquad \psi_i=\phi_i/\sqrt w .
\]
Two equal arcs give joint Haar density \(T^{B/2}(x,y)^2/\operatorname{Tr}T^B\) (pointwise square), so \(d\mu=w\,dx\) by Parseval, and the kernel of \(K\) relative to \(\mu\) is
\[
 f(x,y)=\left(\sum_i c_i\psi_i(x)\psi_i(y)\right)^2 .
\]
The unsquared expansion converges in \(L^2(\mu^2)\), hence the squares in \(L^1\). Each square of a partial sum is a positive semidefinite kernel by taking the tensor square. Thus \(K\) is positive, first on bounded tests and then by Markov contraction. This gives \(K^2\le K\).

For bounded row \(g\) and \(0<s<B\),
\[
 \mathbb E[g(Y_0)g(Y_s)]
   =\sum_{i,j}\frac{\lambda_i^{B-s}\lambda_j^s}{\operatorname{Tr}T^B}
         |\langle\phi_i,g\phi_j\rangle|^2
   \ \ge\ \langle g,Kg\rangle_\mu .
\]
Pair the two orders of \(i,j\) and use the arithmetic-geometric mean inequality. At zero lag use contraction. Average all lags by stationarity and extend by density. Jensen gives the last inequality of (2). This derivation is for the *unobserved* torus. No time-translation symmetry of a filtered posterior is invoked.

**PROVED.** There is a contraction \(U:L^2(\mathbb P)\to L^2(\mu)\), independent of the observation, with
\[
                         KS=UJS.                                  \tag{3}
\]
Define \(U(Jg)=Kg\), well defined and contractive by (2), extend by continuity and set it to zero on the orthogonal complement. It takes constants to constants and preserves centering. The factor \(U\) is important when counting slow directions. A slow direction orthogonal to every time average costs nothing.

### 2.2 How many singular values have to be paid for?

**PROVED.** Write \(m(x,z)\) for the kernel of \(KS\) relative to \(\nu\), hence the joint density relative to \(\mu\otimes\nu\). Let
\[
       H=\sum_i c_i=M(B/2)/\sqrt{M(B)} .
\]
Suppose \(KS\) is within operator norm \(\gamma\) of a map of rank at most \(r\ge1\). For any \(0<\delta<1/2\) put
\[
       e=2\delta + H\sqrt{\gamma/\delta}.
\]
Whenever \(e<1\),
\[
                  D(a)\le 2\log r-6\log(1-e).                     \tag{4}
\]
In particular \(\gamma=o_{N}(1)\) suffices to lose \(o_N(1)\) beyond \(2\log r\) at fixed \(L,t\) using (1). No rate in the opening volume is needed.

*Proof.* Set \(v(y)=(\sqrt{c_i}\psi_i(y))_i\), \(V(y)=v(y)\otimes v(y)\), \(W(z)=\mathbb E[V(Y)\mid Z=z]\) in the gauge-randomized experiment. Then
\[
 f(x,y)=\langle V(x),V(y)\rangle,\quad m(x,z)=\langle V(x),W(z)\rangle,\quad
 \int\|V\|\,d\mu=H,\quad\int\|W\|\,d\nu\le H .
\]
These are integrable Hilbert vectors by Tonelli, since \(\|V\|=\|v\|^2\). The tensor formula follows also by the partial sums above. Discard the rows with \(\|V\|>H/\delta\) and columns with \(\|W\|>H/\delta\), setting the kernel to zero there. Denote it by \(m_0\). The loss of joint mass is at most \(2\delta\) by the true marginals. Its trace norm as an operator is at most \(H^2/\delta\), by factoring through the two truncated vector kernels, each of squared Hilbert–Schmidt norm at most \(H^2/\delta\). Compression preserves the rank and error bounds on the approximating map. Thus all singular values of \(m_0\) after the first \(r\) are at most \(\gamma\) by the min-max principle. Their squared sum is at most \(\gamma H^2/\delta\).

Let \(P\) be the projection on the first at most \(r\) left singular vectors of \(m_0\) and \(h=\min(m_0,|Pm_0|)\) pointwise. The last bound and Cauchy–Schwarz give \(\int h\ge1-e\). For an orthonormal basis \(u_i\) of this projection,
\[
 \int\|h(\cdot,z)\|_2\,d\nu
 \le \int\|P m_0(\cdot,z)\|_2\,d\nu
 \le \int \Big(\sum_i |u_i(x)|^2\Big)^{1/2}\,d\mu(x)\le\sqrt r .
\]
The middle inequality is the vector triangle inequality and \(\int m_0(x,z)\,d\nu(z)\le1\). Hölder first in \(x\), then in \(z\), gives \(\int h\le(\int\sqrt h)^{2/3}(\int\|h(\cdot,z)\|_2\,d\nu)^{2/3}\). The affinity is the sum of fourth powers of the singular values of the kernel \(\sqrt m\) between the two probability spaces, by expanding the four integrals. It is at least \((\int\sqrt m)^4\) by testing on constants. This proves (4). If \(\gamma\to0\), first keep \(\delta\) fixed then send it to zero. The truncation is only in an inequality for the original affinity. In particular no uniform chi-squared bound or uniformly finite number of microscopic eigenvectors has been assumed. \(\square\)


## 3. A local metric that pays for *every* display test

**PROVED.** To estimate the time average in (3), we can use a quadratic form built from traces of closed walks and the unmodified fields. Neither the old reports nor a random choice of their locations enters that form. The proof works for *any deterministic mask* of links, with no change of constants. This will allow the use of the positive variance sum including its special weight on the old reports.

For a based nearest-neighbor closed walk \(w\) on the spatial torus let \(t_w(y)=\operatorname{ReTr}(y_w)/2\), with inverses on reversed steps. Include all walks, even with repetitions. Use the product round metric to identify vectors and covectors. Fix a sufficiently small \(\alpha>0\), say \(1/100\). With \(4\le h<n\), define the positive matrix \(G_y^{(h)}\) by
\[
 \langle \xi,G_y^{(h)}\xi\rangle =
  \sum_{4\le |w|\le h}\alpha^{|w|-4}|D_\xi t_w(y)|^2
                  + (6\alpha)^h|\xi|^2.                            \tag{5}
\]
The cutoff term ensures strict positivity, even on flat fields. We can take \(h=\lfloor n/2\rfloor\). The observation strength below is fixed independently of \(h,n,B,d,L,t\). It is also possible to use \(h\) increasing as slowly as desired.

For the detailed statement let \(0<p\le1\) be fixed. On any prescribed edge set \(E\) use the density
\[
                 r(u)=1+(k_a(u)-1)/p,
\]
where \(k_a\) is the prescribed heat density. Ignore other edges. Take \(a\) large and finite so \(q/p\) is below an absolute threshold depending on \(\alpha\), and \(1/2\le r\le3/2\). The original experiment uses \(p=1\) and all edges. The flagged experiment will take the inclusion probability to be \(p\). Write \(k^G_E(y,z)\) for the likelihood after the independent site gauges, \(\nu_E\) for its output marginal, and \(S_E\) for conditional averaging by this kernel.

**PROVED • Pointwise estimate.** With an absolute constant for the chosen \(\alpha\),
\[
 \boxed{\quad
 \langle\nabla S_E b,(G_y^{(h)})^{-1}\nabla S_E b\rangle
 \ \le\ C(q/p)^8\big(S_E b^2-(S_E b)^2\big)(y).\quad}             \tag{6}
\]
This holds simultaneously for all real \(b\in L^2(\nu_E)\). In particular it has no cardinality factor for the number of displayed links or the number of tests that could be chosen. The smallness on the right is not obtained by sending \(q\) to zero during refinement.

### 3.1 Trace expansion with a marked output edge

**PROVED.** In §3 only, write \(Z_E=k_E^G\) for the gauge integral. For every output edge \(e\in E\), the derivative \(\nabla_{z_e}\log Z_E\) is that of \(\log(Z_E/Z_{E\setminus\{e\}})\). The latter logarithm has an absolutely converging series in total harmonic degree \(j\ge4\). At degree \(j\), it can be represented by a polynomial in the individual \(t_w(y),t_{w'}(z)\). Its sum of absolute coefficients is at most \((Cq/p)^j\). All its edges are within graph distance \(j\) of \(e\), and in each monomial the total walk length on each row is at most \(j\).

*Proof.* The central heat series in P:355–360, checked in Pc:325–326, is
\[
 k_a(g)=1+\sum_{l\ge1}(l+1)e^{-l(l+2)a}U_l(\operatorname{Re}g).
\]
Here \(\operatorname{Re}g\) is the quaternion scalar part. Insert the variable \(u^l\) in degree \(l\). The coefficient norm of the ordinary polynomial \(U_l\) is at most \(3^l\) by the recurrence \(U_{l+1}=2xU_l-U_{l-1}\) with \(U_0=1,U_1=2x\). Since \(l(l+2)\ge3l\), the scalar coefficient cost on a used edge in degree \(l\) is at most \((Cq/p)^l\), including \(p^{-1}\).

Here are details ensuring that the gauge integrations do not introduce a factorial loss or an invariant other than closed traces. A power of the scalar part is a product of normalized defining traces. In each occurrence of an edge \(ij\) one may write the scalar part as \(\operatorname{Tr}(g_i y_{ij}g_j^{-1}z_{ij}^{-1})/2\). At a vertex of odd multiplicity the gauge integral is zero. At multiplicity \(2m\) use the following pairing rule. For \(g\) the defining matrix of a uniform unit quaternion, the expectation of \(2m\) entries \(g_{a_k b_k}\) equals
\[
 \frac{1}{(m+1)!}
  \sum_{\mathcal P}\prod_{\{k,l\}\in\mathcal P}
             \epsilon_{a_k a_l}\epsilon_{b_k b_l},\qquad
 \epsilon=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.                 \tag{7}
\]
To see this, multiply \(g\) by the independent radius of a standard four-dimensional real Gaussian. Its entries have the form \(z,w,-\bar w,\bar z\) in row order with independent real and imaginary parts of \(z,w\) of variance one. Their bilinear second moments are \(2\epsilon_{a c}\epsilon_{b d}\). The ordinary Gaussian pairing formula follows by expanding the exponential moment of linear forms. The \(2m\)-th moment of the radius is \(2^m(m+1)!\) by radial integration. The factors of two cancel.

An inverse entry is converted by \(g^{-1}=\epsilon^{-1}g^T\epsilon\). Thus the pairing at a vertex joins the \(y\) strands to \(y\) strands and the \(z\) strands to \(z\) strands. Following one strand from matrix to matrix closes a walk, since each end has just one partner. In index notation a join of an incoming and an outgoing end contracts by an identity up to sign, and a join of equal ends uses \(\epsilon\) or its inverse. Moving the latter along the next matrix uses \(\epsilon^{-1}A^T\epsilon=A^{-1}\), so it reverses the traversal. On returning to the starting orientation the two-index contractions give an ordinary trace up to sign. This proves the trace description also at repeated visits. The summed absolute scalar factors at a vertex are at most \(2^m\), since \((2m-1)!!/(m+1)!\le 2^m\) by bounding \(2j-1\le2j\). Each closed strand costs at most two to normalize the trace. There are at most \(j\) such strands on either row at total degree \(j\). Thus all costs are exponential in \(j\).

Expand \(Z_E\) in sets of used edges (each supplied by \(r-1\)). Components disjoint in vertices factor. Components with a leaf vanish exactly by integrating at the leaf, since every positive harmonic has integral zero. Drop these zero components *before* assigning the trace polynomials. For each connected component choose its polynomial by the rule above, independent of any larger ambient graph. Work in the commutative algebra of absolutely summable power series in formal trace variables with norm the sum of absolute coefficients, using the same variable for the same walk. Multiplication is submultiplicative. At \(|u|\le c p/q\) a component of \(m\) edges has norm at most \((C'c)^m\) for small \(c\), by summing the geometric series for the positive degrees separately on its edges. One can equivalently use the absolute series norm with \(u\) itself weighted by \(cp/q\).

For clarity, apply vertex deletion in this algebra, as in the scalar argument P:370–377, Pc:329–335. If the maximum degree is six there are at most \(6^{2m}\) connected \(m\)-edge sets through a vertex, by traversing doubled edges. In \(Z_H/Z_{H-v}\) the empty choice contributes one. A component through \(v\) costs also \(Z_{H-V(\mathrm{component})}/Z_{H-v}\), bounded by \(2^m\) if all smaller vertex deletion ratios are within \(1/2\) of one. Inverses use the geometric series. Choosing \(c\) so that the geometric sum over \(m\ge1\) is at most \(1/2\) proves the induction. Delete a common endpoint of \(e\) in both graphs. The logarithm of the edge ratio is a difference of two logarithms of such vertex ratios, hence has bounded norm by the logarithmic series. This gives the asserted coefficient estimate. Keeping separate degree variables on the edges shows that only connected supports containing \(e\) contribute. In fact, restrict first to a proposed support by setting all other variables to zero. Other components cancel in the ratio, and this argument holds in the formal algebra because we fixed the component representatives. There are no surviving components below degree four on the tori used here. Length bounds add under multiplication. On actual group elements the power series at \(u=1\) give the real log ratio by positivity and continuity from \(u=0\) (or exponentiate the series). Differentiating in either field through any fixed number of derivatives is justified by the geometric bound with polynomial length factors. \(\square\)


**PROVED • Normalization cross-check.** A separate check of (7) comes from taking \(m\) copies each of \(g_{11}\) and \(g_{22}\). Only the \(m!\) cross matchings contribute, giving \(1/(m+1)\). In polar coordinates in the two complex planes, \(|g_{11}|^2\) is uniform on \([0,1]\), since the two independent squared Gaussian radii have proportional densities \(e^{-s/2}\) and their ratio to their sum is uniform by changing variables to that sum and ratio. Thus its \(m\)-th moment is \(1/(m+1)\). The extra denominator \(2^m\) in an initial draft would give the wrong moment already for \(m=1\).

### 3.2 From local walks to Hilbert-space bounds

**PROVED.** Let \(D_\xi\) act on the input. For the scalar \(F(z)=D_\xi\log Z_E(y,z)\), the series just proved gives
\[
 |\nabla_{z_e}F|\le
 \sum_{j\ge4} j^2(Cq/p)^j
 \max_{\substack{|w|\le j\\w\text{ in the } j\text{-neighborhood of }e}}
                      |D_\xi t_w(y)| .                              \tag{8}
\]
Indeed a differentiated normalized trace costs at most the number of occurrences of the edge, by the unit quaternion product rule. The two product differentiations cost at most \(j^2\). Traces of walks shorter than four are constant. Square by Cauchy–Schwarz with summable weights \(2^{-(j-4)}\), replace each squared maximum by the sum, and sum over \(e\). For any fixed walk of length at most \(j\) the number of relevant \(e\)'s is at most \(C(j+1)^3\) by using its basepoint. After factoring out \((q/p)^8\), choose \(q/p\) sufficiently small that the remaining tail from \(j\ge l\) is bounded by \(C\alpha^{l-4}\) for every \(l\ge4\). The same argument works for any smaller fixed \(\alpha\). It follows that
\[
 \sum_{e\in E}|\nabla_{z_e}F|^2
 \ \le\ C(q/p)^8\sum_{w:\,|w|\ge4}\alpha^{|w|-4}|D_\xi t_w|^2 .
\]
For use in this display choose the geometric tail with \(\alpha/2\) in place of \(\alpha\). The part above \(h\) is then bounded by \(C(q/p)^8(6\alpha)^h|\xi|^2\). Indeed for length \(l\), the squared walk derivative is at most \(l\sum_{i\in w}|\xi_i|^2\), counting traversals. A specified edge occurs at most \(2l6^{l-1}\) times over the based walks, by fixing the position and direction of that step. The polynomial factor is absorbed by \(2^{-l}\). This also proves \(G_y^{(h)}\le C I\) uniformly.

The law with density \(Z_E(y,z)\) is the gauge average on the **output** of the product \(r(z_e y_e^{-1})\), by bi-invariance. Both \(Z_E\) and its input derivative are invariant under output gauges, so \(F\) has the same variance as for that product. Its mean is zero by normalization. The product has a Poincaré constant bounded independently of dimension. On one sphere this follows by comparing the squared error about the Haar mean and the Dirichlet integral with Haar using \(1/2\le r\le3/2\), and the ordinary sphere inequality (first positive eigenvalue three). For the product, successively condition out coordinates, applying the single-coordinate bound and Jensen to the remaining derivatives. Thus
\[
 \mathbb E_{Z_E(y,\cdot)} F^2
                  \le C(q/p)^8\langle \xi,G_y^{(h)}\xi\rangle .
\]
Differentiating \(S_E b\) gives the covariance of \(b\) with \(F\). Cauchy–Schwarz and duality for the positive matrix prove (6). All finite-size likelihoods are smooth and bounded above and below by positive constants at that size, so the differentiations apply also by approximation in \(L^2(\nu_E)\). This proof uses no conditional comparison of the Wilson posterior to the prior. \(\square\)

**PROVED • Size in the Wilson law.** For \(h\le n/2\) the mean diagonal of \(G^{(h)}\) is at most \(C/\beta+(6\alpha)^h\) per unit link direction. In fact a closed walk of length \(l<n\) lifts to a closed walk in the lattice. Sort steps by axes, interchanging adjacent steps of different axes at most \(l^2\) times. What remains backtracks to the identity. Each interchange changes the product by a plaquette chord in norm. The one-face estimate Pc:277–283 gives \(\|1-y_w\|_{L^2(\mu)}\le C l^2/\sqrt\beta\). The derivative of the scalar part on the unit sphere is bounded in norm by the chord to one. Thus each unit-link derivative has squared expectation at most \(C l^6/\beta\), and the previous walk count is summable with the geometric weight. There is **no** inference here about the maximum realized diagonal. This is one reason to use the matrix in (5) itself.

**PROVED • Center changes.** Reversing the signs of all row links crossing a chosen periodic coordinate seam leaves each walk of length \(<n\) unchanged. In the marked-edge series of §3.1 only terms with \(j\ge n\) can distinguish a seam flip. Telescope \(\log Z_E\) by adding edges in any fixed order. Uniformly in \(y,z,E\), the log likelihood changes by at most \(C n^3 e^{-c n}\) under any combination of the three flips. In the four-dimensional Wilson measure apply the same flip on every time slice. Each plaquette has even intersection parity with the seam, so this preserves the law and its transfer, with the single-slice flip commuting with \(T\). Consequently one can average the *input of the display* over the eight flips at a cost at most \(2 C n^3 e^{-cn}\) in \(D(a)\). Indeed the joint densities before and after averaging are within the likelihood ratio bounds by integration, and the four square roots multiply the logs by two. In particular in a simultaneous eigenbasis for \(T\) and the commuting involutions, the averaged likelihood has zero matrix elements between unlike center characters, by changing variables under a distinguishing flip. This removes their cross terms in the display, keeping all within-character terms and the original thermal weights. It does not delete any sector from the trace, or assert independence of the sector weights. This is an unconditional fixed-signal loss even on the full displayed row.


## 4. Separating fast and slow fluctuations without pinning links

**PROVED.** The following auxiliary operator is defined without any observed links. Use the choice \(h=\lfloor n/2\rfloor\) in (5) unless indicated otherwise. Write \(Y_s\) also for the spatial links at layer \(s\) when differentiating on the full lattice. On the smooth functions of the four-dimensional field take the form
\[
 {\cal E}(f)=\int\left[
  \sum_s\left\langle\nabla_{Y_s} f,(G_{Y_s}^{(h)})^{-1}
                                          \nabla_{Y_s} f\right\rangle
                   +\sum_{\text{temporal links }e}|\nabla_e f|^2
                         \right]\,d\mathbb P .                      \tag{9}
\]
Call its nonnegative self-adjoint operator \({\cal L}\). At fixed lattice this is just the weighted divergence operator with the indicated matrix and Wilson density, with the sign chosen for positivity. The compact connected product manifold has a smooth strictly positive density and the matrix has upper and lower ellipticity bounds at that size by (5). Its closed form has the ordinary first Sobolev domain, compact embedding in \(L^2\), and constants as its entire null space. Equivalently use the compact Green operator for \(1+{\cal L}\) given by Riesz representation and compact Sobolev embedding. The finite-lattice ellipticity bounds need not be uniform. The temporal coefficient could be any positive constant since \(JS_E b\) does not depend on temporal links. The operator is **not** the physical Hamiltonian.

Let \(\mathcal H_+\) be the subspace invariant under gauge transformations, time translations and the three global spatial center flips. The form is invariant under these symmetries by (5) and the round metric. Set
\[
 P_R={\bf1}_{(0,R/B]}({\cal L})\big|_{\mathcal H_+}
\]
extended by zero on the orthogonal complement. These are the slow directions used below. They have no constant component. Average \(S_E\) over the input flips to get \(S_E^+\), with the same output law. From (6), using convexity, stationarity and invariance of the form under the flips,
\[
 {\cal E}(JS_E^+ b)\le \frac{C(q/p)^8}{B}\|b\|_{L^2(\nu_E)}^2,\qquad
 \|(I-{\bf P}_1-P_R)JS_E^+\|_{\rm op}
                        \le C(q/p)^4 R^{-1/2} .                   \tag{10}
\]
Here \({\bf P}_1\) projects on constants. Indeed every spatial row hits just one summand of the time average, giving \(B/B^2\) in the form. The image belongs to \(\mathcal H_+\), giving the second inequality by the spectral theorem. In particular the estimate works even for an output test selected with knowledge of the entire law.

**PROVED • A contraction keeping the paired calculation.** Use the Hilbert space \(\mathcal H\) of square-summable real matrices and the vectors \(V\) from §2.2. Define
\[
 \mathcal Vg=\int V(y)g(y)\,d\mu(y),\qquad
             U_0(Jg)=\mathcal Vg,\qquad
             {\bf c}=\mathcal V1=(c_i\delta_{ij})_{ij}.
\]
For bounded \(g\), \(\|\mathcal Vg\|^2=\langle g,Kg\rangle\) by the tensor formula. Thus by (2) both maps extend to contractions, \(U_0\) set to zero on the complement of the closed range span of \(J\). In particular \(\mathcal V^*\mathcal V=K\), \(\|{\bf c}\|=1\) and \(U_0^*{\bf c}=1\). The earlier \(U\) in (3) is \(\mathcal V^* U_0\). The adjoint vectors of \(U_0\) are completely specified by ordinary, *unobserved* correlations. For a matrix unit \(e_{ij}\), for example,
\[
 U_0^*e_{ij}=J(J^*J)^{-1}(\sqrt{c_i c_j}\,\psi_i\psi_j).          \tag{11}
\]
Indeed all lags in §2.1 have nonnegative quadratic forms. The zero lag alone gives \(J^*J\ge I/B\). The product on the right belongs to \(L^2(\mu)\) at finite lattice since \(w\ge c_i^2\phi_i^2\) for each positive mode. Testing against \(Jg\) proves (11).

For an integer \(k\ge1\), let \(P_k^{\rm mat}\) keep the entries \(i,j\le k\) with positive eigenvalues, using an orthonormal eigenbasis also diagonalizing the flips. Define the following number, with no noise parameter, posterior, or prescribed display,
\[
 \boxed{\quad
  \mathcal T_N(k,R)=\sum_{i,j\le k}\|P_R U_0^*e_{ij}\|_{L^2(\mathbb P)}^2 .
       \quad}                                                       \tag{12}
\]
One may use arbitrary orthonormal choices within remaining ties. The estimates hold for each choice. Terms of unlike center characters vanish by symmetry. This is a weighted count. It is at most \(\min(k^2,\operatorname{rank}P_R)\), and it charges nothing for directions not seen by the indicated vectors.

**PROVED • Uniform remainder.** Let \(W_E(z)=\mathbb E[V(Y)\mid Z_E=z]\) for the gauge-randomized channel **before** the additional flip average. It is the vector kernel of \(\mathcal V S_E\) relative to \(\nu_E\). Write \(W_E^0(z)\) for the vector kernel of
\[
             P_k^{\rm mat}U_0({\bf P}_1+P_R)JS_E^+ .               \tag{13}
\]
Use the same \(\nu_E\). The superscript denotes a truncation in this proof. Then, for every mask,
\[
 \begin{split}
  \int\|W_E-W_E^0\|\,d\nu_E
       &\le \epsilon_N(k,R)
         := C H n^3 e^{-cn}
             +\sqrt{2H/k}\, M(B/4)+ C k(q/p)^4/\sqrt R,\\
  \int\|W_E^0\|^2\,d\nu_E&\le 1+\mathcal T_N(k,R).
 \end{split}                                                     \tag{14}
\]
To prove the first term, replacing the likelihood by its flip average changes it relatively by \(O(n^3e^{-cn})\) by §3.2. Integrate against \(\|V\|\) and use the identical output law. For the second term, at input \(y\), write \(v=v_{\le k}+v_{>k}\). The squared norm of the tensor tail is at most \(2\|v\|^2\|v_{>k}\|^2\), by expanding the two squares. Its mean norm is at most \(\sqrt{2H\sum_{i>k}c_i}\). By decreasing order,
\[
   \sum_{i>k}c_i\le \frac{(\sum_i\sqrt{c_i})^2}{k}
                   \le M(B/4)^2/k .
\]
Conditional averaging cannot increase the integrated norm. For the third term, after \(P_k^{\rm mat}\) the discarded operator has rank at most \(k^2\) and operator norm as in (10). Its Hilbert–Schmidt norm bounds the integrated norm of its kernel by Cauchy–Schwarz. Finally the two summands in (13) act on orthogonal domain spaces (constant tests and their orthogonal complement). The first has squared Hilbert–Schmidt norm at most one. The second has squared norm at most \(\|P_k^{\rm mat}U_0P_R\|_{\rm HS}^2=\mathcal T_N(k,R)\), since \(JS_E^+\) is contractive. This proves (14). In particular no sum over possible old pin configurations appears. \(\square\)


## 5. The paired variance with all earlier reports still present

**PROVED.** The same unobserved number bounds the positive sum suggested at S:486–539. Here is the full comparison including its direction. Put
\[
       J_E^{\rm pair}=\int\|W_E\|\,d\nu_E,\qquad
       F_E=2\log J_E^{\rm pair}.
\]
This scalar \(J_E^{\rm pair}\) is distinct from the time-averaging map \(J\). The diagonal of the density of independent channel reports on \(X,Y\), relative to \(\nu_E^2\), is \(\|W_E(z)\|^2\), since the off-diagonal kernel is \(\langle W_E(z),W_E(z')\rangle\). This follows by integrating the two likelihoods against \(f\) in §2.2. Also \(\langle{\bf c},W_E\rangle=1\) since \(\langle{\bf c},V\rangle=w/w=1\). In particular \(1\le J_E^{\rm pair}\le H\). From (14)
\[
     J_E^{\rm pair}\le \sqrt{1+\mathcal T_N(k,R)}+\epsilon_N(k,R).
                                                                    \tag{15}
\]
If \(m_E\) is the true joint density relative to \(\mu\otimes\nu_E\), its column is \(\mathcal V^*W_E(z)\), hence its squared \(L^2(\mu)\) norm is at most \(\|W_E(z)\|^2\). Log Jensen under that column, then under \(\nu_E\), proves \(I(X;Z_E)\le F_E\). In particular
\[
              D(a)\le 2\,\mathbb E_{E_p}F_{E_p}.                  \tag{16}
\]
Indeed mark each link independently with probability \(p\), use \(r\) on the marked set and fresh Haar elsewhere. The coinwise mixture is \(k_a\). Revealing the independent mask can only increase information by the chain rule, and the other outputs conditional on it are independent Haar. The row gauge is permissible as before. The case \(p=1\) requires no marks.

For \(E\) excluding \(e\), condition both channel reports on \(E\) to have the same values \(u\), using the positive continuous density. Equivalently tilt the two exact rows by their product of likelihoods at \(u\), with independent channel randomness, and normalize. One can use raw link likelihoods for this computation by separate row gauges in the original law. Use \(f_v(y)=r(v y_e^{-1})\), and write \(q_u(v)\) for its expectation on \(Y\) in this paired tilt, \(Q_u(v,v')\) for the expectation of \(f_v(X) f_{v'}(Y)\). Define
\[
 B_e(E,u)=\int[Q_u(v,v)-q_u(v)^2]\,dv,\qquad
       d\omega_E(u)=\frac{\|W_E(u)\|\,d\nu_E(u)}{J_E^{\rm pair}} .
\]
The tilted two-row form is positive semidefinite by (2) applied with identical multipliers on the two rows. Cauchy–Schwarz with the constant in this tilted form gives \(Q_u(v,v)\ge q_u(v)^2\). For \(4\mid B\) this difference is the variance of the conditional mean given the two intervening quarter rows, since the bridges are then conditionally independent and identical after reflection. Positivity for even \(B\) needs no quarter-row assumption.

Let \(c_-=1/2,\ c_+=3/2\). Factoring the pair density on its diagonal with respect to product Haar gives
\[
 \frac{J_{E+e}^{\rm pair}}{J_E^{\rm pair}}
       =\mathbb E_{\omega_E}\int\sqrt{Q_u(v,v)}\,dv.
\]
In fact the Haar diagonal square root on \(E\) is \(\|W_E(u)\|\,d\nu_E/du\). Both \(q_u\) and \(\sqrt{Q_u(v,v)}\) lie in \([c_-,c_+]\). Subtract \(1=\int q_u\), rationalize the square root and use \((x-1)/x\le\log x\le x-1\) for \(1\le x\le c_+\). This proves
\[
 \frac{\mathbb E_{\omega_E}B_e}{c_+^2}
 \le F_{E+e}-F_E\le \frac{\mathbb E_{\omega_E}B_e}{c_-}.
\]
For the product mask \(E_\theta^{(e)}\) on the other edges, define
\[
 \mathfrak V_p=\sum_e\int_0^p
          \mathbb E_{E_\theta^{(e)}}\mathbb E_{\omega_E} B_e(E,u)\,d\theta .
\]
Differentiation of the finite multilinear expectation of \(F_E\) in all inclusion probabilities, followed by integration on the diagonal from zero to \(p\), sums exactly the displayed increments since \(F_\varnothing=0\). Consequently
\[
 \boxed{\quad
 \frac{\mathfrak V_p}{c_+^2}
 \le \mathbb E F_{E_p}
 \le \min\left\{\frac{\mathfrak V_p}{c_-},\,
          2\log\left(\sqrt{1+\mathcal T_N(k,R)}+\epsilon_N(k,R)\right)\right\}.
 \quad}                                                            \tag{17}
\]
Thus (12) controls **all** component shapes and representation indices together. In particular a bound from (17) applies to the isolated-square contribution with arbitrary disjoint old components as well. It would be incorrect to put the unobserved Wilson covariance in the paired increment itself. The ordinary law enters through the time-average operator and the integrated norm in (14).

**PROVED • A direct check at an isolated square.** If the new edge closes a four-cycle with no other incident marked edges, the old three edges are a tree. Their readings have Haar law on both rows after the gauge integral and their old factor is one. For fixed old values, denote the square of output links by \(V_\square\) (its holonomy) and the exact one by \(U_\square\). Integrating the three nonroot gauges convolves the four central errors. The remaining conjugation at the root turns the character of the product into the product of the two characters divided by the dimension, by averaging the representation matrix and taking its trace. Thus the added density on each row is
\[
 1+\sum_{j\ge1}\left(e^{-j(j+2)a}/p\right)^4
                  \chi_j(U_\square)\chi_j(V_\square),
\]
where \(\chi_j\) has dimension \(j+1\). The other marked components still supply their full tilt. Since \(V_\square\) is Haar as the last report varies, character orthogonality gives \(B_e\) as the sum of the paired character covariances with multipliers \((e^{-j(j+2)a}/p)^8\). This also follows by Schur orthogonality in the heat series of §3. The absolutely convergent sum has nonnegative terms by the same tilted form. No inference from this single shape to a bound on other components is needed for (17).


## 6. The physical limit and an explicit remaining affinity

**PROVED conditional only on (1) for uniformity in refinement.** Put \(V_L=L^3\), \(u_L=(C_Q+1)V_L\), and choose
\[
          k_L=\lceil e^{16u_L}\rceil,\qquad R_L=e^{48u_L}.
\]
These constants are large. They do not depend on the mesh or on \(t\). If \(B/4\) is fractional, use spectral powers and bound the count by that at \(\lfloor B/4\rfloor\), eventually in range since \(t>4Q\). In (14) the first error goes to zero at each fixed \(L,t\), and
\[
 \limsup_N\epsilon_N(k_L,R_L)
       \le \sqrt 2\,e^{(3/2)C_Q V_L-8u_L}+C'e^{-8u_L}
       \le C'' e^{-(13/2)C_Q V_L-8V_L}.                           \tag{18}
\]
This uses \(H\le M(B/2)\) and the count at \(B/4\). Write \(\mathcal T_N=\mathcal T_N(k_L,R_L)\). For the original question, and for any one fixed \(p\) with \(a\) chosen in range, (16)–(18) imply
\[
 \boxed{
 \begin{aligned}
  \limsup_L\limsup_N (B/n)^3D(a)
     &\le 2\limsup_L(t/L)^3\limsup_N\log(1+\mathcal T_N),\\
  \limsup_L\limsup_N(B/n)^3\mathfrak V_p
     &\le c_+^2\limsup_L(t/L)^3\limsup_N\log(1+\mathcal T_N).
 \end{aligned}}                                                     \tag{19}
\]
All inner limits are at fixed physical lengths, using \(B/n\to t/L\). The errors in the logarithms are bounded by constants times (18). The uniformity in the deterministic masks in (14) avoids any exchange of a supremum with a nonuniform limit. In particular it would suffice to prove a subexponential weighted count in (12), for each sufficiently large fixed \(t\). No observation variables enter that question. The cruder ordinary eigenvalue count would also suffice, with no claim that it is necessary. I have not derived either estimate from (1). The operator in (9) depends on the choice of local metric, and its spectrum cannot be replaced by that of \(T\).

**PROVED • Equivalence with a residual, without asking for the stronger sufficient condition.** Here take \(p=1\), \(E\) the full row, at any fixed \(a\) in range. Form \(W_E^0\) by (13) with the above cutoffs. Define
\[
 \begin{split}
   m^0(x,z)&=(\mathcal V^* W_E^0(z))(x),\qquad
   b^0=\int (m^0)_+\,d\mu\,d\nu,\\
   m^{\rm rem}&=(m^0)_+/b^0,\\
   D^{\rm rem}(a)&=-\log\int
       \sqrt{m^{\rm rem}(x,z)m^{\rm rem}(x',z')m^{\rm rem}(x',z)m^{\rm rem}(x,z')}
                \,d\mu^2\,d\nu^2 .
 \end{split}                                                       \tag{20}
\]
Use the density one if \(b^0=0\). The true joint density \(m\) is \(\mathcal V^*W_E\) columnwise. By contraction into \(L^2(\mu)\), then into \(L^1(\mu)\), \(\|m-m^0\|_1\le\epsilon_N\). Positive part cannot increase the error and normalization costs at most that much again. For two probability densities at distance \(\eta\) in \(L^1\), the square roots are within \(\sqrt\eta\) in \(L^2\). The tensor squares differ by at most \(2\sqrt\eta\) there by telescoping. The wiring exchange is an isometry, so the two affinities differ by at most \(4\sqrt\eta\). In particular the absolute affinity error in (20) is at most \(4\sqrt{2\epsilon_N}\). The exact affinity is at least \(\exp(-D(0))\ge\exp(-2C_Q(n/d)^3)\) by monotonicity and (1). Thus after the inner upper limit its **relative** error is at most
\[
             C e^{-(5/4)C_Q V_L-4V_L}.
\]
For sufficiently large \(L\) and then sufficiently fine \(N\) this is small enough to use \(|\log(1+s)|\le2|s|\) for \(|s|\le1/2\). In particular
\[
 \boxed{\quad \limsup_L\limsup_N |D(a)-D^{\rm rem}(a)|=0.\quad}      \tag{21}
\]
This holds even before spatial normalization. The normalized costs have identical iterated upper limits. It follows also that the doubled-period cost is \(\int_0^a\partial_\tau\log A(\tau)\,d\tau+D^{\rm rem}(a)\) up to a vanishing absolute error in this order. The error in this last comparison has no assigned sign.

**PROVED • What was discarded.** At any fixed physical \(L,t\), the contribution of the part above \(R/B\) in (10) to the integrated kernel error on \(k^2\) entries is at most \(Ck(q/p)^4/\sqrt R\). In particular it vanishes for fixed \(k\) and any \(R\to\infty\) on refinement. In (18) both \(R_L\) and \(k_L\) may instead be kept fixed throughout refinement. Thus in the exact density formula (21) only a projection at rates \(\le R_L/B\) of the unobserved four-dimensional operator remains, followed by the specified finite matrix of size independent of the mesh. Neither (10) nor (21) shifts the noise time with the mesh. One may take \(k\to\infty\), \(R/k^2\to\infty\) during refinement to get (21) at fixed aspect alone. These claims concern the errors. They give no positive lower bound on how much cost has been removed.

**ARGUED • First missing estimate.** At one common \(a\) it remains to prove
\[
           \limsup_{L\to\infty}(t/L)^3\limsup_N D^{\rm rem}(a)=0
              \quad\text{for every sufficiently large fixed }t.    \tag{22}
\]
By (21) and monotonicity this is an equivalent residual for the existence question. The sufficient test in (19) would do more, by paying even for the entire positive sum. The first unsupplied estimate on that route is vanishing density of \(\log(1+\mathcal T_N)\). For example the elementary \(\mathcal T_N\le k_L^2\) still gives a logarithm of order \(L^3\) in the bound. A small expected diagonal of (5) does not imply an inverse spectral estimate for (9). An order-one transition between two broad regions of configuration space can be slow even when all the local derivatives in one region are small. I do not infer (22) from local smallness, from finite rank at each \(L\), or from an unproved mixing time of an auxiliary process.


## 7. Tests of the physical meaning

### 7.1 A massless comparator on which the fixed-signal test succeeds

**PROVED • Free transverse field only.** There is a useful way to test the scale in (10) without assuming anything about the unknown Wilson spectrum. On the same periodic mesh take a real spatial one-form \(A_s\) on each time slice, constrained to be divergence free and of zero spatial mean. Use Lebesgue measure on this linear space with probability density proportional to
\[
   \exp\left\{-\frac{\beta}{2}
       \sum_s\left(\|A_{s+1}-A_s\|^2+\|d_{\rm sp}A_s\|^2\right)\right\}.
                                                                    \tag{23}
\]
Here \(d_{\rm sp}\) is spatial lattice curl, and \(\beta\) can be any sequence bounded below by a positive constant. This is the noncompact free transverse Maxwell oscillator model with the spatial zero mode omitted, in a specified embedding for observation. Embed the spatial links as \(y_e=\exp(\mathbf i A_e)\) for a fixed unit imaginary quaternion, apply independent Haar site gauges and the same link heat as in the question. The first row may reveal the *whole* exact transverse vector. An exact embedded and independently gauge-randomized first row is a further channel and only decreases the affinity cost, by Cauchy–Schwarz under the common channel applied to both wirings.

Here \(D(a)\to0\) even at fixed \(L,t>0\) for one finite \(a\) chosen as in §3. The bound applies also to the positive sum with a fixed mask parameter in range. In the paired calculation keep the independent vertex gauges as additional latent variables on each slice. Their transfer is the projection on constants, leaving all positive eigenvalues and the conditional likelihood averaged over gauges in the tensor formula unchanged. Thus the raw tilted calculation in §5 applies also here. Yet there is no uniform positive limiting excitation energy.

*Proof of the transfer and count.* Spatial Fourier transformation on this real space gives two polarizations at each nonzero momentum \(k\) with
\[
    D_k=4\sum_i\sin^2(\pi k_i/n),\qquad
        2(\cosh\omega_k-1)=D_k .
\]
Indeed the curl symbol is exterior product by \(z_i=e^{2\pi i k_i/n}-1\) and has square norm \(D_k\) on the orthogonal complement of \(z\). Complex-conjugate pairs of momenta together count the same real dimension as the formal complex sum, and self-conjugate momenta have real bases. One oscillator step is a positive symmetric Gaussian kernel with exponent
\[
       -\tfrac{\beta}{2}\big[\cosh\omega(x^2+y^2)-2xy\big].
\]
Its ground function is proportional to \(\exp(-\beta\sinh\omega\,x^2/2)\), by completing the square. Conjugating by this function and dividing by its eigenvalue gives the Gaussian Markov transition with mean \(e^{-\omega}x\) and variance \(1/(\beta e^\omega)\). It preserves the probability proportional to the squared ground function by symmetry. Its action on polynomials is triangular, with diagonal \(e^{-j\omega}\) in degree \(j\), so orthogonalizing the powers gives these eigenvalues by self-adjointness. Polynomials are dense since a function orthogonal to all of them times the Gaussian has an entire Laplace transform zero at all orders, hence zero Fourier transform. Taking the finite product proves positivity and
\[
 M(s)=\prod_{k\ne0}(1-e^{-s\omega_k})^{-2}.
\]
Use centered integer momenta. The elementary sine bound on \([0,\pi/2]\) and comparability of \(\cosh\omega-1\) with \(\omega^2\) on the bounded frequency range give \(\omega_k\ge c|k|/n\). Thus at each fixed positive aspect \(s/n\) bounded away from zero the log product is bounded by a convergent sum on \(\mathbb Z^3\setminus\{0\}\), uniformly in mesh. On the other hand \(d\,\omega_{(1,0,0)}\to 2\pi/L\) at fixed \(L\), by the small-argument limits of sine and cosh, and then tends to zero.

*Proof of the observed limit.* On the embedded field \(t_w=\cos\oint_w A\). For \(l=|w|\le h=\lfloor n/2\rfloor\), step sorting as in §3.2 expresses \(\oint_w \xi\) as a signed sum of at most \(l^2\) plaquette curls of any real variation \(\xi\). For a fixed step pattern, translate over all bases and apply the triangle inequality in \(\ell^2\) to this sum. Its squared norm is at most \(l^4\|d_{\rm sp}\xi\|^2\), and there are at most \(6^l\) patterns. The tiny identity term in (5) is bounded by \(C(6\alpha)^h n^2\|d_{\rm sp}\xi\|^2\) on transverse zero-mean vectors, by the same Fourier lower bound. The embedding preserves tangent lengths in each coordinate. Thus the pullback of (5) is at most \(C d_{\rm sp}^*d_{\rm sp}\) in quadratic forms. Applying (6) to these variations, and dualizing on this subspace, gives
\[
  \|(d_{\rm sp}^*d_{\rm sp})^{-1/2}\nabla_{A} S_E b\|^2
                         \le C(q/p)^8 S_E b^2 .
\]
The precision matrix of the full Gaussian is at least \(\beta\) times the direct sum of these spatial curl squares. The Gaussian variance inequality bounds variance by the expectation of the gradient squared in inverse precision. To see it, whiten the Gaussian, expand in orthonormal Hermite products and differentiate, so a nonconstant squared coefficient is charged by its total degree at least one. Equivalently use integration by parts against those products and Bessel's inequality for each derivative. The normalized one-variable derivative rule follows by differentiating \(\exp(tx-t^2/2)\) in \(x\) and comparing coefficients, with orthogonality obtained by integrating the product of two generating functions. This yields
\[
        \operatorname{Var}(JS_E b)
             \le \frac{C(q/p)^8}{\beta B}\|b\|_{L^2(\nu_E)}^2 .
\]
Equations (2)–(4) apply verbatim on the transverse variables, with their probability marginal in place of \(\mu\). In (4) use rank one (the constant map) and \(\gamma=C(q/p)^4/\sqrt{\beta B}\). The count above makes \(H\) bounded and the error vanishes on refinement. For the paired version, use the tensor truncation proof of (14) without any flip average. Replace \(P_R\) by zero and the fast term by \(Ck(q/p)^4/\sqrt{\beta B}\) using this variance estimate. Send the mesh to zero at fixed \(k\), then \(k\) to infinity, to get \(J_E^{\rm pair}\to1\) uniformly in masks. The first inequality in (17) now gives \(\mathfrak V_p\to0\). This proves the assertions. It does not use a compact \(U(1)\) Wilson theorem or claim a relation of (23) to the matched SU(2) continuum theory. \(\square\)

**PROVED • What the thermal product still costs.** For (23) its full doubled-period thermal cost has the strictly positive density
\[
 \lim_{L\to\infty}\lim_N(B/n)^3\big(2\log M(B)-\log M(2B)\big)
                         =\frac{15}{4\pi^2}\sum_{m=1}^\infty m^{-4}.
\]
This concerns the transfer trace of (23). We do not identify it with the zero-noise affinity after mapping real potentials to compact links. To prove the formula, at fixed \(L,t\) the summable bound above and \(B\omega_k\to 2\pi t|k|/L\) give the normalized single-period log product as
\[
      2h^3\sum_{k\in\mathbb Z^3\setminus\{0\}}
                    -\log(1-e^{-2\pi h|k|}),\qquad h=t/L.
\]
As \(h\downarrow0\) this converges to twice the integral on \(\mathbb R^3\). For a direct justification, the max-norm shell of integer radius \(j\ge1\) has \(24j^2+2\) points. Inside \(hj\le\delta<1/2\) the summand is at most \(C(1+|\log(hj)|)\), giving a contribution \(O(\delta^3(1+|\log\delta|))\) by grouping \(hj\) in dyadic intervals ending at \(\delta\). Outside \(hj\ge R>1\) the bound \(C e^{-2\pi hj}\) gives a uniformly vanishing tail by grouping \(hj\) in unit intervals. The intervening annulus is an ordinary Riemann sum. Expanding the positive logarithmic series and integrating radially, each term before the polarization factor gives \(4\pi\,2/[m(2\pi m)^3]=1/(\pi^2m^4)\). Twice this sum is independent of \(t\). Doubling the period therefore multiplies the single-period coefficient by \(2-1/8\) in the cost. This is a concrete radiative example of the limitation of the proposed test.

**PROVED • Failure of a direct curl comparison.** Consider a plaquette with successive factors \(A,B,1,1\) on its two forward and two reversed links. Vary the first two by left increments \(\exp(sX),\exp(-sX)\). The first variation of its scalar part is the scalar part of \((XA-AX)B\). For \(X=\mathbf i,A=\mathbf j,B=\mathbf k\) it is \(-2\). These variations on the plaquette are those of an ordinary additive vertex gradient supported at the common vertex of the two forward links, so they extend to a variation of zero ordinary curl. Even arbitrarily close to the identity, taking \(A=\exp(\theta\mathbf j),B=\exp(\theta\mathbf k)\) gives \(-2\sin^2\theta\). Thus the unprojected nonlinear trace differential on the full Wilson link space cannot be bounded just by ordinary additive curl. This does not exclude a gauge-adapted estimate. The Gaussian argument also needs its separate inverse-precision bound.

### 7.2 The balanced comparison

**CHECKED by Claude Opus 5.5 in Pc:370–429,524–540, at the scope of P:424–481.** For sufficiently large fixed \(\kappa\), the two face weights summed are \(e^{-bH_p}+e^v e^{-\kappa bH_p}\), \(b=y(1+e^v)/(1+\kappa e^v)\), with head \(y=\beta\). On even cubes of side \(D\), \(\log D\asymp y\), choose the balancing fugacity for each cube. The cost for the specified first plaquette and opposite noisy cube, hence also the full rows, is bounded below by a fixed positive constant at the moving time of P:(A3). It is therefore bounded below at every fixed finite time eventually by monotonicity. The list test also holds in a particular possibly mixed translation-invariant Gibbs limit for each fixed head, with the limiting fugacity. Balance on finite tori with that limiting weight was not proved. Neither result determines the spatial density on opening space. For clarity, for two displays independent given just one fair bit the chain rule gives information at most \(\log 2\), hence cost at most \(2\log 2\), of zero density. This last computation supplies **no** upper bound for the actual two-stiffness comparison.

**ARGUED • Implication for the owner’s question.** The free example passes even a fixed-aspect test. The balanced list need not pass that test. Neither implication identifies the infrared pressure of SU(2). The existence and positive gap problem needs control of a nontrivial continuum theory and its spectrum. I see no inconsistency in the stated Clay goal. For example in a reconstructed vacuum sector, exponential decay of connected Euclidean time correlations of a family of centered vectors dense in the vacuum complement with a common strictly positive exponent would exclude spectrum below that exponent there. Indeed a positive spectral mass below a smaller exponent gives a contrary lower bound on the corresponding diagonal Laplace transform, and a spectral projection vanishing on a dense family vanishes identically. This observation does not construct the sector, identify it, prove such density or establish the decay. The fixed-noise problem alone has no such detection hypothesis.


## 8. A second, geometric test with no auxiliary spectrum

**PROVED.** Failure at fixed signal forces many separated events of the ordinary four-dimensional law, with explicit probability and separation thresholds. There is a version using only contractible loops of logarithmic length and *forgetting the order of the time slices*. It avoids both the spectrum of (9) and any posterior. This is a sufficient test, with no converse asserted.

Use
\[
 \begin{aligned}
 h_n&=\min(\lfloor n/2\rfloor,\lceil4\log_2 n\rceil),\\
 d_h(y,y')^2&=\sum_{4\le |w|\le h_n}\alpha^{|w|-4}
                            |t_w(y)-t_w(y')|^2,\\
 \rho(U,U')&=\min_{\pi\in{\rm Sym}(B)}
       \frac1B\sum_s \min\{2,d_h(Y_s(U),Y_{\pi(s)}(U'))\}.
 \end{aligned}                                                       \tag{24}
\]
Here \(\rho\) is a pseudometric, by composing permutations and using the triangle inequality. Zero distance identifies fields having the same unordered list, with multiplicity, of these trace arrays. It imposes no condition on temporal links. This does **not** symmetrize the Wilson probability in time.

For \(k\ge1\) let \(N_{\rm sep}(k)\) be the largest integer \(m\le k^2\) for which there are \(m\) compact events, saturated under zero distance in (24), each of Wilson probability at least \(1/(8k^6)\), and every pair of events at distance at least \(1/(32k^9)\) in \(\rho\). The full space gives one. No \(\beta\)-dependent auxiliary law is in this definition. With \(a\) fixed sufficiently large, for every fixed \(k\) and all sufficiently large \(n\) depending only on \(k\), uniformly over masks,
\[
 \boxed{\qquad
       J_E^{\rm pair}\le \sqrt{N_{\rm sep}(k)}
                      +\frac1k+\sqrt{2H/k}\,M(B/4).
       \qquad}                                                      \tag{25}
\]
For \(k=k_L\), the last two errors vanish in the prescribed order. Thus, for the same fixed \(p,a\) as in (16) with \(q/p\) sufficiently small,
\[
 \begin{split}
 \limsup_L\limsup_N(B/n)^3 D(a)&\le
        2\limsup_L(t/L)^3\limsup_N\log N_{\rm sep}(k_L),\\
 \limsup_L\limsup_N(B/n)^3\mathfrak V_p&\le
        c_+^2\limsup_L(t/L)^3\limsup_N\log N_{\rm sep}(k_L).
 \end{split}                                                       \tag{26}
\]
Unlike a count of microscopic modes of a generic diffusion, this test asks for separation of positive-probability sets in *observables of the original measure*. In particular if the left side of the first inequality is positive at a fixed \(t\), there are \(c_t>0\), arbitrarily large fixed \(L\), and at each of them arbitrarily fine refinements with at least \(\exp(c_t L^3)\) such sets. The mass and distance cutoffs cost only \(\exp(-O(L^3))\) independently of refinement. To violate the requested existence assertion this would be required for arbitrarily large \(t\) at each sufficiently large fixed \(a\).

### 8.1 A difference estimate, independent of interpolation in field space

**PROVED.** For any bounded Hilbert-vector test \(b\) with norm at most one, uniformly in \(E\),
\[
 \|S_E b(y)-S_E b(y')\|
        \le \min\{2,d_h(y,y')\}+C n^{3/2}2^{-h_n}.               \tag{27}
\]
For the proof, order the links of \(E\). The next conditional likelihood at fixed \(y\) is the edge ratio of §3.1 for the corresponding prefix. For two possible inputs use the *same earlier output values*. The difference of the conditional logs is bounded by
\[
 \sum_{j\ge4} j (Cq/p)^j
    \max_{\substack{|w|\le j\\w\text{ in the }j\text{-neighborhood of }e}}
                               |t_w(y)-t_w(y')| .
\]
This follows by telescoping the product in each monomial, since the traces are in \([-1,1]\). Both conditional densities are in \([1/2,3/2]\), as they are averages of the final one-link density over gauges given the earlier outputs at fixed input. Their relative entropy is at most a constant times the squared sup of the log difference by the chi-squared bound and the mean value theorem. In the sum over links of these squared estimates, for \(j\le h_n\) use the basepoint count and geometric Cauchy–Schwarz estimate of (8). For \(j>h_n\) bound the difference by two, leaving \(C n^3 4^{-h_n}\) after making \(q/p\) small. Thus by the chain rule the relative entropy of the two full kernels is at most
\[
                 C(q/p)^8 d_h(y,y')^2+C n^3 4^{-h_n}.
\]
The \(L^1\) distance bounds the difference of expectations and is at most twice the square root of relative entropy, by factoring through square roots and log Jensen. Choose the single \(q/p\) small enough for the coefficient of \(d_h\) after this step to be at most one. The difference is also bounded by two. This proves (27) without requiring any path between the two configurations. In particular the error is \(o(1)\) as \(n\to\infty\). Averaging (27) along *any* pairing of times gives
\[
          \|JS_E b(U)-JS_E b(U')\|\le \rho(U,U')+o(1),              \tag{28}
\]
with the same uniform error.

### 8.2 From one vector test to many sets

**PROVED.** In the \(k^2\) entries choose \(b(z)=P_k^{\rm mat}W_E(z)/\|P_k^{\rm mat}W_E(z)\|\), zero at a zero denominator. Put \(F=JS_E b\) entrywise. Its norm is at most one. It is continuous on the full torus by integration of a bounded function against the smooth finite-size likelihood. By (11) or the defining contraction,
\[
 \int\|P_k^{\rm mat}W_E\|\,d\nu_E
       =\sum_{i,j\le k}\langle U_0^*e_{ij},F_{ij}\rangle_{L^2(\mathbb P)}.
                                                                    \tag{29}
\]
For any subspace \(M\) of the coordinate space of dimension at most \(r\), rotate the orthonormal basis in (29) to put its first coordinates in \(M\). The sum is basis independent by orthogonality. Cauchy–Schwarz and \(\|U_0\|\le1\) bound it by
\[
               \sqrt r + k\big(\mathbb E\,{\rm dist}(F,M)^2\big)^{1/2}.
\]
For \(r=k^2\) the sum is at most \(k\). Otherwise suppose that for \(1\le r<k^2\) the sum exceeds \(\sqrt r+1/k\). Then for **every** such \(M\) the mean squared distance exceeds \(k^{-4}\). In particular outside any \(r\) balls of radius \(1/(2k^2)\) there is probability at least \(3/(4k^4)\), by taking the span of their centers and using \(\|F\|\le1\).

Divide the coordinate space into cubic cells of side \(s=1/(2k^3)\) with a common random grid shift uniform in \([0,s)^{k^2}\). Remove open strips of width \(g=1/(32k^9)\) on either side of every grid wall. A fixed point is removed with probability at most \(2gk^2/s=1/(8k^4)\), so fix a shift with removed probability at most that. Each retained closed cell has diameter at most \(1/(2k^2)\). Outside any \(r\) cells at least \(1/(2k^4)\) of probability remains in retained cells. Only finitely many meet the unit ball.

Call a cell large if its probability is at least \(\kappa=1/(8rk^4)\). If at least \(r+1\) are large, use them. Otherwise keep the large cells separately. The small cells have total mass at least \(1/(2k^4)\). Successively make additional groups by taking enough small cells to reach \(\kappa\), using less than \(2\kappa\) for each. Even after \(r\) such groups at least \(1/(4k^4)\) would remain, so \(r+1\) groups in all can be formed. The preimages of the groups are compact and have probabilities at least \(\kappa\ge1/(8k^6)\). Different groups are separated in the values of \(F\) by at least \(2g\). By (28) their field-space distances in (24) are at least \(g\) for all sufficiently large \(n\) at this fixed \(k\). Saturating each under \(\rho=0\) preserves that separation and compactness (project the closed zero-distance relation with one coordinate restricted to the compact set). It can only increase probabilities. Hence \(N_{\rm sep}(k)\ge r+1\). Set \(r=N_{\rm sep}(k)\) to exclude the supposed strict excess, treating \(r=k^2\) by the preceding direct bound. Adding the tensor tail already proved in (14) yields (25). The same mask calculation as (16)–(17) now gives (26). \(\square\)

**ARGUED • What is open on this route.** No estimate of subexponential growth of \(N_{\rm sep}(k_L)\) has been shown. The definition allows rare events but requires all of them to be separated at a scale that stays positive at fixed physical volume. Ordinary tightness of any finite set of continuum fields does not by itself give concentration in this growing list of traces. The implications in (26) are one way. A large packing could reflect information unavailable through the channel, just as a large paired diagonal norm can overcharge rare reports.


### 8.3 Direct concentration check on the free field

**PROVED.** In (23) the geometric test itself succeeds. Consider the law of the trace lists in (24) in that model, with the same \(n,B\). One can define the packing using the trace-list space, which is compact as the image of compact link space modulo finite permutations. The random gauges do not affect it. The preceding cosine and step-sorting argument, now for *differences* of two real potentials, gives
\[
 \rho(U(A),U(A'))\le
          \frac{C}{\sqrt B}\left(\sum_s
                      \|d_{\rm sp}(A_s-A'_s)\|^2\right)^{1/2}.
\]
Indeed take the identity pairing, use \(|\cos x-\cos y|\le|x-y|\), then Cauchy–Schwarz over times. After whitening, the distance to any fixed event in the trace-list space is therefore \(C/\sqrt{\beta B}\)-Lipschitz in standard Gaussian coordinates, using the precision bound in §7.1. Its variance is at most \(C^2/(\beta B)\) by the Gaussian inequality (smooth by convolution before taking the limit for a Lipschitz function). Two sets of the required mass separated by the required distance would give variance at least
\[
            (8k^6)^{-2}(32k^9)^{-2}=1/(65536 k^{30})
\]
for the distance to the first, by taking half the mean squared difference of two independent draws and counting both orders. Thus at fixed \(k\), eventually \(N_{\rm sep}(k)=1\). On this law one may also send \(k\to\infty\) *after* the fixed-box refinement in (25). This supplies another proof of the free conclusion, via the geometry of ordinary samples.

**PROVED • One way to falsify a proposed Wilson argument.** If a subsequence has two events as above, a \(1\)-Lipschitz function of (24) has variance at least \(1/(65536k^{30})\) there, regardless of the action. Conversely, collapse of all those variances uniformly for each fixed box would suffice even for loss at fixed aspect. It is stronger than needed for (26). The Gaussian demonstration used both the curl inequality and control of the full precision. The Wilson face moments supplied by Pc do not furnish the latter argument.

## 9. Public work, dependencies and replay

**CITED • Sources and scope.** The lane sources and line numbers are given where used. The public [OpenAI Yang–Mills November release](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317) was used as staged under `_releases/OpenAI-YM-20261104/lean/`, in particular `Comparators/Matching/Solution.lean`:8–12 and `YangMills/WilsonLattice.lean`:20–57 for the construction statement, law and mesh. The rectangular count in (1) is the additional conditional input Bld:(542) specified in §1. No replay of the release or proof of its matching, construction or pressure-extraction chain is claimed. The supplied outside thread at `45d75281d24b796f54f64a754a2e62fda690f4b4`, `_astra-thread/research/mass-gap/ym4d-20261215/followup/force62.md`:7–40, *The local Wilson force in the pressure at doubled period*, gives the two wirings and simultaneous diffusion. Only the Pc-confirmed scope is used. The October release and any identification with it are unused. The idea of the paired sum comes from S:338–387,486–539 and its scope check Sc:72–95,150–185. No result from a December manuscript is assumed. The balanced-control argument uses the checked application of the van Enter–Shlosman nonlinear lattice gauge comparison at P:442–455 and Pc:377–410.

**CITED • Mathematical methods.** The calculation uses the Wilson transfer construction, Bhattacharyya affinity, the Gaussian pairing rule of Isserlis/Wick, Schur orthogonality, the sphere and Gaussian Poincaré inequalities, Hermite polynomials for the oscillator, singular-value min-max, Hilbert–Schmidt factorization, and compact Sobolev embedding on a compact smooth manifold. The needed distributional and analytic comparisons are derived above. No interacting-field mixing theorem is imported. The design choice to use David Brydges as the prompt's reference is mine. No endorsement or independent review is implied.

**CHECKED by the local Lean 4.36.0 kernel.** All paths below are in `./ym4d-F-2512/`. The pin is in `lean-toolchain`. I used the local Mini as prescribed in the footer. Each invocation, including the version probe, followed its own `memory_pressure` check showing 71% free (`memory1.log` through `memory5.log`). The five exit codes in `status1.log` through `status5.log` are zero. The invocations were serial.

```text
~/.elan/bin/lean -j1 -M 4000 --version
~/.elan/bin/lean -j1 -M 4000 Checks.lean
~/.elan/bin/lean -j1 -M 4000 Packing.lean
~/.elan/bin/lean -j1 -M 4000 Rotations.lean
~/.elan/bin/lean -j1 -M 4000 Radiation.lean
```

**CHECKED scope.** The 32 theorem outputs cover finite scalar constants, identities and bounds. These include the Gaussian quaternion entry contractions for every index, pairing multiplicity bound, tensor tail algebra, geometric weights, powers of the physical cutoffs, separation thresholds, polynomial form of the noncommuting variation, shell count and thermal factors. Integer polynomial identities check the displayed algebra with scalar factors cleared. The quantifier lemma in `Rotations.lean` is a schematic logical implication on natural indices given pointwise equivalence. It does not verify real limiting assertions. No analytic theorem, infinite sum, selection hypothesis, stochastic mixing estimate or mass gap is claimed to be kernel-verified. No numerical simulation was needed. I left the source digests in `sources.log` and their comparison in `source-verify.log`. I wrote only the requested output and scratch files, with no edits to the record, commits, pushes, external posts or purchases.

Verbatim version and `#print axioms` output from `lean1.log` through `lean5.log` follow.

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'F2512.traceSandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.units' does not depend on any axioms
'F2512.pairedLag' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.tensorTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.affinityExponent' does not depend on any axioms
'F2512.heatDegree' depends on axioms: [propext, Quot.sound]
'F2512.chebyshevStep' depends on axioms: [propext, Quot.sound]
'F2512.gaussianEntries' depends on axioms: [propext]
'F2512.pairStep' depends on axioms: [propext, Quot.sound]
'F2512.pairingFactor' depends on axioms: [propext, Quot.sound]
'F2512.matAdj' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.variation' does not depend on any axioms
'F2512.walkMargins' does not depend on any axioms
'F2512.pairSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.timeAverage' depends on axioms: [propext]
'F2512.limits' depends on axioms: [propext, Classical.choice, Quot.sound]
'F2512.periodBudget' depends on axioms: [propext, Quot.sound]
'F2512.oscillator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.stripBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.diameterBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.retained' depends on axioms: [propext, Quot.sound]
'Packing2512.groups' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.massDenominator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.separation' depends on axioms: [propext, Quot.sound]
'Packing2512.logarithmicTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'Packing2512.varianceCost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rotation2512.scalarDerivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'Rotation2512.commonNoise' does not depend on any axioms
'Radiation2512.radialFactor' does not depend on any axioms
'Radiation2512.seriesWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Radiation2512.doubledCost' depends on axioms: [propext, Quot.sound]
'Radiation2512.shellMargin' depends on axioms: [propext, Classical.choice, Quot.sound]
```

## 10. Handover

**ARGUED.** I would test (26) first. It asks about the original four-dimensional law without the display. One can work with the smaller of the two upper bounds (19) and (26) at the finite-lattice level, retaining their respective errors. Failure of either sufficient estimate alone would leave the actual cost (20) to test. For the mass gap the free countercheck is a reason to require a separate detection or full-pressure argument even if (22) is eventually proved.

RESULT: PROVED fixed-signal Wilson estimates (6), (10), (14), (17) and (25), and conditional on the stated thermal count the unobserved tests (19), (26) and the explicit residual equality (21). PROVED fixed-box loss for the specified gapless free comparator with positive thermal pressure density. FAILED to prove or refute the requested SU(2) vanishing, a density conclusion for the balanced control, or a mass gap. FIRST UNPROVED STEP is (22), the density of the retained cost at one common finite noise time for every sufficiently large fixed physical time. Subexponential growth in (26) would suffice and remains unproved.
