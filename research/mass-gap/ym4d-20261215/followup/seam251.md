# SC251. The common cost on both sides of the Wilson closure tilt

28 December 2026 UTC. Use the supplied four-dimensional isotropic pure SU(2) Wilson law of [GH250](gauge250.md). Probability Haar, plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$, periodic spatial side $s\in8\mathbb N$, $V=s^3$, $N=3V$. The tilt here is the actual one of GH250 (8), including the common directions, their spatial prior and all the finite windows crossing the two cuts. We also bound the tilt with the links retained. These are different interpolations.

## 1. Uniform profile

Take $K$ larger than an absolute constant, $\theta=6/(K-2)$, $n\ge\max(2R+3,\beta)$ and $R\ge1$. Let
$$
 H(t)=\int e^{(1-t)F_0+tF_1}\,d\alpha^{\otimes 2n},\qquad
 Q(t)=\log [H(0)/H(t)],\qquad a=\beta t(1-t).
$$
Here $F_i$ are as in GH250 (8). With $\varepsilon$ from its (3), put
$E=Cn(\varepsilon+N\beta\theta^R)$. For $0\le t\le1$,
$$
 \boxed{\quad
 \tfrac32(V-1)\log(1+a)-CV-E
 \ \le Q(t)\le\
 \tfrac32(V+2)\log(1+a)+CV+C\log\beta+E .
 \quad}                                                        \tag{1}
$$
The same inequalities hold for the unprojected raw-link tilt below, with $E=0$. At logarithmic running on polynomial sides and $n/m\sim C_*\log L$ as in GH250 §4, take $E=o(1)$. Then
$$
 \sup_{0\le v\le1/2}
 \left|\int_v^{1/2}\big(E_t\Delta+E_{1-t}\Delta\big)\,dt\right|
 \le CV,\qquad
 \int_0^1 |E_t\Delta|\,dt=3V\log\beta+O(V).                     \tag{2}
$$
Indeed the first expression inside the supremum equals $|Q(1-v)-Q(v)|$. The second uses concavity of $Q$, so total variation is $2\max Q-Q(1)$, and (1) at $1/2$ and at the maximum. The dominant term of the separate costs cancels for **every** paired truncation. A bound by absolute values before pairing loses at least the displayed order. Even $CV$ is far above [GA30.5](activation30.md#limits-and-discrimination).

## 2. A direction tilt with room to integrate the crossing

Let $T$ be GH250's unprojected transfer, $\lambda$ its root, $P_j=\operatorname{Tr}T^j$. Write $W$ for the spatial action. On two open arcs of length $n-1$ bonds write $x,x'$ for the initial rows and $y,y'$ for the final rows. Use $D(x,y)=\sum_i |x_i-y_i|^2$ and let $D_0,D_1$ be the sums of two such distances at the separate and crossed joins. Write $S_i=\beta D_i/2$. The raw interpolated integral $H_x(t)$ has both $T^{n-1}$ kernels, the four extra spatial half weights and $\exp[-(1-t)S_0-tS_1]$. Its endpoints are $P_n^2$ and $P_{2n}$. Bulk and Perron factors cancel in the ratio.

For the exact mixture let $w_i(U)$ be the integral over all rows given the $2n$ directions in GH250 (3), retaining every temporal factor for closure $i$. Use product probability measures $\mu_{K\beta u}$ at links. Define $H_u(t)=\int w_0^{1-t} w_1^t\,d\alpha^{\otimes 2n}$. The conditional estimate of GH250 §3 bounds $|\log H-\log H_u|$ uniformly by $CnN\beta\theta^R$. Hölder at fixed directions and GH250 (3) give
$$
 H_u(t)\ge e^{-2n\varepsilon} H_x(t),\qquad
 e^{-2n\varepsilon}P_n^2\le H_u(0)\le P_n^2 .                     \tag{3}
$$
An upper on $H_x$ alone would have the wrong direction for the upper on $H_u$.

We need one estimate for the joint distribution of a single row and its directions. For a small absolute $\rho>0$ write $\mu_u(x)$ for the row product density at strength $K\beta$. Then
$$
 \int e^{\rho\beta D(u,x)}\mu_u(x)\,d\alpha(u)
                \le e^{CN} e^{-W(x)/2}.                          \tag{4}
$$
Indeed a quaternion von Mises density at strength $h=K\beta$ is at most $C h^{3/2}e^{-h|u_i-x_i|^2/2}$, by the radial Haar integral. For $Y$ sampled from $\mu_u$, the event that all $|Y_i-u_i|\le h^{-1/2}$ costs at worst $e^{-CN}$ in probability. On it $D(x,Y)\le 2D(x,u)+2N/h$. Hence the left side is bounded by
$$
 e^{CN} h^{3N/2}\int e^{-hD(x,Y)/8}e^{-W(Y)}\,dY
$$
using (3) of GH250 at $Y$. The plaquette triangle inequality and bounded incidence give $W(x)\le 2W(Y)+C\beta D(x,Y)$. Keep half of the Gaussian decay for integration, using $K$ sufficiently large, to get (4). No independence of the spatial directions or gauge symmetry of $\alpha$ was assumed.

## 3. Upper on the tilted integral

Write $D_i(U)$ for the same two closing costs without the factor $\beta/2$, in direction space. Write $J(U)$ for the sum of $D$ between the initial rows and $D$ between the final rows. Completing the two squares at one end and then the other gives
$(1-t)D_0(U)+tD_1(U)\ge t(1-t)J(U)$.
Insert this before Hölder. For small fixed $\gamma>0$,
$$
 H_u(t)\le I_0^{1-t} I_1^t,\qquad
 I_i=\int w_i(U)\exp[\gamma\beta D_i(U)-\gamma aJ(U)]\,d\alpha^{\otimes 2n}.
$$
In $I_i$, use the joint link and direction integrals. By the squared triangle inequality the seam exponent, including $-S_i$, is at most
$$
 -\beta D_i(X)/4-\gamma a J(X)/3
             +\rho\beta\sum_{\text{four ends }j}D(U_j,X_j).
$$
Indeed $D_i(U)\le3D_i(X)+3\sum D(U_j,X_j)$ and use the reversed comparison for $J$, with $\gamma$ sufficiently small. Integrate directions using (4) at the four ends and the original spatial upper elsewhere. The resulting bound, up to $e^{CN}$, is the integral of
$$
 T^{n-1}(x,y)T^{n-1}(x',y')
     \exp[-\beta D_i(X)/4-\gamma a J(X)/3] .                     \tag{5}
$$
The identical argument bounds the raw tilt by taking directions equal to rows.

Put $A=T^{n-1}$. By positive semidefiniteness, bound each kernel by the geometric mean of the diagonal entries. Arithmetic-geometric mean on the resulting two products, one for each end, and symmetry under simultaneous time reversal reduce the integral to the one with $A(x,x) A(x',x')$. Discard the final mismatch penalty now. Integrating $y,y'$ gives at most $(C\beta^{-3/2})^{2N}$. Each diagonal factor is gauge invariant. Average independently over spatial gauge frames on the two initial rows. Retaining only the mismatches on a common spanning tree costs a factor at most
$$
              C^N(1+a)^{-3(V-1)/2}.
$$
Indeed, at fixed row the transformed tree entries are independent Haar by integrating the gauge at successive leaves. This is a statement after integrating the endpoint noise.

The remaining factor is $P_{n-1}^2$. As in [CL216](close216.md), $\lambda\ge (c\beta^{-3/2})^N$ by the constant-on-a-product-ball Rayleigh trial, since all spatial and temporal faces there have bounded individual cost. Also $P_1\le1$ for this unprojected transfer. The decreasing convex function $G_j=\log(P_j/\lambda^j)$ has $G_1\le CN\log\beta$ and $G_j\ge0$. Thus $G_{n-1}-G_n\le G_1/(n-1)$, costing $O(N)$ here. This absorbs the remaining trace ratio and proves the lower in (1) by (3).

## 4. Lower on the tilted integral

Use the raw circles first. For length $l=n$ or $2n$, the expected total action is at most $ClN$. Indeed Jensen bounds half this expectation by $\log[P_l(\beta/2)/P_l(\beta)]$. Retaining just $l-1$ successive temporal bonds upstairs gives at most $(C\beta^{-3/2})^{(l-1)N}$. The root trial downstairs gives the estimate since $l\ge\beta$. By cyclicity the action of either endpoint row and that of its joining bond have expectation at most $CN$. Call a seam edge good if the sum of these three actions is at most $C_0N$, with $C_0$ large enough for probability at least one half.

Let $d=\min(t,1-t)$ and $h=(1+\beta d)^{-1/2}$. Cover all rows of spatial cost at most $C_0N$ by at most
$$
                         e^{CN}h^{-3(V+2)}                       \tag{6}
$$
cells of maximum-link diameter $h$. To verify, take a maximal $h/2$-separated net of such rows. The disjoint product balls of radius $h/4$ have volume at least $(c h^3)^N$ each. Throughout these balls the spatial action at coupling $h^{-2}$ is at most $CN$, by the same triangle estimate. [CL216](close216.md)'s retained $2(V-1)$ spatial faces on this torus have integral at most $(Ch^3)^{2(V-1)}$ at that coupling. Their weight is at least $e^{-CN}$ on the union. Division gives (6). Assign ties measurably.

Mark each good seam edge by the cell of its lexicographically first endpoint, using fixed quaternion coordinates. The mark is symmetric in its two ends. On the circle law of the larger coefficient in the tilt, the probability that both edges are good with matching marks is at least $e^{-CN}h^{3(V+2)}$. For separate circles this is Cauchy on the cell masses. For a joined circle let $M_j$ be the one-step kernel with the symmetric mark $j$ imposed and $C_j=T^{(n-1)/2}M_j T^{(n-1)/2}$. Opposite mark probabilities obey
$$
 \frac{\operatorname{Tr} C_j^2}{P_{2n}}
 \ge \left(\frac{\operatorname{Tr} C_j T^n}{P_{2n}}\right)^2
$$
by Hilbert-Schmidt Cauchy, and the right side is the squared one-edge probability. Sum and use (6). Replacing a symmetric mark by a one-ended reading in this argument would require a separate justification.

On coincidence each interfering join has squared distance sum $O(N(h^2+1/\beta))$ by the triangle inequality through the two marked endpoints. Paying $d$ times its temporal cost therefore costs at most $CN$ in the exponent. Thus $H_x(t)$ is bounded below by $e^{-CN}h^{3(V+2)}$ times the dominant closure partition function. For the joined choice the extra log loss relative to $P_n^2$ is at most $2G_n\le CV+C\log\beta$ by GH250 (1) and CL216 (1), since $n\ge\beta$. Apply (3) and use $a\le\beta d\le2a$ to finish (1).

## 5. What can be sampled, and what still fails

At the scaling of (2), with $d=\min(t,1-t)$,
$$
 |E_t\Delta|+\sqrt{E_t\Delta^2}\ \le\ \frac{CV}{d+1/\beta}.        \tag{7}
$$
For $d\le1/\beta$ this is GH250 (8). Otherwise the log moment generating functions at $\pm d/2$ are $\log H(t\pm d/2)-\log H(t)$, at most $CV$ by (1) since the two values of $1+a$ are comparable. The tail is at most $\min(1,2e^{CV-dx/2})$ at threshold $x$. Integrate to prove (7).

Use the interval $[0,1/\beta]$ and successive doublings to $1/2$, cutting the last one short, and reflect them. Let $M=O(1+\log\beta)$ count these intervals. On an interval of length $l$ the bound in (7) is at most $CV/l$. With $J=\lceil C M V/h_0\rceil$ equal subintervals **in each**, the left sum costs at most $h_0/2$ absolute error by monotonicity of $E_t\Delta$. At each evaluation take $\lceil C M V^2/(\xi J h_0^2)\rceil$ independent exact draws from that tilted direction law, independent across evaluations. Summing the weighted variances and using Chebyshev gives error at most $h_0$ except with probability $\xi$. This counts draws assuming exact evaluation of $\Delta$. Sampling the tilted law and computing the windows are additional obligations. An independent replication of the pair uses fresh common arrays and adds one copy of $Q$ and of its error allowance. Copying one array to many powers changes the moment.

The direction laws at the two extremes have affinity
$$
 H(1/2)/\sqrt{H(0)H(1)}
             =\exp[-\tfrac32 V\log\beta+O(V)] .
$$
Even after the link chains have been integrated, the common direction data separate the two assignments. In particular the overlap integral of the minimum of their two normalized densities is at most this quantity. This lower cost for direct re-use coexists with a much smaller *signed* pressure difference. It is not a lower bound on the heat. [EP251](endpoint251.md) shows that even the massive and massless comparisons can agree to vanishing error on the whole interior of the paired tilt while disagreeing on the full integral.

## 6. Source steps and decision

The [saved tensor reading](reading-openai.md) is used selectively. Consulted the [OpenAI originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) at that revision. Euclidean build/intro.tex 55–104 separates one shared label from three private ones. In the respective build/main.tex files, Arithmetic 2060–2120 repeats all wire constraints at once, obtaining distance loss $O(1/j)$ from $j$ copies before taking limits. Adelic 462–514 outlines the joint height charge despite separate approximants at a finite set of places. Simultaneous 944–1000 uses a second evaluation of the off-diagonal entries at a common scale to halve their coefficient at each step. Dedekind 5950–6004 keeps the previous sector feasible under both signs of a common shift and uses differentiation at a regular point to apportion the total activation. Here a single $J(U)$ on the **same pair** must be feasible for both endpoint evaluations before Hölder. A comparison on raw links gives just (3). The second evaluation (4)–(5) recovers the leading cost after conditioning. There is no arithmetic height or integral minor estimate here. Iterating a midpoint bound does not recover the missing endpoint control.

Separately consulted [Levent Alpöge](https://alpo.ge/remark.pdf), pp. 3–4, items 8–10, 12, 14–16, on the multiplicity of repeated theta lifts, the cost and the use of one Bessel period across characters. The analog tested here is a common symmetric edge mark for both positions on one period, where a second insertion genuinely yields a square lower, with the full alphabet cost (6). Independent circles alone would not give that lower on the joined side. For the distinct December Alpöge–Anonymous–Claude project see the [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), [saved reading](reading-alpoge.md) and [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Read M40988 1–33 for the profile, M29208 20–69 for the shares and polynomial auxiliary range, M62381 65–95 on fitting the rounded square scale into that range and M98999 84–124 for the positive subset and displacement terms. Their subset enlargement uses nonnegative weighted differences. Here one can use positivity on each closing weight, but an analogous absolute charge for the tilt derivatives encounters (2). No archive comparison, Lean replay or transfer of an arithmetic theorem. Searches for replica swap tilt, static sign interpolation and Wilson heat seam on main de138ed5e845d9bce916d6c91d4e20b413fc55f6, open Wilson heat transfer PRs and replica thermodynamic integration in the literature did not supply the needed signed Wilson estimate.

**Decision.** Retire absolute integration of the raw or conditional scores for GA30.5. The common leading term has been removed in (2), with the remaining bound still extensive. Test the pressure difference with the endpoint gauge frames integrated **before** interpolation, pricing the relative orbit mismatch on the two closures. A bound of order $L^{\delta+o(1)}$, $\delta<1$, is still needed at the full period. A lone static sign can pass it, so retain the all-splits test of [CW251](crit251.md), unselected vacuum uniqueness and the nonzero interacting total match. Same-family working derivation and [finite checks](seam251.py). No physical edge has been proved.
