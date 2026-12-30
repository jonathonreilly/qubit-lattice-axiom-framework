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

**Decision.** Retire separate norm division as a general remedy for the repeated fixed-check average. Control the relative response of competing levels, or retain RC282's rank cost or QP282's phase estimate. A small number of checks on actual Wilson after separate normalization remains unresolved. The nontrivial interacting match, simple vacuum and physical lower edge are open.
