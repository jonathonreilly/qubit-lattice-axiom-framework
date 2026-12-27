# QL221a. Two shorter bounds on the Wilson endpoint cost

27 December 2026 UTC. Working supplement to [QL221](likelihood221.md). Use its notation. The corner bounds are imported inputs pending independent verification.

### Removing the heat power from QL221

Only $\lim_{n\to\infty}a(2n)=0$ is needed in §§3–4. A short alternative to SH170i uses the working finite corner bounds of [DC167i (2)–(3), §4](corner167i.md) and [PS167i (1), (3)](projection167i.md). This route keeps both orientations. No renewal estimate, uniformity in coupling or equality of two limiting coefficients is required.

At fixed coupling use their notation. For $h=1,\sqrt2$ take the supremum over both spectator periods, and put
$$
 L=\max_h \lim_{k\to\infty}\sup_{\rm spectators} A_h(2^k)/h,\qquad
 q=\max_h \limsup_{k\to\infty}\sup_{\rm spectators}
                Q_h(2^k)/(h2^k).
$$
The first limit exists by PS §1 and monotonicity. The bounds below make $q$ finite, using DC §4 for its upper. At $m=2^k$ the first corner bound and PS (1) give
$$
   3m A_h(2m)\le R_h(m)+O_\beta(1)
                 \le Q_{\bar h}(jm)+O_\beta(1),\qquad
       \bar h j=\sqrt2 h,\quad j\in\{1,2\}.
$$
Thus $3L\le\sqrt2 q$. Meanwhile PS (3) and Cesàro averaging give $P_h(2m,2m)\le 2\sum_{i=4}^{2m}A_h(2i)+O_\beta(1)\le (4L+o(1))hm$ uniformly. The midpoint of DC (3) therefore gives
$$
  Q_h(2m)\le R_h(m)+P_h(2m,2m)/4+O_\beta(1),
  \qquad (2-\sqrt2)q\le L .
$$
Since $\sqrt2/(2-\sqrt2)=1+\sqrt2<3$, one has $L=0$. Finally the axial $A_1(n)$ tends to $a(n)$ as both spectator periods tend to infinity, as in [IH168i §5](heat168i.md). Indeed both expressions are $n$ times the difference of the log pressure per site with one period fixed at $n$ and the bulk log pressure. Tiling by fixed boxes with only the diverging sides cut changes pressure per site by at most the bounded face cost times the fraction meeting cuts, uniformly in the other diverging sides. This gives the same pressures for successive or simultaneous limits. Monotonicity fills the dyadic gaps.

A bounded seam cost and monotonicity alone would allow a nonzero residual. For example, on $D_R=2^{R^3}$ states use $K_R=e^{-1/R}I+(1-e^{-1/R})\Pi$, where $\Pi$ averages uniformly. Then $G_R(n)=\log(1+(D_R-1)e^{-n/R})$ tends to zero at fixed $R$ as $n\to\infty$, while $0\le\log2-G_R(n)/R^3\le n/R^4$ and the fixed-$n$ limit of the density is $\log 2$. This is a nonlocal comparison for the bare pressure bounds, not an example satisfying the Wilson corner inequalities.

### Direct endpoint checks for (9a)

Write $n=n_R$, $G=G_R(2n)$, $d(x)=K_R^{2n}(x,x)$, $h_R=e^{-G/2}\sqrt d$ and $v=K_R^n h_R$. The inner pair measure of $M_R$ has density $v(x)K_R^u(x,y)v(y)$. Since $d\ge\Omega_R^2$, the total mass is at least $\langle h_R,\Omega_R\rangle^2\ge e^{-G}$. Also
$$
 \int e^{-R^3 F_{R,u,n}}\,dM_R=\langle v,\sqrt d\rangle^2
                  \le e^G
$$
by $\|v\|_2\le1$. Thus the negative-tail bound is directly $M_R\{F\le b\}\le e^{G+R^3 b}$, with $G=o(R^3)$. For the original stationary choice the corresponding inverse-density integral is exactly one. These give the negative-threshold assertion even at $b_*=0$ independently of phase selection.
