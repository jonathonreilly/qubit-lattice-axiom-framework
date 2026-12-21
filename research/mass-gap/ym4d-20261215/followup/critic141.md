# CR141. A discrete theta sum with unit crossed coefficient

21 December 2026 UTC. Working finite Wilson argument. Use [X8.2](twisted8.md), [P9](plateau9.md) and the limit inputs in [NF138](match138.md), [FX138](flux138.md), [AP138](application138.md). Independent verification is open.

## 1. The positive spectral list

Take isotropic pure SU(2) Wilson theory on a periodic four-dimensional rectangle, integer sides at least four, probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$ at $0<\beta<\infty$. For each of the six unordered coordinate pairs choose a bit $z_{ij}$. Multiply the trace by $(-1)^{z_{ij}}$ on the $ij$ faces based at the last $i,j$ coordinates, in every transverse position. Write $W_z$ for this raw partition. Set
$$
 s(z)=(-1)^{z_{01}z_{23}+z_{02}z_{13}+z_{03}z_{12}},\qquad
 D=\tfrac18\sum_{z\in\mathbb F_2^6}s(z) W_z .                       \tag{1}
$$
The divisor is eight. The exponent is the Pfaffian modulo two. Its three terms are permuted by every permutation of the axes.

Choose any axis as time, called 0 in that reading, with length $t$ and spatial box $B$. Put $e=(z_{01},z_{02},z_{03})$, $b=(z_{23},z_{13},z_{12})$. Use the raw transfer $T_b$ with magnetic signs $b$ in both spatial half weights, all temporal link integrals and vertex gauge projection. The flat cut flips $S_e$ commute with $T_b$. Put $P_q=\tfrac18\sum_e(-1)^{q\cdot e}S_e$. Then
$$
 W_{e,b}=\operatorname{Tr}S_e T_b^t,\qquad
 D(t;B)=\sum_b\operatorname{Tr}P_b T_b^t .                            \tag{2}
$$
Indeed the seam flips change precisely the indicated temporal faces. The tangential twists are identical on all layers. The magnetic half weights are positive multiplication operators. The middle Wilson time kernel before vertex projection is positive semidefinite, since $\exp(\beta X\cdot Y)$ on unit quaternions is a positive sum of tensor Gram kernels, and one takes products and a positive scalar. It commutes with the simultaneous endpoint gauge action, so vertex averaging preserves positivity. All kernels are continuous on compact spaces and the transfers are Hilbert–Schmidt. The raw kernels are strictly positive, with simple neutral Perron vector.

**Deleting twists.** Read an axis $i$ as time. Dropping all incident bits increases the trace weakly by simultaneous diagonalization of the commuting flips with the positive transfer. Repeat on other axes. In particular $\operatorname{Tr}T_b^t\le\operatorname{Tr}T_0^t$ even with all three magnetic twists present. Taking long roots at fixed $B$ gives $\|T_b\|\le\lambda_B=\|T_0\|$.

Write $Y_b=\operatorname{Tr}P_0T_b^t$. We also have $Y_b\le Y_0$. Indeed in the sum for $Y_b$, fix $e_j,e_k$ and read spatial $i$ as time. Averaging $e_i$ gives the positive projector onto the even crossed 0-flip. Drop the commuting flips $z_{ij},z_{ik}$, then average the other bits. Repetition removes all of $b$. More generally weighting that first average by $(-1)^{a e_i}$ projects to crossed parity $a$. With the two other electric bits set to zero this proves
$$
 \sum_{q:q_i=a}\operatorname{Tr}P_q T_b^t
 \le\sum_{q:q_i=a}\operatorname{Tr}P_q T_{b_i\mathbf e_i}^t
 \qquad(a=0,1),                                                       \tag{3}
$$
where $\mathbf e_i$ is the unit vector. All divisors in a comparison are common.

Use either $D$ or the ordinary partition $W_{0,0}$ as $F$. Put
$$
 1+u(t;B)=F(t;B)/\lambda_B^t,\qquad g=\log(1+u).
$$
For $D$ this is the full heat on the direct sum of the $q=b$ spaces with transfers $T_b/\lambda_B$. Every eigenvalue is in $[0,1]$ and the ordinary neutral Perron state contributes one. In particular the desired ordinary neutral excess is at most $u$. No ordinary charged state contributes to $D$, and no magnetic Perron state for $b\ne0$ contributes either. A slow $q=b\ne0$ state can still spoil the test. The signed auxiliary sum is used only to bound the original SU(2) problem.

## 2. A sufficient estimate at aspect two

Choose a row of the table. For any integer $M\ge M_0$ assume
$$
             u(M;(2M)^3)\le d .                                      \tag{4}
$$
Then on every integer cube of side $l\ge2M$, every eigenvalue in the chosen list except the ordinary Perron one is at most $e^{-\gamma/M}$. At even $M$ it suffices instead to have $F(2M)/F(M)^2\ge\tau$ at that same spatial side. The middle columns give proof constants.

| $M_0$ | $d$ | $D_0$ | $C$ | $K$ | $\gamma$ | $\tau$ |
|---|---|---|---|---|---|---|
|64|$1/50$|.022|1.25|3.795|.055|.962|
|1024|$1/44$|.023|1.241|3.767|.012|.957|
|64|$1/625$|.002|1.045|3.14|3.24|.997|

**Proof.** Fix the two spectators. Let $E(y)$ denote the ordinary log top for remaining spatial side $y$. Write $\kappa(y)=E(y)-y\ell$, $\ell=\lim E(y)/y$. As in P9 this correction is nonnegative, decreasing and convex on the integers. Indeed the log ordinary partition is convex in the crossed length by the positive spectral sum. Divide by the time length and send time to infinity. The bounded action gives at most linear growth, hence the limiting slope and monotonicity of the correction. The crossed Perron lower gives nonnegativity.

The crossed expansion of $e^{-ty\ell}F(t;y)$ has unit ordinary top coefficient and largest exponent $\kappa(t)$ by (2). Consequently
$$
 y\kappa(r)-r\kappa(y)\le g(r;y),\qquad
 g(t;Y)-g(t;y)\le (Y-y)\kappa(t)+t[\kappa(y)-\kappa(Y)] .
$$
For $t\le x<y\le Y$, convexity bounds the bracket by $(Y-y)(\kappa(x)-\kappa(y))/(y-x)$. Insert the lower comparison at $r=t,x$. The two terms with $\kappa(y)$ cancel exactly, giving
$$
 g(t;Y)\le g(t;y)+\frac{Y-y}{y}
               \left[g(t;y)+\frac{t}{y-x}g(x;y)\right].               \tag{5}
$$
The choice $x=t$ gives the factor $(Y-t)/(y-t)$. The improvement comes from a later comparison time on the original box, using $u(x;y)\le u(t;y)^{x/t}$ by the sum of powers. The ordinary projected trace alone has coefficient $1/4$ in P9.3, which adds an order-one cost here.

Start at $y=2t$ and take $x=\lfloor7t/4\rfloor$. Whenever $u=u(t;y)\le D_0$, the bracket divided by $g(t;y)$ is at most
$$
 1+4D_0^{3/4-1/M_0}/(1-D_0/2)\le C
$$
by $\log(1+u)\ge u(1-u/2)$. Zero excess follows directly by (5). Enlarge each of the three sides from $2t$ to $2t+2$ at time $t$. Starting at $u_t=u(t;(2t)^3)\le d$, the factor on $g$ is at most $1+C/t$ per step. All intermediate excesses stay below $D_0$ since $(1+C/M_0)^3\log(1+d)<\log(1+D_0)$. The derivative of $\log(e^w-1)$ with respect to $\log w$ is $w/(1-e^{-w})\le1/(1-D_0/2)$ on $0<w\le D_0$. As $3C/(1-D_0/2)\le K$, the enlarged log excess is at most $\log u_t+K/t$.

Power the enlarged box to $t+1$. For $a_t=-(\log u_t)/t$ this gives
$$
 a_{t+1}\ge a_t-K/t^2,\qquad
 \log(u_{t+1}/u_t)\le[\log d+K(1+1/t)]/t<0 .
$$
Induct. Since $\sum_{k=M}^{t-1}k^{-2}\le 1/M+1/M^2-1/t$,
$$
 a_t\ge[\log(1/d)-K(1+1/M)]/M+K/t\ge\gamma/M+K/t .
$$
For $l=2t+1$ the enlargement costs at most $K/t$ in log excess too. Taking $t$th roots proves the claim. For the purity statement the largest normalized weight is $p=(1+u_M)^{-1}$. Purity is at most $p$ and at most $p^2+(1-p)^2$. Each $\tau$ exceeds $(1+d^2)/(1+d)^2>1/2$, as required.

## 3. Limits in the ordinary theory

Here are the pressure and matching details. The ordinary top per site $p(B)=\log\lambda_B/|B|$ is symmetric and decreases to $p_*$ in the three lengths, by the properties of $\kappa$. This is the ordinary bulk pressure by taking the time limit first, or by the bounded surface comparison of periodic rectangles.

For even $N=2t\ge2M$ double its three sides successively. With other sides in $[N,2N]$, $N\kappa(N)\le 2g(t;N)$ for those spectators, by the crossed lower and monotonicity. The log heat here is at most $9g(t;N^3)$ by changing the two spectators with $x=t$ in (5). In each step the pressure drop is at most $\kappa(N)/N^3$. Summing also over dyadic scales yields
$$
 0\le N^4[p(N^3)-p_*]\le 58 e^{-\gamma N/(2M)} .
$$
For $4\mid N$, $N\ge4M$, the neutral excess at $N/4$ throughout $[N,2N]^3$ is $O(e^{-\gamma N/(4M)})$. Indeed use (5) at $x=t=N/4$ from $(N/2)^3$ with total factor at most $7^3$ on $g$.

At fixed coupling [NF138 (1)](match138.md) therefore gives uniqueness among translation-invariant Gibbs laws. For the [AP138 first finite crossing](application138.md) take dyadic $m\to\infty$, spacing $1/m$, $M/m\to A\in(0,\infty)$ and assume (4) eventually on precisely those couplings. Use its motion and $\beta_m=O(m^6\log^2(2m))$ inputs. The two estimates above supply the estimates needed by [FX138 §§1–3](flux138.md) at $N=m^{12}$, with $\epsilon=e^{-\gamma N/(8M)}$. Thus the **ordinary** four-cube, cylinder and stationary Gibbs readings have the AP138 fixed-window relative comparison. Take space first at each coupling. On the common strictly buffered completion of AP138 §2 the centered norm ratio after physical time $T>0$ is at most $e^{-\gamma T/A}$ on every nonzero survivor after any previous wait. This gives a simple vacuum and moving state there, conditional on the stated inputs. The signed measure in (1) is never used for Gram limits. Neither interacting identification nor totality on a larger space follows.

## 4. A bounded one-geometry test without signed kernel ratios

Use even $M$. Let $N_+=\sum_b Y_b$ on the small torus and write $p=\lambda_B^M/Y_0$, $S_0=Y_0(2M)/Y_0(M)^2$. Draw one circle with uniform magnetic and electric priors **before** Wilson weighting, returning $b$ and $\sigma=s(z)$. Split its temporal twists as two independent uniform prior twists in the antipodal arcs, taking $e$ to be their sum. This keeps the unmarked normalization by commutation, with
$$
 \Pr(b=0)=Y_0/N_+\ge1/8,\qquad E\sigma=D/N_+\ge1/8 .
$$
The mean sign bound is sharp at zero coupling. Both inequalities use (2) and the projected deletion inequality.

When $b=0$, draw a fresh independent projected $b=0$ circle. Use [CP140 §2](common140p.md)'s assignment $U$ on their two antipodal pairs, with $E[U\mid b=0]=S_0$. To see this directly let $K_0=P_0 T_0^{M/2}$ and write $l,v$ for the products of $K_0$ on the two direct and crossed pairs. The row density is $l^2/Y_0^2$. Conditional on the rows draw one assignment with weights $l,v$ and return twice the swapped indicator. Averaging the integrand with its image under interchange of the final rows gives $lv/Y_0^2$. Its integral is the four-arc trace ratio. Put $U=0$ when $b\ne0$. For $D$ in (4) it suffices that
$$
 E\left[1_{b=0}\{1+d-(1+d)^2(1-U)/2\}-\sigma\right]\ge0 .             \tag{6}
$$
Indeed $1\le D/Y_0\le1+d-(1+d)^2(1-S_0)/2$. This forces $S_0\ge(1+d^2)/(1+d)^2$, hence $p\ge1/(1+d)$. Then $1-S_0\ge 2p(1-p)\ge 2(1-p)/(1+d)$. The upper on $D/Y_0$ is at most $(1+d)p$, proving (4). The score lies in $[-1,1]$ since $\sigma=1$ on $b=0$. For ideal independent trials, $\lceil2\log(2/\xi)/v^2\rceil$ suffice for absolute error $v$ except with probability $\xi$ by Hoeffding. Uniform Haar rejection with the stated prior signs costs at most $3e^{12\beta M|B|}$ proposals per trial in expectation, including the two half-circle assignment proposal of CP140. No claim of practical sampling or proof by statistics is intended.

## 5. Rigidity and adverse controls

In fact (1) is forced within a small class. Write a linear test as $\sum_z f(z)W_z/8$. Require nonnegative electric Fourier coefficients for all choices of time and all tangential twists. In the original time require exactly the neutral projector at $b=0$, and zero neutral coefficient at each of the three single-pair magnetic twists. In every crossed time require ordinary neutral coefficient at least one. Then $f=s$.

To prove this, view $z$ as a graph on four vertices. On every star (edges incident to one vertex) $f$ is a nonnegative character sum with value $f(0)=1$ at the empty graph. Hence $f\le1$ there, so the required average gives $f=1$ on all subgraphs of stars. For any fixed tangential graph with $f=1$, varying the incident bits now gives a probability mixture of characters. Every value $\pm1$ fixes that character value throughout the support.

* For a single tangential edge in the original time, toggling an incident edge touching either endpoint gives one. Both corresponding character bits vanish, so the zero neutral condition forces the opposite bit to be one. This fixes all perfect matchings at $-1$.
* For any time and a single tangential edge the same reasoning now uses the perfect matching in place of the neutrality condition. Thus all graphs that leave one edge on deleting a vertex are fixed, including triangles, paths of length three and a triangle with a pendant edge.
* For two tangential edges, toggling the edge to their common endpoint gives a star. Toggling to either leaf gives a path of length three. For a tangential triangle each toggle gives a triangle with a pendant edge. Thus all three character bits are forced in each case. They agree with $s$.

This uniqueness does not cover nonlinear tests or ratios. To see the limitation of one-length positivity, take an abstract raw table $W_z=1$ when $s=1$ and $W_z=r\in(0,1)$ otherwise. Its Fourier coefficients are nonnegative for every reading. All ordinary neutral weights are one, all ordinary charged weights vanish, but $D=1+7(1-r)/2$. A converse control has $W_{\emptyset}=8-7r$ and all other entries $r$. It gives $D=1$ and each ordinary charged weight $1-r$. These are tests of the Fourier inequalities alone. They do not supply a common spectrum under doubling.

Every near-invariant neutral level defeats (4) as $ME\to0$, however small its stationary mass. In the zero-deleted real massless Gaussian control the three pairs of opposite unit momenta give six independent real oscillators of energy $2\operatorname{arsinh}(\sin(\pi/(2M)))\le\pi/M$ by the [Gaussian dispersion](gaussian8.md). In the even subspace the two-quantum occupations already contribute at least $21e^{-2\pi}>1/44$. One such occupation alone need not fail the two relaxed thresholds. Conversely a positive lower energy bound alone need not pass. At fixed $M/m\to A$, $m$ independent two-state factors of eigenvalues $1,e^{-1/m}$ give physical edge one but excess $(1+e^{-M/m})^m-1\to\infty$. With finitely many fixed positive physical energies the heat passes for sufficiently large fixed $A$.

**Decision.** Bound (6) on the actual first finite crossing, or control its magnetic contribution $\sum_{b\ne0}\operatorname{Tr}P_b T_b^M/Y_0$ by a comparison at two lengths. Keep the ordinary alternative if that contribution is large. No crossing estimate has been established here. The [exact controls](critic141.py) cover the constants, Fourier weights, two adverse tables, assignment average and rare states.

The discrete theta projection has prior continuum context in Ofer Aharony, Nathan Seiberg and Yuji Tachikawa, [§6.2, final paragraph](https://arxiv.org/pdf/1305.0318v5#page=44), on the phase imposing $e_i=n m_i$. The finite calculation above uses no continuum identification. For the electric convention see [FX138 §5](flux138.md). Targeted main and open-PR searches on Pfaffian twists, magnetic electric Wilson, SO(3) discrete theta and thermal magnetic twists, and the branch search on magnetic sectors, yielded no further heat estimate used here.
