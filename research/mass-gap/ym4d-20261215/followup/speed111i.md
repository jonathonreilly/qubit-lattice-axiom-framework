# VS111i. A signed subtraction at one spatial step per time step

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [ST111i](strings111i.md) at a796ca3da, [BX64 §3](boxes64.md) and [MB103i §2](motion103i.md). No independent review or framework input.

Consider $d(A)$ of ST111i with all spatial subtractions included. In the signed sum we can now remove a family containing **every** support whose temporal edges fit in a cube moving by at most one nearest-neighbour step per time, allowing the direction and the internal edge subset to change at every step. We sum the precise larger event below. A signed estimate on a set gives no general estimate on its subsets.

## 1. Events and estimates

Take $R\ge1$, $p=R+1$, $T=16p$, $H=20p$, $L=2H+1$, $N=\lceil B/T\rceil$. Use the ordinary even Wilson torus of ST111i, $s\ge4\lceil(\beta\log(2\beta))^{1/5}\rceil$, and absolute constants sufficiently large in
$$
                \log\beta\ge C L^3,\qquad
                B\ge C L^4\log^2(2L).                            \tag{1}
$$
Thus $s\ge8L$. A cube of width $a$ has $a+1$ vertices on each axis. At a time crossing the tested set consists of the endpoints of all spatial edges supporting the temporal plaquettes in $A$. Ignore supports with a forest or vacant crossing anywhere since $d(A)=0$ by OA64. The following tests concern only the temporal faces.

* $\mathcal F$. Split times $0,\ldots,B-1$ into successive blocks of $T$ crossings, shortening the last as necessary. The union of the tested sets in the first block must fit in a cube of width $2H$. Use the unique coordinatewise minimum as its origin in a short lift, reduced modulo $s$. At each new block, in each coordinate keep the previous interval if it covers the new set. Otherwise translate it by $+H$ or $-H$ to cover that set. Reject if impossible. These two shifted intervals intersect only inside the old interval, so the rule is unique. Allow at most $N+4$ nonzero coordinate moves in total. No closing move is required.
* $\mathcal U$. Use the stationary width $R$ tests of BX64, either one or their union. A fixed translated cube covers a strict majority consecutive run, or all but at most $\lfloor\epsilon B\rfloor$ instants, for $\epsilon\le c_1/(p^4\log^2(2p))$.
* Optionally $\mathcal T$. Use the moving test of MB103i with width $R$, all times in order, prescribed first origin at the first minimum, motion budget $m\le c_1 B/(p\log(2p))$ and $s\ge8(p+m)$. This also allows large jumps. This last side condition applies only when using this event.

For an absolute sufficiently small $c_1>0$ and some absolute $c>0$, for **any nonempty union** $\mathcal E$ of these tests,
$$
 \boxed{\quad
   s^{-3}\left|\sum_{A\in\mathcal E}d(A)\right|\le e^{-c B/p}.
 \quad}                                                         \tag{2}
$$
This also holds for the part of $\mathcal F$ outside the other selected tests, and for $(\mathcal F\cup\mathcal T)\setminus\mathcal U$, with the same conventions. Thus the estimate applies inside the named stationary complement. The restriction on $B$ is a lower threshold only.

## 2. What the block test covers

Suppose the tested sets fit in width $R$ cubes whose origins $v_t$ have integer lifts such that
$$
 \sum_{t=1}^{B-1}|v_t-v_{t-1}|_1\le19pN,\qquad
 |v_j-v_i|_\infty\le19p\quad (0\le j-i\le T).                    \tag{3}
$$
These conditions include unit-speed paths, even with spatial winding. Each block then has coordinate ranges at most $19p+R\le H$. For each time in a subsequent block compare its endpoints to any endpoint $T$ times earlier. The coordinate differences have magnitude at most $H$. With old interval $[q,q+2H]$ the new range lies in $[q-H,q+3H]$ and has length at most $H$. Hence one of the three choices works. The argument uses the lifts of the covering path. Reducing the deterministic choices modulo $s$ gives exactly the same choices since $s\ge8L$.

For each coordinate start a centre at $b=q+H-R/2$ in block zero. At each move choose a time within that new block witnessing failure on the side of motion. For instance at a positive move an endpoint exceeds $q+2H$, so the corresponding coordinate $v$ of its covering origin exceeds $q+2H-R$. The new centre $b'=b+H$ overshoots $v$ by at most $R/2$ if it overshoots at all. At a negative move use an endpoint below $q$ in the same way. Consequently
$$
             H-R+|b'-v|\le |b-v|.
$$
Sum in chronological order per coordinate using triangle inequality between witnesses. The initial distance to the time-zero covering origin is at most $H+R/2$ in each coordinate. Thus the total count of moves is at most
$$
       [19pN+3(H+R/2)]/(H-R)\le N+4 .
$$
This proves inclusion in $\mathcal F$. Charging a whole $H$ of path length between two consecutive hits separately could fail at a near-boundary hit. The centre discrepancy pays for the possible overshoots.

For example let a square in the $2,3$ plane advance by one unit on axis 1 at every crossing, with $s>8(B+L)$. Every stationary cube sees at most $R+1$ consecutive positions, and a width $R$ covering path needs motion at least $B-1-R$. This gives a family outside both narrower tests. One may also vary the interior support arbitrarily within width $R$ at each step. No nonzero value for any individual $d(A)$ is asserted.

## 3. The constant that pays for movement

For connected graphs in translates of a cube of $L$ vertices per side,
$$
 \sigma_G\le [2\sqrt2\sin(\pi/(2L))]^{-1},\qquad
 \rho_G\ge 4\operatorname{arsinh}(\sqrt2\sin(\pi/(2L)))=:\rho_* .
                                                                    \tag{4}
$$
Here $\rho_G$ and $\sigma_G$ are as in ST111i and CT111i. To verify (4), take the additive curl complex of the **open** cube. In one dimension the forward difference on a path of $L$ vertices has squared singular values $\alpha_j=4\sin^2(\pi j/(2L))$, $1\le j<L$, with an additional constant vertex mode of value zero. This follows by differencing the cosine vectors $\cos(\pi j(i+1/2)/L)$, $0\le i<L$, into the edge sines. Normalize each to unit norm. On the tensor products with indices $j_1,j_2,j_3$, a direction can carry an edge factor only when its index is nonzero. Gradient sends a scalar to the vector of $\sqrt{\alpha_{j_a}}$ in those directions, and curl on edge vectors is exterior multiplication by that vector. Thus off gradients there must be at least two active directions, with curl norm at least $\sqrt{2\alpha_1}$ times the edge norm. Restrict a periodic potential $d^+ z$ to the cube and remove its gradients. Its cube curl has norm at most $|z|$ by restriction of $dd^+z$. Now use the projected restriction inequality of CT111i §2 and the definition of $\rho_G$.

For $L=40p+1\ge81$ this gives
$$
                       T\rho_*\ge 3.49 > \log 27 .                \tag{5}
$$
Indeed $\sin x\ge x-x^3/6$ and $\operatorname{arsinh} x\ge x-x^3/6$ here, giving $\rho_*\ge8.87/L$, and $T/L\ge32/81$. The factor two from retaining the invariant sector in ST111i is essential for this count.

For the exact event of a prescribed path require containment throughout each block. At the first block require a hit on each lower face. At a positive move require some endpoint in the new interval strictly above the old one, at a negative move strictly below. This is necessary and sufficient by the deterministic covering rule. Expand each hit by subtracting containment with that part of the interval removed **throughout the block**. Multiple shavings intersect as boxes. This costs a factor two per tested coordinate, irrespective of the time of the witness. Each monomial prescribes a single box restriction at each crossing. By inversion its signed sum is one $D$ of ST111i or zero for an empty intersection or forest.

With $s^3$ choices of first origin, the total absolute coefficient count divided by $s^3$ is at most
$$
 8 \sum_{j\le N+4}\binom{3(N-1)}{j}4^j
 \le 8\,8^{N+4}(1+4/8)^{3(N-1)}
 \le C 27^N.                                                     \tag{6}
$$
The factor four includes direction signs and the hit expansion. The interval rule is used before expansion, so this counts each contributing support once before the signed subtractions. The exponent $\log 27$ is per **block**. Applying (1) of ST111i with $k=B$, $h=0$, $n=3L^2(L-1)$ and (5) pays for (6). In detail the remaining log costs $O(B\eta_\beta+n+\log(2B)+1)$ can be made smaller than any fixed positive multiple of $B/T$ by increasing the constants in (1).

## 4. Overlaps and the stationary terms

We give the costs explicitly because ignoring an overlap could introduce another spatial volume. For $\mathcal T$, MB103i §2 gives, after division by $s^3$, at most $8\,4^m\binom{3(B-1)+m}{m}$ monomials for integer $m\ge0$. These again restrict every step. Its log cost beyond a constant is at most $m\log(4e(3B+m)/m)$ for $m>0$, arbitrarily small compared with $B/T$ by reducing $c_1$. For the intersection with $\mathcal F$, once its block path is fixed, a first small cube must meet the first large one to have a contributing support, so at most $C L^3$ choices replace the second $s^3$. Prune before taking differences. All restrictions still intersect as rectangles, possibly empty, since every side is short on the torus.

For $\mathcal U$ use BX64 (3)–(5). In the inclusion-exclusion over stationary events each simultaneous collection on a contributing support intersects pairwise because each box qualifies more than half the time. Thus after choosing an anchor there are at most $2^b$ collections, $b=(2R+1)^3$. Each costs at most
$$
                 (4B+4)^b \exp\{bB[H_2(\epsilon)+\epsilon\log2]\}
$$
in absolute coefficients, $H_2$ binary entropy in nats. With a moving path already fixed the anchor must meet one of its named boxes at some crossing, at most $C B L^3$ choices. Without such a path the anchor costs $s^3$. As $H_2(x)\le x\log(e/x)$, the sum of all extra log costs is bounded by
$$
 C p^3\log(2B)+C p^3 B\epsilon\log(2e/\epsilon)
      +C m\log(4e(3B+m)/m),                                    \tag{7}
$$
with zero terms understood by continuity. This is at most any prescribed positive fraction of $B/T$ under (1) by first choosing $c_1$ small and the threshold constants sufficiently large. For all intersections containing a moving test, (5) therefore still pays for every coefficient.

For the stationary event alone, if a monomial contains a high-occupancy term, at most $\epsilon B$ times are unrestricted. Otherwise the prescribed times form one connected arc or the circle, since the strict-majority arcs all intersect and predecessor terms extend their arcs. Thus $k>B/2$ and $h\le1+\epsilon B$. Use the following refinement of the error in ST111i (1) for many gaps. Its proof after (8) can replace $(h+1)\log(2k)$ by
$$
             C(h+1)\log(1+k/(h+1)).
$$
Indeed the string logs sum to at most $q\log(1+k/q)$ by concavity with at most $q$ strings. The function of $q$ is increasing and subadditive, so $q\le 2h+2+k/M$ gives the stated replacement plus $O((k/M)\log(1+M))$ already in the error. In particular the new term costs at most $C\log(2B)+C B\epsilon\log(2e/\epsilon)$. The end costs are at most $C(1+\epsilon B)p^3\log^2(2p)$ by BC103i. All of these are arbitrarily small relative to $B/T$ under the same choices. Here $k\rho_*>B\rho_*/2$ and there is no cost (6). This proves (2) by the finite union and difference identities.

## 5. The remaining density

Take $s$ to infinity first. Use the complete pressure estimate [IP103i (1)](interface103i.md) and its leading limit as in [MB103i §4](motion103i.md). For $B,\beta\to\infty$ satisfying (1) and $B=o(\beta^{3/22}\log^{-1/2}(2\beta))$, both successive upper and lower spatial limits of
$$
                 B^3 s^{-3}\sum_{A\notin\mathcal E}d(A)
$$
tend to $\pi^2/8$. Indeed $B^3 e^{-c B/p}\to0$. This retains a concrete obstruction. Even removing the moving family at lattice speed one leaves the leading density in this window. The larger periods at each fixed coupling, including unrestricted spatially extended crossings, still require a bound. No identification of a nontrivial matched theory or its vacuum follows.
