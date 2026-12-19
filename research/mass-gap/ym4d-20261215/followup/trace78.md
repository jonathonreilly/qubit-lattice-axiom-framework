# TR78. A small cube against an unrestricted Wilson plane

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [MA63 §§1–3](match63.md), [WD78](width78.md) and [two-slab][two] (708), (710), (721)–(723), (747). Independent verification open.

## 1. Rate bound

Use the infinite isotropic Wilson state of WD78 at fixed $\beta>0$, first jointly translation ergodic. Take the **whole** spatial plane $X_j$ at time $j$, the outgoing spatial triples $A=X_0|_D$ on a cube $D$ of side $L$ and $V=L^3$. Use natural logs. Write $s=\lim_{q\to\infty}J(q)$ in this state. As $L,|j|\to\infty$ in any order along a sequence,
$$
 \boxed{\qquad \frac{I(A;X_j)}{V}
        \le \left(s-\frac{2\log |j|}{V}\right)_+ +o(1).\qquad}       \tag{1}
$$
The error is for the state at hand. The right side is also an upper bound with the **whole future** beyond this plane, including the plane, by (708). At $j<0$ reverse time. The slope two comes from the raw return at twice the distance. The intercept uses the Shannon information rate. A bound on a maximum density would give a different intercept.

In a general stationary Gibbs state take the average of the positive part over the ergodic components, with their own $s$'s. In particular one can always use $a_\infty$ in place of $s$ by (722).

## 2. A finite inequality

Take $j>2q\ge2$ integral and $L\ge4$. Use $H=X_q$, $B=X_{2q}|_D$, $C=X_j$. Let $\mu$ and $\pi$ be the whole and cube marginals. Write $U:L^2(\pi)\to L^2(\mu)$ for the isometric inclusion and $K$ for the self-adjoint Markov operator on the plane in (710). For pair laws use densities against the product of their actual marginals, also denoting the corresponding integral operators by those densities. Set
$$
 M=f_{AH}=U^*K^q,\quad T_n=U^* K^n U,\quad
 M'=M\,\mathbf1_{\{M\le e^v\}},\quad T'=M'(M')^*,\quad
 \delta=P\{\log M(A,H)>v\}.
$$
The truncation acts on the kernel pointwise. Any pair here with a cube on one side and a disjoint record on the other has log density in $[-72\beta V,72\beta V]$ by the finite Gibbs rule for the cube and averaging, also for an infinite other record. Thus the displayed kernels involving a cube are square integrable. We claim in an ergodic state
$$
 I(A;C)\le C_\beta q L^2+144\beta V\delta+
     \log\left(2+C\,(L/j)^2 e^v\right).                              \tag{2}
$$

First put $R=P_B P_{A|B}P_{C|B}$ on the three variables. For the true law $P$,
$$
 D(P_{ABC}\|R)=I(A;C\mid B)
       \le I(A;X_{2q})-I(A;B)\le C_\beta q L^2.                      \tag{3}
$$
Indeed, include the entire intervening plane and use (708). With $e_L=H(A)/V-h_3(X_0)$, the first information on the right is at most $V[J(2q)+e_L]$ by conditional tiling in (723). The second is at least this same expression minus the surface cost by (747). No Markov property for the cube chain has been used.

Next $f_{AB}=T_{2q}=MM^*$ by reflection and the whole-plane Markov law. Consequently $0\le T'\le T_{2q}$ **pointwise**, with no assertion of operator order. The ratio $\omega(A,B)=T'(A,B)/T_{2q}(A,B)$ has $E_P(1-\omega)\le2\delta$ by keeping the two truncated legs conditional on $H$. Test the divergence in (3) with $\log(1+\omega f_{AC})$. Jensen's inequality applied after the density change gives
$$
 E_P\log(1+\omega f_{AC})\le D(P_{ABC}\|R)+\log(1+E_R\omega f_{AC}).
$$
The left side is at least $I(A;C)-144\beta V\delta$ since $\log(1+\omega f)\ge\omega\log f$. On the right, integrate over $C$ **under the product of marginals with the two pair densities**. Direct kernel multiplication gives
$$
 E_R\omega f_{AC}
 =\operatorname{Tr}(T' U^*K^{j-2q}K^j U)
 =\operatorname{Tr}(T'T_{2j-2q}).                                   \tag{4}
$$
In particular the long power is $2j-2q$. Replacing the true triple by a Markov triple without paying (3) would leave an uncontrolled error.

The trace-class positive operator $T'$ has trace $\|M'\|_{\rm HS}^2\le e^v$ by $\int M=1$. Its constant entry is at most one by kernel domination. For the projection $\Pi$ onto constants,
$$
       0\le T_n-\Pi\le C(1+n/L)^{-2}(1-\Pi)
       \quad\text{in operator order},\qquad n\ge1.                 \tag{5}
$$
To apply MA63 (2), center the cube function and average over local vertex gauges. In the two-plane pairing this can be done independently on both planes for every positive separation, by the Gibbs law. The average contracts the raw norm and has the same support of links. Use an even width covering the endpoints, at most $L+2$. The axial reflections, transfer positivity, cone in every orientation and raw diagonal tests required there follow from (708)–(710) and the interslice positivity used there. The plane is the reflected space by (708). Joint ergodicity removes the frequency atom in MA63. Positivity in (5) uses $K\ge0$. Combining (4) and (5) by testing on the eigenvectors of $T'$ proves (2).

## 3. Controlling what was discarded

At fixed $q$,
$$
        V^{-1}\log M(A,H)\longrightarrow J(q)\quad\text{in }L^1(P).
                                                                    \tag{6}
$$
Here are details to avoid a uniform typicality assumption in $q$ or $j$. Use a lexicographic chain for the cube twice, once conditioning also on $H$. Each of the two logs is a sum of logs of single-triple conditional densities at the actual triple, bounded in modulus by $36\beta$. For either sum replace the preceding cube sites by the entire lexicographic past. The mean absolute error per site tends to zero. Indeed at the origin approximate the past first by its intersection with a fixed centered box. The conditional density with full past is bounded on the product with a free triple of probability Haar law. Its projections on intermediate pasts between the finite and full ones have squared errors at most that of the finite past, tending to zero by increasing projections. The log is Lipschitz on the fixed density range. Evaluation at the actual triple costs at most the density upper bound in the integrated absolute error. The sites within fixed distance of the cube boundary have vanishing fraction. This works also keeping $H$ throughout.

Spatial averages of either full-past log converge in mean square to their means. Indeed the spatial action is ergodic here. An invariant under all spatial translations can be approximated on both sides of a cut perpendicular to a spatial axis by translating cylinder approximants arbitrarily far. By (708) it is measurable on that cut. The cone (710) in this orientation forces a vector fixed by the normal one-step transfer to be invariant under every tangential translation, including time. Joint ergodicity applies. For the averaging itself, the orthogonal complement of spatial invariants is the closed span of spatial differences, whose box averages vanish by telescoping. The difference of the two means is $J(q)$ by (723) and tiling, since the original expected log divided by $V$ has this limit. This proves (6).

Use $v=V(J(q)+\epsilon)$, $\epsilon>0$, in (2). Divide by $V$. At fixed $q,\epsilon$ the first two costs tend to zero, and the log contributes at most
$$
          (J(q)+\epsilon-2\log j/V)_+ +O((1+\log L)/V).
$$
Then increase $q$ and decrease $\epsilon$ using (721) and the Lipschitz bound for positive part. This proves (1).

For a mixture let $\mathcal I$ be the full translation-invariant field. Its variables can be approximated by cylinders translated off any given finite set, so the components retain the Gibbs rule by conditioning the local identities. Also $\mathcal I$ is represented on $X_0$ by (708), using opposite time translates of approximants. The component label is measurable on the entire lexicographic past in $X_0$, by moving plane approximants far enough in the negative first spatial direction. Thus $I(A;\mathcal I)=o(V)$ by the same two lexicographic expansions with and without this label. Add the label on the distant side to upper bound $I(A;X_j)$ and apply the component estimate under the integral. The uniform bound $72\beta$ on the normalized information permits averaging the positive errors. This argument uses the ordinary ergodic decomposition under all four translations.

## 4. The two one-sided tests

In WD78 notation take a growing cube $E=Q_R$, $|j|\to\infty$. In an ergodic state suppose
$$
            \limsup\frac{s(2R+1)^3}{2\log|j|}<1.                    \tag{7}
$$
In a general state it suffices to replace $s$ with $a_\infty$. For almost every $0<p<1$ and every fixed $Z\in L^2(X_0,\text{mask})$ the following two predictions both tend to $E(Z\mid O_p)$ in mean square,
$$
      E(Z\mid O_p|_E,X_j),\qquad E(Z\mid O_p,X_j|_E).               \tag{8}
$$
The mask may always be fully disclosed. Independent processing on the distant side is allowed. The result requires no size restriction on the other plane.

For the first test take $L=\lceil(1+\epsilon)(2R+1)\rceil$ with a fixed sufficiently small $\epsilon>0$. In WD78 (2)–(3) keep the entire second plane in every term. The fraction $\theta$ of sites fitting $E$ is bounded below, while the normalized information vanishes by (1). The negative part of the entropy difference is at most $h_E^0-h$, tending to zero in integral as in WD78. For the second test use the same cube $D$ as **second** reading and the entire first plane. Expand first on a finite enlargement of the starting cube with the priorities in WD78 (2), keeping $X_j|_D$ fixed. Drop all nonnegative contributions except those at $i$ with $i+E\subset D$. Send the enlargement to the whole plane at fixed $D,j$. Bounded densities and increasing projections give the assertion
$$
 \theta\int_0^1 [h(p)-H(W\mid O_p,X_j|_E)]\,dp
       \le V^{-1}I(X_0;X_j|_D).
$$
Here $W$ is missing at the origin in the integrand. By time symmetry (1) applies on the right. Its use comes **after** the enlargement limit. The integrand is nonnegative. For both tests apply WD78 §5 with limiting entropy $h$, using the same finite-pattern argument and fixed translations of the cube. Independent processing on the distant side follows by nesting between full and absent second readings with independent coins added. This proves (8).

Thus if $s>0$ in the ergodic case, any WD78 symbol decoded with mean square error bounded strictly below its starting-only error must use, on **each** plane individually, enclosing cubes about the target of volume at least $(2/s-o(1))\log |j|$. Bounded radii could first be enlarged. The number of sites queried inside such cubes remains unrestricted. With both readings restricted, WD78 gives the stronger common linear scale. The estimates leave room for a positive residual encoded on growing regions. There is no claim of sharpness of (7) or of an exponential rate.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
