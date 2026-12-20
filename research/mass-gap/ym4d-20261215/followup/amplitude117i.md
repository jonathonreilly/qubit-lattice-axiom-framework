# Quadratic precision cost for the thermal trace on just two rows

20 December 2026 UTC. OpenAI Codex. Working argument after [the strip code](bits117i.md) 831c52c. No independent verification. Use the finite ordinary four-dimensional isotropic Wilson SU(2) torus with probability Haar, exponent $-\beta\sum_p h_p$, $h_p=1-\operatorname{ReTr}(U_p)/2$, $\beta>0$. Spatial side $l\ge8$ even, $V=l^3$, period $2d\ge4$. Let $R$ be the symmetric transfer with spatial half weights and time links integrated, divided by its norm. Put $G=\log\operatorname{Tr}R^{2d}$.

For the law of a pair of readings define
$$
      L(P)_{ij}=\sqrt{P(i,j)},\qquad D(P)=-2\log\|L(P)\|_{2\to2}.
$$
Use the analogous integral operator for densities. The square root is **entrywise**. At any $0<\eta\le1$ there are separate gauge-invariant randomized readings of the two opposite spatial rows, **using no intervening history**, with joint law $P$ satisfying
$$
 \boxed{\begin{split}
      0\le G-D(P)&\le C\{\eta V+r+u\log(2+\beta)\},\\
      \text{bits per row}&\le C\{V\log(2/\eta)+\log(2+\beta)\}.
 \end{split}}                                                       \tag{1}
$$
Use [CP110 §2](period110.md)'s spatial tree, three wrap seeds and triangular edges. At each row we can skip any prescribed $r$ triangular edges and $u$ seeds, using the same choice on the two rows. A skipped edge is not read even during compression. Each transmitted bit is independently flipped with probability $1/4$. Constants are numerical, independent of period, volume and coupling. The comparison is to the log heat at the **same** period, including its coefficient. For example with no skips an error at most $\varepsilon V$, $0<\varepsilon\le1$, costs $O(V\log(2/\varepsilon)+\log(2+\beta))$ bits. Exponentially small per-site errors require increasing precision. No estimate that the resulting $D(P)$ is small is being assumed.

This uses the positive kernel observation in [RP114 §§1–2](period114.md). There the unweighted mesh uses the full incident-force bound and the erased-edge comparison of affinity loses in the exponent. We use concentration **within each product cell**, followed by a change of the transfer on the incident plaquettes. The change is bounded in operator norm even for a test concentrated on exponentially rare inputs.

## 1. Two norm facts

The true endpoint pair has density $H(x,z)^2$ with $H=e^{-G/2}R^d$ as a kernel, so its $D$ is $G$. The operator norm of a nonnegative kernel is the supremum of the affinity with a product probability density, by taking absolute values and writing unit vectors as square roots. Independent channels on the two factors can only raise this supremum, by Cauchy–Schwarz on each output. This proves the lower sign of the error. Fix each row tree to identity. The remaining links have product Haar reference, since at fixed tree values the transformation consists of left and right multiplications. The kernels below are invariant under separate gauges at the two rows, so their operator norms on the tree coordinates removed are the original norms. Indeed the original operators average over the tree variables on input and give functions constant in those variables on output.

In the $d$-step path defining $H$ multiply the integrand by
$\exp(\sum_p \alpha_p\beta h_p)$ on any specified faces with $0\le\alpha_p\le1/16$, with the same assignment upon time reversal. Count a spatial face on an endpoint once in this sum, with the indicated coefficient added to the exponent of the half weight. Write $H_\alpha$ for the new kernel, keeping all original scalar normalizations. Then
$$
          \|H_\alpha\|\le e^{-G/2}\exp(C\textstyle\sum_p\alpha_p).
                                                                    \tag{2}
$$
To see this take the trace of an even power $2k$. After canceling $e^{-kG}$ the unperturbed trace is $\operatorname{Tr}R^{2kd}$. Its multiplier is the ordinary expectation on that longer circle of $\exp(\sum_p \gamma_p\beta h_p)$, with the exponents repeated and the shared spatial ends added, $\gamma_p\le1/8$. This expectation is at most $\exp(C\sum\gamma_p)$. Indeed apply Hölder in the four axes with exponent four, inserting $2\gamma_p$ in each of the two incident axes. In one such axis use the tensor convolution comparison of [KT27.1–2](decoded27.md) with attenuation $1-2\gamma_p$ at each affected link, and Schatten Hölder in that circumference as in [the strip code (6)](bits117i.md). This costs $\prod(1-2\gamma_p)^{-3/2}$ on that axis before the fourth root. The total repeated sum is $2k\sum\alpha_p$. Take $2k$th roots and let $k$ increase. The kernels are symmetric Hilbert–Schmidt, and $\|R\|=1$. This proves (2) without comparing a product of noncommuting operators in positive order.

## 2. A whole product of cells

For a retained edge use $\delta_i=\sqrt\eta$ and for a skipped edge temporarily use $\delta_i=1$. Use four-coordinate grids of side $a_i=c\delta_i/\sqrt{1+\beta}$ with sufficiently small fixed $c>0$, discarding null cells. Use a product cell $A$ of all nontree links in a row, of Haar volume $m_A$. Let $P_*$ be the joint law of two such full cells. Fix the interior path including time links. Write $f$ for the positive path integrand, as a function of the two rows. Work under **normalized product Haar on $A\times B$**.

Let $b_i$ be the bounded difference of $\log f$ when the $i$th endpoint coordinate alone is varied in the product cell. For each face touching a variable row link set $\delta_p=\max_{i\in p}\delta_i$, over those links. At every point of that cell,
$$
       \sum_i b_i^2
          \le C c^2\sum_p\delta_p^2\beta h_p
                    +C c^4\sum_p\delta_p^4 .                      \tag{3}
$$
Indeed the deficit is half the squared chord to identity. The face product differs from its value at any specified point by at most $8c\delta_p/\sqrt{1+\beta}$. A change of one link varies the product by at most $2a_i$. Bound the difference of squares, sum over at most six incident faces, square, and count each face at most four times. Both sums of powers of $\delta_p$ are $O(\eta V+r+u)$.

Successively conditioning $\log f$ on its independent coordinates gives martingale differences of conditional range length at most $b_i$. The centered log moment at parameter two is at most $\tfrac12\sum b_i^2$ by the bounded interval inequality (the tilted variance is at most $b_i^2/4$). Hence
$$
          (E f^2)^{1/2}\le e^{\sum b_i^2/4}\, E f .
$$
The exponent on the right can be bounded **inside** the final expectation using (3), since that estimate holds at every point. Apply the integral triangle inequality in second norm over the interior histories. With $\alpha_p=C_0c^2\delta_p^2$ on the indicated faces, $C_0$ sufficiently large and $c$ sufficiently small, this yields
$$
 L(P_*)_{AB}\le
   \frac{\exp[C(\eta V+r+u)]}{\sqrt{m_A m_B}}
                         \int_{A\times B} H_\alpha(x,z)\,dx\,dz .  \tag{4}
$$
The normalized cell indicators are orthonormal, so (2) bounds the norm of this matrix by $\exp[-G/2+C(\eta V+r+u)]$. Positivity is entrywise throughout.

## 3. Skipping triangular links

For a full row cell $A$ set
$$
       d_A=\lambda\sum_{i\ \mathrm{skipped\ triangular}}
                      \inf_{x\in A}\beta h_{p(i)}(x)
$$
with $\lambda=1/64$ and the distinct closing plaquettes of CP110. Weight each entry in (4) by $e^{d_A+d_B}$. Its norm bound still holds with a changed $C$, since the additional tilts of the endpoint faces cost $O(r)$ in (2) and $c$ can be chosen to keep all coefficients at most $1/16$.

Let $a$ index retained cells only, and write $A\mapsto a$ for dropping the prescribed cells. For fixed $a$,
$$
               \sum_{A\mapsto a} e^{-2d_A}
                       \le C^{r+u}(1+\beta)^{3u/2}.                \tag{5}
$$
Sum the skipped triangular indices in reverse order. In their own closing face the other three edges are tree or earlier edges with known cells. For the current edge the target making the face identity varies by at most $6c/\sqrt{1+\beta}$. The number of skipped grid cells within chord distance $(j+1)/\sqrt{1+\beta}$ of a fixed target is at most $C_c(j+2)^3$. To verify the count cover the sphere by eight charts where one signed coordinate is at least $1/2$. The remaining three coordinates determine the fourth with bounded slope there. Each three-dimensional grid box meets a bounded number of fourth-coordinate intervals on each such chart. This gives the count, including cells cut by a chart boundary. Summing in shells with the Gaussian bound from $h_p=|1-U_p|^2/2$ gives an absolute cost per triangle (also for $\beta<1$ by counting all its cells). Earlier terms do not depend on the current cell. Each seed costs its full number of cells, proving (5).

Write $S_{aA}=\mathbf1_{A\mapsto a}e^{-d_A}$. Its squared norm is bounded by (5) by disjoint row supports. The new matrix on retained cells is bounded entrywise by $S[e^{d_A+d_B}L(P_*)_{AB}]S^\top$, since the square root of a sum is at most the sum of the square roots. Thus its norm is at most
$$
          \exp[-G/2+C(\eta V+r+u\log(2+\beta))].                  \tag{6}
$$

## 4. A sufficiently small failure probability

Write $M=V\log(2/\eta)+\log(2+\beta)$. There are sets of **full** row words of size at most $e^t$ outside of which the ordinary probability is at most $e^{-c_1 t}$ for every $t\ge C_1 M$. Use the prefix construction in [the strip code §2](bits117i.md) on one row. At the smaller mesh use signed binary integers with a unary length prefix instead of unary integers. The absolute index differences at a triangular step are bounded by $C\eta^{-1/2}(1+\sqrt{\beta h_p})$, because every previous representative is within the coarser mesh diameter. Thus the bit length costs $C\log(2/\eta)+C\beta h_p$ per step. The three seed words cost $O(\log((2+\beta)/\eta))$. Apply (6) of that note, or the repeated-face estimate in §1. The retained alphabet can be restricted to the **projection** of this set with the same tail bound. Membership is a table on the retained indices and never consults the true omitted values.

We need the tail even compared to $e^{-G/2}$. First take no omissions and $\eta=1$. At $t=C_2[V+\log(2+\beta)]$ the full square-root matrix restricted to the two typical sets has squared Hilbert–Schmidt norm at least $1/2$ and rank at most $e^t$. Thus (4) implies $G\le C_3[V+\log(2+\beta)]$ independently of the compression below.

Now take $t=C_4 M$ with $C_4$ sufficiently large. Merge all exceptional words on either side into one symbol per side. The good submatrix is unchanged and the rows or columns involving overflow have combined Hilbert–Schmidt norm at most $\sqrt2 e^{-c_1t/2}$. This can be made at most $\eta e^{-G/2}$ by the preceding upper. Assign the resulting symbols binary words of length $C_5 M$ with independent $1/4$ flips and entrywise square-root channel matrix $L$. As in [RP114 §2](period114.md), the expected **sum** of off-diagonal Gram entries for independent uniform codewords is at most $(e^t+1)^2[(1+\sqrt3/2)/2]^{C_5M}$. Choose a deterministic code with this sum at most $\eta$, rounding length up. Hence $\|L\|^2\le1+\eta$. The output square-root matrix is bounded entrywise by the product of $L$, the input square-root matrix and $L^\top$. Combine with (6) to obtain (1). An ordinary small decoding error alone would not justify this step.

As in the strip code, an independent Haar rotation of the root frame on each row before taking cells gives a gauge-invariant channel and preserves the joint law. The rows are disjoint. The argument allows long trees, a global table and long codewords. It does not assert that the channel can be implemented by a bounded-support physical operator.
