# CB66. A larger Wilson window by retaining the cubic term

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 45d75281d. Working proof, [finite controls](cubic66.py). Independent verification requested.

In the ordinary four-dimensional SU(2) Wilson model of [TP65](pressure65.md), set
$$
 J=\log(2\beta),\qquad L=\lceil(\beta J)^{1/3}\rceil,\qquad
 \epsilon_*=\beta^{-1/3}J^{2/3},\qquad
 M_*=\lfloor\alpha\epsilon_*^{-1/4}\rfloor.                        \tag{1}
$$
Take $\beta$ sufficiently large and even spatial side $s\ge C\beta^{4/3}J^5$. Uniformly in **all** time periods $u\ge4$, with the notation, tree and exponential chart of [PN65 §1](pin65.md) now at this $L$,
$$
 \begin{split}
 D(P\Vert Q)+E_P\sum_{\rm tiles}\log(J_I/J_O)&\le C s^3u\epsilon_* ,\\
 \left|\log Z_{s,u}-n\log J_I\right|&\le C s^3u\epsilon_* ,
 \end{split}                                                       \tag{2}
$$
where $n$ counts complete spatial tiles. The determinant $J_I$ includes its coordinate constants. Consequently the thermal, exact force and information estimates in §4 below extend from exponent $1/16$ to $1/12$ in the power of $\beta$ for the period. The exclusion of gapped limits retaining a particular local scalar extends to inverse spacing $o(M_*)$ in the volume-first setting of [WG65](window65.md).

The previous absolute action comparison paid $L/\sqrt\beta$. All that will be needed in its place, per vertex, is
$$
       C\left(\sqrt{L/\beta}+L^2/\beta\right)
$$
and a fraction of the very divergence being estimated. The argument retains the actual time windings.

## 1. Uniform covariance with a thin strip

First fix all root temporal links. On the reference Gaussian of one tile write $z$ for the full list of scaled internal coordinates, $F=Az$ for the list of linear faces in TP65 (4), and $\Sigma=(A^*A)^{-1}$. Then $A\Sigma A^*$ is an orthogonal projection. Every coordinate of $z$ is a sum over a bounded number of straight lines of faces with constant signs along each line. For a spatial edge, slide it along the later runs of the tree path, as in TP65 §3. For a temporal deviation, the mixed faces along the rooted tree path telescope since spatial tree components vanish. All these lines are in spatial directions. In particular $\operatorname{Var}z_i\le CL$. We need the stronger mixed estimate
$$
          |\operatorname{Cov}(F_p,z_i)|\le C                        \tag{3}
$$
componentwise, for every face and coordinate, including at arbitrary twists.

Here are details giving (3) without a logarithm. Decompose in the orthonormal spatial vertex cosines and edge sines of TP65 §2. The colour shift in time $f_t\mapsto O_t f_{t+1}$ is unitary. Its eigenvectors can be chosen with norm $u^{-1/2}$ at each time by diagonalizing the single winding, taking its $u$-th roots and transporting along time. For eigenvalue $\xi$ and spatial triple $j$, put
$$
       r=(2\sin(\pi j_1/(2L)),2\sin(\pi j_2/(2L)),
                          2\sin(\pi j_3/(2L)),\xi-1).
$$
Up to a fixed orientation on mixed faces, the projection on two-forms at this index is
$$
                     \frac{(r\wedge)(r\wedge)^*}{|r|^2}.             \tag{4}
$$
Omit spatial directions with zero index from the edge and face bases, and use zero at zero denominator. Indeed the range consists of spatial curls of transverse fields and their time differences plus arbitrary longitudinal mixed fields by TP65 §2. This is the full range of the exterior multiplication on one-forms, since spatial gradients can be absorbed by the temporal coordinate. The wedge has squared singular values $|r|^2$ off its kernel, by taking the first basis vector parallel to $r$. This also handles a single active spatial direction.

To sum a covariance along a straight strip in direction $k$, fix the other spatial indices and the time eigenvector. Write $j=j_k$ just here and $\rho^2=\sum_{i\ne k}|r_i|^2$. The sum in this one direction is a product of the basis value at the first face and the basis sum over the strip, weighted by the corresponding entry of (4), summed over $j$. The zero-index contribution is bounded by one. For $1\le j<L$, each product costs at most $C/j$ by geometric summation.

* If the faces differ in membership of $k$, the entry is bounded by $C(j/L)\rho/(\rho^2+(j/L)^2)$. Indeed nonzero off-diagonal entries exchange just one index. With the $C/j$ bound the sum is bounded absolutely, by comparison of the decreasing function $\rho/(\rho^2+x^2)$ with its integral, and is zero if $\rho=0$.
* Otherwise the entry is a rational function $(a+b r_k^2)/(\rho^2+r_k^2)$ with $|a|\le C\rho^2$, $|b|\le C$, of uniformly bounded variation in $j$. The basis factors in this direction are either both vertex cosines or both edge sines. A consecutive sum of the cosines has a difference of endpoint sines in its numerator, and a sum of sines has a difference of cosines. Multiplying by the other basis value and including normalization thus gives a bounded number of terms proportional to
$$
                 \frac{\sin(j\theta)}{L\sin(\pi j/(2L))}.
$$
  Partial sums are uniformly bounded. In fact $j/(L\sin(\pi j/(2L)))$ is bounded and monotone, and the partial sums of $\sin(j\theta)/j$ are bounded by splitting at $j=1/\operatorname{dist}(\theta,2\pi\mathbb Z)$ and summing by parts on the tail. At resonance the sine vanishes. Apply summation by parts also to the projection entry.

The other two spatial factors cost $C/L^2$ together, and the time and colour factors cost $1/u$. Sum the remaining at most $3u L^2$ choices. This proves (3). The estimate survives separate orthogonal colour rotations of either variable.

## 2. A trilinear comparison at fixed windings

Now let $z$ include all tiles. Write $V=s^3u$ and $D=D(P\Vert Q)$ with **all** variables retained. Under $P$, each coordinate of $z$ has fourth norm at most $C\sqrt L$ by [JT65 §1](joint65.md) at the new size. In detail, the requirement there is $J\sqrt{J/s}+\beta^{-2}\le C/L^2$, which follows from the stated side. The long direction used is spatial even for temporal deviations. Under $Q$ conditional on the root links this fourth norm bound follows from §1. All bounds here are averaged in $P$ when the true law is used.

For each internal face use its four signed, transported coordinates $z_{p,i}$ in product order after moving the root transport to the right and cancelling it. Zeros are allowed. Define the trilinear form
$$
    \Phi(x,y,z)=\sum_p (Ax)_p\cdot
                            \sum_{i<j} y_{p,i}\times z_{p,j}.
$$
This form depends on the root links. We claim
$$
          |E_P\Phi(z,z,z)|\le C L\sqrt{V D}+C V\sqrt L.              \tag{5}
$$
Adjoin two independent conditional Gaussian copies with covariance $\Sigma$, independent of the original data given the roots. Use these **same** conditional kernels to augment both $P$ and $Q$. Rotate the three lists by an orthogonal matrix with first column $(1,1,1)^t/\sqrt3$, writing the outputs $w_1,w_2,w_3$. The divergence is unchanged. Under the augmented reference they are independent Gaussians at fixed roots. Under the true augmented law all their coordinate fourth norms remain at most $C\sqrt L$.

Condition on the roots and $w_2,w_3$. The squared norm of the conditional mean of $A w_1$ is at most twice the conditional divergence from the Gaussian reference, since its reference covariance is a projection. This follows by testing linear exponentials, as in PN65 §1. The expected squared norm of the list $\sum_{i<j}(w_2)_{p,i}\times(w_3)_{p,j}$ over faces is at most $C V L^2$ by Cauchy and the fourth moments. The divergence chain rule therefore gives
$$
          |E\Phi(w_1,w_2,w_3)|\le C L\sqrt{V D}.
$$
At fixed original $z$ and roots, the three noises added to $z/\sqrt3$ have cross covariances $-\Sigma/3$. Expanding the product gives exactly
$$
  3^{3/2} E[\Phi(w_1,w_2,w_3)\mid z,\text{roots}]
     =\Phi(z,z,z)-E_g[\Phi(z,g,g)+\Phi(g,z,g)+\Phi(g,g,z)]
$$
with a fresh centered reference $g$ at those roots. For the first contraction the coefficient of $Az$ costs at most $CL$ per face by the two Gaussian variances. Test the conditional mean of $Az$ at fixed roots by divergence once more to get $C L\sqrt{V D}$. In each other contraction a covariance of a linear face with one coordinate costs at most $C$ by (3). The remaining true coordinate has first norm at most $C\sqrt L$. This proves (5). For an open four-cube with a colour-diagonal Gaussian every contraction is actually zero by antisymmetry, so (3) is unnecessary there.

## 3. Paying for the cubic term

Let $H$ be the full shifted action and $Q_0=|Az|^2/2$. On each internal face the actual shifted action is
$$
 \tfrac12 |F_p|^2+\beta^{-1/2}F_p\cdot\sum_{i<j}z_{p,i}\times z_{p,j}
                  +O\left(\beta^{-1}\left(\sum_i|z_{p,i}|\right)^4\right).
                                                                    \tag{6}
$$
For both exponential and TP65's stereographic coordinates, multiply the factors to second order. The linear part is $F_p/\sqrt\beta$ and the second imaginary term is the displayed cross sum divided by $\beta$. Use $1-\operatorname{Re}U=|1-U|^2/2$. Taylor with a bounded remainder suffices for sum of lengths at most $\sqrt\beta$, and above this threshold the fourth power bounds the entire error by unitarity. In particular no small-field restriction or sixth moment is needed.

For the **lower** on $\log Z$, keep the entire trial law of TP65 §4 and JT65 §2. The penalized Gaussian is symmetric under joint sign change. At identity rotations the cubic term in (6) has zero expectation. A root link within $\beta^{-1}$ of identity changes a transported spatial coordinate by at most $C|z|/\beta$, hence the mean quadratic term by $O(L/\beta)$ and the mean cubic term still vanishes at fixed root links. The remainder costs $O(L^2/\beta)$. All cut, determinant, fringe and density prices are unchanged. Thus
$$
       n\log J_I-\log Z\le C V\{J/L+JL/s+L^2/\beta\}.              \tag{7}
$$
For the true law discard the nonnegative crossing actions and apply (5)–(6). With the sine density bounded above as in PN65 (2),
$$
 \begin{aligned}
  D+E_P\sum\log(J_I/J_O)
       &\le n\log J_I-\log Z+E_P(Q_0-H),\\
  E_P(Q_0-H)
       &\le C\{ L\sqrt{VD/\beta}+V\sqrt{L/\beta}+V L^2/\beta\}\\
       &\le D/2+C V\{\sqrt{L/\beta}+L^2/\beta\}.
 \end{aligned}                                                      \tag{8}
$$
The determinant price is nonnegative. Combining (7)–(8) bounds both it and $D$ as in (2). The first line also gives the other sign of the partition estimate. In (1), $J/L$, $\sqrt{L/\beta}$ and $L^2/\beta$ are all $O(\epsilon_*)$. The count of the fringe is harmless since $JL/s=O(\epsilon_*)$.

## 4. Range of the consequences

The substitutions below mean to use (1) throughout each indicated proof and the larger sufficient side here. The older results on smaller sides remain separate.

* [TP65 (1)–(2)](pressure65.md), [PN65 (1)](pin65.md) and [AC66 (1)–(2)](arc66.md) hold with $\epsilon_*$ in place of $\epsilon_\beta$. Indeed the Riemann error of TP65 §5 is $O(1/L)$ before period subtraction, the squared score error is $O(L^2/\beta+1/L+L/s)$, and the root information cost in AC66 is $O(s^3 u J/L^3)$. Each per-site error is $O(\epsilon_*)$ or smaller. The winding price and shared-origin budget in PN65 are exactly (2). Its observed frame fit uses $L/d\to\infty$ and $d^4\epsilon_*\to0$. These hold on the enlarged window.
* The all-period results [LP65 (1)](long65.md), [HD66 (1)](drop66.md), [CU66 (1)](current66.md), [MO66 (1)](modes66.md) and the spectral statement JT65 (2) hold with $M_*$ for sufficiently small absolute $\alpha$. The packet cost per mode is $O(H m^4\epsilon_*+e^{-cH})$ for $m\le M_*$, $L/M_*\to\infty$ and the mean square score and smoothed-coordinate costs after selecting modes are $O(m^3\epsilon_*)$. These are precisely the tolerances in those extrapolations. In particular any exponential upper at fixed large $\beta$ on jointly diverging even sizes for the exact pin or for $\delta$ has lattice rate at most $C/M_*$. LP65 §3's comparison with the fixed-radius signed complement also persists by the same subtraction in its stated volume order.
* In the volume-first limits of WG65 use open four-cubes and the open version of §2. Their four-dimensional product divergence satisfies (8) with no winding term, using the same symmetric penalized trial in all directions for (7). In this case the bound for $E_P(Q_0-H)$ in (8) first absorbs half the full divergence, **then** gives the second assertion of WG65 (2). The cost to condition on the exterior remains $O(L^3J)$ per tile. Its Gaussian transport and projection arguments therefore give WG65 (1) with right side $C_K b^4(\epsilon_*+b^2 L/\beta)$. For $b^4\epsilon_*\to0$, also $b^6 L/\beta\to0$. Thus the bounded curvature scalar of WG65 §4 still has the positive reflected norm and centered tail $c\tau^{-8}$ on inverse spacings $m\to\infty$ with $m^4\epsilon_*\to0$. This excludes a unique-vacuum gapped reconstruction retaining those Grams on these spacings.

None of these consequences holds here by sending $L$ to infinity at fixed coupling. The fourth moment error in (6) would grow, even if all cubic contractions vanished. The new upper on the possible rate and the excluded calibrations do not establish the desired nontrivial interacting match or a positive physical edge.
