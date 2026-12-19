# HT67. An upper on the Wilson heat from a single spatial row

19 December 2026 UTC. Input 5b385e3fe. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent verification open. No framework axiom.

Use the ordinary isotropic SU(2) Wilson tori with spatial side $s$, period $p=2k$ even, and half traces. Set $G_p=\log\operatorname{Tr}(T/\|T\|)^p$. At each fixed sufficiently large $\beta$ let
$$
 a(p)=\lim_{s\to\infty}G_p/s^3,\qquad J=\log(2\beta).
$$
For all sufficiently large even $p$,
$$
 \boxed{\displaystyle
       0\le a(p)\le C J(p^{-2}+\beta^{-1/3}J),\qquad
       0\le a(p)-a(p+2)\le C J p^{-1}(p^{-2}+\beta^{-1/3}J).}     \tag{1}
$$
The floor in the heat density improves on the order $\beta^{-1/4}\log^{1/2}(2\beta)$ obtained by evaluating [round 66](sources66.md)'s comparison near its last scale. Keep that comparison for its sharper power of period and its coefficient inside the window. In (1) space tends to infinity **first**. The estimate allows a residual density and subexponential decay of the decrease at every fixed coupling.

We use the local prediction calculation of [KL67](kernel67.md), with the forward and backward arcs both ending at $Z=X_k$. The new step is to measure the information cost on the whole starting plane, including links across every tile seam. We do not require convexity of its log density in tree coordinates.

## 1. A covariance estimate that allows an arbitrary affine score

Take a continuous vector $q$ and side information $Z$, conditional throughout on a further variable $h$. Assume positive definite conditional covariance $C$ of $q$ given $h$, with smooth densities for $q$ given $h,Z$ extending by zero with Sobolev square roots as in KL67 §4. Write $S$ for the Lebesgue score of that last conditional density. Let $e=S+Bq-b$ with **any** $h$-measurable $B,b$. For any positive scalar weights $w_j$ we have
$$
 I(q;Z\mid h)\le
 C_0\left(\sum_j w_j^{-1} E q_j^2\right)^{1/2}
       \left(\sum_j w_j E e_j^2\right)^{1/2}.                       \tag{2}
$$
Here and below the unconditioned notation on the right includes the average over $h$. In particular one can bound the result by $C_0\sum_j\|q_j\|_2\|e_j\|_2$, optimizing the weights separately, with zero cases by continuity.

First fix $h$ and rescale coordinates by $w_j^{-1/2}$, so scores rescale by $w_j^{1/2}$. In the rescaled coordinates rotate to diagonalize the covariance with eigenvalues $c_i$, and let $f_i=E S_i^2$ there. Integration by parts gives $E S_i=0$, $E S_i(q_j-E q_j)=-\delta_{ij}$. Thus the best affine approximation leaves squared error $\sum_i(f_i-1/c_i)$, with each summand nonnegative. The entropy of $q$ is at most $\frac12\sum_i\log(2\pi e_{\rm num} c_i)$ with $e_{\rm num}=\exp(1)$. Its entropy given $Z$ is at least $\frac12\sum_i\log(2\pi e_{\rm num}/f_i)$. Indeed apply the Gaussian logarithmic Sobolev bound in KL67 §4 to the conditional distributions using the same reference Gaussian of variances $1/f_i$. Expanding the square and integrating by parts cancels the second moments against the Gaussian log density after averaging. Consequently the information is at most
$$
 \tfrac12\sum_i\log(1+c_i(f_i-1/c_i))
    \le C_0\sqrt{\operatorname{tr} C}\sqrt{\sum_i(f_i-1/c_i)}
$$
with the rescaled covariance here. Use the trial affine approximation and then Cauchy in $h$ to obtain (2). This argument puts no spectral hypothesis on the trial matrix.

## 2. Tree coordinates with few large angles

Choose a dyadic tile side $l\le\beta^{1/6}$ and take $s\to\infty$ through multiples of $4l$. Constants below are uniform after this spatial upper limit at fixed $\beta,p,l$ and the fixed Ward radius $R$. Use [BR65 (1)–(2)](bridge65.md) along the **spatial** axes and [H17.3](heat17.md). Thus each spatial rectangular loop of fixed lengths $a,b$ has chord of any fixed moment norm at most $C_m\sqrt{ab/\beta}$ in upper limit. Both axes diverge. There is no appeal to such a bound at arbitrary simultaneous sizes.

Gauge the time-zero row $X$ inside each spatial cube of side $l$ along paths from its lower corner. Descend the dyadic subcubes as in WA67, increasing in coordinate order at each generation. These paths form a tree. Inductively each child tree includes the coordinate rays out of its lower corner. Each step between child corners along one axis follows such a ray and uses one crossing link. The child corners themselves are connected by the tree that enters a noninitial corner by its last nonzero coordinate. This gives precisely the stated paths. Keep the corresponding root frames fixed. In addition record one crossing per neighboring tile pair, on the straight line from lower corner to lower corner. Its gauged value is the **full** straight product from one root to the next. Call the list $h$.

Write $U$ for the gauged row. Define $H_e=1$ inside tiles and $H_e=h_{ab}$ at every crossing from tile $a$ to tile $b$. Use
$$
        q_e=\sqrt\beta\log(U_e H_e^{-1})
$$
on each remaining free link and set it to zero on the tree and recorded crossings. The tree variables are independent Haar independent of $(U,Z)$ by gauge changes at time zero. In fact the per-vertex path products other than the roots are independent Haar coordinates before weighting, and the gauge-invariant density given $Z$ is independent of them. The map is invertible off null sets when those coordinates are retained. Hence
$$
 I(X;Z)= I(h;Z)+I(q;Z\mid h),\qquad
                   I(h;Z)\le C N J/l^3 .                           \tag{3}
$$
There are $3(s/l)^3$ recorded links. The one-link conditional density in the full raw measure is at most $C(1+\beta)^3$ by the ball argument of KL67 §4. Conditioning down preserves this bound with the tree fixed, since multiplication by the fixed path products preserves Haar. Apply the chain rule against product Haar. The same argument bounds the one-link angle density of $q_e$ by $C(1+\beta)^3\sin^2\theta$ in the angle $\theta$.

For a link in direction $i$ at $x$ let $a_i(x)$ be the smallest dyadic side of a common cell for its ends, setting it equal to $l$ on a tile crossing. This size depends **only** on $x_i$. On a fraction at most $C/a$ of bases it equals $a$. At fixed moment order $m$,
$$
           \limsup_s\|q_{x,i}\|_m\le C_m a_i(x).                    \tag{4}
$$
For an internal link cancel the common prefix of the tree paths. The two tails have segment square-root sum $O(\sqrt{a_i})$. At a crossing use the two root paths and the straight recorded connector, of total segment square-root sum $O(\sqrt l)$. Sort by axis, paying the BR65 rectangle bound at every exchange as in WA67 (3). Angle is bounded by a constant times chord. Here and in the estimates below one can take the maximum over the finitely many base classes modulo $l$ before taking the upper limit.

For a spatial face in directions $i,j$ write $a=a_i(x), b=a_j(x)$. Linearize $F(U)=\sqrt\beta\operatorname{Im} U_{ij}$ by inserting $\exp(q_e/\sqrt\beta)H_e$ on its four links. Write $F^{\rm aff}(h,q)$ for the constant and linear terms, an affine function at fixed $h$. The useful error is
$$
          \limsup_s\|F(U)_{ij}(x)-F^{\rm aff}_{ij}(h,q)(x)\|_2
                               \le C ab/\sqrt\beta.                 \tag{5}
$$
A bound using just the larger side squared would lose a power on a single seam. For comparable sides this follows by Taylor's bound and (4). Otherwise suppose $a>b$ and call the $i$ edges long, reversing face orientation if necessary (inversion negates the imaginary part). Both $j$ edges are internal. The two $H_i$ values coincide, so the base holonomy is identity. Move the fixed rotations to the right. The product consists of $\exp(v/\sqrt\beta)$, a short insertion, $\exp(-w/\sqrt\beta)$ and another short insertion. Here $v,w$ have moment norms $O_m(a)$ and the short generators $O_m(b)$. Moreover $\|v-w\|_4\le C b$ in upper limit. Indeed the chord between the two long exponentials costs $C b/\sqrt\beta$ by telescoping with the actual plaquette and short insertions. Use the Lipschitz logarithm on angles at most one. The omitted part costs at most $C_m a(a/\sqrt\beta)^m$ in fourth norm by (4) at sufficiently high orders, which is bounded for $l\le\beta^{1/6}$. The remainder in the product of just the two long exponentials after the linear term is at most $C|v-w|(|v|+|w|)/\beta$ by varying $v$ from $w$ and using bounded second derivatives of the quaternion exponential. Terms involving a short insertion beyond linear order cost $C ab/\beta$ in second norm by fourth moments. Scaling proves (5).

## 3. Trial affine approximation

Choose $R$ satisfying the size conditions in KL67. The row density given $Z$ is proportional to $T^k(X,Z)^2$. Its left score divided by $\sqrt\beta$ is the sum of the full spatial score and the two conditional forward and backward temporal contributions. By the half-space calculation of KL67 §1, this differs per link in second norm by $C\sqrt{\eta_R}$ from
$$
                   - P_R^X F(X),\qquad
              P_R=C_s^*(I+2K_R) .
$$
Here $C_s$ is the spatial curl, $K_R$ the cut-off Green convolution there and the superscript specifies coordinate paths. The coefficient two comes from both arcs. The score and transported expression are gauge covariant. Thus in tree gauge the same error holds at every free link for the conditional Haar score given $h,Z$. A free variation changes no tree or recorded variable. The true scaled score has bounded fourth moment by conditional Jensen on the incident plaquettes.

In the $q$ chart this gives the same approximation to the Lebesgue score, up to $C a_i(x)/\sqrt\beta$ in second norm at link $(x,i)$ in upper limit. Use the differential and Haar Jacobian calculation of KL67 §4 with (4) in place of the bounded moments. On angles above $\pi/2$ the probability is $O_m((l/\sqrt\beta)^m)$ at every fixed order by (4). For example split the singular Jacobian estimate at $\pi-\theta=\beta^{-6}$, using the density bound of §2 on the last interval and order $m=60$ elsewhere on that half. The square-root extension and integration by parts for (2) hold as in KL67. The conditional covariance on free coordinates is positive definite by the strictly positive density in the open chart.

For the affine trial use $-P_R^H F^{\rm aff}(h,q)$. To estimate the path change before linearizing, the product of $H$ along a coordinate path is the product of recorded connectors between its endpoint tiles in the same coordinate order. In raw variables this is a path of at most three straight segments between tile roots. The corresponding product of $U$ uses the two tree paths and the original coordinate path. Their difference costs $C(R+l)/\sqrt\beta$ in fourth norm by BR65 sorting. Pay this against the bounded fourth norm of the actual scaled face. The absolute row sum of $P_R$ is $O(\log(2R))$ by the first Green difference. Thus at a free output in direction $k'$ with scale $c=a_{k'}(x)$ the second norm of the error in this trial is bounded in upper limit by
$$
 C\left(\sqrt{\eta_R}
       +\frac{c+(R+l)\log(2R)}{\sqrt\beta}
       +\sum_{z,i<j}|P_{R;k',ij}(z)|\,
                  \frac{a_i(x+z)a_j(x+z)}{\sqrt\beta}\right).       \tag{6}
$$
All constants here are independent of the torus along the indicated upper limit. In particular (6) needs only a first spatial difference of the Green kernel. Requiring a symmetric positive matrix in this trial would introduce a separate problem with the transported stencil.

## 4. Sum and take limits

Use (2) in its sum-of-products form with (4) and (6). Averaged over $x$, any $a_i$ has first moment $O(\log(2l))$ and second moment $O(l)$. For every $z$,
$$
 \operatorname{avg}_x a_{k'}(x)a_i(x+z)a_j(x+z)
              \le C(l\log(2l)+\log^3(2l)),\qquad i\ne j .
$$
Indeed distinct coordinate factors average independently on the grid and a repeated direction costs its second moment by Cauchy. This is where the product in (5) matters. Combining (2)–(6) gives
$$
 \limsup_{s\to\infty}\frac{I(X;Z)}{N}
 \le C\left\{\frac{J}{l^3}+\log(2l)\sqrt{\eta_R}
       +\frac{(R+l)\log(2R)\log(2l)+l+\log(2R)\log^3(2l)}
                    {\sqrt\beta}\right\}.                          \tag{7}
$$
Choose $l$ dyadic comparable to $\beta^{1/8}$ and $R$ dyadic comparable up to a sufficiently small factor to $\min(p,\beta^{1/6}/\sqrt J)$. This proves the first upper in (1) on that subsequence, since $G_p\le I(X;Z)$ by the affinity argument of [PA66 §3](pair66.md). In detail, the square root of the joint density is $T^k/\sqrt{\operatorname{Tr} T^{2k}}$ as a kernel. Testing against the unit square roots of the two marginals bounds affinity by $e^{-G_p/2}$, and Jensen gives the result.

For completeness, at fixed coupling and period, log partition per spatial site has a limit by tiling into open cubes and paying at most $C\beta p$ per boundary site to delete or restore crossing plaquettes. The log Perron norm per site also has a limit by the same comparison divided by the period and then taking the period to infinity on each finite cube. More explicitly, at fixed tile side the upper and lower limits in the large side differ by at most $C\beta$ divided by the tile side for the latter quantity, with unused sites a vanishing fraction. This removes the divisibility restriction for the heat density. Convexity of $G_p$ in $p$ and monotonicity pass to the limit. Average the two-step drops back to an even period near $p/2$ to get the second inequality of (1).

In particular $\limsup_s (G_{B-2}-G_{2B})/s^3\le C J(B^{-2}+\beta^{-1/3}J)$ at large even $B$. At each fixed coupling the left side also tends to zero by bounded monotonicity of $a$. The present upper has no positive exponential rate. The cost of retaining the coarse connectors and the affine score errors are both paid separately at the two periods if one uses this method without further cancellation.
