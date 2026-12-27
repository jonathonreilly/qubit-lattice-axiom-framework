# AT221. One fixed boundary removes the dimension cost of a simultaneous tensor test

27 December 2026 UTC. Working argument on four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, spatial torus of side $s$, stationary time. No empirical identification or arithmetic hypothesis. The [previous upper](tensor220x.md) for all pairs pays for a spectral dimension and a term linear in the number of copies. The [dimension obstruction](tensor220x_extra.md) uses the freedom to swap columns. Here one column is the vacuum. The other is normalized by one **short** return. Every sufficiently slow level, even on a set of arbitrarily small mass, is still tested.

## 1. The two readings

Use the real physical row Hilbert space over Haar. Let $K$ be the transfer with both spatial half weights, temporal links integrated and its Perron value divided out, $v$ its positive unit Perron vector, $P_v=vv^*$. The bounded kernel is Hilbert–Schmidt. The kinetic product is positive semidefinite by the exponential series of the quaternion inner products, the gauge projection commutes with it and the half weights act on both sides. Strict kernel positivity gives the simple Perron value one. Multiplication by $v$ identifies the stationary representation with this one.

Fix integers $u,b\ge1$ and take either
$$
 D=K^u-P_v,\qquad\text{or}\qquad D=K^u(I-K^b)^2.                 \tag{1}
$$
Both are positive semidefinite Hilbert–Schmidt contractions annihilating $v$. For real $g$ take
$$
 g\perp v,\qquad \|g\|\le1,\qquad g\ge-v,\qquad
             \langle g,Kg\rangle=1/8 .
$$
Write $\alpha=1/32$, $f_x=v+\alpha xg$ for $x=0,1$ and $F=(f_0,f_1)$. Use these positive weights without separate column normalization. The table and its law are
$$
 Q_{xy}=\langle f_x,(P_v+D)f_y\rangle=1+rxy,\qquad
 r=\alpha^2\langle g,Dg\rangle,\qquad J=Q/(4+r).
$$
For the first reading this is just the open interval of length $u$. For the second, keep the signed combination of the three actual lengths $u,u+b,u+2b$ with coefficients $1,-2,1$ and add the vacuum table of ones. Positivity of the resulting four entries follows from (1). This does not assert positivity of the second kernel as a path density. In both cases the determinant before normalization is exactly $r$.

For $n$ copies let $R$ be the least positive rank bound for a single bounded real operator $B$ on the row Hilbert tensor power such that, for every allowed $g$, a scalar multiple of
$$
               (F^{\otimes n})^* B F^{\otimes n}
$$
has entrywise first-norm error at most $1/4$ from $J^{\otimes n}$. The scalar may depend on $g$. Write $\rho=\sup_g r$, zero for an empty class. For all sufficiently large $n$ with absolute constants,
$$
     c n\rho^2\le\log(4R)
        \le C k\log(en/k),\qquad k=8+\lceil4n\rho^2\rceil .        \tag{2}
$$
One may use any upper on $\rho$ up to $1/1024$ on the right. There is no dimension term.

### Detection

Write $d(\lambda)=\lambda^u$ or $\lambda^u(1-\lambda^b)^2$ on the vacuum complement. For **each** centered eigenvalue $\lambda\ge1/2$,
$$
  \alpha^2 d(\lambda)/32\le\rho\le\alpha^2\|D\| .                   \tag{3}
$$
Choose a real unit centered eigenvector $h$ with $\|h_+\|^2\ge1/2$. Set $z=h_+-v\langle v,h_+\rangle$. Then $z\ge-v$, $\|z\|\le1$, and $\langle h,z\rangle=\|h_+\|^2$. Hence $1/8\le\langle z,Kz\rangle\le1$. Scale $z$ by $(8\langle z,Kz\rangle)^{-1/2}$ to get an admissible $g$ with squared overlap at least $1/32$. This proves (3) by positivity, without a probability lower bound for seeing that direction in any chosen family of observables.

For the first inequality of (2), the entrywise square root $L$ of $J$ has squared Hilbert–Schmidt norm one and $\det L\ge2\det J=2r/(4+r)^2$ by rationalization. Thus $\|L\|^2\le1-c r^2$. For a signed rank-$R$ fit $M$ at that test, its absolute entries are bounded by $(5R/4)p_x q_y$ for product probabilities on the two word alphabets. Indeed normalize each nonzero row by its absolute row sum. Choose a maximal absolute determinant basis from these rows in coordinates on their span. Each normalized row expands with coefficients of modulus at most one. Take $p$ proportional to row sums and $q$ the average of absolute basis rows. The target mass overlapping $|M|$ is at least $3/4$. Sum geometric means and use $\|L^{\otimes n}\|=\|L\|^n$ to get $3/4\le\sqrt{5R/4}\|L\|^n$, as in [the two-boundary lower](tensor220x.md). Take the supremum.

## 2. Paying for the positions without paying for the dimension

Use uniform independent binary words $x,y$ for **error accounting**. The target density against this law is
$$
          \prod_{i=1}^n(1+\tfrac{r}{4+r}H_i),\qquad H_i=4x_i y_i-1 .
$$
Distinct subset products of the $H_i$ are orthogonal since the factors have mean zero and second moment three. Truncate to at most $k$ occupied positions. The squared second-norm error is at most
$$
             \sum_{j>k}\binom nj(3\rho^2/16)^j<1/256
$$
by $\binom nj\le(en/j)^j$ and $k\ge8+4n\rho^2$. Multiply the retained expression by $(1+r/4)^k$. It becomes
$$
  \sum_{j=0}^k (r/4)^j(1+r/4)^{k-j}
                     \sum_{|S|=j}\prod_{i\in S} H_i .               \tag{4}
$$
Each monomial has the form $r^p x_U y_U$ with $x_U=\prod_{i\in U}x_i$, $|U|,p\le k$. The sum of absolute coefficients over the whole expansion costs at most
$$
           (5/4)^k\sum_{j\le k}\binom nj(5/4)^j
                       \le \exp(n/500)
$$
for all sufficiently large $n$, since $k/n\le10^{-5}$ then. The number of terms before collecting is at most $(k+1)\sum_{j\le k}\binom nj2^j$.

**Lifting the monomials.** For each $U,p$ one bounded linear functional of $\bigotimes_i f_{x_i}$ suffices to produce a function of modulus at most one within $3e^{-n/100}$ of $r^p x_U$ in uniform first norm, simultaneously in $g$. The construction has two steps.

1. Off $U$ use $\lfloor n/4\rfloor$ disjoint pairs. Multiply $x_U$ by the indicator that at least $p$ pairs have both bits one. As a multilinear polynomial in the pair products this has no degree below $p$, by restriction to sets of size below $p$ and inclusion-exclusion. The missed mass is at most $e^{-n/100}$ eventually. For the count $N$ use $\Pr(N<p)\le 2^p(7/8)^{\lfloor n/4\rfloor}$. When $|U|$ is odd, also multiply by the expected majority sign of an odd number $l\ge n/3$ of fresh unused positions, with independent signs of means $x_i$. It is an odd multilinear polynomial in those means by sign reversal. It lies in $[0,1]$ on binary inputs by monotonicity. Its first distance to one is at most $2(\sqrt3/2)^l$ since the signs are independently positive with probability $3/4$ under the uniform word law. Use Markov on $3^{-\sum_i \sigma_i/2}$ for signs $\sigma_i$. Every monomial now has **even** degree at least $2p$.
2. Multiply this polynomial by $r^p$. On each monomial pair up its occupied positions. On $p$ pairs contract with $D$, on all other pairs with $8\alpha^{-2}(K-P_v)$, and on every unused position contract with $v$. These return respectively $r x_i x_j$, $x_i x_j$ and one. This is a bounded functional on the completed tensor product because the two pair operators are Hilbert–Schmidt. Using the bare identity in this step would fail for an infinite-dimensional row. Take the indicated linear combination of these functionals. Only the resulting values on the prescribed products are bounded by one. No small norm of the functional itself is inferred.

On the other side use the same construction with $p=0$. One outer product of the two functionals gives a rank-one contribution. Summing with the coefficients in (4), the additional first error is at most $6e^{-n/100+n/500}$. The single resulting $B$ depends on $K,D,n,k,v$, with all pairings fixed before the choice of $g$. Multiply by $4^{-n}(1+r/4)^{-k}$ to return to word probabilities. This proves the upper in (2). The cost in stored coefficients, precision and operator norms may be very large. There is no claim of an efficient algorithm.

## 3. Rates, failure cases and choice of route

Let $m$ be the inverse spacing, $L=s/m$, $b=m$, $u\sim C_*m\log L$, $n=\lceil L^\eta\rceil$, with $\eta,C_*>0$ fixed, taking $s\to\infty$ first at each sufficiently large integer $m$. For the second reading on the actual Wilson transfer,
$$
 \frac{\log(4R)}n\le C_{C_*,\eta}
                   \frac{\log\log L}{(\log L)^4} .                  \tag{5}
$$
Indeed $(1-\lambda^b)\le b(-\log\lambda)$ and $\sup_{x\ge0} e^{-ux}x^2=4e^{-2}/u^2$. Use (2) and monotonicity of $k\log(en/k)$. This needs no heat, dimension or phase hypothesis. It prices a **filtered** return.

The decisive target for either reading is instead
$$
             \log(4R)/n\le L^{-\gamma+o(1)},\qquad 0<\gamma\le\eta . \tag{6}
$$
The first reading gives a lower physical edge at least $\gamma/(2C_*)$ in the iterated lower limit on the **entire finite-side complement**, by (2)–(3) and $E=-m\log\lambda$. This yields the corresponding norm bound after every earlier wait. The second excludes every compact physical energy interval strictly inside $(0,\gamma/(2C_*))$ at large fixed cutoff and all large sides, since its factor $(1-e^{-E})^2$ is bounded below there for physical energy $E$. It may miss collapsing levels. Fixed-time moments pass the exclusion to the local reflected limit by positivity and polynomial approximation. For the second reading one still needs simplicity, for example in the supported phases of [VL220x §4](lag220x.md), using its disintegration and continuity argument for the open band. In either case a nonzero total match, convergence of centered norms, vacuum and positive-time pairings and strongly continuous limiting time are still required on the intended $\beta_m\asymp\log m$ tuning. Then iterate the full centered norm bound over $\lceil mt\rceil$ steps, pass fixed pairings and use density. No construction, unselected vacuum uniqueness or group generality follows here.

* With a uniform physical gap $M>0$, both readings give (6) for $\gamma<\min(\eta,2C_*M)$ by (2). In the massless free oscillator control with zero mode removed, take a real coordinate of physical frequency $2\pi j/L$ with $j\sim L/(2\pi\log L)$. Its one-step ratio is $\exp(-2\pi j/(mL))$. Thus (3) forces $\log(4R)/n\gtrsim(\log L)^{-4}$ even for the filtered reading. The first reading costs order one per copy. This example defeats **every** strict power saving and nearly attains (5). The estimate in (5) alone does not discriminate.
* A separate two-state refresh factor with nonconstant ratio $\exp(-L^{-2}/m)$ and any positive probability tending arbitrarily quickly to zero still costs order one per copy in the first reading. For that factor alone the second has $r=O(L^{-4})$ and passes (6) for small $\gamma$. A true second vacuum would be annihilated outright by the filter. Thus even the power test after filtering requires the additional vacuum argument.
* Each product in the target requires $n$ independent binary pairs with the correctly normalized single-pair law. Replaying one pair has rank at most two. With exact open weights the first law can be sampled directly. In a stationary simulation the factors $f_1/v$ need not be uniformly bounded, so a volume-uniform sample cost is not implicit. For a return at one lag one can sample the stationary pair and average $(g/v)(X)(g/v)(Y)$, of absolute first moment at most one. Conditioning on a rare row can change this expectation. The three-lag combination has total absolute coefficient four per copy before centering, so expanding before cancellations can cost $4^n$ in absolute coefficient sum. Independent triples for the three lengths require $3n$ passages for one block. This does not by itself simulate the normalized filtered probabilities. In the rare two-state example seeing the rare row at least once with probability $1/2$ already needs order the reciprocal mass in independent rows.

**Decision.** Retire the spectral dimension as a separate task for the anchored test. The gain in (5) is sublinear in copies with a common operator on continuous rows. Its gapless control makes further log-power improvements by time differencing alone a poor target. Seek a power in (6) by estimating the signed open returns before either pairing is replaced by its absolute value. In parallel seek a phase with exponentially small information per spatial volume. The Perron anchor and exact short normalization are material inputs of this compression. The original unrestricted two-column obstruction remains intact. [Finite checks](anchored221.py) cover the lifting and controls. Same-family working results only.

## 4. Where the comparison comes from

Reused [OpenAI](reading-openai.md), [Alpöge](reading-alpoge.md), [219p](sources219p.md) and [220x](sources220x.md). The following readings concern the design of this test. No number-theory result is invoked for Wilson dynamics.

* In the [OpenAI LaTeX at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean build/intro.tex 51–92 separates common bits from independent edges. Arithmetic build/main.tex 451–500 uses squared errors on disjoint identity blocks before comparing a surviving minor with its divisibility. Here the orthogonal subsets in (4) replace those blocks. The minor in §1 is real, and the **same** short scalar on each extra pair restores even the odd terms. A separately scaled unknown for each repetition would break this step. Adelic build/main.tex 416–452 bounds expected losses by height via the product inequality, and simultaneous build/main.tex 738–771 extracts compatible restrictions by compactness at countably many levels. There is no height or finite-place input for arbitrary real boundaries. Our one operator works on all boundaries at the given parameters. Compatibility with a larger family allowing swaps does not follow. Dedekind zeta build/main.tex 5813–5854 explicitly prices the binomial number of positions per rare occurrence and fixes its sensors before taking limits. In (4) we pay for every such position. The extra pairs can be chosen after the index set but before the input $g$. No optimizing against the actual partner occurred.
* Separately [Alpöge's original outline](https://alpo.ge/remark.pdf), p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16, proposes iterating theta lifts at square-root length, pricing multiplicity and recovering a common Bessel period for averaging. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean#L1-L32) the adjoint reverses a chain, and each step must preserve the specified subspace. Our repeated contraction uses the exact same value $1/8$ in every unused occupied pair. Reusing a single **random** contribution would instead invalidate the orthogonality in §2. No analogue of the divisibility or theta correspondence is presumed.
* The December Alpöge–Anonymous–Claude [source](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) are distinct. Read through [the unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M29208 15–52 on nonnegative shares and displaced scales, M56340 296–315 on the individual weight bounds, M62381 21–57 on rounding the square root and absorbing logarithmic losses with strict slack. Here the common degree bound is chosen from the square of the signal by the second moment, with the logarithmic price retained in (2). No Galois shares, arithmetic hypotheses, comparison of archive bytes or formal replay enter.
* Checked the [main research record](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/de138ed5e845d9bce916d6c91d4e20b413fc55f6/research/mass-gap/2026-12-22), the pushed target and the returned open-PR and external material on Wilson tensors, signed approximation of noisy binary products and channel synthesis. Search was partial. Sign rank alone controls neither absolute error nor a simultaneous lift. The two-boundary estimate and [219p's separate binary example](sources219p.md) were the closest inputs used. No novelty claim.
