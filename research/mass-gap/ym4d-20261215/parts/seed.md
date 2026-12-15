# An exponential neutral trace lower bound from local Wilson plaquettes

Written argument, exploratory. No continuum lower gap follows. This gives a necessary scale for a seed on the actual lattice and a control against mistaking a nearly Haar family of loop readings for the full neutral transfer.

## Claim

Let the spatial slice be a periodic $n^3$ lattice, $n\ge4$, with isotropic Wilson weights $\exp(\beta\,\mathrm{tr}(U_p)/2)$, $\beta\ge1$. Write $P$ for the physical transfer divided by its largest eigenvalue. A neutral state is invariant under the three electric centre cuts of Stage0. Let $\rho_i^0$ denote the **excited** neutral transfer eigenvalues with multiplicity. There is a numerical $c\in(0,1)$ independent of **both** $n$ and $\beta$ such that with $N=\lfloor n/2\rfloor^3$,
$$
 \boxed{\displaystyle
 \sum_{i\ge1}(\rho_i^0)^t\ \ge\ (1+c^t)^N-1 \qquad (t\ge1).}
 \tag{1}
$$
At least $cN/2$ excited neutral eigenvalues are $\ge c/2$. The rank-one seed at time $w$ in Stage0 requires $(1+c^{2w})^N\le25/21$, so even on a logarithmically running trajectory it fails whenever $w=o(\log n)$. This leaves $w$ proportional to $n$ open. No useful numerical value of $c$ is claimed.

**Idea.** Use a frequency of order $\sqrt\beta$ in each plaquette class angle, then take every square-free product on disjoint plaquettes. Orthogonalize those products in the vacuum measure. Test each residual against its **original** product through opposite square roots of the transfer. The original product has bounded inverse cost per plaquette. The residual has a conditional variance lower bound per plaquette.

## Transfer conventions

Use product probability Haar measure. Let $M$ multiply by the exponential of half the spatial plaquette exponent. Let $K$ be the product of normalized single-link convolutions by $k(g)\propto e^{\beta\,\mathrm{tr}(g)/2}$. On gauge-invariant vectors the transfer, up to a positive scalar, is $MKM$ by integration over the temporal gauges. The full $MKM$ has strictly positive continuous kernel and commutes with site gauges and centre shifts. Its simple positive normalized top vector $\psi$ is invariant, so its top eigenvalue $\lambda$ is the physical one. Put
$$
 u=M\psi/\sqrt\lambda,\qquad K u=\sqrt\lambda\,\psi/M,\qquad
 \pi=\psi^2=u K u.
$$
The stationary two-slice probability has density $u(X)K(X,Y)u(Y)$. For gauge-invariant real $f$,
$\langle\psi f,P\psi f\rangle=\|K^{1/2}(u f)\|^2$.

## The inverse cost of a product

Take any set $B$ of $q$ distinct links. Decompose in tensor Fourier degrees $\mathbf l$ on $B$ only, where $l=0,1,\ldots$ has spin $l/2$. Write $S=\sum_{e\in B}l_e$ for the corresponding diagonal operator, $b=\sqrt\beta$, and $\|v\|_a=\|\exp(a S/b)v\|_2$. For fixed $a>0$ and nonnegative $v\in L^2$,
$$
  \|K^{1/2}v\|_a\le C_a^q\|K^{1/2}v\|_2.                     \tag{2}
$$
To see this, independently rotate each $X_e$ in the kernel by an angle $s$ about a uniformly random unit Lie algebra axis. Continue the averaged bilinear form with endpoints $v,v$ to $s=i\,4a/b$. Each normalized character of degree $l$ becomes the average of $e^{4a(l-2j)/b}$ for $j=0,\ldots,l$, at least $e^{2al/b}/4$ by keeping $j\le l/4$. The absolute value of the continued rotated kernel is bounded pointwise by the original times $\exp(q\beta(\cosh(4a/b)-1))$, since the real part of each rotated half-trace is the original half-trace times $\cosh(4a/b)$. The exponent is bounded by $q(\cosh(4a)-1)$ using $b\ge1$. Positivity of $v$ now proves (2). Continuation is valid at fixed volume by the entire exponential kernel and its absolutely locally convergent character expansion, since its degree multipliers $k_l=I_{l+1}(\beta)/I_1(\beta)$ decay factorially. These multipliers follow by integrating the class character against the tilted radial measure, proportional to $e^{\beta\cos\theta}\sin^2\theta\,d\theta$. In detail, the rotation average acts on the degree-$l$ factor by $\chi_l(s)/(l+1)$ by Schur’s lemma. The continued form is therefore a sum of squared degree norms of $K^{1/2}v$, each multiplied by the product of the continued normalized characters. This justifies the lower estimate without any assumption of spatial independence.

If $F$ is a polynomial in these links of degree at most $A b$ **per link** and $\|F\|_\infty\le1$, then
$$
 \|K^{-1/2} F K^{1/2}v\|_2 \le C_A^q\|v\|_{a(A)}.           \tag{3}
$$
A degree $d$ multiplier changes each $l_e$ by at most $d$ by the $SU(2)$ tensor product rule. For adjacent degrees
$$
  1\le k_l/k_{l+1}=(2l+4)/\beta +I_{l+3}(\beta)/I_{l+2}(\beta)
       \le 1+(2l+4)/\beta .
$$
The recurrence is the Bessel recurrence. The successive Bessel ratio $I_{m+1}/I_m$ is the mean of $x$ in the probability proportional to $e^{\beta x}(1-x^2)^{m-1/2}$ on $[-1,1]$, hence in $(0,1)$. Split degrees into boxes of width $\lceil b\rceil$ per coordinate indexed by $\mathbf r\ge0$. At most $D_A^q$ output boxes meet the image of a fixed input box, and conversely. On such a pair the ratio of any two patch multipliers, including spread within each box, is bounded by $\exp(C_A(q+\sum r_e))$. Indeed per link there are at most $(A+4)b$ adjacent comparisons, each costing at most $C_A(1+r_e)/b$ in logarithm. Exterior multipliers cancel. The ordinary compressed multiplication between two boxes has norm at most one. Hence the squared output norm is at most
$$
 D_A^{2q}\sum_{\mathbf r}\exp(C_A(q+\sum r_e))\|v_{\mathbf r}\|^2,
$$
by Cauchy–Schwarz at each output box. Since $S/b\ge\sum r_e$ on the input box, this proves (3) for suitable $a(A)$. The inverse expression is defined first on finite Fourier truncations. The estimate and closedness of the inverse give its stated domain by truncating the input. Constants may increase between displays, always independently of $q$.

## Trial space

Choose plaquettes parallel to axes 1 and 2 with base coordinates $(2i,2j,2k)$, where each index ranges from zero to $\lfloor n/2\rfloor-1$. These $N$ plaquettes have disjoint links. Select in each its first positive link in direction 1. No plaquette contains two selected links since its two parallel links differ by a single transverse step.

For each plaquette put $A_p=\cos(m\theta_p)$ where $\cos\theta_p=\mathrm{tr}(U_p)/2$ and $m=\lceil C_0 b\rceil$. For a subset $J$ of size $j$ let $F_J=\prod_{p\in J}A_p$. This is a polynomial on $4j$ links of degree at most $m$ per link, bounded in modulus by one. Thus (2) and (3) with $v=K^{1/2}u$ in (3) and $\|K^{1/2}u\|=1$ give
$$
 \|K^{-1/2}F_J K u\|\le C^j .
$$

The stationary law of a slice is the interior marginal of the three-slice density
$$
 \lambda^{-1}u(Y)K(Y,X)M(X)^2K(X,Z)u(Z).
$$
Condition on all links of this cylinder except the selected links in $X$. These links are then independent, each with a density proportional to $e^{z\cdot x}$ on the unit sphere $S^3$, $|z|\le6\beta$, by its six incident plaquettes. This also holds in the holonomy coordinate, by quaternion multiplication.

The conditional variance of each $A_p$ is at least $1/4$ for a sufficiently large fixed $C_0$. Indeed the density $p$ relative to Haar is bounded by $C b^3$ by integrating over a cap of radius $1/b$ at its maximum, where the exponent is within three of the maximum. Thus $\mathbb E_p|\cot\theta|\le C b$ by splitting off the two caps at the poles of $\theta$ of radius $1/b$. Also $\mathbb E_p|\nabla\log p|^2=-\mathbb E_p\Delta\log p\le18\beta$. Integrating the divergence of $\sin(k\theta)\partial_\theta$ against $p$ gives
$|k\,\mathbb E_p\cos(k\theta)|\le 2\mathbb E_p|\cot\theta|+(\mathbb E_p|\nabla\log p|^2)^{1/2}\le Cb$.
Choose $C_0$ so that both cosines at $k=m,2m$ have absolute means at most $1/4$. The variance bound follows by the double-angle identity.

Order the subsets by nondecreasing size, starting with the empty set. Subtract from $F_J$ its $L^2(\pi)$ projection on all earlier products, giving the residual $g_J$. Conditional on the exterior just specified, each earlier product misses at least one factor in $J$. The product of conditionally centered factors in $J$ is then orthogonal to every earlier product, and its scalar product with $F_J$ equals its squared norm. Thus the conditional squared norm of $g_J$ is at least the product of the conditional variances, at least $4^{-j}$. The unconditional bound follows by integration. Normalize $f_J=g_J/\|g_J\|_\pi$. Since $\pi=uKu$,
$$
 2^{-j}\le\|g_J\|_\pi=\langle f_J,F_J\rangle_\pi
 =\langle K^{1/2}(u f_J),K^{-1/2}(F_J K u)\rangle
 \le C^j\sqrt{\langle\psi f_J,P\psi f_J\rangle}.
$$
The vectors $\psi f_J$ are orthonormal, gauge invariant and centre neutral, and those with $j>0$ are perpendicular to the vacuum. With $c=(2C)^{-2}<1$, the spectral Jensen inequality for $x^t$ gives a diagonal entry of $P^t$ at least $c^{jt}$ on each such normalized vector. Summing gives (1). Using only the singletons, the variational principle gives a sum at least $Nc$ over the first $N$ excited neutral eigenvalues, proving the counting claim since all eigenvalues are at most one.

The weaker NeutralPhysicalSeed tail test at time $t$ requires $(1+c^t)^N\le3/2$. The convolution is trace class since the degree multipliers are summable against the squared dimensions on each of finitely many links. Thus all traces for $t\ge1$ exist. For the rank-one test, minimizing the squared Hilbert–Schmidt error over the unit vector and scalar of Stage0 gives $R/(1+R)$, with $R=\sum_{i\ge1}(\rho_i^0)^{2w}$. The minimizing unit vector is the vacuum, since it maximizes the linear cross term. The scalar multiplying the vacuum-normalized transfer power is then $1/(1+R)$. Requiring the squared error to be at most $4/25$ gives $R\le4/21$.

## Control on genuinely populated modes

Give every positive spatial link to exactly one straight coordinate line. Subdivide each line cyclically into segments of length at least $d\ge3$. Observe the ordered product along **every** segment simultaneously, in all three directions, without any restriction on functions of these products. The segments may meet at interior vertices. There is no claim for overlapping edge sets or smeared links. With $M_s$ the number of segments put
$$
 q=\frac{4\beta}{1+4\beta},\quad y=q^d,\quad
 \epsilon=\frac{1+y}{(1-y)^3}-1,\qquad
 \delta^2=\left(1+\frac{4\epsilon^2}{1-\epsilon}\right)^{M_s}-1
 \quad(\epsilon<1).
$$
Let $\Pi$ project onto functions of the readings in $L^2(\pi)$ and write $v_i$ for excited neutral orthonormal eigenfunctions in this representation (divide the transfer eigenvectors by $\psi$). Then
$$
 \sum_{i\ge1}(\rho_i^0)^2\|\Pi v_i\|_2^2\le\delta^2.
 \tag{4}
$$

In the stationary two-slice cylinder condition on the initial slice, all links off a segment in the final slice, and one further future slice so that the final slice is interior. The links in the segment are then independent, since no plaquette uses two of them. Each has a translated central law of parameter $0\le z\le6\beta$. For $m\ge1$, the tilted scalar representation of $I_{m+1}(z)/I_m(z)=\mathbb E X$ from (3) gives
$$
 (2m+1)\mathbb E X=z\mathbb E(1-X^2)\le2z(1-\mathbb E X).
$$
This follows by integrating the derivative of $e^{z x}(1-x^2)^{m+1/2}$. Thus every such ratio is at most $q$, with the value at zero given by continuity. The degree-$l$ convolution norm is at most $q^l$ by multiplication, since translation acts by unitary matrices. The ordered product along the segment has degree-$l$ Fourier matrix of norm at most $y^l$. Peter–Weyl inversion bounds the density relative to Haar between $1-\epsilon$ and $1+\epsilon$, using $\sum_{l\ge1}(l+1)^2 y^l=\epsilon$ and absolute convergence. These bounds survive integrating out the future and conditioning on fewer off-segment variables.

Reveal the readings in any order. Given the earlier readings, the next density $p$ with the initial slice fixed and the next density $r$ without it both satisfy these bounds because the segments have disjoint edges. Hence $\int p^2/r=1+\int (p-r)^2/r\le1+4\epsilon^2/(1-\epsilon)$. Integrate the squared likelihood ratio for the whole list against the unconditional reading law, starting from the last reading. Successive conditional integrations give an upper bound of $1+\delta^2$. The centered conditional-expectation operator from the readings to the initial slice therefore has squared Hilbert–Schmidt norm at most $\delta^2$. Adjunction and restriction to the neutral eigenbasis give (4). The unprojected kernel $MKM$ used here suffices since all neutral **physical** eigenvectors are also its eigenvectors.

There are at most $3n^3/d$ readings and $y\le e^{-d/(1+4\beta)}$. For any fixed $\eta>0$, taking $d\ge (3/2+\eta)(1+4\beta)\log n$ gives $\delta^2=O(n^{-2\eta})$. For $d/[(1+4\beta)\log n]\to\infty$ the decay is faster than every inverse power of $n$. This includes $\beta=O(\log n)$ and $d\ge(\log n)^3$. Yet by (1) the sum of $\|\Pi v_i\|^2$ over at least $cN/2$ actual eigenstates with $\rho_i^0\ge c/2$ is at most $4\delta^2/c^2$. Even a network of products consuming every raw edge can miss these states. Furthermore, restrict to **excited neutral** states of physical energy at most a fixed $E_{\max}$, with energy defined as $-\log(\rho_i^0)/a$ at spacing $a$. Their eigenvalue ratios are $\ge c/2$ at fine enough spacing. Their total projected weight therefore tends to zero, regardless of whether this window is populated. The vacuum has projected weight one and is excluded. Bare product projections cannot certify the missing trace by a uniform observability inequality unless there are eventually no such excitations. To distinguish a blocking rule from this failure one should test retained spectral weight on genuine local fields.

## Boundary, provenance and tests

The first unresolved estimate is the upper bound on the complete neutral trace at a time proportional to the spatial size. The lower bound in (1) can be exponentially small there. Unlike a criterion for the physical gap, these arguments survive other ultraviolet situations with very different infrared behavior.

- The transfer convention goes back to [Martin Lüscher (1977)](https://doi.org/10.1007/BF01614090). The single-link Bessel formulas use [NIST DLMF 10.29](https://dlmf.nist.gov/10.29) and [10.32](https://dlmf.nist.gov/10.32).
- The calculation builds on the centered-loop witness of [PR 10114, §2](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md#L106-L162). The dense product control uses the single-link bound and cylinder method in [row 2330, Lemma 3.1 and Theorem 3.2](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmtep-crux-carbon.md). The joint products here need no gauge averaging at internal vertices. See also row 2334 for limitations of other claims of that note, and the fresh attack §§361–362 on finite representations. The targeted search included weak boxes, twist ratios and the [Tomboulis–Yaffe inequality as extended by Takuya Kanazawa](https://arxiv.org/abs/0808.3442). No priority claim.
- A diagnostic algebra check in tests/seed.py uses exact finite geometry, a correlated mixture with conditional product structure, representation weights and the rank-one cutoff. It tests incorrect wrapping, loss of conditional independence and a perturbed cutoff. This is neither a numerical simulation nor a verification of the uniform analytic estimates.
