# UT122i. Unit exponential tails for the conditional square

21 December 2026 UTC. Working proof using [RA81 (1),(2),(5)](ratio81.md), [WS122i §2](spectrum122i.md) and ordinary Wilson transfer positivity. Independent verification open. This estimates the **difference on the same draw**. Comparing the two generating functions separately as in [FR122i](returns122i.md) would not imply it.

## 1. The terminal conditional log

Use the finite pair $x,y$, conditional joint density $q_b$ and marginals $p_b,\tau_b$, initial spatial exterior $b\sim\mu$, $U_b,Z_b,S_b,i_b$ of FR122i. Use probability Haar and fixed $\beta>0$. Set $A=P^j$, $D_m=(P^m)_{\rm diag}$, $G_m=\log\operatorname{Tr}P^m$, $B=C_0\beta L^2$, $V=L^3$. Write
$$
 n_b(y)=\int U_b(x,y)^2dx,\qquad
 L_y=i_b-\log[n_b(y)/\tau_b(y)]
    =\log[S_b(x\mid y)/q_b(x\mid y)] .
$$
For **all** $j\ge2$ and integers $1\le k< j$,
$$
 \boxed{\displaystyle
 E_\mu E_{S_b}e^{|L_y|}\le
  1+\exp\{C jB+ G_{2k}-G_{2j}+C\beta V k/(j-k)\}.}                \tag{1}
$$
The square is normalized **within** each exterior. In particular $k=\lfloor\sqrt j\rfloor$ gives a log cost $o(V)$ as $j\to\infty$, $j=o(L)$, with no rate assumption on the pressure. The same holds in the iterated spatial-first limit. Use the spatial cut comparison of [EL79 §1](likelihood79.md) and monotonicity of the pressure limit to see this. One may replace $n_b/\tau_b$ by $D_{2j}/(P^j\sqrt{p_b})^2$ at only $CjB$ more in the exponent by RA81 (2).

The proof uses an exact cancellation. The negative exponential has mean one. For the positive sign
$$
 Z_b E_{S_b}e^{L_y}
   =\iint \frac{U_b(x,y)^2}{n_b(y)}\,q_b(y\mid x)\,dx\,dy .        \tag{2}
$$
Indeed the first factor is $S_b(x\mid y)$ and the second is $U_b^2 q_b(x\mid y)^{-1}$, using $U_b^2=q_b(x\mid y)q_b(y\mid x)$. By WS122i (4) the first factor is at most $e^{6jB}A(x,y)^2/D_{2j}(y)$ because the entire multiplier is on $y$. Cauchy on the two parts $k,j-k$ of the path gives
$$
 A(x,y)^2\le D_{2k}(x)D_{2j-2k}(y),\qquad
 D_{2j-2k}(y)/D_{2j}(y)\le \exp(C\beta V k/(j-k)).                 \tag{3}
$$
For the ratio, if $j-k\ge2$ use convexity of $\log D_m(y)$ in $m\ge2$ by the spectral expansion. Bound the decrement per step after $2(j-k)$ by the mean decrement from $2$ there, using $|\log D_m|\le C\beta V$ as in FR122i §3. Use the latter bounds directly if $j-k=1$. Integrate $q_b(y\mid x)$ first in (2) to obtain $e^{G_{2k}}$ with the displayed costs. Finally use $E_\mu(1/Z_b)\le e^{CjB-G_{2j}}$ from RA81 (1). No estimate of $E_\mu Z_b$ enters.

## 2. Both original endpoint densities

Let $B_b(z)=\log[D_{2j}(z)/p_b(z)]$ for **either** endpoint $z=x,y$. With $d_j=C_1\beta V\sqrt{j/L}$ as in WS122i, $2\le j\le L$,
$$
 \boxed{\displaystyle
 \max_{z=x,y}E_\mu E_{S_b}\exp |i_b-B_b(z)|
   \le C\exp\{C jB+C d_j+G_{2k}-G_{2j}+C\beta V k/(j-k)\}.}       \tag{4}
$$
To verify this write $f_b=\sqrt{p_b}$, $s=P^j f$, $r=M^j f$, $w=r_b/s_b$. Use $w\le e^{d_j}$ and $f_b/s_b\le e^{d_j}$ from WS122i. For $y$ the positive sign follows from (1) and $n_b/\tau_b\le e^{4jB}D_{2j}/s_b^2$. For $x$ the exact formula is
$$
 Z_b E_{S_b} e^{i_b-B_b(x)}
     = \iint \frac{U_b(x,y)^2}{D_{2j}(x)} q_b(x\mid y)\,dx\,dy .
$$
Use (3) with $x,y$ exchanged, after bounding $U_b^2$ by $e^{3jB+d_j}A^2$. Integrate $x$ first. This gives the positive sign at $x$.

For the negative sign use $Z_b E_{S_b}e^{-i_b+B_b(z)}=E_{q_b} e^{B_b(z)}$. This is $e^{G_{2j}}$ for $x$. For $y$ we need to average $Z_b^{-1}\int D_{2j}\tau_b/p_b$, retaining the **same** exterior in both factors.
Here a fixed-argument tail estimate suffices. For each $z$ and $1\le j\le L$, [BE80 (5)](boundary80.md) with $n=\lceil 4\sqrt{jL}\rceil$ gives
$$
 \mu\{\log(s_b(z)/f_b(z))>C d_j+u\},\
 \mu\{\log(f_b(z)/r_b(z))>C d_j+u\}
                \le e^{-8u},\qquad u>0.                           \tag{5}
$$
For each event of positive probability insert its own indicator in that estimate. The coefficient of the negative log probability is $j/(2n)\le1/8$. The estimates are for the ratios of the corresponding integrals on this event, which are at least the thresholds in ratio units. Integration gives fourth moments at most $C e^{C d_j}$. No maximum over $z$ is being taken inside the probability.

Specifically $\tau_b/p_b\le e^{jB+d_j}s_b/f_b$ by RA81 (2) and BE80 (3). Also
$$
 \frac{e^{G_{2j}}}{Z_b}\le e^{3jB}\int\frac{s_b}{r_b}\,d\nu_{2j}
$$
by Jensen. Apply Cauchy to the product of these two $\nu_{2j}$ averages, Jensen inside each, and Hölder to $(s_b/r_b)^2=(s_b/f_b)^2(f_b/r_b)^2$. This proves the negative-sign estimate up to the indicated absolute prefactor. The two first moments of RA81 (5) by themselves would not justify averaging this product.

Consequently on any $j\to\infty$, $j=o(L)$ sequence the probability of discrepancy $>\epsilon V$ under the conditional square has upper logarithmic rate per base at most $-\epsilon$ after averaging over $b$. This also holds for almost every field's sequence of exteriors. Indeed apply Markov to the conditional exponential moment at threshold $e^{\delta V}$ and sum over $L$, then take a countable sequence $\delta\downarrow0$. One can first union over the at most $L$ lags, comparing to each finite upper times $e^{\delta V}$. Including the full remote plane as in WS122i §2 changes the log estimate by $O(jB)$.

## 3. An ordinary circle check without the root cost

Draw $x,y$ with density $e^{-G_{2j}} A(x,y)^2$ and an independent exterior with law $\mu$. For the **initial** endpoint use $B'_b(x)=\log[D_j(x)/p_b(x)]$. Then at every $j\ge2$,
$$
 E_{\mu\otimes{\rm circle}} e^{|i_b-B'_b(x)|}
        \le 2\exp\{G_j-G_{2j}+C jB\}.                             \tag{6}
$$
Indeed $e^{i_b-B'_b(x)}$ is within factors $e^{\pm 2jB}$ of $A(x,y) f_b(x)/(D_j(x)s_b(y))$ by RA81 (2). Use $A^2\le D_j(x)D_j(y)$ on the sampling law in the positive direction and integrate $A(x,y) f_b(x)/s_b(y)$ in $x$. In the negative direction integrate $y$ first, giving $D_j(x)(P^{2j}f_b)(x)/f_b(x)$ before thermal normalization. RA81 (5) at $2j$ bounds the mean of this ratio at every $x$. The shift from $D_{2j}$ to $D_j$ is part of (6).

**Limit.** The bounds control the error of a one-row approximation. They leave the size of $\log(D_{2j}/p_b)$ unknown. In particular (4) improves the exponent $1/3$ in SQ81 (6) to one in the stated limits. It does not show small information under the normalized square or establish a positive physical rate.
