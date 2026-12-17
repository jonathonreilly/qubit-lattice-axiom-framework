# FI56. Fixed physical boxes and an orientation test

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead56 with the time-orientation argument and many-bit obstruction of signcrit56. Same-family working proof. No independent review, formal standing, framework or empirical input. [BS56](bounded56.md) · [OP56](operator56.md) · [HD54](hard54.md) · [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md).

## 1. One constant, no growing physical wait in the test

Take [BS56](bounded56.md)'s ordinary isotropic Wilson SU(2) thermal circle with $M\ge1024$, $n=2kM$, $k\ge1$ an integer, and the stated single-box hypotheses. Let
$$
        c=e^{-2a_*}(1-\mathcal D-2b_*),\qquad
        s=44^{-1/k}.
$$
If
$$
                    c\ \ge\ \frac{1+s^2}{(1+s)^2},                    \tag{1}
$$
the full excited heat at time $kM$ on this spatial side is at most $1/44$. Thus under [HD54](hard54.md) and [PE55](period55.md) its volume-first rate in lattice units is at least $(\log44-3.775)/(kM)>0$.

Indeed (2) of BS56 gives $p_M\ge c$. If $x=\operatorname{Tr}R^M-1$, positivity with all multiplicities gives
$$
          p_M\le1/(1+x),\qquad p_M\le (1+x^2)/(1+x)^2 .
$$
As the right side of (1) exceeds $1/2$, the first gives $x<1$. The second is decreasing through $[0,1]$, so $x\le s$. At time $kM$ the excited heat is at most $x^k$. One must start at spatial side $2kM$, not substitute a different size after taking the power.

For $k=1$ and vanishing wall errors the sufficient strict upper on the limiting superior of $\mathcal D$ is $88/2025$. For general fixed $k$ it is $2s/(1+s)^2$, approaching $1/2$ as $k$ grows. The law changes with $k$. For example at $k=2$ the threshold exceeds $0.22$. A strict bound on **one** fixed shape suffices, with the indicated threshold for that shape. At spacing $a$ suppose $aM\le D$ uniformly along the chosen sequence. Under [PB55 §5](pinned55.md)'s remaining reflection, enlargement, matched totality and continuity premises the physical rate is at least
$$
                         (\log44-3.775)/(kD).
$$
This gives norm loss $1-\exp[-\tau(\log44-3.775)/(kD)]$ for every physical increment $\tau>0$ even after arbitrary waits. There is no need to send the physical duration of the **test** to infinity. Use, for example, $\log M\asymp\beta\to\infty$, $b\asymp\beta^{1/4-\varepsilon}$ on compatible multiples, and $L$ a sufficiently large multiple of the [WS56](wallstrip56.md) length plus $b\log n$ to make the prices vanish. This is a test regime and imposes no empirical relation between $a$ and $\beta$. Neither the fixed bound nor the nontrivial construction on this trajectory is known.

## 2. An alternative with time orientations removed

Here is a different sufficient estimate. Take a grid as in OP56 with $H=L+2$. Use two identical blocks separated on both sides by the same positive **even** number $j$ of steps, $M=2(H+j)$, $n=1000 M$. Take the two internal wall records and forget the orientation of **each entire record** separately, equivalently applying independent uniform time reversals. Let $\overline{\mathcal D}$ be (1) of BS56 for these observations. Denote the individual parameters of OP56 by $K,\omega,\xi,\eta$. We claim the following conditions suffice for (1)'s **heat conclusion at** $k=500$. The hypotheses are
$$
       \overline{\mathcal D}\le 1/100,\quad K\omega,K\xi\le1/100,
                              \quad\eta\le1/1000.                     \tag{2}
$$
This permits one specific coarsening at a cost in shape and rate. We do not apply the sharp ordered formula to a smaller data set.

Write $Q=R^{M/2}$, $t=\operatorname{Tr}Q^2$, and
$$
        Q_-=\frac{T^{j/2}B T^{j/2}}{\|T\|^{H+j}},\qquad
        s_0=\|Q_-\|.
$$
By OP56, $0<Q_-\le Q$ pointwise, $\|Q-Q_-\|\le\eta$, $1-\eta\le s_0\le1$. Let $U=Q_-/s_0$ with positive unit top vector $\phi$. It is symmetric and entrywise positive. From OP56 (3) it is an integral of $f_w g_w^*$ over probability wall Haar, where the two strictly positive features come from $w,Jw$ and include the bordering powers and constants. Scale the first by a positive factor and the second by its inverse so that $\langle\phi,f_w\rangle=\langle\phi,g_w\rangle=h_w$. The balancing factors at $w,Jw$ are reciprocal. Set
$$
      v_w=(f_w+g_w)/2,\quad d_w=(f_w-g_w)/2,\quad
      X_w=v_wv_w^*-d_wd_w^* .
$$
Thus $X_w$ is the symmetrized rank-one kernel, $\int X_w\,dw=U$, and $S=\int v_wv_w^*dw$ satisfies $S\phi=\phi$. By strict positivity $\|S\|=1$. The true density $\overline P$ of the randomly reversed displayed records satisfies
$$
   \overline P(w,z)\ge (s_0^2/t)\operatorname{Tr}(X_w X_z)
$$
everywhere by pointwise lower comparison before symmetrizing. At good records it is at most $e^{4K\omega}$ times the same quantity. This uses the two-sided factor comparison in OP56 §2 and reversal invariance of the good event. Since $|d_w|\le v_w$ pointwise,
$$
        0\le\operatorname{Tr}(X_w X_z)\le2\langle v_w,v_z\rangle^2.
$$
Expand the product and drop its two negative contributions. The integral operator with Gram kernel $\langle v_w,v_z\rangle$ has norm $\|S\|=1$. As in BS56 §2, the squared norm of the pointwise square root of $\overline P$ is at least $1-\overline{\mathcal D}$. Bad records cost at most $2K\xi$ in this squared norm. Therefore
$$
           t\le \frac{2 e^{4K\omega}}{1-\overline{\mathcal D}-2K\xi}
              <2.15 .                                               \tag{3}
$$
A bound near two by itself would leave room for another sector.

Suppose $\lambda_2(U)>0.995$. In the stationary coordinates of $U$ with law $\pi=\phi^2dx$, there is a set $E$ of probability $0<p\le1/2$ with one-step escape fraction $\varepsilon<0.1$. Indeed take the positive part of a centered second eigenfunction, reversing its sign if necessary so that the support has probability at most $1/2$. Its Dirichlet quotient is at most $1-\lambda_2(U)$ by testing the eigenrelation against this part and using nonnegative transition weights. For this nonnegative reading $u$, integrate the escape mass of $\{u^2>z\}$ over $z$. The result is $\tfrac12 E|u(X)^2-u(Y)^2|$ for a stationary step. By Cauchy it is at most $\sqrt{2(1-\lambda_2(U))}\,E u^2$, proving the assertion by averaging.

Under probability $h_w^2 dw$, set
$$
 a=\langle\phi\mathbf1_E,f_w\rangle/h_w,\qquad
 b=\langle\phi\mathbf1_E,g_w\rangle/h_w,\qquad A=\{a+b\ge1\}.
$$
They lie in $[0,1]$, $Ea=Eb=p$, $Eab=p(1-\varepsilon)$ and $E(a+b-2ab)=2p\varepsilon$. On $A^c$, $2ab\le a+b-2ab$. Thus $E[\mathbf1_A ab]\ge p(1-2\varepsilon)$. For $E^c$ use $1-a,1-b$ and the reverse cut, counting ties in $A$. Its escape fraction is no larger, so $E[\mathbf1_{A^c}(1-a)(1-b)]\ge(1-p)(1-2\varepsilon)$. Both events are unchanged by reversal. Consequently
$$
 \overline P(A,A)
       \ge (s_0^2/t)\left\|\int_A X_wdw\right\|_2^2
       \ge s_0^2(1-2\varepsilon)^2/t>0.29 .
$$
The second norm is Hilbert–Schmidt. Test on $\phi\mathbf1_E/\sqrt p$. The same bound holds on $(A^c,A^c)$. Symmetry bounds each off-diagonal mass by $0.21$. Conditioning the assignment sign on only these binary labels cannot increase its mean square. The binary formula of BS56 §5 now gives
$$
    \overline{\mathcal D}\ge
       \frac{2(0.29^2-0.21^2)^2}{0.29^2+0.21^2}>0.01 ,
$$
contrary to (2). We conclude $\lambda_2(Q)\le0.996$ by norm perturbation and the variational principle. With (3) the full excited heat at $500M$ is at most $1.15(0.996)^{998}<1/44$. Apply §1's rate on this shape. The very large shape and small rate are sufficient constants only.

## 3. A multiplicity obstruction and fixed-interval discrimination

In both tests a static second state or a level at physical energy tending to zero defeats the necessary heat bound at bounded $aM$. The massless comparison oscillator at lattice frequency $1/n$ on side $n=2kM$ alone has excited heat $(e^{1/2}-1)^{-1}$ at $kM$. A fixed physical energy bit with $aM$ sufficiently large passes the ordered test by BS56 (2) for long enough gaps. No observation from a simulation is used.

For a sharper negative control fix $0<r<1$. Take full records of length $L$ on two opposite segments with gaps $d$, $M=2(d+L)$, of $N=\lceil r^{-2d}\rceil$ independent symmetric bits with single-step eigenvalue $r$. Complete segment records have rank-one kernels at fixed record. One may put a free step on either side to make those kernels strictly positive while retaining the same measured rows. For adjacent observed endpoints across a gap the one-bit thermal correlation is
$$
                 c=(r^d+r^{M-d})/(1+r^M)\ge r^d.
$$
The joint two-spin probability matrix has diagonal $(1+c)/4$ and off-diagonal $(1-c)/4$. Its pointwise square root has squared singular values summing to one with product $c^2/4$. Thus its assignment affinity is $1-c^2/2$. For all the bits the squared posterior under the full observations is at least $1-(1-c^2/2)^N\ge1-e^{-1/2}$ by restriction to these two endpoints. Yet $x_M=(1+r^M)^N-1\to0$ for $L\to\infty$, including $L=o(M)$. This explains why BS56's reverse test uses the shorter period. The obstruction is outside Wilson. It supplies no evidence of those multiplicities in the gauge model.

[Arithmetic and finite label checks](fixed56.py) · [output](FIXED56.txt). Next bound the actual thermal assignment at a fixed shape. A bound for a fixed list of functions of the wall would miss the unknown binary cut in §2.
