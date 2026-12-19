# CH91. The full relative tail from one-sided readings with no clean sites identified

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [FU91](future91.md), [PL75](plane75.md) and [two-slab][two] (708), (721)–(723), (733)–(737), (895)–(896), (1070). Independent check open.

Use the stationary infinite Wilson law at fixed positive coupling. Write $X_j$ for the raw spatial row at time $j$, $X=X_0$, $h=h_3(X)$ and $s=J_\eta(\infty)$, all rates spatial first. On each triple independently take one of the following two observation experiments, with the **same** choice throughout all rows.

* Use independent heat of duration $t$ on each link, in the unit three-sphere metric.
* Keep the triple with probability $e^{-t}$, otherwise replace it by independent product Haar. Hide all replacement flags.

Call the observed rows $U_{t,j}$ and write $U_t=U_{t,0}$. Each use of a distinct row has independent noise. Use completed fields. Let $\mathcal E_l$ be the full raw exterior at radius $l$. For an arbitrary infinite set of integers $T$ write $S=(T-T)\cap\mathbb N_{>0}$. Then outside a **countable** exceptional set of positive $t$, for each such $T$,
$$
 \boxed{\begin{split}
 C_t:=\bigcap_l(U_t\vee\mathcal E_l)
     &= \bigcap_l(U_t\vee X_{\text{outside spatial cube }l})\\
     &= \bigcap_{R\ge1}\left(U_t\vee\bigvee_{j\in S,\ j\ge R} U_{t,j}\right).
 \end{split}}                                                     \tag{1}
$$
The first equality holds for all $t>0$. Negative times alone also suffice. The exceptional set can be chosen independently of $T$. The original force formula (895) is an integrated prediction test using clean remote half-spaces. Here even **all** the relative-tail variables, with full noise at the starting plane, are recovered from a sparse list of equally noisy rows in one direction. No limit of decreasing noise is required.

## 1. Conditional entropy production

For the prediction calculation omit the observed triple at zero, writing $U_t^-$ for the rest. Write $C_t^-$ for the same omission in $C_t$ and use a superscript minus similarly below. For side information $B$, let $f_t(B)$ be the conditional density of the **output** triple at zero given $U_t^-,B$. Use
$$
 \Phi_t(B)=E\,\mathcal D(f_t(B)),\qquad
 \mathcal D(f)=
 \begin{cases}
    \int|\nabla f|^2/f &\text{heat},\\
    \int(f-1)\log f  &\text{hidden replacement}.
 \end{cases}
$$
All integrals use probability Haar. When the conditioning field already includes $U_t^-$, the notation means conditioning on that field. All conditioning here avoids the raw origin triple and its randomization. In particular all these densities lie in $[e^{-36\beta},e^{36\beta}]$ by the Gibbs rule. They and their first derivatives are projections of the noised local Gibbs kernel and its derivatives. Hence projection convergence on increasing or decreasing fields gives convergence of the displayed functionals. In products with the free Haar argument use a countable orthonormal basis or finite tensor approximation. The derivatives are bounded by the fixed incident-face bound.

Increasing information increases $\Phi$ by convexity. For nested data the difference bounds $c_\beta E\|f_{\rm finer}-f_{\rm coarser}\|_2^2$. For jumps this follows from the positive lower bound on the second derivative of $(x-1)\log x$ on the density range. For heat the difference is the mean of $\int f_{\rm finer}|\nabla\log(f_{\rm finer}/f_{\rm coarser})|^2$ by projection. Apply the Haar Poincaré inequality to the density ratio, changing to the coarser density by the two bounds and minimizing the variance over constants. Its mean under the coarser density is one.

For fixed raw side data or independently randomized observations of other rows, $\Phi_t(B)$ decreases weakly in $t$. Couple by further noise on all the sites. On the omitted triple the heat derivatives commute in invariant frames, so Jensen bounds the new Fisher integral by the old one. For the jump channel use convexity and averaging with one. On the other sites data processing gives the remaining comparison. Uniformly for the sides used here,
$$
               0\le\Phi_t(B)\le C_\beta e^{-ct}.                    \tag{2}
$$
For jumps the deviation from one contracts by $e^{-t}$. For heat, each invariant derivative of the local Gibbs density has integral zero. Apply the Haar Poincaré inequality to its heat evolution and differentiate its squared norm to obtain exponential decrease, then average. These arguments use only compact group heat as in (896).

For a finite cube $D$ the entropy increase of its output over a duration interval, conditional on a fixed side field, is the integral of the sum of the corresponding one-site productions. Here the other sites in the conditional densities are the others **in the cube**. For heat integrate by parts as in (896). For jumps the density generator in one argument is averaging in that argument minus the identity. Factoring out the other variables' marginal gives exactly $\mathcal D$ above. Finite-list smoothness and bounds justify differentiation including at zero. At infinite duration the finite output tends to product Haar even given the side, so the integral on the full half-line is minus the initial conditional entropy.

For stationary side fields off the starting plane, divide by $|D|$ and increase the cube. At sites away from the boundary sandwich the mean production between the versions with a fixed neighborhood and with the entire other output. The two bounds converge to one another by projection. Equation (2) dominates the integrals. Thus, writing $\mathcal I$ for information per site as in FU91,
$$
 \int_0^\infty\Phi_t(\varnothing)\,dt=-h,\qquad
 \int_0^\infty\Phi_t(X_j)\,dt=J_\eta(j)-h .                         \tag{3}
$$
Likewise, for fixed other-row observations $B$ and another raw row $A$ distinct from those and the starting row,
$$
 \int_q^\infty[\Phi_v(B,A)-\Phi_v(B)]\,dv
                     =\mathcal I(U_q;A\mid B).                     \tag{4}
$$
Use (723) with the observation kernels included. The finite-window tiling proof applies since these are distinct rows, all single-site conditional entropies are bounded, and no joint density of a raw site with its own replacement output is used.

## 2. The budget for the exterior

For any finite omission list $F$, including the empty one, $C_t^F$ lies in $\sigma(U_t^F,X)$. Indeed enlarge to include $X$ and all starting randomization. The raw intersection with $X$ included is $X$ by (1070), and independent randomization can be factored out by product projection. Project the resulting representation onto $U_t^F$ and the entire raw law. Given $X$, the rest of the raw field is independent of the noises, which leaves just $U_t^F,X$. Remove any finite list of raw starting sites from the second argument of this representation. In detail, the indicator also has a version using $U_t^F$ and the raw variables off this list. Replace those finitely many raw triples by independent Haar under an equivalent probability by the finite Gibbs rule, leaving the output channels in place. Given their own available outputs the replaced triples are now conditionally independent of all outside data. Integrate the first version over that conditional kernel. This gives a representation using $U_t^F$ and just the remaining raw starting sites. This reasoning includes the atom in the conditional kernel for the jump channel. The reverse inclusion of intersections is immediate. This proves the first equality of (1).

Let $\psi(t)=\Phi_t(C_t^-)$ and $\tau(t)=\lim_{j\to\infty}\Phi_t(X_j)$. The limit uses the decreasing full positive half-spaces, which give the same predictors by screening (708). Thus $\tau\le\psi$. For $\psi$ one can use the decreasing fields with the raw spatial complement as just proved. In particular both functions are nonincreasing in $t$. Applying the cube calculation to the cube conditioned on **all its raw spatial complement**, each site's production is at least $\psi(t)$. Indeed one can generate the other outputs outside the cube from that complement with fresh independent noise. The enlarged data contain the relative exterior field with the one omission. The extra noise given the complement does not change the prediction. By (737) and (3),
$$
 s-h=\int_0^\infty\tau(t)\,dt\ \le\ \int_0^\infty\psi(t)\,dt
       \ \le\ \lim_D -|D|^{-1} H(X_D\mid X_{D^c})=s-h .             \tag{5}
$$
Consequently $\psi=\tau$ almost everywhere, and at every continuity point of $\psi$ by monotonicity. In particular
$$
     s=\int_0^\infty(\psi(t)-\Phi_t(\varnothing))\,dt .              \tag{6}
$$
In the heat case the integrand agrees almost everywhere with $M(t)$ in (895), by the conditional force identity there. The jump case uses the joint replacement of the three links, with no locations disclosed.

## 3. Recovering the prediction from a future list

As in FU91 choose $n\ge2$ times of $T$ with gaps at least $r\ge2$. Write $B_q$ for the observations of duration $q$ at all their distinct positive differences. For every $0<q<\infty$,
$$
 \boxed{\begin{split}
    \int_q^\infty [\psi(v)-\Phi_v(B_q)]_+\,dv
        &\le J_\eta(r)/n,\\
    \int_0^\infty [\psi(t)-\Phi_t(B_t)]_+\,dt
        &\le C_\beta n^{-1/2},\\
    \int_0^\infty E\|f_t(B_t)-f_t(C_t^-)\|_2^2\,dt
        &\le C_\beta\{J_\eta(r)-s+n^{-1/2}\}.
 \end{split}}                                                       \tag{7}
$$
Take the same common raw row $A$ at distance $r$ before the first time. Expand its information rate with all $n$ noisy rows in reverse order. The sum is at most $J_\eta(r)$ by screening. In each summand use (4) after recentering. With $A$ the first production in (4) is at least $\tau(v)=\psi(v)$ almost everywhere, by using just the negative raw row and reflection. Without $A$ the second is at most $\Phi_v(B_q)$ by including all positive differences. This proves the first bound.

At each $t>0$ average this first bound for $q=t$ on $[t,t+b]$. Monotonicity gives
$$
 [\psi(t)-\Phi_t(B_t)]_+\le J_\eta(r)/(nb)+\psi(t)-\psi(t+b).
$$
On each interval $[l,l+1)$, integer $l\ge0$, take $b=e^{cl/2}/\sqrt n$ with $c$ from (2). The integrated difference on that interval is at most $b\psi(l)$ by cancellation, using the uniform bound at zero there. Summation proves the second bound. For the third, condition on $U_t^-,X_r,B_t$. The resulting density is $f_t(X_r)$ by screening. The projection of that density on the data without $X_r$ is $f_t(B_t)$. For comparison with $C_t^-$, first use the entire positive half-space from $r$ instead of $X_r$, giving the same density and including the **temporal** intersection. Its prediction agrees with that of $C_t^-$ almost everywhere by (5) and coercivity. The two squared errors from the common density thus cost at most a constant times $2\Phi_t(X_r)-\Phi_t(B_t)-\psi(t)$ in mean. Integrate using (3), (5) and the second bound.

## 4. From one prediction to the whole field

For fixed $R$ let $D_R^-$ use $U_t^-$ and the remote observations at all $j\in S$ with $j\ge R$. Take $r\ge R$ fixed and $n$ arbitrarily large. The pointwise inequality with $b$ gives
$$
       \Phi_t(D_R^-)\ge\psi(t+b)
$$
for every $b>0$. Pass to the intersection over $R$. This intersection lies in $C_t^-$, since it uses only the raw exteriors with the starting outputs and **tail** noise of remote rows. More explicitly, enlarge at each radius to the corresponding raw exterior and $U_t^-$ together with all remote noises beyond that radius. Projections of products of a raw-and-starting test and an independent noise test factor. The latter projections tend to the mean by independence. Product density then gives precisely $C_t^-$ for the enlarged intersection. By coercivity, at every continuity point of $\psi$ the two intersections predict the omitted output identically, at every translated site.

Here are details for recovering joint raw laws. Use $D^F$ for the rightmost intersection in (1) omitting the finite starting list $F$ and $C^F=C_t^F$. For either intersection, returning a finite subset of omitted **outputs** adjoins just those outputs to the intersection. At large radii the underlying lists avoid their raw inputs. Make those finitely many inputs independent Haar as in §2. The returned outputs are independent of the remaining data under this equivalent law, so product projection proves the assertion. This does not require absolute continuity of the joint input and output pair against two independent Haar laws.

Conditional on $D^F$ or $C^F$, the vector of outputs on $F$ has a strictly positive bounded density by the finite Gibbs bounds. At each coordinate its conditional given all the other members agrees for the two fields by the one-site assertion and finite return. For almost every realization the two joint densities thus coincide. Their ratio is independent of each coordinate separately for product Haar almost every argument, hence constant by successive integration, and the integrals are one. The output channels on $F$ still act independently on the conditional raw laws because the conditioning uses none of their randomization. The product channel is injective on measures. For heat every finite matrix coefficient has a nonzero multiplier, with dense polynomial span, and for jumps the multiplier on centered functions of one triple is $e^{-t}$. Thus the two fields also give the same raw joint prediction on $F$. Adjoining the outputs on $F$ to both and disintegrating the identical joint input-output laws gives identical raw predictions with no omitted outputs. As $F$ varies this gives equality of the two projections on cylinders of $(X,U_t)$. Both fields are contained in that pair and both include $U_t$, proving (1).

The proof leaves all possible discontinuities of $\psi$ as exceptions. It does not assert a uniform inverse for a highly smoothing channel. Equations (1) and (7) retain the **entire** noisy starting array. They leave open whether its enlargement by the exterior changes any prediction, the vanishing of (6), and the physical exponential bound.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
