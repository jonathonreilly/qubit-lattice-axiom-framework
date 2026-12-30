# VE301. How much can an extremely slow Wilson state concentrate?

30 December 2026 UTC. Working argument. [Exact checks](edge301.py). Uses [PC301 (1)](slab301.md) for the quantitative Wilson input and [CP301 §§1–3](phase301.md) for a sampling consequence. No independent verification.

## 1. A bound on the entire low spectral subspace

Use the true stationary transfer in PC301, ordinary four-dimensional isotropic Wilson SU(2), spatial side $s$, probability Haar, both spatial half weights, time links integrated and true Perron divisor. Put $K=P^M$ at any positive integer lag, with invariant law $\pi$ and continuous strictly positive kernel $k$ against $\pi$. Denote by $U$ any upper on its absolute log cross ratio as in PC301 (1). In particular for each fixed $\xi>0$, large $\beta$, $s\ge8\lceil\sqrt\beta\rceil$, one can take
$$
 U=C_\xi s^3\beta^{1+\xi}/\min(M,\lceil\sqrt\beta\rceil)^3 .
$$
Everything below applies also with the actual cross ratio. For $0<h\le1/4$ let $E_h$ project to $K\ge 1-h$ on the **centered** invariant space. For any real orthonormal basis of that space's spectral band,
$$
 \boxed{\quad
 \sup_x \sum_{i\in E_h} f_i(x)^2
       =\|E_h\|_{2\to\infty}^2\le1600\, e^U h^2 .
 \quad}                                                             \tag{1}
$$
This improves the diagonal estimate $e^U/(1-h)$ by two powers of the permitted loss as $h\downarrow0$. It applies to arbitrary unit superpositions, including after any prior wait and renormalization. In particular
$$
             \|f\|_1\ge e^{-U/2}/(40h),\qquad
             \int_S |f|^2\,d\pi\le1600 e^U h^2\pi(S).                \tag{2}
$$
The band may be empty. These inequalities refer to centered units in it.

**Proof.** Choose a real orthonormal eigenbasis in the band, with eigenvalues $\lambda_i$. Compactness makes the list finite and the nonzero eigenfunctions continuous. If nonempty choose $x$ maximizing the displayed sum, write the maximum as $A^2$, and take
$$
           f(z)=A^{-1}\sum_i f_i(x)f_i(z).
$$
Then $\|f\|_2=1$, $|f|\le A$, $f(x)=A$ and crucially $Kf(x)\ge(1-h)A$ by the nonnegative squared coefficients at that point. A general near-extremal Rayleigh quotient would not justify that last step at the maximum. The evaluation identity follows by Cauchy and this choice, also for complex superpositions.

Put $H=\{f\ge A/2\}$, $B=\{f\le A/4\}$. Centering and $f\ge-A$ give $\pi(B)\ge1/5$. Write $K_x$ for a conditional probability row and $J(C,D)=\int_C K_y(D)\,d\pi(y)$. By the expectation of $A-f$,
$$
   K_x(H)\ge1-2h\ge1/2,\qquad K_x(B)\le2h .
$$
By positivity in operator order, $J(B,B)\ge\pi(B)^2\ge1/25$. Reversibility counts both directions of the cut in the Dirichlet form, so
$$
             (A^2/16)J(B,H)
             \le\langle f,(I-K) f\rangle\le h .
$$
Integrate $k(x,z)k(y,w)\le e^U k(x,w)k(y,z)$ on $z\in H,\ y,w\in B$. This gives
$$
       1/50\le K_x(H)J(B,B)
           \le e^U K_x(B) J(B,H)
           \le 32e^U h^2/A^2 .
$$
Both small factors are necessary. One is a one-row probability forced by near-maximality, the other a stationary crossing of a macroscopic amplitude difference. This proves (1), and (2) follows by integrating the pointwise bound.

## 2. Heat and common replications

For real $q\ge2$ the positive diagonal spectral sum satisfies
$$
  \sup_x \sum_{i>0}\lambda_i^q f_i(x)^2
      \le C e^U/q^2,\qquad
  \boxed{\quad \operatorname{Tr}K^q-1\le C e^U/q^2 .\quad}            \tag{3}
$$
Extend the notation to all positive eigenvalues with $i=0$ the vacuum. Their first-power sum at each point is at most $e^U$ by the kernel upper and finite positive compression, as in CP301 §1. Hence (1) with the same constant holds for $1/4<h\le1/2$ by the trivial bound $2e^U$. For $\lambda_i\ge1/2$ integrate the cumulative bound against $q e^{-q h}dh$ on $h\ge0$, using $e^{-q(1-\lambda_i)}\ge\lambda_i^q$ and holding the cumulative sum fixed above $1/2$. This costs $3200 e^U/q^2$. The lower half of the spectrum costs $2^{1-q}e^U$. Integrate against $\pi$ to get (3). No Hilbert-space dimension factor is left outside $e^U$.

Let $g=1-\|K|_{1^\perp}\|$. To challenge a suspected $g\le h\le1/4$ use the calibrated phases of CP301 with
$$
                 N\ge\max(4,\lceil 3200e^U h^2/\epsilon\rceil),
                      \qquad 0<\epsilon\le1/2.
$$
The unconditional lower $g\le L_N$ there still holds. If $g\le h$, any top centered real unit has $D=\|f\|_\infty^2\le1600e^U h^2$. Thus $D/N\le\epsilon/2$ and CP301 (2) calibrates $z=\exp(it f/\sqrt N)$ with $1\le t^2\le1+\epsilon$, proving $L_N\le(1+\epsilon)g$. In particular **a lower above $(1+\epsilon)h$ refutes $g\le h$ without presuming it**. The same $z$, selected once under $g\le h$, has
$$
  1-\rho_1^j\le N\langle z,(I-P^j)z\rangle
                      \le(1+\epsilon)(1-\rho_1^j)
                   \quad\text{for every integer }j\ge1 .
$$
Indeed the top vector for $K$ is top for the centered positive $P$, and the cosine upper in CP301 applies to each genuine pair at its own lag. This statement about expectations does not justify reusing the same pair as independent trials at different lags. It does not supply an optimizing phase.

## 3. Sharp rare-state test and decision

Take a two-state refresh, rare mass $0<p\le1/2$, $K=(1-g)I+g\Pi$, $0<g\le1/4$, where $\Pi$ samples the stationary law independently. This is a positive transfer with a positive reversible $M$th root obtained from $(1-g)^{1/M}$. The exact cross ratio and the top centered squared maximum are
$$
 e^U=\frac{(1-gp)(1-g(1-p))}{g^2 p(1-p)},\qquad
 A^2=(1-p)/p .
$$
Hence $A^2/(e^U g^2)\in[1/4,4/3]$ since the numerator of $e^U$ is $1-g+g^2p(1-p)$. The upper endpoint one would fail as $p$ goes to zero at fixed $g$. This saturates the powers in (1), (2) up to constants. At $q=\lceil1/g\rceil$ the left side of the diagonal bound in (3) is $(1-g)^q A^2\asymp e^U/q^2$, so a greater power of $q$ fails uniformly. For the trace the same example with $p=1/2$ suffices.

Any unit-modulus single-copy phase has variance at most $4p(1-p)$. Therefore $N\gtrsim e^U g^2$ copies are necessary for the calibrated product, sharp at fixed relative tolerance when $g$ is comparable to the challenged $h$. By the same two-point testing proof as CP301 §3, for fixed calibration tolerance the raw independent-pair cost of relative precision $\delta\le1/8$ at error $\eta\le1/4$ has order
$$
                   e^U g\,\delta^{-2}\log(1/\eta)
$$
for the pair of alternatives $g$ and $(1+4\delta)g$ with this common $p$ and small $g$. In fact the alternative has smaller cross ratio, the one-pair divergence is at most $64\delta^2 p g$, and any calibrated phase gives $Nv=g$ or the alternative exactly. The common budget may use $h=(1+4\delta)g\le1/4$. This differs from CP301's cost under a density ceiling alone. A bound on a cross ratio is stronger at these rare parameters. This is an observation model on positive controls, with no Wilson minimax assertion.

At fixed $U$ the two effects of hiding a state cannot be combined arbitrarily. For a family with $U\to\infty$ and $\|f\|_1\le e^{-aU}$, $0<a<1/2$, an eigenvalue within $e^{-bU}$ of one with $a+b>1/2$ is excluded by (2). A fair sign can still lose order $e^{-U/2}$, and rare signs with $p$ of order $e^{-2aU}$ can lose order $e^{-(1/2-a)U}$. A sign with interval ratio $e^{-2\pi M/s}$ passes the bounds on the PC301 budget for $s\ge2M$ at logarithmic running but fails every fixed fractional loss as $s/M\to\infty$. A fixed positive physical gap is also compatible. No conclusion about the cross ratio on an unbounded Gaussian space is used.

**Decision.** Apply the improved cost to narrow bands, including after arbitrarily long waits. It eliminates a range of simultaneously rare and slow signals. It does not eliminate a delocalized collapsing level. At $\beta\asymp\log m$ and $M/m\to A_0>0$, $\log(1+C e^U/q^2)$ is still far above [GA30.5](activation30.md#limits-and-discrimination) at $q$ of logarithmic physical order. Seek a cross comparison restricted to one high set and the separated low set in §1 averaged against its stationary return, or an absolute amplitude change in [RB301 §4](bit301.md). Total interacting matching, unselected vacuum uniqueness and a uniform physical lower remain open.
