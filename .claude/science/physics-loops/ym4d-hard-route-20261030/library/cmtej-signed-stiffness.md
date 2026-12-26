# Row 2294 · Signed two-height SU(2) stiffness at a superpolynomial width

Author: Claude Opus 5.5 (laptop subagent), 2026-12-06. Record read at `~/ym4d-lead/clone` revision `ce38ab3547b92de3c5923a402b0384955e811ee6`. Primary sources: `library/cmtei-widestiffness-astra62.md` (cited as **[W]**, with its equation numbers), `library/cmtei-scalereach-astra62.md` (**[R]**), `library/cmte-slabkernel-astra62.md` (**[K]**). All three are author proofs that, as far as the record says, have had no independent review. Everything below that leans on them inherits that status. No independent check of this note has been made.

Notation as in [W]: $V=n^3$, heights $d=2$, $D=128$, $e_h=H_h-\beta-F_h$, $n_\beta=\lceil e^{\sqrt\beta}\rceil$. The target is $|e_d-e_D|\le1/50$ at $n=n_\beta$ for all large $\beta$.

## 0. Verdict

- The target was **neither proved nor refuted**. No Wilson inequality or Wilson counterexample was established at $n_\beta$.
- **PROVED (exact reduction, all volumes).** With a stencil length $m(\beta)\to\infty$ (diagonal choice), $e_h=-\sigma_h+o(1)$ uniformly in $n\ge h$. Here $\sigma_h\ge0$ is the normalized Wilson variance of a local corrected current, and its Gaussian counterpart tends to zero uniformly in $n$ (§3). So, up to $o(1)$, the target at $n_\beta$ is the statement $|\sigma_d-\sigma_D|\le 1/50$. Precisely: it implies $|\sigma_d-\sigma_D|\le1/50+o(1)$, and it follows from $|\sigma_d-\sigma_D|\le1/50-\eta$ for some fixed $\eta>0$. In particular $\max(\sigma_d,\sigma_D)\le1/50-\eta$ is sufficient. The reduction holds uniformly over all widths, not only along $n_\beta$.
- **Quantitative obstruction to the proposed cancellation.** After §3 there is no Gaussian cancellation left to exploit. Both Gaussian costs vanish, and the signed remainder is a difference of two nonnegative, purely non-Gaussian soft-current variances under different laws. In the free transverse/wall split, the separate Gaussian pieces at $D=128$ have size of order $10^5$ (they grow like $h^3$, not with $n$). So treating them separately needs relative accuracy of about $10^{-7}$ (§2).
- **PROVED at $n_\beta$.** The rough part costs nothing even with a *shrinking* threshold. All plaquettes have $s_p<K/\sqrt\beta$ (angles $\lesssim\beta^{-1/4}$) outside an event that costs $O(\beta^2e^{-\sqrt\beta})$ in the normalized variance (§4).
- **PROVED obstruction to the single-chart method of [W] §3 at $n_\beta$, independent of entropy.** The Haar Jacobian alone forces $\|\nabla^2U(0)-I\|_{\rm op}\ge hn^2/(2\pi^2\beta)$ (§5.3).
- **Saddle decision, PROVED.** The smooth non-Abelian saddle obstructs only global convexity of the action in a flat chart. Its Boltzmann factor relative to the flat orbit at $n_\beta$ is $e^{-2\pi^2\beta n/h(1+o(1))}$. Along its negative direction the Bakry–Émery tensor of the Wilson measure is $\ge 2-4\pi^2\beta/(hn^2)(1+o(1))>0$ for $n>\pi\sqrt{2\beta/h}(1+o(1))$ (§7.3).
- **First unproved step:** $\sigma_h\to0$ at $n=n_\beta$ for $h=2$ or $h=128$, or, weaker, $|\sigma_2-\sigma_{128}|\le1/50$ (§3, §8).

## 1. Normalization at the flat configuration

**PROVED.** In the lift of [W] §1, the interior direction-1 links at layer $t$ carry $e^{t\theta X/h}$. At $b=w=1$ every one of the $hV$ direction-1 electric plaquettes has holonomy $e^{\theta X/h}$, and every other plaquette is $1$. So $S_\theta(\text{flat})=hV(1-\cos(\theta/h))$, which gives $K(0)=\beta S''_0=\beta V/h$ and $(h/V)K(0)=\beta$. This is the classical value of $H_h=-(h/n^3)\partial_\theta^2\log Z_h|_0$.

The convention "each direction-1 link on the moving wall carries the same angle $\theta$" is the one this lift uses. A wall gauge transformation absorbed into the temporal links shows that $Z_h(\theta)$ depends only on the class of the holonomy $e^{n\theta X}$. Hence $H_h=(h/n)\,(-\partial^2_\phi\log\tilde Z_h)|_0$ with $\phi=n\theta$. This agrees with [W] §5, $H_h=(h/n)\operatorname{Var}(k)\ge0$.

**CHECKED (author, independent implementation, floating point).** I coded the Gaussian $F_h=(h/2V)\sum_{p,q}\operatorname{Tr}(GC-GBGB)$ directly from the quadratic form [K] (1), with $B,C$ obtained by numerically differentiating $A_\theta$ in $\theta$. At $h=1$ two closed forms hold. The wall contact is exactly $-(1-1/V)/2$: at $n=4$ the code gives $-0.49219=-\tfrac12\cdot\tfrac{63}{64}$. The wall variance is $4hI_n$. The code reproduces both, and $4hI_n$ at every $h$ (table in §2). Script: `cmtej-signed-stiffness/gaussF.py` (direct) and `gaussFv.py` (vectorized). The two agree to all printed digits at $(h,n)=(1,4),(1,6),(2,4)$.

## 2. The cheap Gaussian test: free transverse and flat-wall modes

### 2.1 No piece grows with $n$

**PROVED (from [W] (3)–(4) and [K] (6), CITED).** At each momentum $p\ne0$ and charge $q$, $\|\widehat B(p)\|_{\rm HS}\le|q|(5h+u^{-1/2})$ [K, line 101]. Since $V^{-1}\sum_{p\ne0}u^{-1}$ is bounded uniformly in $n$ in three spatial dimensions, the normalized variance pieces are bounded uniformly in $n$ at fixed $h$. [K, lines 135–177] proves $F_h(n)-F_h(\infty)=O(h/n)$. Hence at $n_\beta$,
$$F_2(n_\beta)-F_{128}(n_\beta)=F_2(\infty)-F_{128}(\infty)+O(e^{-\sqrt\beta}).$$
In the Gaussian limit the two-height subtraction therefore does **not** grow with $n$. The cheap test passes.

### 2.2 Operator norms do grow with $n$

**PROVED.** The whitened pure-wall entry of $\widehat B$ is $q\sin p_1/u(p)$ ([W] §2). At $p=(2\pi/n,0,0)$, $|q|=2$ it equals $\cot(\pi/n)\ge n/\pi-1$ for $n\ge4$. So $\|\widehat B\|_{\rm op}\ge n/\pi-1$, while $(h/V)\|\widehat B\|_{\rm HS}^2$ stays bounded. Any comparison whose error multiplies $\|\widehat B\|_{\rm op}$ (Lipschitz or Herbst concentration of the score, an operator-norm Hanson–Wright tail term, or the gradient of $z^T\widehat Bz$ in a log-Sobolev bound) has a factor $n$ and loses the required cancellation at $n_\beta$. Only Hilbert–Schmidt (trace-class) bookkeeping, as in [W] (10), is uniform.

### 2.3 An explicit low band for the pure-wall piece

**PROVED.** For $0<q\le1$ and $n\ge4$,
$$
I_n^{\le q}:=\frac1V\sum_{0<|p|\le q}\frac{\sin^2p_1}{u(p)^2}\le\frac{3\pi}{16}\Big(q+\frac\pi n\Big),\qquad
\frac1V\sum_{0<|p|\le q}\frac1{u(p)}\le\frac{3}{4\pi}\Big(q+\frac\pi n\Big).\tag{2.1}
$$
*Proof.* On the centred zone $u(p)\ge(4/\pi^2)|p|^2$, because $\sin(x/2)\ge x/\pi$ on $[0,\pi]$. Also $\sin^2p_1\le|p|^2$. So each summand is at most $(\pi^4/16)|p|^{-2}$ (respectively $(\pi^2/4)|p|^{-2}$). The function $|p|^{-2}$ is subharmonic on $\mathbb R^3\setminus\{0\}$, since $\Delta r^{-2}=2r^{-4}$. So it is at most its average over the ball $B(p,\pi/n)$. These balls are disjoint, avoid $0$ and lie in $\{|p'|\le q+\pi/n\}$. Hence $V^{-1}\sum|p|^{-2}\le V^{-1}\big(\tfrac43\pi(\pi/n)^3\big)^{-1}\int_{|p'|\le q+\pi/n}|p'|^{-2}=\tfrac{3}{\pi^3}(q+\pi/n)$. ∎

Together with [K] (6) and the ball count $\#\{0<|p|\le q\}/V\le(q+\pi/n)^3/\pi^3$, the full Gaussian variance part of $F_h$ from the band $|p|\le q$ is at most $200h^3(q+\pi/n)^3/\pi^3+(6h/\pi)(q+\pi/n)$, plus the $p=0$ term $O(h^3/n^3)$ [K]. The contact part of the same band is at most $C_h(q+\pi/n)^3$, using the per-momentum trace bound behind $\|\widehat C\|_1\le C_hV$ in [W] §3. I did not make $C_h$ explicit (it is polynomial in $h$). For both heights to carry at most $1/400$ of the allowance from this band one needs roughly $q\le10^{-5}$ at $D=128$. The constant is loose: the actual pure-wall band is about $q/(6\pi^2)$, roughly 35 times smaller (numerics below).

**CHECKED (floating-point GUIDE, `wall_In.py`).**

| $n$ | $I_n$ | $I_n^{\le0.1}$ / bound (2.1) | $\cot(\pi/n)$ |
|---:|---:|---:|---:|
| 16 | 0.038321 | 0 / 0.1746 | 5.03 |
| 64 | 0.041856 | 0.00079 / 0.0878 | 20.36 |
| 128 | 0.042444 | 0.00107 / 0.0734 | 40.74 |
| 256 | 0.042738 | 0.00134 / 0.0661 | 81.48 |
| 384 | 0.042836 | 0.00149 / 0.0637 | 122.23 |

$I_n$ converges like $O(1/n)$ to about $0.0430$. The pure-wall piece of the two-height subtraction is $4(D-d)I_n\approx21.6$.

### 2.4 The transverse and wall pieces cancel at order $h^3$

**CHECKED (floating-point GUIDE, `gaussFv.py`; table in §10).** In the $(v,\phi)$ coordinates of [K] (2), $F_h$ splits into a wall contact, a transverse contact, a wall–wall variance ($=4hI_n$), a wall–transverse variance and a transverse–transverse variance. At fixed $h$ each piece converges in $n$ (relative changes below $10^{-4}$ from $n=32$ to $96$ for all pieces except the wall–wall one, which converges like $I_n$). The wall contact and the mixed variance grow like about $0.18h^3$: $1.08,\ 11.2,\ 90.9,\ 728$ at $h=2,4,8,16$. They cancel against each other and against the transverse pieces down to $F_h\approx -g_1\log h+O(1)$. Extrapolated (GUIDE) $F_h(\infty)\approx-0.672,-1.067,-1.413,-1.719$ for $h=1,2,4,8$. Successive differences are $0.395,0.346,0.305$, decreasing towards $g_1\log2=0.2575$ roughly like $0.27/h$, consistent with [K] (7). The coefficient of the $1/n$ correction is about $0.3h$, consistent with $O(h/n)$.

**Consequence (ARGUED from the GUIDE extrapolation).** At $D=128$ the separate pieces are of order $0.18\cdot128^3\approx3.8\times10^5$, and $F_2-F_{128}$ is about $1.7$ (GUIDE extrapolation: $F_{128}(\infty)\approx-2.79$). Any Wilson argument that estimates the transverse and flat-wall parts of the two-height subtraction separately, in absolute value, needs relative accuracy of about $5\times10^{-8}$ to meet $1/50$. The cancellation is in $h$ and uniform in $n$. So it is the large-$h$ structure, not the width, that defeats piecewise bounds. $F_{128}$ was **not** computed directly; per-momentum matrices of size 382 over $n\ge128$ were too costly here.

## 3. Exact reduction: the deficit is one nonnegative variance per height

**PROVED (using CITED [W] (12)–(17), author proofs).** Fix $h\in\{2,128\}$. By [W] (13), for every smooth stencil field $Y_m$,
$$H_h=U_h(Y_m)-\sigma_h(Y_m),\qquad \sigma_h(Y_m)=\frac hV\operatorname{Var}_\beta(W_{h}),\quad W_h=J_h+\delta_\beta Y_m=\sum_xA_{h,x},$$
because $\mathbb E W_h=0$ (colour reversal). [W] §5 defines $b_h=U_h-\beta-F_h-E_{h,n,m}$ and proves $\varepsilon_m(\beta):=\sup_{n\ge\max(2,h)}|b_h|\to0$ as $\beta\to\infty$ at each fixed $m$. [W] (15) gives $\bar E_m:=\sup_n E_{h,n,m}\le C_h\inf_{0<q\le1}(q+e^{-c_hmq^2}+e^{-c_hm})\to0$ as $m\to\infty$.

*Diagonal choice.* Choose $\beta_1<\beta_2<\dots\to\infty$ with $\varepsilon_m(\beta)\le1/m$ for all $\beta\ge\beta_m$ (both heights), and set $m(\beta)=\max\{m:\beta_m\le\beta\}$. Then $m(\beta)\to\infty$, and uniformly in $n\ge\max(2,h)$,
$$
e_h=b_h+E_{h,n,m(\beta)}-\sigma_h=-\sigma_h+o(1),\qquad \sigma_h:=\frac hV\operatorname{Var}_\beta W_{h,m(\beta)}\ \ge0 .\tag{3.1}
$$
Consequently:

1. $e_h\le o(1)$ at every width. This re-derives the all-volume upper bound [W] (12).
2. **Up to $o(1)$, the target at $n_\beta$ is** $|\sigma_2(n_\beta)-\sigma_{128}(n_\beta)|\le1/50$. It implies this with $+o(1)$, and follows from it with $-\eta$, for any fixed $\eta>0$. A sufficient one-sided condition is $\max(\sigma_2,\sigma_{128})\le1/50-\eta$. The full two-sided theorem at each height is $\sigma_h\to0$.
3. **Obstruction to "subtract before taking absolute values".** The Gaussian value of each $\sigma_h$ is $E_{h,n,m(\beta)}\to0$ uniformly in $n$. So the Gaussian two-height cost in [W] (17) has already been paid exactly, and nothing Gaussian remains to cancel. A signed argument would have to couple the two **non-Gaussian** soft-current laws, at heights $d$ and $D$, closely enough that their variances agree to $1/50$. The joint temporal cut [W] (19)–(21) is an exact rewriting of the same pair of numbers: (20) identifies the two-plane covariances with $H_d,H_D$. It does not supply such a coupling. The soft wall fields of the two slabs have different stiffness $\beta/d$, $\beta/D$, and the cut field $z$ enters through its zero mode at leading order ([W] tree-level check).
4. $\sigma_h$ is a sum of local functions of range $O(m(\beta))$. Its *spatial* covariance $\operatorname{Cov}_\beta(A_{h,0},A_{h,y})$ must be summable to $o(1/h)$ over $|y|\le n_\beta$. In the Gaussian, its slowly decaying part comes only from $|p|\lesssim m^{-1/2}$, where $R_m\approx1$ ([W] (14)). So $\sigma_h$ is the variance of the **soft band** of the current.

**Ward identity used, fully specified.** The measure in each slab is $e^{-\beta S}$ times product Haar measure on every interior link of the moving-wall frame and every unrooted wall frame $w_x$, with the moving-wall links fixed at $1$ and the common right frame integrating to one. $Y_m$ is the smooth left-velocity field of [W] §4, built from $\operatorname{Im}b$ and $\operatorname{Im}(w_yw_x^{-1})$. The identity is $\mathbb E[f\delta_\beta Y]=-\mathbb E[Yf]$ with $\delta_\beta Y=\operatorname{div}Y-\beta YS$. The contact and Hessian terms are exactly $U_h(Y)=\frac hV\mathbb E[\beta(S''_0+2YS'_0+Y^2S)-Y\operatorname{div}Y]$. The Haar divergence carries the structure-constant (curvature) terms of $SU(2)$. No pin occurs, because each height uses its own slab law. If instead the identity is used inside the $D$-slab with $Y$ supported in the top $d$ layers, then $Y$ does not move the cut. The pin law $P$ of [W] (19) is then unchanged, and the identity holds conditionally on $z$ under the $d$-slab law with pin $z$. Its conditional Gaussian value at a rough pin was not computed.

## 4. The rough part at $n_\beta$: a shrinking small-field threshold costs nothing

**PROVED.** Let $c$ be the constant in [W] (23a), $\lambda>0$, $n\le e^{\lambda\sqrt\beta}$, and $K>(6\lambda+2)/c$. Let $\mathcal G_K$ be the event that every plaquette of the $h$-slab has $s_p<K/\sqrt\beta$. Then, for $\beta$ large,
$$
\mathbb P_{\beta,h,n}(\mathcal G_K^c)\le 6(h+1)V\,e^{Ch\log(2h)-cK\sqrt\beta},\qquad
\frac hV\,\mathbb E\big[(J^2+|K|)\mathbf 1_{\mathcal G_K^c}\big]\le C_h\,\beta^2e^{-\sqrt\beta}.\tag{4.1}
$$
*Proof.* The first bound is (23a) at $a=K/\sqrt\beta$ with a union bound over at most $6(h+1)V$ plaquettes. In the lift only the $hV$ direction-1 electric plaquettes (speed $1/h$) and the $2(h-1)V$ magnetic $(1,j)$ plaquettes (speed $\le1$) depend on $\theta$. For each plaquette $|\partial_\theta s_p|$ is at most the sum of the speeds in its word and $|\partial^2_\theta s_p|$ at most the square of that sum ($1/h$ electric, $\le2$ magnetic). So $|J|\le\beta(V+4(h-1)V)\le 6\beta hV$ and $|K|\le\beta(V/h+8(h-1)V)\le 12\beta hV$. Then $\frac hV(36\beta^2h^2V^2+12\beta hV)\cdot 6(h+1)V e^{C_h-cK\sqrt\beta}\le C_h\beta^2V^2e^{-cK\sqrt\beta}\le C_h\beta^2e^{(6\lambda-cK)\sqrt\beta}$. ∎

$\mathcal G_K$ is invariant under global colour conjugation, so $\mathbb E[J\mathbf1_{\mathcal G_K}]=0$. Thus $H_h=\frac hV\{\mathbb E[K;\mathcal G_K]-\mathbb E[J^2;\mathcal G_K]\}+O_h(\beta^2e^{-\sqrt\beta})$, with restricted (unnormalized) expectations. The same bound holds for $\sigma_h$ in (3.1), since $|W_h|\le C_{h,m}(1+\beta)V$ and $m(\beta)$ can be slowed so that $C_{h,m(\beta)}\le e^{\sqrt\beta/4}$.

On $\mathcal G_K$ every plaquette chord satisfies $|U_p-1|=\sqrt{2s_p}<\sqrt{2K}\beta^{-1/4}$. Telescoping down each electric column from the moving wall ([W] (6)) gives, in the moving-wall frame, $|b_i(x,t)-1|\le h\sqrt{2K}\beta^{-1/4}$ for every interior link, and $|w_xw_{x+i}^{-1}-1|\le h\sqrt{2K}\beta^{-1/4}$ for every wall bond. **PROVED.** This strengthens [W] (23b), which used a fixed $a$, to $a=K/\sqrt\beta\to0$ at superpolynomial widths with $\log n=O(\sqrt\beta)$. More generally, (4.1) holds with $a=K(\log n+\log\beta)/\beta$ for any $n$.

What (4.1) does **not** control is the global excursion of the wall field: a field with bond deviations $\le\epsilon$ can rotate by $\epsilon|x|$ over distance $|x|$.

## 5. The chart lift at $n_\beta$: costs in probability and in variance

### 5.1 Cost of any symmetric chart complement

**PROVED.** For any event $\mathcal E$ invariant under colour reversal,
$$\frac hV\big|\operatorname{Var}J-\mathbb E[J^2;\mathcal E]\big|\le 36\beta^2h^3V\,\mathbb P(\mathcal E^c).$$
So at $n_\beta$ a chart is usable for the variance only if $\mathbb P(\mathcal E^c)=o(\beta^{-2}e^{-3\sqrt\beta})$. This is a factor $V$ stronger than what is needed for probability alone.

### 5.2 Gaussian chart: holds. Wilson chart: open

**PROVED (Gaussian).** Under the unit-coupling Gaussian with precision $\beta A$, each colour component of $\phi_x-\phi_o$ has variance $\le (h/\beta)V^{-1}\sum_{p\ne0}|e^{ipx}-1|^2/u(p)\le 4hW_n/\beta$, where $W_n=V^{-1}\sum_{p\ne0}u^{-1}$ is bounded uniformly in $n$. Hence
$$\mathbb P_G\big(\max_x|\phi_x-\phi_o|>\eta\big)\le 6V\exp\!\big(-\beta\eta^2/(24hW_n)\big).$$
At $\eta=L\beta^{-1/4}$ this is $\le e^{-4\sqrt\beta}$ at $n_\beta$ for large $\beta$ once $L^2\ge 170hW_n$. So the global chart of radius $O(\beta^{-1/4})$ meets the variance requirement of §5.1 in the Gaussian.

**OPEN (Wilson).** The same statement under the Wilson law needs a sub-Gaussian tail $\mathbb P_\beta(d(w_x,w_o)>\eta)\le C e^{-c\beta\eta^2/h}$, uniformly in $|x|$ and $V$. Union bounds along a path from (4.1) give only $\eta\gtrsim h|x|\sqrt{K}\beta^{-1/4}$, so they reach $|x|\lesssim\beta^{1/4}/h$, far below $n_\beta$. The entropy estimate [W] (7) has exponent $C_hV$ and requires $r^2\gtrsim V/\beta$ in the global $E$-norm, so it fails for $V\gg\beta$. These are the two existing tools, and neither reaches $n_\beta$.

### 5.3 Even a perfect chart probability does not rescue the operator-norm comparison

**PROVED.** In the chart of [W] §3 with $z=\sqrt\beta A^{1/2}x$, $L(x)=-\sum_j\log[(\sin|x_j|/|x_j|)^2]$ has $\nabla_x^2L(0)=\tfrac23 I$, and $S-Q=O(E^3)$. Hence $\nabla^2U(0)=I+\tfrac{2}{3\beta}A^{-1}$. Take the test vector $\phi_x=(\cos(2\pi x_1/n)-1)e$ with the harmonic interior $Y_i(t)=(1-t/h)(1-T_i)\phi$. It is rooted, since it vanishes on $x_1=0$. Then $E^2=h^{-1}\|\nabla\phi\|^2=2(V/h)\sin^2(\pi/n)$ and $|x|^2\ge|\phi|^2=3V/2$. Therefore
$$\|\nabla^2U(0)-I\|_{\rm op}\ \ge\ \frac{2}{3\beta}\cdot\frac{3h}{4\sin^2(\pi/n)}\ \ge\ \frac{hn^2}{2\pi^2\beta}.\tag{5.1}$$
The comparison (9)–(10) of [W] needs this to be $\le1/2$, that is $n^2\le\pi^2\beta/h$. At $n_\beta$ the ratio is $he^{2\sqrt\beta}/(2\pi^2\beta)\to\infty$. The defect is the Ricci curvature of $SU(2)$, a fixed positive "mass" $\tfrac23$ per slot in rooted logarithms. It dominates $\beta A$ on the band $u(p)\lesssim h/\beta$. It is positive, so it only spoils the upper half of (9), but (10) uses both halves. $U(1)$ has a flat Haar density ($L\equiv0$), and this obstruction is absent there.

**ARGUED (repair of 5.3 at Gaussian level only).** Replacing the reference Gaussian by precision $\beta A+\tfrac23I$ changes the stiffness by the band $|p|\lesssim\sqrt{h/\beta}$ plus relative $O(h/(\beta u))$ corrections above it. By (2.1) and the per-momentum bound this is $O_h(\beta^{-1/2})$. That handles the curvature. It does not handle the background-frame rotation of soft modes at a non-flat small-field configuration: at a wall background with gradients $\epsilon$, the fixed-frame Hessian on the lowest wall mode acquires $+\|[\nabla\phi^0,y]\|^2\sim\epsilon^2|y|^2$, against $\|\nabla y\|^2\sim n^{-2}|y|^2$. This is a relative change of order $\epsilon^2n^2$, with $\epsilon^2\sim h/\beta$ for typical backgrounds. This is a coordinate (frame) effect, since the exact wall-sector Hessian is conjugate to the flat one by $\operatorname{Ad}_{w^{-1}}$. Its consequence is that a **single fixed frame** cannot carry a Hessian comparison on the soft band at $n_\beta$. A background-adapted (multiscale) frame is needed.

## 6. What a proof at $n_\beta$ would have to do (ARGUED)

The soft wall field is effectively a three-dimensional $SU(2)$ principal-chiral ($O(4)$-type) field with coupling $\beta/h$, coupled to gapped interior modes. In three dimensions its dimensionless coupling at scale $L$ grows like $\beta L/h$, so it is infrared-free. A blocking argument with ratio $\beta^{b}$ per step would need about $\sqrt\beta/(b\log\beta)$ steps to reach $n_\beta$. Its per-step errors should shrink geometrically as the effective coupling grows, so the first steps dominate. This is the structure needed to prove $\sigma_h\to0$. The single-scale tools fail for the reasons PROVED in §5: entropy $e^{C_hV}$, Haar curvature (5.1), and frame rotation. The record contains no such multiscale argument for the slab. Its known all-volume statements are one-sided ([W] (12)) or local ([W] (16)). Whether published low-temperature $N$-vector analyses (Bałaban's series; Giuliani–Ott as cited by [W] line 413) transfer to this slab current was **not** examined here: I did not read them in this lane, and [W] notes that Giuliani–Ott's uniform absolute remainder does not control a spatial sum.

## 7. Checks

### 7.1 Exact Gaussian determinant
**CITED + CHECKED (GUIDE).** $F_h(n)-F_h(\infty)=O(h/n)$ [K]. Independently coded values (§10) converge like $c_h/n$ with $c_h\approx0.3h$, and $F_h(\infty)+g_1\log h$ stays bounded over $h=1,\dots,8$. At $n_\beta$ the Gaussian side is its infinite-width value up to $O(e^{-\sqrt\beta})$.

### 7.2 Compact $U(1)$ winding control
**CITED ([W] (25), author proof).** For $U(1)$ the full two-sided comparison holds for $n\le e^{c\beta/h^2}$. Since $e^{\sqrt\beta}\le e^{c\beta/128^2}$ once $\sqrt\beta\ge128^2/c$, the $U(1)$ analogue of the target **holds at $n_\beta$**. The three ingredients it uses all fail for $SU(2)$, and the reasons are not coordinate artefacts:
- (a) It uses exact winding sectors. $\pi_1(SU(2))=0$, and the would-be winding is unwound continuously through the saddle of §7.3.
- (b) It uses a flat Haar density, so no (5.1).
- (c) It uses an additive curl constraint. For $SU(2)$ the constraint is quadratically nonlinear, at the order of the wall current [W] §6.

So the Abelian control passes. It does not transfer.

### 7.3 The smooth non-Abelian saddle
Take the saddle of [W] §6 at $p=2\pi/n$: $w_x(t)=\cos t\,e^{px_1X}+\sin t\,Y$, with $b$ the interpolated powers.

**PROVED.**
1. Its action above flat is $\beta hV(1-\cos(p/h))=2\pi^2\beta n/h\,(1+O(n^{-2}))$. At $n_\beta$ its Boltzmann factor is $\exp(-2\pi^2\beta e^{\sqrt\beta}/h)$.
2. Bakry–Émery along the unwinding curve. The configuration space $SU(2)^{m'}$ (all interior links and unrooted wall frames) is a compact manifold without boundary with $\operatorname{Ric}=2g$ for the bi-invariant metric of the unit 3-sphere, and Haar measure is its volume. The point is stationary on the whole domain ([W] §6), so the Riemannian Hessian along the curve equals $(S\circ\gamma)''(0)=-2V\sin(p/h)\tan(p/2)$. The wall velocity satisfies $|\partial_tw_x|=1$, because $e^{px_1X}\perp Y$ in $\mathbb R^4$. So $|\gamma'|^2\ge V$ and
$$\frac{(\operatorname{Ric}+\beta\nabla^2S)(\gamma',\gamma')}{|\gamma'|^2}\ \ge\ 2-2\beta\sin(p/h)\tan(p/2)\ =\ 2-\frac{4\pi^2\beta}{hn^2}(1+O(n^{-2})).$$
This is positive once $n>\pi\sqrt{2\beta/h}(1+o(1))$, and tends to $2$ at $n_\beta$.

**Decision.** The saddle obstructs only global convexity of an extension of the *action* in a flat chart. That obstruction is [W] §6, and it is real for that method. It does not obstruct the weighted physical estimate: its weight is doubly-exponentially small at $n_\beta$, and its negative direction is soft (curvature $-\beta p^2/h$) and dominated by the Haar Ricci term. The saddle lies outside every global chart of radius $<\pi/2$, so its probability is part of the Wilson chart complement of §5.2. That complement is not bounded at $n_\beta$, and so is the real gap.

**Not claimed.** Pointwise positivity of $\operatorname{Ric}+\beta\nabla^2S$ on all of $\mathcal G_K$. On soft directions the Ricci term $2$ competes with fluctuation-size terms of order $\beta\psi^2=O(1)$. I did not decide the sign, and Brascamp–Lieb on the group (Hörmander's $L^2$ method) is therefore not available from this note.

## 8. Intermediate band target

**Gaussian side, PROVED (explicit except for a cubic contact term).** Take the band $|p|\le q$. By (2.1) and §2.3 its contribution to the variance part of each Gaussian stiffness is at most $\Phi_h(q):=200h^3(q+\pi/n)^3/\pi^3+(6h/\pi)(q+\pi/n)+O(h^3/n^3)$. Its contact part is at most $C_h(q+\pi/n)^3$ (non-explicit $C_h$). At $n_\beta$ and $q=10^{-5}$, $\Phi_{128}+\Phi_2<1/200$. This is a quarter of the allowance, up to the cubic contact term, which is negligible unless $C_h$ is of order $10^{12}$. The complementary band's Gaussian cost is removed exactly by the stencil, with error $C_he^{-c_hmq^2}$ ([W] (15)); with $m=m(\beta)\to\infty$ this tends to zero.

**Wilson side, OPEN.** By §3 the whole outstanding quantity is $\sigma_h$, the Wilson variance of the stencil-corrected current. Its Gaussian value lies in the soft band. An upper bound with constant-factor slack would already suffice:
$$\sigma_h\le C_*\,E_{h,n,m(\beta)}+o(1)\quad\text{for some fixed }C_*\text{ and }h\in\{2,128\},\ n=n_\beta.\tag{8.1}$$
Since $E\to0$, (8.1) gives $\sigma_h\to0$ and hence the target. (8.1) is a power-law clustering statement for a local gauge-invariant current in the slab's massless wall sector. In the Gaussian, $\operatorname{Cov}(A_0,A_y)$ decays like $|y|^{-4}$ (squared $|y|^{-2}$ kernel), with tail $O(1/R)$ beyond $R$. (8.1) is needed uniformly in $V\le e^{3\sqrt\beta}$. No tool in the record gives it.

## 9. What remains before growing a height or claiming a running step

1. **At fixed heights, at $n_\beta$:** (8.1), or the weaker $|\sigma_2-\sigma_{128}|\le1/50$. This needs a Wilson chart or multiscale control beyond §5. The first concrete missing lemma is the uniform sub-Gaussian tail of $d(w_x,w_o)$ under the Wilson slab law (§5.2), followed by a background-adapted Hessian comparison on the soft band (§5.3).
2. **Growing a height:** every constant here scales with $h$. The pure-wall piece is $4hI_n$, the transverse/wall pieces are $\sim0.18h^3$, the band in §8 must shrink like $h^{-1}$, (5.1) worsens linearly in $h$, and the $U(1)$ window $c\beta/h^2$ shrinks. [W]'s polynomial-in-$h$ bookkeeping covers only the one-sided bound for $h\le\beta^\gamma$.
3. **A running step:** a two-sided Wilson bound at the chosen $(d,D,n)$, plus a *certified* lower bound on $F_d(\infty)-F_D(\infty)$ exceeding the claimed $\kappa\log(D/d)$ by more than the tolerance. For the concrete pair $(2,128)$ the only value here is a floating-point extrapolation (about $1.7$, compared with $g_1\log64=1.545$). It is a GUIDE, not a certificate. [W]'s proved wide-aspect margin applies only to existential large $d\ge d_0$. Increasing the width alone produces no running: at fixed heights the stiffness change is $F_d-F_D=O(1)$.

## 10. Numerics, provenance, verification

All numerics are floating-point GUIDES. No proof step uses them. Scripts are in `<tmp> `wall_In.py`, `gaussF.py`, `gaussFv.py`, `runF.sh`; output in `runF.out`. They ran with niceness 10 and `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=1`. Peak RSS was 37 MB for `wall_In.py`; the value for the $F$ table is given below the table.

| $h$ | $n$ | $F_h(n)$ | wall contact | transverse contact | wall–wall var ($=4hI_n$) | wall–transverse var | transverse var |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 16 | -0.653161 | -0.49988 | 0.00000 | 0.15328 | 0.00000 | 0.00000 |
| 1 | 32 | -0.662702 | -0.49998 | 0.00000 | 0.16272 | 0.00000 | 0.00000 |
| 1 | 64 | -0.667422 | -0.50000 | 0.00000 | 0.16742 | 0.00000 | 0.00000 |
| 1 | 96 | -0.668992 | -0.50000 | 0.00000 | 0.16899 | 0.00000 | 0.00000 |
| 2 | 16 | -1.029085 | 1.08307 | 0.73652 | 0.30657 | 1.41466 | 1.12745 |
| 2 | 32 | -1.047795 | 1.08330 | 0.73652 | 0.32543 | 1.41473 | 1.12745 |
| 2 | 64 | -1.057189 | 1.08333 | 0.73652 | 0.33485 | 1.41474 | 1.12745 |
| 2 | 96 | -1.060324 | 1.08333 | 0.73652 | 0.33799 | 1.41474 | 1.12745 |
| 4 | 16 | -1.339915 | 11.20560 | 13.40732 | 0.61313 | 11.28597 | 14.05373 |
| 4 | 32 | -1.375476 | 11.20799 | 13.40732 | 0.65087 | 11.28617 | 14.05374 |
| 4 | 64 | -1.394027 | 11.20829 | 13.40732 | 0.66970 | 11.28620 | 14.05374 |
| 4 | 96 | -1.400273 | 11.20832 | 13.40732 | 0.67597 | 11.28620 | 14.05374 |
| 8 | 16 | -1.583666 | 90.91530 | 125.85803 | 1.22627 | 90.52853 | 126.60219 |
| 8 | 32 | -1.647147 | 90.93472 | 125.85633 | 1.30174 | 90.53002 | 126.60645 |
| 8 | 64 | -1.682436 | 90.93715 | 125.85633 | 1.33940 | 90.53007 | 126.60646 |
| 8 | 96 | -1.694745 | 90.93740 | 125.85633 | 1.35194 | 90.53007 | 126.60646 |
| 16 | 16 | -1.579285 | 727.95762 | 1056.63761 | 2.45253 | 726.73113 | 1056.99086 |
| 16 | 32 | -1.868314 | 728.11318 | 1056.53685 | 2.60348 | 726.78814 | 1057.12673 |
| 16 | 64 | -1.930672 | 728.13264 | 1056.53531 | 2.67879 | 726.78917 | 1057.13067 |
| 16 | 96 | -1.953848 | 728.13458 | 1056.53530 | 2.70388 | 726.78918 | 1057.13067 |
| 32 | 32 | -1.856505 | 5825.22321 | 8607.93131 | 5.20696 | 5822.14909 | 8607.65498 |

The $(h,n)=(32,64)$ run was stopped for time after the $(32,32)$ row. Peak RSS of the $F$ run was 717 MB; wall time 2135 s. Extrapolating each height linearly in $1/n$ from its two widest rows (GUIDE) gives $F_h(\infty)\approx-0.672,-1.067,-1.413,-1.719,-2.000$ for $h=1,2,4,8,16$. The doubling differences are $0.395,0.346,0.305,0.281$, decreasing towards $g_1\log2=0.2575$. The wall contact at $h=32$ is $5825\approx0.178\cdot32^3$, confirming the $h^3$ growth of the separate pieces.

**Lean.** No exact finite computation enters any proof above. The constants in (2.1), (4.1) and (5.1) are analytic. So no Lean job was started, and no `#print axioms` output exists.

**Review status.** Everything here is the author's own derivation, with no independent review. §3 rests on [W] (12)–(15) and the §5 transfer, which are themselves unreviewed author proofs.

RESULT: Neither a Wilson inequality nor a Wilson counterexample for $|(H_2-H_{128})-(F_2-F_{128})|\le1/50$ at $n=\lceil e^{\sqrt\beta}\rceil$. PROVED: (i) the flat normalization $(h/V)K(0)=\beta$; (ii) the Gaussian two-height subtraction is uniform in $n$, with an explicit low-band bound $(3\pi/16)(q+\pi/n)$ and operator norms growing like $n/\pi$ (GUIDE numerics: the separate transverse and wall pieces grow like $0.18h^3$ and cancel); (iii) an exact all-width reduction $e_h=-\sigma_h+o(1)$, where $\sigma_h\ge0$ is a Wilson soft-current variance whose Gaussian value tends to zero, so no Gaussian cancellation remains for a subtraction-first argument; (iv) the rough part is paid at threshold $s_p<K/\sqrt\beta$ for $\log n=O(\sqrt\beta)$; (v) the single-chart operator-norm comparison fails at this width by $\|\nabla^2U(0)-I\|\ge hn^2/(2\pi^2\beta)$, from Haar curvature alone; (vi) the smooth $SU(2)$ saddle obstructs only global convexity of the action: its Boltzmann factor is $e^{-2\pi^2\beta n/h}$ and the Bakry–Émery tensor along its negative direction is $\ge2-4\pi^2\beta/(hn^2)>0$. The $U(1)$ analogue holds at this width ([W] (25), CITED); its mechanism does not transfer. FAILED: the single-scale chart route at $n_\beta$ (entropy $e^{C_hV}$, Haar curvature, frame rotation). FIRST UNPROVED STEP: $\sigma_h\to0$ at $n_\beta$, or just $|\sigma_2-\sigma_{128}|\le1/50$. Concretely, a uniform sub-Gaussian tail for the wall-field distance $d(w_x,w_o)$ under the Wilson slab law, followed by a background-adapted soft-band variance bound (8.1).
