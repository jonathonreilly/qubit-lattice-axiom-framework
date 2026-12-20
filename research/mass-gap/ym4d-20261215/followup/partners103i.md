# DP103i. A Wilson lower bound on repeated charges for a deleted partner

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working adverse result using [PS103i (3)](parallel103i.md) at 207a653c9 and [SP103i](split103i.md) at 9ede93810. Independent check open. No framework premises.

There is an obstruction to removing the partner multiplicity in SP103i by the same absolute summation. It holds for the **actual** Wilson law, even with one initial letter per spatial vertex, all spatial plaquettes retained and displacements restricted to a finite list at fixed coupling. It appears before bounding any transfer norm.

## 1. A surviving single square

Use [RC103i](row103i.md) and [SQ103i](squares103i.md) at large $\beta$ and even $s\ge4\lceil(\beta\log(2\beta))^{1/5}\rceil$. Fix one oriented plane and one spatial plaquette $p$ there. Keep just its four temporal sides at each crossing and all spatial interactions in the maximum mask. Write $D[p]$ for the doubled log defect on this mask. There is an absolute $0<\alpha<1$ such that for **every** even $B\ge4$,
$$
                              D[p]\ge 2\alpha^B .                 \tag{1}
$$

In the notation of SQ103i, $M=E_\mu\phi(r_p)\otimes\phi(r_p)$ is positive trace class with trace at most one. Its second eigenvalue is bounded below by an absolute constant. Here is a uniform two-dimensional test. On the probability space of $r_p$ the integral operator with kernel $K_\beta$ has the same nonzero eigenvalues as $M$, by taking the two products of the feature integral map and its adjoint. The limiting kernel in SQ103i (3) at $0,2$ has matrix
$$
 \begin{pmatrix}
        1 & e^{-1/2}\\
        e^{-1/2} & (1-e^{-2})/2
 \end{pmatrix}.
$$
The bottom entry integrates the relative direction cosine uniformly on $[-1,1]$. Its determinant is strictly positive since $\sinh(1)>1$. Hence the minimum eigenvalue is positive.

Take fixed sufficiently small disjoint intervals in $[0,\infty)$ around these radii, one starting at zero. By RC103i (1),(4) the two probabilities converge uniformly in the stated sides to those of a Gaussian length of component variance $2/3$. Both limits are strictly positive. For detail, at a fixed endpoint bound the probability error by the mass within $\varepsilon$ for the Gaussian plus $C\delta/\varepsilon^2$ for the squared coupling, and then send $\varepsilon$ to zero. Compress to the two normalized indicators. Its matrix consists of averages of $K_\beta$ over independent draws in each rectangle, multiplied on the left and right by the diagonal matrix of square roots of the two probabilities. Continuity and compact convergence of the kernels make the minimum eigenvalue of the averages at least half the preceding positive eigenvalue by choosing the intervals first and then the lower threshold on $\beta$. Multiplying by the lower bound on the probabilities proves the claim by the variational principle.

For the decreasing eigenvalues $\lambda_i$ of $M$ take $\alpha$ no larger than the resulting uniform lower bound for $\lambda_1\lambda_2$. The one and two period integrals are $Z=\sum_i\lambda_i^B\le1$ and $Z'=\sum_i\lambda_i^{2B}$. Therefore
$$
     D[p]=-\log(Z'/Z^2)\ge 1-Z'/Z^2
          ={2\sum_{i<j}(\lambda_i\lambda_j)^B\over Z^2}
          \ge2\alpha^B .
$$
This is compatible with the upper in SQ103i.

## 2. Exponential overcount even with only one starting pair per site

For a family of exact pair words let
$$
      A_{\rm del}={1\over V}\sum_{\bf L}
                  \sum_{\varnothing\ne I_t\subseteq L_t\ \forall t}
                           |D[I]| .
$$
This is the absolute cost **after** inverting the two separate circuits, before summing with the signs of PS103i (3). For any integer $D\ge1$ take sufficiently large even $s$ and all $V$ translates $p$ in plane $12$. For each $p$ take $D$ partners of orientation $23$ translated by $R+3,\ldots,R+2+D$ steps in direction one. Use $s\ge8(R+D+3+m)$ as well as the previous side bound, where $m$ is the MB103i motion budget. Each pair has disjoint vertices and no cube of side $R$ can contain it. Use one designated starting partner per $p$. At every subsequent step keep $p$ and choose any partner on its list. The words are distinct, have at most $D$ successors and predecessors and may also obey a last-to-first test. They are all outside the stationary and moving union at radius $R$.

For each word use **only** the surviving choice $I_t=\{p\}$ at every time in the nonnegative sum. By (1)
$$
                         A_{\rm del}\ge 2D^{B-1}\alpha^B .          \tag{2}
$$
Choose a fixed integer $D>1/\alpha$ and then large $\beta$ so even $D\le c\beta^{1/5}\log^{-4/5}(2\beta)$. This grows exponentially with $B$ uniformly at the allowed sides. If instead one takes all stationary disjoint pairs with arbitrary starting partner, already the analogous charge at a single fixed $B$ diverges per spatial volume as $s\to\infty$, by counting the order $V$ distant partners per $p$.

This refutes an unrestricted partner extension of the **absolute deletion estimate**. It says nothing adverse about the signed expression after cancellation inside each exact word. In particular (2) is not a lower bound on the complementary pressure. A prospective bound for these words must cancel or avoid the repeated single-loop terms. In a product row law on two independent families the single-loop charges can be nonzero while the whole exact pair defect vanishes by factorization, as in [the finite control](PARALLEL103i.txt).
