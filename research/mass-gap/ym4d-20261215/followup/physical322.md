# PB322. A Wilson observation at positive physical lag

31 December 2026 UTC. Working derivation and [finite challenges](physical322.py). An entire further physical propagation can enter the observation, with **both marginals exactly thermal**. No slow/fast split, multiplicity bound or limit error enters the lower estimate. The absolute upper is open. A family of fast states can falsify that upper even in a gapped comparison.

## 1. The test

Take the four-dimensional isotropic pure SU(2) Wilson torus, probability Haar, positive-face cost $\beta(1-\operatorname{Tr}U_f/2)$, $0<\beta<\infty$, periodic spatial side $s\ge4$, $4\mid t$, $t\ge4$. Use both spatial half actions, integrated temporal links and $R=T/\|T\|$ on the entire invariant row space, zero on the remainder. Write $\Omega$ for the positive unit Perron function. For ratios $r_i>0$ with multiplicities and real orthonormal eigenfunctions $\psi_i$ put
$$
 Z_j=\operatorname{Tr}R^j,\quad p_i=r_i^t/Z_t,\quad P=\sum p_i^2,\quad
 W=R^{t/2}/\sqrt{Z_t},\qquad \mu(x)=(W^2)(x,x)=g(x)^2 .
$$
Thus $W(x,y)^2$ is the **pointwise** density of opposite rows of one ordinary period-$t$ circle. Take $1\le l\le t/4$, $\lambda=4l/t$. Draw $h$ with density $\mu$. For a positive continuous $f$ set
$$
 k_h(x)=R^l(h,x)/f(x),\qquad
 D_f(h)=\frac{\iint k_h(x) k_h(y) W(x,y)^2\,dx\,dy}
                  {(\int k_h(x)\mu(x)\,dx)^2},\qquad \Phi_f=\log D_f.
$$
Any of the following choices suffices.

* $f=g$ uses only a finite circle and a finite slab. Common scalars cancel, so one may use $T^l(h,x)/\sqrt{T^t(x,x)}$.
* $f=\Omega$ gives, up to a scalar depending only on $h$, the actual stationary Markov transition density from $x$ to $h$ after $l$ steps. The outer $h$ is still a thermal row. The output distribution of that channel on a thermal input may differ.
* $f=R^lv$ where $v(R^lv)=\mu$ pointwise gives a reversible channel on the thermal law itself. Two conditionally independent uses on the opposite rows are evaluated at the **same** $h$.

Put $H_*=H_2((1+\sqrt{.58})/2)$ in nats, $L_*=-\frac12\log .79$ and $C_\lambda=2+(1-\lambda)7/2+\lambda L_*$. Then
$$
 \boxed{\quad P\le .79\ \Longrightarrow\
 E_\mu\min(\Phi_f,C_\lambda)\ \ge\ (1-\lambda)H_*+\lambda L_* .\quad}       \tag{1}
$$
In particular take $8\mid t$, $l=t/8$. The cap can be increased to four. A strict limiting upper below $(H_*+L_*)/2$ suffices for [SD311 (1)](drift311.md) at $s=2t$, $t/m\to B_*>0$ on the same tuning, including $\beta/\log m\to c>0$. The extra propagation has a **positive physical duration** $B_*/8$. This changes the observation from [SP321](soft321.md). It does not assert that independent link noise at fixed precision detects all levels.

## 2. Retain the common vector before squaring

Write $A=R^l(g^2/f)$, $B=R^lf$, $b=AB/g^2$, and $y_i(h)=p_i\psi_i(h)^2/\mu(h)$, so $\sum_i y_i=1$, $E_\mu y_i=p_i$. Pointwise
$$
 \sqrt{D_f(h)}\,b(h)\ \ge\
 \sum_i y_i(h)\,p_i^{-(1-\lambda)/2}Z_t^{\lambda/2}.                     \tag{2}
$$
Indeed let $u(x)=(p_i^{1/4}\psi_i(x))_i$. Its Gram kernel is $W$ by the two quarter-period columns. Its squared norm is the bounded continuous diagonal of $W$. The Hilbert–Schmidt norm of
$$
 M_h=A(h)^{-1}\int k_h(x)u(x)u(x)^*\,dx
     =\frac{B(h)}{A(h)}E_{\nu_h}[(u/f)(u/f)^*],\qquad
 \nu_h(dx)=R^l(h,x)f(x)\,dx/B(h)
$$
is $\sqrt{D_f}$. The covariance is positive. Testing on the direction of the mean gives
$$
 \sqrt{D_f}\ \ge\ \frac{B}{A}\|E_{\nu_h}(u/f)\|^2
   =\frac{\sum_i\sqrt{p_i}\,r_i^{2l}\psi_i(h)^2}{A(h)B(h)}.
$$
This proves (2). The charge is exactly $r_i^{2l}$ in this comparison. At $l=t/4$ the right side of (2) equals $\sqrt{Z_t}$. Also $D_f\ge1$ by conditional independence of the opposite rows given their two bisectors.

For $f=g$, $\int\mu b=\|R^lg\|^2\le1$. For $f=\Omega$ it is $\langle g^2/\Omega,R^{2l}\Omega\rangle=1$. In the scaled case $A=f$, $B=R^{2l}v$, so $\int\mu b=\langle v,R^{3l}v\rangle\le\langle v,R^lv\rangle=1$ by positivity and contraction. More generally if $\int\mu b\le1+\epsilon$ with $\epsilon\ge0$, subtract $2\epsilon$ in (1). For example $|\log(f/g)|\le d$ up to a constant permits $\epsilon=e^{2d}-1$.

Take logs in (2) and apply scalar Jensen. If $P\le.79$, $1/Z_t=\max p_i\le\sqrt{.79}$, giving
$$
 \Phi_f\ge\sum_i y_i[(1-\lambda)\min(-\log p_i,7/2)+\lambda L_*]-2\log b .
$$
Integrate only on $S=\{\Phi_f<C_\lambda\}$. The log costs at most $2\int_S(b-1)d\mu\le2\epsilon+2\mu(S^c)$. On $S^c$ the bracket costs at most $C_\lambda-2$, precisely leaving the two units needed. Without a cap or the purity hypothesis the same proof gives
$$
 E_\mu\Phi_f\ge(1-\lambda)H(p)+\lambda\log Z_t-2\epsilon .
                                                                         \tag{3}
$$
One may first truncate nonnegative spectral log costs. Thus for all three choices $E_\mu\Phi_f\ge\log Z_t$ for [GA30.5](activation30.md#limits-and-discrimination), using $H(p)\ge-\log\max p_i$.

As in [OP321 (7)](pin321.md), the capped spectral mean with $7/2$ in place of four is at least $H_*$ under $P\le .79$. Put $z=\max p_i$, $x_*=(1+\sqrt{.58})/2$. For $z\le1/2$ use $\log 2$, and for $1/2<z\le x_*$ use $H_2(z)$ since every other atom is $\le1-z$ and $-\log(1-x_*)<7/2$. Above $x_*$ every other atom is $\le w=\sqrt{.79-z^2}\le1-z$. For $w<e^{-7/2}$ their cost is at least $(7/2)(1-\sqrt{.79})>H_*$. Otherwise $-z\log z-(1-z)\log w$ is nondecreasing there, with derivative at least $z/w-1-\log(z/w)$. This proves (1).

**Smaller cap.** One can replace $7/2$ by $c=2.35$ throughout this proof, including in $C_\lambda$. As in [GN322 §5](noise322.md), $-\log(1-x_*)<c$. When $w<e^{-c}$ retain the largest atom too. The lower $-z\log z+c(1-z)$ decreases to at least $-\sqrt{.79}\log\sqrt{.79}+c(1-\sqrt{.79})>.366>H_*$. No other branch changes. At $l=t/8$ this reduces the sufficient outer cap to $2+(2.35+L_*)/2<3.234$ without lowering the required margin. For a cap of four the shorter propagation $l=t/24$ ($24\mid t$) also works, raising the threshold to $(5H_*+L_*)/6$. These are different observations, with no assertion of monotonicity in $l$.

## 3. A genuine self-coupling and a bound on the excess

On the compact row the kernel of $R^l$ is continuous and strictly positive. On nonnegative continuous densities of integral one apply $v\mapsto\mu/(R^lv)$ and renormalize to integral one. This map is continuous with relatively compact image by uniform upper and positive lower kernel bounds and uniform continuity. Schauder and a scalar rescaling give $v(R^lv)=\mu$. Uniqueness follows by pairing $v-w$ against $R^l(v-w)=\mu(1/v-1/w)$ for two solutions. The channel $Q(x,dh)=v(h)k_h(x)dh$ now has symmetric joint density $v(x)R^l(x,h)v(h)$ under $\mu$. With densities relative to $\mu$, let $C(x,y)=W(x,y)^2/(\mu(x)\mu(y))$. Then
$$
 D_f(h)-1=[Q(C-\mathbf1\mathbf1^*)Q](h,h)\ge0 .                         \tag{4}
$$
Here $C$ is a positive semidefinite Markov contraction by the Gram square. Thus $E_\mu D_f=\operatorname{Tr}CQ^2\le\operatorname{Tr} Q^2$. The latter may see many fast states.

For $f=g$, put $J(x,y)=W(x,y)^2/(g(x)g(y))$ on Haar, the conjugate of $C$. Then
$$
 D_g(h)-1=\frac{[R^l(J-gg^*)R^l](h,h)}{(R^lg)(h)^2}.
$$
Its integral weighted by $b=(R^lg/g)^2$ is at most $Z_{2l}-1/Z_t$ by $J\le I$ and $\|R^lg\|^2\ge\langle g,\Omega\rangle^2\ge1/Z_t$. In fact $R^lg\ge\Omega/\sqrt{Z_t}$ pointwise, so $E_\mu(1-b)_+\le1-1/Z_t$. For any $c\ge0$ this proves
$$
 E_\mu\min(\Phi_g,c)\le Z_{2l}-1/Z_t+c(1-1/Z_t).                     \tag{5}
$$
The earlier heat on the right may be harder than the target.

## 4. Two adverse families

Take the symmetric reset on $n$ equally likely states with eigenvalue one on constants and common ratio $\rho$ on their complement. Write $a=\rho^{t/2}$. The opposite-row conditional has eigenvalue $(2a+(n-2)a^2)/(1+(n-1)a^2)$ on that complement, by squaring entries. All three normalizations agree, giving
$$
 D_f-1=(n-1)a^\lambda\frac{2a+(n-2)a^2}{1+(n-1)a^2}.                 \tag{6}
$$
For $a=n^{-3/5}$, $Z_t-1=(n-1)a^2\to0$ while (6) diverges even at $\lambda=1$. At fixed $t/m$ the physical edge tends to infinity. Thus a vanishing same-period heat excess cannot generally replace the earlier one in (5), even with the cap outside the pin. At $\lambda=1$ the mean-vector lower used for $f=g$ in (2), in contrast with the full second moment, integrates on inversion to $\langle g,Wg\rangle$, the affinity already used in [CR59 (4)](critic59.md).

Conversely take $n$ independent symmetric signs, each with $z=\rho^t=1/n$. Then $P=((1+z^2)/(1+z)^2)^n\to e^{-2}$, but
$$
 D_f=(1+2\sqrt z\,z^{\lambda/2}/(1+z))^n\to1
 \quad\text{for every fixed }\lambda>1 .
$$
The comparison cannot extend to a longer fixed fraction in this class. Replacing $Q$ by the thermal opposite-row kernel $C$ also fails, with $D=(1+(2\sqrt z/(1+z))^3)^n$. These are obstructions to the estimates for abstract positive transfers, with no Wilson counterexample inferred.

For a single reset sign, $\rho=e^{-1/m}$ passes the upper at sufficiently large fixed $B_*$, whereas $\rho=e^{-1/m^2}$ gives $D\to2$. A rare collapsing asymmetric reset still has $P\to1/2$ regardless of its stationary mass. Six real massless oscillators at energy $2\pi/s$ give $P=\tanh^6(\pi/2)<.61$ at $s=2t$. A diagonal matrix realization on occupation numbers gives $D=1/p_i$ for positive $f$ but **does not have a strictly positive Perron vector** on those rows. It cannot justify the $f=\Omega$ comparison.

Here is a direct test for all three observations. For each oscillator of lattice energy $E>0$ take $J$ independent symmetric reset signs with ratios $e^{-2^j E}$, $0\le j<J$. The strictly positive transfer has eigenratios $e^{-kE}$ for $0\le k<2^J$ by binary expansion, once each. This is a spectral comparison with a specified row basis. It makes no claim to reproduce oscillator position matrix elements. The top and row weights are uniform, so all three choices agree. For six independent copies and $z=e^{-tE}$,
$$
 \log D=6\sum_{j=0}^{J-1}
 \log\left(1+\frac{2z^{2^j(1+\lambda)/2}}{1+z^{2^j}}\right).
$$
At $E=2\pi/s$, $s=2t$, the **first bit alone** gives at least $6\log(1+2e^{-\pi}/(1+e^{-\pi}))>.47$ for $0<\lambda\le1$, exceeding even $H_*$. The smaller cap is above two. Hence the massless upper fails without passage to an infinite tensor product. The purities converge to the asserted geometric value as $J\to\infty$. At $E=E_0/m$, $E_0>0$, the log is at most $12\sqrt z/(1-\sqrt z)$ uniformly in $J$, so the gapped family passes for sufficiently large fixed $B_*$. On growing boxes the massless Bose heat violates (3)'s required upper as in GA30. One collapsing sign can satisfy a growing log budget.

## 5. Costs and decision

Independent tensor factors multiply $D_f$ for product $f$ and likewise $b$. Add log costs before capping. Copying one outer row changes the distribution of the capped total. Repetition does not dilute the exponent $2l$ per spectral coordinate. With exact evaluations the cap-$c$ mean takes at most $\lceil c^2/(4\eta d^2)\rceil$ independent outer rows at additive accuracy $d$ and failure probability $\eta$ by Chebyshev.

For $f=g$ scale $k_h$ using raw $T$. All length-$j$ kernels lie between $e^{-12\beta s^3 j}$ and one by counting half faces at both ends. Thus the ratio of maximum to minimum likelihood is at most $K=e^{12\beta s^3(l+t/2)}$. With exact likelihoods at each $h$, $\lceil2K^4/(\zeta\alpha^2)\rceil$ independent ordinary circles per mean suffice for relative accuracy $0<\alpha<1/2$ in the numerator and the unsquared single mean except with probability $\zeta$, by variance and a union bound. Log error is at most $6\alpha$. Kernels are positive Haar means with the displayed bounds, so can be estimated independently to relative tolerance $0<\gamma<1/2$ with failure $\xi$ using $\lceil e^{24\beta s^3 j}/(\xi\gamma^2)\rceil$ samples per evaluation. On simultaneous success the additional log error is at most $12\gamma$ by positivity. Allocate failures across all draws. Exact ordinary paths may also have exponential rejection costs. No efficient sampler or volume-uniform scaling solver is inferred.

**Decision.** At $l=t/8$ bound the ordinary mass of large values of (4) before paying its first moment. The fast multiplicity example rules out relying on same-period heat for this upper. Keep the separate Gaussian observation as a test of local noise. On a pass the route through SD311 and [UD311](unique311.md) on their stated premises addresses all normalized survivors after any wait, with stationary time first, then space at fixed cutoff, a total strongly continuous physical match and initial positive delay removed last. No fixed-aspect margin, interacting construction, simple limiting vacuum or general group result is claimed. See [the targeted comparison](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round322.md). Same-family analysis and finite checks only.
