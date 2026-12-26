# FL213x. A polynomial signal forces visible zero edge at almost every coarser logarithmic scale

26 December 2026 UTC. Use [MX213x §3](matching213x.md), including the **same** jointly ergodic, symmetric volume-first Wilson law at each cutoff, the true transfer, reflected cones and [AZ212c (1)](shell212c.md). We do not have the polynomial lower bound below for the interacting theory. The point is what such a bound would imply for the choice of physical scale.

## 1. Full cutoff edge versus a visible edge

Fix one sequence $\beta_j\to\infty$. Take a nonempty finite or countable list of centered gauge-invariant hypercubic scalars, even under every axial reflection, $h_{a,j}$, $a=1,2,\ldots$, each bounded by one, supported in a fixed radius $w_a$ independent of $j$. Write $C_{a,j}(k)$ for its ordinary axial return for integer $k>2w_a$. Suppose for each $a$, eventually,
$$
 C_{a,j}(M_{a,j})\ge e^{-D_a\beta_j},\qquad D_a<\infty,\qquad
 \inf_a\liminf_j\frac{\log M_{a,j}}{\beta_j}\ \ge T>0 .            \tag{1}
$$
This includes a floor $M^{-D}$ on a logarithmic trajectory. Take $m=m_j(t)=\lfloor e^{t\beta_j}\rfloor$.

* For **every** $0<t<T$, the centered cutoff time transfer $R_j$ on that phase satisfies
$$
       -m\log\|R_j\|_{\rm centered}
       \le \frac{mD_a\beta_j}{M_{a,j}-2w_a}\longrightarrow0        \tag{2}
$$
for any one listed $a$. Indeed reflection gives $C(k)=\int r^{k-2w_a}d\nu(r)$ with positive mass at most one in total on $[0,1]$ and the constant removed. Apply (1). This alone need not identify a low state on a matched Hilbert space.
* For **Lebesgue almost every fixed** $0<t<T$ there is a common subsequence for the entire list such that the scalars normalized by $C_{a,j}(m)^{-1/2}$ have a subsequential time and space translation match after positive time buffers. For each $a$ the normalized axial return $F_a(u)$ at physical separation $u$ then satisfies for some finite $A_a$ and $c_a$,
$$
 1\le F_a(u)\le u^{-A_a}\quad(0<u\le1),\qquad
 u^{-A_a}\le F_a(u)\le \min(1,c_a u^{-2})\quad(u\ge1).             \tag{3}
$$
Thus the closed span of those centered vectors and their translates has **no** time-invariant vector and has spectrum arbitrarily near zero. Each listed mark detects it. If even one such normalized return is matched along the full given sequence, its limit must obey these bounds. A total construction containing that vector with those same return limits cannot have a positive physical edge. We do not assume this identification from the bare field names.

In particular a bound excluding low energies uniformly after all waits already conflicts with (2) on this phase. To use (3) against a proposed gap one must keep the indicated normalized vectors, or prove they are approximated in matched norm. The result is compatible with a gap at $t=T$, or in another sector. Neither the endpoint nor a prescribed exceptional $t$ can be discarded.

**Locating the last return.** If on this very phase one has both $C_j(m_j)\ge e^{-D\beta_j}$ for one such mark and $\|R_j\|_{\rm centered}\le e^{-\mu/m_j}$ with fixed $D,\mu>0$, the largest integer $k$ with $C_j(k)\ge e^{-D\beta_j}$ obeys
$$
             m_j\le k\le 2w+(D/\mu)m_j\beta_j.
$$
Indeed $C_j(k)\le e^{-\mu(k-2w)/m_j}$. Thus the last return determines $\log m_j/\beta_j$ up to $O(\log(\beta_j)/\beta_j)$, conditionally on the full cutoff loss. Matched loss on a restricted family does not give this upper.

## 2. Choosing the subsequence simultaneously

For each available pair $(a,j)$ assign mass
$$
 \beta_j^{-1}\log\!\big(C_{a,j}(k-1)/C_{a,j}(k)\big)
      \quad\hbox{at}\quad \beta_j^{-1}\log k,\qquad
                   2w_a+2\le k\le M_{a,j}.
$$
By positivity and monotonicity this is a positive measure of mass at most $D_a$. Use zero when (1) is not yet available. Sum with weights $p_a=2^{-a}/(1+D_a)$ to give $\rho_j$ of mass at most one. For the uncentered interval maximal density $H_j(t)=\sup_{I\ni t}\rho_j(I)/|I|$ over bounded open intervals,
$$
        |\{t:H_j(t)>K\}|\le2/K,\qquad
        |\{t:\liminf_j H_j(t)>K\}|\le2/K .                         \tag{4}
$$
Cover any compact subset of the first set by finitely many witnessing intervals and delete redundant ones. No three remaining intervals meet, since the leftmost and rightmost among three meeting intervals cover the third, or one contains another. Sum lengths and use multiplicity two. The second inequality is Fatou. Compare [Antonios D. Melas, opening covering argument](https://doi.org/10.1007/BF02390819) for the uncentered inequality on the line. We use no sharp centered constant.

Thus for almost every $t$ choose $K=K(t)<\infty$ with $H_j(t)\le K$ on an infinite subsequence. For each $a$, eventually $2w_a+1<m<M_{a,j}$ there. Set $A_a=K/p_a$. For $2w_a<k<m$, sum increments on $[\log(k+1)/\beta_j,t]$. For $m<k\le M_{a,j}$ use $[t,\log k/\beta_j]$. Closed intervals are bounded by enlarging them slightly. This gives
$$
 \frac{C(k)}{C(m)}\le (m/k)^{A_a}\quad(k<m),\qquad
 \frac{C(k)}{C(m)}\ge (m/k)^{A_a}\quad(k>m).                      \tag{5}
$$
Indeed $e^{t\beta_j}/(k+1)\le(m+1)/(k+1)\le m/k$ for $k<m$, and $e^{t\beta_j}\ge m$ on the other side. The opposite inequalities with one are automatic. No simultaneous finite cutoff for infinitely many marks is needed.

At any fixed positive physical separation the same bounds hold in every orientation by symmetry. The raw normalization is polynomial by (1), since $C(m)\ge e^{-D_a\beta_j}$. Apply [AX211b §4](axes211b.md) on a countable list of rational positive buffers, using a smaller positive buffer for each. Extract the translated Grams together, with strong continuity from the exponential energy tails and cones. The limiting axial returns agree at shifted buffers by the transfer identity and bounded changes of rounding. The upper power in (3) follows by [AZ212c (1)](shell212c.md) from an even separation near $m$, using ergodicity to remove the cutoff atom. Bounds (5) give the other inequalities. For instance the unit vector at buffer $1/2$ has spectral measure $\sigma$ with $F_a(1+v)=\int e^{-vE}\,d\sigma(E)$. Its atom at zero vanishes and
$$
 \sigma((0,x])\ge(1+v)^{-A_a}-e^{-vx}
$$
is positive for sufficiently small $x>0$ with $v=(A_a+1)\log(1/x)/x$. Vanishing of the invariant component passes by density. This is a positive-band obstruction in the linear span. Extra product vectors cannot open a gap above a unique vacuum while preserving that span.

The order matters. One may start with **any one** preassigned subsequence in (1) and obtain a full-measure set for that subsequence. The selected further subsequence can depend on $t$. The theorem does not put one common full-measure restriction on all subsequences chosen after seeing $t$.

## 3. Sharp scope on bounded local scalar controls

Use [AX211b §5](axes211b.md)'s four-dimensional free lattice fields $\phi_\delta$. At time separation $k$ the point covariance $G_\delta(k)$ has spatial multiplier $e^{-k\omega}/(2\sinh\omega)$ with $\cosh\omega=1+\delta^2/2+\sum_i(1-\cos p_i)$. For bounded $\delta\ge0$,
$$
 0<G_\delta(k)\le C k^{-2}e^{-c k\delta},\qquad
 m^2G_\delta(\lfloor um\rfloor)\to
 Y_\mu(u)=\int\frac{e^{-u\sqrt{|p|^2+\mu^2}}}{2\sqrt{|p|^2+\mu^2}}
                  \frac{d^3p}{(2\pi)^3}
 \quad(m\delta\to\mu<\infty).
$$
Use $\omega\ge c(\delta+|p|)$ and change variables. For any sum $X$ of independent such fields with uniformly bounded total variance, the bounded centered local scalar $\sin X$ has return $e^{-\operatorname{Var}X}\sinh G_X(k)$ by the Gaussian characteristic function. Its separated ratios at growing lags are asymptotic to those of $G_X$. The laws have the reflections, cones and cutoff mixing. A massless point gives $F(u)=u^{-2}$. A massive point with $\delta=\mu e^{-T\beta}$, $\mu>0$, satisfies (1) at $M=\lfloor e^{T\beta}\rfloor$ but has edge $\mu$ there.

**Any prescribed countable interior set can be exceptional for a single mark.** Let the distinct $t_i\in(0,T)$ be that set, possibly dense. With $A>0$, $a_i>0$, $\sum_i a_i<\infty$, use independent copies and set
$$
 X_\beta=\sum_i\sqrt{a_i}\,e^{-At_i\beta/2}\phi_{\mu e^{-t_i\beta}}^{(i)}
                           +e^{-AT\beta/2}\phi_0 .
$$
The series converges in second norm. The last term gives (1) at $M=\lfloor e^{T\beta}\rfloor$ with any $D>(A+2)T$ eventually. At $t=t_i$, multiply the covariance at lag $\lfloor um\rfloor$ by $m^2 e^{At_i\beta}$. The $i$th contribution tends to $a_iY_\mu(u)$. For each $l\ne i$ it tends to zero, bounded by $C_u a_l \exp(Ax-c_u\mu e^x)$ with $x=(t_i-t_l)\beta$, whose exponential factor is bounded on the whole line. The last term vanishes. Dominated convergence gives the massive normalized limit $Y_\mu(u)/Y_\mu(1)$ along the **whole** sequence at every prescribed $t_i$, although (2) still holds.

**Moving subsequences.** In the same formula keep only one massive component of coefficient $a=1$ and the last massless term. In each integer block $\beta\in[r,r+1)$ list an increasing mesh of distinct $\beta$'s, assigning the massive exponent successively to a grid in $[0,T]$ of spacing at most $r^{-2}$. At each $0<t<T$, choosing the nearest grid exponent in every block gives the same massive normalized return. Choosing an exponent approaching $(t+T)/2$ gives the massless one. Thus massive subsequences are possible at every fixed scale on one list of laws satisfying (1). These scalar controls concern visibility in the named correlations, with no claim of a gapped full product theory.

**Decision.** On a proposed logarithmic calibration, separate the onset of a nonzero normalized signal from the calibration where a physical edge could survive. A single proved floor would constrain every strictly coarser uniform phase rate and almost every coarser visible full limit above. [Finite checks](floor213x.py) test the interval bound, the rounding, and the two distinct spectral controls. The Wilson floor, the correct interacting phase and identification of its total algebra still need proof.
