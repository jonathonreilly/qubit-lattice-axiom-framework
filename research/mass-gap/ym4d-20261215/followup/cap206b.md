# FC206b. One fixed binary question on an ordinary Wilson row

26 December 2026 UTC. Working estimate for the supplied pure four-dimensional isotropic Wilson SU(2) model. No data inputs. Use probability Haar, plaquette cost $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$, even spatial side $s\ge8$, $V=s^3$ and even time period $B\ge4$. The symmetric transfer $T$ integrates temporal links and includes both spatial halves. Put $R=T/\|T\|$, $G_j=\log\operatorname{Tr}R^j$ and
$$
 G_B\le D_B=2G_B-G_{2B}=2\log Z_B-\log Z_{2B}\le2G_B .
$$

The spatial-only history of [CP110 §1](period110.md) avoids the opposite signs of [SW205b §4](walls205b.md). The new estimate controls the **entire continuous** per-link loss by one fixed cap covariance, with polynomial resolution cost, no growing code, no rare-child denominator in the test and no change of the actual coupling. Hard earlier pins remain. This also gives a two-sided test with a different parent weighting.

## 1. Two samplers, one question

Order the $N=3V$ spatial links deterministically. Choose a uniform index $i$ independently. Use the prefix $z$ of all $i-1$ earlier links, with exact values. Write $Y(z)$ for the unnormalized period-$B$ density of this prefix on row zero and $W(z)$ for the period-$2B$ density of the **same** prefix on rows zero and $B$, with both lists fixed to $z$. Densities refer to product Haar on the displayed links before restriction to equal arguments. Use either parent distribution
$$
          \nu_i(dz)=Y(z)dz/Z_B,\qquad
          \omega_i(dz)=\sqrt{W(z)}dz/\int\sqrt{W}.
$$
Thus $\nu_i$ needs just a single ordinary Wilson circle. With this prefix pinned on the long circle, let $P_z(u,v)$ be the normalized joint density of the next links on its two rows, $p_z$ their common marginal, and $Q_z=P_z-p_z\otimes p_z$. Define
$$
 f(u)=1_{\{\operatorname{Tr}u/2\ge 1/2\}},\qquad
 A_\lambda=E_{i,z\sim\lambda_i}\langle f,Q_z f\rangle,
 \qquad \lambda=\nu,\omega .
$$
The observable on one raw link is gauge dependent. Its average uses the common frame of the pins. For any integer $k\ge 24 e\beta$, put
$$
 \eta_k=\left[2(6e\beta/k)^k\right]^2,\qquad
 U_\lambda=C k^4 A_\lambda+\eta_k.
$$
With absolute constants,
$$
 c A_\omega\ \le\ D_B/N\ \le\
 \min_{\lambda=\nu,\omega}
        \min\{e^{12\beta}U_\lambda,\ 2\sqrt{U_\lambda}\}.              \tag{1}
$$
The second upper is useful at power running. There is no reverse bound claimed for $\nu$. The comparison is uniform in the order, which may also be sampled independently of the links.

## 2. Proof and replication

All kernels have positive continuous densities at finite size. At the two intervening quarter rows of the $2B$ circle, condition on both complete configurations. Given these, the two pinned midpoints are independent with identical law by reversal, including after imposition of $z$. Thus $Q_z$ is the covariance operator of the random conditional next-link density $a$. It is positive semidefinite, with
$$
 t_z=\operatorname{Tr}Q_z=E\|a-p_z\|_2^2=\int Q_z(u,u)\,du .
$$
Every $a$ is a mixture of $e^{w\cdot u}/\int e^{w\cdot v}dv$, $|w|\le6\beta$, from the six incident plaquettes after freezing all other links. This is valid at arbitrary such pins. In particular $p_z\ge e^{-12\beta}$.

Suppress $z$ and write $g=\int\sqrt{P(u,u)}du$, $r=\sqrt{P(u,u)}/g$, $h(u)=Y(zu)/Y(z)$. Rationalization and Cauchy give
$$
 1\le g,\qquad 2\log g\le2(g-1)
       \le\min\{ e^{12\beta} t_z,\ 2\sqrt{t_z}\}.
$$
With ordinary weighting the exact increment in $D_B/2$ is $E_{\nu_i}[\log g-D_{\rm KL}(h\Vert r)]$. Indeed telescope $\log(\sqrt{W(z)}/Y(z))$ along the actual short row. Its initial value is $-D_B/2$ and at the full row $W(x)=T^B(x,x)^2=Y(x)^2$. Also $W(zu)/W(z)=P(u,u)$. This retains the Jensen loss in CP110 (1). With square-root weighting the increment is $\log E_{\omega_i}g$ by taking the ratio of successive integrals of $\sqrt W$. Both give the displayed uppers with $E t_z$ in place of $U_\lambda$.

For the reverse bound, by positivity and Cauchy
$$
 \langle f,Qf\rangle\le\left(\int\sqrt{Q(u,u)}\,du\right)^2
 \le (g-1)(g+1).
$$
The integrand test is also at most $1/4$ by the variance bound for a bit. Thus it is at most $3(g-1)$, and after averaging at each $i$ it is bounded by $C\log E_{\omega_i} g$ using the same cap of $1/4$ if $E g\ge2$.

Now write $f_b(u)=1_{\{b\cdot u\ge1/2\}}$ on the unit quaternions. Rotate one end of the current link by a vertex gauge, the same on both pinned rows, and transform the earlier links with it. Both parent measures are invariant under this change. It follows after integration over that gauge that
$$
 E_{\lambda_i}\langle f,Q_z f\rangle
     = E_{\lambda_i}\int\langle f_b,Q_z f_b\rangle\,db .               \tag{2}
$$
There is no such assertion at a fixed arbitrary $z$. An order selected using a noninvariant observation could also invalidate (2).

Use the single-radius method of [Bilyk, Mastrianni and Steinerberger, Theorem 2 and pp. 11–12](https://arxiv.org/pdf/2308.00694#page=11), deriving exactly the needed multiplier here. For $\Pi_n$ the projection to degree $n$ spherical harmonics, dimension $(n+1)^2$, convolution by this cap has real scalar, $d=n+1\ge2$, $\alpha=\pi/3$,
$$
 b_n=\frac{2}{\pi d}\int_0^\alpha\sin(d\theta)\sin\theta\,d\theta
   =\frac{2(\sin(d\alpha)\cos\alpha-d\cos(d\alpha)\sin\alpha)}
           {\pi d(d^2-1)} .
$$
This follows from the SU(2) character $\sin(d\theta)/\sin\theta$ and Haar angle law. Since $|\cos(d\alpha)|\ge1/2$ and $|\sin(d\alpha)|\le\sqrt3/2$, $|b_n|\ge c/d^2$ for **every** $n\ge1$. Parseval on the conditional densities therefore gives
$$
 \int\langle f_b,Q_z f_b\rangle\,db
      = \sum_{n\ge1} b_n^2 E\|\Pi_n(a-p_z)\|_2^2 .                   \tag{3}
$$
The constant component vanishes. The terms with $n<k$ control the corresponding trace at cost $Ck^4$. For degrees $\ge k$ the trace is at most $E\|\Pi_{\ge k}a\|_2^2$. Truncate each exponential at degree $k-1$. Its normalizer is at least one by Jensen and its uniform remainder is bounded by $2(6e\beta/k)^k$ by the factorial series. Lower polynomials have zero projection there. This proves (1). A hemisphere would erase every even positive degree.

**Cost.** For $\nu$ draw the short row, then two independent $2B$ circles given the same pins. For the two current bit pairs $(F,F'),(H,H')$ return $(F-H)(F'-H')/2$. Its conditional mean is the covariance in (1), its absolute value at most $1/2$. Thus $\lceil1/(4\epsilon^2\zeta)\rceil$ independent batches suffice at additive error $\epsilon$ and failure probability $\zeta$ by Chebyshev. Each batch costs at most $e^{12\beta VB}+2e^{24\beta VB}$ expected Haar weight trials by direct rejection. For $\omega$ propose a Haar prefix and accept a square-root coin of mean $\sqrt{W(z)}$ as in [FR62 §4](force62.md), replacing the first term by $e^{24\beta VB}$. Earlier values are shared, including all their precision. Independently redrawing the prefix inside the covariance is invalid. Without pins the two raw links are independent Haar **even on the interacting Wilson law**, by separate vertex gauges. That simpler test would return zero on the massless control as well.

## 3. What the estimate selects

At each fixed large cutoff $m$ with $\beta\asymp\log m$ take $s=mL$, $B\sim C_*m\log L$ even on unbounded sizes. Take $k=\lceil24e\beta+B/m\rceil$. Then $\eta_k$ is superexponentially small in $B/m$ at fixed $m$. It suffices for either sampler to prove
$$
                A_\lambda\le \exp[-\gamma B/m+o(B/m)]                \tag{4}
$$
for one $\gamma>0$ common to all sufficiently large cutoffs. The upper with $\omega$ keeps exactly the exponential rate in both directions. For the order in [CP110 §2](period110.md), the initial tree has zero cost by free gauges and the three winding seeds contribute at most $3/(4N)$ to $A_\lambda$. In fact [CP110 (3a)](period110.md) gives a uniform $Ce^{-cs/\beta}$ bound on the conditional density error of each seed even given its opposite when $s\ge\beta\ge2$. The straight loop products are independent of the tree, and convolving their $s$ conditional factors gives the bound after the tree is forgotten. This also bounds each covariance by $Ce^{-cs/\beta}$. Thus just the mean test on $2V-2$ links, each completing a plaquette, suffices at fixed cutoff without an exponent loss. These are raw links with the other three sides already known. Replacing the cap by an unrotated trace test on the completed plaquette does not follow from (2).

With the elementary spatial seam bound of [CR203 §1](critic203.md), the volume-first doubled pressure per site at these $B$ is bounded at rate $\min(\gamma,1/C_*)/m$ in lattice units. On the reflection, ergodicity and exterior hypotheses of [FR62 (5)–(6)](force62.md) this excludes every smaller energy in that centered local completion. Each positive overlap is tested at a fixed exterior radius before the periods grow. A common physical edge passes at fixed positive delays to a total matched completion and hence gives the same multiplicative contraction after any wait. This argument cannot detect an extra decoupled nonlocal zero sector or establish the nontrivial total matching.

On the different massless Wilson diagonal of [TA200 §4](thermal200.md), under its pressure and chart inputs, take $m^{2+\epsilon}\le\beta\le m^5$, $\log L\sim(\log m)^2$. There $D_B/V\ge cB^{-3}$ by the $x=2$ comparison. Now the **second** upper in (1) gives for both laws $A_\lambda\ge c' B^{-6} k^{-4}$ eventually. This defeats (4) at every positive rate even after omitting the seeds. There is no transfer of that lower to logarithmic running.

For an explicit gapped control use independent SU(2)-valued sites with convolution kernel $1+\delta\chi_2(u^{-1}v)$, $0<\delta<1/2$, Haar and the dimension-two character. The nonconstant eigenvalue is $\delta/2$ with multiplicity four. With $x=(\delta/2)^B$, the repeated one-site density is $(1+2x\chi_2)^2/(1+4x^2)$ and the marginal is Haar. The degree-one multiplier of this density is $2x/(1+4x^2)$, so (3) gives $A_\lambda\asymp x$ (all higher contributions are $O(x^2)$). For a fixed physical gap $E$ use independent round SU(2) heat steps of time $E/(3m)$ instead. Then the $B$-step kernel is $1+2x\chi_2+O(x^{8/3})$ uniformly at $x=e^{-EB/m}\downarrow0$ by summing $d^2 x^{(d^2-1)/3}$ over $d\ge3$. Its normalized square again gives $A_\lambda\asymp x$. These product tests have no interacting gauge constraints. The [finite diagnostic](cap206b.py) also checks an invisible even mode for the hemisphere, both prefix laws and the loss of the signal on erasing the shared frame.

**Decision.** Return to the ordinary single-row ordering for (4). Arbitrary spacetime prefixes need sign control and the angular test here has none of their cancellations. Seek an actual upper on the conditional cap bias at the two quarter rows, averaged over the common pins. A slow positive lower under $\omega$ would defeat the pressure route itself on that calibration. A lower under $\nu$ alone could still be offset by the relative entropy term. The exponential Wilson estimate, a total nonzero matched construction and the continuum gap remain open.
