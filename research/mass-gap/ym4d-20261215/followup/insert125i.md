# MI125i. Arbitrary spatial periods and an attained maximum for insertions

21 December 2026 UTC. Working proof under the Wilson and plane hypotheses of [RP125i](project125i.md) and [TS73 (5)–(6)](seam73.md). Independent checks outstanding.

## 1. Leave the last strip unmarked

Take ordinary periodic sides $N_1,N_2,N_3$, even temporal length $n\ge4$, and $d=L+2$ as in RP125i. Let $q_i=2\lfloor N_i/(2d)\rfloor\ge2$, $Q=q_1 q_2 q_3$, $W=N_1N_2N_3$, $V=L^3$. Write $G_{n,\mathbf N}$ for log normalized heat on these sides. The finite bound in RP125i (2) becomes
$$
 \boxed{\displaystyle
 \log\|\rho_D^{(n,\mathbf N)}\|
       \le -G_{n,\mathbf N}/Q+18\beta(W/Q-V).}                    \tag{1}
$$
There is no need to shorten the period when repeating the observation. A change of partition function on the first axis could be multiplied by the number of later copies.

Indeed use the same marked strip $A$ and ordinary spatial transfer $S$ in one axis of length $N$, $q=2\lfloor N/(2d)\rfloor$. $S$ is positive semidefinite. With normal links frozen to identity the middle kernel is a product of $\exp(\beta u\cdot v)$ on unit quaternions, positive semidefinite by the tensor power series. Integrating normal links inserts a vertex gauge average on one slice. This orthogonal projection commutes with the frozen kernel by simultaneous gauge invariance. Multiplication on both sides by the tangential half weights preserves positivity. In particular fractional powers used below make sense for odd sides too.

Use unnormalized traces
$$
 z_1=\operatorname{Tr} A S^{N-d},\qquad
 z_{2k}=\operatorname{Tr}(AA^*)^k S^{N-2kd},\quad 0\le k\le q/2 .
$$
Power zero is the identity. Hilbert–Schmidt Cauchy on $S^{N/2}$ and $S^{N/2-d}A$ gives $|z_1|^2\le z_0z_2$. In orthonormal eigenbases of $AA^*$ and $S$, respectively,
$$
     z_{2k}=\sum_{a,b}\lambda_a^k\sigma_b^{N-2kd}
                                   |\langle e_a,h_b\rangle|^2 .
$$
Ordinary Hölder at the two ends gives $z_2\le z_0^{1-2/q}z_q^{2/q}$, with equality when $q=2$. The nonnegative series includes the null spaces with zeroth powers equal to one. Thus $|z_1/z_0|^q\le z_q/z_0$ with the **same denominator**. Only integer strips occur in the actual insertion on the right, leaving $N-qd$ ordinary steps together at the end. Repeat along the remaining axes. Now exactly $3(W-QV)$ links need to be freed at the one split row. The RP125i §2 argument costs at most $6\beta$ each and proves (1).

For common local limits take $n\to\infty$, $n/\min_i N_i\to0$. The rectangular analogue of RP125i (1) follows by tiling a common multiple along all three axes, with at most $C nW\sum_i N_i^{-1}$ changed plaquettes per tile for the trace, and the corresponding comparison for the leading power. Hence $G_{n,\mathbf N}/W\to s_*$. At fixed $L$, $W/Q\to d^3$. The identification in RP125i §3 now gives its (3) and (5) with no arithmetic restriction on the sides. [OH125i](overlap125i.md), [RS125i](residual125i.md) and [AE125i](annulus125i.md) therefore hold throughout this enlarged class. The small temporal aspect remains important. No passage to arbitrary phases is claimed.

## 2. The largest ratio to a thermal insertion

On that infinite law consider the ordinary periodic transfer $P=P_L$ of the smaller cube. Write $G_B=\log\operatorname{Tr}P^B$, $\theta_B=e^{-G_B}P^B$ for even $B=2j\ge4$. Take the ratio
$$
  \mathcal R_L(B)=\sup_{v\ge0,\ \|v\|_2=1}
   \frac{\langle v,\rho_D v\rangle}{\langle v,\theta_B v\rangle} .
$$
The denominator is strictly positive on these vectors. There is no optimization over vectors of varying sign. For even $K\ge2$,
$$
 \boxed{\displaystyle
 G_B-G_{B+K}-C\beta K L^2 \le
 \log\frac{\operatorname{Tr}\rho_D P^K}{\operatorname{Tr}\theta_B P^K}
 \le \log\mathcal R_L(B)
 \le G_B-s_*V+C\beta B L^2 .}                                    \tag{2}
$$
Thus the **single explicit insertion** $P^K$ attains the maximum to $o(V)$ in log for any $K\to\infty$, $K=o(L)$ and $B=o(L)$. At fixed $B$ both log ratios divided by $V$ converge to $a(B)-s_*$. This is the same as the order-two divergence in [RS125i (2)](residual125i.md), here using a deterministic positive test without knowing the true exterior law.

For detail use $C(x,b)=f_b(x)$ as an operator, $\rho_D=CC^*$, and the nonnegativity-preserving exterior contraction $M$ of OH125i (3). Fixing $f$ by the full transfer gives on nonnegative kernels
$$
                 C \le e^{C_0\beta j L^2}P^j C(M^j)^* .
$$
Therefore for every nonnegative $v$,
$$
 \|C^*v\|^2\le e^{2C_0\beta jL^2}\|M^j C^*P^j v\|^2
       \le e^{2C_0\beta j L^2}\|\rho_D\|\langle v,P^{2j}v\rangle .
$$
Use RP125i (3). At a **fixed row** $x$ the same proof takes the norm of the section $f_\cdot(x)$, with input vector $P^j(x,\cdot)$ to $C^*$. Hence the ordinary density $\pi$ satisfies
$$
 \boxed{\displaystyle
       \pi(x)\le e^{-s_*V+C\beta B L^2}P^B(x,x) .}                 \tag{3}
$$
This holds everywhere by continuity from the finite Gibbs rule. In particular even the order-infinity divergence of the actual marginal from the thermal marginal per volume vanishes at late $B=o(L)$. There is no reversal of the ratio.

The insertion $P^K$ is an integral of rank-one tests with vectors $P^{K/2}(\cdot,z)\ge0$, so its ratio is bounded above by the same supremum. For the other side apply the kernel inequality at $j=K/2$ in Hilbert–Schmidt norm:
$$
    1=\|C\|_{\rm HS}^2\le e^{C_0\beta K L^2}\|P^{K/2}C\|_{\rm HS}^2
      = e^{C_0\beta K L^2}\operatorname{Tr}\rho_D P^K .
$$
The denominator is $e^{G_{B+K}-G_B}$, proving (2). Both tests are ordinary split-row observables via RP125i (4), integrating the nonnegative vectors for the second. That representation uses the infinite state at the numerator and the **finite periodic** cube at the denominator with the corresponding departure weights.

## 3. Which pressure is lost

At $K=B$ the insertion tests the decrease $G_B-G_{2B}$ up to a surface cost. Even maximizing over nonnegative vectors at every size recovers only $a(B)-s_*$ in rate. In contrast [FR62 (7)](force62.md) uses $2a(B)-a(2B)$, which retains the residual. There is no implication from equality of the late rates of thermal and infinite-row readings to a vanishing $s_*$, let alone a positive physical exponent.
