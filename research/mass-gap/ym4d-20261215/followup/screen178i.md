# SC178i. Information across a band with the spatial walls observed

23 December 2026 UTC. OpenAI Codex. Working argument, verification open. The exchange in [WS124](walls124.md) can be priced **one box at a time**, even under dependent weights on the two end rows. This gives a bound on information per volume on arbitrarily large tori. We first give a bound uniform over the entire coupling axis at fixed mesh. [The growing mesh argument](#4-growing-mesh) uses additional inputs.

## 1. Statement

Use the periodic pure isotropic Wilson SU(2) probability law of [RO178i](orientation178i.md), time $4d$, $V=s^3$, $J=(X_0,X_{2d})$. Take a band $[l,l+w]$ strictly inside the arc $[0,2d]$, $w\ge1$. Partition each spatial circle into intervals of integer lengths in $[R,2R]$, $R\ge4$, $s>4R$. Positions may be translated independently. Take $W$ to consist of

* spatial links lying in grid planes on the $w+1$ rows, and
* time links over vertices on those planes on the $w$ steps.

Include edges of the planes. A normal link with only one endpoint on a plane is not assigned to that plane. Let $A$ read the part of this arc up through row $l$, $Y$ the part from row $l+w$ onwards. Each can read its **whole** side, excluding time links in the band. Allow extra conditioning $Z=(Z_L,Z_R)$ from the respective two sides, including other wall observations. One can use independent channels on the two sides given the fields and $J,W$. Include no common unseen randomness. For absolute positive constants, for every $\beta>0$,
$$
 \boxed{\displaystyle\quad
 V^{-1} I(A;Y\mid J,W,Z)
       \le C R^3\exp(-c w e^{-C R^6}).\quad}                         \tag{1}
$$
The expectation in conditional information includes the **actual law** of all the readings. There is no estimate here uniform over their values.

For sufficiently large $\beta$, with $R^5\log(2+\beta)\le c_0\beta$ and $w\ge C_0 R\log(2+\beta)$, the bound improves to
$$
 \boxed{\qquad V^{-1} I(A;Y\mid J,W,Z)\le C\exp(-cw/R).\qquad}         \tag{2}
$$
There is no ceiling on $s,d$ or restriction to a polynomial sequence. The readings can include the gauge-invariant data of any smaller records on the respective sides. No cost for forgetting the walls is included.

## 2. Local price for exchange

Condition on $J,W,Z$. Write $a=(a_i),b=(b_i)$ for the remaining spatial links of the two caps, partitioned by open boxes with their inward links. A face involving an interior variable belongs to exactly one box in the band. After integrating the other arc, the outside pieces are separated by $J$. Thus the caps have conditional law
$$
        P(da,db)\propto L(da)M(db)\prod_i K_i(a_i,b_i).
$$
Here $L,M$ are arbitrary side measures, possibly singular. The positive kernels integrate all free time links and intermediate spatial rows of each tube. Put the cap spatial actions in the side measures. The full sides are conditionally independent given the caps and have laws depending on their own cap alone. Hence the required information is bounded by that of the caps, averaged over the conditioning.

Take two independent copies at this record. With primes for the second one, let
$$
 r_i=\log\frac{K_i(a_i,b_i)K_i(a'_i,b'_i)}
                  {K_i(a_i,b'_i)K_i(a'_i,b_i)}.
$$
The factors of the side measures cancel even if they couple every box of a cap. Subtracting the two crossed expectations gives
$$
 \sum_i E[r_i\mid J,W,Z]
       =2\{D(P\Vert P_a P_b)+D(P_a P_b\Vert P)\}.                   \tag{3}
$$
Indeed each straight pair has law $P$, each crossed pair $P_a P_b$, and one can replace the log likelihood by $\log(dP/d(P_a P_b))$ since its separate terms cancel. All ratios are bounded at fixed parameters by positivity and compactness. Thus it suffices to bound **each** $E r_i^+$ on the actual mixture. We never require an exchange succeeding simultaneously on the whole slice.

Within one tube take separated windows of steps, allowing shared end rows. Integrate internal rows and free time links in each window, leaving its spatial ends. With $k$ the unrestricted window kernel, take a nonnegative mass $Q$ on the four ends bounded by $kk'$ and invariant under interchanging just the two right ends, or both pairs. Mark independently given these rows with probability $Q/(kk')$. For example, take the minimum of the two products, straight and crossed, of a common restricted kernel $0\le G\le k$. Let $p_i$ be the probability of **no** mark given the record and both full cap pairs, integrating all interiors.

Expand into the marked mass and the residual $kk'-Q$ on each window. On at least one mark interchange the two tails at the output of the first marked window, including that output. Its factor is unchanged. Both copies are swapped on subsequent windows and intervening steps, with invariant product measure and weights. The inverse chooses the same first mark. This identifies the successful mass with its crossed counterpart, so
$$
                  e^{-r_i}\ge1-p_i .                               \tag{4}
$$
On $p_i\le1/2$, $r_i^+\le2p_i$. On the remaining event we can use Cauchy and $\Pr(p_i>1/2)\le2 E p_i$. The two paths averaged over the record each have the ordinary Wilson law. They need not be independent after this averaging.

## 3. All couplings

Align the two copies separately on the spatial rows of **this** box. In coordinate $x=0,\ldots,B$ along its first axis gauge successive links to identity except the last, starting at identity and leaving the vertex at $B$ unchanged. On side walls the transformations are determined by $W$ alone, hence identical. The wall time links change identically too. For each single step its integrated kernel can be evaluated on these representatives by changing free time links using Haar. This holds also for crossed spatial endpoints because the boundary transformation is common. There is no change of integration measure on the spatial rows.

Let $y,y'$ be the aligned output links, $h_p=|1-U_p|^2/2$, and let $S$ sum $h_p$ on all spatial faces of the box in this row in both copies, including wall faces. Then
$$
                   \sum_e |y_e-y'_e|^2\le C R^3 S .                \tag{5}
$$
Indeed along each transverse link position the links $H_x$ for $x<B$ start at the same base $H_0$ and successive differences are chords of mixed faces. Summing the squared partial sums costs $C R^2$ times their squared chords. For the last axial links $B_q$ at transverse sites $q$, the chord between $B_q H_B B_{q'}^{-1}$ and $H_0$ across a transverse edge $qq'$ is at most the sum of face chords in the entire strip. Both $H_B,H_0$ are common. Thus the difference in the two axial links at $q$ is bounded by the difference at $q'$ plus both strip errors. Follow the second coordinate to a side, where the difference vanishes. Each resulting sum contains at most $C R^2$ chords and each face is used by at most $2R$ starting sites. Cauchy proves (5).

Use all $w$ single steps. In aligned variables retain the same two time-link configurations when interchanging the outputs. Let $B_t$ sum $\beta h_p$ over both copies on the step's time faces and its output spatial faces within the box. The increase of the two time actions is at most $C R^3 B_t$ by (5), isometry and the squared triangle bound. The spatial actions cancel in the pair. For $Q$ integrate the pointwise minimum of the straight and crossed weights over these same time links. This is symmetric as required. Equivalently, given the actual internal paths including aligned time links, the chance of marking at this step is at least $\exp(-C R^3 B_t)$.

By [TM138 (1)](tails138.md), applied separately to each marginal, with Cauchy between them,
$$
 \Pr\{\textstyle\sum_t B_t>C_1 w R^3\}\le e^{-c w R^3},
                   \qquad \|B_t\|_2\le C R^3 .
$$
The faces of successive steps in this count are disjoint. On the complementary event at least half the steps have marking probability at least $e^{-C R^6}$. Consequently $E p_i\le C\exp(-c w e^{-C R^6})$.

For the price on large $p_i$ use a fixed single step. Interchanging its output and the entire suffix with **no** success restriction gives exactly the crossed integral if we use the crossed time actions there. Equivalently evaluate the single-step kernel in aligned coordinates, keep its time variables, and interchange the remaining integration rows and later time variables. The ratio $e^{-r_i}$ is the conditional mean of the exponential of minus this action change. Jensen gives $r_i^+\le C R^3 E[B_t\mid J,W,Z,a,b,a',b']$. Thus $\|r_i^+\|_2\le C R^6$ without any factor growing in $\beta$. Use (3), (4) and at most $V/R^3$ boxes to get (1).

## 4. Growing mesh

Use the deterministic restricted kernel of [CW124 §3 (5)](tensor124.md) and the actual-law rectangle estimate [GT176i (1)](gauss176i.md). We spell out which conditions are needed. The deterministic argument uses the base transverse faces and the strips along the first axis in the axial frame. It suffices to test

* the chord of every base transverse plaquette, and
* the chord of every partial rectangle from the base to depth $1,\ldots,B$ over one transverse edge, including time edges.

Require these to be at most $\eta=\epsilon R^{-2}$. These are genuine one-copy Wilson traces through $|1-P|^2=2-2\operatorname{ReTr}(P)/2$. The rectangle chords are exactly the differences from $H_0$ below the top, and at the top the difference from $H_0$ of the transverse link conjugated at its two ends by the axial holonomies. These are the only consequences of the strip sums needed in CW §3. In particular the actual axial holonomies supply the witness to existence of the wall-based choice there. The restricted integral still uses the **product of balls**, with endpoint tests and common wall choice as in CW. The rectangle tests are sufficient for membership. We do not impose them when differentiating.

For clarity on scales, in CW take $b=B$ for the distribution of the axial logarithm and normalization by $\sqrt B$, and ball radius $c_2 R^{-2}$. Both spatial summation lengths are at most $2R$, the row has at most $C R^3$ links, and the number of axial copies is $B\ge R$. Thus the same telescoping gives $E_*\le C R^2 Q_{\rm vel}$ for the velocity square of CW after absorption. The action error $C c_2 R^{-2} E_*$ is absorbed for small $c_2$, the Haar Hessian costs at most $C R$, and $\beta\ge 2R$ suffices. The weighted covariance proof of [BR124 §3](bridge124.md) with weights $e^{c t/R}$ gives the CW cross-log bound $C\beta R e^{-cT/R}$, with the two endpoint gradients of order at most $C\beta R^{-2}R^{3/2}$. No global parameters occur in this deterministic argument. Our probability estimate replaces CW (4).

Take $T=\lceil C_2 R\log(2+\beta)\rceil$ making this bound at most $(2+\beta)^{-10}$. Fit $m\ge c w/T$ such windows with one unused step between them, choosing $C_0$ large. Use the minimum of the two paired restricted products in §2. In sampling terms first test actual membership of both copies, then on membership accept with probability the minimum of one and the crossed to straight restricted ratio. Given the paths use fresh coins. After integration this is precisely the marked kernel. On membership the rejection probability is at most $(2+\beta)^{-10}$.

For a specified $k$ windows with a test failure in one copy choose one failing rectangle per window, with at most $C R^3(T+1)$ choices each. Their shorter side is one, so [PR176i §1](perimeter176i.md) requires **no** extra width. The time gaps make them vertex-disjoint, and each extent is strictly below half the corresponding period. By GT the probability is at most
$$
                 (C R^3(T+1)e^{-c\beta/R^5})^k .
$$
If half the windows or more have a failure in the pair, at least $m/4$ do in one marginal. A subset union bound gives probability at most $C e^{-c m\log(2+\beta)}$ for sufficiently small $c_0$. Otherwise use the independent coins on at least half the windows. Therefore $E p_i\le C e^{-c w/R}$. For (4) even the trivial $r_i^+\le C\beta R^3$ from changing the last step suffices. Sum (3) and absorb $\beta$ by enlarging $C_0$ to prove (2).

This establishes suppression **through the interiors with the walls revealed**. The walls themselves can carry information between the two sides. Nor can one use the tail estimates under arbitrary fixed external conditions.
