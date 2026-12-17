# PX51. Three diagonal reflections remove a spatial prefix at positive energy

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead51 with same-family adversarial readings by criticcone51 and criticslab51. Working proof, no empirical premise, no formal or independent verification. Starting at [MA51](match51.md). The new point is to allow **arbitrary bounded marks of fixed physical time width**, including the original buffered MC35 reading. There is no time-zero algebra, thin-mark approximation, continuous rotation covariance or real-time commutation assumption in this argument.

## 1. The two volumes

Use the ordinary isotropic pure Wilson SU(2) action in four dimensions, half trace and probability Haar. Keep each positive coupling unchanged on every volume and period at that cutoff. Take stationary time first on the original periodic spatial cube of even side $n$. Write $R$ for the physical transfer in stationary coordinates divided by its true Perron top, $H=-m\log R$, and $Z_i(s)$ for the trace of the $i$-step physical transfer on the side $s$ cube, divided by its **own** Perron power. Use $a=1/m$, $m$ dyadic tending to infinity, $L=n/m\to\infty$. Suppose
$$
 D_0=1+\log Z_{n/2}(n)=o(L),\qquad
 R_0=\log\min(m,L/D_0).
$$
Take even auxiliary side $s\le n$, $S=s/m\to\infty$ with
$$
                   S^2\le R_0 .                                    \tag{1}
$$
This slow growth is deliberate. A second version below takes the cutoff limit first with $S$ fixed. In both cases the original stationary law is the law of every mark.

Take **any** sequence of real gauge-invariant marks $|F|\le1$ with all link endpoints in a fixed physical spatial box and times in $[b,W-b]$, where $W$ is a fixed positive integer and $b>0$ fixed. Let $f=V(F)$ be its initial-slice prediction. For fixed $E>0$ take smooth $0\le\chi\le1$ compactly supported in $(0,E)$. For each $\sigma>0$, uniformly at the support bounds, at sufficiently large cutoffs
$$
 \boxed{\quad
  \langle f,\chi(H)f\rangle\ge\sigma
  \quad\Longrightarrow\quad
  \log Z_j(s)\ge c_\sigma (S/\log S)^3 e^{-ET},
  \qquad T=j/m,\quad 2\le j\le s/16,\quad j\text{ even}.
 \quad}                                                            \tag{2}
$$
One may first delay a mark by $\lceil mb\rceil$ steps. The cost in squared weight on this band is at most a factor $\exp(2E\lceil mb\rceil/m)$. Complex marks reduce to real and imaginary parts since the transfer is real. Set the filtered multiplier to zero at any null spectrum of $R$.

In particular the power range for the auxiliary log heat is now **every** $\delta<3$, subject to (1) and the original long heat. This extends the two-string test [MX46 (4)](mixcritic46.md) in the power of the short heat, at a price in the relative sizes and with a different long-heat hypothesis. It does not extend the range of volumes of [RR46 (1)–(2)](rows46.md). The auxiliary heat **upper** on the original calibration is open.

## 2. Reflection on the original stationary field

For bounded real gauge-invariant functions on boxes of diameter $\le C S m$ in lattice units, use a lattice reflection $\Theta$ in a plane $t+x_i=c$, $c$ integral. If $A,B$ have modulus at most one on the negative and positive sides respectively, including all endpoints, then
$$
              |\mathbb E AB|^2\le\mathbb E (\Theta B)B+C'\epsilon,
   \qquad \epsilon=\sqrt{S D_0/L}\le e^{-R_0/3}.                    \tag{3}
$$
We only need boxes within $O(Sm)$ of the cut. Expectations here are stationary. The stationary cylinder need not have exact diagonal reflection symmetry at finite $n$.

Here are the uniformity details of [AD48 §§2–3](adverse48.md) with [MAT50 §2](mat50.md). For a unit odd mark in a symmetric slab, or a reflected product of a unit half-slab mark, take a common even width $w\asymp Sm$ in two-level diagonal steps, sufficiently large to cover the supports. Use $N_0=\lfloor n/(64w)\rfloor\asymp L/S$ normal translates at pitch $4w$ steps. All supports fit in a common time half of the ordinary $n^4$ torus. There are $n/2$ normal steps, the largest dyadic Schatten exponent $p$ below or equal to $n/(2w)$ is comparable to $L/S$, and all pads are shorter than $w$. Take the true closing translation in the trace. The ratio of plain diagonal trace to actual partition is at most $Z_{n/2}(n)^2/Z_n(n)$ by AD48. The odd and negative reflected-product tails of the average under stationary time are therefore at most
$$
             \min(1,C Z_{n/2}(n)e^{-cN_0 u^2}),\qquad 0<u\le1.
$$
Indeed the skew-adjoint padded odd insertion gives the factor $\exp(N_0 t^2)$ in the product tilt. For the lower tail of the reflected product the padded positive square gives at most $(1+t^p)^{N_0/p}\le2$ for $0\le t\le1/2$. Use [TR42 (1)](tensor42.md) on the event, as in MAT50 (4). No constant here needs a fixed bound on $S$, only the displayed placements. Translation invariance identifies each mean with the mean of the average. Integrating gives errors $O(\epsilon)$ in reflection invariance and positivity. Translations and a coordinate sign change give the stated offset and sign of the cuts. In the symmetric part of the reflected Gram matrix on $\Theta A,B$ the smallest eigenvalue is $\ge-C\epsilon$ by applying positivity to a real linear combination and using its sup norm. The off-diagonal entry differs from $\mathbb E AB$ by $O(\epsilon)$ by invariance. Add $C\epsilon I$ and use the determinant and the unit bound for the other diagonal. This proves (3).

## 3. Isolating the one unreflected mark

Place translates in a Cartesian spatial grid of pitch $D=\kappa\log S$ in physical units, rounded to the nearest lattice step. The fixed $\kappa$ will be large depending only on the support. Put $N\asymp (S/D)^3$ grid points in a cube of side $S/4$. Work at one site, translated to the origin. Order the sites lexicographically in $x,y,z$. At earlier sites take marks supported in $[-W,0]$ in time. Let $B$ be a product of three real unit-bounded functions, one of each group of earlier sites (empty groups allowed). Group one has $x<0$, group two $x=0,y<0$, group three $x=y=0,z<0$, in terms of their centers. Let
$$
 C_B(u)=\mathbb E[B\, U_0^{mu} F],\qquad
                    |u|\le d=D/65536 ,
$$
for real lattice times $u$ in physical units.

For a finite list of such times $u_i$ and real coefficients with $\sum|c_i|\le1$, $\sum c_i u_i^j=0$ for $0\le j<k$, put $G=\sum c_i U_0^{mu_i}F$. Then
$$
          |\mathbb E B G|^8 \ \le\ C(2^{-12 k}+\epsilon).          \tag{4}
$$

Use (3) three times at the cuts
$$
        t+x=-D/8,\qquad t+y=-D/4,\qquad t+z=-D/2 ,
$$
rounded to integral lattice levels. At the first cut discard the group with $x<0$. Everything retained has central $x=0$ and is on the positive side. Multiply the retained part by its reflected copy as on the right of (3). At the second cut discard the second group and its previous image. All other factors and images are strictly on its positive side. At the third discard the last prefix group and its images. Indeed a reflection in $t+x_i=-a_i$ sends the time to $-a_i-x_i$ and leaves all later spatial coordinates alone. Before the next reflection every time is either in the original interval enlarged by $d$ or within a fixed support error of the negative offset of its **last** reflection. The strict gaps grow linearly in $D$. Every product has modulus $\le1$ and diameter $O(Sm)$ in lattice units, so iterating costs $O(\epsilon)$ after taking the eighth power.

The remaining product has eight images of $G$. Only the original has times near zero. **Freeze the other seven factors as they are.** They lie at times $\le-D/8+O(1)$, including every shift in their sums. The correlation against a translate of the original $F$ is the restriction of a holomorphic function of $u$ bounded by one on $|u|\le D/16$. Cut in the empty time gap and use the stationary transfer with exponent shifted by $mu$. Both predictions have norm at most one and the real gap stays positive. No time regularity of an individual raw mark is required. Taylor expansion and the cancellations cost at most $2(16d/D)^k$. This proves (4). The eighth root leaves exponential decay in $k$. Reflecting in three purely spatial planes would leave all eight images at overlapping times.

## 4. Analytic approximation and the cost of the whole prefix

There is a real polynomial $P_B$ bounded by a universal constant on $|z|\le d/4$ approximating $C_B$ at **all real lattice points** of $[-d,d]$ to $C e^{-c R_0}$. To see this, take each degree $k-1$, $1\le k\le K=\lfloor R_0/100\rfloor$. By finite-dimensional sup-norm duality the best error on the grid is the supremum over precisely the annihilating coefficients of (4). Thus it is $\le C 2^{-3k/2}$ in this range. Choose approximants at every degree, ending with $P_B$. Their consecutive differences have the same bound with adjusted constant. The bound passes from grid to full interval with factor two for large cutoffs. Indeed the derivative of a degree $k$ polynomial with real-interval maximum $M$ is $\le C k^3 M/d$ by its Chebyshev expansion (coefficients at most $2M$, derivative of $T_i$ at most $i^2$ on $[-1,1]$). The nearest grid point is within $1/m$ and $K^3/(dm)=o(1)$. On $|z|\le d/4$ the recurrence gives $|T_i(z/d)|\le 2^i$. Summing the bounds for the consecutive differences, and the bounded degree-zero term, proves the claim.

At each site draw a private sign with conditional mean the corresponding $F_i$. Let $p_i$ be the conditional mean of the current sign given all previous signs in the actual joint law. Write $P$ for this bounded prefix function averaged over its private coins at fixed field. Write $\theta$ for time reflection about zero. Thus $C(u)=\mathbb E[(\theta P)U_0^{mu} F_i]$ has an approximating polynomial $P_*$ with
$$
 \log^+ \sup_{|z|\le d/4}|P_*(z)|\le C(1+M),\qquad
 |C(u)-P_*(u)|\le C e^{CM-cR_0},\qquad M=O((S/D)^2).                \tag{5}
$$
Expand the bounded function in Walsh monomials of **only the earlier signs with the same $x$** before integrating out the coins. Each coefficient is now a function of the first group, bounded by one, and there are at most $2^M$ terms. After taking the coin averages and reflecting, each term is exactly a product as in §3. This saving by criticcone51 is why the exponent of $S$ in (1) can be two. No factorization of the underlying marks enters this estimate.

We need an estimate independent of the number of prefix outcomes on a growing part of the imaginary axis. Put $f_i=V(F_i)$, $p=V(P)$, $f_i^-=V(U_0^{mW}\theta F_i)$ and $p^-=V(U_0^{mW}\theta P)$. These four predictions all have at least the time buffer $b$. The actual chronological functions are
$$
  C_+(z)=\langle p,e^{-zH} f_i\rangle,\qquad
  C_-(z)=\langle f_i^-,e^{(z+2W)H}p^-\rangle .                       \tag{6}
$$
They equal $C$ at lattice points for $z>0$ and $z<-2W$, respectively. The latter expression uses the order after moving $F_i$ to the earlier side. Both functions have modulus at most one for $\Re z\ge-b/2$ and $\Re(-z-2W)\ge-b/2$, respectively, since the buffers can be used in the two vectors. Use the physical positive transfer spectrum, with any null space removed by positive buffers.

Here are the continuation details. Put $r=d/16$, $b_0=b/4$. In the coordinate $\zeta=z$ for $C_+$, or $\zeta=-2W-z$ for $C_-$, the error $P_*-C_\pm$ is bounded by $e^{C(1+M)}$ on the rectangles used next. They fit in the disk of (5) for large $S$. On the real segment $[r,3r]$ the error is $\le e^{C(1+M)-cR_0}$, by (5) and the Cauchy derivative bound $C e^{C(1+M)}/r$ to move at most $1/m$ to the mesh. The reflected real grid is unchanged since $mW$ is integral.

With $\zeta=x+iy$, on $[r,3r]\times[0,r]$ compare the log error with its upper bound minus $cR_0$ times
$$
 \sin\frac{\pi(x-r)}{2r}\,\frac{\sinh(\pi(r-y)/(2r))}{\sinh(\pi/2)}.
$$
This is harmonic, at most one on the bottom and zero on the other three sides. Use also the reflected rectangle. The log error on $x=2r$, $|y|\le r/2$ is thus bounded by $C(1+M)-c'R_0$. On $[-b_0,2r]\times[-r/2,r/2]$ use the harmonic barrier from the right
$$
 \cos(\pi y/r)\,\frac{\sinh(\pi(x+b_0)/r)}{\sinh(\pi(2r+b_0)/r)}.
$$
It is at least $c_b/r$ at $x=0$, $|y|\le r/4$. By the maximum principle the error there is at most
$$
                 \exp(C(1+M)-c_b'R_0/r)=o(1) .                     \tag{7}
$$
Indeed $Mr/R_0\lesssim S^2/(D R_0)=o(1)$ by (1).

In the original $z=x+iy$ plane this gives $|P_*|\le2$ on the vertical sides of $[-2W,0]\times[-r/4,r/4]$. For $\alpha=\pi/(4W)$ use the nonnegative harmonic barrier
$$
       \frac{\cos(\alpha(x+W))\cosh(\alpha y)}
            {\cos(\alpha W)\cosh(\alpha r/4)} .
$$
It is at least one on both horizontal sides. Thus on $|y|\le r/8$ in this rectangle the log modulus is at most $\log 2+C(1+M)e^{-\alpha r/8}$. Choose the fixed $\kappa$ in $D=\kappa\log S$ large enough that the second term tends to zero. This pays for **all** the prefix labels in (5). It would not suffice to use a fixed pitch with that cost.

## 5. Removing the earlier signs and testing the heat

Normalize $\chi(h)=\int k(t)e^{-ith}\,dt$ with $k$ the entire inverse transform. Its restriction to each horizontal line of height in $[0,2W]$ is Schwartz uniformly by integration by parts. In the pairing $\langle p,\chi(H) f_i\rangle$ restrict integration to $|t|\le r/8$ and replace $C_+(it)$ by $P_*(it)$ using (7). In the integral with $k(-iz)$ shift the vertical segment to $z=-2W+it$. The horizontal contributions tend to zero by the last rectangle bound. Use (7) to replace $P_*$ there by $C_-$ and restore the tails. The resulting integral is zero, since
$$
       \int k(t+2iW)e^{ith}\,dt=e^{2Wh}\chi(-h)=0
                 \quad(h\ge0).
$$
Indeed $k(t+2iW)$ is the inverse transform of $\chi(h)e^{-2Wh}$. This uses no growing exponential operator on a prediction. We have shown, uniformly in the prefix,
$$
                         |\langle p,\chi(H) f_i\rangle|=o(1).       \tag{8}
$$

Use the two strings of [MA51 §4](match51.md) and [LI35](locality35.md) **directly at finite cutoff**. Let $X$ be the sign array and $Y$ an independently randomized time reflection of it across an empty gap $j/2$ in lattice units (move the entire reflected array to the past). Both have the same marginal. For $h_i(X)=X_i-p_i(X_{<i})$,
$$
 E[h_i(Y)h_i(X)]
    =\langle f_i-p,e^{-T H/2}(f_i-p)\rangle
    \ge e^{-TE/2}\sigma/4
$$
by (8), translation and Cauchy in the $\chi(H)$ form. The fixed buffers are part of the insertions. The private randomizations are independent on the two sides, conditional on the field. Binary relative entropy in the mean is at least half the squared change of mean, by its second derivative. Thus
$$
 2 I(X_i;Y\mid X_{<i})\ge E|E[h_i(X)\mid X_{<i},Y]|^2
            \ge |E[h_i(Y)h_i(X)]|^2 ,
$$
where $E h_i(Y)^2\le1$. Summation gives $I(X;Y)\ge N\sigma^2 e^{-TE}/32$. The records fit strictly inside one side-$s/2$ four-box for large $S$ since $T\le S/16$. Apply [MX46 (2)](mixcritic46.md) with $u=j/2$ to get $I(X;Y)\le35\log Z_j(s)$ and hence (2). No bound on the work needed to integrate a conditional predictor is asserted.

## 6. Consequences and limits

All constants preceding (2) can be taken uniformly once $S$ is sufficiently large and (1) holds. In particular take $s/m$ tending to each fixed large side $S$ first, at the same original couplings, and $j/m\to T<S/16$. If the filtered squared weight has lower limit $>\sigma$ then (2) holds in lower limit with that fixed $S,T$, and the same assertion holds on an ultrafilter. One may subsequently increase $S$. No matching between the two cubes is needed.

In either order suppose there is an unbounded sequence of allowed auxiliary sizes with
$$
 T\sim C_*\log S,\quad 0<C_*<\infty,\qquad
 \log Z_j(s)\le S^{\delta+o(1)},\quad 0\le\delta<3,                    \tag{9}
$$
where the upper is on the same limit in the iterated version. A flat-neutral upper at $j$ also suffices by [J9](joint9.md), at cost $\log 8$. Zero spatial momentum alone need not suffice here. At $E<(3-\delta)/C_*$ the lower (2) grows faster than (9). Thus **no positive spectral weight below $(3-\delta)/C_*$ survives** for these bounded buffered predictions on the limit tested. If working only along a subsequence carrying (9), use a common matched limit or restrict the conclusion to that subsequence. Smaller compact subintervals can be covered by smooth filters. Filter convergence follows from matching at positive times by polynomial approximation in $e^{-H}$ with zero constant term. The implication on the completion generated by the bounded buffered predictions and constant is
$$
 \|e^{-(w+\tau)\mathcal H}v\|\le e^{-(3-\delta)\tau/C_*}\|e^{-w\mathcal H}v\|,
 \qquad w\ge0,\quad\tau>0,\quad v\perp\ker\mathcal H .
$$
Use spectral projection continuity on a dense span. This is a relative estimate in the matched completion. A vanishing absolute cutoff weight does not allow normalization before taking the limit. On [MAT50](mat50.md)'s full buffered completion this bypasses (8) and (9) of MA51 for the edge. It does not prove those slice-approximation properties or real-time locality for thick marks.

At the [MC35 §4](matching35.md) positive calibration retain the original coupling, packet, bridge and shift assumptions and $n/m^2\to\infty$. Its buffered time-differenced reading has nonzero squared norm $q$ orthogonal to the full kernel on the specified matching. Any positive band it occupies must therefore pay (2), with no hypothesis of detection by a thin mark. The log-heat upper (9), $D_0=o(L)$, identification of the intended continuum fields and simplicity remain unproved. A stronger upper at this calibration that contradicts a known occupied band would falsify the simultaneous hypotheses.

**Controls.** The zero-oscillator-removed Bose gas has order at least $(S/\log S)^3$ in log heat at the tested auxiliary periods (use unit-cost modes of momentum $\lesssim1/T$), so fails every (9) even though its original half-side heat is bounded. A product of order $S^3$ independent signs of energy $E_0$ passes bounded heat for $C_*E_0>3$. A spatially constant sign with energy $e^{-L^2}$ at the original size, and correspondingly $e^{-S^2}$ at auxiliary size, can add at most $\log 2$ to each log heat and leave a second invariant. With vanishing stationary mass it may disappear on bounded predictions. An exactly frozen independent bit is also invisible to the positive filter. These are tests of the conclusions, not Wilson realizations.

[Finite checks](prefix51.py) · [output](PREFIX51.txt). [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md), MX46, RR46, MA51 and its source note on Schlingemann and Seiler supply the comparisons. The finite argument uses the transfer and reflection estimates cited above, elementary polynomial duality and harmonic barriers. The factor depending on earlier signs is paid in (5) before using boundedness of both time orders. No independent review, simulation or general gauge-group conclusion.
