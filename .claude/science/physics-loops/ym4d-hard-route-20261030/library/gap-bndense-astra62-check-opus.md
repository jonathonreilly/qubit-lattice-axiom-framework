# Check of row 2002 (gap-bndense-astra62.md)

Checker: Claude Opus 5.5 (laptop subagent), 2026-12-01. One hand check by one model. It is not an independent derivation by a second provider.

Source: `library/gap-bndense-astra62.md` (237 lines), read in full. Line numbers (L) refer to that file.

Context read: `gap-ec-fable.md` §§3.1, 3.5, 5 (target, budget $1/(4\beta^2)=625/2601$, pattern a, GUIDE); `gap-bnfull-astra62.md` (row 1999) and its check; `gap-bn-astra62.md` (row 1994) target and summary, and its check; `gap-cafail-link-astra62.md` (row 1908) §3 and the verdicts of check 1914; `gap-compress-opus.md` (row 839) §§3.2–3.4; `gap-compress-check-astra.md` (row 849) §§3–4.

Replay: `python3 -I ym4d-bndense/check_constants.py` ran and printed its pass line (exit 0). It checks rational comparisons only. `BNdense.lean` (29 lines) restates the same closed natural-number comparisons; I read it and checked each by hand (for example $8\cdot25+16\cdot4\cdot5+12\cdot16=712$). Neither file is a proof of an analytic step. I redid every analytic step below by hand.

Conventions confirmed. $m_\theta\propto e^{u_\theta+\beta S}$ with one term per unoriented plaquette; target $|\operatorname{Cov}(g,u_z)|^2\le L|z|^2E|\nabla g|^2$ for all smooth $g$ and all real quaternion arrays $z$, with $4\beta^2L<1$ uniform in even tori (row 1992 §3.5). At $\beta=51/50$, $t=2\beta=51/25$ and $1/t^2=625/2601$.

---

## 1. "The neutral source on a dense support" (L15–L35)

**(1), first identity (L26–L28).** $m_\theta=e^{u_\theta}m_0/Z$ with $m_0$ the gauge-invariant zero-field Wilson law. For invariant $h$, replace $w$ by $q(s,w)$ and average over $s$. Since $m_0$ and $h$ are invariant, $E_{m_\theta}[hu_z]=Z^{-1}\int h(a)\,(D_\theta K_\theta(a)[z])\,m_0(da)=E_{\bar m_\theta}[hN_{\theta,z}]$, with $Z=E_0K_\theta$. The cases $h=1$ and $u_z$ replaced by $1$ give the means. So the covariance identity holds. $|\nabla h|^2$ is invariant (gauges act by isometries), so the energies agree. N is gauge invariant (right translation of $s$, Haar invariance). **HOLDS.**

**(1), second identity (L29–L30).** $N=E_{\mu_{a,\theta}}u_z$, and the derivative of a normalised exponential family is the covariance. **HOLDS.**

**CITED starting point (L35).** At $a=1$, $\theta=t1$: $\theta_e\cdot q_e=t\operatorname{Re}(s_xs_y^{-1})=t\,s_x\cdot s_y$, one term per bond. So $K_{t1}(1)$ is the periodic O(4) partition function at coupling $t$. **HOLDS.**

## 2. "A current on two distant planes" (L37–L93): point (a)

### 2.1 Spin inputs and normalisation (L49–L51): point (b)

Row 1908 §3 uses the weight $\exp[-\frac\beta2\sum|s_x-s_y|^2]=\mathrm{const}\cdot\exp[\beta\sum_{\rm bonds}s_x\cdot s_y]$, unit $S^3$ spins, each unoriented bond once, even periodic cubes. It proves by hand (reflection positivity, maximiser at zero shift, second derivative): for a real unit Laplacian eigenvector of eigenvalue $\lambda>0$, each spin component has second moment at most $1/(\beta\lambda)$; and $\liminf E|\bar s|^2\ge1-2I_3/\beta$ with $I_3=\int D^{-1}$, $D=\sum(1-\cos k_i)$. It also proves $1<2I_3<6/5$ (check 1914, verdict (b): HOLDS, with two exact data paths).

Here $G_3=\int[2D]^{-1}=I_3/2$, so $I_3=2G_3$ and $2I_3=4G_3<6/5$. At coupling $t=51/25>6/5$, $b=1-4G_3/t>1-30/51>0$. All hypotheses of row 1908 §3 hold (unit spins, coupling $t$ per bond, even periodic cube). The complex-mode form "$V/(t\lambda_k)$" (L49) follows from the real form: real and imaginary parts of $e^{ik\cdot x}$ are eigenvectors with squared norm $V/2$ each (or one real mode of norm $V$ when $k=-k$). The same normalisation is used in row 849 §4 (FSS Section 2, $E|\hat s^a(p)|^2\le|\Lambda|/(\beta E(p))$). **HOLDS** (precision: state that the complex-mode bound is the real-eigenvector bound of row 1908 applied to $\operatorname{Re}$ and $\operatorname{Im}$).

**L51.** $|X_r|^2\le|M_r|^2\le1$. The O(4) model is invariant under all of SO(4) ($s\mapsto gsh^{-1}$), so each component of $M_0$ has the same second moment and $E|X_0|^2=E|M_0|^2/2$. Jensen: $|\bar s|^2\le n^{-1}\sum_r|M_r|^2$, and translation gives $E|M_0|^2\ge E|\bar s|^2$. For large even $n$, $E|\bar s|^2\ge b/2$, so $S\ge b/4=\eta$. **HOLDS.**

### 2.2 Equation (3) (L53–L59)

Put $\varphi_x=n^{-2}(\delta_{x_1,0}-\delta_{x_1,n/2})$. With $e_k=V^{-1/2}e^{ik\cdot x}$, $\langle e_k,\varphi\rangle=V^{-1/2}(1-(-1)^{k_1})$ for $k=(2\pi k_1/n,0,0)$ and zero otherwise. Translation invariance makes distinct complex modes uncorrelated. Each component gives $E|\sum\varphi_xs^c_x|^2\le\sum_{k_1}V^{-1}|1-(-1)^{k_1}|^2/(t\lambda_{k_1})$, $\lambda=4\sin^2(\pi k_1/n)$. Four components give the first inequality of (3); only two are needed, so it holds with $8$ in place of $16$. Then $\sin(\pi k/n)\ge2\min(k,n-k)/n$ and $\sum j^{-2}\le2$ give $\sum_{k=1}^{n-1}[4\sin^2]^{-1}\le n^2/4$, hence $B\le4/(tn)$. **HOLDS.**

### 2.3 The transfer calculation (L61–L84)

- **Kernel.** $T(s,s')=A(s)\prod_xe^{ts_x\cdot s'_x}A(s')$ is real, symmetric, bounded, continuous, so Hilbert–Schmidt. $e^{ts\cdot s'}=\sum_k\frac{t^k}{k!}\langle s^{\otimes k},s'^{\otimes k}\rangle$ is a positive kernel; Schur products and the congruence by $A$ keep positivity. $\operatorname{Tr}T^n=Z(0)$ (each in-plane bond gets $A\cdot A$, each crossing bond one factor). **HOLDS.**
- **Twist.** $\theta_e=te^{i\phi}$ gives $\theta_e\cdot q_e=t\,(e^{-i\phi}s_x)\cdot s_y$, so the seam kernel is $T(e^{-i\phi}s,s')$ and $Z(\phi)=\operatorname{Tr}(U_{-\phi}T^n)$. $U_\phi$ commutes with $T$ ($A$ and the dot products are invariant under a common left rotation; Haar is invariant). $U_{2\pi}=I$, so $U_\phi=\sum_me^{im\phi}P_m$. $p_m=\operatorname{Tr}(P_m\rho P_m)\ge0$, $\sum p_m=1$. $Z(\phi)$ is real for real $\phi$, so $p_m=p_{-m}$. **HOLDS.**
- **$D_n=-F''(0)$ (L68).** Fatou on $(1-\cos m\phi)/\phi^2\to m^2/2$ gives $\sum m^2p_m\le-f''(0)<\infty$; dominated convergence gives equality. $f(0)=1$, $f'(0)=0$, so $-F''(0)=-f''(0)=D_n$. **HOLDS.**
- **Charge-one plane observable (L70).** Left multiplication by $e^{i\phi}$ multiplies $s^0+\mathrm i s^i$ by $e^{\mathrm i\phi}$. So $X_0(e^{i\phi}s)=e^{\mathrm i\phi}X_0(s)$ and $U_\phi X=e^{\mathrm i\phi}XU_\phi$: $X$ raises charge by one. In a charge-homogeneous eigenbasis of $\rho$ (exists: $\rho$ is compact, self-adjoint and commutes with every $P_m$), $X_{ij}=0$ unless $m_i=m_j+1$. $X$ is a multiplication operator, hence normal; row and column squared norms at index $i$ both equal $\int|X_0|^2|e_i|^2\le1$. **HOLDS.**
- **Identity for $S$ (L72–L75).** $S=E|X_0|^2=\operatorname{Tr}(\rho X^*X)=\sum_{ij}r_j|X_{ij}|^2$, and $m_i-m_j=1$ on the support. The rewrite to $\sum m_i(r_j-r_i)|X_{ij}|^2$ needs $\sum_jm_jr_j\,{\rm col}_j=\sum_im_ir_i\,{\rm row}_i$, where ${\rm col}_j=\sum_i|X_{ij}|^2$ and ${\rm row}_i=\sum_j|X_{ij}|^2$; this holds because ${\rm row}_k={\rm col}_k$ at every index $k$, and absolute convergence follows from $\sum|m|p_m<\infty$. **HOLDS.**
- **First Cauchy–Schwarz factor equals $B$ (L77).** $\sum(\sqrt{r_j}-\sqrt{r_i})^2|X_{ij}|^2=2S-2\sum\sqrt{r_ir_j}|X_{ij}|^2$ and $\sum\sqrt{r_ir_j}|X_{ij}|^2=\operatorname{Tr}(\rho^{1/2}X^*\rho^{1/2}X)=E[X_0\overline{X_{n/2}}]$ because $\rho^{1/2}=T^{n/2}/Z(0)^{1/2}$ ($T\ge0$, $n$ even). The value is real and nonnegative, so it equals $\operatorname{Re}E[X_0\overline{X_{n/2}}]$, and $B=2S-2\operatorname{Re}E[X_0\overline{X_{n/2}}]$. **HOLDS.**
- **Second factor (L80–L82).** $(\sqrt{r_j}+\sqrt{r_i})^2\le2(r_i+r_j)$. The $r_j$ part is $\le2\sum_j(m_j+1)^2r_j=2D_n+2$ (mean charge zero by $p_m=p_{-m}$); the $r_i$ part is $\le2D_n$. Total $4D_n+2$. **HOLDS.**
- **Lower bound (L84).** $\eta^2\le S^2\le\frac4{tn}(4D_n+2)$ gives $D_n\ge tn\eta^2/16-1/2\ge tn\eta^2/32$ for large even $n$. So $c_t=t\eta^2/32=tb^2/512>0$. **HOLDS.**

### 2.4 From charge to links, and the upper bound (L86–L93)

Twists $\phi,\psi$ on distinct cuts give $Z(\phi+\psi)$ ($U$ commutes with $T$). The exponent derivative for cut $r$ is $t\sum_{S_r}J_e$, since $J_e=i\cdot q_e=-(is_x)\cdot s_y$. The mixed second derivative of the exponent is zero (disjoint cuts). So $t^2\sum_{e\in S_0,f\in S_r}C(e,f)=F''(0)=-D_n$, and translation parallel to the planes ($n^2$ links in $S_0$) gives the second part of (2) for $1\le r<n$. With $\phi/n$ on every cut, $F''(0)=-\frac t{n^2}E\sum\operatorname{Re}q_e+\frac{t^2}{n^2}\operatorname{Var}\sum J_e$, so $D_n\le\frac t{n^2}n^3=tn$. I also checked consistency: the single-cut and all-cut formulas give the same $\sum_{f\in S_0}C(e,f)$. **(2) HOLDS** for all sufficiently large even $n$, with $c_t=tb^2/512$.

## 3. "Which local estimates fail" (L95–L157): point (c)

**(4) (L97–L102).** $z_I$ has $|I|n^2$ links with entry $i/(n\sqrt{|I|})$, so $|z_I|=1$. Summing (2) over $|I|^2$ plane pairs (all distinct mod $n$): $\operatorname{Cov}=\frac1{n^2|I|}\cdot|I|^2\cdot n^2\cdot(-\frac{D_n}{t^2n^2})=-\frac{D_n}{8t^2n}\le-\frac{c_t}{8t^2}$. Tail distance is $3n/8+1$. **HOLDS. Volume-uniform: yes** (constant $c_t/(8t^2)$).

**Consequences (L104).** Range-$r$ approximation in operator norm: test the error on $z_I,z_H$. Summable entry tail: $(n/2+1)\cdot c_t/(t^2n)\ge c_t/(2t^2)$ at distance $\ge n/4$. Opposite plane: some $|C(e,f)|\ge D_n/(t^2n^4)\ge c_t/(t^2n^3)$. **HOLDS.**

**Almost-every-orbit version (L106).** At fixed $n$, $a\mapsto\operatorname{Cov}_{\mu_{a,\theta}}$ is continuous (compact integrals, positive denominator); a strict violation at $a=1$ persists on an open set, which has positive mass under the full-support orbit marginal. The note uses no $n$-uniform lower bound on that mass. **HOLDS** as stated (for one common deterministic $v$).

**(4a) (L108–L139).** Each step redone:
- $f$ is entire and $2\pi$-periodic; shifting the coefficient integral to $\operatorname{Im}\phi=\pm H$ gives $|p_m|\le Ce^{-|m|H}$ for every $H$, so the series converges at $\mathrm ih$ and equals $f(\mathrm ih)=E_p\cosh(hm)$. At $\phi=\mathrm ih$, $\cos(\phi/n)=\cosh(h/n)$ and the sine term is imaginary, so $|Z(\mathrm ih)|\le Z(0)\,E\exp[t(\cosh(h/n)-1)\sum_{\rm dir1}s_x\cdot s_y]\le Z(0)\exp\{tn^3(\cosh(h/n)-1)\}$. **HOLDS.**
- $h=n^{-1/2}$: $\cosh x-1\le x^2$ on $|x|\le1$; bound $e^t$; $\cosh(hm)\ge(hm)^4/24$ gives $E_pm^4\le24e^tn^2$. **HOLDS.**
- $-f'(\phi)=\sum p_mm\sin(m\phi)\ge\phi D_n-\phi^3E_pm^4/6$ (even in $m$; $\sin u\ge u-u^3/6$, $u\ge0$). At $\phi=a_0/\sqrt n$ with $a_0^2\le c_t/(8e^t)$: $\ge c_ta_0\sqrt n-4e^ta_0^3\sqrt n\ge c_ta_0\sqrt n/2$. $0<f\le1$ gives $-F'\ge-f'$. **HOLDS.**
- $\theta'_e=te^{i\phi/k}$ on the $k=n/8$ cuts of $H$: per-link change $\le t\phi/k=8ta_0n^{-3/2}$; $n^3/8$ links; $\|\theta'-\theta\|_2\le\sqrt8\,ta_0\le\epsilon$. $|\theta'_e|=t$ on every link. Flatness: direction-1 phases depend only on $x_1$ and commute, so every plaquette holonomy is $1$. **HOLDS.**
- $N_{\theta',z_I}(1)$: $\partial_\psi(te^{i\psi/k})=ti/k$ and $z_I=(\sqrt k/(tn))\,\partial_\psi\theta$, so $N=(\sqrt k/(tn))F'(\phi)\le-c_ta_0/(2t\sqrt8)$. **HOLDS.**
- $N_{\theta,z_I}\equiv0$ for the real uniform field: a common left rotation of all spins conjugates every $q_e$, keeps the weight, and averages $i\cdot q_e$ to zero. **HOLDS.**
- Second background: $\int K_{\theta'}N_{\theta',z_I}\,da=\int u_{z_I}(q)e^{u_{\theta'}(q)}dq$ after $a_e\mapsto q_e$ at fixed $s$ (Haar preserving); it factorises, and each $I$-link factor $\int(i\cdot q)e^{tq_0}dq=0$ ($\theta'$ is real on $I$). So $N_{\theta',z_I}$ takes a value $\ge0$; its range has length $\ge2h$, $h=c_ta_0/(4t\sqrt8)$, so $\inf_u\sup_a|\cdot-u|\ge h$. Essential supremum: $N$ is continuous in $a$ and both orbit marginals have full support. **HOLDS.**

**Volume-uniformity and class (point (c)).** $h_{t,\epsilon}$ depends on $t,\epsilon$ only; the field change sits at tail distance $\ge3n/8$; the bound is a supremum (and essential supremum) over individual orbits with one constant $u$ for the pair of fields. This is the class "individual orbits with one common error", and it is **volume-uniform as claimed**. It says nothing about the integrated law, as L233 states.

**(5) (L141–L155).** $K_{\theta^\alpha}(a^+)=Z(\alpha)$; on the seam $\theta_e\cdot(-q_e)=(-\theta_e)\cdot q_e$ adds twist $\pi$, so $K_{\theta^\alpha}(a^-)=Z(\alpha+\pi)$. **HOLDS.**

Cited input, point (b): corrected TB2 (row 849 §4, finite-box inequality and $\liminf(1-Z_{\rm anti}/Z_{\rm per})\ge[(1-NG_3/\beta)_+]^2/(2N^2)$, even $b\to\infty$). Its hypotheses are the periodic cube with even side, unit $S^3$ spins, coupling per unoriented bond, and the FSS component bound, which row 1908 §3 rebuilds by hand with the same normalisation. $Z(\pi)$ is the antiperiodic ($-I$ seam) function. With $N=4$, coupling $t$: $\liminf\ge b^2/32$. Hypotheses hold. **HOLDS.**

$F(0)-F(\pi)\ge1-Z(\pi)/Z(0)\ge d=b^2/64$ for large even $n$. $G(\alpha)=F(\alpha)-F(\alpha+\pi)$, $G(\pi)-G(0)=2(F(\pi)-F(0))\le-2d$ ($F$ is $2\pi$-periodic), so some $\alpha_n\in(0,\pi)$ has $G'(\alpha_n)\le-2d/\pi$. $|\partial_\alpha\theta^\alpha|^2=n^3t^2/n^2=t^2n$. Then $|N(a^+)-N(a^-)|=|G'|/(t\sqrt n)\ge2d/(\pi t\sqrt n)$. Single-link: $N_z=n^{-3/2}\sum_e N_{e}$, so some link has difference $\ge2d/(\pi tn^2)$. **(5) HOLDS.**

**Gauge equivalence (L157).** On a graph whose cycles all cross the seam an even number of times, the seam signs are a coboundary; vertex signs from a root reproduce them. So $a^\pm$ have equal restricted orbits; contractible Wilson loops and patches of radius $<n/4$ qualify. The approximation error is then at least half the difference: $d/(\pi t\sqrt n)$ and $d/(\pi tn^2)$. This beats any $Ce^{-cn}$ remainder for large $n$. Field deviation $\le t\alpha/n<t\pi/n$. **HOLDS WITH PRECISION**: (5) is algebraic ($n^{-1/2}$), **not volume-uniform**; the note says so (L157) and makes no such claim. Its "uniform error" is a supremum at the two orbits $a^\pm$. For an arbitrary (not necessarily continuous) function of restricted orbits it does not pass to an essential supremum; that needs continuity of the approximant. The note does not claim the essential-supremum form for (5).

## 4. "A bound under the full Wilson law" (L159–L225): point (d)

**Source classes (L161–L168).** For $H_e=1$, $\sum|v_x-v_y|^2=\langle v,\mathcal Lv\rangle$ (each real component), so the spectral subspace $\{\lambda\ge9\}$ of the 3D Laplacian (spectrum $[0,12]$) is included. Pattern a: horizontal Laplacian $=\mathcal L_{2D}\otimes I$, spectrum $[0,8]$; the band $[127/16,8]$ tensored with any $x_3$ dependence is included. Staggered $v_x=(-1)^{x_1+x_2}b_{x_3}$: each horizontal link gives $4|b_{x_3}|^2$, two per vertex, quotient $8\ge127/16$ (needs even periods in directions 1, 2). Gauge covariance: $v\mapsto gvg^{-1}$, $\theta\mapsto g_x\theta g_y^{-1}$ maps the class to itself. **HOLDS.**

**Ward identity (6) (L170–L177).** The flow $w_e\mapsto e^{sv_x}w_ee^{-sv_y}$ preserves Haar and $S$. Left and right multiplication by an imaginary unit are skew, so $\theta\cdot(v_xw)=-(v_x\theta)\cdot w$, $\theta\cdot(wv_y)=-(\theta v_y)\cdot w$, and $\frac d{ds}u_\theta=-u_z$. Change of variables gives $E\langle\nabla g,Y\rangle=E[gu_z]$; $g=1$ gives $Eu_z=0$. $Y_e$ is tangent. $|Y_e|^2=|v_x|^2+|v_y|^2-2v_x\cdot(w_ev_yw_e^{-1})$; six incidences per vertex give $6\|v\|^2$. **HOLDS** (for all smooth $g$; no linearity used).

**One-link adjoint mean (L179).** The plaquettes through $e$ are real-linear in $w_e$; $|B|\le2\beta+4\beta=6\beta$. For $B=r1$: conjugation invariance makes $E\operatorname{Ad}$ scalar; the trace of the conjugation matrix is $3(2s_0^2-1)+2(1-s_0^2)=4s_0^2-1$. $\int_{-1}^1\frac d{ds}[(1-s^2)^{3/2}e^{rs}]ds=0$ gives $rE(1-s_0^2)=3a_4$, so the scalar is $1-4a_4/r$. The recursion $a_m=r/(m+ra_{m+2})$ (Bessel ratio $a_m=I_{m/2}/I_{m/2-1}$ with $I_{\nu-1}-I_{\nu+1}=(2\nu/r)I_\nu$; I rederived it) gives $1-4a_4/r=a_4a_6$. General $B$: $w=\hat Bw'$, $E\operatorname{Ad}_w=a_4a_6(r)\operatorname{Ad}_{\hat B}$. **HOLDS.**

**(7) (L181–L200).** Each constant redone:
- $51^2=2601<2625$, so $\beta^2<21/20$, $y\le36\beta^2<37.8<40$, $r\le6\beta<20/3$.
- $\operatorname{Var}s_0\ge0$ gives $a_4^2+3a_4/r\le1$; at $a_4=4/5$, $r<20/3$, the left side exceeds $16/25+9/25=1$. So every link's conditional mean has norm $a_4(r)<A=4/5$.
- $b_m=y/(m+b_{m+2})\ge0$; $b_{10}\le y/10<4$; $b_8\ge y/12$. $a_4a_6=b_6/(4+b_6)=y/(24+4b_8+y)\le y/(24+4y/3)=f(y)$.
- Staples: middle links have tails at $\pm e_j,\pm e_k$ from the tail of $e$; pairwise offsets $2e_j$ or $e_j\mp e_k$, torus distance 2 for periods $\ge4$; parallel links share a plaquette only at transverse offset one. So given all other links (including $e$ and all side links) the two middle links are independent, and each conditional law equals its one-link conditional. $|E[p_i\mid\cdot]|\le A$, $|E(p_i\cdot p_j)|\le A^2$.
- $E|B|^2\le4\beta^2+4\cdot2\beta\cdot2\beta A+4\beta^2+12\beta^2A^2=(8+16A+12A^2)\beta^2=\frac{712}{25}\beta^2<\frac{712\cdot21}{500}=29.904<30$.
- $f'(y)=24/(24+4y/3)^2>0$, decreasing: $f$ increasing and concave. $\|E\operatorname{Ad}\|\le E\,a_4a_6(r)\le Ef(y)\le f(Ey)\le f(30)=30/64=15/32$.

**(7) HOLDS** for every field with $|\theta_e|\le2\beta$, every torus with periods $\ge4$.

**The cost and (8) (L202–L209).** Full strength: $|z|^2=t^2\sum|v_xH_e-H_ev_y|^2\ge9t^2\|v\|^2$; $E|Y|^2\le(6+6q)\|v\|^2$; $(6+6q)/9=(141/16)/9=47/48$. Pattern a: rotating one horizontal plane by a fixed $g$ (conjugation in the plane, one-sided on the adjacent vertical links) preserves Haar, the plaquettes and the real horizontal field; so each vertical link has a left- or right-invariant, hence Haar, marginal and $E\operatorname{Ad}=0$. Four horizontal incidences per vertex: $E|Y|^2\le(6+4q)\|v\|^2=\frac{63}8\|v\|^2$; $|z|^2=t^2\sum_{e\parallel1,2}|v_x-v_y|^2\ge\frac{127}{16}t^2\|v\|^2$; ratio $\frac{63}8\cdot\frac{16}{127}=\frac{126}{127}$. Cauchy–Schwarz in (6). $t^2=4\beta^2$, so $4\beta^2L_*=126/127<1$. **(8) HOLDS.**

**Exact scope of (8), point (d).**
- Tests: **all smooth $g$**.
- Fields: (i) every full-strength field ($|\theta_e|=t$ on every link, any directions, including the uniform field and pattern f); (ii) pattern a.
- Sources: only rotation sources $z_e=v_x\theta_e-\theta_ev_y$ with deterministic imaginary $v$ and the Rayleigh condition (ratio $\ge9$ for full strength; horizontal ratio $\ge127/16$ for pattern a). These are cones, not linear spaces in general, and the two conditions are not closed under adding a source from outside the class.
- Not covered: rotation sources below the thresholds; real (scalar) components of sources; imaginary sources that are not discrete gradients of a vertex field; **every source on the vertical links of pattern a** (there $z_e=0$ identically). Row 1992 §5 (GUIDE) located its largest $\epsilon'$ at pattern a on exactly those vertical links (the induced O(4) ferromagnet). So (8) "covers pattern a" only in the narrow horizontal band $[127/16,8]$, away from the GUIDE's worst mode. Fields that are neither full strength nor pattern a (for example partial strengths, other zero sets) are not covered.

The note's statements at L13, L161, L231 and L237 match this scope ("high-frequency rotation sources"). **HOLDS.**

**Linear tests (L211–L217).** Global conjugation fixes the real field (uniform and pattern a), so $Ew_e=c_e1$, $|c_e|\le E|E[w_e\mid\cdot]|<4/5$; vertical links of pattern a have $c_e=0$. Testing (6) on $u_y$: $E[y_e\cdot(v_xw_e-w_ev_y)]=c_ey_e\cdot(v_x-v_y)=(c_e/t)\,y_e\cdot z_e$. Bound $\frac4{5t}|z||\operatorname{Im}y|$. Energy: $E|\nabla u_y|^2=\sum(|y_e|^2-E(y_e\cdot w_e)^2)$; conjugation invariance kills $E[s_0\mathbf s]$ and makes $E\mathbf s\mathbf s^T=\frac{E|\mathbf s|^2}3I$, so the energy is $\ge\frac23|\operatorname{Im}y|^2$. Ratio $\frac{16}{25t^2}\cdot\frac32=\frac{24}{25t^2}$. **HOLDS** — **only for linear tests $g=u_y$**, for every rotation source (every $v$), in the uniform real field and pattern a. It does not extend to nonlinear tests.

**Limit of the direct rotation argument (L219–L225).** $E|Y|^2\ge6(1-q)\|v\|^2$; for $v_x=i\cos(2\pi x_1/n)$, $\sum|v_x-v_y|^2=4\sin^2(\pi/n)\|v\|^2$ (only direction-1 links); constant shifts only increase $\|v\|^2$ (mean zero). The ratio grows like $n^2$. This is a statement about the method, as labelled. **HOLDS.**

## 5. "Verification and summary" (L227–L237)

- L229: (2), (4), (4a), (5) as checked above. The inputs from rows 839, 849, 1908 and check 1914 are used with satisfied hypotheses. "Applies whenever $t>4G_3$" is right (row 1908 gives $4G_3<6/5<51/25$). **HOLDS.**
- L231: matches §4 above (all smooth tests in the sectors of (8); linear tests for all rotation wavelengths). The list of open items is correct; add "sums of sources across sectors" and "fields that are neither full strength nor pattern a". **HOLDS.**
- L233 (ARGUED): correct. The obstructions concern individual orbits; the orbit marginal weight of the bad orbits has no $n$-uniform lower bound in these proofs.
- L235: "The lead-side kernel replay ... pending" is out of date: the lead replayed the Lean file (per the brief). Editorial only.
- L237 RESULT: "volume-uniform obstruction" refers to (4a) (and (4)); that is correct. Not overstated.

---

## What is established for (BN') at $\beta=51/50$ after rows 1994, 1999, 2002, and what remains

Each item below has one hand check by Claude Opus 5.5 (rows 1994, 1999 by their checks; row 2002 by this file). Established: $R(0)\le11/50$; the same bound for sources with two free endpoints under any field; small forest fields (total strength $\le1/1000$, row 1994); $R\le5/21$ for full-strength fields on induced matchings; chordless forests at small per-link strength (non-explicit $\delta_D$); the implication Box$(m,\kappa)\Rightarrow$(BN),(BN') (row 1999). Row 2002 adds: for every admitted field on tori with periods $\ge4$, $\|E\operatorname{Ad}_{w_e}\|\le15/32$; for every full-strength field and for pattern a, the strict budget $4\beta^2L\le126/127$ for **all smooth tests** but only for **rotation sources** above the stated Rayleigh thresholds; and $4\beta^2L\le24/25$ for **linear tests** and all rotation sources in the uniform field and pattern a. Row 2002 also proves that no orbit-by-orbit local recovery of the neutral source can work: (4) and (4a) are volume-uniform on individual orbits, and (5) gives an algebraic lower bound against contractible-loop data. What remains is the unrestricted (BN'): for extensive fields of order-one strength (uniform, pattern a, pattern f, packed triples), the response to rotation sources below threshold with nonlinear tests, to real-part sources, to non-gradient imaginary sources, to all sources on the zero-field vertical links of pattern a (the GUIDE's worst mode), to sums of sources across these classes, and all fields outside the two covered families. The single sufficient input stays the box gap Box$(m,\kappa)$ of row 1999 (15), unproved. By (4)–(5), any proof must use the integrated orbit weight, not orbit-wise local control. (M-1r) at $51/50$ stays open.

## Verdict table

| Item | Lines | Verdict |
|---|---|---|
| (1) both identities, energy equality | L17–L33 | HOLDS |
| Uniform field at $a=1$ is O(4) at coupling $t$ | L35 | HOLDS |
| Spin inputs: $I_3=2G_3$, $4G_3<6/5$, $b>0$, component bound $V/(t\lambda_k)$, $S\ge b/4$ | L49–L51 | HOLDS (precision: complex modes from real eigenvectors) |
| (3) $B\le4/(tn)$ | L53–L59 | HOLDS (constant 16 can be 8) |
| Transfer trace, charge law $p_m$, $D_n=-F''(0)$ | L61–L68 | HOLDS |
| Charge-one observable, $S$ identity, Cauchy–Schwarz, $S^2\le B(4D_n+2)$, $c_tn\le D_n$ | L70–L84 | HOLDS |
| (2) link sums and $D_n\le tn$ | L39–L47, L86–L93 | HOLDS |
| (4) and its consequences | L97–L104 | HOLDS (volume-uniform) |
| Almost-every-orbit version | L106 | HOLDS |
| (4a) with $h_{t,\epsilon}=c_ta_0/(4t\sqrt8)$, sup and ess sup | L108–L139 | HOLDS (volume-uniform; individual orbits, one common constant) |
| $K(a^\pm)=Z(\alpha),Z(\alpha+\pi)$; cited TB2 (rows 839/849) | L141–L148 | HOLDS (hypotheses checked) |
| (5) and single-link version | L148–L155 | HOLDS |
| Restricted-orbit equivalence and scope of (5) | L157 | HOLDS WITH PRECISION (algebraic, not volume-uniform, as the note says; supremum at two orbits, no ess-sup form for discontinuous approximants) |
| Source classes and gauge covariance | L161–L168 | HOLDS |
| Ward identity (6) | L170–L177 | HOLDS |
| One-link adjoint mean $a_4a_6$ | L179 | HOLDS |
| (7) $\|E\operatorname{Ad}\|\le15/32$ | L181–L200 | HOLDS |
| (8) $4\beta^2L_*=126/127$ (47/48 full strength) | L202–L209 | HOLDS (all smooth tests; rotation sources above threshold only; no vertical-link sources in pattern a) |
| Linear tests, $24/25$ | L211–L217 | HOLDS (linear tests only) |
| Limit of rotation argument | L219–L225 | HOLDS |
| Summary and RESULT | L227–L237 | HOLDS (L235 replay status out of date) |

RESULT: No FAILS and no GAP. Every numbered equation (1)–(8), the curvature bounds $c_tn\le-F''(0)\le tn$, the charge-one transfer argument, the cited spin inputs (row 1908 §3: $4G_3<6/5$, FSS bounds at coupling $t$ per bond; row 849 corrected TB2) and the budget $4\beta^2L=126/127$ HOLD on this hand check. (4) and (4a) are volume-uniform obstructions on individual orbits with one common constant; (5) is algebraic only, as stated. (8) holds for all smooth tests but only for rotation sources above the Rayleigh thresholds; it gives nothing on pattern a's vertical links. The 24/25 bound holds for linear tests only. Unrestricted (BN') and (M-1r) at $\beta=51/50$ remain open.
