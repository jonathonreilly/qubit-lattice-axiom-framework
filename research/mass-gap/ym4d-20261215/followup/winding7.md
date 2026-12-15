# Three additional sign bits recover the full translated trace

OpenAI Codex lead with the color worker. A second observation avoids paying eight at each step of [the two-collar comparison](pair7.md). It asks for a lower bound on the affinity of a **more informative distribution**, so it does not automatically improve an existing lower bound for the previous test. The three bits are computed on the central slice only. Directly using three untreated Wilson paths could be unstable under small localized changes. The bits here are corrected by a minimum-weight choice on the whole spatial slice.

## Bound

Use the same finite lattice as (P7.1), with $\beta\ge10000$, bin diameter $\delta=1/(10^5\sqrt\beta)$, no erasures, $4j\le m$, $1\le j<n/4$. Use lifted net centers within $\delta/2$ of each link as in the nearest-center construction. For the growth test below take $j=\lceil6\log n\rceil$. The common bins are as in (B7.1) before tree gauge. Each collar also records an independent uniform spatial origin for breaking ties, translated together with the collar. This public random seed contains no field information. Add the three bits defined below, and write $A_+(g)$ for (P7.1)'s affinity using the enlarged records. For every spatial translation,
$$
 \left|A_+(g)-\frac{\operatorname{Tr}(T^{2m}U_g)}{M_{2m}}\right|
 \le 6\sqrt{2D}+4\sqrt{E_+},\qquad
 E_+=2(1-e^{-2jG/m})+240 n^3\,3^{-j}.                         \tag{W7.1}
$$
Here $D,G$ are as in [pair7](pair7.md). Thus test A of [the finite growth argument](aligned7.md) can be replaced by $A_+(g)\ge1.95/\sqrt q$ on each finite prefix, or $2/\sqrt q$ in the ordered lower limit. Indeed for the special shift, ordinary Lemma 147 bounds the translated trace ratio by the rectangle ratio with no factor eight. The errors vanish at each fixed shape under the hypotheses there. The lower bound itself remains open.

## A decoder independent of the Wilson prediction kernel

Use additive binary cochains on the central spatial torus and write $\partial$ for coboundary here. Pick the lift of each adjoint link nearest its cell's lifted center. Let $\sigma$ be the vector of actual edge signs relative to the lifts. For each face let $t_f$ be the negative-sign bit of the half trace of the product of the lifted **centers**, with a fixed convention at zero. Define
$$
 r=t+\partial\sigma,\qquad
 r_*=\arg\min_{v\in t+\mathrm{im}\,\partial}|v|,\qquad
 t+\partial\sigma_*=r_* .
$$
Hamming weight counts faces. Resolve all ties deterministically in coordinates relative to the recorded origin. Both starred quantities depend only on the bin record and origin. A face of $r$ has actual half trace at most $4\delta\le1/2$, by the product difference bound, even if the centers give a zero half trace. No assumption that $t$ is closed is required.

The difference $e=r+r_*$ is exact. Split its support into components joined by a common spatial three-cube. Each is closed. For every component of size $k<n$ choose a deterministic primitive with at most $k^2$ edges. Indeed the dual is an even graph with $k$ edges, hence decomposes into closed walks. Each walk lifts to a closed lattice walk since its length is below $n$. Sort the signed steps by axis via adjacent interchanges, then cancel consecutive inverse steps on each axis. Each interchange of different axes fills one square and the cancellations need none. Project the fillings to the dual torus and dualize back. Their total size is at most $k^2$. For the union of remaining components choose any deterministic primitive, possible since the whole cochain is exact. Let $c$ be the sum of these primitives. Record the three periods of the flat cochain
$$
                        z=\sigma+\sigma_*+c .
$$
Changing spatial edge signs by a flat system leaves $e$ fixed and shifts the periods by its three winding bits. In particular all eight labels are equally likely given the adjoint slab and origin, by applying such signs at every time. This statement does not imply independence of the two labels at opposite times.

## Pair switch with equality of labels

Condition two copies independently on the **same augmented record**. Follow the active-face decomposition and graph in [bin7](bin7.md), with the original active weights. Enlarge the graph by inserting the spatial faces of $r_1,r_2,r_*$ at time zero, retaining the original active marks as separate data. Select all components touching a spatial edge at zero. Declare an exception if any selected component has at least $j$ faces. On all other pairs switch as in (B7.1), exchanging lifts on the enlarged selected components and all remaining spatial edges at zero, and flipping signs in both copies by the relative primitive $b$ for the selected discrepancies. The central restriction $b_C$ from a selected component $C$ of size $k$ uses at most $k$ edges by the temporal propagation in [color7](color7.md). The top gradient adjustment does not affect time zero.

This operation exchanges $r_1,r_2$ since $\partial b=r_1+r_2$ on the central slice. In particular their union is unchanged. Every component entering $c_1,c_2$ lies entirely in one selected component, so only small primitives occur. Within each $C$ the sum
$$
                 b_C+c_{1,C}+c_{2,C}
$$
is flat by the central face identity restricted to $C$. It has support at most $k+2k^2<n^2$, even if the chosen primitives themselves extend outside $C$. A flat cochain with nonzero period must meet all $n^2$ parallel lines in some direction. Hence the displayed sum is exact. Summing over $C$ proves that both labels are unchanged when their $c$ terms exchange and both sign systems change by $b$. The original equality of the two labels also implies that $\sigma_1+\sigma_2+b$ is exact at time zero.

Thus the switch exchanges the central slices up to **vertex signs only**. The enlarged graph, selected set and relative edge signs remain unchanged. The proof of invariance of the weights in (B7.1) still works since any extra inserted faces with inactive weights have invariant minima. The conditional reference measure is the restricted pair of product Haar measures with common fixed record, divided by the conditional normalizations. The sign permutation and lift exchanges preserve this restriction by the label calculation. Set the map to identity on exceptions. For any $F$ invariant under exact vertex signs, of norm at most one, the conditional variance bound of (B7.1) now holds with error at most four times the exception probability.

## Paying for the reference correction

Call a face paid if it was originally active or belongs to $r_1$ or $r_2$. For any $a$ prescribed distinct faces, the probability all are paid is at most $\eta^a$, where
$$
 \eta=16/10^{10}+(2e^{-\beta/32})^{1/6}.
$$
Indeed a paid face is either marked by the fresh even-face split, or forces a half trace at most $1/2$ in at least one replica. Use the conditional independent marks followed by the same chessboard bound as in (B7.1). The marginal in each copy after averaging the record is still exactly Wilson. All bounds hold for each fixed seed.

There are two cases for $e_1$. If it has components of size at least $n$, their **union** is exact by removal of the small components. Minimality of $r_*$ implies at most half of this union can be occupied by $r_*$, since adding that union gives an admissible competitor. At least half is therefore in $r_1$, and some large connected component is at least half paid. This reasoning does not presume individual exactness for winding components.

Otherwise each component of $e_1$ is exact, hence the same comparison works individually. For any selected enlarged component $C$, every face from $r_*$ outside $r_1$ belongs to a component of $e_1$ wholly within $C$. Within each such component there are at least as many faces of $r_1$ as of $r_*$. Thus at least half the faces of $C$ are paid. In either case an exception entails a connected set of size $k\ge j$ through a central spatial edge with at least $k/2$ paid faces.

For each $k$ use at most $18n^3$ roots, $24^{2(k-1)}$ traversals and $2^k$ choices of a paid subset. Since $2\cdot24^2\sqrt\eta<1/3$, summing over $k\ge j$ costs at most $27n^3 3^{-j}$. This is more than sufficient for the error in (W7.1).

## The full trace

Apply the variance estimate to the original full square-root row $F(x)=u_x$ of [pair7](pair7.md). It is invariant under vertex signs by the independent gauge averages at the ends of the transfer. Its increment is bounded by (R2). Repeat the conditional projection argument there with the full pair density, using the actual collar kernel including its independent seed and label. Here there is no quotient. Translation equivariance holds because the origin translates too. The distance cost for the true two collars versus independent conditional observations is still at most $3\sqrt{2D}$. The full translated affinity is exactly the normalized translated trace by gluing. This proves (W7.1).

[Finite checks](winding7.py) exercise a winding obstruction, elementary correction, degeneracy and the numerical constants. They are not a formal verification. The record can still be extremely large. In particular a lower bound for the coarser adjoint affinity cannot be carried over by data processing, which gives the reverse inequality.
