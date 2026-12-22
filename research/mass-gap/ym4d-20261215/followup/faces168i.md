# LF168i. The three triangle cuts and a limit of the local witness

22 December 2026 UTC. OpenAI Codex. Working argument on [FP167i](pair167i.md), [TF167i](floor167i.md) and the two unmodified Wilson frames of [DC167i](corner167i.md). Take $m\ge4$, both spectators at least four with product $B$. All pin arrays use probability Haar. We test the **whole** numerator in [ES168i (1)](split168i.md), including after an averaging that removes the prescribed pin extrema.

## 1. How much loss can the pair calculation guarantee?

In FP (1)–(2) let
$$
 \delta_*(\beta)=\inf_\mu \frac{\|(I-\Pi)F\|_2^2}{\|F\|_2^2}
$$
with the same bound $6\beta$ on each of the two fields and all probability mixtures allowed. There are absolute positive constants such that
$$
 \delta_*(\beta)\asymp \beta^4\quad(0<\beta\le1),\qquad
 e^{-C\beta}\le\delta_*(\beta)\le C(1+8\beta)^2 e^{-16\beta}
                       \quad(\beta\ge1).                              \tag{1}
$$
The lower at large $\beta$ and on compact subintervals follows from FP. For small $\beta$ write $s=w\cdot v$. Uniform expansion of the bounded exponent under product Haar gives
$E_\sigma s=\beta/4+O(\beta^2)$, since $E_0 s^2=1/4$ and either linear field has zero pairing with $s$. The test $x\cdot y$ is orthogonal to the radial projection, has Gaussian second norm two and pairs with $F$ to give $e^{-\beta}\beta E_\sigma s$. Use $\|F\|_2\le1$ to conclude the lower.

For the small-$\beta$ upper take both fields zero. The marginals of $\sigma$ are Haar and the joint density differs from one by $O(\beta)$ uniformly. Put $\bar g=\int g_w\,dw$. In the integral for $F-\bar g\otimes\bar g$ against the density difference we may replace both features by their differences from $\bar g$. Each difference has squared second norm $1-\|\bar g\|_2^2\le1-e^{-\beta}$ by rotation invariance and the mean of a feature. Thus the residual has norm $O(\beta^2)$, while $\|F\|_2\ge e^{-\beta}$ and $\Pi F=\bar g\otimes\bar g$.

For the opposite regime take fields $(a,-a)$ with $a$ Gaussian of covariance $\beta I_4$ conditioned on $|a|\le6\beta$. Without this truncation its exponential average at $w-v$ is $e^{\beta(1-s)}$, exactly canceling the dependence of the direct face on $s$. Completing the square shows that the density after truncation is proportional to
$$
        \Pr\big\{|N(\beta(w-v),\beta I_4)|\le6\beta\big\}.
$$
Its missing probability is at most the standard four-dimensional Gaussian tail at $4\sqrt\beta$, namely $\varepsilon=(1+8\beta)e^{-8\beta}$. After normalization the density differs from one by at most $\varepsilon/(1-\varepsilon)$. All features are positive, so $|F-\bar g\otimes\bar g|$ is at most this same multiple of $\bar g\otimes\bar g$ pointwise. Orthogonality proves the upper. This rules out even an inverse-power lower at large $\beta$ **on this class of mixtures**. The constructed fields have not been obtained as Wilson conditional fields.

## 2. All three spectra

Cut a square on the rising diagonal as in [AT168i §1](angular168i.md). Let $H$ be the triangular kernel at three fixed pins, as a vector with the two legs and hypotenuse as its three side arguments. For any one list $i$ let $\rho_i$ be the Gram operator on that list divided by $\|H\|_2^2$. In either frame and for every pin choice,
$$
        \operatorname{Tr}\rho_i=1,\qquad
        \|\rho_i\|_{\rm op}\le e^{-2c_\beta B},
             \qquad c_\beta=c\beta^4 e^{-C\beta}.                    \tag{2}
$$
In particular even allowing the subspace to depend on the three pins, rank $r$ in a single list captures at most $r e^{-2c_\beta B}$ of the squared norm. This conclusion applies to the unweighted triangle before any additional end insertions.

Here are the incidences needed to extend TF §§2–3. Choose an acute endpoint where the selected list meets a list on the opposite side of the partition. For a leg use its acute endpoint, and for the hypotenuse either will do. Of these two lists one is axial and the other marked. By a lattice symmetry and common changes of orientation start both paths at the origin. Keep the first axial link $U$ and the first mark $X$ at each site of the induced matching in TF. Fix all other **side** data.

* For a D square take the axial seam from $(0,0)$ to $(0,2m)$ and marked leg toward $(m,m)$. The first path on the triangle is $UY$ via $(0,1)$ to $(1,1)$ as in TF (3).
* For an A square the leg goes to $(m,0)$ and the marked seam to $(m,m)$. The path is now via $(1,0)$ to $(1,1)$. The only other active face on $Y$ is the full face to its right. On $U$ there is just the first half-face besides the boundary mixed faces. All spectator links at both endpoints of $Y$ belong to the fixed side data.

In each case the conditional kernel is $b(U)F(U^{-1}X)$ in TF (3), or its transpose. The mixed face between two neighboring $Y$'s has full weight with fixed transports. Each remaining field has norm at most $6\beta$, since the other active face is full and the other mixed faces are ordinary Wilson factors. Keeping the other interior links under their integral therefore gives precisely the mixtures of (1), including after rotation averages at other selected pairs. The normalized $b^2$ law factors over the matching with a Haar component of weight at least $e^{-14\beta}$ per pair. By TF (4)–(5) the sum of the fourth powers of the singular values of the block normalized to unit second norm is at most
$$
                     (1-e^{-14\beta}\delta_*)^{B/20}.
$$
Taking fourth roots bounds the operator norm relative to the second norm. To remove conditioning, apply this bound to each section of a pair of unit tests, then Cauchy in the two remaining groups of variables. The integral of the squared block norm is exactly the squared norm of $H$. Squaring the operator bound proves (2) by (1).

## 3. The loss with all four pins integrated

Write $F_0=Bm^2 f_h$ for one bulk log, $q(s,l,t)=\|H_{slt}\|_2^2$ and $\omega=(s,l,t,k)$ for the pins of the open square $K_\omega$. From (2) on the hypotenuse, the product through that diagonal satisfies
$$
 \|K_\omega\|_2^2\le e^{-2c_\beta B}\,q(s,l,t)q(s,k,t).
$$
On the free leg the unnormalized Gram operator is exactly the positive partial trace of AT. Its second moment is at most $e^{-2c_\beta B}q(s,l,t)^2$ by (2). Hence
$$
               2Q_h(m)-\max\{P_h(m,m),R_h(m)\}\ge2c_\beta .          \tag{3}
$$
Now let
$$
 N_m=\int\|K_\omega\|_2^4\,d\omega,\qquad
 M_m=\int q(s,l,t)^2 q(s,k,t)^2\,d\omega,
$$
$$
 \bar P_m=\frac{\log N_m-4F_0}{2B},\qquad
 \bar Q_m=\frac{\log M_m-4F_0}{4B},\qquad
 \Delta_m=\frac{\log Z_h(2m,2m)-4F_0}{B}.
$$
Here bars denote averages in a fixed frame. At fixed pins group the opposite lists by $O_\omega((a,c),(b',d))=K_\omega(a,b',c,d)$ in DC's increasing coordinates. There is an exact identity
$$
 Z_h(2m,2m)=\int\operatorname{Tr}[(O_\omega O_\omega^*)^2]\,d\omega .
                                                                        \tag{4}
$$
Reflect a reference quadrant across both grid axes. On this two by two periodic grid **both** horizontal lists meet the same neighboring quadrant and both vertical lists meet the other one. Pull each quadrant back by its reflections. On a horizontal interface the two pullbacks agree on the horizontal coordinate, and likewise for the vertical interfaces. The reversals on opposite copies thus make a common measure change. With $x=(a,c)$ and $y=(b',d)$ the four factors are $O(x,y)O(x',y)O(x',y')O(x,y')$. The pin quarters and half-weights add to one, and all Gaussian marks pair once. This proves (4) for both frames.

By (4), $Z_h(2m,2m)/N_m$ is the mean purity of the opposite-list marginal of $K_\omega/\|K_\omega\|_2$, with weights $\|K_\omega\|_2^4/N_m$. Set $J_m=B^{-1}\log(N_m/Z_h(2m,2m))$. Then
$$
 \begin{aligned}
  0\le\Delta_m&=2\bar P_m-J_m,\qquad J_m\ge0,\\
  2Q_h+P_h&\ge2\bar Q_m+\bar P_m
       \ge 2\bar P_m+2c_\beta\ge 2c_\beta .                          \tag{5}
 \end{aligned}
$$
Indeed $N_m\le e^{-4c_\beta B}M_m$, and positive transfer gives $\Delta_m\ge0$. Thus even deleting the entire additive allowance in ES (1) and replacing both extremal costs by these smaller averages would leave a numerator bounded away from zero at each fixed coupling. We do not assert that ES with those replacements holds.

In D, [SD167i (1)](difference167i.md) gives $4V_m=\Delta_m-\Delta_{2m}/4$. The loss $J_m$ involves a different grouping of lists from the three one-list purities in (2). A lower on the latter does not estimate its cancellation against $2\bar P_m$. In particular no positive lower on the signed tail at fixed coupling follows from (5).
