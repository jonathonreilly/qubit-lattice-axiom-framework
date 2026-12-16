# TW34. Whole time windows and coherent space-time products

16 December 2026 UTC. Same-family exploratory argument on the ordinary stationary isotropic Wilson SU(2) cylinder, even spatial side $n$, probability Haar, $\lambda=\sqrt\beta$, $m=\min(n,\sqrt\lambda)$ and $J=\log(2m)$. Use the actual Perron-normalized transfer $\mathcal R$. All estimates are conditional on the indicated unseeded inputs of [UT34H](tensor34-high.md), [CT34 §6](collar34.md), [CP34](period34-common.md), and the Fourier monotonicity and pressure inequality of [SC33](scalar33.md), [AN34 §1](scalar34.md). Neither a Gaussian identification of a continuum limit nor a uniform spectral gap is assumed.

Let $F$ be SC33's centered elementary four-cube action mark. Write $C(l,x)=\mathbb E F(0,0)F(l,x)$, $C_k(l)=\sum_x e^{ikx} C(l,x)$, with centered angular momenta $k$. Let $g(l,x)$ be the infinite exact-form Gaussian Wick covariance of the same cube action, $g_n(l,x)=\sum_a g(l,x+na)$ over spatial aliases, and $g_k(l)$ its spatial transform. The reference is periodized **after** taking the Wick square. Put $Qe_x=\mathbb E[F(-1,x)\mid X_0]$, so the characters' cut squared norms are $C_k(1)$.

## 1. Results

Take integer $T\to\infty$ and $m\to\infty$. For some fixed sufficiently large $D$, let
$$
 \epsilon=J^D(n^{-4}+\lambda^{-21/10}),\qquad
 \epsilon\sqrt{n^3T}\longrightarrow0 .                           \tag{1}
$$
There is no lower power-law growth condition on $n$. For every $\eta\downarrow0$ we obtain
$$
 \boxed{\quad
 \sup_{|k|_\infty\le\eta}\sum_{|l|\le T}
             |C_k(l)-g_k(l)|=o(1).\quad}                           \tag{2}
$$
This is absolute summation over the entire time window, including the contact term and the actual fine spatial constant. It is stronger than a bound at each fixed lag. For example $n$ may grow like $\log\lambda$ with $T=\lfloor n^{5-\delta}\rfloor$, $0<\delta<5$. For $n\ge\lambda^{21/40}$ a fixed power saving $n^3 T\le\lambda^{21/5-\delta}$ suffices.

On the same fine band every unit vector $f$ in the actual cut image satisfies, uniformly,
$$
 \int_{1-r\le\eta}\min(T,(1-r)^{-1})\,d\nu_f(r)=o(1).             \tag{3}
$$
Here $\nu_f$ is the spectral measure of $\mathcal R$. In §4 we obtain relative comparison for all temporal profiles of the path marks, followed by an actual cut comparison with the normalization loss stated. Section 5 gives a separate same-field tensor estimate for separated space-time products, using a large-box subrange of (1).

## 2. A local absolute sum

Write $\lesssim$ for fixed powers of $J$ and absolute constants. Every fixed $p$ used below can also run up to a sufficiently small fixed multiple of $J$, with the losses still logarithmic. Fix a sufficiently small $c>0$. For $d=\max(1,|l|,|x|_\infty)$, using shortest spatial representatives, the following estimate holds on the ball $d\le cm$,
$$
 \sum_{d\le cm}|C(l,x)-g(l,x)|\lesssim m^{-1}.                   \tag{4}
$$
In (4) the sum runs over all four displacement coordinates. The local proof also gives representatives against exterior multipliers at the same costs. All tests can be made first on long even circles and then passed to the stationary limit. Center by the corresponding law at each stage.

Here are the details, since taking all four coordinates at once costs an extra power of distance compared with a single cut. Use the good dyadic offset at the first face $i$, with a cutoff of radius a small fixed multiple of $m$. From CT34 §6's reduced-scale proof of P34H, the scaled chord of each local tree edge costs $\lesssim\sqrt{s_x}$ at the stated orders, where $s_x$ is the corresponding common dyadic side. The singleton residual $A_i$ costs $\lesssim m^{-3/2}$ by P34H (H3). The diagonal error $D_{ii}$ in QW21.1 costs $\lesssim\lambda^{-2}$ by UT34H §1. The small multiple of $m$ used for the radius is fixed before taking $m$ large. These bounds use the true denominators $1/\lambda\le m^{-2}$ and logarithms of $m$ only.

For the range $d\le\sqrt m$ take the second face $j$ in the same frame, allowing bounded cube offsets. Use a fixed color at $i$ and all three colors at $j$. Write $X_i$ for the scaled imaginary scalar, $X_j$ for the scaled imaginary vector, $U_i=X_i^2-\mathbb E X_i^2$ and $U_j=|X_j|^2-\mathbb E|X_j|^2$. With $\mathcal L_i$ the scaled singleton generator as in UT34+ §2, one has
$$
 U_i U_j\doteq
 [A_i^2+D_{ii}-\mathbb E(A_i^2+D_{ii})] U_j
 + 2(X_i+A_i) X_j\cdot\mathcal L_i X_j .                          \tag{5}
$$
The symbol means identity against arbitrary bounded tests exterior to the local patch. It follows by integrating $Y_i=X_i-A_i$ once against $(2X_i-Y_i)U_j$. The path commutator on $X_j$ drops out exactly in the dot product. In the remaining four insertions use $s_x\le C d$ by the centered grid. Their potential sizes are $O(d^{-3})$. Thus in that product $\mathcal L_iX_j$ can be replaced by $\Sigma_{ij}$ with error $\lesssim m^{-2}d^{-5/2}$ before the elementary factors, where $\Sigma_{ij}$ is the vector of infinite projection entries in the target color. Also $|\Sigma_{ij}|\le C d^{-4}$. For the term with deterministic $\Sigma_{ij}$ use
$$
 X_i(\Sigma_{ij}\cdot X_j)\doteq
 A_i(\Sigma_{ij}\cdot X_j)+\Sigma_{ij}\cdot\mathcal L_i X_j .
$$
In the last dot product the path commutator again vanishes since the test color is parallel to $\Sigma_{ij}$. H17.3 and Hölder, including the $O_{\log}(\lambda^{-2})$ correction from the real action, give a local representative of the difference from the Gaussian covariance at cost
$$
 \lesssim m^{-3}+m^{-2}d^{-5/2}+m^{-3/2}d^{-4}.                 \tag{6}
$$
Indeed the Gaussian term in (5) is $2|\Sigma_{ij}|^2$, with the action and cube factors restored afterwards. The bound on the direct insertions uses the Lipschitz differential of the fixed four-factor product at identity and $\|\lambda(1-V_e)\|_p\lesssim\sqrt d$ on the second face. This also covers coinciding faces. There is no estimate of an unsummed path commutator by the four local weights.

Above $\sqrt m$ through $cm$ use disjoint singleton representatives at dyadic radius comparable to $d/1024$. Each centered action costs $\lesssim d^{-3}$ by the same diagonal calculation at this radius, using P34H (H4) below the starting scale. Thus the product costs $\lesssim d^{-6}$, and $g=O(d^{-8})$. The four-dimensional sum of (6) through $\sqrt m$ costs $\lesssim m^{-1}$ and the remaining sum of $d^{-6}$ costs the same. This proves (4). The spatial aliases on this ball cost only $O(m^4 n^{-8})$.

For use in (2), put $M=\min(T,\lfloor c m\rfloor)$. We claim
$$
 \sum_{|l|\le M}\sum_{x\ {\rm mod}\ n}
            |C(l,x)-g_n(l,x)|=o(1).                              \tag{7}
$$
For $n\le4096\lambda^{5/8}$ the remaining pairs use disjoint singleton patches at a smaller fixed multiple of $m$, giving an additional $\lesssim n^3m^{-5}=o(1)$, since either $m=n$ or $m=\sqrt\lambda$ and $n^3\le C m^{15/4}$. For $4096\lambda^{5/8}<n\le\lambda^{4/5}$ use the same estimate, now $n^3\le m^{24/5}$. The outside Gaussian sum is $O(m^{-4})$ by the infinite tail.

For $n>\lambda^{4/5}$ use $V$ the dyadic floor of $\lambda^{3/4}$ and the estimates of UT34H. Between $cm$ and $1024V$, two disjoint patches of scale $d/1024$ give cost $\lesssim d^{-6}+\lambda^{-4}$ per pair, using the smaller radii when necessary. Summing even in four dimensions costs $\lesssim m^{-2}+V^4/\lambda^4$. Beyond $1024V$ the two representatives in UT34H (9) cost $\lesssim\lambda^{-21/5}$ per pair. This contributes $\lesssim n^3T\lambda^{-21/5}=o(1)$ by (1) with $D$ sufficiently large. Only the local estimates of UT34H are used here. The final fixed-power volume slack in its tensor theorem is unnecessary. This proves (7).

## 3. Extend the summation using the genuine pressure

CP34 (6) supplies the mean expansion with remainder $O(\epsilon)$ along any homogeneous shift between $\beta/2$ and $3\beta/2$, with adjusted constants. This holds on cylinders by taking the time limit last, including for $n$ below the large-period margin of UT34H. AN34 §1's positive-step replication then gives
$$
 C_0(0)+2\sum_{l=1}^{2T-1}(1-l/(2T)) C_0(l)
 \le 9/2+o(1).                                                   \tag{8}
$$
Here $C_0$ denotes **spatial momentum zero**. To spell out the uniformity, the exponential upper estimate for the centered sum over $2T$ full slabs, divided by $\sqrt{2n^3T}$, has exponent at most
$(9/4+O(\beta^{-1}+s/\sqrt{2n^3T}))s^2+C\epsilon s\sqrt{2n^3T}$
at either sign of $s>0$ small. The pressure contribution of the smooth $d/\beta$ term is quadratic. Integrate the remainder of the mean without differentiating it. Take $s=(\epsilon\sqrt{2n^3T})^{1/3}$ and use the even exponential average. This is an inequality for the true normalized measure. It uses no empirical independence of slabs.

By SC33 spatial monotonicity the left side at any $k$ is no larger, by integrating the temporal covariance transform with the nonnegative Fejér kernel. Also $C_k(l)\ge0$ for all $l$ by the symmetric one-step insertion and transfer positivity, with ordinary variance at contact. The Wick reference has $\sum_l g_0(l)=9/2$ by the projection identity, finite second space-time moment by eighth-power decay and $|g_k(l)|\le C(1+|l|)^{-5}$. Therefore
$$
 \inf_{|k|_\infty\le\eta}
 \left[C_k(0)+2\sum_{l=1}^{M}(1-l/(2T)) C_k(l)\right]\ge9/2-o(1).
$$
Indeed the absolute error in the finite sum is $o(1)$ by (7), and the Gaussian losses are $O(M^{-4}+T^{-1}+\eta^2)$. Every remaining weight through $T$ in (8) is at least $1/2$ before the factor two. Subtraction gives $\sum_{M<l\le T}C_k(l)=o(1)$ on the band. This proves (2). In particular the full low-band comparison did not require a pointwise upper estimate on the uncapped susceptibility.

At cut time the reference $g_0(1)>0$ by the shared faces. Continuity and (2) give a fixed positive floor on the whole indicated band. For any fixed $L$ and $1-r\le\eta$, eventually
$$
 \min(T,(1-r)^{-1})\le C\sum_{l=L+1}^{T}r^{l-1}
$$
since $T\ge 2L$ eventually and $r^L\to1$ uniformly on that set. Integrate against the unnormalized cut measure of a character. By (2) and the Wick tail the limsup is at most $C L^{-4}$. Then let $L$ grow and divide by the floor. Orthogonality of distinct fine characters survives the spectral projection. This proves (3), with the inverse at $r=1$ interpreted after capping.

## 4. Entire time profiles and the cost after conditioning

Take the covariance matrices $A,A_g$ of the true and periodized reference marks on $T$ consecutive slabs, compressed to the fine band in each slice. Spatial diagonalization and the absolute lag sum (2) give $\|A-A_g\|=o(1)$. The reference has a uniform positive lower bound there, **for every temporal profile**. To see this at spatial zero, decompose the Maxwell field at fixed internal nonzero spatial momentum as in [PL34](plateau34.md). Its longitudinal electric curvature is an independent temporal white noise of variance one, orthogonal to the two transverse modes. At external zero each temporal face counts once in the cube sum, so its centered half-square contributes $1/2$ to the spectral density at every temporal frequency per color. In the infinite spatial integral the exceptional internal zero has measure zero. Thus the full symbol is at least $3/2$ there. Equivalently integrate the white contribution of the finite spatial reference in PL34 and pass to infinite spatial size by the explicit oscillator formula. The infinite Wick series is absolutely convergent and continuous, giving the bound $1$ throughout a sufficiently small fine band. Fourier integration proves the finite-block bound. This argument concerns the path Gram, not a uniform floor after prediction.

In particular $(1-\delta)A_g\le A\le(1+\delta)A_g$ with $\delta=o(1)$. Independent fields give factors $(1\pm\delta)^b$ on the corresponding $b$-fold tensor products, retaining vanishing relative error for $b\delta\to0$. The symmetric compression costs no more. For a single field let $Q_T$ predict from the cut at zero a linear combination of marks at $-1,-2,\ldots,-T$, with deterministic coefficients on the band. By the Markov and reflection identities the entries of $Q_T^*\mathcal R^s Q_T$ on a character are $C_k(s+i+j-1)$ for $1\le i,j\le T$. Thus its absolute operator error against the reference Hankel matrix is $o(1)$ uniformly for $0\le s\le T$, by (2) at $3T$. Only subspaces with a separately controlled reference floor larger than the error can be normalized this way. For the unit last time coordinate alone the reference cut squared norm is $O(T^{-5})$, so the path floor cannot be substituted for that denominator.

## 5. Many separated products on one space-time record

Use the subrange $n>\lambda^{4/5}$, $n^3 T\le\lambda^{21/5-\xi}$ at fixed $\xi>0$. Put $V=\lfloor\lambda^{3/4}\rfloor_{\rm dyadic}$ as above. On the $T$ slabs take all unordered $h$-sets of space-time locations at mutual sup distance at least $10^4 V$, measured cyclically only in space. Let $B_h$ be the Gram in the actual path law of the products of $F$, each product centered once more. Let $K_h$ be the compression of the symmetric power of the unfiltered space-time kernel $g_n$ in the normalized distinct-label basis. Then for sufficiently small $c_\xi>0$ and some $a_\xi>0$,
$$
  \|B_h-K_h\|\le\lambda^{-a_\xi},\qquad 1\le h\le c_\xi J .         \tag{9}
$$
This estimate concerns arbitrary coherent coefficients. No independent field is generated by changing the time coordinate.

Indeed first match every cross pair within $1024V$ in four-dimensional distance. As in UT34H the matching is partial and all pair and unmatched patches are disjoint, even for coincident cross labels. Use (6) up to $\sqrt m$, then the disjoint-patch bounds through $1024V$. Patches for the first range can have radius $O(m)$, far less than $V$. For the others one may keep each singleton patch of radius at most $100d/1024$ about its endpoint, with fixed-factor changes to keep within the available margins. The sum of close-pair errors in one row is
$$
 \lesssim m^{-1}+V^4\lambda^{-4}.
$$
For the unmatched endpoints and Gaussian tail it is $\lesssim n^3T\lambda^{-21/5}+V^{-4}$. The Gaussian alias contributions are bounded here by the same tail outside the primary close region since $n/V\to\infty$. Outer centering is handled by the product of the separate one-side means, each bounded by the product of $h$ unmatched costs using disjoint patches. It is also obtained by sending the second time block arbitrarily far away. On using [UT34.4](tensor34.md) the full row error is at most
$$
 2h(C+\Delta)^{h-1}\Delta,\qquad
 \Delta=CJ^C\left(\lambda^{-1/2}+n^3 T\lambda^{-21/5}\right).
$$
There is no factorial charge for reorderings. The disjoint replacements were made in the same measure before Hölder at order $2h$. Each local estimate above is valid after spending a fixed factor in the order as in UT34H. Decreasing $c_\xi$ gives (9).

The kernel $g_n$ is positive semidefinite since its continuous infinite symbol is nonnegative. For a full coefficient floor one can restrict the labels to a sufficiently sparse fixed space-time grid, using its diagonal and eighth-power tails, with spatial step dividing $n$. Alternatively start with the symmetric power of the fine band of §4 on these slabs and impose separation. The excluded coefficient mass for a unit vector is at most
$$
 C h^2 V^3\big(\eta+1/n\big)^3
$$
by bounding the point evaluation of one spatial leg for fixed other legs and that leg's time, then summing over forbidden sites and times. Use a bandwidth such as $\eta=1/(JhV)$, for which the loss is $o(1)$ uniformly. To check the floor let $P$ be the symmetric projection to this original band in every leg and $S$ the geometric restriction, viewed as a coordinate projector in the full symmetric space including repeated points. The reference tensor dominates $P$ by spatial diagonalization and the unit floor on every time profile. Thus for unit $x=Px$ the compressed quadratic form on $Sx$ is at least $\|PSx\|^2\ge(1-o(1))^2$. This also bounds the true path Gram by (9). The estimate is uniform over choices and coherent superpositions of the time profiles. The same reasoning on opposite time blocks gives an **absolute** prediction-kernel comparison by the previous row estimate, with $g_n$ evaluated at the reflected times. Reflection no longer leaves a uniform floor on all profiles.

## 6. A growing family of time profiles with a genuine prediction floor

The loss at the end of §4 can be priced on a space of geometrically separated ages. Keep §5's range, make $a_\xi$ smaller if necessary so $a_\xi\le1/10$, and assume
$$
       5h\log(2T)\le (a_\xi/4)\log\lambda .
$$
Use integer ages $t_j=t_0 B^j\le T$ for $j\ge0$, where the fixed integer ratio $B$ is sufficiently large, $t_0\to\infty$ and $T/t_0\to\infty$. Use the spatial band $|k|_\infty\le1/(JhV)$ and denote its dimension by $d_0$. Write $d_t$ for the number of ages. For each of the $h$ legs at location $(t,x)$ use the past mark $t^{5/2}F(-t,x)$. Start with the full degree-$h$ symmetric power of the band times the age space. Impose the hard separation $S$ of §5 in coefficient space. Since $T=o(V)$ this is just spatial separation. Write $Q_{\rm age}$ for prediction at cut zero of these weighted products after subtracting their expectation. The map below includes the separation applied to the original coefficients.

For absolute constants $b_0,b_1,c,C>0$, with $b_0$ decreased and $b_1$ increased as needed, for every unit input $x$,
$$
 b_0^h\le\|Q_{\rm age}Sx\|^2\le b_1^h.
$$
For every unit vector $f$ of this same **actual cut image** we have
$$
 \|\mathbf1_{\{c h/T\le -\log\mathcal R\le C h/t_0\}}f\|^2
      \ge 1/2,\qquad
 \operatorname{rank}\mathbf1_{\{c h/T\le -\log\mathcal R\le C h/t_0\}}
      \ge {d_0d_t+h-1\choose h}.                                 \tag{10}
$$
The rank statement is for this interval as a whole. No spacing or simplicity of the energies is implied. Taking, for example, $t_0$ of order $\sqrt T$ at fixed degree gives a shrinking interval and order $\log T$ age directions for each spatial character.

To verify it, at prediction lag $s\ge0$ the reference one-leg matrix for spatial momentum $k$ is
$$
 H_s(k)_{ij}=t_i^{5/2}t_j^{5/2}g_k(s+t_i+t_j-1).
$$
For $s=0$ its diagonal on the band is bounded below by a fixed positive constant. Indeed $g_0(l)\sim A_0 l^{-5}$ with $A_0>0$ by UT34.10, and $|g_k(l)-g_0(l)|\le C|k|(1+l)^{-4}$ by the absolute first spatial moment on that time slice. Here $T/(JhV)\to0$. For all $k$, each entry at any $s$ has magnitude at most $C B^{-5|i-j|/2}$ by temporal decay of the spatial absolute sum. Choose $B$ so the off-diagonal row sums are less than half the diagonal lower bound on the band. The matrices are positive semidefinite even outside the band. Indeed for every finite time list the infinite spatial Wick prediction kernel is a limit of the corresponding stationary reflected Grams on finite spatial lists by (4), with fixed displacements and arbitrarily large cylinders. Its spatial Fourier symbol is positive by absolute summability, so this persists on sampling the symbol at finite $n$. Thus the full matrix at $s=0$ dominates a fixed constant times the band projector, and has bounded norm.

The true product cut Gram at lag $s$ differs in operator norm from the geometric restriction of the symmetric power of $H_s$ by at most $T^{5h}\lambda^{-a_\xi}$. In fact the two-time-block estimate after (9) applies to every integer lag, without a count of its size. One works first on a longer circle at each fixed lag. The two diagonal scalings each cost at most $T^{5h/2}$. For the cut at zero the projection argument in §5 now gives the claimed lower and upper norm bounds. The error is smaller than any fixed positive constant to power $h$ since $\log T\to\infty$ and $h\log(2T)\le C\log\lambda$.

For the upper endpoint of (10), reduce each age by $u=\lfloor t_0/2\rfloor$, keeping all weights fixed. This does not change separations, and the reference row-sum bound increases by at most an absolute factor since $t_i+t_j-2u\ge(t_i+t_j)/2$. The shifted prediction $f^-$, with the same normalization as $f$, has squared norm at most $C_1^h$ by the same absolute comparison. The Markov identity gives $f=\mathcal R^u f^-$. Thus the mass above $C h/t_0$ is at most $C_1^h e^{-2u C h/t_0}$, below $1/4$ for $C$ sufficiently large.

For the lower endpoint take integer $K\ge1$. At $s=2KT$ the norm of $H_s$ is at most $C_2K^{-5}$ by summing $t_j^{5/2}$ in the geometric progression. Consequently
$$
 \|\mathcal R^{KT} f\|^2\le
    (C_2K^{-5}/b_0)^h+b_0^{-h}T^{5h}\lambda^{-a_\xi}.
$$
Take $K$ sufficiently large, then $c>0$ sufficiently small. Multiplication by $e^{2Kch}$ still gives less than $1/4$ for large $\lambda$, bounding the mass below $ch/T$. These estimates hold for every coherent vector. Thus spectral projection is injective on that image, proving the rank inequality. Only one cut and one Wilson law were used. The free Wick example has the same geometric conditioning and is gapless.

## 7. More ages in the same interval

In fact one can take $d_t\asymp\log^2(T/t_0)$ in (10), under exactly §6's hypotheses, with a smaller input floor. For $h=1$ one may also use the much wider spatial band $|k|_\infty\le1/T$, so $d_0\asymp(n/T)^3$. There is no collision restriction at that degree. Write $R=T/t_0$ in this section. Use integer ages inside $[t_0 R^{1/4},T R^{-1/4}]$ with successive logarithmic separations between $\sigma$ and $3\sigma$, where $\sigma=A/\log R$ for a sufficiently large fixed $A$. For example round an interior progression of spacing $2\sigma$, discarding endpoints as necessary. The rounding error in log scale is $o(\sigma)$.

At spatial zero the spectral measure for $g_0(l)$, $l\ge1$, dominates $cE^4\,dE$ on some interval $(0,E_*)$ of lattice energies. To verify this, in the PL34 oscillator notation $r+r^{-1}=q+2$, $q=4\sum\sin^2(p_j/2)$ and $g=r/(1-r^2)$. Conditioning the centered slab action on one endpoint gives
$$
 \left((q+2)(1+r^2)/4-r\right)(X^2-g)
   =\frac{(1-r^2)^2}{4r}(X^2-g).
$$
Its squared norm is $(1-r^2)^2/8$, with eigenvalue $r^2$. At spatial zero there are two transverse polarizations in each of three colors and no white contribution at positive lags. Spatial Parseval, or the finite spatial calculation of PL34 followed by the integral, gives
$$
 g_0(l)=\tfrac34\int (1-e^{-E})^2e^{-(l-1)E}\,\frac{d^3p}{(2\pi)^3},
 \qquad E=4\operatorname{asinh}(\sqrt q/2).
$$
For the finite calculation first take fixed lags. The $O(n^{-4})$ covariance error on a fixed fraction of a spatial period in PL34 extends to the entire centered fundamental box by the identical alias sum with distances at least $n/2-O(1)$ to all other images. The finite spatial sum therefore has error $O(n^{-1})$ there, and the omitted infinite tail vanishes. Near zero use $z_j=2\sin(p_j/2)$, a change with bounded positive Jacobian. Its radial integral has weight comparable to $E^2\,dE$, proving the lower density bound.

Let $D_{ij}=2\sqrt{t_i t_j}/(t_i+t_j)$. From the density, $H_0(0)$ dominates a positive constant times the entrywise fifth power $D^{\circ5}$ up to an operator error $O(d_t e^{-c\min t_i})$. Indeed drop the factor $e^{2E}\ge1$ in the positive rank-one integral and use $\int_0^\infty E^4 e^{-aE}dE=24a^{-5}$, bounding the omitted high-energy tail by its trace. The Cauchy determinant for $D$ is $\prod_{i<j}((t_i-t_j)/(t_i+t_j))^2$. This follows by clearing denominators in $\det(1/(x_i+y_j))$, factoring the two alternating Vandermonde determinants and fixing the constant by the residues at $x_i=-y_i$. Cofactors give
$$
 (D^{-1})_{ii}=\prod_{j\ne i}
     \coth^2(|\log(t_i/t_j)|/2)\le e^{C/\sigma}.
$$
Indeed $\log\coth(x/2)$ is positive decreasing and integrable on $(0,\infty)$, with logarithmic behavior at zero and exponential decay at infinity. Compare the arithmetic sum at multiples of $\sigma$ with the integral. Thus $D\ge d_t^{-1} e^{-C/\sigma}I$. The same bound holds for $D^{\circ5}$ by Schur multiplication with the positive matrix $D^{\circ4}$ of diagonal one. The bound uses inverse diagonals, avoiding a product loss over all pairs in the determinant itself.

Take $A$ sufficiently large. The angular perturbation on either stated spatial band is $O(d_t R^{-1/4})$ by the phase estimate of §6. The resulting band floor is at least $2R^{-1/10}$ for large $R$. After separation the true scaled cut squared norm is at least $R^{-h/10}$ by §6 and $T^{5h}\lambda^{-a_\xi}\le\lambda^{-3a_\xi/4}$. Indeed the latter is negligible even after multiplication by $R^{h/10}$ or any fixed exponential in $h$. For the shifted earlier cut use $u=\lfloor\min t_j/2\rfloor$. The one-leg upper bound is $C d_t$, so the normalized high-energy tail above $C'h/t_0$ costs at most
$$
 e^{-2u C'h/t_0}(C d_t R^{1/10})^h+o(1)=o(1).
$$
At lag $2T$ the one-leg upper bound is $C d_t R^{-5/4}$ since $\max t_j\le T R^{-1/4}$. The normalized mass below $ch/T$ is at most
$$
 e^{2ch}(C d_t R^{-5/4+1/10})^h+o(1)=o(1).
$$
This proves (10) with the larger family. The unused age margins pay for the smaller floor at both ends. A control with adjacent ages and no lower bound on logarithmic spacing fails the uniform geometric floor.

## Limit tests and remaining task

Every argument takes the stationary limit first at fixed cutoff. Neither (2) nor (9) holds here by an exchange with infinite observation time. The massless reference itself satisfies (2), has the white component producing the path floor, and has a covariance tail with no exponential edge. In (3) a pole of weight $o(1/T)$ at energy $o(1/T)$ can have an arbitrarily large untruncated inverse moment. No coverage, matched continuum limit or unique vacuum is proved. A concrete next test is to extend the normalized age subspace to physical observation times and control a tail longer than the pressure budget in (1). In particular (10) bounds the number of available lattice states from below. It supplies no upper bound on the dimension of their orthogonal complement.

[Algebra checks](time34.py) and [output](TIME34.txt) address summation, time conditioning, the capped pole and the two tensor norms. Scope and original readings are recorded in [the primary record](sources34.md), UT34 §5 and P34 §6. The comparison keeps all time coefficients on one common kernel, charges the possible positions in four dimensions and states explicitly when genuine replicas are used. OpenAI GPT-6.3 Astra at max, same-family exploratory work only, without independent or formal verification.

The integrating lead wrote the time-window and prediction estimates. Two separate readers checked the lag sum, pressure and geometric conditioning in the same model family. The tensor researcher also proposed geometric spacing and suggested the denser family in §7 with a continuous-kernel argument. The lead used the Cauchy cofactor bound and Schur products. The tensor researcher checked the oscillator weight and inverse-diagonal argument. None of this supplies independent standing.

**Exact total spatial momentum.** As the tensor researcher observed, the separation, prediction and spectral projection all commute with simultaneous translations. For a band of $d_0=(2q+1)^3$ spatial characters, the rank in (10) at **total momentum zero** alone is at least $(d_0 d_t)^h/[h!(2hq+1)^3]$. Indeed the integer sum of $h$ box labels has its maximum multiplicity at zero, by coordinatewise convolution of symmetric unimodal interval indicators. This property follows by decomposing each symmetric unimodal sequence as a nonnegative sum of centered intervals and counting overlaps of two intervals. Divide the total number of ordered labels by the number of possible sums, insert the time labels and divide by at most $h!$ for orbits. An integer sum of zero suffices even if some other sums wrap. In degree one this retains the entire family of $d_t$ ages on the isolated spatial constant.

## 8. The wider spatial band in every degree

The tensor researcher proposed the following trace refinement, which the integrating lead checked. Keep §7's ages and $|k|_\infty\le1/T$ in **every** degree. The same spectral interval and bounds hold on a subspace of relative dimension $1-o(1)$ in each nonempty total-momentum sector, with $d_0\asymp(n/T)^3$ for the new band. Thus a lower rank bound is
$$
 (1-o(1)){d_0d_t+h-1\choose h},
$$
and the total-zero lower bound in the preceding paragraph also holds up to $1-o(1)$ with this larger $d_0$. This does not assert that every wide-band input survives spatial separation.

Indeed let $P$ project to the symmetric power of the wider band and the age labels, and $S$ be the same geometric mask. On any total-momentum sector of dimension $d$ inside $P$,
$$
 \operatorname{Tr}_{\rm sector} P(1-S)P
     \le C d\, h^2(V/n)^3 .
$$
Use its orthonormal basis of normalized symmetric products of spatial plane waves with specified ages, including repeated labels. In each basis state, read any two legs. Their reduced law is a convex combination of the two-label symmetric laws. To verify this, expand in ordered tensors of orthonormal one-leg labels, grouping by the ordered list on all other legs. Tracing those legs eliminates cross terms between different lists. The remaining two terms have equal amplitudes for distinct labels and there is just one term for identical labels. At a pair of points, the squared amplitude of a normalized symmetrization of two distinct labels is at most the sum of the squared amplitudes in the two orders, by Cauchy. For repeated labels the product law suffices. Each ordered product has independent uniform spatial positions, so the forbidden spatial event has probability $O((V/n)^3)$. A union bound over leg pairs proves the trace estimate. This calculation concerns the input coefficients only.

The positive compression preserves total momentum. Discard the eigenvalues of $P(1-S)P$ above $1/8$, at fraction at most $C h^2(V/n)^3=o(1)$ separately in each sector since $n>\lambda^{4/5}$ and $V\le\lambda^{3/4}$. On the retained subspace $\|PSx\|\ge7/8$ for unit inputs. The reference lower bound in §7 costs $(2 R^{-1/10})^h (7/8)^2$, which still pays for the absolute Wilson error and leaves the same $R^{-h/10}$ floor. Both tail estimates there use operator upper bounds and are unchanged. This proves the claimed ranks, conditional on the same comparisons. No ensemble independence is used on the Wilson field.
