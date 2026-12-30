# CB282. A repeated linear character can hide a collapsing level after normalization

30 December 2026 UTC. Tensor control for [RC282 (4)](repeat282.md), with [exact diagnostics](bias282.py). This is a strictly positive finite transfer with a binary flip action. It has no claim to Wilson locality, the Wilson action or the conditional angular estimates of [QP282](phase282.md).

## 1. Coupling the slow label to the projected variables

Put $N=\lfloor m^3\rfloor$, $M=3n$, $n$ even and $n\asymp m$, $\beta=c_0\log m$, $c_0=11/(3\pi^2)$, $a=e^{-5.37\beta}$. Work on two blocks indexed by $i=0,1$, each the Euclidean function space on $N$ bits. Flips $U_z$ act by translation within each block. Take positive unit product vectors $\phi_i$ with single-bit flip overlaps $a_0=a,\ a_1=2a$, at all sufficiently large $m$. Use a pair $(\cos t_i,\sin t_i)$ with $\sin(2t_i)=a_i$ per bit. Thus $\langle\phi_i,U_z\phi_i\rangle=a_i^{|z|}$. Set
$$
 R_*=\bigoplus_{i=0,1}\lambda_i|\phi_i\rangle\langle\phi_i|,
 \qquad\lambda_0=1,\qquad\lambda_1=e^{-1/m^2}.
$$
Add $2^{-3N}|u\rangle\langle u|$ for the uniform positive unit $u$ on both blocks and normalize by the new top to get $R$. This changes the operator by at most $2^{1-3N}$, leaves rank at most three and makes every matrix element positive. By min–max, $\operatorname{Tr}R^M=2-o(1)$. The second direction survives any fixed physical increment with ratio tending to one.

Fix **any** $J\subset\mathbb F_2^N$ linear of codimension $d$ with
$$
 2^d\le m^\eta,\qquad 0\le\eta<4-10.74c_0\simeq .00997 .
$$
Draw one uniform character of $J$ and keep it throughout. With $P$ its projector and $D=P R^3 P$ we claim
$$
                 \|D\|^n/\operatorname{Tr}D^n\ \longrightarrow\ 1
                  \qquad\text{in probability}.                         \tag{1}
$$
Thus testing a typical normalized read in this class would give a false positive for the full-space loss. This also holds for the even subspace used in FP281 if its character is now reused. The hypotheses of RC282 (1) use many more checks. Its comparison is unaffected.

## 2. The ordinary size of the distortion

First work with $R_*$. The nonzero eigenvalues of the compression scaled by $|J|$ are exactly
$$
 \lambda_i^3 F_\chi(a_i),\qquad F_\chi(x)=\sum_{z\in J}\chi(z)x^{|z|}.
$$
This follows by taking the squared norms of the projected product vectors in the two separate blocks. Let the syndrome columns of a full rank check matrix be $l_j\in\mathbb F_2^d$. Generate $\chi$ by restricting a uniform character on all bits with independent fair signs $\xi_j$. Write $S_l=\sum_{j:l_j=l}\xi_j$, $N_l=\#\{j:l_j=l\}$. Fourier expansion of the constraints gives the positive formula
$$
 F_\chi(x)=(1-x^2)^{N/2}\ 2^{-d}
  \sum_{\tau\in\mathbb F_2^d}\exp\left(\operatorname{arctanh}(x)
                   \sum_l(-1)^{\tau\cdot l} S_l\right).
$$
With probability tending to one every inner signed sum has magnitude at most $C\sqrt{N\log m}$ by $\cosh t\le e^{t^2/2}$ and a union bound. Expand the log of the average at zero. The mean of the signed sum over $\tau$ is $S_0$, the variance $\sum_{l\ne0}S_l^2$, and the absolute third derivative is bounded by eight times the cube of the maximum sum magnitude since it is a tilted third central moment. For $x=a,2a$ this gives
$$
 \log F_\chi(x)=x S_0+\tfrac12 x^2\left(\sum_{l\ne0}S_l^2-N\right)
                    +o_P(1/m).                                        \tag{2}
$$
Indeed $m(a\sqrt{N\log m})^3=o(1)$ and $mNa^4\log m=o(1)$, also covering replacement of $\operatorname{arctanh}x$ by $x$. Both logs tend to zero in probability.

Choose the largest group, $N_l\ge N/2^d$, and condition only on the signs in the other groups. In $n$ times the difference of the two main terms in (2), the variable part is $n a S_0$ if $l=0$, and $(3/2)n a^2 S_l^2$ otherwise. We have $n a^2 N_l\to\infty$ and $n a\sqrt{N_l}\to\infty$. Each atom of $S_l$ has mass at most $C/\sqrt{N_l}$ by the central binomial estimate. The inverse image of a bounded interval of fixed length under the linear expression has length $O(1/(na))$. Under the quadratic it is at most two intervals of total length $O(1/\sqrt{n a^2})$, uniformly in the location. Thus the probability of any such interval tends to zero. The remainder in (2) costs $o_P(1)$ after multiplication by $n$ without conditioning. The original log ratio adds only $O(n/m^2)$. The absolute log ratio between the two powered weights therefore diverges in probability, proving (1) for $R_*$. The larger block can depend on the draw.

Returning to $R$ changes the scaled compression by at most $6\cdot2^{-2N}$ in operator norm. The two unpowered weights tend to one and any third weight is exponentially small, so (1) follows by min–max. If both overlaps are $a$, the random factor cancels exactly for $R_*$ and the normalized read tends to $1/2$ also for $R$. A separately retained collapsing bit likewise remains visible, as in RC282. The difference is that a projected variable here knows something about the slow block. This counterexample spends the single-flip scale of the packed Wilson lower but neither asserts such a coupling in Wilson nor tests QP282's angular hypothesis.

## 3. A threshold from the collisions of the checks

The failure (1) extends to $2^d=o(m^{8-21.48c_0})$. Conversely, for $2^d\gg m^{8-21.48c_0}$ in the sense of a diverging ratio, **balanced nonzero** syndrome columns recover the limiting inverse heat $1/2$ in this control. Here take $d\le N$ and choose columns using each nonzero label either $\lfloor N/(2^d-1)\rfloor$ or $\lceil N/(2^d-1)\rceil$ times with rank $d$. When there are more labels than coordinates, include a basis.

For any $d$ the expansion (2) holds. Indeed the terms of $F_\chi(x)$ through degree two are
$$
 1+x S_0+\tfrac{x^2}2 \sum_l(S_l^2-N_l).
$$
Distinct remaining words are orthogonal under the character law, so the squared error in mean is at most $(Nx^2)^3 e^{Nx^2}$ by summing the binomial weights. The linear and quadratic terms have second norms at most $\sqrt N x$ and $N x^2$, respectively. Taylor expansion of the logarithm thus costs $O_P((\sqrt N x)^3)=o_P(1/m)$, removing the $S_0^2$ term.

Let $P_2=\sum_{l\ne0}\binom{N_l}{2}$. The variance of $n$ times the main log difference at $2a$ and $a$ is
$$
                     W=n^2a^2 N_0+9n^2a^4 P_2 .                    \tag{3}
$$
The mean is $-3na^2 N_0/2$. Indeed each nonzero group contributes a centered sum of products of pairs of distinct signs with coefficient $3na^2$, orthogonal across pairs. If $N_0\ge N/2$ the first term diverges. Otherwise, for $2^d=o(N)$, Cauchy gives $P_2\gtrsim N^2/2^d$. Thus $W\to\infty$ in the claimed failure range.

The probability of any interval of bounded length then tends to zero, uniformly over centers. Along any subsequence pass further so the largest share of $W$ converges. If positive, a single group's variance diverges and the conditional atom argument of §2 applies. Otherwise the independent centered group terms divided by $\sqrt W$ satisfy the central limit theorem. Indeed the third absolute moment of each term is bounded by a constant times its variance to power $3/2$. Use $E S_l^6\le15N_l^3$ by pairing equal indices for $N_l\ge2$ in the squared terms, and fourth moments for the linear term. Thus the sum of the normalized third moments is bounded by a constant times the square root of the largest share. The normal limit has continuous distribution function, so convergence of distribution functions is uniform by monotonicity and a finite grid, proving the interval assertion. This gives (1). For balanced nonzero labels $N_0=0$ and $P_2\le N^2/[2(2^d-1)]$, so $W=o(1)$ in the converse range. Both powered weights then have log ratio tending to zero.

### Keeping an exponential cost on every word

If desired take the strictly positive perturbation of size $e^{-N^2}$ instead of $2^{-3N}$. This preserves all preceding conclusions and also controls arbitrarily dense words. For a sequence of flips with $b$ total bit occurrences, $1\le b\le MN$, the trace of the product of the $R_*^3 U_{z_i}$ divided by $\operatorname{Tr}R_*^M$ is exactly
$$
                 a^b\frac{1+2^b\lambda_1^M}{1+\lambda_1^M}.
$$
The perturbed trace and denominator each change by at most $2^{N+1}\,2M e^{-N^2}=o(a^{MN})$ by telescoping contractions. The ratio therefore lies between $a^b$ and $(3a)^b$ uniformly at large $m$. The larger perturbation in §1 was used only for the spectral claim. Even the full two-sided word envelope here is consistent with losing the second level. This is an abstract product model with no assertion of Wilson plaquette relations.

**Decision.** Retire separate norm division as a general remedy for the repeated fixed-check average. Control the relative response of competing levels, or retain RC282's rank cost or QP282's phase estimate. A small number of checks on actual Wilson after separate normalization remains unresolved. The nontrivial interacting match, simple vacuum and physical lower edge are open.
