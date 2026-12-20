# MB103i. Summing moving spatial restrictions in the signed Wilson pressure

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [BC103i](blocks103i.md) ddf32f03b, [BX64](boxes64.md), [OA64](outside64.md) and [IP103i](interface103i.md). Independent verification open. No framework premises.

Use the even ordinary Wilson torus and $d(A),D$ of BC103i. All events here test just the temporal faces of the subset $A$ in one period. The summands include the spatial subtractions in full. Put $L=R+1$, $J=\log(2L)$ and $\gamma=e^{-C L^5J^2}$ as in BC103i. The spatial cube of origin $p$ has vertices $p+[0,R]^3$ taken modulo the spatial side $s$.

## 1. A moving event

Fix **any** ordered list of $k$ distinct times, for example all times in period order, and a nonnegative integer motion budget $m$. Take $s\ge8(L+m)$. At each listed time require that all endpoints of the supporting spatial edges of the temporal faces fit a cube. Ignore supports with an empty or forest crossing anywhere, whose $d(A)$ is zero by OA64. If they fit, the first set of endpoints has a unique coordinatewise lower corner in a short lift, reduced modulo $s$. Require the first cube to have this origin. For the later cubes allow **any** choice such that the sum of the coordinatewise circular distances of consecutive origins is at most $m$. There is no charge for returning to the start. Call this event $\mathcal T$. Any covering sequence with unrestricted initial origin and total motion at most $m-3R$ is included, by changing only its first cube.

An absolute bound over all such paths with **one spatial volume factor** is
$$
 \boxed{\quad
  \frac1{s^3}\left|\sum_{A\in\mathcal T}d(A)\right|
   \le 64\,4^m\binom{3(k-1)+m}{m} e^{-\gamma k}
       \qquad (\gamma k\ge10). \quad}                              \tag{1}
$$
Here the absolute value is taken after the signed sum. In fact the right hand side also covers the sum of the absolute values of the groups indexed by canonical paths below. The choice of the time list is fixed in (1). There is no union over all subsets of times in this statement.

For the whole period take $m=\lfloor\delta_R B\rfloor$, $\delta_R=e^{-C' L^5J^2}$ with $C'$ sufficiently large. Let $\mathcal U$ be either stationary event of BX64 or their union, using the same $R$ and exceptional fraction $\epsilon_R=\delta_R$. For all sufficiently large $B$ at fixed $R$, and also along
$$
                    L^5\log^2(2L)=o(\log B),
$$
the estimate gives, simultaneously in $\beta>0$ and even $s\ge8(L+m)$,
$$
  \boxed{\quad s^{-3}\left|\sum_{A\in\mathcal U\cup\mathcal T}d(A)\right|
                       \le e^{-\gamma B/3} .\quad}                 \tag{2}
$$
In particular this removes a portion of the named **complement** of the stationary family, with its original signs. For example one may translate a single unit square slowly through more than $4L$ distinct successive positions with near-equal dwell times and no return required. The vertices fit an $R$ cube at every time for $R\ge1$. No stationary cube meets the majority condition for the entire run in this straight example. Such supports need not individually have nonzero signed weight. At fixed $R$ the allowed displacement even grows linearly with $B$.

## 2. A disjoint choice of movement

At the first time, containment in the named cube and hitting its three lower coordinate faces is precisely the required first origin. For the rest, lift each coordinate relative to that origin. Every feasible path of budget $m$ stays in the interval $[-m,m]$ there, and every covered endpoint is in $[-m,m+R]$. The side assumption makes each such lift unique. Reject an endpoint with no such lift. At one step the allowed origins on each line form an interval $[b-R,a]$ where $a,b$ are the smallest and largest lifted endpoint coordinates. Project the preceding chosen origin onto this interval, separately in the three coordinates. If the interval is empty reject.

The projected path minimizes total motion for the specified first origin. For a competing path $p_i$ and projected path $q_i$ the projection lies between $q_{i-1}$ and $p_i$ in each coordinate. Consequently
$$
       |q_i-q_{i-1}|_1+|q_i-p_i|_1
       \le |q_{i-1}-p_{i-1}|_1+|p_i-p_{i-1}|_1 .
$$
Sum this in the lift. In particular a feasible path ensures the projected path stays within budget. This rule does not require the same set of extremal edges at different times.

Now enumerate the first origin and all integer increment lists of total absolute sum at most $m$. For a fixed list the exact event for the projected path is a product of tests. Require containment at every step. At the first require the three lower faces hit. At a positive increment on one axis require a hit on the **upper** coordinate face in the new cube, and at a negative increment require a hit on the lower one. Zero increments require no hit. Indeed a positive projection must land on the lower end $b-R$ of the allowed interval, and conversely such a hit and containment force the positive projection. This proves the disjoint enumeration on contributing supports. No lift condition is needed in a monomial since every named cube is within budget.

Expansion of a hit is containment minus containment after shaving off that face. For several hits use inclusion-exclusion inside the containment, with simultaneous shavings for the negative terms. Each resulting monomial prescribes one possibly degenerate box per listed time. Inversion gives precisely the defect on that maximum mask, so BC103i applies. There are at most $2^{3+m}$ terms per path. The nonnegative absolute increments have at most $\binom{3(k-1)+m}{m}$ lists by stars and bars with slack. Assigning signs costs at most $2^m$. This proves (1).

## 3. Combining with the stationary removal

For $\mathcal U$ repeat BX64 §3. For one cube the absolute coefficient sum of the event polynomial is at most
$$
          P=(4B+4)e^{B[H_2(\delta_R)+\delta_R\log2]}
$$
where $H_2$ is binary entropy in nats. Every monomial fixes more than half the times. For nonzero $d(A)$ any two cubes satisfying the event have a common qualifying time and must intersect. Thus there are at most $s^3 2^M$ stationary collections to retain before expansion, with $M=(2R+1)^3$. Intersecting boxes at a time gives one box or an empty graph, since the side lengths are short on the torus. BC103i gives the bound $8\,2^M P^M e^{-\gamma B/2}$ after division by $s^3$.

For the intersection with one projected path the first stationary cube in a collection must meet at least one of its $B$ named cubes. Hence at most $BM$ anchor positions and $BM\,2^M$ collections suffice **per path**. This pruning is on the event intersection before using any signed expansions. The moving monomials continue to restrict every time after the further intersections, so the intersection bound is the right side of (1) times $BM\,2^M P^M$. This avoids a second factor of $s^3$.

Use $\binom{3B+m}{m}\le[e(3B+m)/m]^m$ for $m>0$. Increasing $C'$ gives
$$
 \delta_R\log(4e(3+\delta_R)/\delta_R)
       +M[H_2(\delta_R)+\delta_R\log2]\le\gamma/20 .
$$
The remaining log factors $O(M\log(2B)+\log M)$ are $o(\gamma B)$ in both ranges. Add the two events and subtract their intersection. This proves (2). It also bounds the moving portion outside $\mathcal U$ by the same eventual right hand side.

## 4. Size and sign of the remaining sum

Let $C_{s,B}=s^{-3}\sum_{A\notin\mathcal U\cup\mathcal T}d(A)$. On the full torus the complete sum is $2\log Z_B-\log Z_{2B}$ by inversion. Thus for each fixed set of parameters as in (2),
$$
 \limsup_{s\to\infty,\ s\ \rm even}
  \left|C_{s,B}-6 I\log\coth(B\omega/2)\right|
   \le C(B\beta^{-6/11}\log^2(2\beta)+\beta^{-5/11}\log(2\beta))
                                      +e^{-\gamma B/3}             \tag{3}
$$
at large coupling by IP103i (1). Here $I,\omega$ are the normalized momentum integral and lattice energy of [LA103i](layers103i.md). No separate spatial limit of a support sum is needed. In the joint window
$$
 \beta,B\to\infty,\qquad B=o(\beta^{3/22}\log^{-1/2}(2\beta)),\qquad
 L^5\log^2(2L)=o(\log B),
$$
both successive upper and lower spatial limits of $B^3 C_{s,B}$ tend to $\pi^2/8$. Thus even after the moving subtraction the remainder is positive at leading order on that window.

At a fixed coupling, a fast-moving or spatially extended support may fail both tests at every large period. An attempt to allow uncharged repeated resets of the origin in (1) would introduce a new spatial volume factor per reset. Even the uniform radius estimate above does not give the required late upper on (3). A matched calibration and continuum construction are separate.
