# TR177i. The transported terminal costs at most logarithmic entropy divided by depth

23 December 2026 UTC. OpenAI Codex. Working proof. This strengthens [PN177i](pinch177i.md), [WS177i](weighted177i.md) and [OC177i](contrast177i.md) to allow **arbitrarily large coupling at each distance**. The comparison uses neither a thermodynamic pressure bound nor a restriction to a gauge chart. The key point is to use an unprojected step on only part of the periodic integral. The reverse conditional information then has exactly its projected value.

## 1. Claims

On the same periodic Wilson torus put $L=4d$, $N=3s^3=n/2$, $X_j$ the raw spatial rows, $J=(X_0,X_{2d})$. Let $U_i$ be the entire row $X_i$ transported back along the positive temporal rails to time zero, with $U_0=X_0$. For $2\le k\le d$,
$$
 \boxed{\displaystyle\quad I(U_1;U_k\mid J)/N\le C\,\frac{\log(ek)}{k} .\quad} \tag{1}
$$
In particular this prices all of $U_k$, including its orientation relative to the pin. Replacing $U_k$ by the raw row $X_k$ on the left also works. For the raw row one may use the full raw first step instead of $U_1$. These are average informations under the ordinary probability measure.

As a result one can take
$$
             B_*=\min\{\log(e+\beta),\log(ed)\}
$$
in place of $B$ in PN (1)–(2), the upper estimates of WS (1)–(2) and OC (1). For example for $a$ in scaled units and the full middle row $Y$, **uniformly** over $\beta>0$ and even $s\ge8$,
$$
 \begin{aligned}
 j(0)/(2\max(1,\beta))&\le C\sqrt{\log(ed)/d},\\
 [|M_Y-M|]&\le C d^{-1/28}(\log(ed))^{19/28},\\
 [D(I+d^{-1/56}(M_Y+M))^{-1}D]
                     &\le C d^{-1/84}(\log(ed))^{19/42},\\
 \int_0^1[|D_r|]\,dr  &\le C d^{-1/8}(\log(ed))^{11/8}.
 \end{aligned}                                                     \tag{2}
$$
Here $D=M_Y-M$ and $D_r$ is the posterior change for the variable Gaussian direction of OC with its stated preliminary display. The first line uses [FL64 (3)](flow64.md). The other three still work on independent processing of the middle row. The estimates concern scaled forces. The unscaled covariance has an extra factor $\max(1,\beta)$ and a corresponding conversion of precision.

## 2. Keep a projection on the remaining arc

Write $T$ for the unprojected Wilson step including the spatial half weights and $\Pi$ for the vertex gauge average as in [NR §2](normal177i.md). For $1\le j\le d$ the marginal on $U_0,\ldots,U_j$ with $X_{2d}=z$ has density proportional to
$$
   \left(\prod_{i=1}^j T(u_{i-1},u_i)\right)
       (T\Pi)^{2d-j}(u_j,z)(T\Pi)^{2d}(z,u_0).                       \tag{3}
$$
Indeed change the integration variables at successive rows by the product of the time links, which preserves product Haar. The complementary factors are unaffected since they are invariant at each end. The remaining time links on the segment integrate to one in these variables. Integrating $z$ out leaves $(T\Pi)^{L-j}(u_j,u_0)$. Since $T$ commutes with $\Pi$, trimming either end of the list gives the shorter marginal of the same form. In particular $I(U_1;U_j)=I(U_0;U_{j-1})$.

Let $Q_i=I(X_1;X_i\mid X_0)$ on the raw circle. For $2\le j\le k$ the chain rule gives
$$
 \begin{aligned}
 I(U_0;U_{j-1})-I(U_0;U_j)
       &=I(U_1;U_j\mid U_0)-I(U_0;U_j\mid U_1),\\
 I(U_0;U_j\mid U_1)&=Q_{L-j+1}.                                    \tag{4}
 \end{aligned}
$$
For the second equality fix $u_1$ and integrate any intervening rows. The conditional density of $u_0,u_j$ is proportional to
$$
        T(u_0,u_1)T^{j-1}(u_1,u_j)(T\Pi)^{L-j}(u_j,u_0).
$$
The last factor depends only on the two vertex orbits. Given those orbits, the two orientations are independent, each drawn from a law depending only on its own orbit and $u_1$. Hence the conditional information is **exactly** that between the two orbits. Averaging over the two endpoint gauges separately replaces the first two factors by the corresponding projected powers, preserving this orbit law. On the resulting raw triple the orientations also add nothing. The conditioning row has the same marginal in both triples. Reflection with origin at row one gives (4). This argument uses invariant probability on each compact orbit and needs no free action. In particular it does not equate the forward transported information with the raw one.

Given $U_0$ the transported chain to $U_k$ and then $X_{2d}$ is Markov by (3). Also $I(U_1;X_{2d}\mid U_0)=Q_{2d}$, by the same orbit argument now at $U_1$ alone. Given $X_0$ the raw chain is Markov up to time $L-1$, so $Q_{L-j+1}\le Q_{2d}$. Each difference in (4) is therefore at least
$$
    I(U_1;U_k\mid U_0)-I(U_1;X_{2d}\mid U_0)=I(U_1;U_k\mid J).
$$
For a raw terminal, $I(X_1;X_k\mid J)$ equals the information using just their two orbits, since integrating temporal links gives independent endpoint gauge invariance even at fixed $J$. The orbits are functions of $U_1,U_k$, respectively, and the first temporal links given the incident raw rows add no information. This proves the raw comparison.

## 3. The entropy difference cancels the narrow width

Use differential entropy $h$ relative to product probability Haar and put $b=\max(1,\beta)$. The telescoped left side of (4) is $h(U_k\mid U_0)-h(U_1\mid U_0)$ by equality of the single-row marginals. A conditional one-link density relative to Haar is at most $C b^{3/2}$: at a maximizer of $x\cdot v$, $|v|\le6\beta$, the loss is bounded on the cap of radius $1/\sqrt b$ by the **quadratic** chord identity. The cap has mass at least $c b^{-3/2}$. Conditioning on all other links includes the time rails, so left and right multiplication to make the transported link preserves this bound. Conditioning on less information that does not use this spatial link also preserves it by mixing. The chain rule gives
$$
         h(U_1\mid U_0)\ge -N(C+\tfrac32\log b).
$$
For a link $e$, [NR §3](normal177i.md) gives $E|U_{i,e}-U_{i-1,e}|^2\le C/b$, since the norm is exactly the chord across the temporal plaquette. Thus $E|U_{j,e}-U_{0,e}|^2\le C j^2/b$ by Cauchy. Compare its conditional law given $U_0$ with the probability density proportional to $\exp(-b|x-U_{0,e}|^2/j^2)$. The normalizing integral is at most $C j^3 b^{-3/2}$ by polar integration, also when this exceeds one. Nonnegativity of relative entropy therefore gives
$$
 h(U_{j,e}\mid U_0)\le C+3\log j-\tfrac32\log b.                   \tag{5}
$$
Use the product comparison for all $N$ links at $j=k$. Subtract, then divide by the $k-1$ terms of (4). This proves (1) at all couplings. Comparing only the first row density to Haar would keep an unbounded $\log b$.

## 4. A spatial cut with no residual temporal interaction

For one arc use depth $k$ at both ends as in PN §2. Reveal the middle with its raw terminal rows, and **all temporal links** of the two end portions. Call this $G_0$. On the interiors use the successive transported spatial rows based at their respective pin, separately from each end. This is an invertible Haar change at fixed temporal links. The two first transported rows given $J,G_0$ are independent, with each law depending only on its own starting pin and transported terminal. In fact the two densities in the interiors are just the two products of unprojected step kernels at fixed endpoints. The statement also holds when the raw terminals coincide. Thus the information between the joint first transport list and $G_0$ given $J$ is at most the sum of (1) at the two ends, by entropy subadditivity before $G_0$ and conditional independence afterwards. The list contains the transported links, never the time rails themselves.

Now reveal the two-base spatial rims **only on interior transported rows** at depths $1,\ldots,k-1$. For information omit the four-base margin of first transports as in PN. The entropy of each revealed rim link conditional on $J,G_0$ and earlier reveals is at most (5), with $j\le k$, since its near pin is known. Even with the retained first transports also given, its entropy is at least $-C-\tfrac32\log b$ by the conditional cap bound. Indeed these data are measurable off the spatial link being charged. The joint conditional information cost of all rims is therefore at most $Cn(k/R)\log(ek)$. No hidden temporal plaquette joins two tiles, as all time links were fixed before revealing the spatial rims. All spatial plaquettes still use the original local action. The independent-tile proof including transports at the excluded wall sites now applies verbatim.

Consequently the PN information charge per link is at most $C\log(ek)(1/k+k/R)$, and the OC cost with both arms has the same bound plus its Gaussian wall term $C/R$. For the middle label alone take $k=d$ without rims. Use the smaller of the original and transported constructions, since $\log(ek)\le\log(ed)$. The rest of the two proofs, including the optimizations with $B_*$, does not use the identity of the exterior. WS then gives its weighted estimate. This proves (2), enlarging constants on bounded $d$.

No second-moment tail without a weight, uniform exponential or continuum construction follows from (2).
