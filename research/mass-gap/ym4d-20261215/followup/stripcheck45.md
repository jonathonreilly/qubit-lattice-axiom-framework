# AH45. Averaging the starting heights of the winding paths

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, stripcheck45. Same-family adversarial reading and extension of [WS45](thcheck45.md) and [TH45](theta45.md). Use their supplied pure isotropic Wilson SU(2) dynamics, probability Haar and half trace. Keep the coupling fixed across changes of periods. Take stationary time first at each spatial box and normalize by its ordinary Perron value. No independent or formal standing.

## 1. Two consequences

Use $L=\log(2\beta)$. At the crossing in WS45 (1), for every fixed $0<\epsilon<1$ there exists $c_*(\epsilon,q_{\rm low})>0$ such that, for growing multiples of eight $s\le n$,
$$
 s\le\beta^{2-\epsilon},\qquad s\le c_*m\beta
 \quad\Longrightarrow\quad
 H_0(s/4;s^3)-1\ge c(q_{\rm low})(1+s/m)^{-3/4}z^{s/(4m)}.       \tag{1}
$$
This uses [CS43 §§1,4](seed43.md), $q_m\ge q_{\rm low}>0$, $z^4(1-z)^2=16q_{\rm low}$ with $0<z\le2/3$, $m\to\infty$, $\liminf\beta_m/m>0$ and $\beta=\beta_m$. The ordinary neutral heat here is on the auxiliary cube.

Separately assume the all-positive collision [TH44 (1)](theta44.md), $8\mid s$, $\sqrt\beta\le s\le C_0\beta$, $\beta\to\infty$, $n$ even, $n/s\to\infty$. Put
$$
 Y=\min\{n/s,(\beta L^2)^{1/3}\},\qquad P=(n/s)^2Y/\log^2(2Y).
$$
For some $c>0$ and all sufficiently large parameters,
$$
 q(n,n,n,n)\le e^{-cP},\qquad
 0\le-\log(\lambda_{n,e}/\lambda_{n^3})\le s^{-1}e^{-cP}          \tag{2}
$$
for every ordinary electric character. The upper bound on an elementary twist ratio gives a lower bound on the vortex free energy. Above the crossover the coefficient per unit $(n/s)^2$ grows at least as $\beta^{1/3}/L^{4/3}$. The collision remains open.

## 2. Independent expansion indices for overlapping heights

Use the notation of WS45 §2 with $r\to\infty$, even $r\le x\le\beta^2$, even $4\le t\le\beta^2$, $0<\gamma<1/4$ fixed,
$$
 w=\lfloor\min(r/16,\beta^{1-\gamma})\rfloor,\quad K=x/w,
 \quad KL^4/\beta=o(1),\quad a=1+\lfloor\log_2 w\rfloor .
$$
For $D$ a positive integer and $\rho\to\infty$ we claim
$$
 \begin{gathered}
 D\le r/(2w),\quad aD\le\rho/128,\quad \rho\le rD,\qquad
                 \frac{\rho tK}{\beta rD}\le b_\gamma \\
 \Longrightarrow\quad
 q(x,t,r,r)\le C[H_0(t)-1+e^{-\rho/32}H_0(t/2)] .                 \tag{3}
 \end{gathered}
$$
Here $b_\gamma>0$ is sufficiently small and $C$ is absolute. The support cost in this implication saves a logarithm, while the count of signs increases.

Take the same winding blocks of lengths $l\in[w,2w]$, partitioning $x/2$ by using $\lfloor x/(2w)\rfloor$ blocks of minimum length $w$ and adding the remainder to the last. Reflect for the other half. In strip $0\le d<D$ place copies with base heights
$$
                      2dw+\lfloor iw/a\rfloor,\qquad 0\le i<a .
$$
These are distinct since $a\le w$. In [SP43 §3](spread43.md) the maximum height above the base is at most $\lfloor l/2\rfloor-1$ for $l\ge4$. There are no vertical links at block ends. Consequently all the copies stay inside their strip, and different blocks, strips or $z$ levels have disjoint link supports. Different $i$ in the **same** block, strip and level can share links.

For a single block choose $i$ uniformly and sample one SP43 path there. Let $p_e$ denote the resulting edge probabilities. Then
$$
                              \sum_e p_e^2\le C.                    \tag{4}
$$
Indeed at a dyadic scale $b$ on the first half, horizontal edges in columns $[b,2b)$ have conditional probabilities at most $1/b$ given $i$, by the two uniform heights and the independent switch. Vertical edges have this bound by the uniform switch column. All such edges lie within $2b$ levels above the chosen base, so for each edge at most $C(1+ab/w)$ choices of $i$ are possible by the floor formula. Hence $p_e\le C(1/(ab)+1/w)$ there. The expected number of edges on these columns is at most $3b$. The sum of squares costs $C(1/a+b/w)$, summable over all dyadic scales since there are at most $a$ and their lengths sum to at most $w$. The first horizontal edge costs $1/a$, reflection doubles these prices, and the central horizontal run costs $O(1)$ by its uniform height over the largest dyadic length at most $l/2$, comparable to $w$. The same estimate up to a factor $(2p)^2$ holds for inclusion in the union of $2p$ paths at the same random height, with $p$ the fixed polynomial normalization order of TH45 §2.

Write $f_{d,i,z}$ for the winding at each height and level and $F_{d,i}$ for its average over $z$. Each still has $\pi F_{d,i}^2\ge1/5$ by translation and WS45 §2. For arbitrary signs $\sigma_{d,i}$ apply the frozen exponential of TH45 §3 **once** per pair $(d,z)$ to
$$
 g_{d,z}=a^{-1}\sum_i \sigma_{d,i} f_{d,i,z},\qquad
 h=\rho/(rD)\le1,\qquad U=(rD)^{-1}\sum_{d,z}g_{d,z}.
$$
Each $g_{d,z}$ is a real gauge-invariant polynomial of modulus at most one on unit links. The derivative bound of [YS43 (2)](yshift43.md) holds for $g_{d,z}$ by the triangle inequality. For each derivative class choose one height uniformly **for the entire winding**, then take independent unions of $2p$ sampled paths on each block at that height. A fresh class gets a fresh set. Signs disappear from this upper bound.

Let $Z$ count the common links of two independently drawn sets. Its mean is at most $A=C_p K$ by (4). Conditional on the two heights, its mean $\mu$ is at most $C_p KL$ by Cauchy and SP43 (4) at fixed heights. Conditional on them the block contributions are independent and each is bounded by $C_p w$. With $B=C_p(KL+w)$ large enough, the convex secant on $[0,B]$ gives
$$
 \mathbb E(e^{Z/B}-1\mid i,i')\le e^{(e-1)\mu/B}-1\le C\mu/B,
 \qquad \mathbb E Z^k\le Ck! A B^{k-1}\quad(k\ge1).
$$
Here the last inequality averages over both heights before bounding the mean. Taking just the worst conditional mean would restore the logarithm. The larger $B$ costs only in higher orders.

For each pair of derivative partitions at order $k$, Hölder bounds the expected product of the $k$ assigned intersection counts by $\mathbb E Z^k$ even when a class is reused. With $J=\lceil C L\rceil$ and the ordered partition estimate of WS45 §2, each side costs at most $C_p^k h k(1+J)^{k-1}$. The ordered-coordinate form of [FK36 (3)](fock36.md) divides by $k!$ and there are four coordinates per link. Thus the nonempty relative pairing price per $(d,z)$ is at most
$$
 C_p h^2\frac A\beta\sum_{k\ge1}k^2
          \left(\frac{C_p(1+J)^2 B}{\beta}\right)^{k-1}
              \le C_p h^2 K/\beta .
$$
The ratio vanishes by the two margins on $K,w$. The empty Taylor price remains $O(\beta^{-12})$. Disjointness across $(d,z)$ permits the exact factorization, gauge projection and Gram norm argument of WS45 §2, giving
$$
 \|e^{-\rho U}R^j e^{\rho U}\|
 \le\exp[4jrD C_p(\beta^{-12}+h^2 K/\beta)]\qquad(j\le t).
$$
There is no product of Gram pairings over overlapping copies.

Take the WS45 §3 distance and mean modulus over **all** $aD$ entries $F_{d,i}$. The distance is the maximum signed increment of $U$ and the mean modulus still has stationary expectation at least $1/5$. Thus each marked kernel at lag $t/2$ or $t$ costs at most
$$
 2^{aD}\exp[-\rho/16+4trD C_p(\beta^{-12}+h^2K/\beta)]
 \le e^{-\rho/32}
$$
by (3) for small enough $b_\gamma$, since $trD\beta^{-12}=o(1)$. All entries negate under the closing flip. The two neutral sets, stationary covariance bound, positive projected trace at small starting modulus and split at the half period in WS45 §3 apply verbatim. This proves (3) without requiring equal signs or independent Wilson samples at the different heights.

## 3. Ranges and amplification

For (1) take $r=x=t=s$, $\gamma=\epsilon/4$, $D=\lfloor s/(2w)\rfloor$, so $K/D\le3$. Put $\rho=c'\min(s,\beta)$ with $0<c'\le\min(1,b_\gamma/4)$. We have $K=O(1+\beta^{1-3\epsilon/4})$, $aD/s=O(\log(2w)/w)=o(1)$ and $aD/\beta=o(1)$. Thus (3) applies. Choose $c_*=c'/(64|\log z|)$. For $s\le\beta$, $|\log z|s/m=o(s)$, and for $s\ge\beta$ it is at most $c'\beta/64$. In both cases $e^{-\rho/32}=o(z^{1+s/m}/(1+s/m)^3)$. When $\delta_s=H_0(s/4)-1\le1$, the other two heat factors in (3) satisfy $H_0(s)-1\le\delta_s^4$, $H_0(s/2)\le2$. Hence the maximum charged deficit is at most $16q(s,s,s,s)\le C'(\delta_s^4+e^{-\rho/32})$ by deletion and Fourier inversion. Inserting this in CS43 (6) proves (1), immediate also for $\delta_s>1$.

For (2) the range $n/s\le(\beta L)^{1/3}$ already follows from WS45 (2). Above it take $\gamma=1/8$ and
$$
 \rho=\lfloor\min(n/s,c''(\beta L^2)^{1/3})\rfloor,\quad
 X=s\rho,\quad r=s v_0,\quad D=\lfloor r/(2w)\rfloor,
$$
with $v_0$ the least dyadic integer at least $A_0\log(2\rho)$ as in WS45 §4. Here $\rho\asymp Y$, $\log(2\rho)\asymp L$, $r\ge\rho$ eventually, and $r\le X\le\beta^2$. At $x=t=X$, $K\le C\rho(1+\beta^{1/8})$, so $KL^4/\beta=o(1)$. Also $aD=O(L^2(1+\beta^{1/8}))=o(\rho)$, using $s\le C_0\beta$ and the lower end of this range. Since $K/D\le3X/r$, the last price in (3) is at most $3\rho^3/(\beta v_0^2)\le C(c'')^3$. Choose $c''$ small. This is where increasing the height count pays.

The rest of the proof uses the exact WS45 §4 iteration, whose window $[u,128s\rho^3 v^4]$ at $u=2^jr$, $v=u/s$, only requires $v_0\ge A_0\log(2\rho)$. In particular the neutral heat at $X$ and $X/2$ in (3) gives $Q_0\le e^{-c_0\rho}$ by the pressure bound there. The two transverse doublings and two incident quadruplings again give $Q_{j+1}\le C(Q_j^4+e^{-2\kappa\rho4^j})$, retaining the reserve $\log(2C)$ in $-\log Q_j$. For $4^jX\le n<4^{j+1}X$ the least even $T\ge s\rho(n/r)^2$ satisfies $T/s\le16\cdot16^j\rho^3/v_0^2+2/s$, inside the same window. The incident increases to $n,n$ or $T,n$ cost $O(\log(2\rho)+j)=o(\rho4^j)$ in the exponent. The final two transverse powers recover the factor $(n/(2^jr))^2$, yielding exponent at least $c\rho(n/r)^2\ge c_1P$. Removing the charged tails at the longer $T$ costs at most $e^{-2\kappa T/s}$ in each character as in WS45. This gives (2).

## 4. Controls and scope

[Exact diagnostics](stripcheck45.py) enumerate small path averages and test conditional intersections. Reusing a height on both sides loses the gain in (4). In each annulus of $b$ horizontal columns at fixed base, each column has total edge weight one on at most $2b$ levels. Thus the squared weights sum to at least $1/2$ per annulus by Cauchy, a logarithmic lower bound. Resampling heights separately per block would incorrectly remove a common source of fluctuations. The auxiliary indices enter each derivative estimate on a single field. On independent copies the exponential costs multiply, so the negative logarithms add. Repeating a single draw supplies no replica gain. The hidden neutral bit and massless oscillator controls of WS45 §5 remain applicable.

I found no failing step in WS45 given its named inputs. Read SP43 §3, FW43 §§4–6, FK36 §1 and YS43 §§2–3 at 4af35afce372449fa52060b378418772b84f62a6 and the local proofs cited above. Alongside the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md), default-branch code searches for “winding” with “tilt” and “strip”, and open PR searches for “winding” with “strip”, returned no matches. A literature search on SU(2) twist free energy and path averaging returned Philippe de Forcrand and Lorenz von Smekal, [p. 1](https://arxiv.org/pdf/hep-lat/0107018), on coclosed twists and electric fluxes. No phase evidence or measurement enters. Limited search, no priority claim.

At a proposed physical seed in the stated range, an opposing marginal bound $-\log q(n,n,n,n)=o(P)$ along one sequence would exclude the small collision there. This remains open, as do the ordinary heat upper bound at the stationary crossing and the matching and vacuum questions.
