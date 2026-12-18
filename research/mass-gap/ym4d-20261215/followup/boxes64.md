# BX64. Summing the positions before taking the spatial limit

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/edebaa87f8d1ccec1183dba5f186468c67df886a). Working argument on [OA64 §§1–4](outside64.md), no independent verification. No framework or empirical input.

In the actual signed pressure sum one can remove **all** supports whose temporal faces fit inside some fixed-size box for a strict majority run, wherever that run starts. The same holds for sufficiently high occupancy in arbitrary time positions. There is no restriction on spatial faces. This result sums over both time and space with only one volume factor. It also permits interactions between the branches inside a box.

## 1. The family

Use the pure four-dimensional isotropic SU(2) Wilson torus, even spatial side $s$ and even time period $B$, $\beta>0$, probability Haar. Use $d(A)$, $D(F)$ of OA64 (1) for subsets of the ordinary plaquettes. $F$ below is the full set. Fix an integer $R\ge1$ with $s\ge8(R+1)$. Let $P$ run over the $s^3$ translates of the spatial vertex cube $[0,R]^3$, with all its internal spatial edges. A crossing time $t$ qualifies for $P$ on $A$ when **every** temporal face of $A$ between rows $t,t+1$ is erected on an edge of $P$. Write $X_{P,t}$ for this indicator. Count a vacant crossing as qualifying. Its contribution to the final sum is zero.

Take $m=B/2+1$. For each $P$ mark either of these events, or their union.

* At least $m$ consecutive times qualify, allowing wrap.
* At least $B-\lfloor\epsilon_R B\rfloor$ times qualify, in any positions.

Let $\mathcal U$ be the union over $P$, with the same choice of marking convention. For some positive constants $\epsilon_R,c_R$ independent of $\beta,B,s$, at sufficiently large $B$,
$$
 \boxed{\qquad
  s^{-3}\left|\sum_{A\in\mathcal U}d(A)\right|\le e^{-c_R B}.
 \qquad}                                                           \tag{1}
$$
One may take $\epsilon_R$ and $c_R$ at least $\exp[-C (R+1)^{10}\log(2+R)]$ for an absolute $C$. Even if $R=R(B)$ with $(R+1)^{10}\log(2+R)=o(\log B)$ the right hand side can be taken as $\exp[-B^{1-o(1)}]$. The choices below are simultaneous over all positive couplings.

## 2. Cost of one product of restrictions

A monomial in the $X_{P,t}$ requires the indicated temporal faces to be subsets of the intersection of the boxes specified at each such time. Summing $d(A)$ against this product gives **one** defect $D$ on the maximum allowed set by inversion. Every nonempty intersection is an axis-parallel box, possibly degenerate, since all side lengths are less than a quarter period. For example lift the intersection inside one prescribed cube, where every other intersecting interval has just one possible lift in each coordinate. An empty intersection or a forest at a specified time gives zero.

In a nonempty box use the coordinate tree from its lowest corner, following axes 1, 2, 3 in order. It has depth at most $3R$. For each chord compare the tree path followed by the chord with the tree path to its endpoint, taking the chord in positive orientation. Moving that one step to its ordered position costs at most $2R$ elementary interchanges, each a square in the box. Thus the fundamental cycles have fillings as in OA64. There are at most $3(R+1)^3$ edges at every crossing.

Here are quantitative constants in the two-level argument of OA64. Put $L=R+1$. Failure at level $u$ costs at most $C L^4 e^{-u/2}$ per isolated slab. In OA64 (3) the forest path between vertices has length at most $6R$ rather than the full number of edges. Each chord on a good row has angle bounded by $C L\sqrt{u/\beta}$, and at most $6R$ forest increments of size $(1+\beta)^{-1/2}$ occur on a connecting path. Consequently one can take
$$
                    m_{\rm cut}(u)=\exp[-C L^5(1+u)] .
$$
The constant absorbs the cost $c^{3L^3}$ for the forest. Take $u_0=C_0\log(2L)$ to ensure failure probability at most $1/4$. In the numerator tail estimate in OA64 §4 take $u=C_1 L^5\log(2L)$ with $C_1$ sufficiently large, paying for the denominator at $u_0$. This gives, for every monomial specifying at least $m$ distinct times, an absolute defect bound
$$
      8 e^{-\gamma B},\qquad
      \gamma=\exp[-C_2 L^{10}\log(2L)],\quad \gamma B\ge10 .        \tag{2}
$$
Indeed the bad-pair bound is $e^{-k}$ and the good-pair product is at most $\exp[-k m_{\rm cut}(u)^2/2]$ with $k>B/2$. Enlarge $C_2$ for the factor from $k/B$ and conversion of (4) to a logarithm. The threshold is independent of $s,\beta$.

## 3. Unions and subtractions

For one box write $x_t=X_{P,t}$. The long-run indicator is exactly
$$
       \prod_t x_t+\sum_{t\bmod B}(1-x_{t-1})\prod_{j=0}^{m-1}x_{t+j}.     \tag{3}
$$
Unless all times qualify, there is at most one maximal qualifying run this long. The predecessor in (3) counts only its start. For the second event put $h=\lfloor\epsilon_R B\rfloor$ and use the exact disjoint expansion
$$
       \sum_{|J|\le h}\prod_{t\notin J}x_t\prod_{j\in J}(1-x_j) .          \tag{4}
$$
Its coefficient absolute sum after expansion is at most
$\sum_{j\le h}\binom Bj 2^j\le\exp[B(H_2(\epsilon_R)+\epsilon_R\log2)]$,
where $H_2$ is binary entropy in nats. Use Bernoulli weights of parameter $\epsilon_R<1/2$ on the lower tail to see this. Both expansions require more than half the crossings in every monomial. For their union add and subtract their product. Thus the coefficient sum for any one box event is at most
$$
        (4B+4)\exp[B(H_2(\epsilon_R)+\epsilon_R\log2)] .                 \tag{5}
$$

For the union over boxes first use inclusion-exclusion on the **events**. For nonzero $d(A)$ there must be a temporal cycle at every crossing, since a forest anywhere forces $D(J)=0$ for every $J\subseteq A$. Two qualifying boxes share a qualifying time by strict majority. Hence they must share an edge. So a simultaneous event on a contributing support has every box intersecting any chosen anchor box. Discard other intersections of events before expanding (3)–(4). There are at most $M=(2R+1)^3$ candidate boxes including the anchor. There are at most $s^3 2^M$ collections to keep, an overcount allowed in the estimate. This is where summing unrestricted independent locations would lose the spatial limit.

Now expand each product of the retained events. All monomials obey (2). After dividing by $s^3$ the absolute bound is
$$
       8\,2^M (4B+4)^M
       \exp[-\gamma B+MB(H_2(\epsilon_R)+\epsilon_R\log2)] .
$$
Choose $\epsilon_R$ so $M(H_2(\epsilon_R)+\epsilon_R\log2)\le\gamma/4$. A sufficiently large absolute constant in $\epsilon_R=\exp[-C_3 L^{10}\log(2L)]$ works. For $M\log(8B+8)+\log 8\le\gamma B/4$ this proves (1) with $c_R=\gamma/2$, including the asserted growing range.

## 4. What remains

At fixed coupling in the spatial-limit-first test of [FR62 (5)–(7)](force62.md), (1) allows the full sum to be replaced up to this exponential error by the **signed** sum over $A\notin\mathcal U$. For fixed $R$ the removed part already has a rate bounded below in lattice units independently of the coupling. A bound on the complement at a matched rate is still required. The growing-box version yields superpolynomial decay, which by itself is weaker than the exponential target. This argument never assumes that the rest of the torus is a product across space.

For a strict minority threshold there may be two disjoint long runs in disjoint spatial boxes. The anchor count and (3) then both fail. Even the zero pattern of all temporal faces must be treated by the forest test before counting boxes. Supports moving over space throughout the entire period or occupying a macroscopic slice every time remain possible. Taking the absolute value of each $d(A)$ before (3)–(4) would discard the cancellation that gives (2).

[Exact checks](boxes64.py) and [output](BOXES64.txt) exercise both event polynomials and their union, the spatial anchor restriction and the minority failure. No empirical assumption or independent review.
