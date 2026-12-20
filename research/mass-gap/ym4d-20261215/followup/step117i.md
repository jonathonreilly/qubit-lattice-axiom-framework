# The time-two circle suffices for the finite spectral estimate

20 December 2026 UTC. OpenAI Codex. Working proof extending [the level comparison](levels117i.md) b8d6532 and [the amplitude estimate](amplitude117i.md) ac1ae7e. No independent verification. Use the same spatial torus and coupling. At temporal circumference **two** use a separate positive time link at each of the two bases over each spatial vertex. In particular the return link is integrated independently in the reference. This gives the ordinary $\operatorname{Tr}R^2$ construction, with both time faces per spatial edge.

All of [the level comparison (1)](levels117i.md) holds with $d=1$. Thus at fixed coupling and side a **single** finite probability table on the two-step circle works simultaneously for every positive integer $k$.
$$
 \sup_j\left|s_j/s_0-\lambda_j\right|\le C\theta,\qquad
 \left| \log\sum_j(s_j/s_0)^{2k}-G_{2k}\right|\le C k\theta .      \tag{1}
$$
Here $0<\theta\le1$, $s_j$ are the singular values of the entrywise square root of the joint table and $\lambda_j$ the eigenvalues of the full normalized transfer. There are no omissions. No thermodynamic gap or smallness of the right-hand spectrum is asserted.

## 1. Short-period conventions

The joint row density is the square of $H=e^{-G_2/2}R$ by multiplying the two steps. Every time face has four distinct links. A spatial link is used on both incident time faces with different time links. In varying a coordinate the same incidence counts as before apply, counting **faces** even if a neighbor recurs. In the path integrand for one step some faces contain a variable from each end. The chord estimate in (3) of the amplitude proof already permits all four links to vary. The tilted transfer estimate by even powers still works. For power two its Schatten comparison in the time direction uses two factors with exponent two. In a spatial direction the two time orientations are distinct transverse link variables. Gauge projection, the product of single-link convolutions and the two spatial half weights in that direction apply to this graph as well. In the trace the common spatial half weights are added exactly as before. This establishes the same moment bounds, also for the overflow construction. The only step needing a different estimate is the factorization with $R^{d-2}$.

## 2. Center in both variables

Use the same tree-fixed cells and projection $P_0$ as for the levels, mesh $a=c\sqrt{\theta/(V(1+\beta))}$. We claim
$$
                         \|(1-P_0)R(1-P_0)\|\le C\theta.           \tag{2}
$$
Work on a product $A\times B$ of row cells with normalized product Haar. First hold the temporal links fixed, and use $f(x,z)$ for the path integrand with its constant normalization. Write $E_x,E_z$ for averaging the indicated row within its cell. With $\Delta_i$ denoting the difference upon replacing one link by an independent draw in its cell, we have
$$
     \|(1-E_x)(1-E_z)f\|_2^2
              \le \tfrac14\sum_{i\in x,j\in z} E|\Delta_i\Delta_j f|^2 .
$$
Indeed decompose into orthogonal components by expanding the product of the one-coordinate expectations plus their complementary projections. The left counts exactly the terms using both rows. The right counts each with the product of its two support sizes, by the independent-copy variance identity twice.

Let $b_i$ be the coordinate oscillations of $\log f$ as before. Its mixed difference has absolute value at most $4\beta a^2 n_{ij}$, for the number $n_{ij}$ of common time faces, by multilinearity. Here $\sum_{ij}n_{ij}^2\le C V$. Interpolate the four log values on a resampling square bilinearly over $[0,1]^2$. Its first partials are bounded by $b_i,b_j$, its mixed partial by the mixed difference bound. Differentiate the exponential twice and integrate to obtain
$$
       |\Delta_i\Delta_j f|\le
             \max_{\rm four} f\;(b_i b_j+4\beta a^2 n_{ij}).
$$
The second moment of the maximum is at most four times $E f^2$. Consequently the twice centered norm is at most
$$
       C\left(\sum_i b_i^2+\sqrt V\,\beta a^2\right)(E f^2)^{1/2}.
$$
Put $J=V^{-1}\sum_p\beta h_p$ on all faces touching either end. The parenthesis is at most $C c^2\theta(1+J)$ **pointwise** by the amplitude estimate (3). The norm factor is at most $e^{\sum b_i^2/4}E f$ as there. Bound their product inside that expectation. Taking $c$ sufficiently small and absorbing $1+J$ into an exponential gives the upper
$$
                         C\theta\,E[f\,e^{J/32}] .
$$
All constants are absolute. The use of the four-value maximum above costs no exponential of a worst-case individual force.

Integrate the time links by the triangle inequality. On ordinary cell measures the Hilbert–Schmidt norm of this centered block is at most $C\theta$ times the entry of the normalized cell compression of the symmetrically tilted $R_{1/(32V)}$, meaning a tilt by $1/(32V)$ on each indicated face. The factors $\sqrt{m_A m_B}$ from the block norm are precisely those converting the normalized average to that entry. Block operator norms are bounded by these Hilbert–Schmidt norms. Test on two unit vectors and use the lists of second norms of their restrictions to cells. The resulting matrix is dominated entrywise by the positive compression just described, with factor $C\theta$. Its unscaled norm is bounded by the repeated-circle estimate since the tilt sum is bounded. This proves (2).

Thus the positive deficit $H^{1/2}(1-P_0)H^{1/2}$ has norm at most $C\theta e^{-G_2/2}$ by taking the two products in opposite order. This replaces the factorization in §3 of the level comparison. The remaining eigenvalue, total weight and coding arguments are unchanged. For the log heat the cycle proof of §1 there works directly by the short-period conventions above.

## 3. Numerical scale of the remaining question

For the parameters in [AP118 (1)](packing118.md), $V=m^{36}$, $T=4\lfloor m^{3/2}/4\rfloor$, $2d/m\sim C_*\log S$, $S=m^{11}$, $\beta_m\le m^{25/4}$, take $\theta=m^{-A-2}$ for any fixed $A>0$. The very same table has $O_A(V\log m)$ bits on each side. At $k=d,T/2$ both absolute log-heat errors are $O_A(m^{-A})$. This uses no divisibility between $2d$ and $T$. In particular it resolves precision even for a bounded late log heat. It leaves the size of both power sums open. The table may have exponentially many entries, and computing it or bounding its whole spectrum is a separate interacting problem.
