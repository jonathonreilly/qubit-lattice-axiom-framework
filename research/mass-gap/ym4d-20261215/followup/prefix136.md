# FP136. One Wilson order for the initial returns and the neutral test

21 December 2026 UTC. Working argument on [BR136 §5](methods136.md), [CB136](blind136.md), [CP110 §3](period110.md) and the local annulus inputs of [PF115 §§2–3](prefix115.md). Same pure isotropic Wilson SU(2), probability Haar, four dimensions, half trace, actual full transfer, both spatial halves and time integrations. Every test here keeps earlier link values. In particular the statement is not an assertion about a fresh prefix at each step.

## 1. A simultaneous estimate

Let $M/m\to A>0$, $s/m\to D>0$ at the phase calibration of [MP112](match112.md), with $8\mid M$, $s$ even and $\beta=\beta_m$. Allow any fixed aspect, including $10M\le\eta s$ of [SP136](slope136.md). Use MP112 (3a) on its extra inputs, or more generally suppose $\beta\log s=o(s^3)$ as well as the local size conditions of BR136. Put $R=\lfloor\beta^{1/8}/\log(2\beta)\rfloor$. Choose $0<\alpha<2$, $0<\delta<1$, $1\le b\le R^{1-\delta}$ integral, $l=\max(b,\lceil\log(2\beta)\rceil)$ and $1\le J\le c_{\delta,\alpha}(s/R)^3$ integral. Fix $a>0$. There is one order with

* a full spanning tree,
* $J b^2(2b+3)$ plaquette closings in separated cubes,
* the three wrap seeds and $k\asymp_a s^3/(\beta\log s)$ further long closings on contractible paths,
* only unit-plaquette closings subsequently.

For the first three items together, denoted by $I$, with the same constants up to absolute factors,
$$
 \sum_{i\in I} E B_i\ \le C_{\delta,\alpha} J(l/R)^{2\alpha}+O_a(s^{-a}),\qquad
 \sum_{i\in I} E_A v_i\ \le C_{\delta,\alpha} J(l/R)^{2\alpha}+O_a(s^{-a}).       \tag{1}
$$
Here $B_i$ are [GS135 (1)](signed135.md)'s clipped returns at any admissible strides at least $R$, for example $M/8$, with any admissible polynomial parameters. The second estimate is for CB136 with the relative center sign hidden. It holds also for the ordinary signed test with this sign displayed. There is no smallness requirement on the full heat. Compared with PF115 (1), this also bounds the actual clipped resampling statistic and leaves a plaquette completion. Compared with BR136, it handles both windings and a growing number of contractible long readings within that same order.

For instance set $b=1$, $\alpha=2-\epsilon/8$, $J=\lfloor\min\{c_{\delta,\alpha}(s/R)^3,R^{4-\epsilon}\}\rfloor$ for fixed $0<\epsilon<1$. The cost vanishes since $l=R^{o(1)}$ and $J R^{-2\alpha}\le R^{-3\epsilon/4}$. Under MP112 (3a) the packing limit eventually does not bind, since $R^7=o(s^3)$. The long contractible readings separately number at least order $s^3/(\beta\log s)$. The task remaining is still of order $s^3$.

## 2. A common tree and where the private links lie

Use the positive axes from the origin. Keep BR136's separated cubes and incoming-edge exchanges but put their lower corners on its grid inside $[s/4,3s/8]^3$, shrinking the packing constant. Keep the axis detours of CB136 §3, starting at $s/2$ with $2\lfloor s/16\rfloor$ layers on each axis. Their other coordinates are below $s/8$. In the remaining region $[5s/8,7s/8]^3$ pack disjoint boxes with $h$ vertices per side, where
$$
                h=2\left\lceil(K\beta\log s)^{1/3}\right\rceil.
$$
Here $K$ is a large constant chosen last. These boxes fit with the stated count because $h=o(s)$. Round the outer region inwards to whole vertices. They meet neither a detour nor any of the initial cube trees or their attachments to the root.

In each $h$-box form the following cycle visiting each vertex once. Split into two equal parts perpendicular to the first axis. In one half start on the interface at its lowest second and third coordinates. Traverse each plane of constant third coordinate by consecutive rows in the first direction, alternating direction on successive rows. Alternate that planar path and its reverse between layers, joining matching ends. At the highest third coordinate the endpoint is again on the interface since $h$ is even. Use the mirror path through the other half in reverse order, joining the two top endpoints and the two bottom endpoints across the interface. **Omit only the bottom join** in the tree. It will give one of the $k$ long closings. The path left in each half suffices to complete all its edges by squares, as in CB136. Even one interface edge then propagates over the whole interface.

To specify the tree unambiguously start with BR136's modified nonwrapping tree. In each $h$-box and each axis detour box replace the parents of all vertices except the minimum corner by the indicated path rooted at that corner. A root can lie in the middle of a path. The old parent of the minimum is outside its box. Contracting a path to its minimum on the way toward the origin never increases any coordinate. All other parent steps strictly decrease coordinate sum. Hence the paths to the origin terminate, giving a tree. On each axis its unique rooted path follows the prescribed detour. Attachments of the separated cubes are unchanged, since all their coordinates stay below $s/2$. After the tree, solve the separated cubes in BR136 order, insert the three wraps, then the $k$ omitted edges in increasing order of the coordinate sum of the box minima, ties arbitrary.

Earlier based products do not use tree edges internal to the current large box. For a winding cycle this follows from the disjointness of all three detours and their separation from the initial cubes and attachments. Only the edges inside its detour box are claimed private. The straight part of an axis may have been used by an earlier attachment. For a contractible cycle earlier products can include paths from the origin to the earlier box minima. Such a path, traced toward the origin, visits only other boxes of strictly smaller minimum sum by the contraction argument. The same argument ensures that the common path to the current box can be kept outside its private cycle. Although this common path is used twice, it merely conjugates the cycle.

Complete all path boxes internally. Now every vertex except the origin has a known ordinary incoming edge from a smaller coordinate sum. This holds inside the boxes by their completion and at their minima by construction. It holds also on the initial cube bases by the nonwrapping trees there. Induct on the sum to fill all open edges using unit squares as in CB136 §3, then propagate the three wraps. Thus no extra exceptional link is needed. An unaccounted edge at this stage would have defeated the use of [LC135 (4)](local135.md) on the entire suffix.

## 3. Proof of the costs

The full tree gives zero by rooted gauge averaging, including for the parity-chain comparison. Indeed after fixing part of the tree, a new endpoint rotation is still free even if all the retained odd rows are given. The conditional lag-one link return has zero excess, hence so do later lags. For the initial cubes apply BR136 (8) verbatim. The changed fixed aspect only replaces the minimum period by another length of order $m$. Its local uses in BR136 §5 are $R\log^2(2\beta)=o(\min(M,s))$ and $\log\beta=O(Ms^3)$. The entire tree is still independent Haar given based readings and other time rows. The based products for the initial cubes depend on unchanged paths, so changing the unused parts of the tree cannot affect their comparison.

For each long closing retain a fixed positive fraction of its private edges, pairwise not on a common face. In its product frame forget the tree by rooted gauge averaging. Condition on all links except these retained edges. All preceding product pins are then exterior, as are **all the odd rows at any fixed stride**. The remaining variables are independent normalized six-face draws. The CP110 convolution proof therefore gives a uniform distance from one for the current Haar density, with or without the odd rows, of at most
$$
           C e^{-c s^3/\beta}\quad\hbox{or}\quad C e^{-c h^3/\beta}
$$
for a wrap or a contractible closing respectively. This remains true on averaging the exterior and changing back at the given tree values. It would in general be false if one conditioned the retained edges on their own raw tree assignments during convolution. Given a particular prefix this argument applies to any stride selected there.

Write the applicable upper as $d$. For all sufficiently large sizes $d<1/2$. The conditional lag-one return ratio minus one is the variance of the odd-row conditional density divided by the square of its mean, at most $4d^2$. All later ratios are smaller by positivity and contraction of the sweep, as in BR136. Hence $B_i\le C d^2$ at each of these closings. The three wrap errors are smaller than any prescribed inverse power by $\beta\log s=o(s^3)$. Choose $K$ so the remaining sum over at most $s^3$ boxes is $O_a(s^{-a})$.

Finally GS135 bounds the ordinary signed expectations by these returns. At each prefix the sign-hidden forecast is the conditional expectation of the sign-displayed forecast. The comparison density without the opposite pin is unchanged, so conditional Jensen bounds the sign-hidden **mean** triangular cost by the original one. Only additivity in mean on this initial segment is used here. A comparison of the two **clipped** costs on the rest does not follow from that Jensen step.

## 4. The remaining test

For $10M\le\eta s$ fix the example of §1. Let $J_{\rm rest}$ be all remaining links in the order, with the preceding links still pinned. At the logarithmic resolution of CB136, it suffices to prove
$$
                 E_A[1\wedge\sum_{i\in J_{\rm rest}}v_i^\circ]\le1/3000             \tag{2}
$$
eventually for one such pair of fixed physical sizes. Indeed (1) costs $o(1)$ and the omitted tail and projection errors on the remaining faces are $o(1)$ by LC135. Thus CB136 (3) applies with its margin. On SP136's inputs this gives rate $1/(8D)$ on the entire indicated phase completion. The signed products in (2) require fresh conditional samples at the same pins, with separate draws of the latent sign, as specified in CB136. No spatial independence between the initial cubes is assumed. No efficient generation of these samples is proved.

A hidden **neutral** two-state excitation with physical energy tending to zero would already violate the resulting trace bound, as would the massless control in SP136. Adding it as an extra independent coordinate to a model meeting (1) leaves all those initial costs unchanged. It must be charged in the remaining list. Thus the growing initial estimate cannot by itself diagnose a gap. [UR136](period136.md) rules out a tempting absolute comparison on terminal links in its specified geometry. First try the next layer of adjacent closings in (2), keeping the previous cube values and integrating all interior assignments before taking the conditional square. A useful new bound would control the **sum** of their incremental variances by the decrease of an exterior likelihood norm as the enclosing surface moves. Discard a proposed bound if it silently conditions on the interior assignment or is insensitive to the independent neutral bit. The interacting match and independent checks remain open.

[Finite diagnostic](prefix136.py) tests the combined order, private paths and completion, including removal of a winding seed. An initial diagnostic that required the *whole* winding to be private failed, precisely because of the common straight edges. The revised test checks that all internal detour edges avoid earlier attachments, as required in §3. The construction adapts the known PF115 long-path argument and CB136 path replacement. The finite test is not evidence for the asymptotic upper in (2).
