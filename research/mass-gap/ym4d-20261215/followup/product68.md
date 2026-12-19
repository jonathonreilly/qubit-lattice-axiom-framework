# PR68. Summing Wilson products before taking the second moment

19 December 2026 UTC. Input 1cf32f135. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Independent verification open.

Use the tori, $R,L,\lambda,m$, left derivatives and weighted adjoint $\mathcal D$ of [IN68](interior68.md). Write $[f]=\|f\|_2+\|\partial f\|_2$. This includes **all** original links, before any pinning. We bound a sum of nonlinear errors with one scaled face in each product. The gain over estimating the terms separately comes from a squared norm of a convolution in four dimensions.

## 1. Statement

Use a lift within distance $C_0 R$ of the origin with no wrapping ambiguity. The following paths consist of boundedly many monotone legs of total length $O(R)$ with sum of square roots of straight segment lengths $O(\sqrt R)$. Any bounded concatenations below obey the same requirements. Take $F_y$ in its original frame. Let $A_y$ be a color matrix of one of the following types, with paths $P,Q$ from the same output vertex to $y$ and a plaquette holonomy $U$ brought to the output by such a path $T$ to its own base.
$$
        \operatorname{Ad}_P-\operatorname{Ad}_Q,\qquad
        [\operatorname{Im}(T U T^{-1})]_\times \operatorname{Ad}_P .    \tag{1}
$$
Here $[v]_\times w=v\times w$. Allow signs, fixed bounded scalar multiples, and bounded sums. Distances between the two plaquettes in the second type may be bounded by an absolute constant as in the applications. A deterministic auxiliary average $\mathbb E_*$ can choose paths and scalar weights. Repeated entries at a site, orientations included, are summed in the hypotheses below.

For weights $w_y$ use $H_y=\mathbb E_* |w_y|$. Set $q=16L$, $1/p=1/2-1/q$ and
$$
 f_y=\mathbb E_* |w_y|
        \left(\|A_y\|_p+\|\partial A_y\|_p+\|\partial^2 A_y\|_2\right),
$$
where the norms inside the average are taken at the chosen paths. Suppose
$$
 \sum_y H_y\le C R,\qquad
 \lambda f_y\le C L(1+|y|)^{-3}
          + C L\mathbf1_{\{y_0\in\{0,1\}\}}(1+|y|)^{-5/2}           \tag{2}
$$
in a patch of radius $O(R)$, zero elsewhere. A bounded number of translates and axis permutations is allowed. Then
$$
       \boxed{\displaystyle
       \left[\,\mathbb E_*\sum_y w_y A_y F_y\,\right]
                            \le C L^{3/2}/\lambda .}                 \tag{3}
$$
The averaging is **inside** the bracket. We will only need the second moment for the term on the two planes.

## 2. Weighted divergence

For any smooth array $a$ of one component per link color,
$$
 \|\mathcal D a\|_2\le C(\|a\|_2+\|\partial a\|_2),\qquad
 [\mathcal D a]\le C(\|a\|_2+\|\partial a\|_2+\|\partial^2 a\|_2).   \tag{4}
$$
To see this write $S_i=\lambda^2\partial_i\mathcal A$, so $\mathcal D a=\sum_i(S_i-\partial_i)a_i$. We have
$$
 \partial_j\mathcal D a=\mathcal D(\partial_j a)
                 +\sum_i\{(\partial_j S_i)a_i-[\partial_j,\partial_i]a_i\}.
$$
The last array in $j$ is bounded pointwise in Euclidean norm by $C(|a|+|\partial a|)$ since the second action derivatives have bounded entries and incidence, and the Lie brackets are $O(1/\lambda)$ linear combinations on the same link. In $E\sum_j a_j\partial_j\mathcal D a$ integrate the first term back to get $E\sum_{ij}(\partial_i a_j)(\partial_j a_i)$. This proves the first bound by adjunction. Apply it columnwise in the commutator identity to get the second. This proof also works with a subset of active links and all other links held fixed.

Use (1) of IN68 on each $F_y$. The products split exactly into
$$
 A_y W_y+\mathcal D(A_y a_y)+
                      \sum_i (\partial_i A_y)(a_y)_i .             \tag{5}
$$
The notation sends the color output of each link component through $A_y$. For the first sum, Hölder and IN68 bound the bracket by $C\sqrt L\,m^{-3/2}\sum_y f_y$. By (2) this is at most $C L^{3/2}R m^{-3/2}/\lambda$.

For the divergence take the sum of the vector fields first. At each link, its second norm and those of its first two derivative arrays are bounded by $C(k*f)$ by the product rule, Minkowski and IN68. The full norms use the counting $\ell^2$ norm of that convolution. Convolving two copies of $(1+|z|)^{-3}$ in dimension four gives an upper $C(1+|z|)^{-2}$. Split at half the separation about each endpoint, then at twice the separation and sum the outer tail. On a patch of radius $O(R)$ the last upper has $\ell^2$ norm $O(\sqrt L)$. For the plane in (2) use Young's inequality with $k$ in $\ell^{7/5}$ and the plane weight in $\ell^{14/11}$, both uniformly bounded without the factor $CL/\lambda$. This proves the required bound for the second sum by (4).

## 3. Contraction of the path derivative

A bound just using the length of the paths in the last term of (5) would lose the gain. We claim for each fixed pair of outer and inner paths and each entry in (1),
$$
            \left[\sum_i(\partial_i A_y)(a_y)_i\right]
                       \le C R/\lambda^2 .                          \tag{6}
$$
Work before the grid average in $a_y$. A link $b$ of an outer path contributes only at its occurrences and with a factor bounded by $C k(b-y)/\lambda$ after extracting the derivative scaling. The sum of $k(b-y)$ along each path is bounded. Indeed a monotone leg has $O(1+u)$ steps in a ball of radius $u$ and $k$ decreases as the third power.

Consider a single occurrence with the sum over the three colors. Write $J$ for the inner path from $y$ to the base of $b$. The link generator for output basis color $e_\alpha$ of $F_y$ is $\operatorname{Ad}_{J^{-1}}e_\alpha$, times the scalar stencil. Differentiating $\operatorname{Ad}_P e_\alpha$ there inserts
$$
   \pm 2\big(\operatorname{Ad}_{S J^{-1}} e_\alpha\big)
                      \times \operatorname{Ad}_P e_\alpha ,
$$
with $S$ the prefix to that base, including the inverse edge at a reverse occurrence. At equal transports it vanishes **for each color**. The closed path comparing $S J^{-1}$ with $P$ has segment square-root sum $O(\sqrt R)$. Its chord has second norm $C R/\lambda$ by sorting segments and [W10.6](ward10.md). This proves the extra factor for the first type, separately for each path.

For the second type any derivative on $P$ or on the framing $T$ retains a factor bounded by $C|1-U|$. For an occurrence on $U$ itself, replace its final holonomy by identity at cost $C|1-U|$ after extracting the generator. The imaginary derivative is then the signed transported generator, crossed with $\operatorname{Ad}_P e_\alpha$ as above, with $S$ now the prefix through the face. The same estimate applies. For the derivative part of the bracket in (6), further differentiation of any extracted product of transports costs $C\sqrt R/\lambda$ in Euclidean norm pointwise by bounded multiplicity. No differentiation of the absolute upper or of a sorting path is needed. Summation gives (6), also after averaging. Its contribution to (3) is $C R^2/\lambda^2\le C/\lambda$. This completes (3).

## 4. Verifying the size hypothesis

For paths in (1), a second norm bound $C b/\lambda$, $1\le b\le C R$, for their difference in the first type also gives $\|A_y\|_p\le C b/\lambda$. Indeed the fourth norm is at most $C R^2/\lambda$ by individual swaps and [H17.3](heat17.md), and interpolation uses fourth norm power $4/q$. The factor $R^{8/q}$ is bounded. For a pair with identical paths outside tails of length $O(b)$ after removing common prefixes, the first derivative costs
$$
              C\sqrt b/\lambda+C\sqrt R\,|A_y|/\lambda
$$
when the common transport factors are pulled out. This also applies to a short closed defect conjugated by a long path and then multiplying a further rotation. The second derivative costs $C R/\lambda^2$ pointwise even without the removal. For the second type the bounds for $A_y$ and its first derivative in $p$-norm are $C/\lambda$ by the individual face bound and the product rule, with the same second derivative estimate.

Thus a neighbor defect of smallest common cell size $b$ in the dyadic frames of IN68 costs at most $Cb/\lambda$ in the parentheses defining $f_y$. The same holds on clamping negative times to zero, since the monotone paths and common descents are preserved. Grid averaging gives $CL/\lambda$ for that coefficient, separately at each site. Bounded words of neighbor transports obey this estimate by telescoping and the product rule. An arbitrary path comparison of the stated geometry costs at most $CR/\lambda$, by W10.6. These two estimates will be used against fourth-dimensional weights of orders $(1+|y|)^{-3}$ and $R^{-4}$ respectively.
