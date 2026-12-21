# CY126. The error of a cyclic exchange and its positive trace

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same family, working proof only. No empirical or framework input. The transfer comparison in §3 includes the two-gap argument of the round 126 lead.

## 1. A positive Fourier integral

Take a probability density $P(x,y)$ relative to a product of probability measures, bounded above and away from zero at each finite size. No bound uniform in size is needed. Use independent reference coordinates $(x_i,y_i)$, $1\le i\le k$, with $y_{k+1}=y_1$ and finite integer $k\ge2$. Set
$$
 A=\prod_i P(x_i,y_i),\qquad B=\prod_i P(x_i,y_{i+1}),\qquad
 M_k=\int\min(A,B),\qquad Q_k=\int\sqrt{AB}.
$$
The optimal probability of error with equal priors is $M_k/2$. Put $D_t(x,y)=P(x,y)^{1/2+it}$ as an integral kernel, $D=D_0$, $\sigma=\|D\|_{\rm op}$ and $\mathcal H=-2\log\sigma$. Then
$$
 \begin{aligned}
 \psi(t)&=\int\sqrt{AB}\,e^{it\log(A/B)}
          =\operatorname{Tr}[(D_t D_t^*)^k]\ge0,\\
 M_k&=\int_{\mathbb R}\psi(t)\,\frac{dt}{2\pi(1/4+t^2)},\qquad
 e^{-k\mathcal H}\le Q_k=\psi(0)\le e^{-(k-1)\mathcal H}.       \tag{1}
 \end{aligned}
$$
Integrating each $y_i$ pairs the two kernels with matching second coordinate. All operators $D_t$ have squared Hilbert–Schmidt norm one. The trace bounds follow from the largest squared singular value $\sigma^2$ and the sum one of all squared singular values. The Fourier density integrates against $e^{itv}$ to $e^{-|v|/2}$, as follows by integrating the two exponentials on the two half-lines for the forward transform and Fourier inversion. Alternatively close the contour above for $v\ge0$, below otherwise, using the two poles at $\pm i/2$ and an arc contribution $O(1/R)$ on radius $R$. Apply this to $v=\log(A/B)$ and use absolute integrability. Nonnegativity here holds after integrating over all the records at fixed frequency.

## 2. A lower prefactor independent of the alphabet

Write $Q_1=1$, $R_k=\log(Q_{k-1}/Q_k)$. Then
$$
 \boxed{\qquad \frac{Q_k}{3\pi\sqrt{k}\,(6+R_k)}
          \ \le\ M_k\ \le\ Q_k,\qquad
          0\le R_k\le 2\mathcal H .\qquad}                       \tag{2}
$$
Indeed $Q_k$ decreases and is log convex by Cauchy on the power sums. Hence $R_k\le-\log Q_2\le2\mathcal H$. In particular $-\log M_k/k\to\mathcal H$ for each fixed density. For changing densities and growing $k$, (1)–(2) are finite inequalities. No interchange of limits is needed.

**The edge law.** Give the $2k$ coordinates normalized density $\sqrt{AB}/Q_k$. Every edge $(x_i,y_i)$ or $(x_i,y_{i+1})$ has the same law by rotations and reversal of this cycle. Set $T=(DD^*)^{k-1}D$. Integrating along the other $2k-1$ edges gives the common density
$$
 \gamma(x,y)=D(x,y)T(x,y)/Q_k,\qquad
 f(x)^2=\int\gamma(x,y)\,dy,\qquad g(y)^2=\int\gamma(x,y)\,dx .
$$
All these quantities are positive. Put
$$
 L=\log(P/(f^2g^2)),\qquad J=T/(Q_k f g).
$$
We have $E_\gamma e^{-L/2}=\langle f,Tg\rangle/Q_k\le e^{R_k/2}$, since $\|T\|_{\rm op}=\sigma^{2k-1}\le\sqrt{Q_k Q_{k-1}}$. Also
$$
                E_\gamma J^2\le Q_{k-1}/Q_k,\qquad
                E_\gamma(e^{L/2}/J)=1 .                            \tag{3}
$$
For the first bound split the $2k-1$ edge path for $T(x,y)$ after $k$ edges. The two path kernels are connected by one integral. Cauchy on that integral gives $T(x,y)^2\le Q_k f(x)^2 U(y)$, where $U(y)$ is the diagonal of $(D^*D)^{k-1}$. In fact squaring and integrating each path kernel against its reversed copy gives the two closed paths of lengths $2k$ and $2k-2$ at $x,y$ respectively. Thus $\int U=Q_{k-1}$, and averaging $J^2\le U(y)/(Q_k g(y)^2)$ under $\gamma$ proves the bound. The second identity in (3) just integrates $P$.

Hölder gives $E_\gamma e^{L/3}\le (E_\gamma(e^{L/2}/J))^{2/3}(E_\gamma J^2)^{1/3}\le e^{R_k/3}$. Therefore
$$
 \Pr_\gamma(|L|>R_k+u)\le 2e^{-u/3}\quad(u\ge0),\qquad
 \|L\|_{L^2(\gamma)}\le R_k+6.
$$
The last inequality uses the second moment of $(|L|-R_k)_+$, bounded by $\int_0^\infty 4u e^{-u/3}du=36$.

**A second derivative.** Replace $D_t$ by $D\,e^{itL}$ entrywise. This leaves $\psi(t)$ unchanged because the extra terms depend on one endpoint at a time and cancel around the cycle. Let $B_t$ denote this modified operator times its adjoint, $B_0=DD^*$. Differentiation is justified in Hilbert–Schmidt norm for the factors and trace norm for their products since the logarithms are bounded at each fixed size. Then
$$
 \psi''(0)=k\operatorname{Tr}(B_0^{k-1}B_0'')
       +k\sum_{j=0}^{k-2}\operatorname{Tr}(B_0^j B_0' B_0^{k-2-j} B_0').
$$
Every term of the sum is nonnegative, a squared Hilbert–Schmidt norm since $B_0'$ is self-adjoint. The first trace without $k$ is minus the cycle integral of $(L(x_i,y_i)-L(x_{i-1},y_i))^2$ against $\sqrt{AB}$. Thus
$$
 \int\sqrt{AB}\,(\log(A/B))^2=-\psi''(0)\le4kQ_k(R_k+6)^2.
$$
Use $\cos v\ge1-v^2/2$ to obtain $\psi(t)\ge Q_k/2$ for $|t|\le[3\sqrt{k}(R_k+6)]^{-1}$. The Fourier weight there is at least $1/\pi$, and the rest contributes nonnegatively. This proves (2). A simpler bound using only $\Delta=\sup\log P-\inf\log P$ follows from $|\log(A/B)|\le k\Delta$ in (1), giving $M_k\ge Q_k/[2\pi(1+k\Delta)]$ by integrating $|t|\le1/[2(1+k\Delta)]$.

## 3. Both gaps and the neutral transfer

Take the ordinary isotropic four-dimensional pure Wilson SU(2) comparison circle in [NW124 §2](neutral124.md), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face, both spatial halves and all temporal transports. Use its actual Perron-normalized transfer $R$ and two flat spatial center averages, one in each gap. In stationary coordinates with Perron law $\pi$, write $K_j$ for the kernel of $P_0 R^j$ and $Z_j=\operatorname{Tr}P_0 R^j$, $g_j=\log Z_j$. Use antipodal $h$-step slabs at even period $p=2(r+h)$, $r\ge1$, $h\ge0$. Under two independent stationary slabs with endpoints $(X,X'),(Y',Y)$ in time order the joint density is
$$
           K_r(X,Y)K_r(X',Y')/Z_p .
$$
Take $P$ the law of any two records obtained by separate channels from these slabs, the same pair of channels in every copy. At fixed finite size the one-step positive continuous kernel on compact row space has a positive continuous Perron function. Thus both gap densities are bounded above and away from zero. The same holds for the projected density by conditioning in the independent reference. Then
$$
            \boxed{\quad M_k\ge (64/81) Z_{2r}^{-2k}Z_p^{-k} .\quad}  \tag{4}
$$
In particular the cost of width $h$ is paid in the earlier heat. The lower needs no successful conditional reconstruction.

**The two ends.** Projection through the local channels can only increase the common mass, because the independent product of channels commutes with the permutation of the second records. For the full slabs set $K=K_r$, $A_0=\prod_i K(X_i,Y_i)$, $B_0=\prod_i K(X_i,Y_{i+1})$ and $F=\min(A_0,B_0)$. Use primes for the other endpoints. Both terms in the minimum of $A_0A_0'$ and $B_0B_0'$ dominate $FF'$. By reversibility and positivity of the **ordinary** within-slab transfer,
$$
       M_k\ge Z_p^{-k}\langle F,(R^h)^{\otimes 2k}F\rangle_{\pi^{2k}}
               \ge Z_p^{-k}\left(\int F\,d\pi^{2k}\right)^2 .          \tag{5}
$$
Indeed the constant has eigenvalue one, and its orthogonal complement has nonnegative quadratic form. This step uses no independence between the two endpoints of any slab.

For a direct bound set $J=Z_{2r}=\int K^2\,d\pi^2$ and $C=\min(K,J)$. Since $\int K=1$ and $(x-J)_+\le x^2/(4J)$, $\int C\ge3/4$. Pointwise
$$
       F\ge J^{-k}\prod_i C(X_i,Y_i) C(X_i,Y_{i+1}),
$$
since either product of $k$ clipped factors is at most $J^k$. Integrating gives $J^{-k}\operatorname{Tr}[(C C^*)^k]\ge J^{-k}(\int C)^{2k}$. This proves (4) with $(3/4)^{4k}$ instead of $64/81$.

**Removing the exponential loss.** Apply (1) on the single gap with density $K$ in place of $P$. Its trace at $t$ is at least $|\int K^{1/2+it}\,d\pi^2|^{2k}$ by testing on constants. Hence $\int F\ge E\min(U,U')$ where $U,U'$ are independent, each the product of $k$ independent values $K(x,y)$ drawn under $\pi^2$. Indeed integrate the last power against the same Fourier weight. Here $EU=1$, $EU^2=J^k$. For $S(v)=\Pr(U>v)$, $v\ge0$, we have
$$
 E\min(U,U')=\int S^2,\qquad \int S=1,\qquad \int v S(v)\,dv=J^k/2 .
$$
Cauchy against $(1-v/b)_+$ gives $\int S^2\ge 3(1-J^k/(2b))^2/b$ for $b>J^k/2$. Take $b=3J^k/2$ to obtain $8/(9J^k)$. Squaring in (5) proves (4).

For [ET126 (1)](tensor126.md)'s wall records with its explicit size and padding premises, its upper gives $g_p\le(1+\epsilon)\mathcal H+m^{-A}$. Indeed for a product test $Q$ of positive affinity with $P$, take the normalized tilt proportional to $\sqrt{PQ}$. Its information is bounded by its divergence to $Q$, and the sum of the divergences to $P,Q$ equals minus twice the log affinity. Both divergences are finite by $\sqrt x|\log x|\le C(1+x)$. Optimize over product tests. Thus
$$
             M_k\le\exp[-(k-1)(g_p-m^{-A})/(1+\epsilon)].
$$
The width in (4) must enclose the actual observed records, including their padding. Equations (1)–(5) permit changing $k$ with size, at each cutoff finite. A sufficiently small heat at the earlier period, a sufficient lower on the actual exchange error independent of that heat, phase identification and an unconditional physical edge all remain open.
