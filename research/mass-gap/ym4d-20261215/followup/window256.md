# WV256. The thermal zero plane from finitely many auxiliary Wilson cubes

29 December 2026 UTC. Working proof on [AV255 (1),(5)](angular255.md), [SG194 (3)](sg194.md), [MV196 (1),(2)](match196.md) and the axial comparison in [TV195 (1)](thermal195.md). Same-family review and [finite diagnostics](window256.py) only. No independent or formal verification.

## 1. Result and scales

Use ordinary isotropic pure Wilson SU(2) in four dimensions, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per face. Use one arbitrary $0<\beta=\beta_m<\infty$ at all sizes in the same comparison. Let $m\to\infty$ be dyadic inverse spacing. For spatial side $n$ let $R_n$ be the full time transfer, temporal gauge integration and both spatial half actions included, divided by its own Perron root $\lambda_n$. Write
$$
 Z_t(n)=\operatorname{Tr}R_n^t,\quad G_t(n)=\log Z_t(n),\quad
 P_n=n^{-3}\log\lambda_n,\quad p_n=P_n+n^{-4}G_n(n).
$$
Thus $p_n$ is the ordinary four-cube log partition per site. Denote bulk pressure at this coupling by $P_\infty$. Order the eigenvalues $r_i(n)$ with multiplicity, $r_0=1$.

Here dyadic means a power of two. Take dyadic $b$ with $m=o(b)$. Fix $1<K<2$ and $a=-\log(K-1)$. Take fixed integers $J<L$ with
$$
 J\ge\max(64,(256/a)^2),\qquad a\log(L/J)>15\log K .
$$
Suppose eventually
$$
 \boxed{\quad Z_{n/2}(n)\le K \qquad(n=jb,\ J\le j\le L).\quad}           \tag{1}
$$
This is a finite list independent of cutoff, potentially very large. Only the auxiliary cubes are tested. For every pair of even sides $s,H$ with $b=o(\min(s,H))$, take the **unselected ordinary** rectangle $(H,s,s,s)$ or the stationary cylinder at spatial side $s$, with infinite time first. These include $s=H=m^{12}$ if $b=o(m^{12})$. Neither a bound on $Z_{s/2}(s)$ nor convergence of any trace to one is assumed.

There is one auxiliary $n$ in (1), independent of the original rectangle and the mark, such that for each fixed dyadic integer $h\ge1$, for real gauge-invariant marks $|F|\le1$ of widths at most $\ell=hm$, with $\tau$ translating in time by $\ell$,
$$
 \lim_{M\to\infty}\limsup_m\sup_F
 \left\|M^{-1}\sum_{i=1}^M\tau^i F-E_{n,\mathrm{st}}F\right\|_2=0 .        \tag{2}
$$
The chosen index may depend on $m$. The raw norm is under either original law. Hence the centered exact time-zero projection at this stride vanishes in the limit, and all these laws agree locally up to vanishing total variation on gauge-invariant observations, including fixed separated products. On a total bounded buffered match with constants this gives a simple vacuum. Section 4 distinguishes the additional input for the positive physical edge.

## 2. Choosing one side by the entropy of its excited states

Set
$$
 C_n=n^4(P_n-P_\infty),\quad F_n=n^4(p_n-P_\infty)=C_n+G_n(n),\quad
 \gamma_n=-n\log r_1(n).
$$
Monotonicity and TV195 (1) at equal short sides give $0\le C_n\le F_n\le15\log K$. We will select one of the sides in (1) with
$$
             \gamma_n\ \ge\ -\log(Z_n(n)-1)\ \ge\ C_n+a/2 .              \tag{3}
$$

Write $x_i=r_i(n)^{n/2}$ for $i>0$, $u=\sum x_i^2$, $v=\sum x_i\le K-1$. Denote by $H_n$ the entropy of $(1,x_1^2,x_2^2,\ldots)/(1+u)$. Zero terms are omitted. If $u=0$ selection is immediate. Jensen on the **conditional excited weights** $x_i^2/u$ gives
$$
 H_n-G_n(n)=\frac{2\sum x_i^2\log(1/x_i)}{1+u}
 \le\frac{2u}{1+u}\log(v/u)\le-\log u-a\le\gamma_n-a .                 \tag{4}
$$
Here $u\le v^2<1$ and $v\ge u$. The full entropy need not be below $\log2$, as two excited $x_i=0.495$ show. The log trace subtracted in the pressure uses exactly this same spectrum.

We need a one-sided derivative on a changing cube. Write $P(t,y)$ for the log partition per site with time length $t$ and three spectator lengths $y$. At integer periods it is nondecreasing and convex separately in the reciprocal lengths in the secant sense, by the positive transfer in each axis. This also follows from the perspective of log sum exp. Only with spectators fixed at $(n,n,n)$ interpolate the trace in real time. For $3n/4\le t\le n$,
$$
 P(t,n^3)=P_n+G_t(n)/(tn^3),\quad
 \partial_t P(n,n^3)=-H_n/n^5,\qquad
 |\partial_t^2P(t,n^3)|\le 48/n^6 .
$$
Here $n^3$ in a spectator argument means the triple. Indeed $\sum_i(-n\log r_i)^k r_i^t\le2(4k/e)^k$ for $k=1,2$ by (1). Use $Z_t\ge1$, $G_t\le\log 2$, and bound the second log derivative by the uncentered second moment. Also $H_n\le2\log K$ by Jensen on all the weights against their inverse square roots.

Put $d=b/n\le1/64$ and $l=\lfloor\sqrt{bn}\rfloor$. For mixed spectators $y$ with each length $n$ or $n+b$, the comparison of [LF43 §1](lift43.md) gives
$$
 0\le p_n-P(n,y)\le
 \frac{2\log K}{n^4}\big((1+d)^3-1\big)\le6d/n^4 .
$$
Each lengthening costs at most $d$ times the accumulated drop plus $d[P(n/2,n^3)-p_n]$, by the secant at $n/2,n$ and monotonicity in the other axes. The bracket is $(2G_{n/2}(n)-G_n(n))/n^4$. Bound one step in the fourth axis by
$$
 \begin{split}
 P(n,y)-P(n+b,y)
 &\le\frac{b(n-l)}{l(n+b)}[P(n-l,n^3)-p_n+p_n-P(n,y)]\\
 &\le \frac b{n^5}\left(H_n+32\sqrt d\right).
 \end{split}
$$
Use $l\ge(7/8)\sqrt{bn}$ for large $m$. In the first line we enlarged $P(n-l,y)$ by shortening its spectators. No derivative identity on a nonintegral four-cube is used. Telescope the four lengthenings and multiply by $(n+b)^4$. Since $F_n\ge0$ and $(1+d)^4\le1+5d$,
$$
 F_{n+b}-F_n\ge4d(F_n-H_n-64\sqrt d).                                 \tag{5}
$$
If $-\log u-C_n<a/2$ at every starting side, (4) gives $F_n-H_n>a/2$. Then (5) increases $F_n$ by at least $a/j$ per step. Summing from $J$ through $L-1$ contradicts the upper $15\log K$. This proves (3).

## 3. Excluding a rare thermal plateau

For this step it suffices to have one $n=jb$ from a fixed finite list with bounded $Z_{n/2}(n)$ and $\liminf(\gamma_n-C_n)>0$. In particular $\gamma_n$ stays positive and $C_n$ is bounded by TV195. For a single side a sufficient condition is $(K-1)K^7<1$ by $C_n\le14\log K$ and $\gamma_n\ge-2\log(K-1)$. No event is selected in the law being matched.

On the **compact ordinary** $n^4$ cube use stride $\ell'=j\ell$ and pad the marked slab to this width. The proof of AV255 (1) uses only an even stride, a diverging dyadic side/stride ratio and bounded half-period heat for its punctured strip. Here $n/\ell'=b/\ell$ is dyadic. Every dyadic subdivision used there is exact and the final $1/8$ shift is integral. Thus every consecutive average of $N\to\infty$ translates at stride $\ell'$ differs by $o(1)$ in raw second norm from the projection onto frequency zero at this stride. Split the geometric multiplier into the punctured strip and its complement, where its modulus is $O(1/(N\xi))$ at angular distance at least $\xi$. For stride $\ell$, split the average into the $j$ residue classes and average their projections. The result differs by $o(1)$ from $V$, the invariant projection under $\tau$, since averaging those $j$ phases kills all nontrivial $j$th roots of unity. This works for any starting shift by a multiple of $\ell$, and also in the iterated order $m\to\infty$ then $N\to\infty$.

On the **compact stationary** cylinder, $1-r_1(n)^{n/8}$ is bounded below. Hence AV255 (5) gives
$$
 \lim_{M\to\infty}\limsup_m\|R_n^{M\ell'}v_F\|=0,\qquad
 v_F=K_F\Omega_n-(E_{n,\mathrm{st}}F)\Omega_n ,
$$
where $K_F$ uses the padded slab in Perron units. Indeed the $M$th power is bounded spectrally by the average of powers one through $M$, and the difference factor in AV255 is bounded below off the Perron line. At lag $k\ell\ge(M+1)\ell'$ the stationary centered covariance is bounded in modulus by $2\|R_n^{M\ell'}v_F\|$, using the opposite endpoint vector and the remaining gap. Thus the variance of an $N$-term average at the original stride vanishes on this stationary cylinder. The shorter lags cost $O(j(M+1)/N)$.

**Transfer only agreements.** Put $w=n/8$, eventually a multiple of $\ell$. In consecutive slabs of width $w$ form $Y_i$ by averaging all consecutive stride-$\ell$ translates trimmed by a stride at each end to fit strictly. Start the first slab at zero. On $n^4$, $Y_i$ and $Y_{i+1}$ agree up to $o(1)$ in second norm because both approximate $V$. The same holds for $Y_0$ and an initial $M$-term average as in (2), in the iterated order. Each pair fits in one strict $n/2$ box in all four directions for large cutoffs.

These **pairwise** agreements pass to the original $(H,s,s,s)$ by [SG194 (3)](sg194.md), applied separately to each record. Its relative entropy with respect to the compact law is at most
$$
 (1+o(1))n^4[p_n-P(H,s^3)]\le(1+o(1))F_n=O(1).
$$
Indeed each rounding factor tends to one. For any disagreement event of compact probability $p\to0$, the original probability is at most $(D_{\rm KL}+\log2)/\log(1/p)$ with absolute continuity when $p=0$. Boundedness gives the second-norm assertion, also in the iterated order. No lower on a rare compact probability or entropy estimate on a growing string is required.

If $Y_0-E_{n,\mathrm{st}}F$ fails to vanish in the original second norm, boundedness gives a subsequence, $\epsilon,p_*>0$ and
$$
 U=\{|Y_0-E_{n,\mathrm{st}}F|>\epsilon\},\quad
 P_{H,s}\left(\bigcap_{i=0}^{q-1}\tau^{iw/\ell}U\right)\ge p_*,\qquad
 B=P_{n,\mathrm{st}}(U)\to0 .                                            \tag{6}
$$
The lower holds eventually for every fixed $q$, with the same $p_*$, using a $2\epsilon$ deviation in the first cell and the finitely many successive agreements. Translation invariance moves each pair into the comparison box.

On stationary compact rows set $K_U f(x)=E[1_U f(X_w)\mid X_0=x]$ and $\kappa=\|K_U\|$. Apply MV196 (2) with reserve $H_0=n$, bad event $U^c$ and penalty tending to infinity at fixed cutoff. Kernel convergence holds by Hilbert–Schmidt domination. With $A=2\lfloor(H-n)/(2qw)\rfloor$ and $\rho=(s/(n\lfloor s/n\rfloor))^3$, it gives
$$
 -\log\kappa\le
 \frac{\rho H n^3[P(H,n^3)-P(H,s^3)]+G_n(n)-G_H(n)}{Aq}
 -\frac8q\log p_* \le C_n/8+o(1)-\frac8q\log p_* .                         \tag{7}
$$
Use $P(H,s^3)\ge P_\infty$, $G_H(n)\le G_n(n)=O(1)$ and $Aqw/H\to1$. The probability cost of even a very rare sector disappears by letting $q\to\infty$ **after** the cutoff limit.

For nonnegative unit singular vectors $f,g$ of this positive-kernel operator write $u_f=\langle1,f\rangle$, $u_g=\langle1,g\rangle$ in stationary second norm. Then $\kappa u_f,\kappa u_g\le\sqrt B$ by Cauchy on the marked path. For $z=r_1(n)^w$,
$$
 \kappa\le\langle f,R_n^wg\rangle
 \le u_fu_g+z\sqrt{(1-u_f^2)(1-u_g^2)}
 \le z+(1-z)B/\kappa^2 .                                               \tag{8}
$$
Here $R_n$ is conjugated to stationary rows. Only the nonnegative pair uses pointwise domination. There is no signed operator-order inference. Along a subsequence with $C_n\to C$, (7) gives $\liminf\kappa\ge e^{-C/8}>0$, whereas (6),(8) give $\limsup\kappa\le\limsup e^{-\gamma_n/8}<e^{-C/8}$. This removes the thermal plateau.

The initial-average comparison now proves (2). All steps allow cutoff-dependent marks. For infinite time first, take the finite-circle limit at fixed cutoff and spatial side on the bounded local records. Equivalently any violating stationary sequence can be approximated by arbitrarily long even circles at each cutoff by the simple Perron top and trace convergence. One may also take spatial limits of these periodic laws first wherever the relevant local expectations converge, by the same diagonal argument. No statement about arbitrary selected boundary conditions follows.

## 4. Which loss follows, and which remains open

By taking expectations in (2), all indicated laws agree locally with the stationary $n$ comparison. The raw average norm dominates its reflected norm by Cauchy. On any matched strongly continuous positive-time semigroup, fixed $M$ passes to the limit by the reflected Grams at the corresponding fixed positive delays and the means. Use a fixed positive buffer. A time average acts as the identity on every invariant vector, so the centered invariant projections vanish. Totality with constants proves simplicity. This only concerns the matched space.

For an edge take, at the **same** tuning, one more even spatial side $s'$ divisible by 16 with $b=o(s')$, $S'=s'/m\to\infty$. It suffices that
$$
 G_B(s')\le (S')^{\delta+o(1)},\quad B/m\sim C_*\log S',\quad
 2\mid B,\quad 0\le\delta<3,\qquad m\ge(S')^{\delta+\epsilon}             \tag{9}
$$
with fixed $C_*,\epsilon>0$. Indeed the two later bounds in [UF255 (1)](fold255.md) follow by monotonicity. Apply that argument on the ordinary $(s')^4$ cube. All fixed positive-time reflected products transfer by (2), so the conclusion holds on the original match even for much larger sides or stationary time. For example take $b/m$ dyadic of order $\log m$ and $S'$ dyadic of order $(\log m)^2$ along the given sequence. At faster growth one can retain both later UF255 inputs explicitly in place of the final size restriction. On a total match the norm ratio over every further $t>0$ after every wait on the vacuum complement is then at most $e^{-(3-\delta)t/C_*}$ for nonzero denominators. Neither this argument nor the heat tests exclude a finite-cutoff mode disappearing from the completion.

For nontriviality a strictly positive limiting difference between two separated returns of one bounded word on the selected stationary $n$ transfers as one bounded local mark. Under matching this would give nonzero positive-energy weight. No such interacting difference, total construction or logarithmic tuning has been proved.

Three tests of failure are useful.

* An isotropic diagonal two-phase model with partition $1+e^{-c\,\mathrm{Vol}/s^4}$, $c>0$, has $Z_{n/2}(n)=1+e^{-c(n/s)^4/2}$. It clears some strict threshold below two on every fixed range $\epsilon s\le n\le s$, yet its original ordinary cube keeps a static label of probability $1/(1+e^c)$. This model has hard superselection and fails (1) at $n=o(s)$. Rarity alone cannot excuse a second plateau.
* With row transfer $rI+(1-r)\Pi_\pi$, $\pi(1)=p\downarrow0$, $r=e^{-c/n}$, take the event that both endpoints of a width $w=n/8$ are 1. Then $\kappa=z+(1-z)p$, $z=e^{-c/8}$, $B=p\kappa$. Thus $B\to0$ can coexist with $\kappa\to z>0$. The spectral term in (8) matters even for the rarest events.
* Independent signs with energies $8\pi |j|/S$, $0<|j|_\infty\le S$, $S=n/m$ or $S'$, satisfy the late heat bound for some $K<2$ by the exponential shell sum in AV255 §4. At (9) the inner cube $0<|j|_\infty\le S'/[80(C_*+1)\log S']$ instead costs at least a constant times $(S'/\log S')^3$ in log heat. Its slowest sign has norm ratio $e^{-8\pi/S'}$ over one further physical unit after any wait. Adding fixed mass $g>3/C_*$ makes (9) hold, and a static sign alone fails (1) by equality. These are numerical heat controls, without Wilson geometric claims.

**Decision.** Retain (1) for transferring local laws before taking the edge limit. Seek a uniform bound on the unselected *compact* heat excess below one at these finitely many sides and the separate subcubic upper (9). A failure of the former need not disprove uniqueness. Test (3) directly in that case. The massless comparison rules out promoting the late bound to a physical loss. The full relative cutoff loss including vanishing overlaps, interacting matching and other compact simple groups remain open.

[Sources and replication costs](sources256w.md). [Finite diagnostics](window256.py) test the entropy, discrete pressure, rare label and thermal controls. The comparisons and angular inputs remain working arguments.
