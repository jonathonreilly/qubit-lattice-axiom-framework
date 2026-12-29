# NS258. Nine-link updates bound the ordinary Wilson heat

29 December 2026 UTC. Working proof on [PE56 (6)](period56.md), with [exact checks](star258.py). Fixed bare coupling. Independent review and matching remain open.

## 1. Result and normalization

Use four-dimensional pure isotropic SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per plaquette. Let $T_s$ be the ordinary gauge-projected transfer with integrated time links and both spatial half actions, on a periodic cube of even side $s$. Write $R_s=T_s/\|T_s\|$. Put
$$
 p=\beta/4,\quad h=\frac1{4(1-p^2)},\quad H=\frac1{4(1-4p^2)},
 \quad c=\frac{5p^2}{1-p^2},\qquad C=\frac{5p^2}{1-4p^2},
$$
$$
 K=\frac{[1+4p+4(1+p)c]H}{1-4cC},\qquad
 J=(1+p)h+cK,\qquad
 \alpha=\frac{\beta}{9}(4K+80J).
$$
For $0<\beta\le9/25$ one has $\alpha<.996$ by monotonicity and rational substitution. For every even $M\ge48$ and every even $s\ge M$,
$$
 \boxed{ \quad 0\le\log\operatorname{Tr}R_s^M
       \le 48\beta\,M s^3 M^4\,\alpha^{\lfloor (M/2-8)/3\rfloor} .\quad}       \tag{1}
$$
Choose $M=s$. Then
$$
 \limsup_{s\to\infty,\ s\ {\rm even}}\|R_s|_{\Omega_s^\perp}\|
       \le \alpha^{1/6}.                                                   \tag{2}
$$
Indeed each nonvacuum ratio to the power $M$ is at most $\exp(\mathrm{RHS}(1))-1$. No overlap, charge or state count restriction enters. Use the endpoint on the right for a uniform estimate. Taking $s=2M$ gives the ordinary [DP256](drift256.md) seed at all sufficiently large even $M$ in this interval. Its enlargement proof would also cover odd larger sides with a different constant. Equations (1)–(2) do not use enlargement.

## 2. One center and four pairs of leaves

Use quaternion chord distances and their sum on products. The one-spin law with density proportional to $e^{b\cdot x}$ moves in Wasserstein distance of order one by at most $|\Delta b|/4$ by [PE56 (6)](period56.md), integrating along the field segment and using Kantorovich duality. The same input is the sharp quarter in [the lattice paper, Appendix I](https://hexagonmath.org/pdf/2610.00341v5#page=135).

Consider the density on nine spins
$$
  \exp\left\{b_0\cdot x+\sum_{i=1}^4
  [b_i\cdot y_i+a_i\cdot z_i+\beta\operatorname{Re}(x y_i z_i)]\right\},       \tag{3}
$$
up to normalization. Suppose $|a_i|,|b_i|\le5\beta$. The full law moves by at most $K|\Delta b_0|$ for a center change, $J|\Delta b_i|$ or $J|\Delta a_i|$ for a leaf change, with endpoints in the bounds.

First consider a spin $u$ coupled by $\beta u\cdot v_i$ to $k$ separate spins $v_i$, with arbitrary fields. Couple two such laws optimally for the sum distance. For field differences of norms $\delta,\delta_i$, expected distances $d,d_i$ satisfy
$$
  d\le\delta/4+p\sum d_i,\qquad d_i\le\delta_i/4+p d.
$$
Replacing just the indicated coordinate pair by an optimal conditional coupling preserves the marginals and cannot reduce the total expected distance. Thus
$d\le(\delta+p\sum\delta_i)/[4(1-kp^2)]$ when $kp^2<1$. All laws here are on compact metrizable spaces with continuous conditionals. For measurable near-optimal couplings one can partition into cells of diameter at most $\epsilon$, solve the discrete transportation problems with deterministic choice among the finitely many bases, then fill cells with the respective conditional laws. Costs converge by uniform continuity.

Integrate out the four $z_i$ and optimally couple the **joint** marginal on $x,y_1,\ldots,y_4$. Write $D,d_i$ for its expected distances. Keep the $a_i$ fixed and set $\delta_0=|\Delta b_0|,\delta_i=|\Delta b_i|$. Then
$$
             D\le H\delta_0+C\sum d_i,\qquad
             d_i\le h\delta_i+cD .                                         \tag{4}
$$
Indeed for the conditional center law given the $y_i$, restore auxiliaries $v_i=\overline{y_i z_i}$. Then $\operatorname{Re}(x y_i z_i)=x\cdot v_i$, and the field on $v_i$ changes by at most $5\beta|y_i-y'_i|$ by multiplicativity of quaternion norm. Use the preceding bound with $k=4$ and keep just the marginal on $x$. For the conditional $y_i$ given $x$ and the other retained leaves use $v=\overline{z_i x}$ and $k=1$. Conditional replacement gives (4). Discard those auxiliary couplings.

Restore the actual $z_i$ using their one-link conditionals. This adds at most $p\sum_i(D+d_i)$. Thus the cost is at most
$$
 (1+4p)D+(1+p)\sum_i d_i\le K\delta_0+J\sum_i\delta_i
$$
by (4) and $Ch=cH$. For a change of the other leaf, integrate its partner instead, using cyclic invariance of the real part. Multiple changes telescope by the Wasserstein triangle inequality. One pays for the common center once and for every restored leaf. Treating four independent centers and identifying them afterwards does not give (4).

## 3. Incidences

Prescribe, for now arbitrarily, the outgoing link of direction $a(v)$ at each vertex $v$, reading the digits of 0023312112133200 starting at zero at index $\sum_{i=0}^3 2^i(v_i\bmod2)$. The prescribed links partition the vertices into disjoint straight cycles, one prescribed link in each face, as in [FH56](forest56.md). Two free links are adjacent when they share a face. Each has twelve distinct free neighbors in six disjoint pairs.

Center one block at each free link. Choose four of its six faces such that the nine free links have **no** further adjacency beyond those four triangles. The following finite incidence facts are used.

* There is exactly one such choice. Every free link belongs to nine blocks.
* For any free link $j$, count incidences $(B,i)$ where $j\notin B$, $i\in B$ is adjacent to $j$. Exactly four have $i$ a center and eighty have $i$ a leaf.

[The enumeration](star258.py) proves these by trying all fifteen choices at each of the 48 free-link representatives on the infinite lattice, reducing translations modulo two only to count representatives. In the second count translate each occurrence back to the residue class of its exterior link. This is bijective per fixed exterior link since a parity-preserving translation taking that occurrence to that link is unique. The counts hold on the even tori here since the neighborhoods used have radius at most three in midpoint sup distance. A block conditional given all other links has precisely (3) after isometries. Orient each face so its central link is traversed forward, rotate its word cyclically, absorb the prescribed unit into a leaf and invert leaf variables where needed. Each leaf has five remaining faces, each linear in that leaf, and the center has two. Changing an exterior free link by chord distance $d$ moves each affected field by at most $\beta d$ per incidence.

## 4. Compare periods without discarding a holonomy

At any coupling $b\in[0,\beta]$, compare the ordinary tori of time lengths $M$ and $qM$ for any integer $q\ge1$, with the same spatial side $s$. Compare any face on the first to a corresponding translate by a multiple of $M$ on the second. Work in a common lifted patch centered at that face and use sup distance of link midpoints from the face center.

Condition separately on **all** prescribed links. By a vertex gauge change on each straight cycle, all its prescribed values except one can be set to identity and the remaining link placed outside radius $M/2-2$. Every such cycle has length at least $M$. Solve successively along its open path. These operations preserve product Haar on free links and every face trace. The holonomies may be arbitrary and different. The two patches now have identical local interactions away from their edges, regardless of the conditional weights of the prescriptions.

Couple the two free fields optimally for the sum of chord distances of corresponding free links up to radius $M/2-3$. Write $d_i$ for expected distances there, $D(r)$ for their sum up to radius $r$. For a star entirely in that region with all free neighbors there and prescribed partners set to identity, conditional replacement of its nine spins and §2 imply
$$
 \sum_{i\in B}d_i\le b\sum_{i\in B}K_i\sum_{j\sim i,\ j\notin B}d_j ,
 \qquad K_i=K\ \text{at the center},\quad K_i=J\ \text{elsewhere}.           \tag{5}
$$
The larger endpoint constants at $\beta$ apply. Sum over all stars meeting the ball of radius $r$. Each link there is counted nine times. Each exterior partner is at most three units farther away since one adjacency has range at most one and the star has diameter at most two. Its weight is at most $b(4K+80J)$ by the incidence count. Thus
$$
                   D(r)\le \alpha D(r+3)\quad(r+3\le M/2-3).
$$
All prescribed partners used are also within the larger ball. From $r=1$ iterate $\lfloor(M/2-8)/3\rfloor$ times. There are at most $4 M^4$ links in the patch and the diameter per link is two. Multiplying unit quaternions and taking real parts is one-Lipschitz in the sum distance. Consequently the absolute difference of face expectations is at most $8 M^4\alpha^{\lfloor(M/2-8)/3\rfloor}$. This holds uniformly over both prescribed records, hence also after taking their true, possibly different, mixtures.

Let $Z_t$ be the **ordinary** partition. Integrate the derivative of $\log Z_M-q^{-1}\log Z_{qM}$ from zero, where both logs vanish. Pair each of $6Ms^3$ faces with its $q$ copies. The constant terms cancel and the difference of the half traces is bounded above as just proved. Finally $q^{-1}\log Z_{qM}\to M\log\|T_s\|$ at fixed regulator by the positive trace expansion. This proves (1). No vacuum or free-energy comparison of two gauge-fixed transfers was used.

## 5. Tests and limitations

At $\beta=9/25$ the coefficient is exactly $5930211/5957509$, whereas the single-link worst row sum is $3\beta>1$. Our $\alpha$ exceeds one at $\beta=181/500$. The computation certifies the upper in (1) below $1/32$ at $M=10^6$, $s=2M$, hence heat excess below $1/31$ by $e^x<1/(1-x)$ for $0<x<1$.

For $r$ independent copies, product conditional couplings and the sum metric give the same upper coefficient. The ordinary Perron power is raised to $r$, log heat and (1)'s bound multiply by $r$. The slowest ratio does not improve. Use two fresh ordinary draws at their respective periods per half-trace difference in $[-2,2]$. For $N$ preselected comparisons, $\lceil8\epsilon^{-2}\log(2N/\zeta)\rceil$ independent trials per comparison suffice for additive error $\epsilon$ with total failure probability at most $\zeta$ by Hoeffding. Exact draws, integration and uniformity in $b$ are separate costs.

A hidden sign of energy $2\pi/s$ in lattice units adds $\log(1+e^{-2\pi})$ to log heat at $M=s$ even with vanishing stationary mass. A static sign adds $\log2$. Both fail (1) eventually. A single fixed positive lattice energy passes asymptotically if above $-\log\alpha/6$. With spacing $1/m$, (2) bounds every centered norm ratio at $\lfloor mT\rfloor$ further steps by $(\alpha^{1/6}+o(1))^{\lfloor mT\rfloor}$ after any wait on the even sequence. This kills **all** bounded centered signals at every fixed physical $T>0$ as $m,s\to\infty$. It precludes the required nontrivial strongly continuous total match in this regime.

For $s=2M$ let $\Delta_M(b)$ be the volume and orientation average of the plaquette half trace on ordinary period $M$ minus its stationary average at that same side. A sufficient continuation past $b_0=9/25$ is
$$
 \limsup_{m\to\infty}48M^4\int_{b_0}^{\beta(m)}\Delta_M(b)\,db
 <\log(32/31),\qquad M/m\to A\in(0,\infty).                       \tag{6}
$$
Take $q\to\infty$ at each finite regulator in §4 by Perron convergence and bounded convergence. The initial term tends to zero by (1). This yields the DP256 seed conditional on (6). No sign is assumed. This remaining estimate at interacting running is as hard as a heat bound. The absolute comparison in §§2–4 has no margin there.

**Sources and review.** See [FH56](forest56.md) and Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov, [v5, Theorem 1.3, Lemma 5.4, (5.3) and Remark 5.7](https://hexagonmath.org/pdf/2610.00341v5#page=14). They integrate one middle link per disjoint plaquette block, compare the two remaining conditional laws by optimal transport and certify up to .345 in the present convention. Remark 5.7 separates a floating-point calculation. Here four leaves are integrated around a common center in overlapping blocks. [Search record](../../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round258.md). A same-model adversarial reading of §§1–4 recovered the counts and coefficients and flagged the need to switch the integrated partner before a second leaf perturbation. The proof uses that switch. No independent or formal verification, empirical premise or continuum result.
