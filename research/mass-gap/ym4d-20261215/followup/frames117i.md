# Removing the gauge cost from the two-strip pressure comparison

20 December 2026 UTC. OpenAI Codex. Working proof following [the hidden exchange](hidden117i.md) b909b79 and [the raw-column obstruction](column117i.md) e80fa61. No independent verification. Use exactly the ordinary torus, channel, lengths and normalization of (2) of the exchange note. In particular all time links in each strip are read, with independent hidden replacements just like the spatial links. The two endpoint rows are outside both displays.

Retain the two **raw** rows $A,D$. For absolute $L,C,c>0$, $w_B,w_C\ge L$, $36\sqrt\epsilon\le1/2$, put
$$
           E_w=C(1+\beta e^{-cl})\,2^{-w/4}.
$$
Then
$$
 \begin{split}
 I(A;C,D\mid B)+I(B;D\mid C)
                    &\le G_g-G_n+V(E_{w_B}+E_{w_C}),\\
 2G_n-G_g-V(E_{w_B}+E_{w_C})
                    &\le I(B;C)\le G_h+G_g-G_n .                   \tag{1}
 \end{split}
$$
Thus for $\beta\le V=l^3$ the exponential error in width has an absolute prefactor. There is no restriction of the form $w\ge c\log\beta$. The raw displays $B,C$ are unchanged. This does not assert such a bound for the raw conditional pair on a fully observed circle. It also does not bound the last mutual information by any function tending to zero with the separation.

## 1. A thin set of defective faces

Use the path of histories of [the exchange note §4](hidden117i.md). Focus on a neighboring pair sharing one strip. By reversing its coordinate when needed, call the side **kept** by both histories the bottom. The top sides are exchanged. Write $a$ for the bottom spatial row of one history, $b$ for its first internal spatial row transported by the intervening time links into the bottom frame. Thus the first time faces have deficits $|a_e-b_e|^2/2$ on spatial edges $e$. The exchange gives $b'$ with $b'_e=b_e$ off the defective edges $J$ of §2 there. For each spatial plaquette of $b'$, the deficit is one of the two original internal spatial deficits. Indeed every link of such a square whose two values differ is marked and these marked links belong to a single component. Transport does not change the deficit.

Let $K$ consist of all endpoints of $J$ together with their spatial nearest neighbors. Take nearest-neighbor components of $K$. For every fixed vertex $v$, denoting its component by $K_v$ (empty outside $K$), we claim, for $l\ge8L$,
$$
         \Pr(|K_v|\ge m)\le C2^{-w/2}e^{-cm}\qquad(m\ge1).        \tag{2}
$$
The one-site bound $C2^{-w}$ follows by a union over a bounded number of possible defective faces. To get a size bound partition each spatial circle into intervals of lengths between $L$ and $2L$. Any connected set of $m$ sites occupies a connected set of at least $m/(2L)^3$ boxes. There are at most $36^k$ connected sets of $k$ boxes containing a specified box by traversing a spanning tree. From any such set retain at least $k/125$ boxes separated by at least three steps in the periodic maximum distance on box indices. This follows by greedy deletion of radius-two neighborhoods.

For each retained box to meet $K$ there must be a witness beginning at a bottom time face within two spatial steps of that box and using $j=\lfloor L/2\rfloor$ distinct marked links of a connecting path. The possible reads for witnesses of distinct retained boxes are disjoint since the spatial separation is at least $2L$ and each path moves by at most one in maximum distance per step, with a fixed extra margin for the start. For any $a$ such boxes the same Cauchy–Schwarz argument as for (4) of the exchange note on the **joint** set of $aj$ links and a union over paths bounds the probability by
$$
            \big[C_0 L^3(36\sqrt\epsilon)^j\big]^a .
$$
No independence between distant posterior regions is used. Take the absolute integer $L$ large enough that $36[C_0 L^3 2^{-j}]^{1/125}<1/2$. Sum over $k$ and take the geometric mean with the one-site bound. This proves (2).

## 2. Repair in the bottom frame

When $l\ge8L$, first suppose every component has size less than $l/16$. Lift each to the integer lattice in a box of side at most its size plus two. Fill its finite complementary components. The hull $D$ stays within that box and its exterior boundary edges have inner endpoints in the original component. Retain only maximal hulls. Here are details on the geometry.

The lifts are consistent along the component since a winding would need at least $l$ sites. Equivalently fill all complementary components except the one meeting the outside of the small box on the torus. Distinct components are connected and nonadjacent. If one is inside a hole of another, its hull is also inside that hole because the whole surrounding component and its exterior can reach the outside without meeting the inside component. Otherwise each lies in the other's exterior. Their hulls are disjoint since each hull is connected, misses the other component and starts in the other's exterior. They cannot be adjacent since a boundary step on both hulls would join the original components.

The cut edges of $D$ are connected under adjacency by a common elementary square, as in [AM101](all101.md). Indeed any component of this cut under that adjacency has even parity around every square. On the integer lattice this makes it the gradient modulo two of a vertex label by integration along paths, using square interchanges and cancellations. Since $D$ and its exterior are both connected the label is constant on each, so a nonempty component is the entire cut. Endpoints of the cut therefore form a connected graph with nearest-neighbor edges between them (even opposite cut edges of a square have their four endpoints joined this way). All these vertices are free of incident defective edges, because of the one-step thickening in $K$. The boundary graph can be used as a set of fixed anchors, including its inner vertices. This argument concerns a small lift and so needs no parity claim on noncontractible paths.

Let $m$ be the size of the component making a maximal hull. Inside $D$ choose a forest rooted on the inner anchors covering all remaining vertices, orienting child to parent. Choose all geometry deterministically from the union of flags. Set $g=1$ on all anchors and outside the hulls. On a tree edge $e=(i,j)$ choose $g_i$ successively by
$$
                g_i a_e g_j^{-1}=b'_e b_e^{-1}a_e .                \tag{3}
$$
Use inverses for reversely oriented reads. Apply this vertex gauge to $a$ and also at the same vertices on the adjacent **outside** time links if present. Leave the time links into the strip in their post-exchange values. All terms below the first time face are unchanged, including a possible end factor $u$ of the separated return, by gauge invariance. This is why the repair is on the kept side. At the $B$ strip that side faces the middle of the segment, and likewise at $C$. The intervening gap keeps the two repairs disjoint.

At fixed exchanged strip interiors the map preserves product Haar on all the unobserved variables. On forest edges (3) is left multiplication by a fixed group element. Given those original edges, on every other affected link it is a fixed two-sided translation. The original $b$ is available by reversing the interior permutation, which depends only on the union flags. Thus one has a bijection with Haar Jacobian one on these fibers, followed in the inverse direction by the original exchange. The repair acts only on rows facing the empty middle gap and on incident gap time links. The raw endpoints $A,D$ are on the opposite sides of their respective strips and are still permuted exactly, even at zero exterior margin. In particular no displayed value has been changed. It is not necessary for the repair itself to square to the identity.

## 3. Cost of the changed first faces

On the trees the mismatch with $b'$ is the original chord mismatch, by (3). On edges of the anchor graph the same holds since $b'=b$ there. Any other edge incident to $D$ can be closed by a path of tree and anchor edges of length at most $C(1+m)^3$. Compare the products along this path for $a^g$ and $b'$ by telescoping. To compare each product with the missing edge use the two loop deficits, taking square roots. The loops lie in a box of side $O(m+1)$ in the lift. Sorting coordinate steps by adjacent interchanges and canceling inverse pairs fills each with at most $C(1+m)^6$ squares counted with repetition. Every interchange costs the chord deficit of one spatial plaquette by bi-invariance. The plaquette deficits of $a^g$ are those of $a$.

Consequently the total positive log cost in either history from this hull is bounded by
$$
        C(1+m)^{15}\max_p \beta h_p ,                              \tag{4}
$$
where the maximum uses only the two original histories in the bottom and first internal rows, their intervening faces, and a box of radius $C(1+m)$ about any vertex of the generating component. Indeed the chord error is at most $C(1+m)^6\max_p\sqrt{h_p}$ and there are $O((1+m)^3)$ affected edges. Beyond all hulls there is no change. In the ordinary law each $\beta h_p$ has bounded second moment, by the halving estimate of [the column note](column117i.md) using either incident axis as time. Each history marginal is ordinary even for the alternating path of displays. The maximum in (4) thus has second norm at most $C(1+m)^{3/2}$ at any **fixed** possible base and size. Sum over all possible bases and $m$, using Cauchy–Schwarz with (2). This overcounts hulls and gives expected cost at most $CV2^{-w/4}$ per history per strip.

If some component has size at least $l/16$, skip the entire repair on that strip for that pair. Its cost is at most $6\beta V$ per history in the comparison of the two log weights, charging at most $2\beta$ per bottom edge per copy. By (2) and a union over $V$ sites the expected cost is bounded by $C\beta V e^{-c l}2^{-w/2}$ after decreasing $c$. For $l<8L$ also skip the repair, using the expected number of defective edges $O(V2^{-w})$ and increasing the absolute constant. These choices depend only on the union flags, preserving the change of variables.

## 4. Entropy comparison

In §4 of the exchange note take the trial measure $e^{-(G_g-G_n)}Q_0$ on each edge. Instead of deleting faces, use the expected positive log cost just proved for the change of variables. Away from the defects and repaired regions only sums across the participating histories need be conserved. The same comparison gives conditional divergence per edge at most $G_g-G_n+V(E_{w_B}+E_{w_C})$. Project onto the two raw endpoints per history. The entropy lower by permutation gives the first line of (1) because the repairs have not moved either endpoint.

Apply the same chain and affinity estimates as in the exchange note to obtain the second line. There is no corresponding free middle gap between the two displayed arcs in the column example. There the kept sides meet on an endpoint being tested, and independently rotating that endpoint for the two arcs is not a valid change of variables.
