# BW273. The opposite Wilson display costs one heat increment

29 December 2026 UTC. Same-family working proof. [Exact controls](bridge273.py). Use the unrestricted four-dimensional isotropic pure SU(2) Wilson circle of [DC271 §§1–2](critic271.md), probability Haar and $H_p=\beta(1-\operatorname{Tr} U_p/2)$ for each positive square. Take $\beta\ge2$, $8\mid M$, $s=2M$, $V=s^3$, $d=M/2$. Write $R=T/\lambda$ with both spatial half weights, temporal links integrated and $\lambda=\|T\|$, $Z_j=\operatorname{Tr}R^j$. Use the [FP272 (5)](fold272.md) isotropic thermodynamic pressure envelope with $K=L+(4+|c|)/\eta$. Put $b=\log(1+\beta)$, $p_*=0.2151298712$ as in [PA273](pair273.md).

## 1. An estimate for the complete posterior

For the noisy displays $D_t,E_\beta$ on opposite crossings and $J$ of DC271, for all sufficiently small $t\ge0$,
$$
 \boxed{0\le J(0)-J(t)\le CV\left\{t^4+
 \frac{t^2}{\beta^2}\left[
 K\left( b s^{-1-p_*}+\frac{t^2}{\beta^2}\right)
 +\epsilon^2\right]\right\}.}                                      \tag{1}
$$
Here we use PA273. With just [FP272 (4)](fold272.md) and the isotropic [SH170i](heat170i.md) input replace $b s^{-1-p_*}$ inside the brackets by $\beta/s$. Compare [CW272 (1)](window272.md), which pays $O(b s^{-p_*})$ there for the opposite record alone. This improvement concerns the thermal contribution at **every** prescribed coupling. A pressure error still matters.

**Proof.** For one orientation let $R_a$ be the transfer with temporal costs on that orientation changed to $(1-a_e)H_e$ on this step only and with the **unchanged** divisor $\lambda$. Use arbitrary real $|a_e|\le\eta$. Before conditioning,
$$
 \log\|R_a\|\le M^{-1}\log\operatorname{Tr}R_a^M
 \le M^{-1}\log Z_M+\sum_e(ca_e+La_e^2+\epsilon|a_e|)+C V b s^{-1-p_*}.       \tag{2}
$$
The even power bounds the norm. The trace ratio repeats every tilted square on all $M$ steps. Apply PA273 (3) to those $M V$ squares, then divide by $M$. This is a single pattern through every repetition.

Use the rank-one insertion of DC271 at $w=E_\beta$. Write $u_w=L(\cdot,w)/\sqrt\lambda$ for its projected half kernel (here $L$ denotes the kernel of DC271, unrelated to the pressure constant), $v_w=R^{d-1}u_w$. Then $\int |u_w\rangle\langle u_w|\,d\gamma(w)=R$. The exact marginal of $w$ relative to standard Gaussian measure and the conditional moment are
$$
 p(w)=\langle v_w,Rv_w\rangle/Z_M,\qquad
 E[e^{\sum a_e H_e}\mid w]=
 \frac{\langle v_w,R_a v_w\rangle}{\langle v_w,R v_w\rangle}
 \le e^{B(w)}\|R_a\|,\quad
 B(w)=\log\frac{\|v_w\|^2}{\langle v_w,Rv_w\rangle}.                    \tag{3}
$$
The same $B(w)\ge0$ works **simultaneously** for all patterns. In particular
$$
 E e^{B(w)}=Z_{M-1}/Z_M,\qquad
 E B(w)\le\log Z_{M-1}-\log Z_M
 \le \frac{2}{M}(\log Z_d-\log Z_M).
$$
The last step uses convexity of the log trace of positive powers. By SH170i §4 this and $M^{-1}\log Z_M$ cost at most $CVb s^{-1-p_*}$. The denominator in (3) is essential even on a positive kernel.

Now add **all** first radii $\rho=(|D_{t,e}|)_e$. With $\mathcal H$ the complete first temporal cost array,
$$
 I(\mathcal H;\rho\mid w)\le CVt^2/\beta^2 .
$$
Conditional information here averages over $w$. Indeed compare to the independent radius laws at squared signal length four as in [PC272 (3a)](critique272.md), and use the original second moments, since the conditional laws average to the original one. At every $(w,\rho)$ apply the entropy inequality to the conditional law of $\mathcal H$ **relative to its law given $w$**, using (2)–(3) and
$$
 m_e=E[H_e\mid w,\rho]-c,\qquad a_e=m_e/(4K)
$$
in the chosen orientation. The bound $|m_e|\le4+|c|$ follows from PC272 (3) by conditioning down. Absorb $La_e^2+\epsilon |a_e|$ by $a_e m_e/2+C\epsilon^2/K$. Sum over the three orientations and average. This gives
$$
 V^{-1}\sum_e E m_e^2\le C\{K[b s^{-1-p_*}+t^2/\beta^2]+\epsilon^2\}.
$$
Use the last inequality of PC272 (3a), with the actual mean minimizing the squared error among common centers. The two strips cost at most twice $I(D_t;E_\beta)$ by DC271 §3 and symmetry. This proves (1), retaining all pairs of links in the mixed covariance.

## 2. Size of the window and failure tests

Let $\beta\asymp\log s$. Take $0<\delta<p_*$ and the thermodynamic curvature parameter of [WC272 (A)](outside272.md) at most $s^\delta$. Then $K\le C s^\delta$, $\epsilon=0$, so
$$
         t=s^{-1+(p_*-\delta)/2}\quad\Longrightarrow\quad
                    J(0)-J(t)=o(1).                                  \tag{4}
$$
Indeed the pressure term costs $O(b/\beta^2)$, the other terms at most $O(s^{-1+2p_*})$. By WC272 (A), in any interval of relative width $s^{-q}$ at this scale with $0\le q<\delta$, the relative exceptional measure is $O(s^{q-\delta})$. Thus for example $s^{-9/10}$ works outside a vanishing fraction with $\delta=1/100$, by monotonicity. The exceptional sets may contain the whole chosen sequence.

At the actual [UV235 §1](outside235.md) values with $M/m\to A_0>0$, $t=\beta^2/\sqrt V$ still works on the UT34H input of CW272. To use $t=s^{-9/10}$ there it is sufficient in FP272 (5) that $K=O(s^{1/100})$, $\epsilon=o(\beta s^{-3/5})$. The known inverse powers of $\beta$ for the linear error do not suffice. Even bounded curvature with zero error leaves $O(b s^{1/2-p_*}/\beta^2)$ at $t=V^{-1/4}$. We have not excluded that window. For a common mean shift of size $\epsilon$ with independent noises the lower test of WC272 after (D) detects a fair sign if $Vt^2\epsilon^2/\beta^2\to\infty$. This tests the linear envelope only.

For a positive two-state transfer of eigenratios $1,r$ with $0<r<1$, the average of the ratio in (3) is $(1+r^{M-1})/(1+r^M)>1$. Omitting it can underestimate a conditional moment, as in the exact checks. At $r=e^{-1/m^2}$ this increment is tiny despite $\log Z_M\to\log2$ and vanishing physical energy. The same is possible at arbitrarily small positive stationary mass by conjugating the refresh chain in its stationary norm. In the complete comparison, $J(0)\ge\log Z_M$ forces failure of the joint small-strip and strict remaining upper. The six oscillator comparison of [CW272 §4](window272.md) likewise gives $\liminf\log Z_M\ge-6\log(1-e^{-\pi})>\log(10/9)$. For finitely many massive bits with $r=e^{-b_0/m}$, $b_0>0$, $J(0)$ itself can be made small at sufficiently large fixed $A_0$ by DC271 §2. These use full dual outputs, without assigning the Wilson pressure hypothesis to the controls. Repeating independent circles adds both information and log heat. Reusing one observation never provides new independent samples. The four posterior draws and independent outer trial count of CW272 §4 apply unchanged to the retained integral.

**Decision.** Keep the conditional norm (3) and actual one-step increment. Stop estimating the cost of the opposite record by its entire information. Pursue the near-origin isotropic pressure at the chosen coupling and test the retained integral directly, including both moving and fixed windows. The required strict upper remains $\limsup J(t)<\log(10/9)$ where the discarded strips have been made negligible. On [OR263 (1)](orbit263.md) this would contract the whole complement on every larger cube by $e^{-ch/M}$ for every further $h$, including after any wait and renormalization. Transfer to the spatial limit at each cutoff and then the mesh limit still needs a common total interacting match. Neither that match, unselected uniqueness, the positive physical edge nor the general group problem follows.
