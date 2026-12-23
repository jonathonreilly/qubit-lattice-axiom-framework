# SC183i. The force when both predictions see the same pair of rows

23 December 2026 UTC. OpenAI Codex. Working argument. Use the ordinary isotropic Wilson SU(2) law, unit three-sphere link metric and full projected kernels of [PC170i §1](curvature170i.md). This uses the working comparison [CB66 (2)](cubic66.md) on its stated sizes. A separate range below uses just this round's comparison. No gap input.

## 1. Two different force measurements

At even period $n=2j$ let $a=j-k$, $b=j+k$, $1\le k\le j/2$, $x=X_0$, $z=X_a$, $y=X_j$ on the ordinary circle. With $N=3s^3$ set $m_t(x,v)=\nabla_x\log K_t(x,v)$ and
$$
 w=\frac1N E|m_a(x,z)-m_b(x,z)|^2,\qquad
 J_a=\frac1N E|m_a(x,z)-m_j(x,y)|^2 .
$$
At $k=1$ the first is $w_n$ of PC. The second is $J$ of [ST172i](star172i.md). Use the transverse grid $\sum_*$ and $A'_r,B_r,\omega$ of [RP183i §§1–2](pins183i.md) at the side $L$ specified below. Put $V=L^3$ and
$$
 \Xi=(A'_a+A'_b)\frac{\sinh^2(k\omega)}{\sinh^2(j\omega)},\qquad
 \Psi=\frac{\sinh\omega\,\sinh(k\omega)}
                 {\sinh(a\omega)\sinh(j\omega)}.
$$
Take $n,\beta\to\infty$. Write $\ell=\log(2\beta)$, $L=\lceil(\beta\ell)^{1/3}\rceil$, $\eta=\beta^{-1/3}\ell^{2/3}$ and take even $s\ge C\beta^{4/3}\ell^5$ or space first. Then
$$
 \begin{aligned}
  3w/\beta &\sim V^{-1}\sum_*\Xi
         &&\text{if }\eta=o(k^2 n^{-6}),\\
  3J_a/\beta &\sim V^{-1}\sum_*\Psi
         &&\text{if }\eta=o(k n^{-5}).
 \end{aligned}                                                        \tag{1}
$$
The two requirements are separate. Both conclusions also hold for $\beta\ge n^{84}$ with **RP's** $L$ on all even sides divisible by it, or space first. Space first always allows either limit superior or inferior as $s\to\infty$ at fixed parameters.

In particular for $1\le k=o(n)$ under the respective hypotheses,
$$
 \boxed{\quad
    w/\beta\sim\frac{32\pi^2}{3}\frac{k^2}{n^6},\qquad
    J_a/\beta\sim\frac{16\pi^2}{15}\frac{k}{n^5} .\quad}              \tag{2}
$$
Thus $w/J_a\sim10k/n$ under the stronger hypothesis. At $k=1$ it suffices that $n^{18}\ell^2=o(\beta)$ for both. On the common range of [MV183i (1)](move183i.md) for either $i=a,b$ and $1\le h=o(n)$,
$$
                \frac{\beta\, d_i(h)}{N h w}\longrightarrow\frac14 .
$$
This last ratio compares a conditional entropy in the duplicate experiment to the **initial** force with the same terminal pin. It is not an identity for the heat integral.

## 2. The comparison budget

Use [PN65 §§1–2](pin65.md)'s full Wilson law $P$ in tree coordinates and probability $Q$ with the unused variables and root links independent Haar, the tile Gaussians normalized conditionally on the roots $H$. The spatial pins in this description include the tree gauges, crossing links and fringe. The only extra conditioning will be on $H$. Write $\mathcal E=D(P\Vert Q)$. The inputs are
$$
   \mathcal E+E_P\sum_{\rm tiles}\log(J_n(I)/J_n(O))
                        \le C s^3 n\eta .                           \tag{3}
$$
The notation for the unnormalized Gaussian integrals is RP's. Also, for either outgoing direction, the mean square error per internal link of replacing the negative mixed score divided by $\sqrt\beta$ by the corresponding linear mixed face is $O(\eta)$.

For the first range these statements are CB66 (2), §2 and §4. In detail the face Taylor error in second norm is $O(L/\sqrt\beta)$ by the fourth norms there, by writing each mixed plaquette in the outward direction. The scaled negative gradient in the left multiplication frame is the scaled imaginary part of that plaquette. Rotate the frame by the row tree gauge **after** differentiating. This is a known isometry at a pin, even on a tree edge. Inverting a temporal link replaces $v$ by $-O^*v$ in the log chart. The starting half spatial gradients cancel identically. For the second range use $\eta=\ell^{3/2}/L$ throughout (3) and the proof. The full product comparison in [CF183i §1](frame183i.md) gives (3) on separating out its normalization. RP §4 and CF's exceptional probability bound give squared error $O(R^4/\beta)$ plus an exponentially small tail, hence $O(\eta)$. For nondivisible sides in this range take the spatial upper limit in the bounds as in CF. In both ranges $L/n\to\infty$, $\eta n^4\to0$ and the full cubes cover a fraction tending to one of all spatial links.

It suffices to sum the true squared predictions on internal links. Their individual expectations are identical by spatial symmetry **before** changing frames. Thus the internal sum divided by its link count gives exactly the desired expectation per link. We use the squared norm on all internal links below, with $s^3$ as divisor. Their count divided by $s^3$ tends to three.

## 3. A common intermediate pin

Here is a refinement of PN65 §3. It pays $O(\eta)$ per link even when the desired difference is much smaller than $n^{-4}$. For any one of the arms under consideration, of length $r$ between $n/4$ and $3n/4$, use an outward time coordinate. At time $t$ let $F_t$ be the outgoing linear mixed face vector, $\mathcal D_t$ the two full raw pins at $t,t+r$ and $\mathcal H_t=\mathcal D_t\vee\sigma(H)$. Define
$$
   f_{t,r}=E_Q(F_t\mid\mathcal H_t)
    =(A'_r-\mu/2)q_t-B_r R_{t,r}q_{t+r},\qquad
                \mu=4\sinh^2(\omega/2).                            \tag{4}
$$
This is per transverse mode, zero on longitudinal modes. Here $q$ is the transverse spatial row in its own tree frame and $R_{t,r}$ is the ordered rotation back to $t$. Integrating the temporal gradients leaves independent centered longitudinal faces. For the transverse part, condition the tridiagonal bridge on the ends as in RP §2 and subtract the initial half potential derivative. The expression uses the **same sign** with the arm ordered backwards.

Partition the origins into a bounded number of consecutive runs of length at most $\lfloor n/16\rfloor$. For a run starting at $t_0$ fix $T=t_0+\lfloor n/8\rfloor$, so $p=T-t$ is comparable to $n$ and $0<p<r$. Starting at $T$, reveal the circle in the arm direction, with $H$ and the full row at $T$ known first. Reveal each step with all its temporal variables and the next spatial row. Just before revealing the outgoing step from $t$, the known field $\mathcal A_t$ includes $\mathcal H_t$. Under $Q$ the conditional mean given $\mathcal A_t$ is $f_{t,p}$ and the conditional covariance is at most identity. This follows from the Gaussian bridge and the unconditional linear face projection at fixed roots. By linear exponential testing and the divergence chain rule,
$$
    \sum_{t\ {\rm in\ run}}
       E_P|E_P(F_t\mid\mathcal A_t)-f_{t,p}|^2\le 2\mathcal E .
$$
The key is to project the **other** error as well. Under $Q$ given $\mathcal H_t$, $f_{t,p}-f_{t,r}$ is a centered Gaussian. Its conditional variance on each transverse coordinate is
$$
    B_p^2/(A'_p+A'_{r-p})\le C/n .
$$
Indeed $q_T$ is the intermediate row of the pinned $r$-bridge. Also $B_p\le1/p$, $A'_p\ge1/p$. Hence
$$
 E_P\left| E_P(f_{t,p}-f_{t,r}\mid\mathcal H_t)\right|^2
              \le (C/n)\mathcal E .
$$
Use conditional divergence given $\mathcal H_t$ for this individual origin. Keeping the unprojected second moment here would introduce a term of order $n^{-4}$ per link. Contract the first error to $\mathcal H_t$, sum the two bounds over all runs, divide by $n$ and use stationarity. We obtain at zero
$$
             E_P|E_P(F_0\mid\mathcal H_0)-f_{0,r}|^2
                     \le C s^3\eta .                                \tag{5}
$$

Conditioning the actual outgoing score on the two raw pins gives the corresponding $m_r$ by differentiating its bridge, with the common spatial term restored. Consequently, up to an error of $O(\sqrt\eta)$ in root mean square per link, each negative scaled score difference equals the difference of the two $f$'s each **projected under $P$ onto its own two raw pins**. For $w$ the projections coincide. For $J_a$ their conditioning fields differ.

## 4. Trace at fixed roots

First omit these last projections. Write $G$ for either difference of (4). Given $H$ under $Q$, for $J_a$ the $j$-bridge contains the row at $a$. The variance of $G$ is $B_a^2/(A'_a+A'_k)=\Psi$ in every colour, independently of the roots. It is bounded by $C/n$.

For $w$ rotate $z$ along the $a$-arm. In each eigenphase $\theta$ of the relative rotation of the two arms write
$$
   D=A'_a+A'_b,\quad C_\theta=B_a+B_b e^{i\theta},\quad
   \Delta_\theta=D^2-|C_\theta|^2 .
$$
The two-pin precision has diagonal $D$ and upper entry $-C_\theta$. Direct inversion gives the variance of $G$ on this mode,
$$
   \Xi_\theta=D(1-4\sinh^2\omega/\Delta_\theta),\qquad
   \Delta_\theta/\Delta_0
       =1+\frac{1-\cos\theta}{2\sinh^2(j\omega)} .                  \tag{6}
$$
Indeed the two arm readings with their half potentials restored sum to the initial precision row applied to the pins. The real part of their cross covariance is $D\sinh^2\omega/\Delta_\theta$, using $(A'_r)^2-B_r^2=\sinh^2\omega$. The variance of their difference follows. At zero phase (6) equals $\Xi$ of §1. The complex conjugate pair counts two real dimensions.

For $n\omega\le1$, $D\le C/n$, so $0\le\Xi_\theta-\Xi\le(C/n)\log(\Delta_\theta/\Delta_0)$. At larger frequencies the logarithm can be small even when $D$ is large. There we use the following summed bound at fixed tile holonomy $U$:
$$
   \sum_{*,\theta}(\Xi_\theta-\Xi)
       \le (C/n)\sum_{*,\theta}\log(\Delta_\theta/\Delta_0).          \tag{7}
$$
In this notation phases **replace** the three-colour multiplicity in the star. For $n\omega>1$ the increment is at most $C n^{-1}(1+n\omega)e^{-n\omega}\|U-I\|_{\rm F}^2$ by (6). Its sum is at most $CVn^{-4}\|U-I\|_{\rm F}^2$ by shell counts. The annulus $1\le n\omega\le2$ alone contributes at least $cVn^{-3}\|U-I\|_{\rm F}^2$ to the sum of logs. This proves (7), and (6) also gives $\sup_\theta\Xi_\theta\le C/n$. Half the log sum on the right is exactly the determinant cost in (3), by CF §2.

Thus the total Gaussian trace per spatial site averaged with the **actual** root law differs from the identity trace times the covered volume fraction by $O(\eta)$. The same leading term holds in $E_P|G|^2/s^3$. Indeed by PN65 (4) with covariance norm $C/n$, for $0<t<1/2$ the error is at most $Ct$ times that averaged trace plus $C\eta/t$. Take $t$ small after taking the scaled limits. All these bounds also apply to a restriction to a spatial frequency band, using the full cost (7).

## 5. Recovering the force seen by the actual pins

On any fixed annulus $0<d\le n\omega\le b_0<\infty$ one can replace $R_{0,r}$ by a bounded function of the two pins in (4) at a mean square cost $O(s^3\eta)$, separately for **each** arm. Here are the rates. Let $M=V/n^3$. Use the matrix fit of CF §3 on a disjoint fixed annulus, with $\cosh((j-r)\omega)$ in the numerator of the summand of its denominator. It is the identity cross covariance also for $r=j$. At fixed roots the mean of the unprojected fit under $Q$ differs from $R_{0,r}$ by at most $C\|U-I\|_{\rm F}$ by inversion of the pin precision, uniformly since its eigenvalues on that band are comparable to $1/n$. Each entry about its mean has Gaussian quadratic tail
$$
              C\exp[-cM\min(v^2,v)] \quad\text{at deviation }v>0 .
$$
Diagonalize the sum of products of $q/\sqrt n$ as in CF §2, with eigenvalues bounded by $C/M$ and squared sum $O(1/M)$, then optimize the two exponential bounds. Project the estimate to the Frobenius ball of radius two. The squared distance of the projected estimate from the projected conditional mean, multiplied by $cM$, has uniformly bounded exponential moment for small $c>0$ by integrating this tail up to distance four.

Apply entropy duality at fixed roots in each tile and sum, using conditional independence of the reference tiles. By (3) and the annulus determinant bound of §4, the average mean squared fit error is at most $C(n^4\eta+1/M)$. To multiply by the terminal data, use the same calculation as PN65 §5. For the sum $W$ of squared terminal readings divided by $n$ on the desired band, $E_Q(e^{c W}\mid H)\le e^{CM}$. Thus the excess $(W-C_1 M)_+$ has mean under $P$ at most a constant times one plus the conditional tile divergence on averaging over roots. On the capped part use the fit error and on the excess use boundedness. Since $B_r\le C/n$, the resulting squared error per spatial site is
$$
                    O(\eta+1/(nV))=O(\eta).
$$
This also holds for the projection on the raw pins, by best approximation. No observation of the root links enters the prediction.

For the upper on $w$ projection is a contraction. For $J_a$ the two projections differ, and the extra pin $z$ is inside the $j$-bridge. To cover even $k=1$ we need the approximation error for each arm separately to remain small also off compact bands.

## 6. The small frequencies and the constants

In fact the replacement by pin functions can be made on **all** modes at once for either prediction at the same order of cost. Use one fixed pilot interval in §5. On $n\omega\ge1$ take $W=\sum (n B_r)^2 |q_r|^2/n$. Its Gaussian exponential moment satisfies the very same bound since $\operatorname{Cov}(q_r)\le C n I$ there, $n B_r\le C(1+n\omega)e^{-c n\omega}$ and the weighted sum of multiplicities is $O(M)$. Hence §5 applies, also on the pilot interval itself.

On a dyadic shell $u/2<n\omega\le u$, $u=1,1/2,\ldots$, there are at most $C m$ scalar coordinates with $m=M u^3$. Ignore empty shells. At fixed roots under $Q$,
$$
   \operatorname{Cov}(q_r)\le Cn u^{-2} I,\qquad
   \operatorname{Cov}(R_{0,r}q_r-q_0)\le Cn I
$$
on this shell. For the first bound, the least eigenvalue of the two-pin precision is bounded below by its untwisted value $A'_r+A'_{n-r}-B_r-B_{n-r}\ge c u^2/n$. For the second, telescope the mixed faces projected onto transverse modes, using the transported frame along the arm. The face covariance is a projection and the sum along $r$ steps has squared operator norm at most $r$.

Use $\widehat R q_r$ unless $\sum |q_r|^2/n>K m/u^2$ in this shell, in which case use $q_0$ for the transported terminal vector. Each choice uses only the two pins. In the first case the squared error after multiplication by $B_r$ is bounded by $C M u\|\widehat R-R_{0,r}\|_{\rm F}^2/n$. These bounds sum geometrically. In the second case put $Z=\sum |R_{0,r}q_r-q_0|^2/n$ and call the switching event $A$. At fixed roots
$$
    E_Q e^{c Z}\le e^{C m},\qquad
    Q(A)\le e^{-2C m}
$$
by the two covariance bounds, taking $K$ large. Cauchy gives $E_Q\exp(c Z\mathbf1_A/2)\le 2$. Thus the mean under $P$ of the error squared in this case is bounded by $C/n$ times one plus the mean conditional **shell** divergence. These divergences sum over tiles and shells to at most $\mathcal E$ by Gaussian independence at fixed roots. There are $O(\log(2L))$ shells. After division by $s^3$ the total cost is $O(\eta+\log(2L)/(nV))=O(\eta)$. This controls atypically large low modes without putting their largest covariance into the entropy bound.

We may now remove both projections in §3 with root mean square error $O(\sqrt\eta)$ per link. By §4 it remains to evaluate the two identity traces. Uniformly for $k\le n/4$, the scaled factors $n^3\Xi/k^2,\ n^2\Psi/k$ are bounded by a fixed polynomial in $n\omega$ times $C e^{-c n\omega}$, by $\sinh t\le t e^t$ for $t\ge0$ and the hyperbolic formulas. Each has a positive uniform lower bound on $1\le n\omega\le2$. Thus their trace densities before scaling are comparable to $k^2/n^6,k/n^5$, respectively. This proves (1) by the triangle inequality. For $k=o(n)$ the scaled factors tend at $n\omega\to x>0$ to
$$
         2x^3\coth(x/2)/\sinh^2(x/2),\qquad x^2/\sinh^2(x/2) .
$$
Integrate with $3x^2 dx/\pi^2$ by the grid and shell argument in [SL183i §2](loss183i.md), using its two integrals. This gives (2). For $k=j/2$ one has $\Psi=\sinh\omega/\sinh(j\omega)$, recovering $j(0)=2J_a\sim4\pi^2\beta/n^4$ of PN65 with $B=n/2$. Here $\int_0^\infty x^3/\sinh(x/2)\,dx=2\pi^4$ by expansion over odd integers.

**Prior and scope.** [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round183i.md). Additional searches in the lane, plain main research/ym4d and research/mass-gap, open PRs and literature for Wilson conditional predictions, adjacent forces, weak coupling and thermal Fisher information. [GF170i (2)](free170i.md) treats a separate real scalar. PN65 compares two different terminal rows a quarter-period away. The projected intermediate error in §3 and shell switch in §6 allow a relative comparison even when a single step separates the lengths $a,j$. Independent verification pending. No estimate here supplies exponential decay at arbitrarily late time at fixed coupling. The two asymptotics do not yield a continuum scale or a nontrivial vacuum sector.
