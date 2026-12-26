# CR201. Pressure at one shrinking source tests the scalar band

26 December 2026 UTC. Working argument on ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$. Use the **volume-first** laws of [MT200 §§1–4](match200.md), their site reflections, cone and array bounds, with inverse spacing $M$ and both half weights, integrated time links and actual Perron division in the transfer. No empirical input. This gives an exclusion for linear plaquettes on specified logarithmic tunings. The test for general scalars remains open.

## 1. Two quadratic insertions for arbitrary second moments

Take a centered real scalar $h$ supported on $[-w,w]^4$, $\|h\|_2\le1$ in that law, $w=\lceil Cb\rceil$, $1\le b=o(M)$. Choose $d=2w+2$. At fixed parameters put one identical factor $f$ in each $d$-cube centered on $d\mathbb Z^4$, strictly inside the cube. Write $\psi(f)$ for the log of the partition ratio per **block** in the thermodynamic limit, multiplying the Wilson integrand by these factors. Take
$$
       A_h(t)=\max_{\pm}\psi\big((1\pm th)^2\big),\qquad t>0 .
$$
These pressures are finite even for unbounded $L^2$ marks with no exponential moments. Indeed the finite local laws are equivalent to product Haar with density bounded above and below at fixed parameters, by the bounded touching action. Each factor has finite strictly positive Haar integral, and distinct active sets are disjoint. Cutting a box of blocks into subboxes changes the log partition by at most a constant per unit cut area, by deleting the touching plaquettes and integrating any unused links. The same holds for ordinary, modified and periodic partitions. Tiling with fixed subboxes then letting their side tend to infinity gives a common log pressure per block. For clarity, one may take common multiples of two test side lengths $r,s$ and compare both with that tiled box at error $O_{\beta,d}(1/r+1/s)$ per block. Boundary conditions on links outside the box change only the surface cost. Thus for the chosen infinite Gibbs law the normalized log expectation of the product over an expanding box converges to the same difference. The Gibbs conditional identity here follows from the finite Wilson specification on every fixed finite link set by local passage, first on continuous functions, then on measurable ones.

For $E>0$ fixed, let $k=\lfloor c_E M/d\rfloor$ with $c_E>0$ sufficiently small. For all large $M$,
$$
 \boxed{\qquad k^3\|P_{[0,E]}Vh\|^2
     \le C_E\,\frac{\exp(k^4 A_h(t))-1}{k^5t^2}.\qquad}             \tag{1}
$$
This includes the invariant term. In particular take $t=k^{-5/2}$. A uniform $k^4 A_h(t)=o(1)$ eliminates **all** the MT200 separated arrays of spatial size $L\asymp M$ at that band by MT200 (6). Real marks suffice by splitting complex marks. Conversely one scalar of squared weight at least $a k^{-3}$ forces
$$
             k^4 A_h(t)\ge \log(1+c'_E a k^5t^2)                   \tag{2}
$$
at every $t>0$. This is a necessary response to a source. A large pressure need not produce a vector in the chosen law.

### Proof

Take $Y=\sum_{x\in\{0,\ldots,k-1\}^4}\tau_{dx}h$. The image $VY$ has the corresponding product of three spatial geometric sums and the temporal sum of powers of $R^d$ applied to $Vh$. On $[0,E]$ the temporal sum is at least $k e^{-c_E E}$ and each spatial modulus at least $k/2$ by the cone with small $c_E$. By raw contraction,
$$
                    \mathbb E |Y|^2\ge c\, k^8\|P_{[0,E]}Vh\|^2 .
$$
Here and below $V$ translates the first copy into the future as in MT200. Every other time translate is forward.

Set $f_z=|1+z h|^2$. For the product $F$ of these factors on the $k^4$ blocks, site reflection in one outer face gives $(\mathbb EF)^2\le\mathbb E(F\theta F)$ by reflection Cauchy against one. The reflected product fills the doubled rectangle because $h$ is scalar. Cycle through the four directions and repeat. At fixed parameters the pressure comparison gives $\mathbb EF\le\exp(k^4\psi(f_z))$. For unbounded factors truncate first in each finite reflection inequality and use monotone convergence. No divisibility condition is imposed on the cylinders used to take the original limit.

For $|z|=t$, $f_z$ is a convex combination of $(1+th)^2$ and $(1-th)^2$. We have $\psi(f_z)\le A_h(t)$. Here are details of the needed chessboard inequality. On an even torus of blocks expand the product of the combinations. For a fixed pattern of choices view the first axis as time. Each slab of thickness $d$ gives a real symmetric integral kernel between its two bounding spatial rows, because each block mark is invariant under normal reversal. Split ordinary spatial weights on the bounding rows in half and integrate all intermediate links. Each kernel is Hilbert–Schmidt by the strict support margin and finite Haar integral. If there are $D$ slabs, Schatten Hölder bounds the partition by the geometric mean of the $D$ partitions repeating a single slab throughout. Indeed for even $D$ the $D$th Schatten power of a symmetric kernel is the trace of its $D$th power. Repeat in the other axes. This bounds each pattern by the maximum of the two homogeneous partitions. Sum with the convex weights, divide by the ordinary partition and pass to the pressure limit. The temporary tori here compute the pressure only.

On this circle $F$ is the modulus squared of a polynomial in $z$ with constant coefficient one and linear coefficient $Y$. Angular Parseval gives $1+t^2\mathbb E |Y|^2\le\exp(k^4 A_h(t))$, which proves (1). The pressure comparison is on a single ordinary law. Treating the block readings as independent would replace the true pressure by $\log(1+t^2\|h\|^2)$, which need not bound it.

For comparison see Marek Biskup, [Theorem 5.8, (5.46) and Lemma 5.9, pp. 44–47](https://arxiv.org/pdf/math-ph/0610025#page=44), on coordinatewise dissemination and subadditivity. Here internal links allow unbounded square factors. [Heat18](heat18.md) already uses the Wilson slab Hölder argument for sparse tails. The extra step in (1) is extraction of the coherent linear term from a product with arbitrarily many higher terms.

## 2. Linear plaquettes on logarithmic trajectories

Let $p(\beta)$ be the ordinary thermodynamic log partition per lattice site, with the full action convention above. Define
$$
 D_\beta(u)=p(\beta+u)+p(\beta-u)-2p(\beta),\qquad
 B(\beta)=\liminf_{j\to\infty} j^2 D_\beta(1/j).
$$
Convexity and slopes in $[-12,0]$ give
$$
                      B\ge0,\qquad \int_0^\infty B(\beta)\,d\beta\le12.       \tag{3}
$$
Indeed $D_\beta(u)$ is the convolution of the nonnegative second derivative measure with the triangle $(u-|x|)_+$, of area $u^2$. The ordinary finite integrals and pressure exist also for negative real couplings by boundedness. Use Fatou. No pointwise convergence of finite-volume susceptibilities is used.

For **every** chosen volume-first law at $\beta$ with the stated reflections and cones, every centered elementary plaquette action $h_p$ obeys
$$
 \|P_{[0,E]} Vh_p\|^2\le C_E\,(1+B(\beta)) M^{-4}.                 \tag{4}
$$
Use any forward placement of a containing unit cube with its earliest time at or after the reflection plane. In particular when $B(\beta)<\infty$ the elementary action has no invariant part, as also follows directly below. The estimate is useful for sequences of $\beta$ only with the displayed dependence.

To prove this use the **uncentered** mark $a$ equal to one quarter the sum of the 24 plaquette actions in the boundary of $[0,1]^4$. Its sum over all cube translates equals the total action before multiplication by $\beta$. If $Y_k$ is its sum over $k^4$ unit cubes, the same reflection doubling at outer site planes with factors $\exp(\pm u a)$ gives
$$
    1+u^2\operatorname{Var}Y_k
     \le \mathbb E e^{uY_k}\mathbb E e^{-uY_k}
     \le \exp(k^4 D_\beta(u)).                                      \tag{5}
$$
The first step uses the cosh of the difference of two independent copies. Shared faces cause no problem since the homogeneous tiling counts each plaquette four times and the action near an outer boundary is bounded per face. For fixed $k$ take the lower limit along $u=1/j$. Thus $\operatorname{Var}Y_k\le k^4 B(\beta)$. The multiplier bound in §1 with $d=1$ proves (4) for the centered cube action. For the invariant part alone the same bound holds for every $k$ since translations fix that part, so send $k$ to infinity at fixed $\beta$.

About the cube center the signed coordinate permutations average any one face to $a/6$. The centered residual is nonscalar. The odd-direction proof of MT200 (2), (5) applies about this half-integer center. Swaps still use $x_i-x_j=0$ and axial generators now use $x_i=1/2$. All translated separating planes in the proof are still site, bond or translated swap planes. The residual is uniformly bounded, has no invariant part and costs $O_E(M^{-4})$ in squared band norm. This proves (4).

For any array of at most $C M^3$ such plaquettes with coefficient squared sum at most one the squared band norm is therefore at most $C_E(1+B(\beta))/M$ by Cauchy. Two consequences at logarithmic running are as follows.

* For every $c>0$, for Lebesgue almost every fixed real offset $a_0$, on $\beta_M=c\log M+a_0$ this bound tends to zero along **all integer** $M\to\infty$, for arbitrary choices among the admitted laws. Indeed for $a_0$ in any fixed bounded interval $I$,
$$
 \sum_{M\ge2}\frac1M\int_I B(c\log M+a_0)\,da_0 <\infty
$$
after omitting finitely many small $M$. At fixed $\beta$ the sum of $1/M$ over the applicable integers is bounded by a constant depending only on $I,c$. Apply (3) and Tonelli. On dyadic $M$ any fixed power of $\beta_M$ multiplying the array is also allowed, by summability of the polynomial in $\log M$ divided by $M$ along those sizes.
* In any window about $c\log M$ of width $W_M\le1$ with $M W_M/(\log M)^2\to\infty$, the bound for the **$\beta$-scaled** array vanishes outside a set of vanishing relative measure. This uses (3) and Markov. A prescribed offset or trajectory can still be exceptional. For a pointwise finite-source alternative to (3), (5) gives exclusion for the centered unscaled action if $k^4 D_\beta(k^{-5/2})\to0$ at $k=\lfloor c_E M\rfloor$.

[Coarse18](coarse18.md) proves stronger microscopic subtraction and contact identification on its equal-period windows. [Match19](match19.md) also controls prediction there. Equations (3)–(5) target the weaker three-dimensional array threshold on **every** indicated infinite law, including in much narrower absolute coupling windows. None of the arguments bounds the two general insertions of §1 by varying only the Wilson coupling.

## 3. Controls and decision

In the noisy Gaussian control of MT200 §6 with lattice mass $\mu/M>0$ and field multiplier $M^{-1/2}$, the log pressure for a uniform linear source $u$ per site is $u^2(1+M/\mu^2)/2$ relative to zero. Indeed the constant Fourier mode has exactly that covariance $1+M/\mu^2$. For fixed $\mu>0$, $k=M$, the right exponent in (5) at $u=M^{-5/2}$ tends to $1/\mu^2$. This permits the surviving band above $\mu$ while the positive edge remains. Taking $\mu\downarrow0$ along the sequence permits arbitrarily slow positive signals and makes the exponent diverge. A common symmetric sign of amplitude $M^{-3/2}$ contributes pressure $M^{-3/2}|u|$ and adds two to the exponent at this same source. It produces an atom. These are controls on the tests, not Wilson trajectories. [Finite diagnostics](critic201.py) compare the quadratic factors on a reversible chain including rare readings, break positivity in the doubling direction and test the dispersion and pressure scalings.

**Decision.** Test (1) with the homogeneous positive and negative square factors on the same interacting trajectory, including probes orthogonal to the elementary action. Reverse the exclusion if a scalar survives. Failure of the small-pressure test alone does not imply survival. Nothing here identifies a thermal trajectory with the volume-first laws, controls the continuum total family or proves vacuum simplicity or a positive physical edge. Main code and open PR searches for plaquette specific heat, Wilson susceptibility Fourier and Wilson pressure derivative returned no matching derivation. Same-lineage working argument only.
