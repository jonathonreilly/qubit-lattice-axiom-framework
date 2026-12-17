# PL42. What an entire distant transverse plane can predict

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead42 and planecheck42. Same-family working argument. Start from [TR42](tensor42.md), [AX42](critic42.md), [FD38](finite38.md), [MC35](matching35.md) and [VM36](matching36.md). There is a finite raw conditioning estimate even without the short heat. Site reflection extends the result to a whole spatial half across all times. Under sublinear short log heat an **unweighted empirical mean on one line** recovers the entire conditional expectation, without prefix fitting or an assumed interchange of space and time in a limit.

## 1. A raw time difference against a distant test

Ordinary isotropic pure Wilson SU(2) in four dimensions with probability Haar and action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace, $\beta>0$. At each cutoff take infinite time first, even spatial period $n$, spacing $a$, $L=na$. Use the actual Perron transform $R$ on the physical stationary space, $H=-a^{-1}\log R$, $Z_j=\operatorname{Tr}R^j$ without any flat projection. All marks are real. Fix one spatial axis $z$. The two remaining spatial coordinates may extend over the full torus in this section.

Let $F,V$ have modulus at most one, with all endpoints in times $[0,h]$ and $z$ intervals of radius $h$ about zero and $y$ respectively, $h\ge1$ integral. Require $F$ gauge invariant. Allow any reading $V$ of the second raw slab, since averaging over vertex gauge transformations preserves its support, bound and pairing with $F$ and its shifts. Do this on finite time circles before fixing any gauge and then pass to the stationary pairing. With $U_0$ time translation let
$$
 A=J^{-1}\sum_{j=1}^J U_0^{2hj},\qquad
 w=(2J+1)h,\qquad 1000w\le s\le |y|_n,\qquad J\ge1
$$
where $|y|_n$ is cyclic distance. For the Perron law $P$,
$$
 |\mathbb E_P[(F-AF)V]|
 \le C\left[\sqrt{w/s}+
                  \sqrt{(1+\log Z_{n/2})s/n}\right].                \tag{1}
$$
In particular (1) bounds the first norm of the raw conditional expectation of $F-AF$ given the whole second slab.

**Proof.** Use even time offsets $t_i$ in $[0,n/4]$. Choose greedily, removing candidates within cyclic distance $s$ of $t_i,t_i+y,t_i-y$ after each choice. This gives $K\ge c n/s$ slots for an absolute $c>0$, since each choice costs at most $C s$ candidates. In either projection $t\pm z$, the two anchors at each time and those of different times are all $s$-separated. For odd $y$ round the second projected level down to an even level, costing at most one in spacing. All products $D_i=U_0^{t_i}[(F-AF)V]$ are inside a common time slab of width at most $n/2$.

For the ordinary $n^4$ torus law $Q$, and each nonempty subset $S$ of slots,
$$
       \left|\mathbb E_Q\prod_{i\in S}D_i\right|
       \le \frac{Z_{n/2}^2}{Z_n}(C_1\sqrt{w/s})^{|S|}.              \tag{2}
$$
Take the $J$ averages inside the expansion. Resolve each $1-U_0^{2hj}$ into a difference along $e_0+e_z$ plus a translated difference along $e_0-e_z$ as in TR42 (5). For a fixed term and either direction use the corresponding two-level diagonal transfer with the closing translation retained. All $2|S|$ individual marks fit slabs of width $4w$ in transfer steps about their projected anchors. The two transverse coordinates are spectators. In particular $V$ is **one** bounded insertion regardless of its transverse area. At the active differences move their own slabs by independent complex displacements of radius $s/8$ in the gap powers, leaving the other slabs fixed. Gaps have real lengths at least $(s-1)/2-4w-s/4$. Reserve dyadic padding $n/(2p)-4w<4w$ with $p$ the largest dyadic $\le n/(8w)$. By [GA30.3](activation30.md), Schatten Hölder and the plain diagonal trace bound of [NT39 §1](tensor39.md), the absolute bound after normalization is $Z_{n/2}^2/Z_n$ times at most $2^{|S|}$ for inactive differences. The reciprocals sum to one by telescoping. The seam can stay in an empty gap. Cauchy on half radii and integration over shifts of length $\le Jh$ cost $Cw/s$ per active difference. Take the geometric mean of the two bounds and sum the $2^{|S|}$ choices. This also treats one slot since its partner is separated.

For $|t|\le1/4$ and $|D_i|\le2$ use $\exp(tD_i)\le(1+tD_i)\exp(Ct^2)$. Expand the product under $Q$ using (2) and $Z_{n/2}^2\ge Z_n$. Jensen on the likelihood, with $D(P\Vert Q)\le\log Z_n$ on this gauge-invariant slab record by TR42 (1), gives
$$
 tK\,\mathbb E_P D_1
 \le 2\log Z_{n/2}+CK(t^2+|t|\sqrt{w/s}).
$$
Time stationarity gave the left side. Optimize the sign and magnitude of $t$, using the trivial bound two if the optimum is too large. This proves (1).

At $a\downarrow0$, $L\to\infty$, $ah$ bounded above and away from zero, $\log Z_{n/2}=o(L)$ and $a|y|_n\to\infty$, (1) has a consequence without short heat. For matched $F$ with prediction $g$ on the time cut write $\nu$ for its limiting reflected spectral measure, using positive-time Gram matching. Then
$$
          \limsup\|\mathbb E[F\mid\text{second slab}]\|_2
                                             \le \sqrt{\nu(\{0\})}. \tag{3}
$$
Take $J$ fixed and $as$ increasing sufficiently slowly. The first-norm error from (1) bounds the squared second-norm error up to a factor two. By TR42 §3,
$\mathbb E|AF|^2\le\int W_J\,d\nu_g+CJ^{-1/2}$ for the cutoff measure, where $0\le W_J(t)\le\min(1,2/(Jah t))$ for $t>0$. This uses the reversed endpoint, also for multi-time marks. Split at a small fixed positive continuity point, take the cutoff limit first, then $J\to\infty$ and then the split point down to zero. This proves (3). A massless simple vacuum can pass (3).

## 2. Resolving the static part on the same cutoff

Assume now
$$
        2au\sim C_*\log L,\quad C_*>0,\quad
        A_L=1+\log Z_{2u}=o(L),\qquad A_L\le L^{\delta+o(1)},
        \quad 0\le\delta\le1.                                      \tag{4}
$$
Use $F$ of bounded physical support in all coordinates as in TR42, enlarging $h$ to bound all widths. No matching rate is needed. Fix $0<E<(3-\delta)/C_*$, set $P_E=1_{[0,E]}(H)$ and $Y=(P_Eg)(X_0)$ on the stationary cut. For the slab in §1,
$$
 \left\|\mathbb E[F-Y\mid\text{second slab}]\right\|_2=o(1)
                       \qquad\text{if }a|y|_n\to\infty .            \tag{5}
$$
Indeed $\|AF-Y\|_2=o(1)$ for a sufficiently slowly diverging $J$. Apply TR42 (6) with its own averaging length $J'=J^2$ and the grid and dilution in §4 there, choosing $J$ slowly enough also for (1). Explicitly put $M=\min(a|y|_n,L/A_L,\log L)$, $J=\lfloor M^{1/16}\rfloor$, $as\sim J^2$ for (1), and use $t=J^2$ in TR42 §4 with $b_x=b_y=2u$, so $t^7A_L/L=o(1)$. This gives $\int_{[0,E]}(1-W_{J'})d\nu_g=o(1)$. For $t\ge J^{-3/2}$, $W_{J'}(t)=O(J^{-1/2})$. Hence the mass from $J^{-3/2}$ to $E$ vanishes. The pairing of $Y$ with $AF$ equals the integral on $[0,E]$ of $J^{-1}\sum_{j=1}^J e^{-2ahjt}$ against $\nu_g$, which differs from $\|Y\|_2^2$ by $o(1)$. The bound for $\|AF\|_2^2$ in §1 gives $\|AF\|_2^2\le\|Y\|_2^2+o(1)$. Use (1) and contractivity to finish (5). TR42 uses centered marks. For a noncentered mark apply it after centering and dividing by two, then restore the constant.

**Spatial shifts.** For translations $U_x$ in any single spatial axis and $a|x|_n=o(L/A_L)$ one has
$$
                        \|U_xY-Y\|_2=o(1).                         \tag{6}
$$
For $G=(1-U_x)F/2$, fit its support in a slab starting at zero along this axis by translating the mark. Take physical $B=ab\to\infty$ with $1+a|x|_n=o(B)$ and $BA_L=o(L)$. Its reflected pair at gap $2b$ has $A_b(G)\le C(|x|_n/b)^2$. To see this, orient $x\ge0$ and start the first original mark at zero in that axis. On a long ordinary time torus denote by $C(m)$ the reflected original correlation with empty lengths $2b+m,n-2h_0-2b-m$, where $h_0$ is its axial width. Then $4A_b(G)=C(0)-2C(x)+C(2x)$. In the spectral basis of the positive axial transfer each term in $C(m)$ is a nonnegative weight (including a squared insertion entry) times $\exp(mr)$ for a log eigenvalue ratio $r$. Zero eigenvalues drop out since both gaps are positive. For $x\le b/4$,
$(1-e^{xr})^2\le C(x/b)^2(e^{br}+e^{-br})$
by the mean value bound. Both $C(\pm b)\le1$ by boundedness. Pass to infinite time.

Use the AX42 appendix on these enlarged marks. They have unchanged transverse and temporal widths. The longitudinal count per row is $\asymp L/B$, the two transverse counts are $\asymp L/\log L$ using gaps $2u$. The divergence term divided by the total count is $O(BA_L/L)$. Thus AX42 (2) for any $0<e<2/C_*$ gives
$$
 \|1_{[0,e]}(H)V(G)\|^2
 \le C\left[(|x|_n/b)^2+BA_L/L+
            e^{aue}\sqrt{A_L B\log^2 L/L^3}\right]=o(1).
$$
Here $V(G)$ is the time-cut prediction, unrelated to the test $V$ in (1). For $E$ larger use TR42 to discard the fixed band from $e$ to $E$ for the *original* word and its translate. This proves (6), uniformly over such a range of shifts by the same choices. Several coordinates follow by telescoping.

## 3. One line instead of a fitted predictor

Suppose $a|y|_n\to\infty$ and $a|y|_n=o(L/A_L)$. In the second slab place $k\to\infty$ translates of $F$ along **one transverse axis**, at any deterministic positions of diverging minimum physical separation and within physical distance $o(L/A_L)$ of the original mark. They exist since $L/A_L\to\infty$. Write $\bar F$ for their arithmetic mean. Then
$$
              \|\bar F-Y\|_2+\|\mathbb E[F\mid\text{second slab}]-Y\|_2
                                  \longrightarrow0.                \tag{7}
$$
Indeed for each distinct pair of translates, (5) on that transverse axis, pairing against the second mark, gives
$\mathbb E F_i F_j=\langle U_{x_i} P_Eg,U_{x_j}P_Eg\rangle+o(1)$.
The right side is $\|Y\|^2+o(1)$ by (6). These errors are uniform by minimum separation, taking a purported worst pair at each cutoff. Only $1/k$ of the pairs are diagonal. Also $\mathbb E\bar F Y=\|Y\|^2+o(1)$ by projection and (6). Expand the square to obtain the first convergence. Since the mean is measurable on the slab, projecting $Y$ there can only decrease its approximation error. Apply (5). Independent signs of means $F_i/2$, doubled before averaging, add at most $4/k$ to the squared error of the first estimate. Reusing coins could add a constant.

Thus a single pair of the original marks at any such separation has covariance tending to the centered zero mass on a matched sequence, by (5)–(6) and TR42. On a total centered matched family, vanishing of these mesoscopic covariances would eliminate every extra vacuum under (4). A shared constant bit is recovered instead of being subtracted away. Together with TR42, simplicity would give the return ratio bound $\exp[-t(3-\delta)/C_*]$ after every limiting wait, for every physical increment $t>0$. This says nothing relative about cutoff vectors of disappearing norm. Neither (4) nor the vanishing covariance has been proved at an interacting matching.

## 4. All times on the opposite half, and moving bands

Let $\theta$ be site reflection through $b$ in the chosen spatial axis, $ab\to\infty$, $b\le n/4$. Let $\mathcal B_b$ include every raw link with both endpoints in $[b,b+n/2]$ in this coordinate, at **all times**. Then
$$
 \|\mathbb E[F-Y\mid\mathcal B_b]\|_2=o(1).                         \tag{8}
$$
Indeed choose $J$ as for (5) at $y=2b$ so that $D=F-AF=F-Y+o_{L^2}(1)$. Reflection commutes with the time transfer and the projection, so $\theta Y$ is also in the cut band. Thus $\mathbb E[(F-Y)\theta Y]=0$, and $\mathbb E[(F-Y)\theta F]=o(1)$ by (5). Hence $\mathbb E[D\theta D]=o(1)$. Although $Y$ may have global spatial support, $D$ is in the required spatial half. Site reflection positivity as in AX42 §1 gives for any real cylinder $V$ on the opposite half
$$
 |\mathbb E DV|^2\le\mathbb E[D\theta D]\mathbb E[V\theta V]
                            \le o(1)\|V\|_2^2 .
$$
Use density, then replace $D$ in the pairing. If also $ab=o(L/A_L)$, place the line mean of (7) at $2b$ to obtain (7) with $\mathcal B_b$ as the conditioning field. The original premise $F$ supported within the first half holds eventually.

For (8) alone, on matched sequences, just $\log Z_{n/2}=o(L)$ suffices **if the band is allowed to shrink**. Use continuity points $E_L\downarrow0$ so slowly that $\nu_g([0,E_L])\to\nu(\{0\})$, set $Y=1_{[0,E_L]}(H)g(X_0)$ and choose $J\to\infty$ with $JE_L\to0$ sufficiently slowly for (1) to vanish. Then $\mathbb E[AF\,Y]=\|Y\|^2+o(1)$ and the proof of (3) gives $\limsup\|AF\|_2^2\le\nu(\{0\})$. This proves the required $L^2$ approximation and (5) at $2b$, hence (8) and (3) on the entire opposite half. No conclusion about a fixed positive band follows in this variant.

Return to (4) and fixed $E$. Write $T_L=L/A_L$. Then
$$
 \int_{[0,E]}(1-e^{-2a\ell t'})\,d\nu_g(t')=o(1)
       \quad\text{for every integer lag }\ell\ge h,\ a\ell=o(T_L).    \tag{9}
$$
In (1) use that lag for the slab width, $J=1$, and choose $s=y$ with $a\ell=o(as)$, $as=o(T_L)$. The error vanishes by monotonicity of heat. Take $V=\bar F$ as in (7) on this line. The right member of (7) is available for the *original* narrower slab, so we may substitute $Y$ for $V$ at cost $o(1)$ and compute the pairing by time transfer. This proves (9). In particular
$$
 \nu_g([\epsilon_L,E])=o(1)\quad\text{whenever }\epsilon_L T_L\to\infty .
                                                                    \tag{10}
$$
Use $\ell=\max(h,\lceil 1/(a\epsilon_L)\rceil)$. Equivalently the band is tight in energy units $1/T_L$, by a subsequence argument. This gives $\|Y(X_\tau)-Y(X_0)\|_2=o(1)$ for all $a|\tau|=o(T_L)$ by stationarity and the spectral formula, writing $Y$ also for its slice function. Neither (9) nor (10) bounds relative errors on disappearing projections.

**Feeding later heat into the window.** Suppose (10) has been obtained with scale $S_L\to\infty$, initially $S_L=T_L$. Let $2u\le 2v\le n/2$, $av=O(S_L)$ and put $D_L=1+\log Z_{2v}$, $S'_L=L/D_L$. Then (6), (7), the recovery statement following (8), and (9)–(10) hold with scale $S'_L$ in place of $T_L$.

Indeed take $a|x|_n=o(S'_L)$ and $1+a|x|_n=o(B)$, $B=o(S'_L)$ in the proof of (6). Apply AX42 (2) on **one** line with time gap $v$, $N\asymp L/B$ and energy $K/S_L$ for any fixed $K>0$. Its propagation factor is bounded in $L$, and $I/N=O(BD_L/L)=o(1)$. The axial reflected difference still tends to zero. This treats the band up to $K/S_L$. The remaining mass through $E$ tends to zero in the successive limits $L\to\infty$ (limsup) and $K\to\infty$ by tightness of the original band for $F$, also bounding the translate. This proves (6) at the new scale. Reuse (5) unchanged and then (7)–(9), now with $1+\log Z_{n/2}\le D_L$. Any fixed finite number of these improvements is allowed. No uniform estimate over infinitely many repetitions has been shown.

For example if $Z_{2v}=O(1)$ at one such step, (10) reaches scale $L$. If also $Z_{n/2}\to1$, the band of each centered mark then vanishes. For fixed $K$, any positive cutoff eigenvalue of $H$ at most $K/L$ would contribute at least $e^{-K/2}$ to $Z_{n/2}-1$, and the cutoff vacuum is simple. Use tightness to remove the rest. Under total matching this would imply uniqueness along with the positive edge. A large multiplicity whose log stays comparable to $A_L$ up to times of order $L/A_L$ can block the improvement. Large-period heat alone does not supply the intermediate bound.

## 5. Discrimination and verification

For a common binary Markov coordinate of physical decay rate $1/\sqrt{\log L}$, log heat tends to zero at (4) although the matched variable is static. Every contemporaneous row sees the same bit. This is a non-Wilson process. It fails (1) at physical lag of order $\sqrt{\log L}$ against a remote copy, so (9) does not apply. An exactly static common bit has zero difference at every lag. A gapless oscillator gas in three dimensions fails (4), as in [LF42 §3](lift42.md). On the conditional large-$\beta$ Wilson example of [FD38 §2](finite38.md), (3) applies on its named inputs while a surviving gapless signal forces failure of (4) on those inputs. The low-complexity field of AX42 §4 has fixed local clustering and a simple generated vacuum but violates the sublinear condition in (4). A gapped field with a local reading missing an independent static bit cannot test that bit. The test concerns the specified total family only.

The spectral obstruction to iteration can be made explicit. With $D=\sqrt L$ take one vacuum and $\lfloor e^D\rfloor$ levels at $4D/L$. Then $\log Z$ at physical length $\log L$ is $D-o(1)$, at $L/(1+D)$ it is $D-4+o(1)$, and at $L/2$ it tends to zero. Every fixed number of updates can leave scale of order $\sqrt L$. The script uses the continuous multiplicity $e^D$ for these log values. This tests only direct spectral inference, without Wilson locality.

For the coin diagnostic take a common fair bit $B$ and distinct independent fair bits $I_i$, all in $\{-1,1\}$, with $F_i=(B+I_i)/2$. The raw line mean has risk $1/(4k)$ against $B/2$. Independent doubled signs add $7/(2k)$. Reusing the same uniform threshold for all signs adds another $11(k-1)/(4k)$, corrected from an initial failed diagnostic guess of $3(k-1)/k$. Indeed conditional on $B=1$, the conditional mean of a doubled sign in the four threshold cells is $2,2,0,-2$, of variance $11/4$ across cells. The common bit, rare overlap and multiplicity examples test different implications.

For a fixed cutoff and an exact draw of a history, $\bar F^2\in[0,1]$. The average over $m$ independent histories estimates its mean with RMS error at most $1/(2\sqrt m)$. This does not multiply the number of independent histories by the row length. Centering is assumed known, or one can use half the squared difference of means from two independent histories. No efficient exact sampler or convergence rate in the cutoff is asserted.

Searched main and open PRs on Wilson ergodic average and empirical Wilson vacuum, and the literature on Wilson reflection and estimates on repeated sites. No directly used new result. Compare E. T. Tomboulis and L. G. Yaffe, [p. 327, (4.6)–(4.7)](https://scispace.com/pdf/finite-temperature-su-2-lattice-gauge-theory-530spmhqyk.pdf#page=15), through a third-party rendering, for a different repeated-reflection bound in a cluster expansion. No such convergence assumption is made here. The common sample and separate auxiliary choices in [TR42](tensor42.md) carry over. Here the time origin of both members of each pair must be shared, and the two projections must admit the same list of usable slots. No arithmetic assumption.

[Diagnostic](plane42.py) and [log](PLANE42.txt) test geometry and the limiting inference only. Next try to bound the raw second moment of a line mean by a uniform source response at the same physical scale, checking both the common bit and a massless field before using such a bound.
