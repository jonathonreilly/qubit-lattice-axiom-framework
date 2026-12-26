# GT200. One Gibbs perturbation and signed shell differences

26 December 2026 UTC. Use the supplied isotropic four-dimensional SU(2) Wilson transfer of [TA200](thermal200.md), normalized by its top value with probability Haar, and its $H,\rho_\tau,\rho_T,J$ and $n$ filtered operators $B_i$ in the upward interval $(e,E)$. This argument replaces TA200 (3) by one static signed estimate. It does not give that estimate on an interacting Wilson sequence.

## 1. Finite comparison

Put $t=\alpha T$, $r=e^{-t}$ and $\operatorname{Re}X=(X+X^*)/2$. Define
$$
 W=\sum_i\big\{r[(1+t)B_i^* B_i-T\operatorname{Re}(B_i^*[H,B_i])]-B_i B_i^*\big\},
 \qquad R(V)=\sum_i\operatorname{Re}(B_i^*[B_i,V]).
$$
Choose $V=W$ or the scalar average of $W$ on each energy eigenspace below. For $\lambda\ge0$ set $D_\lambda=TH-\lambda V$, $Z_\lambda=\operatorname{Tr}\exp(-D_\lambda)$ and $\gamma_\lambda=\exp(-D_\lambda)/Z_\lambda$. For both choices $\operatorname{Tr}\gamma_\lambda V=\operatorname{Tr}\gamma_\lambda W$. If $M\ge0$ bounds $\operatorname{Tr}\gamma_u R(V)$ from above for $0\le u\le\lambda$, then
$$
 \boxed{J\ge\lambda\operatorname{Tr}\rho_\tau V-\tfrac12\lambda^2r M.} \tag{1}
$$
In particular one may take the positive part of the top of the spectrum of $R(V)$.

Indeed, in the eigenbasis of $D_u$, weight each matrix entry of $B_i$ squared by the Gibbs probability of its input. Reweighting by $\exp(-x)$, for output minus input eigenvalue $x$, gives the output probability. Use $\exp(-x)\ge r(1+t-x)$ and sum. Thus
$$
 \operatorname{Tr}\gamma_u B_i B_i^*
 \ge r\operatorname{Tr}\gamma_u[(1+t)B_i^* B_i-\operatorname{Re}(B_i^*[D_u,B_i])].
$$
As $[D_u,B_i]=T[H,B_i]+u[B_i,V]$, this gives $\operatorname{Tr}\gamma_u W\le ur\operatorname{Tr}\gamma_u R(V)$. Integrate the derivative of $\log Z_u$ and use
$D(\rho_\tau\Vert\gamma_\lambda)=J-\lambda\operatorname{Tr}\rho_\tau V+\log(Z_\lambda/Z_0)\ge0$.
For the compact transfer, $H$ has discrete spectrum on the support, finite multiplicities and heat moments near the times used. Bounded $V$ preserves the domain and shifts ordered eigenvalues by at most $u\|V\|$ by min-max. The weighted absolute first difference moment is finite by Cauchy–Schwarz and the bounded commutator $[D_u,B_i]$. For the derivative, the bounded perturbation expansion between heat factors converges in trace norm. Schatten Hölder with exponents reciprocal to the heat fractions bounds its order $k$ at increment $h$ by $Z_u |h|^k\|V\|^k/k!$. Cyclicity gives the first derivative even for $V=W$ not commuting with $H$.

## 2. A scalar test

Write $g_d=\operatorname{rank}P_d$, $X_d=\operatorname{Tr}(P_d X)/g_d$, $a_{df}=\sum_i\|P_f B_iP_d\|_{HS}^2/g_d$. For $V=\sum_d W_dP_d$ the needed equality of traces follows from scalar weights. Direct substitution gives
$$
 V_d=r\sum_f(1+t-T(f-d))a_{df}-\sum_f(g_f/g_d)a_{fd},
 \qquad R(V)_d=\sum_f a_{df}(V_d-V_f).                         \tag{2}
$$
Now $M=\max(0,\sup_d R(V)_d)$ suffices. Only a one-sided weighted sum is required. One may also bound the expectation in (1) directly. The rates satisfy $\sum_f a_{df}\le\sum_i\|B_i\|^2$. In both versions $\operatorname{Tr}\rho_\tau V=\operatorname{Tr}\rho_\tau W$. For translates with common cold weight $w$ the upward support gives
$$
 \operatorname{Tr}\rho_\tau V\ge nr[1+(\alpha-E)T-e^{t-\tau e}]w. \tag{3}
$$
Here the negative term follows from exchanging input and output Gibbs weights at $\tau$. Use the scaling and strict choices $E<\alpha<\min(be,(3-\delta)/C)$ of TA200 §3. If $M\le nL^{o(1)}$ on $0\le u\le1$, choose $\lambda=(1+M/n)^{-1}$. A subsequence with $w$ bounded below would force $J\gtrsim \lambda nr T$, contradicting TA200 (4). More generally an exponent loss $M\le nL^{\kappa+o(1)}$, $\kappa\ge0$, suffices when $\alpha C+\kappa<3-\delta$. The same total thermal identification and separate vacuum obligation apply.

## 3. A distinction with commuting marks

Take $N=n+1$ independent two-state sites of energy $\mu>0$ per occupied site. The marks $X_0X_i$, $1\le i\le n$, flip the common site and site $i$. They commute. Filter at $2\mu$ with value one, retaining just $B_i=|11\rangle\langle00|$ on these two sites. For $k$ occupied sites, uniform averaging gives
$$
 V_{k\mu}=\frac{a(N-k)(N-k-1)-k(k-1)}{N},
 \qquad a=r(1+t-2\mu T).
$$
Indeed the two terms count available pairs of zeros and ones sharing the common site. For $\alpha>2\mu$, $0<a\le1$ and each allowed two-step difference is bounded by four in magnitude. Hence $M\le4n$ in (2).

By contrast, use $p=r$ and $np\to\infty$ in TA200 with small fixed $\theta,\varepsilon>0$. Write $q=(1+e^{\tau\mu})^{-1}$ and let $z_j$ be the probability that site zero is empty after $j$ steps. Unused sites remain independent of all used ones. The reduced state of the common site stays diagonal by tracing out the new site at each step. Thus
$$
 z_j=q+(1-p\sin^2\theta)(z_{j-1}-q),\qquad z_0=1-q.
$$
For the next unused test the occupied reading $A$ on that input is
$[\sin^2\theta\,z_j(1-q)+\cos^2\theta\,(1-z_j)q]/(1+\varepsilon)$.
Its change at $j=n-1$ from the initial value tends in magnitude to $\sin^2\theta/(1+\varepsilon)$ as $T,\tau\to\infty$. Telescoping forces the sum in TA200 (3) to be at least a constant times $1/p$, a power of $L$ in the stated scaling. This separates the two cost tests. These marks have a shared site and the example does not pass the simultaneous small-$J$ test for excluding $2\mu$.

Conversely repeating one identical raising operator of energy $\mu$ on a single bit gives $V_0=nr(1+t-T\mu)$ and $V_\mu=-n$. Thus (2) costs at least $n^2$ when $\alpha>\mu$. Commutation of raw marks alone is insufficient. [Finite diagnostics](outside200.py) test the noncommuting tilt, the scalar formula and both shared-site controls.

## 4. Contact and decision

[Hamza Fawzi, Omar Fawzi and Samuel O. Scalet, Theorem 3.1 (33b) and (34e)](https://arxiv.org/pdf/2311.18706#page=9) give the Araki–Sewell energy–entropy balance and constrain local marginals with it. Optimizing the scalar tangent above for one operator gives that balance. Here the tangent is fixed before the change of Gibbs state. The proof above works directly on the cutoff spectrum and imports no locality of a lattice logarithm or thermodynamic-limit characterization. Main and open PR searches for “Gibbs tilt”, “KMS energy entropy” and “Wilson thermal activation” gave no matches. No priority inference.

Test the signed differences in (2) on the normalized interacting transfer beside the one-sided heat cost. If sparse levels make this estimate too expensive, retain the unaveraged operator version or test a smoothed energy average. No physical gap, vacuum simplicity or total identification is derived. Working argument only.
