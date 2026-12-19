# KL67. Predicting the whole next Wilson row without its distant endpoint

19 December 2026 UTC. Input 2f0c35e7e. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

Use the ordinary isotropic SU(2) Wilson torus of [WA67](ward67.md). Allow an arbitrary even period $u$ and let $Y=X_k$ with $\min(k,u-k)\ge 256 R$, spatial side $s\ge256R$, $\beta\ge R$, and $R$ a sufficiently large dyadic integer. Let $X=X_0$, $A=(X_1,g_0)$ including the temporal links from time zero. In the frame of $X$ write $a_e=g_0(x)X_{1,e}g_0(x+\hat i)^{-1}$ for $e=(x,i)$ and use
$$
       q_e=\sqrt\beta\log(a_e X_e^{-1})\in\mathbb R^3,\qquad
       \eta_R=R^{-4}+\beta^{-1}R^2\log^3(2R).
$$
The logarithm uses angle in $[0,\pi)$, omitting null sets. There is a Gaussian kernel $Q_X$ on $\mathbb R^{3N}$, depending only on $X,\beta,R$ and the spatial torus, with precision between $\frac12 I$ and $CI$, such that
$$
 \boxed{\displaystyle E D\big({\cal L}(q\mid X,Y)\ \Vert\ Q_X\big)
                  \le C N\eta_R .}                                  \tag{1}
$$
In particular, on the original four-row test, $2B=4d$, $k=d$, $Z=X_{2d}$,
$$
  \delta=I(A;Y\mid X,Z)/N\le I(A;Y\mid X)/N\le C\eta_R.             \tag{2}
$$
The same bound holds with $Y$ replaced by the entire remote segment from row $k$ through row $u-k$ for $k\le u/2$, keeping that $k$ in the size condition. Indeed given $X,Y$ the segment after $Y$ up to the return contains no additional information about $A$. Given $X$ the change to $(q,g_0)$ is invertible and $g_0$ is independent Haar even given $X,q,Y$, by changing gauges at time one. Use the entropy chain rule with the reference $Q_X$, which need not be supported in the chart. Thus for large $\beta,d,s$, (2) gives an upper of order
$\min(s,d,\beta^{1/6}/\sqrt{\log(2\beta)})^{-4}$.
It does not assume a one-step entropy inequality for the Wilson marginal.

## 1. The deterministic boundary term in the Ward calculation

Let $C_s$ denote the forward spatial curl on three-component **edge** arrays, separately in each color. Let $F(U)$ be the spatial plaquette array $\sqrt\beta\operatorname{Im} U_{ij}$ at a row $U$ in its original frames. Write $K_R$ for scalar spatial convolution by
$$
               H_0(x)=g(0,x)+g(1,x)
$$
using the **cut-off Green function** $g$ of [SH67 (3)](shell67.md), not a temporal link. Define $M_R=C_s^*(I+K_R)$ acting on spatial two-forms. For a scalar stencil $M$ use $M^U$ to mean that each input color at a different base is first brought to the output base along a spatial coordinate-order path of the indicated displacement in $U$. All distances in the stencils here are much less than half the side.

At the first step, let $S$ be the left-rotation score of the conditional density of $a$ given $X,Y$ relative to Haar, divided by $\sqrt\beta$. We claim for each link
$$
         \big\| S_e+q_e+(M_R^a F(a))_e\big\|_2
                            \le C\sqrt{\eta_R}.                      \tag{3}
$$
Indeed the conditional weight is proportional to
$\exp(\beta\sum_e a_e\cdot X_e)\,D(a)\,T^{k-1}(a,Y)$
where $D$ is the spatial half weight. The first term of the score differs from $-q$ by $O(1/\beta)$ in second norm, by the sine remainder and [H17.3](heat17.md). The rest is the spatial **full** score at $a$ plus the conditional mean of the next forward temporal contribution. The Markov property removes $X$ from this last prediction at fixed $a,Y$. Undoing the gauge at row one gives the corresponding covariant prediction at $X_1,Y$ in the original circle.

Apply WA67 (5) at this new origin, now taking the mean given the starting row and the distant forward row. To see the boundary term precisely, retain the positive-side terms of the right side **before** projecting. In $\langle h,d_{\rm c}^*F\rangle$ these are the temporal links at $t\ge0$ and spatial links at $t>0$. In $\langle l,d_{\rm c}F\rangle$ they are the cubes at $t\ge0$. Every mixed face at $t\ge0$ and every spatial face at $t>0$ has the full coefficient of $\Delta H$, since $h$ vanishes on the pinned spatial links. The only other terms are the spatial faces at time zero. Their coefficient is $C_s H(0)$, interpreting $H(0)$ as an edge array in the output direction. In fact $l_{0ij}=-(C_s H)_{ij}$ and the bottom face in $d_{\rm c}F$ has negative sign. Thus the positive-side sum is exactly
$$
 \text{forward face at the origin}
 -\text{positive shell}+\langle C_s H(0),F_{\rm spatial}(0)\rangle
$$
in the grid frames. This fixes the sign. The mean of each subtracted interior divergence in WA67 §3 is zero under this conditioning as well. All the positive-side terms after subtraction together cost $C\sqrt{\eta_R}$ in second norm by WA67 (6). The positive shell itself has that bound by SH67 (4) and the path comparison of WA67 §2, since the extra $\psi_0$ spatial term can now be dropped at the same cost.

For clarity, the weighted spatial half score with weights $\psi_0$ has norm $O(R^{-2}+1/\sqrt\beta)$. Replace incident face transports by the coordinate path to the face base from the output. Two paths differing by a last step and coordinate sorting differ by $O(R)$ elementary face swaps. By fourth moments the error times a scaled face has second norm $O(R/\sqrt\beta)$, paid with $\|\psi_0\|_1=O(1/R)$. The signed incidence sum that remains differences $\psi_0$ once. Its spatial $\ell^1$ norm is $O(R^{-2})$ by the same discrete product rule as SH67 (3) using one further Green difference. This also explains why a bound on a bare temporal contribution by its absolute sum would be too costly.

The boundary stencil $C_s H(0)$ has $\ell^1$ norm $O(\log(2R))$ by the first Green difference. Change the grid paths in this term to spatial coordinate paths at cost $O(\sqrt{\eta_R})$ using the per-face path comparison in WA67 §2. For the full spatial score the elementary incidence calculation gives $-C_s^{*\,a} F(a)$ up to $O(1/\sqrt\beta)$ per link by the same transport comparison over bounded paths. Combining with the **negative** boundary term gives (3). The calculations use the even circle only through reflection at opposite rows, elementary moments and the rectangle estimate. They apply for the stated $k,u$ without a quarter-period relation.

## 2. Linearize just one time step

Put $A_R=I+M_R C_s$ as a scalar matrix on edges, extended by identity in color. Then
$$
       \big\|S_e+(M_R^X F(X))_e+(A_R^X q)_e\big\|_2
                            \le C\sqrt{\eta_R}.                      \tag{4}
$$
In a single spatial plaquette insert $a_b=\exp(q_b/\sqrt\beta)X_b$ on its edges, with the inverse convention on reverse occurrences. Expand the four insertions to first order. Each $q_b$ has all fixed moments bounded by H17.3 since the angle is bounded by a constant times the chord. The quadratic remainder after scaling costs $O(1/\sqrt\beta)$ in second norm, as does replacing the final base holonomy by identity in the linear terms, by fourth moments. The resulting signed sum transports each $q_b$ to the face base by the preceding path, including the inverse link if needed. Replacing an outer coordinate path in $a$ by that in $X$ costs $O(R/\sqrt\beta)$ in fourth norm by telescoping. Appending the short paths to the edge bases and sorting them back to coordinate order in $X$ costs the same by $O(R)$ elementary swaps. Pay these errors against the bounded fourth norms of the scaled faces or $q_b$ and the $O(\log(2R))$ row sum of $M_R$. This proves (4). In particular the transported coefficient of $q$ here uses one path per displacement **after** forming the scalar product of the stencils.

## 3. Make the precision positive on every starting row

The scalar convolution $A_R$ is within $C/R$ in operator norm of the periodization of
$$
       I+C_s^*(I+K_\infty)C_s,\qquad
       K_\infty(x)=G(0,x)+G(1,x)
$$
on the infinite lattice, where periodization is performed **after differencing**. In fact the two spatial differences on the kernel yield $O((1+|x|)^{-4})$ coefficients. In the annulus the differentiated cutoff obeys the same bound and the tail sums to $O(1/R)$. The infinite symbol is at least identity. At nonzero spatial momentum the scalar multiplier for $K_\infty$ is the integral over normalized time momentum of
$(1+\cos p_0)/\sum_{j=0}^3 |e^{ip_j}-1|^2$, which is nonnegative. The differenced symbol extends continuously at zero by absolute summability. This gives the same lower on the discrete frequencies of the torus.

A separate correction is needed since $A_R^X$ with paths need not be positive or symmetric. Use all translates of the spatial cube of side $16R$, with the three links at each base included, and let $w(z)=\prod_j(1-|z_j|/(16R))_+$ for base displacements in the local lift. Divide the scalar matrix entries by $w(z)$ on their support, leaving the zeros unchanged. Call the result $A'$. Its change in absolute row and column sums is $O(\log(2R)/R)$ by the fourth-power decay, since all displacements are at most $3R$. Consequently $\frac12 I\le A'\le CI$ for large $R$.

On each cube restrict $A'$ to the principal submatrix, express all colors in the frame of the lower corner via coordinate paths in $X$, then bring the output back. Sum these positive matrices, extended by zero, dividing by $(16R)^3$. The resulting symmetric matrix $B_X$ satisfies
$$
   \tfrac12 I\le B_X\le C I,\qquad
   \|((B_X-A_R^X)q)_e\|_2\le C\sqrt{\eta_R}.                         \tag{5}
$$
The bounds on forms follow by coverage. The fraction of cubes containing an input among those containing the output is exactly $w(z)$, undoing the division. For each surviving pair the corner route and the direct path differ by a loop of a bounded number of straight segments of length $O(R)$. Sorting and using W10 (W10.6) costs $O(R/\sqrt\beta)$ in second norm. Multiply by $q_b$ on $|q_b|\le C_1\sqrt{\log(2R)}$ and use the uniform Gaussian tail outside, at cost $O(R^{-12})$ in second norm there. Sum with the bounded absolute row sum. This proves (5) without a uniform small-curvature assumption.

## 4. Entropy in the chart

Take $Q_X$ with precision $B_X$ and mean $-B_X^{-1} M_R^X F(X)$. Let $f$ be the Lebesgue density in the product of open balls of radius $\pi\sqrt\beta$ given $X,Y$. Its log derivative in $q$ equals the left score $S$ multiplied by the transposed left-trivialized differential of the exponential in scaled coordinates, plus the derivative of the log Haar Jacobian. The differential differs from identity by $O(|q_e|/\sqrt\beta)$ on each block by the integral of adjoint rotations. The fourth norm of $S_e$ is bounded independently of sizes by the true conditional score description above, Jensen and H17.3. Hence the first change costs $O(1/\sqrt\beta)$ per link in second norm.

For $\theta=|q_e|/\sqrt\beta$ the radial log Jacobian derivative is $2(\cot\theta-1/\theta)/\sqrt\beta$. It is $O(1/\sqrt\beta)$ through $\pi/2$. On the other half its square is bounded by $C/(\beta(\pi-\theta)^2)$. The unconditional probability there is $O(e^{-c\beta})$ by H17.3. Also the angle has density at most $C(1+\beta)^3\sin^2\theta$, by conditioning on all links except the next spatial link and normalizing on a ball of radius $(1+\beta)^{-1}$ at a maximizer. Split at $\pi-\theta=e^{-c\beta/4}$, using the density bound on the smaller interval and the probability bound elsewhere. This gives an exponentially small square integral on that half.

Equations (4)–(5) therefore give
$$
        E|\nabla_q\log f-\nabla_q\log Q_X|^2\le CN\eta_R .
$$
At each fixed finite size and pins the square root of $f$ extends by zero as a Sobolev function, because each boundary has the vanishing factor $\sin\theta/\theta$ and the other density factors are smooth and positive up to it. The same holds after division by the square root Gaussian on this compact support. Apply the Gaussian logarithmic Sobolev inequality and (5), then average. For example, in standard coordinates evolve the density ratio by the Ornstein–Uhlenbeck semigroup. Its entropy derivative is minus the relative Fisher information by integration by parts, and the gradient commutation factor $e^{-t}$ and weighted Cauchy bound that information by $e^{-2t}$ times its initial value. Integrate to the constant limit, first with a positive smoothing and then by Sobolev approximation. Linear rescaling costs at most the inverse least precision. This proves (1).

**Limit of the argument.** A cost per incoming step controls how much the distant endpoint changes the prediction. The same step can still carry information from its *present* row for many steps. Summing the comparison for an arbitrarily long time at fixed coupling would accumulate the error in (1). No physical rate or total continuum construction is established.
