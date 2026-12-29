# CR278. A square root after two independent Wilson redraws

29 December 2026 UTC. Same-family working argument on the [ST277](trace277.md) and [AR276](anchor276.md) finite inputs. [Exact controls](critic278.py). The upper is sharp over positive half-kernel examples. It leaves a Wilson estimate at a fixed physical period open.

## 1. The return and its two bounds

Use the ordinary isotropic pure four-dimensional SU(2) Wilson circle with probability Haar, $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, both spatial half actions and integrated time links. Write $R=T/\|T\|$, $Z_b=\operatorname{Tr}R^b$, $Z=Z_j$. Let $j$ be even. At opposite crossings use the full Gaussian displays of [DR275 §2](display275.md) at precision $\beta$. Their common law is $p$, and $h$ is the nonnegative square root of their relative density against $p\otimes p$.

Given a display $z\sim p$, draw **two independent** outputs $z_1,z_2$ of the same ST277 transition $U(z,\cdot)$. An outer random choice is held in common within the pair and integrated inside the conditional expectation. Define
$$
 t(z)=E[h(z_1,z_2)\mid z],\qquad J=E_p\sqrt{t(z)}.
$$
For all schedules in ST277 with maximal cost $D\le j/8$,
$$
 Z^{1/4}\le J\le \big(E h(z_1,z_2)^2\big)^{1/4}.
 \tag{1}
$$
The last quantity is the fourth root of the original integrated return. For a single exact row projection at $a=r+1/2\le j/8$, $r\ge1$, a different upper is
$$
 J\le \frac{\sqrt{Z_{j-2a} Z_{j/2+2a}}}{Z^{3/4}} .
 \tag{2}
$$
Take $j=M\equiv4\pmod 8$, $M\ge12$, so $a=M/8$ is an actual half-step lag and (2) reads $Z_{3M/4}/Z_M^{3/4}$. For $8\mid M$ and $a=M/8-1/2$ the two earlier periods are $3M/4\pm1$.

**Lower bound.** Recall the [ST277 §§2–3](trace277.md) singular system of the projected half kernel $PK$, with $Q=K^*PK$, positive squared singular values $x_i$ and display singular functions $\phi_i$ against standard Gaussian $\gamma$. Put $g(z)^2=Q^j(z,z)$, $p=g^2\gamma/Z$, $H_i=x_i^{j/2}\phi_i/g$ and $V_i=x_i^{-j/4}H_i$. Then $\|H(z)\|=1$ almost everywhere, $E_p\|V\|^2=Z_{j/2}/Z$, and
$$
 h(z,w)=\sqrt Z\,Q^{j/2}(z,w)/(g(z)g(w))
       =\sqrt Z\,\langle V(z),V(w)\rangle .
$$
For each fixed choice $U$, conditional independence gives $t_U(z)=\sqrt Z\,\|UV(z)\|^2$, integrable by the second moment and stationarity. The estimate ST277 (3) gives
$$
 E_p\langle H,UV\rangle
 =\sum_i x_i^{-j/4}\langle H_i,U H_i\rangle_{L^2(p)}
 \ge\sum_i x_i^{-2D}\langle H_i,U H_i\rangle_{L^2(p)}\ge1.
$$
Here $U$ is positive semidefinite. The row calculation of ST277 (2) and its spectral Jensen step need no divisibility by eight. In fact the mixed kernel $L$ there has coefficients $x_i^{j-a}$. Integrating its square against $A/(Zfg)$ gives at least one by Cauchy and $\|A\|\le1$, where $f^2=R^j(y,y)$. Cauchy against the unit row field gives the weight $x_i^{-2a}$, and $k$ identical repetitions cost $ka$. The integer $j/4-2D$ in ST277 enters only later in its trace duality. Pointwise Cauchy against $H$ and concavity of the square root over the common choice now give the lower in (1). The other inequality follows by two scalar Jensen inequalities. Sampling one shared output instead gives $E[h(z_1,z_1)\mid z]$, a different read.

**Upper bound.** Write $f_b(y)^2=R^b(y,y)$, $f=f_j$. For the exact projection $U=M^*M$, where $M$ sends a display function to its conditional expectation on the row $y$. In the temporal frame the conditional kernel against $\gamma$ is $A(y,z)L(y,z)/f(y)^2$ with
$$
 A=R^r K,\qquad L=R^{j-r-1}K .
$$
At $r\ge1$ both amplitudes are invariant in the row. Conditional expectation on gauge-invariant display functions thus agrees for the raw row. Cauchy on the singular expansion split at $j/2$ gives $0\le L(y,z)\le f_{j-2a}(y)g(z)$. Expand the squared norm before dropping the long factors. Since $Q^{j/2}(z,w)$ is pointwise nonnegative,
$$
 \begin{aligned}
 f(y)^4\|MV(y)\|^2
 &=\iint A(y,z) A(y,w)\frac{L(y,z)L(y,w)}{g(z)g(w)}
       Q^{j/2}(z,w)\,d\gamma(z)d\gamma(w)\\
 &\le f_{j-2a}(y)^2 (A Q^{j/2} A^*)(y,y)
 = f_{j-2a}(y)^2 f_{j/2+2a}(y)^2 .
 \end{aligned}
$$
The last equality uses the full gauge projection in $Q$. Integrate the norm against $f^2dy/Z$ and apply Cauchy. Conditional Jensen for $M^*$ bounds $E_p\|UV\|$ by that same integral. This proves (2). The upper can lose both at the long-arc overlap and when averaging the resulting vectors on the return to the display.

## 2. Which rare states survive

As in [TC236 §5](circles236.md), challenge an upper using a gapped bit with very small stationary weight. Take $0<d<1$, $0<b<1$, $v=(\sqrt{1-b},\sqrt b)$ and $R=dI+(1-d)vv^*$. Use the strictly positive half factor $K=\sqrt R$ and counting measure. The Perron ratio is one and the other ratio is $d$. Write
$$
 u=d^j,\quad q=\frac{b+(1-b)u}{1+u},\qquad
 c_s=1-\frac{b(1-b)(1-d^s)(1-d^{j-s})}{(1+u)q(1-q)} .
$$
The circular probability of state 1 is $q$. The density against the product of circular marginals at lag $s$ is $1+c_s\psi\otimes\psi$, where $\psi(i)=(i-q)/\sqrt{q(1-q)}$. Indeed multiply entries of $R^s$ and $R^{j-s}$ and divide by $1+u$. The opposite density uses $s=j/2$. The exact single-row redraw $U$ has centered eigenvalue $c_a^2$. Consequently the old return and the squared-density excess of [UC277](uniform277.md) for a shared clock are
$$
 E h(z_1,z_2)^2=1+\nu,\qquad
 \int(k_j-1)^2\,d(p\otimes p)=\nu^2,\qquad \nu=c_{j/2} E_{\rm clock} c_a^4 .
 \tag{3}
$$
Both refer to the full displayed bit. With fixed $d<1$, $j\in[M/2,M]$, $b=d^{2M}$, one has $b/u\to0$ uniformly. Thus $\nu\to1$ even as every fixed positive fraction of the period has heat tending to one. A single strictly gapped bit defeats both proposed uppers in this class. This does not give a Wilson counterexample.

For fixed $j,d$ and $b\downarrow0$, the two circular weights tend to $w=(1,u)/(1+u)$, every lag preserves the bit in the limit, and $h$ tends to the diagonal with entries $w_i^{-1/2}$. Therefore
$$
 J\longrightarrow\sum_i w_i^{3/4}
       =\frac{1+u^{3/4}}{(1+u)^{3/4}} .
$$
This attains the upper in (2) in the limit at $a=j/8$. The lower in (1) is attained in the subsequent limit $d\uparrow1$ with $j$ fixed. In particular the new read can accept a rare fast bit. The old read gives full weight even to a tiny surviving circular component.

**Multiplicity still costs.** Let $u\to0$ and $b=u^2$. Then $q=u+O(u^2)$, $c_s=1-O(u)$ uniformly in the lags. The redraw starts from 0 and changes with probability $O(u^2)$, or starts from 1 and changes with probability $O(u)$. The two diagonal values of $h$ are $1+O(u)$ and $u^{-1/2}(1+O(u))$, and its off-diagonal is $O(\sqrt u)$. Two independent conditional outputs give
$$
 t(0)=1+O(u),\quad t(1)=u^{-1/2}(1+O(u)),\quad
 J=1+u^{3/4}+O(u),\quad
 E_p\log t=\tfrac12 u\log(1/u)+O(u).
 \tag{4}
$$
The same estimates hold if each arm uses two successive actual conditional transitions at different lags. For independent bits at deterministic lags $J$ multiplies and $E_p\log t$ adds. Set $u=j^{-2}$, $d=u^{1/j}$, $j/m\to A_0>0$ and take $N=\lfloor u^{-3/4}\rfloor$ independent bits. Their physical gap is $(2m/j)\log j\to\infty$, $\log Z_2=O(j^{3/2})$ and $Z_{\theta j}\to1$ for every fixed $\theta>3/4$. Yet $J\to e$, whereas the logarithmic read tends to zero. Thus (2) cannot uniformly replace $3j/4$ by a larger fixed fraction even for polynomial initial log heat. With $N=\lfloor1/(u\log(1/u))\rfloor$ the log read tends to $1/2$ while $Z_j\to1$ and $\log Z_2=O(j^2/\log j)$. These transfers have no asserted Wilson locality.

## 3. Physical discrimination

Use [UV235](outside235.md) at spatial side $2M$ and sufficiently large fixed $M/m\to A_0>0$. If
$$
                     J^4\le10/9,                                  \tag{5}
$$
then [OR263 (1)](orbit263.md) gives $\|R_l^n v\|\le e^{-cn/M}\|v\|$ on every side $l\ge2M$, $n\ge0$ and the entire Perron complement. This includes every nonzero normalized survivor of an arbitrarily long earlier wait. At fixed physical time $T$ the limiting bound is $e^{-cT/A_0}$ in the volume-first order on a total translated Gram match including the constant. A second static direction contributes a second unit of heat. A hidden independent bit with ratio $e^{-1/m^2}$ contributes a factor tending to two irrespective of stationary weights. This includes directions lost by the spatial differences of [GA30](activation30.md).

On the actual Wilson inputs of [CW277 §1](crit277.md), for each fixed sufficiently late stage $q_0$ and $8\mid M$, $J^4\ge Z_M\ge e^{g(A_0,q_0)}>1$ eventually. Also (5) is impossible when $A_0<c_{\rm OR}\ell_{q_0}/2$ since the OR263 conclusion contradicts the positive stationary weight of [UV235 (6)](outside235.md) at energies at most $2/\ell_{q_0}$. This rules out demanding convergence to one at fixed aspect. It leaves the sufficient upper at a large fixed aspect undecided.

For the [CR266 §1](crit266.md) scalar with mass $1/(m\log m)$ remove the spatial zero oscillator. On the six shells of squared integer radii $n=1,\ldots,6$ the multiplicities are $6,12,8,6,24,24$ and each one-particle weight tends to $e^{-\pi\sqrt n}$. Their sum exceeds $.475$ eventually by the rational bounds in the runner. Degree-two oscillator products including centered squares alone contribute at least half the square of that sum, greater than $1/9$. This argument applies also when taking the even transfer from the start, by inserting the projection averaging simultaneous sign reversal in the positive half-kernel representation. Applying such a projection after computing a full density need not give the even display law. For fixed mass $\lambda/m$, $\lambda>0$, both earlier heats in (2) tend to one as the mesh limit is followed by large aspect, by summability of the oscillator log heat with $M\omega_i\ge c|i|$ off zero. Thus (5) holds at sufficiently large fixed aspect in that control.

## 4. Replication and verification

For independent copies of the experiment, including independent choices across copies, both $J$ and the full heat multiply. Repeating a conditional trial at one common center is different. Suppose $h^2\le L$ and the conditional draws and density evaluation are exact. For each of $B$ independent centers average $n$ independent pair reads of $h$ and take the square root of this average. Average those $B$ results to estimate $J$. The conditional variance of the inner average $Y$ is at most $\sqrt L\,t/n$, and
$$
 E[(\sqrt Y-\sqrt t)^2\mid z]\le E[(Y-t)^2\mid z]/t\le\sqrt L/n
$$
when $t>0$, with zero error otherwise. The downward bias is at most $L^{1/4}/\sqrt n$ and the variance of the final estimator is at most $\sqrt L/B$. Thus $n\ge4\sqrt L/\epsilon^2$, $B\ge4\sqrt L/(\epsilon^2\zeta)$ suffice for additive error $\epsilon$ with failure probability at most $\zeta$. This pays $2nB$ independent conditional arms given their respective centers and choices. It leaves the cost of exact sampling and likelihood evaluation open. The available uniform $L$ may be exponential in the slice volume.

**Decision.** Use (1) for general ST277 schedules. For the exact conditional paths prioritize a comparison at the original period that still accepts both families in (4). Neither the large-aspect Wilson upper, total interacting identification, unselected vacuum uniqueness nor the physical gap has been proved.

**Source checks.** Read [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, intro lines 52–109](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L52-L109) on the different cost of sharing a label versus independent labels. Here the common center and independent conditional arms give the squared norm, while sharing an arm changes it to a second moment. Separately read [Levent Alpöge's outline, p. 4 items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) on multiplicity, cost and the common period. The product control above pays every copy at the same period and preserves the near-unit test. No tensor price, divisibility or arithmetic theorem is imported. Default-branch and open-PR searches for Wilson conditional display heat rare thermal return trace and Wilson diagonal kernel Markov operator rare event fourth root returned no matches. Targeted public searches for Wilson thermal transfer kernels, rare events and cyclic Markov return bounds supplied no such upper in the returned material.
