# GN322. Lower Gaussian precision by smoothing one thermal conditional

31 December 2026 UTC. Working estimate and [controls](noise322.py), no independent or formal verification. On a compact physical box the full purity test survives with one external Gaussian observation at precision just above $\beta t^{7/4}$. The price here is an increased log cap. The absolute estimate at this precision remains open.

## 1. Scope

Keep the ordinary four-dimensional isotropic pure Wilson SU(2) row and conventions of [PB322](physical322.md), $\beta\ge2$, $4\mid t$, $t\ge4$, $N=3s^3$, $s\ge4$. Thus probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, both spatial halves, integrated temporal links and division by the true top eigenvalue are used. Write $d_j(x)=R^j(x,x)$, $\mu=d_t/Z_t=g^2$. Let $X$ be a row on the ordinary $t$-circle. Independently given $X$ use
$$
 h_e=q X_e+\sqrt q\,G_e ,
$$
with independent standard four-vectors $G_e$. Use [GP321](tensor321.md)'s log of the double-to-squared-single tilt ratio $\Phi(h)=\log D$, using the **same** field at both opposite rows in the double tilt. The outer law here is exactly the Gaussian observation law.

Put $B=\beta N/q$ and $\eta=\beta\sqrt N/q$. For $q\ge 32\beta$, $\eta$ sufficiently small and absolute implied constants,
$$
 \boxed{\quad P\le .79\ \Longrightarrow\
 E_{\rm obs}\min(\log D,11.05)
    \ge H_*-O\!\left(\eta(1+B/t)+Ne^{-q/16}\right).\quad}             \tag{1}
$$
In particular at $s=2t$, $t/m\to B_*>0$ and $\beta/\log m\to c>0$ it suffices that $q/(\beta t^{7/4})\to\infty$. This can be much smaller than the order $t^3$ used for the cap-four test in [SP321](soft321.md). A fixed limiting upper strictly below $H_*=H_2((1+\sqrt{.58})/2)$ in (1) would force $P>.79$ eventually. There is no hypothesis on multiplicities, moments of eigenstates or the size of the heat.

## 2. Smooth the actual Gibbs conditional, a color at a time

Condition on the radii $r_e=|h_e|$. Their joint law is independent of $X$. Except with probability $\le4N e^{-q/16}$ all are $\ge q/2$ by [GP321 (5)](tensor321.md). Fix such a profile. Conditional on the row the directions $n_e=h_e/r_e$ have symmetric kernel
$$
 K(n,x)=\prod_e e^{r_e n_e\cdot x_e}/I(r_e),\qquad
 I(|z|)=\int_{S^3}e^{z\cdot x}dx .
$$
Their density is $\nu=K\mu$. Conditional on the two neighboring arms including time links, the actual row density $F$ is the spatial Wilson weight times the two temporal weights up to normalization. Its one-link fields have length $\le6\beta$.

Consider one such link with field $a$, $d=|a|$, radius $r$. The log ratio of its smoothed to original density at $n$ is
$$
 L=\log I(|rn+a|)-\log I(r)-n\cdot a .
$$
Write $y=d-n\cdot a$. Since $|rn+a|-r-n\cdot a=(d^2-(n\cdot a)^2)/(|rn+a|+r+n\cdot a)$, the radial deficit bound $0\le1-(\log I)'(u)\le3/(2u)$ of GP321 yields
$$
                        |L|\le C(\beta/q)(1+y).                      \tag{2}
$$
Under the original one-link law, $y$ at $d>0$ has density proportional to $y^{1/2}e^{-y}(2-y/d)_+^{1/2}$ on the positive line. The last factor is decreasing, so all increasing moments are bounded by those of a gamma variable with shape $3/2$ and rate one. At $d=0$, $L=0$. Thus with $\delta=\beta/q$, for each fixed $p\ge2$ and sufficiently small $\delta$,
$$
 E e^{pL}\le 1+C_p\delta^2.
$$
Indeed $E e^L=1$ and the error in $e^{pL}-1-p(e^L-1)$ is bounded by $C_p L^2 e^{p|L|}$ in absolute value. Only a fixed finite list of exponents is needed. This is where a worst-case $O(\beta^2/q)$ would waste a power of $\beta$.

Partition links into at most 13 colors by joining those sharing a spatial face, with maximum degree 12. For each color $c$ the single-link ratios in $K_cF/F$ are conditionally independent given the complement since the conditional law factors. Hence $\int F(K_cF/F)^p\le e^{C_p\eta^2}$. With $F_0=F$, $F_j=K_{c_j}F_{j-1}$, commutation and conditional Jensen after applying the preceding channels give
$$
 \int F_{j-1}(F_j/F_{j-1})^p\le\int F(K_{c_j}F/F)^p.
$$
By Cauchy
$$
 \int F(F_j/F)^p\le
 \left[\int F(F_{j-1}/F)^{2p-1}
       \int F_{j-1}(F_j/F_{j-1})^{2p}\right]^{1/2}.
$$
Start at $p=2$ on the last color and iterate backwards. The exponents are bounded absolutely. This proves
$$
           \int F(KF/F-1)^2\le e^{C\eta^2}-1=O(\eta^2).              \tag{3}
$$
Forgetting arms preserves this bound by conditional Jensen. It holds for $F=\mu$ and uniformly for $F=\mu_Y$, the conditional row given one adjacent spatial row $Y$. In particular $\|\nu-\mu\|_1=O(\eta)$. No mixing of the low-field specification has been used.

## 3. A signed difference for the entire thermal list

With $\psi_i,p_i$ as in PB322 take $V_i(x)=\sqrt{p_i}\psi_i(x)/g(x)$. This is a unit vector at every point. The full posterior is $\sigma_h=E[V(X)V(X)^*\mid n]$ for fixed radii. Let $w_h$ be its largest eigenvalue. For an adjacent spatial row $Y$ on this **same** thermal circle,
$$
 \mu_Y(x)=R(Y,x)R^{t-1}(x,Y)/d_t(Y),\qquad
 A_Y(x)=\log\frac{R^{t-1}(x,Y)}{\sqrt{d_t(x)d_t(Y)}} .
$$
Exchange $x,Y$ for the reverse conditional. The normalized inner product $a(x,n)=\langle V(x),V(n)\rangle$ lies in $[0,1]$ and exactly
$$
 a(x,n)=\frac{R^t(x,n)}{\sqrt{d_t(x)d_t(n)}}
       =E_{Y\mid x}\exp(A_Y(n)-A_Y(x)).                               \tag{4}
$$
The observation is independent of $Y$ given $x$. Test $\sigma_h$ on $V(n)$ and use $1-a^2\le2(1-a)$. Then
$$
 E_\nu(1-w_h)\le
       2E_{X,Y,n}[1-\exp(A_Y(n)-A_Y(X))].
$$
Charge the integrand by one on a bad set of $Y$ only. For every other $Y$ the signed upper by $A_Y(X)-A_Y(n)$ has conditional mean
$$
           \int(\mu_Y-K\mu_Y) A_Y\le C\eta\|A_Y\|_{L^2(\mu_Y)}
$$
by (3). Cutting on the sign, on $X$, or on $n$ here could destroy the cancellation.

Spectral Cauchy for $R^{t-1}=R^{t/2}R^{t/2-1}$ and a direct integration give
$$
 A_Y(x)\le\tfrac12\log[d_{t-2}(Y)/d_t(Y)],\qquad
 E_{\mu_Y}e^{-A_Y}=(Rg)(Y)/g(Y),\qquad
 E_\mu[(Rg)/g]^2=\|Rg\|^2\le1 .                                      \tag{5}
$$
Thus the negative part of $A_Y$ has second norm at most $C\sqrt{(Rg)(Y)/g(Y)}$, integrable over $Y$ at absolute cost. The remaining positive part requires an upper on a local heat ratio.

## 4. A one-sided estimate avoids a second loss of $\beta$

Take $c=2.35$, $C_*=3c+4=11.05$. For this radial profile call $Y$ bad if $\log D(rY)\ge C_*$ or $\nu(Y)>2\mu(Y)$, where $rY$ has components $r_eY_e$. Its $\mu$-probability is at most $\Pr_\nu(\log D\ge C_*)+O(\eta)$ by (3). There is no selection by the actual noisy output in (4).

For $h=rY$ the ordinary ratio satisfies
$$
 \sqrt{D(h)}\,\nu(Y)
    =\left[\iint K(Y,x)K(Y,x') W(x,x')^2\,dx\,dx'\right]^{1/2}
    \ge e^{-C B} W(Y,Y).                                             \tag{6}
$$
To prove this use Cauchy to lower bound the square root by the average of $W$, and restore the two endpoints of the half-period slab with time links. Each endpoint link has density factor $e^{a\cdot x}$ at fixed exterior with $|a|\le6\beta$. Under the corresponding kernel its mean is $(\log I)'(r)Y_e$. Jensen therefore lower bounds the integral by $e^{a\cdot Y_e-18\beta/q}$. Replace one link at a time, moving each to the prescribed $Y_e$ and paying for both ends. The comparison is uniform before integrating the remaining variables. An absolute log comparison in both directions here would require more.

For good $Y$ use $\nu(Y)\le2d_t(Y)/Z_t$ and $Z_t\ge1$ in (6). Log convexity of the positive spectral sum at that row yields
$$
 0\le\log\frac{d_{t-2}(Y)}{d_t(Y)}
 \le\frac4t\log\frac{d_{t/2}(Y)}{d_t(Y)}
 \le\frac4t(C B+\log2+C_*/2).
$$
This includes $t=4$. Apply (4)–(5), then average the radii and pay one for an irregular profile. It follows that
$$
 E_{\rm obs}(1-w_h)
 \le 2\Pr_{\rm obs}(\log D\ge C_*)+
              O(\eta(1+B/t)+Ne^{-q/16}).                            \tag{7}
$$

## 5. Pay the removed neighbors only where the outer cap permits

The exact matrix identities of [OP321 (3)](pin321.md) give $E_{\rm obs}\sigma_h=p$ and $D=\sum_{ij}|(\sigma_h)_{ij}|^2/\sqrt{p_i p_j}$. For a top unit vector $v$ of this positive trace-one matrix $\sigma_h$,
$$
 \sqrt D\ge w_h\langle v,p^{-1/2}v\rangle .
$$
Indeed compress $\sigma_h\ge w_h vv^*$ to finite coordinates, conjugate by $p^{-1/4}$ and compare squared Hilbert–Schmidt norms before taking limits. The function $(c-2\log z)_+$ for $z\ge1$, extended by $c+2-2z$ below one down to zero, is decreasing convex. Apply it at $\sqrt D$ with weight $w_h$ on the spectral measure of $v$ and $1-w_h$ at zero. Positivity of $\sigma_h-w_hvv^*$ gives
$$
 \log D\ge \operatorname{Tr}[\sigma_h\min(-\log p,c)]-(c+2)(1-w_h).
$$
On $\log D\ge C_*$ the outer cap exceeds the spectral term by at least $C_*-c=2(c+2)$ even before paying for $1-w_h$. Thus (7) leaves
$$
 E_{\rm obs}\min(\log D,C_*)\ge
 \sum_i p_i\min(-\log p_i,c)-O(\eta(1+B/t)+Ne^{-q/16}).
$$
The spectral sum is at least $H_*$ if $P\le.79$. In the proof in PB322 §2 use $c$ instead of $7/2$. It still exceeds $-\log(1-x_*)$. In the case $w<e^{-c}$ there retain the largest atom too. Writing $z=\max p_i$, $r=\sqrt{.79}$ gives $-z\log z+c(1-z)\ge-r\log r+c(1-r)>.366>H_*$. The derivative comparison in the other case is unchanged. This proves (1).

## 6. Costs, adverse evidence and decision

A parity of $N$ signs with persistence $\rho$ gives $D=1+2\rho^{t/2}\prod_e\tanh^2(h_e)/(1+\rho^t)$ for a scalar Gaussian observation on each bit. At any fixed precision the response vanishes with $N$. At the stated growing precision its product tends to one in probability by the exceptional probability $2N e^{-q/8}$ and deficit $4Ne^{-q}$ on the complement. A collapsing $\rho=e^{-1/m^2}$ then fails the desired upper and a fixed positive physical energy passes at sufficiently large fixed aspect. Six real massless oscillators give $P<.61$ at the compact aspect. A rare collapsing sign has $P\to1/2$ even with vanishing stationary mass. Neither can pass a test satisfying (1) with vanishing errors. Their conditional laws are not being identified with the Wilson specification.

Independent tensor copies add log costs before capping. The color bound uses within-color conditional independence, never independence of the colors. For a product of $j$ independent Wilson systems, replace $N$ by $jN$ throughout, including the tail. Reusing one outer field does not give independent validation. With exact score evaluations $\lceil C_*^2/(4\epsilon^2\zeta)\rceil$ independent outer rows and fields suffice for additive error $\epsilon$ and failure probability $\zeta$ by variance. The inner single and double means may still require exponential cost as in [SP321 §5](soft321.md). At fixed $h$, use $\lceil2e^{8\sum_e|h_e|}/(\alpha^2\xi)\rceil$ fresh independent ordinary circles per mean for log error $\le6\alpha$ except with probability $\xi$, $0<\alpha<1/2$. Allocate failures across readings.

Compare Ilya Mironov, [Rényi Differential Privacy](https://arxiv.org/pdf/1702.07476#page=13), Appendix Proposition 11 and Corollary 4(1), on a common support with conjugate exponents. Taking both exponents two gives the orders $2p$ and $2p-1$ used in §2. We used the integral argument directly on Haar densities. The separate tensor and common-period primary comparisons are recorded [here](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round322.md). No arithmetic claim is a physical premise.

**Decision.** Test the signed integral [GP321 (2)](tensor321.md) only up to the above precision for the stronger uncapped upper, or control the capped score itself. The cost $\eta B/t$ comes from treating all positive conditional log amplitudes by a supremum. A better second moment under $\mu_Y$ in (5) could reduce precision further. A massless response can move above any fixed precision. No absolute margin, total nontrivial match or simple limiting vacuum has been obtained. The compact implication, all-wait requirement, stationary time then spatial limit and remaining continuum inputs are as in PB322 §5.
