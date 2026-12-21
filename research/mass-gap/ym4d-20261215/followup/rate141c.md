# RC141. An orientation rate and its order of limits

21 December 2026 UTC. Working proof using [the orientation comparison §§1–3](orientation141.md), [CR141](critic141.md) and, for the calibrated upper only, [MC141](motion141c.md). Independent review is open.

## 1. Every fixed coupling has a limiting rate

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ with $0<\beta<\infty$. Include both spatial halves, the temporal link integrals and gauge projection. For integer $M\ge64$ on the geometry $M\times(2M)^3$ put $r_M=BC/A-1$ as in the orientation comparison, with $A$ at $(2M)^4$. Let $u_M^O,u_M^D$ be the excesses of the ordinary and the Pfaffian sums of CR141 after division by the ordinary Perron value to power $M$. The latter list takes electric character $q=b$ in each magnetic sector $b$, with the ordinary divisor throughout. Define
$$
       f_M=\frac{\log(1+1/r_M)}M,\qquad
       f_M^F=\frac{\log(1+1/u_M^F)}M\quad(F=O,D).
$$
These quantities are finite by §2. Then
$$
 \boxed{\quad \Gamma(\beta)=\lim_{M\to\infty} f_M
       =\sup_{M\ge1024}(f_M-7/M)
       =\lim_{M\to\infty} f_M^D\ \ge\ \lim_{M\to\infty} f_M^O .\quad}    \tag{1}
$$
This function is lower semicontinuous in $\beta$. It is positive exactly when $r_M\le1/316$ at some integer $M\ge1024$.

**Proof.** For either $F$, in either reading of the small torus the same raw sum dominates the projected partition by positivity of its spectral expansion. Also $A$ contains the contribution of the ordinary Perron vector. Therefore
$$
 r_M\le(1+u_M^F)^2-1.
$$
Conversely if $r_M\le1/316$ then $u_M^D\le13r_M$ even if the ordinary sum is the smaller. Indeed in the low-singleton case of the orientation comparison the upper is $h+3w-5m_0/3\le h+12\Delta/(1-8r_M)$. The high case gives $h+6\Delta/(1-20r_M)$ and $h+\Delta\le r_M$. Hence the two functions $f_M,f_M^D$ differ by $O(1/M)$ uniformly. For example when $r_M$ is large, $f_M$ is small and the first inequality bounds $f_M^D$ too.

For all integers $L\ge M\ge1024$ we have
$$
                      f_L\ge f_M-7/M .                              \tag{2}
$$
This is automatic for $r_M>1/316$. Otherwise choose the smaller list at $M$ and write $d_M=7r_M/(1-8r_M)\le1/44$. Keep its logarithm in the second row of CR141. At period $L$ the same list has excess at most
$$
         \exp[-(L/M)\{\log(1/d_M)-3.767(1+1/M)\}] .
$$
Thus $r_L$ is at most three times this bound. Use $\log[7(1+r_M)/(1-8r_M)]+3.767(1+1/M)+\log3<7$ to get (2). The exponent in braces is strictly positive even at the endpoint. For each separate $F$ one likewise has $f_L^F\ge f_M^F-4/M$ by starting at $u_M^F\le1/44$, with the complementary case automatic.

Take the lower limit in $L$ and then the upper limit in $M$. This proves existence and the supremum formula. The comparison with $O$ follows from the first inequality, since $u_M^O\le1$ implies $r_M\le3u_M^O$. Positivity follows from one passing seed, and a positive rate forces eventual passage. Continuity of the finite integrals and (1) give lower semicontinuity. For every $0<a<\Gamma(\beta)$ one can start at a sufficiently large $M$ to obtain centered ordinary neutral norm at most $e^{-a}$ per step on all cubes of side at least $2M$ by CR141. At fixed coupling the stationary Gibbs comparison there gives a unique translation-invariant Gibbs law and centered norm at most $e^{-\Gamma(\beta)}$ on its reflected local completion. This last assertion is for $\Gamma(\beta)>0$.

## 2. A finite upper and the actual spectral edges of the two lists

On a spatial cube with side at least four let $\phi$ be the ordinary positive unit Perron vector, $\lambda$ its eigenvalue and $R$ the ordinary normalized transfer. Use the local mark $p=\operatorname{ReTr} U_{\square}/2$ on one spatial square, $a=\int p\phi^2$ against Haar. Then
$$
 \langle (p-a)\phi,R(p-a)\phi\rangle
            \ge c_\beta=\tfrac14 e^{-84\beta}\min(1,\beta/4)^4 .      \tag{3}
$$
The vector is centered and neutral with squared norm at most one. Its Rayleigh bound gives $r_M\ge h_M\ge c_\beta^M$, where $h_M$ is the ordinary neutral excess, and both $u_M^F$ obey the same lower.

Indeed let $W$ be the spatial half weight and $K$ the tensor product of kernels $k(X,Y)=e^{-\beta}e^{\beta X\cdot Y}$ on unit quaternions. In the indicated quadratic forms vertex projection acts as the identity since both inputs and multipliers are gauge invariant and $K$ commutes with simultaneous gauge transformations. Put $\psi=W\phi$. Then $\lambda\psi=W^2 K\psi$. Changing the four links of the square changes $W^2$ by a factor at most $e^{32\beta}$ from at most sixteen faces, and $K\psi$ by at most $e^{8\beta}$. Thus $\psi\ge e^{-40\beta}\bar\psi$, where the bar averages those four links.

The four-link kernel dominates in quadratic form the orthogonal projection onto $p-a$ times $\kappa=(e^{-\beta}\min(1,\beta/4))^4$. Indeed the first two Taylor terms of $k$ give eigenvalues $e^{-\beta}$ on constants and $e^{-\beta}\beta/4$ on linear coordinates. Every remaining tensor Gram term is positive semidefinite and $p$ is multilinear. Write $K'$ for the other links. Since $\int(p-a)^2=1/4+a^2$ by Haar, applying the projection in the numerator of (3) gives at least
$$
       \frac{\kappa e^{-80\beta}}{4\lambda}
                  \langle\bar\psi,K'\bar\psi\rangle .
$$
This uses entrywise positivity of $K'$ after integrating the local square. The denominator $\lambda=\langle\psi,K\psi\rangle\le\langle\bar\psi,K'\bar\psi\rangle$ uses the four-link kernel bounded by one pointwise. This proves (3).

Suppose now $\Gamma(\beta)>0$. On the side $2M$ write $E_M^F$ for minus the log of the largest remaining eigenvalue of list $F$ after removing the ordinary Perron vector. Then
$$
                  \lim_M E_M^F=\lim_M f_M^F\qquad(F=O,D).           \tag{4}
$$
To see this, start from one fixed passing seed. For $t=\lceil C_\beta\log M\rceil$ and large $M$ the chosen excess on $(2t)^3$ is exponentially small in $t$. Enlarge all three sides to $2M$ by CR141 (5) with $x=t$, costing at most $(2M/t)^3$ on log heat. Choose $C_\beta$ large enough to get ordinary neutral trace at most two there at time $t$. On this same box both traces cost at most sixteen at that time. For $O$ use electric positivity on the eight characters. For $D$ also use the projected twist deletion of CR141 §1. Consequently
$$
       e^{-M E_M^F}\le u_M^F\le15 e^{-(M-t)E_M^F}.
$$
The coefficient in the short time matters. With $M^3$ copies of $1/4$, time $\lfloor\log_2 M\rfloor+1$ still leaves an unbounded tail, while twice this time suffices. The edges are bounded by $-\log c_\beta$ from (3), giving (4) even when the ordinary rate vanishes. This does not identify the limiting edge of the individual ordinary neutral list with $\Gamma$. Additional magnetic states can enter (4).

## 3. A physical rate with fixed-window limits first

At the actual [CQ111](calibrate111.md) finite crossing let $m$ be dyadic, spacing $1/m$, $M=\lceil A m\rceil$ and $q_m(A)=m f_M(\beta_m)$. Both quantities
$$
 \gamma_- =\lim_{A\to\infty}\liminf_m q_m(A),\qquad
 \gamma_+ =\lim_{A\to\infty}\limsup_m q_m(A)                        \tag{5}
$$
exist in $[0,G]$ on the inputs of MC141, with its constant $G$. Indeed (2) gives $q_m(B)\ge q_m(A)-7/A$ for $B\ge A$ and all sufficiently large $m$. Take either inner limit and repeat the argument of (1). The upper follows directly from MC141 (1) at each sufficiently large fixed $A$.

The condition $\gamma_->0$ is equivalent to eventual passage at **one fixed** $A>0$ of $r_{\lceil A m\rceil}\le1/316$. One direction uses (5) and large $A$. Conversely the endpoint exponent $\log44-3.767(1+1/M)$ is bounded below by a positive constant. Its propagation at all longer periods proves positivity in (5). A similar statement holds with $\gamma_+$ and infinitely many passages. For $0<a<\gamma_-$ choose a sufficiently large fixed $A$ with $\liminf_m q_m(A)>a+7/A$. The proof of (2) now gives a uniform centered neutral edge at least $a/m$ on all sufficiently large cubes at each of these cutoffs. On the additional [AP138](application138.md) inputs, CR141 §3 gives the common strictly buffered completion after taking space first at each cutoff. Its centered ratio is at most $e^{-\gamma_- T}$ after every further physical time $T>0$ on each nonzero survivor by letting $a$ increase. The construction and totality questions remain separate.

Equation (1) gives $\gamma_-\le\liminf_m m\Gamma(\beta_m)$. A positive lower bound on the right alone would control the volume-first stationary contractions, but the onset size in (4) can depend on the coupling. For a scalar warning take $q_m(A)=1_{A\ge m}$, satisfying the one-sided comparison exactly. Its limiting value in $A$ at every $m$ is one and both rates in (5) vanish. This is a counterexample to exchanging limits using (2) alone, without claiming a Wilson realization.

**Decision.** Estimate (5) with one fixed physical aspect before trying a cutoff-dependent onset. The physical lower remains open. [Exact controls](rate141c.py) test the costs, saturation, trace window and delayed onset. For context compare the separate bulk-pressure rate in [FR62](force62.md) and the local trial method of [BL132i](band132i.md). Targeted main, open-PR and literature searches on twisted thermal rates and limiting Wilson gaps supplied no further input used here.
