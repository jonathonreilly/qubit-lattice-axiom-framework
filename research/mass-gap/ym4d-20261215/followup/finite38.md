# FD38. A diagonal test for a time-varying signal shared across space

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, finite38. Same-family working argument integrated by lead37 after reading and moving-grid refinement by fdcheck38, both OpenAI GPT-6.3 Astra at max. Ordinary four-dimensional isotropic pure Wilson SU(2), spatial period $n$ even, spacing $a$, $L=an$. Use the actual Perron normalization and stationary Hilbert space of [AT37](tensor37.md), $H=-a^{-1}\log R$, $Z_j=\mathrm{Tr}\,R^j$, and $P=1_{[0,1/L]}(H)$. There is no assumption of simplicity in a limit.

**Result.** The time-dependent part of the common signal in [SE37 (2)](sensitivity37.md) is absent under the single long-period hypothesis
$$
                   \log Z_{n/2}=o(L),\qquad a\to0,\quad L\to\infty.       \tag{1}
$$
This costs heat at physical time $L/2$, even for tests at **fixed** physical separation. The diagonal estimate of [D17](scalar17.md) used a short passing seed and agreement of three local laws. Here no such agreement or seed is assumed. The restriction on heat is much weaker than [GA30.5](activation30.md). It is open on [CE37](coexist37.md). This is a test for a particular obstruction to a gap. Ordinary massless dispersion can pass it.

## 1. Finite estimate

Take a real gauge-invariant future mark $|F|\le1$ on $[0,d_0]$ with spatial support in a box of side $w$ in links including its root and every endpoint. For integers $k,h\ge1$ let $G=2^{-k}(1-U_0^h)^k F$, $d=d_0+kh$, where $U_0$ translates the entire mark in time. Use its width-$d$ insertion $A_G$ with initial slice as row. For a spatial displacement $y$ whose largest cyclic coordinate distance $s$ satisfies
$$
 128\max(w,d,1)\le s\le n/1000,\qquad q=(8kh/s)^{k/2},
$$
let $M$ count a grid of times in $[n/6,n/5]$ starting at $\lceil n/6\rceil$ with spacing $4s$. Thus $M\asymp n/s$. For every positive even $r$,
$$
 \left\|P\,\frac1{n^3}\sum_x A_{G_x}^{*} A_{G_{x+y}}P\right\|
 \le \frac43 \big(e^{4v/n}Z_{n/2}^2\big)^{1/(2r)}
                \left(q+\frac{r}{M q}\right)^{1/2},                  \tag{2}
$$
where $b$ is the largest integer $\le n/4$ of parity $n/2$, $v=(n-2b)/4$. This is an unconditional inequality. In particular it covers all normalized waits $R^{j/2}g/\|R^{j/2}g\|$ on any nonzero input $g=Pg$ and all $j\ge0$. For a single momentum the spatial average in a diagonal matrix element can be dropped.

### Padding and the first reflection

Choose the orientation $i$ so $y_i=s$. Denote the spatial mean in (2) without the projections by $C$. For grid time $t$ put $l=t-v-d$. Average $R^l C R^{b-2d-l}$ over the grid to get $\Lambda$. These exponents are nonnegative. Telescoping on $P$, with $\|(1-R^j)P\|\le j/n$, gives
$\|P(\Lambda-C)P\|\le(b/n)\|PCP\|$.

For one uniform spatial origin $z$, place the two members of the pair with roots at
$$
 x=z+(t-\lfloor s/2\rfloor)e_i,\qquad x+y .
$$
The first is reflected in time about $t$, the second starts at $t$. On a stationary width-$b$ path starting at time $v$ let $S$ be the grid mean of these products. Averaging over $z$ gives the insertion $\Lambda$. For unit $f,g$ in $P$, the absolute endpoint weight $|f(X_v)g(X_{v+b})|$ has integral at most one. Hence $|\langle f,\Lambda g\rangle|^r$ is bounded by the mean with this absolute weight of $S^r$. Expand with $r$ independent grid draws $X$ using the **same** $z$ and field. Before expanding, majorize the endpoints by $R^v|R^{-v}f|$ and $R^v|R^{-v}g|$. This uses positivity and even $r$. Each inverse costs at most $e^{v/n}$ in norm. If $K_X$ inserts the product of the drawn pairs on that path, Cauchy gives
$$
 |\langle f,\Lambda g\rangle|^{2r}
 \le e^{4v/n}\mathbb E_{z,X}\|R^v K_X R^v\|_{\rm HS}^2 .
$$
The squared norm is the ordinary $n^4$ partition integral with those pairs and their time mirrors about zero, divided by the Perron top to power $n$. This is the padding of [AT37 §3](tensor37.md). Here we keep the same list in the square.

### The second reflection isolates the differentiable factors

Translate away $z$. Cut the ordinary torus at $t-x_i=0,n/2$ modulo $n$. In the half $0<t-x_i<n/2$ there are **only the first members** of the original pairs. Indeed their centers have difference $\lfloor s/2\rfloor$, the second members have $\lfloor s/2\rfloor-s$, and both time mirrors have differences $-2t+\lfloor s/2\rfloor$ or $-2t+\lfloor s/2\rfloor-s$ strictly in $(-n/2,0)$. Width errors are at most $w+d$. In particular no mark meets either cut.

Use the diagonal Cauchy inequality of [H16](physical16.md), with its period called $n$ here. For clarity, on a crossing plaquette the two paths $u,v'$ between the two plane vertices contribute $\exp(\beta u\cdot v')$ up to normalization. Its tensor exponential is a positive feature pairing. Shared plane links and these features give the boundary Hilbert space. The second gluing on the ordinary torus shifts the boundary by $(n/2)(e_0+e_i)$, a unitary. Cauchy bounds the absolute integral by the geometric mean of the two **unshifted** reflected integrals, each on the skew quotient with periods $n(e_0+e_i),(n/2)(e_0-e_i)$ in these axes. This does not assume diagonal positivity of the ordinary torus.

Read this quotient in time. There is a spatial translation at closure, time period $n/2$, and spatial side $2n$ in direction $i$. Write $D$ for the unnormalized time transfer there, $W=\mathrm{Tr}\,D^{n/2}$. The uncontrolled half costs at most $W$ by absolute domination and the unitary translation in the unmarked trace. In the isolated half's reflected integral each occupied grid time has an original slab near $t$ and its diagonal image near $t-\lfloor s/2\rfloor$. Gaps in this time circle are at least $s/3$, including the wrap. Repetitions are grouped in each slab.

At every singleton time displace only the original slab, starting with the undifferenced $F$ in reversed orientation. Its finite difference moves backward. On the complex discs of radius $s/8$ in all these independent displacements, change the adjacent gap powers by the signed displacements. The absolute trace is at most $W$. Indeed pad every mark to width $D_0=\max(w,d,1)$ and take the largest dyadic $p\le n/(2D_0)$. The padding $(n/2)/p-D_0<D_0$ from the following gap gives Schatten $p$ norm at most $W^{1/p}$ by [GA30.3](activation30.md). The remaining real gap lengths are positive, imaginary powers are contractions, reciprocals of the Hölder exponents add to one, and the closing translation has norm one. The gap representation at integer shifts is the physical trace with a seam in the unused arc. Spectral powers give analyticity only for the empty gaps.

At shifts between $-kh$ and zero there is still a radius $s/16$ in each variable. Cauchy and $k$ integrations over intervals of length $h$ cost at most $2^{-k} k! (16h/s)^k\le q^2$ per singleton. The reflected partners have modulus at most one and are left fixed. If $N_1$ slots occur exactly once, the isolated integral is bounded by $W q^{2N_1}$. The geometric mean thus costs $W q^{N_1}$. Finally $W\le (\lambda^{n/2}Z_{n/2})^2$ with $\lambda$ the original Perron top, by reading direction $i$ in the ordinary rectangle and using the sum of squares bound. Consequently the squared Hilbert–Schmidt norm costs at most $Z_{n/2}^2 q^{N_1}$.

If $B$ draws repeat an earlier slot then $N_1\ge r-2B$. Each conditional repeat probability is at most $r/M$, hence
$\mathbb E q^{N_1}\le q^r(1+r/(M q^2))^r$.
The root and compression prove (2).

## 2. What the test excludes

Assume $a\max(w,d_0)$ stays bounded. For fixed physical separations take $r=o(M)$ tending to infinity with $\log Z_{n/2}=o(r)$ under (1). For fixed $k$, physical step $ah\to H_0>0$ and $as\to S$ sufficiently large, the limiting upper bound in (2) is $\frac43(8kH_0/S)^{k/4}$. The neutral heat version suffices by [J9](joint9.md), costing a factor eight before roots. No uniform bound on a cutoff eigenfunction is used.

For example take $k=16$ and $N$ consecutive translates at a fixed positive physical stride along one axis. On any unit $g=Pg$ the squared norm of the mean of the $A_{G_x}g$, averaged also over the initial origin, has cutoff limsup $O(1/N)$. Indeed the far off-diagonal row sum converges and the finitely many near terms cost at most one each. For the vacuum, $A_{G_x}1=2^{-k}(1-R^h)^k A_{F_x}1$. Thus the squared norm of the spatial mean of $A_{F_x}1$ in **any** band $[\epsilon,\infty)$ for fixed $\epsilon>0$ is $O_{\epsilon,H_0}(1/N)$ in limsup. Further waits commute with this filter and cannot increase that absolute mass. A relative estimate after renormalizing a tiny projected output does not follow.

Require joint convergence of the translated and time-shifted marks in a common limiting reflected space with a strongly continuous time semigroup. Pass the bounded finite difference at fixed $N$ and then use the mean ergodic theorem. The limit gives
$\|[(1-e^{-H_0H})/2]^k P_{U=1}v\|=0$
with $U$ the stride, $v$ the undifferenced vector and $H$ here the limiting generator. This uses no convergence of discontinuous spectral projections. Every stride-invariant projection of a local time word is in the time kernel. For $F=F_0(X_0)F_0(X_j)$ this applies directly to [SE37 (2)](sensitivity37.md). Any surviving variance there must be static. With a simple local vacuum it is zero. In particular the time-varying common rates of [W37](words37.md) fail the conclusion already on one singleton switch, despite their small heat. Their spatially global switches have no such four-axis Wilson argument. A phase label constant in space and time passes this test, as do both massive and massless free fields with diffuse positive-energy momentum. For the latter, on a spatial torus omit the one constant mode. At period $L/2$ the log heat is $\sum_{z\in\mathbb Z^3\setminus0}-\log(1-e^{-\pi|z|})<\infty$, yet the one-particle energies $2\pi|z|/L$ accumulate at zero. Thus (1) cannot itself serve as a positive gap test. [H37](heat37.md) would suffice for (1) if $n^2/a$ times its logarithmic losses were $o(\beta)$ and those losses were $o(L)$. The known $\beta\gtrsim m^3$ on CE37, $a=1/m$, $n\gg m^2$, does not supply this.

### Three-dimensional momentum bound, including normalized slow inputs

For a sequence obeying (1) suppose $a\max(w,d_0)\le D_*$ uniformly. Marks can change with the cutoff. For a unit $g=Pg$ put $B_x=A_{F_x}g$ (the undifferenced mark has width $d_0$). Write
$$
 \widehat B(p)=n^{-3}\sum_x e^{-ip\cdot x}B_x,\qquad
 \mu_a(I\times J)=\sum_{p:\,p/a\in J}\|1_I(H)\widehat B(p)\|^2 ,
$$
with $p$ the representatives in $[-\pi,\pi)^3$ of lattice angles $2\pi z/n$. This Fourier transform is in the **translation label**. For the vacuum it gives ordinary spatial momentum, and for a momentum eigenvector it gives momentum transfer modulo the reciprocal lattice. For arbitrary $g$ the spatial mean over the starting point of a grid is essential.

For every fixed $0<\epsilon\le1$ and $\rho>0$,
$$
 \limsup_{a\to0}\ \sup_{g=Pg,\,\|g\|=1,\ p_0\in\mathbb R^3}
 \mu_a([\epsilon,\infty)\times\{u:\ |u-p_0|_\infty\le\rho\})
 \ \le\ C(D_*) (\rho/\epsilon)^3 .                                    \tag{3}
$$
This estimate includes inputs after any normalized wait, without a lower bound on their original surviving norm. The density bound of D17 on finite momenta follows for any subsequential limit on the compactified energy and momentum spaces by using open neighborhoods with energy threshold $\epsilon/2$ and radius $2\rho$. The cube bound gives absolute continuity and a density bounded by $C'(D_*)\epsilon^{-3}$ by coverings. On energies at least $\epsilon$ this excludes atoms or singular sheets in the finite-momentum marginal. It does not exclude an atom of the energy marginal. The estimate degenerates as $\epsilon\downarrow0$.

To prove (3) fix $k=16$, $h=\lceil1/(a\epsilon)\rceil$, $\ell=\lfloor1/a\rfloor$ and an integer $N\ge1$ **before** taking the cutoff limit. Average the array $A_{G_{x+\ell j}}g$ over $j\in\{0,\ldots,N-1\}^3$ with coefficients $\theta_j/N^3$, $|\theta_j|\le1$. Average its squared norm over all $x$. A pair with $|j-j'|_\infty=b'$ has $s=b'\ell$ eventually without wrap. For $b'\ge C_0(D_*)/\epsilon$ the limiting upper bound on its absolute averaged pairing from (2) is $C(\epsilon b')^{-4}$, uniformly in $g$. Use the trivial bound one for smaller $b'$. The row sum is at most $C(D_*)\epsilon^{-3}$ since the shell count is $O((1+b')^2)$. There are finitely many pairs at each fixed $N$. Thus the squared norm mean has limsup at most $C(D_*)/(\epsilon N)^3$.

In this calculation replace $A_{G_x}g$ by $2^{-k}(1-R^h)^k B_x$. Indeed the exact expansion has terms $2^{-k}(-1)^l\binom kl R^{lh}A_{F_x} R^{(k-l)h}g$ and the norm error is at most $kh/n=o(1)$ uniformly. The new multiplier is bounded below on energies at least $\epsilon$ by $2^{-k}(1-e^{-1})^k$. Apply Parseval in $x$ with $\theta_j=\exp(-ia\ell p_0\cdot j)$. On $|p/a-p_0|_\infty\le1/(2N)$ each of the three geometric averages has real part at least $\cos(1/2)$. This proves (3) on taking $N=\lfloor1/(2\rho)\rfloor$ for $\rho\le1/2$, changing the constant. Larger radii use total mass at most one. In particular, the proof needs no convergence of grids growing in physical size before the limit.

### A moving momentum cube before taking any limit

Let $X=(1+\log Z_{n/2})/L$, $k=16$ and use the choices of $h,\ell$ above. For every integer $1\le N\le L/1001$, $a\le1/2$, the same cube of momentum radius $1/(2N)$ around **any** center has mass at energies $\ge\epsilon$ bounded by
$$
                   C(D_*)\left((\epsilon N)^{-3}+(XN)^{1/4}\right).    \tag{4}
$$
To see this take $r=2\lceil1+\log Z_{n/2}\rceil$. When $r\le M$ increase $q$ to $\max(q,\sqrt{r/M})$ before the slot count. It only enlarges the upper bound $q^{N_1}$. Equation (2) then costs at most $C[(8kh/s)^{k/4}+((1+\log Z_{n/2})s/n)^{1/4}]$, also valid trivially for $r>M$. Here $M\gtrsim n/s$ throughout the admissible range. The first term sums with the near pairs as in (3). Average the second term using $s\le N/a$ without spatial wrap. When replacing the rightmost powers of the slow input, the squared error $C(kh/n)^2$ is absorbed by the second term if $\epsilon N\ge1$, since $N/L\le XN$. If $\epsilon N<1$ the result is trivial. The same Parseval bound gives (4). Thus at fixed $\epsilon$ for $X\to0$, $N\asymp X^{-1/13}$ gives mass $O_{\epsilon,D_*}(X^{3/13})$ in each moving cube of radius comparable to $X^{1/13}$. No limit-space regularity is used for (4).

### A Wilson sequence that passes while remaining gapless on the tested readings

Take dyadic $m$, $a=1/m$, $n=4\lceil m^2\log m\rceil$, $\beta=m^{16}$. At $u=n/2$ [H37 (1)](heat37.md) gives $\log Z_{n/2}\le C(\log m)^C=o(L)$, since $\beta^{1/3}\gg n$. Therefore (2)–(3) apply to **all** the stated marks there given H37. Yet on this same high endpoint, [TH36 §§3–4](theta36.md), with its D15 and equal-time comparison inputs, exhibits a bounded neutral two-packet reading with positive limiting weight in every $(0,E)$ and centered fixed-increment return ratios tending to one. Its logarithmic-period log heat violates the subvolume power bound. This separates the hypothesis here from GA30.5 on the supplied dynamics itself, conditional on those prior analyses. This endpoint is distinct from the CE37 first crossing. It gives no identification of an interacting continuum.

## 3. Source and checks

Read the eight Büchi and polynomial-value statements and four Fermat-type and exponential statements under [further/statements](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements). For the proof passages the root is [project 05](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/05-szpiro-fueter-polya-faltings-cosets/src/P/DiophantineApplications). In ConsecutiveSquareValues/Corollaries.lean 14–23, 32–55 the second difference fixes the quadratic and the powerful-value bound forces a zero discriminant. FinrankHcount.lean 49–63 and SquareValueTests.lean 45–50 separate a growing height coefficient $J/2-2$ from the exceptional terms. AddGt.lean 10–59 finds one block avoiding the zeros of the extracted square. In ProgressionPerfectPowers/RangeDivisibility.lean 8–42 in a primitive progression with coprime start and step a prime at least the run length can hit at most one factor, and MaxRange.lean 88–101 combines the length and fixed-length bounds. The transferable idea here was to isolate usable slots and pay for the other slots explicitly. No arithmetic premise, integer-valued reading or Lean replay. Search of the local notes and open PRs for diagonal reflection and Wilson, and of the literature on tilted lattice reflection, led back to H16, D17, MC35 and AT37 for the comparisons used here.

[Finite diagnostic](finite38.py) and [log](FINITE38.txt) test the slot count, geometry, phased three-dimensional Parseval step and controls. No empirical premise, independent verification or continuum identification.
