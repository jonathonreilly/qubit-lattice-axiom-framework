# DP256. A larger sufficient heat excess for full relative contraction

29 December 2026 UTC. Same-family working proof on [CR141 §§1–2](critic141.md), using the changing-cube secants of [WV256 §2](window256.md). [Finite checks](drift256.py) concern constants and controls. No independent or formal verification.

## 1. Statement

Take the isotropic pure four-dimensional Wilson SU(2) model, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per face. Hold $0<\beta<\infty$ fixed across all sizes of one test. Use either the ordinary partition or the **same** signed sum $D$ of CR141 (1) throughout. Write $F(t;B)$ for this choice at integer time $t$ and spatial box $B$, $\lambda_B$ for the ordinary Perron root with both spatial half actions and integrated temporal links, and
$$
 1+u(t;B)=F(t;B)/\lambda_B^t,\qquad g_t(B)=\log(1+u(t;B)).
$$
These are positive spectral lists with one ordinary Perron one in every orientation. For $D$ the other entries come from the sectors $q=b$ with the same ordinary divisor. Its conclusion covers the ordinary neutral sector. For the ordinary list it covers the **entire** physical row space.

There exist absolute $M_0,c>0$ independent of $\beta$ such that for integers $M\ge M_0$,
$$
 u(M;(2M)^3)\le 1/31
 \quad\Longrightarrow\quad
 r_1(l)\le e^{-c/M}\qquad\text{on every integer cube }l\ge2M ,             \tag{1}
$$
where $r_1$ is the largest ratio remaining in the chosen list after the ordinary Perron entry. This raises the sufficient $1/44$ of CR141. No Wilson seed on an interacting tuning is proved. For even $M$ a sufficient purity is
$$
             F(2M;(2M)^3)/F(M;(2M)^3)^2\ge481/512 .                    \tag{2}
$$
Indeed purity is at most the largest weight $p=1/(1+u)$ and at most $p^2+(1-p)^2$, so (2) gives $p\ge31/32$.

## 2. Subtract the cube before changing the side

Put $n=14j$, $t=8j$, $\alpha=t/n=4/7$, $k=1/\alpha$. Write $P$ for log $F$ per site and $p_n=P(n;n^3)$. In a box argument $n^3$ denotes the cubic spatial side $n$. On this cube abbreviate $u=u(t;n^3)$ and $g_l=g_l(n^3)$. Track the difference
$$
 X_j=tn^3[P(t;n^3)-p_n]=g_t-\alpha g_n .
$$
Powering only the excited list and using monotonicity give
$$
 X_j\ge f(u)=\log(1+u)-\alpha\log(1+u^k),\qquad
 X_j\ge(1-\alpha)\log(1+u).                                         \tag{3}
$$
The function $f$ is increasing through $u=1$.

Start at $j_0=\lceil M/7\rceil$. Enlarge $2M$ to $14j_0$ at time $M$ by CR141 (5) with $x=M$. The factor on log heat is at most $(1+12/M)^3$. Hence the excited weights $y_i=r_i^{n/2}$ have sum $s\le1/31+O(1/M)$. Write $v=\sum y_i^2$. Hölder gives $u=\sum y_i^{8/7}\le s^{6/7}v^{1/7}$, and $u\le s^{8/7}$. For $0<s\le1/30$,
$$
 X_{j_0}\le\log(1+u)-\alpha\log(1+u^7/s^6)\le f(s^{8/7})<f(.0198)         \tag{4}
$$
for sufficiently large $M$ in the last step, by $31^{-8/7}<.0198$. Indeed the derivative of the middle expression in $u$ is at least $1/(1+s^{8/7})-4s^{6/7}>0$ on this interval. Zero excess is immediate. Dropping the negative term before Hölder loses this margin.

While $10^{-5}\le u\le .0198$ put $A=-\log u$ and let $H$ be the entropy of the weights at time $n$, including the Perron one. The proof of WV256 (5) before multiplication by the new volume gives
$$
             n^4(p_n-p_{n+14})\le (4/j)(H+O(j^{-1/2})) .                \tag{5}
$$
For clarity, in each inverse-length secant use the earlier $t$ in the preliminary mixed spectator bound. Its deficit is at most $(7/4)g_t/n^4$, and its reciprocal-length separation from $n$ is $3/(4n)$. Three lengthenings therefore cost $O(1/(jn^4))$ before the final secant. At fixed spectators the second derivative of pressure on $[3n/4,n]$ costs $O(n^{-6})$ since for $l$ in that interval and $a=1,2$ the moments $\sum_i(-n\log r_i)^a r_i^l$ are bounded by $(1+u)\sup_{x\ge0}x^a e^{-(3/4-\alpha)x}$. Use the backward length $\lfloor\sqrt{14n}\rfloor$ in the final secant as there. This uses only a positive spectral sum in each axis with unit leading coefficient, including for $D$.

At fixed time $t+8$ enlarging the spatial sides decreases pressure. Thus
$$
 X_{j+1}\le(1+1/j)^3[g_{t+8}-\alpha(1+1/j)g_n]
       +(1+1/j)^4(4\alpha/j)(H+O(j^{-1/2})).
$$
The old cube has $u(t+8)\le u^{1+1/j}$. For its excited $x_i=r_i^t$,
$$
 H-g_n\le k\sum x_i^k\log(1/x_i)\le k A u^k ,
$$
because $x^{k-1}\log(1/x)$ increases up to $.0198$. Consequently
$$
 j(X_{j+1}-X_j)
 \le u[3+4 A u^{3/4}-A/(1+u)]+O(j^{-1/2}).                            \tag{6}
$$
The bracket increases throughout this range and is below $-.017$ at the upper endpoint. The error is uniform. Thus, for all sufficiently large $M$, $X_{j+1}\le X_j(1-.01/j)$ since $X_j\le u$. Equations (3),(4) prevent jumping above $.0198$, using the second lower in (3) for $u\ge1$. A side $n_*\le C M$ therefore reaches $u<10^{-5}$ for some fixed $C$ by harmonic summation and (3). Smallness of $X_j$ without its lower bounds would not suffice.

## 3. All intervening sides

From $n_*$ double the side and time together at the same aspect. At the old time, CR141 (5) with $x=t$ costs at most $(10/3)^3<38$ on log heat for any intermediate cube, so at most $40u$ in excess when $u\le10^{-5}$. Doubling the time on the new cube gives $u_{\rm new}\le1600u^2$. In particular $1600u$ squares or decreases faster per doubling and starts below $1/2$. Taking the old-time roots on every intermediate cube gives an exponential bound with rate at least $(\log2)/t_*$, $t_*=4n_*/7$. Before this stage cover each intervening side between $14j$ and $14(j+1)$ at the old time with the same factor on log heat, in fact at most $(1+14/(n-t))^3=1+O(1/j)$. Thus these excesses stay below $1/2$ for large $M$. The initial rounding interval is covered at time $M$ by (4)'s enlargement. Taking roots proves (1).

On $M/m\to A_0\in(0,\infty)$ the ordinary result gives norm ratio at most $e^{-c\lfloor mT\rfloor/M}$ after any previous wait with nonzero remaining norm, uniformly over the entire centered space. Positive-time stationary Grams on a total bounded match with constants then give simplicity and edge at least $c/A_0$. The signed option by itself leaves the other seven ordinary sectors out of this finite-size conclusion. No existence or interacting identification follows.

## 4. Discrimination

An arbitrarily rare level with $M(-\log r)\to0$ violates (1)'s premise. So does the zero-deleted even Gaussian scalar of CR141 §5, since the six lowest real oscillators give $21 e^{-2\pi}>1/31$ already at two quanta. Finitely many gapped signs pass at large fixed physical time, whereas a growing multiplicity can fail despite a gap. Arbitrarily prescribing a faster massless dispersion at every side need not realize the common crossed pressures used in (5).

In [PU142 (7)](purity142.md) the same proof now permits $z=31^{-1/k'}$ at $k'\ge27$, with $M=k't'$ and $M$ sufficiently large, using $S\ge(1+z^2)/(1+z)^2$ there. The other term remains below $1/44$. This chooses a single successful list at the initial size and keeps it throughout. For the two independent magnetic draws and the bounded assignment score use [CP142 §6](period142.md). Replicating independent pairs raises the purity to the corresponding power and does not improve its per-copy threshold. The ordinary test (2) also admits [L29 §1](lift29.md)'s independent two-circle read.

**Decision.** Test the ordinary seed at a fixed physical interval on a common nontrivial tuning. Keep the signed alternative for neutral local observables. The exact threshold for the scalar comparison, the seed itself, total interacting matching and the general-group problem remain open. The search continues WV256, HD54, CR141 and PU142. The targeted main and open PR searches for Wilson pressure secants did not supply this step. Two same-family derivations used the same pressure difference. No independent review is claimed.
