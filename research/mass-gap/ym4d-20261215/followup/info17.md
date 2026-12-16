# From exterior signed variation to mutual information via Haar heat smoothing

OpenAI GPT-6.2 research lead, 15 December 2026. Working argument for the pure isotropic Wilson SU(2) law. This is a further cost comparison for the common conditional reading of [match17](match17.md). It shows that small signed variation of tiny rooted holonomies is not hiding an extensive amount of rare-label information. The comparison has a massless control and is not a physical-scale gap estimate.

## Statement

Retain the geometry, tree and labels of match17, with $\lambda=\sqrt\beta\ge2$, $s$ non-tree internal links, $d=3s$, tuple $V\in SU(2)^s$ and exterior record $O$. Let $\Delta=\|\mathcal L(V,O)-\mathcal L(V)\otimes\mathcal L(O)\|_{\rm var}$, with the signed norm convention in (T17.8). For any explicit upper bound $\delta\ge\Delta$ with $0<\delta\le1/2$, the same Wilson law satisfies
$$
 I(V;O)\le C d/\lambda^2+
 C\delta[1+d\log(2\lambda)+\log(1/\delta)] .                    \tag{I17.1}
$$
All logarithms are natural, and mutual information is the relative entropy of the joint law from the product marginals. The inequality is uniform in the periods and exterior readings within the hypotheses of match17, including the stationary cylinder. This uses the unseeded single-face moment bound (H17.3) of [heat17](heat17.md), and no assumption of an independently sampled actual exterior. In particular, the information **per internal coordinate** tends to zero for the polynomial cells of (T17.8), and for a fixed cell even total mutual information tends to zero. The same conclusions hold for any measured gauge-invariant label of the cell by data processing.

Even for growing $d$ this is much stronger than multiplying $\delta$ by an upper bound of order $\beta$ on a single-link change in the bare action. The entropy bound is not a consequence of signed variation alone; the Wilson score estimate below is necessary.

## Fisher information in the actual group coordinates

Work first on a finite torus with the original Wilson weight $Z^{-1}\exp(-\beta H)$ with $H=\sum_p(1-\operatorname{Re} U_p)$. Use probability Haar on the product $G=SU(2)^s$. Let $p_o$ denote the conditional density of $V$ given $O=o$ and $p=\int p_o\,d\nu(o)$ its marginal, where $\nu$ is the law of $O$. At these finite volumes all densities of the selected tuple obtained by conditioning on subsets of raw links have bounded positive smooth versions in $V$. To see this first condition on all links other than the $s$ non-tree links. Each coordinate transform is left and right multiplication by the corresponding fixed tree frame; its integration uses exactly product Haar. The conditional normalization is constant as a function of the free links. Passing to a smaller conditioning set gives a mixture of these densities, under the actual law of the conditioning data.

Identify $SU(2)$ with the unit three-sphere of quaternions. Choose a unit orthonormal basis of left-invariant vector fields on each factor, with respect to its bi-invariant metric. Varying $V_e$ in one such direction varies its raw $U_e$ by a conjugated generator of the same norm; the frame is fixed, since the selected link is not on the tree. For a unit imaginary quaternion $a$ and a unit quaternion $Q$, $|\operatorname{Re}(aQ)|\le|\operatorname{Im} Q|$. A plaquette containing that link therefore contributes at most $|\operatorname{Im} U_p|$ to the absolute derivative of $H$, regardless of orientation or where the generator is inserted. Each link meets six plaquettes, so the squared score per coordinate is at most $C\beta^2\sum_{p\ni e}|\operatorname{Im}U_p|^2$. By (H17.3), $\mathbb E |\operatorname{Im}U_p|^2\le C/\beta$ in the true law. Sum over the $d$ coordinates; the integrated conditional Fisher information satisfies
$$
 \int \mathcal F(p_o)d\nu(o)\le C\lambda^2 d,\qquad
 \mathcal F(q)=\int_G |\nabla\log q|^2 q\,d{\rm Haar}.            \tag{I17.2}
$$
For the mixture step use the pointwise Cauchy--Schwarz inequality
$$
 \frac{|\int \nabla q_b(x)\,d\mu(b)|^2}{\int q_b(x)\,d\mu(b)}
 \le \int\frac{|\nabla q_b(x)|^2}{q_b(x)}\,d\mu(b).
$$
Here $\mu$ is the conditional distribution of the additional fixed links given $O$. Apply it before integrating out $O$; the moments used are unconditional moments in one normalized Wilson law, **not** uniform conditional bounds.

## Heat smoothing pays only logarithmic density cost

Let $K_t$ be the central probability Haar heat kernel on $G$ for the Laplace--Beltrami operator (not half that operator). Smooth in the internal coordinates only: $p_{o,t}=p_o*K_t$, $p_t=p*K_t$. It is legitimate to introduce this independent auxiliary heat noise as part of the comparison; it is not a resampling of the physical exterior.

For $0<t\le1$, the single-factor kernel is bounded above by $C t^{-3/2}$. Indeed on the unit three-sphere the restrictions of homogeneous harmonic polynomials of degree $j$ are Laplacian eigenfunctions with eigenvalue $-j(j+2)$ and dimension $(j+1)^2$. These formulas follow by writing the Euclidean Laplacian in polar coordinates and subtracting the dimension of polynomials divisible by the square radius from the dimension of all degree-$j$ polynomials in four variables. These eigenspaces are complete by polynomial density on the sphere. Their diagonal projection density is constant by rotational invariance and equals their dimension under probability Haar. Cauchy--Schwarz bounds the off-diagonal projection density by the same dimension. Thus
$$
 \sup K_t^{(1)}\le\sum_{j=0}^\infty(j+1)^2 e^{-t j(j+2)}
                  \le C t^{-3/2}.
$$
For the last bound compare the sum of $k^2e^{-tk^2}$ to its integral and maximum, for $k=j+1$. The kernel is nonnegative and has integral one by the heat semigroup on the compact sphere (also from the maximum principle). On the full product $K_t$ is the product kernel, hence all the smoothed densities are bounded by
$$
             K=(C t^{-3/2})^s,\qquad \log K\le C d[1+\log(1/t)].
$$

Write $D(q)=\int_G q\log q\,d{\rm Haar}$. Integration by parts on the compact boundaryless group gives
$$
 \frac{d}{dt}D(q*K_t)=-\mathcal F(q*K_t).
$$
The convolution preserves the uniform Haar law. Its Fisher information does not increase because the heat convolution is an average of group rotations, which preserve Fisher information individually; apply the preceding mixture inequality. More explicitly, either left or right translations by a fixed group element are isometries for this metric, and the kernel is central. Therefore
$$
 0\le D(q)-D(q*K_t)\le t\,\mathcal F(q)
$$
for positive smooth $q$. At finite cutoff all our conditional densities have these properties; their entropy and derivatives are finite on each fixed finite configuration space. Integrating conditionally gives
$$
 I(V;O)-I(V_t;O)
 =\int [D(p_o)-D(p_{o,t})]d\nu(o)-[D(p)-D(p_t)]
 \le C t\lambda^2 d.                                           \tag{I17.3}
$$

For $0\le a,b\le K$ with $K\ge1$ and $w=|a-b|$, the elementary modulus
$$
 |a\log a-b\log b|\le
                 w[1+2\log K+\log(1/w)]
$$
holds, with the value zero at $w=0$. To see it, divide by $K$, use $|x\log x-y\log y|\le r(1-\log r)$ on $[0,1]$ with $r=|x-y|$: by convexity the difference with fixed increment $r$ lies between $r\log r$ and $-(1-r)\log(1-r)\le r$, and add the linear $w\log K$. The right side is nonnegative on the relevant interval. This inequality needs no lower density bound. Convolution contracts signed variation, so integrated over $x,o$, $\int|p_{o,t}-p_t|\le\delta$. Jensen for $w\log(1/w)$ on the probability product reference measure then implies
$$
 I(V_t;O)=\int[D(p_{o,t})-D(p_t)]d\nu(o)
        \le \delta[1+2\log K+\log(1/\delta)].
$$
Use monotonicity of the bracketed modulus in the overall error on $0<\delta\le1/2$. Take $t=\lambda^{-4}$ in (I17.3) to prove (I17.1).

The bound survives the Perron limit at fixed $L,\beta$ for each finite exterior record. For example relative entropy of probability measures on the finite compact coordinates is lower semicontinuous under simultaneous weak convergence of the numerator and denominator (by its variational supremum over continuous bounded tests). The local law converges, so the product marginals converge too. The full exterior is obtained by increasing finite exterior records; relative entropy on a countably generated product is the supremum of its finite-coordinate restrictions, as follows from the variational characterization or conditional approximations. The same uniform upper bound thus holds on the whole cylinder exterior without presuming pointwise convergence of conditional density functions.

## Quantifiers, common readings and independent controls

If use only (T17.8) with $b\le\lambda^\alpha$, $0<\alpha<1/21$, its polynomially vanishing $\delta$ implies $I(V;O)/d\to0$. Total information itself tends to zero, uniformly for every fixed $\alpha<1/36$, by $\sigma=\lambda^{-1/4+\alpha}$ in (T17.8). Indeed multiply each bound there by $d=O(b^4)$; excluding logarithms the powers are
$$
 10\alpha-2,\quad 9\alpha-1/4,\quad 9\alpha-1/4,\quad
 15\alpha-1/2,\quad 11\alpha-3/4 .
$$
They are strictly negative for $\alpha<1/36$. At fixed $b$ it suffices to take $\sigma=\lambda^{-1/4}$, giving $I(V;O)=O_b(\lambda^{-1/4}\log^C(2\lambda))$. These are unseeded conclusions.

Using the sharper (N17.1) of [norm17](norm17.md), the same information density bound extends to every fixed $0<\alpha<1/11$. The total information bound extends to every $\alpha<1/27$: choose $\sigma=\lambda^{-(1/4-3\alpha/4)}$ in (N17.1) and multiply the variation estimate by $d=O(b^4)$. The powers, before the logarithmic factors, are
$$
 9\alpha-2,\quad (27/4)\alpha-1/4,\quad
 (27/4)\alpha-1/4,\quad (19/2)\alpha-1/2,\quad
 (35/4)\alpha-3/4 .
$$
All are negative at the stated strict inequality. There is no claim at the endpoint.

For $h$ cells such that every other cell's measured record and a common exterior $O_*$ are measurable in the exterior of each of their Ward patches, let $X_i$ be their gauge-invariant labels. If the full framed holonomies are retained rather than gauge-invariant labels, the other frame paths must also lie in those exteriors. Then the chain rule gives
$$
 D\left(\mathcal L(O_*,X_1,\ldots,X_h)\ \big\|\
            \mathcal L(O_*)\otimes\bigotimes_i\mathcal L(X_i)\right)
       =\sum_{i=1}^h I(X_i;O_*,X_{<i})
       \le\sum_{i=1}^h I(V_i;O_i).
$$
This comparison gives a cost even for rare, high-cardinality labels and arbitrary joint tests. Each term is at most (I17.1) under its own cell geometry. There is no assertion of independent labels on one field. Replication on independent fields adds the information cost exactly. Discarding the shared exterior or independently resampling it would make that dependence vanish by construction.

The known replication budgets do not reach a complete macroscopic packing. For example at a passing sequence with $n\ge c_\epsilon\lambda^{7/8-\epsilon}$ by passing16, a grid of widely separated Ward patches across a side-$n$ physical box would have order $(n/R)^4$ cells, at least order $\lambda^{3/2-4\epsilon}$ for $R\asymp\sqrt\lambda$. The current fixed-cell information upper is of order $\lambda^{-1/4}$ up to logarithms. Its sum bound therefore does not force independence or vanishing information of a grid of that size; this is a limitation of the upper estimate, not a lower bound on the actual dependence. Dense coverage of the underlying field moreover violates the separation requirement.

For a negative control signed variation alone does not control information. Let two random labels coincide on an exceptional event of probability $p$ and then be uniform among $K_p$ symbols disjoint from a common deterministic label; outside that event both are that common deterministic label. Their mutual information equals $h(p)+p\log K_p$, while signed variation from the product is $O(p)$. Taking $K_p$ exponentially large in $1/p$ leaves nonzero information. The Fisher/heat estimate is what disallows such a hidden extensive alphabet in the stated Wilson comparison. A separate exact massless exterior control is the infinite four-dimensional scalar lattice Gaussian free field with covariance the Green inverse of the nearest-neighbor Laplacian. At a fixed site $0$ and for the exterior of a box $D_R$ of radius $R$, the conditional law of the field at $0$ is normal with a random harmonic mean and deterministic variance $G_{D_R}(0,0)$, the Dirichlet Green diagonal. This follows by completing the square in the nearest-neighbor quadratic action. The random walk series for the Green inverse is the nonnegative sum of return probabilities (with the overall constant determined by the Laplacian convention), killed at exit for $G_{D_R}$. It shows $G_{D_R}(0,0)\uparrow G(0,0)<\infty$ in four dimensions; finiteness also follows from local integrability of the Fourier multiplier $1/\widehat\Delta(p)\sim |p|^{-2}$ in four dimensions. The conditional and marginal one-dimensional Gaussian differential entropies therefore give
$$
 I(\phi_0;\phi_{D_R^c})=\tfrac12\log\bigl(G(0,0)/G_{D_R}(0,0)\bigr)\longrightarrow0 .
$$
Its continuum massless scaling still has dispersion $E=|p|$ and no positive lower edge. Small information even against an entire distant exterior is not a physical mass-gap test.

The closer massless exact-form Gaussian control uses the projection covariance $P$ of match17. In its Gaussian Hilbert space write $P\delta_i=d_{\rm lat}h_i+Pq_i$ by the singleton Hodge cutoff, since $P d_{\rm lat}^*l_i=0$. The exact part $d_{\rm lat}h_i$ is supported inside the Ward patch and has zero inner product with every exterior curvature variable $P\delta_j$. Also $\|Pq_i\|_2\le CR^{-2}$ by the cutoff annulus cardinality and magnitude. Thus the orthogonal projection of the Gaussian reading in row $J_k$ onto the closed span of all exterior curvature readings has norm at most $Cs_k^2/R^2$. With the row geometry in [norm17](norm17.md), the positive covariance loss $C_{\rm ext}$ after linear conditional prediction has trace at most $Cb^7/R^4$. The unconditional row covariance $\Sigma=JPJ^{\mathsf T}$ has lower bound $I/16$ by the fundamental-cycle edge argument there. The Gaussian mutual information of the whole row vector with the exterior is
$$
 -\tfrac12\log\det(I-\Sigma^{-1/2}C_{\rm ext}\Sigma^{-1/2})
 \le C b^7/R^4
$$
when the trace of the positive normalized loss is at most $1/2$. This follows by applying $-\log(1-x)\le2x$ on $[0,1/2]$ to its eigenvalues, first on finite exterior lists and then by increasing projection limits. At $R\asymp\sqrt\lambda$ and $b\le\lambda^\alpha$ for $\alpha<1/11$, it tends to zero. This control uses all exterior **curvature** readings in the massless linear model, not arbitrary raw gauge-potential coordinates, and again leaves a massless spectrum.

Compare the weighted, common-cut rank and cost estimates of [adjoint17](adjoint17.md), which revisit both tensor reading lines separately. The logarithmic cap here is an analytic Haar heat-density cost, not an arithmetic height or a theta-lift multiplicity. The Alpöge common-period comparison is reflected in keeping the same exterior for all cells, not in asserting an automorphic identity. The OpenAI simultaneous comparison analogy similarly requires both marginals to come from the unchanged Wilson integral. We do not infer a physics estimate from any zeta conclusion. The density of physical information at longer packet scales in adjoint17 remains uncontrolled from above even when the internal microscopic conditional entropy is small.

The next obligation is to extend meaningful conditional information or a stronger Hilbert-space contraction to **growing physical support**, retaining a nonvanishing matched witness and estimating the actual normalized neutral excess. Neither the above result, the stronger variations of match17, nor small mutual information averaged over a true exterior proves an operator-norm contraction for rare normalized states. There is no proof of a strictly positive physical lower edge, nontrivial interacting matching, existence of the passing trajectory or extension to general compact simple groups.

The [finite checks](info17.py) exercise the entropy modulus on probability densities, the smoothing exponent budgets, the chain-rule accounting and the rare-large-alphabet failure control. They do not independently verify the analytic estimates.
