# SP74. The two gaps in the recorded Wilson experiment

19 December 2026 UTC. Input 9a7b65dd7. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument relying on the specified results within the lane. Independent review open.

Use exactly [QS73 §1](slabs73.md), the ordinary isotropic four-dimensional SU(2) Wilson torus with spatial side $s\ge8$ even, $N=3s^3$, time $4d=2B$, $d\ge16$, $\beta>0$, exponent $\beta$ times the sum of plaquette half traces, probability Haar. $X_i$ is a full spatial row. $O_i$ records all links of the closed strip $[i-w,i+w]$ with independent missing probability $0\le p\le1/8192$ and quaternion cells of diameter at most $1/(512\sqrt{1+\beta})$. Use
$$
 w=\lfloor d/8\rfloor,\quad t=\lfloor d/2\rfloor,\quad
 m=\lfloor3d/4\rfloor,\quad U=O_t,\quad V=O_d,\quad O=O_{3d},\quad M=X_m .
$$
In nats put
$$
 C_d=I(U;V\mid O),\qquad L_d=I(U;M\mid O),\qquad R_d=I(M;V\mid O).
$$
The chain through $M$ costs exponentially little to complete. Nevertheless a bound
$$
 \frac{C_d}N\ \le\ K\frac{L_d}N\frac{R_d}N+\text{error}             \tag{1}
$$
requires $K$ of order at least $d^3$ even with erasures on a growing range, and at least $\beta^{9/8}$ up to powers of logs at a larger test scale. These are statements about the actual three observations. Each has the entire spatial volume available.

## 1. Two nearby choices of the cuts

Write $E_h=C N\min(\beta,1+\log(1+\beta)+h)2^{-h}$ for [QS73 (1), (8)](slabs73.md) at half width $h$. First,
$$
  I(U;V\mid M,O)\le E_w,\qquad C_d\le\min(L_d,R_d)+E_w.             \tag{2}
$$
Indeed, given $Q=X_{3d}$ and $M$, the two arcs are independent and the report $O$ separates into two local readings plus an independently randomized reading of $Q$. Adding $Q$ costs at most $E_w$ in the first inequality by QS73. Use the chain rule for the second.

Unroll at $-d=3d$ and write
$$
 l=-d+w,\quad r=3d-w,\quad a=t+w,\quad b=d-w,\quad
 F_{l,r}(x,y)=I(X_x;X_y\mid X_l,X_r)
$$
for $l<x<y<r$. For $D=C_d,L_d,R_d$ respectively take $(x,y)=(a,b),(a,m),(m,b)$. Let $x_h=x-h$ unless $x=m$, when $x_h=m$. Let $y_h=y+h$ unless $y=m$, when $y_h=m$. Then simultaneously for $1\le h\le w$,
$$
 \boxed{\quad F_{l,r}(x_h,y_h)-2E_h-E_w\ \le\ D\
               \le F_{l-h,r+h}(x,y)+2E_h .\quad}                  \tag{3}
$$
At $h=w$ the two outside pins on the right coincide, so condition just once.

For the lower bound enlarge the two measured arguments by the two indicated interior rows. In each enlarged strip the extra information for the opposite argument costs at most $E_h$. Indeed a closed substrip of half width $h$ centered on that row lies inside the measured strip, and all remaining reports there concern the closed complementary arc with separate coins. Expand first in the original arguments, then in one added row at a time. A row already exact has zero cost. Discard the original arguments, retaining $I(X_{x_h};X_{y_h}\mid O)$. Adding $Q$ to the conditioning can increase this by at most $I(X_{x_h};Q\mid X_{y_h},O)\le E_w$.

At fixed $Q,O$ this is now an open chain with observations at its ends. Adding $X_l$ to the conditioning can only decrease the information since $X_{x_h}$ separates it from $X_{y_h}$. Then add $X_r$ using separation by $X_{y_h}$. Once these cuts are present, $Q,O$ can be deleted for free, as the conditional interior law depends just on $X_l,X_r$. All averages use their actual marginals. This gives the left side. Without first opening the long arc the separate conditioning inequalities would need justification.

For the upper bound add $X_{l-h},X_{r+h}$ to the conditioning, paying at most $2E_h$ by the chain rule and QS73 at the two substrips inside $O$. The second cut, when distinct, sees the first outside its open substrip. Enlarge the arguments to the full raw strips, keeping $M$ as a single row where used. At the cuts the part of $O$ on the complementary arc drops out. On the inside there remain two observations outside the raw arguments, one at either end of an open chain. Delete the left observation, since given the left raw argument it is independent of the right argument even with the right observation retained. Delete the right observation in the same way. Each deletion can only increase the information. Use the facing rows by separation. This proves (3), also when the two cuts reduce to $Q$.

## 2. Recovering many steps and testing a large scale

Use [FL64](flow64.md) with full first step $A$, rows $X,Y,Z$ at $0,d,2d$ and $\delta=I(A;Y\mid X,Z)/N$. Then
$$
                 C_d\ge tN\delta-3E_w.                             \tag{4}
$$
In fact the left side of (3) at $h=w$ uses $F_{l,r}(t,d)$. Add $X_0$ to its conditioning by separation, then drop $X_l$ for free. By [AC66 (6)](arc66.md) the resulting $F_{0,r}(t,d)$ equals
$$
   \sum_{i=0}^{t-1}(q_{d-i}-q_{r-i}),\qquad q_j=I(X_1;X_j\mid X_0)
$$
on this very circle. Each term is at least $q_d-q_{2d}=N\delta$ since $r-i\ge2d$, and $q$ decreases by the chain opened at zero. The temporal links of $A$ cost nothing given $X_0,X_1$. Thus [QS73 (4)](slabs73.md) improves to
$$
    j(0)\le C\beta\sqrt{(C_d+3E_w)/(tN)} .
$$
In particular with $\ell=\beta^{17/36}/\log^A(2\sqrt\beta)$ as in [RE71 (2)](rate71.md), for every fixed $\epsilon>0$, all sufficiently large $\beta$ and $s,B\ge C_\epsilon\ell$,
$$
    C_d/N\ \ge\ c_\epsilon d\,\ell^{-4}\exp(-\epsilon B/\ell).
                                                                    \tag{5}
$$
The loss is negligible uniformly there since $\ell/\log\beta\to\infty$.

At $d=\lfloor\beta^{3/8}\rfloor$ and any even $s\ge d$, [RE71 (1)](rate71.md) and (4) give $C_d/N\ge c d^{-3}$ for large $\beta$. Each of $L_d,R_d$ is at most $2E_w+3(G_k-G_{4d})$ with $G_u$ the log heat in true Perron units and $k=2\lfloor d/32\rfloor$. Indeed take $h=w$ in the upper of (3) and use the three-row proof in [QS73 (7)](slabs73.md). All the cyclic separations are at least $k$ for large $d$. By [OS40 (2)](oneside40.md) each information per link is at most $C\log^P(2\beta)d^{-3}$ for a fixed power $P$. Thus (1) with error $o(d^{-3})$ requires
$$
                K\ge c\beta^{9/8}/\log^{2P}(2\beta).                \tag{6}
$$
This uses a large-coupling estimate of the lane with its logarithmic losses. The next calculation uses a different comparison and gives a coefficient.

## 3. The coefficient and a second cut

Suppose $\beta,d\to\infty$ with $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, $\log\log(3+\beta)=o(d)$ and even $s\ge C\beta^{4/3}\log^5(2\beta)$. For $u<v$ inside $(-7/8,23/8)$ put
$$
 H(u,v)=(v-u)^{-3}-(v+7/8)^{-3}-(23/8-u)^{-3}+(15/4)^{-3},
 \qquad \kappa=\pi^2/720 .
$$
All these differences are positive by strict convexity of $z^{-3}$ on the positive axis. In the same order as (3),
$$
 \frac{d^3}N(C_d,L_d,R_d)\ \longrightarrow\
 \kappa\big(H(5/8,7/8),H(5/8,3/4),H(3/4,7/8)\big)
                  =:(c_0,c_1,c_2).                                \tag{7}
$$
Convergence is uniform over the allowed readings and holes in the sense that the channel and $p$ can vary along any such sequence. The information is averaged over the masks. This does not assert a bound for every realized mask.

Indeed choose $h=o(d)$ with $h/(\log d+\log\log(3+\beta))\to\infty$. The errors divided by $N$ in (3) are $o(d^{-3})$. Shift the left conditioning pin to zero, keeping the same period. Both sides have the same limits of all the scaled separations. Apply [AC66 (1)](arc66.md) with [CB66 §4](cubic66.md). Its units are $B=2d$. The factor of eight in the inverse cubes cancels that in $B^3/d^3$. In particular the boundary of the **conditioning** strip enters twice, and it would give a different answer to use just its center.

For (1) with $o(d^{-3})$ error one therefore needs
$$
      \liminf K/d^3\ge c_0/(c_1c_2)>0,\qquad
      C_{2d}/C_d\longrightarrow1/8 .                              \tag{8}
$$
The last comparison changes the entire time period, with the same side and coupling in each pair. Within a single period the ratios $C_d/L_d,C_d/R_d$ tend to $c_0/c_1,c_0/c_2$. For example no fixed $K$ and no fixed power $1+\eta>1$ can bound $C_d/N$ by $K\max(L_d/N,R_d/N)^{1+\eta}+o(d^{-3})$ in this window. An error of order $E_w/N$ qualifies throughout. One can even keep the exact middle row and the exact conditioning pair at $l,r$, and replace the two other arguments by the exact facing rows. The same limits then follow directly from AC66. Thus imperfect screening of the far side is not the source of (8).

The statements concern growing periods while the bare coupling also changes. Neither (6) nor (8) refutes an estimate starting at a sufficiently late time depending on the coupling. They give no positive physical rate, common vacuum or calibration.
