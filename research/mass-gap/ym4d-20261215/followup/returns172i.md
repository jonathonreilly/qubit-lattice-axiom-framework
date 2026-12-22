# RT172i. A finite-period lower for a single force up to the stopped scales

22 December 2026 UTC. OpenAI Codex. Working argument. Section 1 uses the homogeneous Wilson law alone with [CL172i](collar172i.md). Section 2 uses the **unverified** producer before terminal selection in [RB143i](blocking143i.md) and the normalized comparison [GL143i](gaussian143i.md) as in [MS143i §1](signal143i.md). The direction is an obstruction to rapid decay. No claim of a positive mass or of verification of the cited construction.

## 1. Start one step before the opposite pin

Use the Wilson notation of [ST172i](star172i.md) at $\beta\ge1$, $n=2j$. Take any integer $h\ge1$, $j\ge C h$, $s\ge C h^2$. Let $f$ be any real function of modulus at most one on the first $h$ steps, with spatial support in a cube of radius $h$. It may use the entire starting row as well. Let $g$ be such a function on the last $h$ steps of the **same** half path, allowed the entire terminal row. At the opposite pins $x=X_0,y=X_j$,
$$
  \boxed{\quad E|\operatorname{Cov}(f,g\mid x,y)|^2
                      \le e^{C\beta h^{12}} J^{1/4} .\quad}          \tag{1}
$$
This holds for $J$ at every split of ST. At fixed $h$ one may replace $1/4$ by any fixed exponent below one with correspondingly changed constants and size thresholds.

Indeed take $z=X_{j-1}$. The $J$ for $k=1$ is the smallest by the projection identity of ST, so it suffices to prove (1) there. By CL (1) and Cauchy on the first history,
$$
       E|E[f\mid x,z]-E[f\mid x,y]|^2\le e^{C\beta h^{12}} J^{1/2}.
$$
Tilt the bridge by $F=1+f/2$, now reading it from $y$. Its normalizing integral has log gradient on a single link at $y$ equal to $\operatorname{Cov}(f,u_e\mid x,y)/(2E[F\mid x,y])$, with $u_e$ the outgoing step score from $y$ toward $z$. Given $x,y,z$ the step and $f$ are independent, and the conditional mean of $f$ is $E[f\mid x,z]$. Thus the last display bounds $J_F$ in CL (2) up to $C\beta^2$, by conditioning and $|u_e|\le3\beta$. Use the marked CL estimate on the reverse first history and test against $g$. The resulting mean difference at fixed pins is $\operatorname{Cov}(f,g\mid x,y)/(2 E[F\mid x,y])$. This proves (1). Choosing the two CL powers close enough to one gives the fixed-support refinement.

Make the odd reading $O_0$ of $f$ by subtracting its backward reading, and translate it to $O_j$. Take $g$ to be the reading of $f$ looking back from $j$. By conditional independence and reflection of the halves,
$$
            -E O_0 O_j=2 E\operatorname{Cov}(f,g\mid x,y).         \tag{2}
$$
For $2h<t<n-2h$ put $c(t)=-E O_0O_t$. A bounded gauge-invariant $f$ gives a skew-adjoint insertion on a slab of width $2h$. Indeed interchange of its endpoints corresponds to reflection and negates the mark. As in [PI147i (4)](pin147i.md), expansion in the transfer eigenbasis expresses $c(t)$ as a sum of nonnegative squared matrix entries times products of eigenvalues to powers $t-2h,n-t-2h$, divided by the unmarked trace. It is log convex wherever positive. Thus a signal at early fixed multiples of $h$ bounds a single-link force even for $k=1$. Placing a whole slab in the one-step segment $[j-1,j]$ would be invalid.

## 2. Application of the stopped comparison

Write $\kappa=11/(3\pi^2)$. Fix $\eta>0$ and take the block factor $L$ of RB143i for that margin. On those inputs, for every sufficiently large $\beta$ and every
$$
                r=L^p,\quad p\ge1,\quad(\kappa+\eta)\log r\le\beta ,
$$
at all even $s,n\ge\beta^2 r^4$ and **every** ST split, one has
$$
 \boxed{\quad
         \min(J,\Delta_*,\eta_{a|b}, I_1/N)
                        \ \ge\ \exp[-C_\eta(\beta r^{12}+n/r)] .\quad}       \tag{3}
$$
Here $\eta_{a|b}$ is the one-color cost in [ER171i](erase171i.md), unrelated to the margin, and $I_1=I(X_1;X_a\mid X_0,X_j)$ is from [MI171i](info171i.md). By [NP171i](near171i.md)'s pressure notation the same lower holds for $(G_{n-2k}+G_{n+2k}-2G_n)/N$ by ER (1). The volume and time thresholds are deliberately generous. The previous $O(1/\sqrt\beta)$ restriction on the late exponent in NP uses no stopped comparison and gives much better prefactors at short distances.

For detail, take the conditionally averaged spatial face reading $A$ of MS143i (1) at scale $r$, bounded by one and even under time reflection. Its radius is at most $c_0 r$. That formula applies here on the **rectangular** torus. In GL143i §6 choose the auxiliary side $P$ divisible by both $s$ and $n$ as well as its required tile side. Tile by copies of the $s^3\times n$ torus, assigning links by base. The entropy cost per coarse site is at most $C\beta r^4(1/s+1/n)=o(1)$ by counting the changed faces, including the normalizer. The missing fraction of any fixed coarse-offset stencil is $O(r/s+r/n)$. Conditional independence of the blocked draws on disjoint enlarged neighborhoods gives the product of the same pulled readings there. Thus with a common symbol at every fixed finite list of lags, for $l>2c_0$,
$$
 C(l)=\operatorname{Cov}(A,\tau_{lr} A)
      =\lambda l^{-8}+O(l^{-9})+o_l(1),
          \qquad 0<\lambda_{\min}\le\lambda\le\lambda_{\max}.
$$
The last error tends to zero as $\beta\to\infty$ uniformly under the stated restrictions, by the sequential form of GL and MS. No estimate is needed at a lag diverging with $\beta$ in coarse units.

Choose a large fixed integer $H>2c_0+2$ and set $f=\tau_{Hr} A$, $h=2Hr$. Then $O_0$ is the difference between centers $Hr$ and $-Hr$. For $t=6Hr$,
$$
          c(t)= C(4H)-2C(6H)+C(8H)\ge c_* H^{-8}>0 .
$$
Indeed $4^{-8}-2\cdot6^{-8}+8^{-8}>0$. First fix $H$ large enough for the uniform $O(H^{-9})$ error and then take large $\beta$. At $5Hr$ use just $c(5Hr)\le4$. Positivity at $6Hr$ guarantees positivity throughout the open range by the nonnegative sum above. Extrapolation of this secant to $j$ gives
$$
                         c(j)\ge c_\eta e^{-C_\eta n/r}.
$$
Use (1)–(2), then ST (1), absorbing powers of $\beta$ into $\exp(C_\eta\beta r^{12})$. For the other two quantities, the color chain rule of [OL171i §1](link171i.md) gives $\Delta_*\le C\eta_{a|b}$ and MI (2) gives $\eta_{a|b}\le I_1/N$. This proves (3) on the stated inputs.

## 3. Consequences and limits

Take $r$ the largest admissible power of $L$. At each large fixed $\beta$, on **every** joint growing sequence the upper limit of $-n^{-1}\log J$ is at most $C_\eta e^{-\beta/(\kappa+\eta)}$, and likewise for the other costs in (3). Thus on these inputs any positive endpoint-rate upper with the physical normalization of the active part requires
$$
                       \liminf_{\beta\to\infty}(\log m_\beta)/\beta
                                      \ \ge\ 1/\kappa
$$
along the chosen couplings, by $j(0)=2J$ at the quarter split and $n=2B$. This condition on a proposed calibration is only necessary. The same lattice scale already arose spectrally in MS143i (3). Here there is an explicit finite-period penalty and the test includes neighboring periods.

For example if $s\ge n$, $n\ge\beta^{15}$ and $(\kappa+\eta)\log(n/\beta)\le13\beta$, choose the largest power of $L$ below or equal to $(n/\beta)^{1/13}$. The size conditions hold for sufficiently large $\beta$, and (3) is at least $\exp(-C_\eta\beta^{1/13} n^{12/13})$. This interval grows with coupling but is bounded at every fixed coupling. The argument neither gives a subexponential lower in the fixed-coupling infinite-time limit nor excludes masslessness. The physical exponential **upper** and the nontrivial continuum construction remain open.
