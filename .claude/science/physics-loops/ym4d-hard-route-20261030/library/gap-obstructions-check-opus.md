# Check of three proved obstructions (FINISH row 2020)

Checker: Claude Opus 5.5, laptop subagent. Date: 2026-12-01.
Scope: rows 1990 (A), 2006 (B), 2014 (C). Each step was redone by hand.
Nothing recalled or numerical is load-bearing here.

Status: complete.

## A. Row 1990, `gap-m1r2-astra62.md` (finite conditional data, the chain Q)

### A.1 Truth

Verdict: **HOLDS.** I redid each load-bearing step.

- (1)-(2), lines 105-139. For gauge-invariant $u$ the change of
  variables $y\mapsto g^{-1}y$ removes $g$. The form is then the sum of
  squared moments in (2). Zero form gives $Mu\perp$ every coordinate
  polynomial, so $Mu=0$ by Stone-Weierstrass. Positivity and
  injectivity hold at each $\beta>0$.
- (3), lines 141-158. The Jentzsch argument on $k>0$ gives a simple top
  eigenvalue. Rows of $p$ sum to one by the eigenvalue equation. $P\ge0$
  gives spectrum in $[0,1]$, so $r<1$ on the centered physical space.
- Infinite spectral support, lines 190-227. If the support were finite,
  injectivity gives $f=Pg$; both sides are continuous, so equality holds
  everywhere. I checked the point $\theta_0=\pi+i\log(2+\sqrt3)$:
  $\cos\theta_0=-\cosh(\log(2+\sqrt3))=-2$, and
  $\frac{d}{d\theta}(2+\cos\theta)=-\sin\theta_0=i\sqrt3\ne0$. So the zero is
  simple. $N_1>0$ on the real axis, so the right side is not identically
  zero. The parity argument is correct. The orbit average has the form
  $A+B\sqrt{2+\cos\theta}$ with $B>0$, because center flips fix each
  $U_p$ and reflections fix $\operatorname{Re}U_p$.
- Indicator version, lines 229-233. A continuous $Pu$ cannot equal two
  different constants on the points $x(\pi/2\mp\eta)$ for all small
  $\eta$, by continuity at $x(\pi/2)$. Correct.
- (4), lines 235-265. A nonzero polynomial of finite degree cannot vanish
  on infinitely many support points, so $q_J<r_f^b$ strictly. The Hankel
  rank argument is correct; lag two avoids the lag-zero term.
- (5), lines 269-315. The vertex-walk on $N$ equal-mass bins of $Y$ keeps
  at most $m$ interior values, so $\pi h_0^2\ge1-m/N$. The polynomial
  repair keeps the constraints exact. $Y$ has no atoms by the chart
  argument. Correct.
- Gram approximation, lines 341-353. Simultaneous gauge invariance of the
  dot product turns the $g$-average of $(x\cdot gy)^j$ into
  $\langle\Phi_j(x),\Phi_j(y)\rangle$ with $\Phi_j=\int(g\,\cdot)^{\otimes j}dg$.
  $\Gamma$-averaging keeps a finite Gram form and the error. Correct.
- Density bounds, line 372. Lower: $p-s(p+\delta)\ge(1-s)d-s\delta=\Delta$.
  Upper: $(2p-\Delta)-((1+s)p+s\delta)=(1-s)(p-d)\ge0$. Correct.
- (7), lines 374-382. $\langle h,Ph\rangle\ge0$ and
  $\langle g_0,Bg_0\rangle\ge\langle g_0,Pg_0\rangle-\delta(\pi g_0)^2\ge(1-\delta)(\pi g_0)^2$.
  Correct.
- Block form, lines 384-397. $D_h$ is self-adjoint and kills
  $S+E_0\ni\mathbf1$, so its range is orthogonal to $E_0$ and to
  $\mathbf1$. Thus $R=P_0\oplus A$. $\lambda>b>r$ gives (8).
- Positivity of $Q_\sigma$, lines 406-427. $E_0$ is spanned by
  eigenvectors, so $P$ commutes with its projection, and
  $|\langle v,y\rangle|^2\le r_{\min}^{-1}\langle y,Py\rangle$ holds on the whole
  physical space. With $\kappa=\epsilon\sqrt{\langle g,D_hg\rangle/r_{\min}}<1$
  the perturbing form is at most $\kappa\langle y,Ry\rangle$. Correct.
  $Q_\sigma u=Pu$ pointwise for $u\in S$, since $v,w\perp S$ and
  $D_hS=0$ hold as integrals.
- (10), lines 429-453. I recomputed both components on $E_0\oplus J$:
  $(z-P_0)a=\sigma\epsilon H_w v$ and $(z-A)b=\epsilon^2H_vH_w w=w$.
  $H_w\ge|\langle g,w\rangle|^2/(z-\lambda)\to\infty$ as $z\downarrow\lambda$, so a
  root exists. $z<1$ by contraction and simplicity. Correct.
- (11), lines 455-465. The overlaps differ by $2\epsilon H_wG(z)$, and
  $G(z)\ne0$ since $z>\lambda>b$. $Q\ge0$, so the spectral bound holds for
  every $t\ge0$. Correct.
- §4, lines 471-519. Nested words, adaptive procedures and the
  $T\to\infty$ limit for $Q$ are correct. One box already suffices to
  defeat a fixed $m$: take $a>e^{-m}$.
- §5, lines 531-577. I rederived $p=\lambda_0c(x,y)/[N_1(x)N_1(y)]$ from
  $\psi=MN_1/\lambda_0$; the factor $M$ cancels. Each log-ratio moves by
  at most $\beta D$, so (12) holds. (13) follows from
  $\|(I-\Pi)P\|\le e^{2\beta h}-1$ and $\|\Pi P_{\rm c}\|=s_h$. Correct.

### A.2 What it excludes, exactly

Fix $\beta>0$, one spatial box, the stationary ($T=\infty$) Wilson
cylinder, and the mark $F$ (or the positive-trace indicator). Let
$\mathcal C(P,S)$ be the set of transitions $Q$ on the slice space with:
stationary law $\pi$; symmetric real-analytic density $0<q<2p$; positive,
injective transfer with simple top eigenvalue; invariance under gauge
changes in each variable and under $\Gamma$; and $Qu=Pu$ pointwise for
all $u\in S$. For every finite $S$ of bounded gauge-invariant functions,
and every $a<1$, some $Q\in\mathcal C(P,S)$ has an $F$-autocovariance
at least $cz^t$ with $z>a$.

So it excludes: any argument that deduces an upper bound
$\operatorname{Cov}(F,F\circ\tau_t)\le Ce^{-mt}$, $m>0$, from premises
that every member of $\mathcal C(P,S)$ also satisfies. The list $S$, its
size, the adaptive choices and the history depth may depend on the box.
This already fails on one fixed box. It does not need large volume.

It does **not** exclude:

1. A box-uniform modulus of continuity in the starting field, such as (12).
   §5 proves the $Q$ must break (12) once $S$ holds the cell indicators.
2. A pointwise lower bound on the transition density at the true
   constant, $q\ge d=\min p$ (a Doeblin bound). The constructed $Q$ has
   only $q\ge\Delta<d$, with $\Delta\to0$ as $a\to1$. On one box, Doeblin
   at $d$ gives decay $(1-d)^t$, so this premise is outside the class.
   It gives no box-uniform rate, since $d$ depends on the box.
3. Infinitely many tests, or all-input estimates on $P$.
4. Spatial locality of the action, reflection positivity in spatial
   cuts, or the hypercubic rotations that exchange time and space.
5. Consistency between boxes. Each $Q_\Lambda$ is built per box.
6. The local specification, the full two-slice law, or finite-size
   criteria of Dobrushin-Shlosman type, which use those.
7. Lower bounds on decay.

### A.3 Scope sentences

No sentence states a false scope. Two need a small precision.

- Lines 571-577: "The $Q$ of §3 at this $a$ necessarily violates (12)"
  needs "when $S$ contains the cell indicators $\mathbf1_{B_i}$".
  Line 571 implies it ("matches these queries"), but line 575 does not
  say it.
- Summary, line 653: "Every finite time compression" means only the
  Krylov top-Rayleigh compression in (4) and the fixed-matrix forms
  $u^\top A^nv$. The line says "in (4)", so it is not inflated.

The RESULT line (667) says "alone". That matches the class above.

## B. Row 2006, `gap-m1r51-astra62.md` (matrix-norm floors at $\beta=51/50$)

Context read: Theorem TN, definitions of $\bar a$, (TN-a), (TN-b), (I1),
§3.5 and form (7.1) in `gap-bntyp-fable.md` (lines 56-173, 351-375).

### B.1 Truth of (1), the zero-field floor

Verdict: **HOLDS.**

- Lines 25-32. At zero field one gauge at an endpoint makes $U_e$ and an
  open $W_P$ Haar. So $E(c\cdot U_e)^2=1/4$ and $E|\nabla(c\cdot U_e)|^2=3/4$.
  The $h$-average gives second moment $I/4$, so the staple covariance is
  $p/4$. Thus $D(e,e)\ge1/(2\sqrt3)$ and $\sum_{f\in P}D(e,f)\ge p/(2\sqrt3)$.
  The four staples and $e$ are edge-disjoint for $n\ge3$. $D\ge0$, so the
  constant vector gives $\|D\|\ge(1+4p)/(2\sqrt3)$.
- $p\ge a$, lines 42-48. Taylor coefficient of $(t-a)e^{\beta t}$ at
  order $k\ge1$ is $\frac{\beta^{k-1}}{(k-1)!}(1-a\beta/k)>0$ since
  $a\le\beta/4$ and $\beta<2$. The kernel has $v$-mean zero, so it equals
  $\sum_{k\ge1}c_k(t^k-b_k)$, and each $t^k-b_k$ is the Gram kernel of
  $u^{\otimes k}-\int v^{\otimes k}dv$ (I checked the cross terms equal $b_k$).
  Schur products, the gauge projection and the diagonal half-weights keep
  positivity. $\operatorname{Tr}(T_*T^{n-1})=\operatorname{Tr}(T^{(n-1)/2}T_*T^{(n-1)/2})\ge0$.
- $a_4(\beta)>6/25$. The recurrence $1/a_d=d/t+a_{d+2}$ is the Bessel
  identity $I_{\nu-1}-I_{\nu+1}=(2\nu/t)I_\nu$ with $\nu=d/2$. So
  $a_4(1)>1/(4+1/6)=6/25$, and $a_4$ increases.
- Arithmetic: $\frac{51}{50}\cdot\frac{49}{25}=\frac{2499}{1250}>\frac74>\sqrt3$.

### B.2 Truth of (2)-(3), the forest-completion class

Verdict: **HOLDS** (all even cubes $n\ge4$ for forests; all sufficiently
large even $n$ for the long-cycle extension).

- (4), lines 78-83. Parseval over an orthonormal basis $c$ gives
  $E(U_e\cdot W_P)-m_e\cdot m_P$. Each $f$-gradient sum is $3$, and
  Cauchy-Schwarz over four terms gives $2\sqrt3$. Correct; one-sided
  bounds suffice.
- Forest means, lines 85-92. Root gauge plus tree increments are
  independent Haar for every fixed $U$. So the gauge-averaged field weight
  is the constant $\prod_fZ_4(|\theta_f|)$. Gauge-invariant means equal
  zero-field means. For open products, $W_Q(U^g)=g_0Lg_0^{-1}W_\gamma(U^g)$
  with $g_0$ independent of the increments; this gives (5). Different
  components give zero means by a central sign. Correct.
- (6), lines 94-99. If $e\notin F$ but the endpoints connect, $\gamma$
  has odd length $\ge3$ (bipartite, simple), so $|m|\le q^3$. Each of the
  three cases is at least $(1+4p)(1-a_e^2)-5q^6$ term by term. Correct.
- (7), lines 101-111. The normalizer $Z_4(2\beta)$ is constant, so
  $V\mid X=x\sim m_{-2\beta x}=Q_1^{z}(y,\cdot)$ with $y=z=-x$.
  $E r_e^2=2\beta^2(1-q)$; $a_4(r)\le r/4$. $q=a_4(51/25)$ lies in
  $(3/7,9/20)$: lower via $a_6(2)<1/3$, upper via $a_6(2)>4/13$ (the note
  uses the weaker denominator $4+8/13$; still valid). Then
  $(49/25)(37/40)-1/20=1763/1000>7/4>\sqrt3$. Row sums exceed $\beta/2$.
- Long cycles, lines 113-134. Kernel bounds
  $e^{-4\beta}\le K\le e^{4\beta}$ from $|\theta|\le2\beta$ and
  $e^{-r}\le Z_4(r)\le e^r$. The Doeblin split gives
  $|K_1\cdots K_m-1|\le\varepsilon^{-1}(1-\varepsilon)^{m-1}$; terms with a $\Pi$
  collapse to $\Pi$ because every $K$ and $B$ is doubly stochastic. A
  longest arc between marks has $m\ge\sqrt n/2$. At most $n^3$ cycles.
  The density ratio bound gives mean changes $\le d_n$, so loss
  $\le14d_n$ over five tests. $n^3\delta_n\to0$. Correct, but the $n$
  needed is very large ($\varepsilon=e^{-4\beta}\approx0.017$); the note
  says "sufficiently large", which is honest.
- Lines 64-66 (completion by zero). An estimate that reads only the
  forest fields and holds for every completion holds at $v_f=-x_f$ off
  $F$. The a.e. version follows from positive conditional density and
  continuity of the test moments. Correct.

### B.3 Truth of (10), the complete-plaquette class

Verdict: **HOLDS WITH CORRECTION** (one stated reason is incomplete; the
inequality is true).

- Square law, lines 176-178. Tail gauge: $s$ Haar, independent of $R$.
  Head gauge: $ER=p$ and $E[tR]=Et^2$ real. Internal gauges make the
  three increments uniform with product $w$, so the extra density is the
  convolution $K(w)/Z$. Correct.
- (11), lines 180-184. For central kernels the $m$-fold convolution is
  $\sum_k(k+1)\prod_jb_k(r_j)\chi_k$. With $|\chi_k|\le k+1$ the $k=2$
  majorant is $9\prod b_2$. Successive ratio
  $\le\frac{(k+2)^2}{(k+1)^2}\prod_j\frac{r_j}{2(k+2)}\le\frac{16}{9}(21/80)^3<1/20$.
  With $b_2\le a_4r/6$ this gives (11). Correct.
- $T<A/2$ since $10(7/20)^3=0.429$; $Z>4/5$ since
  $(4+10(7/20)^4)(9/20)^4<1/5$. Correct.
- Second moments, lines 188-190. $1=4a/r+a\,a_6$ gives the longitudinal
  variance $a/r+a(a_6-a)\le a/r\le1/4$. $a/r>5/24$ for $r\le2\beta$. The
  conditional one-link tilt of radius $\le4\beta<9/2$ gives $a<3/4$, so
  $p<3/4$, and $Et^2<4/7<3/5$. Correct.
- Centred trace, lines 192-201. I recomputed
  $\operatorname{Cov}(s,w)=pV_s$, $\operatorname{Cov}(t,w)=\operatorname{Var}(t)s_0$ and
  $\operatorname{Cov}(Y,h\cdot w)=h^T[\operatorname{Var}(t)I-p^2V_s-V_w]s_0$. The bracket
  is a difference of two positive matrices each of norm $<3/5$. Correct.
- **Correction, line 201.** "$|Y|<2$, so $|\operatorname{Cov}(Y,B)|\le2T$" does
  not follow: $|Y|<2$ and $|B|\le T$ give only $4T$. A correct route:
  $|\operatorname{Cov}(Y,B)|\le\sqrt{\operatorname{Var}Y}\,\|B\|_\infty$, and
  $EY^2\le E|s-s_0|^2(1+pa_0)^2<1\cdot(1.34)^2$, so $\sqrt{\operatorname{Var}Y}<2$.
  The stated $2T$ holds, and nothing downstream changes.
- Mean changes and losses, lines 203-214. $|\Delta s|\le\frac54(pA+T/2)\le\frac54A$;
  $|\Delta w|\le\frac54(\frac32A+\frac58T)<\frac{12}5A$. Loss terms
  $3a_0A+\frac52T+3A^2$ and $\frac52a_0A+\frac{25}{16}A^2$ follow. Radii on
  distinct links are i.i.d. and independent of $V$, so
  $E[a_0A]\le v^2$, $EA^2\le v^3$, $ET\le10(Er^2/24)^3<1/800$. Masking only
  lowers each factor. Sum $\ge(49/25)(37/40)-44/500-3/200=171/100$.
  $\sqrt3/\beta<17/10<171/100$. Correct.

Exact replay: `python3 -I ym4d-m1r51/check_constants.py` printed 14 PASS
lines on this laptop. Each comparison agrees with my hand arithmetic. The
Lean replay was not run here (no Lean on the laptop); the lead reports it.

### B.4 What it excludes, exactly

Common premise of (3) and (10): the entry bound $D$ is put into the
explicit average (7.1), i.e. $A_D(e,f)=\beta\sup_{x,\mu}(\int D^2d\mu)^{1/2}$
with $\mu$ ranging over laws that include $m_{-2\beta x}$. The only law the
proofs use is $m_{-2\beta x}=Q_1^{-x}(-x,\cdot)$. That law is in
$\bar a$ for the family $\mathcal Q_{\rm all}$ (pinned ends). So:

- (1) excludes: any nonnegative $D_\theta$ satisfying (I1) for the five
  tests with $D_{s\theta}\le D_\theta$ ($0\le s\le1$), or any uniform
  entrywise majorant that covers $\theta=0$, used to bound (TN-a) in
  either family. Volume and range are arbitrary.
- (3) excludes: measurable $D(e,f;x,v)\ge0$ such that, for each $e$ and
  each of the five test paths, (2) holds for the law with field kept only
  on some forest (or on a graph whose cycles have length
  $\ge\lceil\sqrt n\rceil$, large $n$), chosen per test and per draw; inserted
  in (7.1) or in $\bar a$ for $\mathcal Q_{\rm all}$.
- (10) excludes: the same, with each staple test keeping the four fields
  of its own plaquette, the direct test one preassigned adjacent
  plaquette, plus trees attached at one vertex and disjoint forests. It
  holds on every even cube $n\ge4$.

It does **not** exclude:

1. Entry bounds valid only at the full field $\theta=\beta(x+v)$, with
   field on short cycles. That is test (8), which is GUIDE only.
2. (TN-free), i.e. the family $\mathcal Q_{\rm free}$, whose outer laws are
   $m_{\beta y}$ and $Q_n^{\rm free}$. The draw $m_{-2\beta x}$ is not
   in that family. (TN-free) suffices for TN-M1r (1), the cylinder decay
   on each spatial torus. A crude repeat with $m_{-\beta x}$ and
   $a_4(r)\le r/4$ gives about $1.72<\sqrt3$, so the bound does not
   transfer without a sharper estimate. This is my estimate, not a proof.
3. Signed or operator-valued forms, and the scalar (BN') with
   cancellations between links.
4. A middle-slice weight in place of the supremum over $y_1$ (open item 2
   of `gap-bntyp-fable.md` §7).
5. Bounds on (TN-b), and other routes to (M-1r).

### B.5 Scope sentences

- Line 40: "the scalar bound 11/50 ... cannot be converted to the
  required matrix bound by choosing another integration-by-parts
  representative." True for a matrix valid at zero field. (TN-a) never
  reads zero field directly, so this needs the monotonicity hypothesis of
  line 52. Mild inflation; line 52 states it correctly.
- Line 134 and summary line 234 ("exclude a uniform TN bound for this
  class"): correct for (TN) as defined in `gap-bntyp-fable.md` §3.5,
  which uses $\mathcal Q_{\rm all}$. They do not say that (TN-free) is not
  covered. A reader could take them to close TN-M1r (1). **Scope
  inflation by omission.**
- Line 228: "These data suggest (TN-a) itself fails at 51/50." GUIDE
  only, and only for $\mathcal Q_{\rm all}$, by the same remark.
- RESULT line 240: accurate as written.

## C. Row 2014, `gap-gbn12-astra62.md` (curvature and six-cycle obstructions)

Context read: Theorem G-BN and the bridge law (`gap-crux-after-bn-fable.md`
§4, lines 47-105); criterion (12) and the remainder $B$, $M_{xy}$,
$\gamma_{xy}$ in `gap-gbn-astra62.md` §5 (lines 475-520).

### C.1 Truth of (1)-(6) and (3)

Verdict: **HOLDS.**

- (1). Along a product geodesic, $(\log\int e^{\varphi_h})''=E\varphi''+\operatorname{Var}\varphi'\ge E\varphi''$
  and $\varphi_h''=-\beta\sum_e|X_e|^2x^h_e\cdot w_e\ge-\beta|X|^2$. Correct.
- (2). Bochner with weight $e^A$ and $\operatorname{Ric}=2g$ on unit $S^3$. Correct.
  Then $\Gamma_2\le T_\beta$ pointwise for every pin pair.
- Flux field. With $j<k$, the face angle is
  $\phi_k(z+\hat j)-\phi_k(z)=\theta$. Periods divisible by 8 give
  $8\theta=6\pi$. Correct.
- (4). I recomputed $(d^*a)_j=\sum_{k\ne j}4\epsilon_z(c_j-c_k)=12\epsilon_zc_j$
  using $\sum c=0$, in both orientations. So $d^*a=12b$, $dd^*a=12a$, and
  both identities in (4) hold. The two faces at each edge in each plane
  carry opposite values, so the unsigned sum is zero.
- (5). All links commute along the geodesic. $S''=-\cos\theta\,|dX|^2=\frac{\sqrt2}{2}\cdot12|X|^2$.
  Correct.
- (6). $\operatorname{Hess}\psi(F_P)=\operatorname{Hess}(\text{angle of }U_P)$ at $w^*$, since only
  $\psi',\psi''$ at $\cos\theta$ enter. Single-link blocks are
  $\operatorname{diag}(0,\cot\theta,\cot\theta)$ for every face, so their
  $a_P$-weighted sum is zero. For two links and $u,u'\in i^\perp$ the block
  is $-\frac1{\sin\theta}(-\cos\theta\,I-\sin\theta\,J)$ up to frame
  rotations: Frobenius square $2/\sin^2\theta$. Axial-transverse and
  axial-axial blocks vanish. With 12 ordered pairs per face,
  $|\operatorname{Hess}f|^2=48|a|^2=4|X|^2$. For invariant frame fields
  on the round $S^3$, $\nabla_XY=\frac12[X,Y]$, and fields on different
  links commute. So the symmetrized second derivatives are the Hessian
  entries. Correct.
- (3): $4+2+2\beta-6\sqrt2\beta$; at $51/50$ below $-66/125$. Correct.

### C.2 Truth of (7)-(12)

Verdict: **HOLDS.**

- (10). Bulk terms are periodic with gradient density $144\sum c_j^2>0$
  per site; the boundary shell is $O(m^2)$ with bounded terms. Correct.
- (11). $S$ moves by $\le8b$; each $\log k$ by $\le2\beta b$. So the
  conditional density on the $b$ links lies in $[e^{-12\beta b},e^{12\beta b}]$
  for every exterior and every pin pair. Correct.
- (8). $Ee^{-H}\le[1-p(1-e^{-1})]^J$ by conditioning on everything outside
  $D_j$. Markov at $pJ/2$ gives $\exp[-p(1/2-e^{-1})J]$. Correct.
- (9). Disjoint link supports make $|\nabla g|^2$, $|\operatorname{Hess}g|^2$
  additive; no face meets two supports, so $\operatorname{Hess}S$ is
  additive. "Every linear combination of those tests" means the tests
  from successful boxes (line 118 says so).
- (12), first line. Finitely many tests share one full-measure set. On
  $H>0$, $K\le\Gamma_2(f_j)/|\nabla f_j|^2<-\delta$. Correct.
- (12), second line. $|\nabla F|^2=4(1-F^2)$; $|\operatorname{Hess}F|^2\le4\cdot3+12\cdot9=120$;
  $|F_Q''|\le(\sum|X_e|)^2\le4\sum|X_e|^2$, so $|\operatorname{Hess}S(X,X)|\le16|X|^2$.
  Thus $K\le2+18\beta+30/(1-F^2)$. Haar angle density $(2/\pi)\sin^2t$ gives
  $E(1-F^2)^{-1}=2$. With the $b=1$ density bound,
  $E[K^+\mathbf1_{H=0}]\le C_\beta\Pr(H=0)$, since $\{H=0\}$ does not read
  the reserved link. Correct.
- Discarding $o(N)$ directions, line 192. If $\dim W(w)=o(N)$, the span
  of $\ge pJ/2\ge cN$ successful gradients meets $W^\perp$ nontrivially.
  Correct, **for the probability statement only**. The mean bound in (12)
  uses the reserved test $F_P$, whose gradient may lie in $W$. So the
  note proves "a violating direction with probability $\to1$", not
  "negative mean", after discarding. The note says only the former.
- Quotient, line 194. $L$ preserves invariant functions, and $\Gamma$,
  $\Gamma_2$ are built from $L$ alone. Stabilizer is the centre a.s.
  Correct.

### C.3 Truth of (13)-(16)

Verdict: **HOLDS.**

- (14). $z_C=\operatorname{Tr}T^6=\|T^3\|_{HS}^2\ge4r^6$, since $2u_j$ are
  orthonormal eigenvectors: $\int T(g,h)2h_j\,dh=2(gr)_j$. Correct.
- $r>8/33$. Bessel: $I_1-I_3=(4/\beta)I_2$, so $r=1/(4/\beta+I_3/I_2)$, and
  the termwise ratio gives $I_3/I_2<\beta/6$. At $\beta=1+t$ the test is
  $91t>1+4t^2$, true at $t=11/1000$. $r$ increases. Correct.
- Count 459, redone by hand.
  Rectangle root: $(2+u)(1+v)w$ summed over permutations gives
  $15+16+20+24+24+27=126$; touching cubes 8, 12, 4 with 12, 15, 16
  hexagons give 340. Total 466.
  Hexagon root, adjacent omissions: own cube 16; corner cubes $6\cdot12$;
  edge cubes $7\cdot15+4\cdot12$; face cubes $2\cdot15+4\cdot16$;
  rectangles: 24 per orientation minus one per omitted corner, minus
  1 or 2 more for the 4 orientations with the omitted edge in plane, i.e.
  $2\cdot22+2\cdot21+2\cdot20=126\ge124$. Total 461 (note: $\ge459$).
  Opposite omissions: $16+72+162+96+132=478$.
  These are my own counts. They match the script's output (461, 466,
  478; 22 types). `python3 -I ym4d-gbn12/check_cycles.py` ran here. The
  22 types confirm the family is all simple six-cycles.
- (15). $(17+1/64)^3<4929<4\cdot459\cdot2.7$. Correct. The minimum-weight
  argument gives $a\,e^{-a}>1/e$, impossible. Correct.
- (16). Activities are invariant under separate gauges of $x$ and of $w$,
  so "one frame" is harmless. $e^{a}\ge ea$ and $t+t^{-1}\ge2$ give
  $h_l\ge em_0\sum_{ij}D_{ij}$, contradicted for large $l$. The box events
  use the density bound (11). Measurability via compact boxes in $a$.
  Correct.

### C.4 What it excludes, exactly

(8)-(12). Fix $\beta>6/(6\sqrt2-2)\approx0.925$ and $0<\delta<(6\sqrt2-2)\beta-6$.
Excluded: on tori with all periods $\ge2s(\beta,\delta)$ and $J$ large,
for every pin pair, any measurable $K_{xy}(w)$ with
$\Gamma_2(f)\ge K_{xy}|\nabla f|^2$ a.e. for **all** smooth invariant $f$,
where $\Gamma_2$ is that of $L=\Delta+\nabla A\cdot\nabla$ with the product
unit-round metric (equivalently on the regular quotient). Such $K$ has
$\bar\nu\{K>-\delta\}\le(1-p)^J$ and mean $\le-\delta+o(1)$. So
CD$(\rho,\infty)$ or CD$(\rho,n)$ with $\rho>-\delta$, and any random-curvature
criterion that needs $\bar\nu K>-\delta$ or $\bar\nu\{K>-\delta\}$ bounded
below, cannot give $\gamma_{xy}$ uniformly. With $o(N)$ directions
discarded, only the probability statement is proved.

It does **not** exclude:

1. The integrated identity $\int\Gamma_2(f)=\int(\mathcal Lf)^2$, i.e. the
   gap itself (the note says this, line 198).
2. A bound for one test only (for example the top invariant
   eigenfunction), or a $K$ that depends on $f$.
3. Another metric on $M$, another generator (heat bath, block dynamics),
   or Bakry-Émery for conditional or coarse-grained laws.
4. Two-scale or decomposition-of-variance criteria (Otto-Reznikoff type),
   which use conditional gaps plus interaction bounds.
5. $\beta\le6/(6\sqrt2-2)$.

(13)-(16). Excluded: verifying (13) (or KP with any added nonnegative
decoration) for the expansion of $L(x,w)$ in connected bond sets with
vertex incompatibility, when each simple six-cycle keeps its own activity
or any absolute majorant. This fails at $x=w=\mathbf1$ on every torus
with periods $\ge8$ and every $\beta\ge1011/1000$, even if the system is
cut down to the six-cycles. By (16) it also fails with $\bar\nu_{xy}$
probability $\to1$ for every $x$ within $\eta(\beta)$ of a flat field,
every $y$, on tori with periods $\ge2s_1$. A pin-uniform KP estimate for
$M_{xy}$ is therefore excluded.

It does **not** exclude:

1. Clique-aware convergence criteria (Fernández-Procacci,
   Bissacot-Fernández-Procacci, Shearer). The incompatibility graph here
   is far from a tree, so these may succeed. Not checked.
2. Grouped or resummed activities: vertex-set polymers, cycles with
   chords, cancellations; and estimates on differentiated activities
   (the note says this, line 198).
3. Other expansions of $\log L$, or bounds on $M_{xy}$ without a cluster
   expansion.
4. $\beta<1011/1000$ (not decided).

### C.5 Scope sentences

- Line 192 and RESULT line 202: accurate. The user brief's phrase
  "negative mean ... even after discarding $o(N)$ directions" is broader
  than the note; the note proves the mean bound only without discarding.
- Line 196 "throughout $\beta\ge1011/1000$": correct for (13)-(15)
  uniformly; (16) holds for each such $\beta$ with constants depending on
  $\beta$, and only for near-flat $x$. Not inflated for a pin-uniform
  criterion.
- No other sentence claims more than the proofs give.

## Summary table

| Obstruction | Truth verdict | Exact scope | What it does not exclude |
|---|---|---|---|
| A. Row 1990, chain $Q$ | HOLDS | For fixed $\beta>0$ and one spatial box: no upper bound $Ce^{-mt}$, $m>0$, on the stationary $F$-autocovariance follows from premises shared by all $Q$ with law $\pi$, $0<q<2p$, analytic symmetric density, positive injective transfer, simple top eigenvalue, gauge and $\Gamma$ symmetry, and $Qu=Pu$ for a finite $S$ (adaptive, any depth, box-dependent). | Lipschitz bound (12) in the starting field; Doeblin bound $q\ge\min p$; infinitely many tests; spatial locality, reflection positivity, time-space rotations; consistency between boxes; full two-slice law or local specification; lower bounds. |
| B(1). Row 2006, zero field | HOLDS | Every $D\ge0$ valid in (I1) at $\theta=0$ for the five tests has $\beta\|D\|>1/2$; hence any monotone ($D_{s\theta}\le D_\theta$) or zero-field-covering entrywise majorant fails (TN-a). | Entry bounds without the monotonicity; the actual average in (7.1). Line 40 needs the line-52 hypothesis. |
| B(2)-(3). Forest class | HOLDS | Entry bounds valid for the law with field only on a forest (or on graphs with cycles $\ge\lceil\sqrt n\rceil$, large $n$), any forest per test and draw, inserted in (7.1) or in $\bar a$ for $\mathcal Q_{\rm all}$: $\|A_D\|>51/100$. | Full-field bounds (test (8), GUIDE only); **(TN-free) with $\mathcal Q_{\rm free}$** (draw $m_{-2\beta x}$ not available); signed or scalar (BN') forms; middle-slice weights; (TN-b). |
| B(10). Complete plaquette | HOLDS WITH CORRECTION (line 201: the bound $|\operatorname{Cov}(Y,B)|\le2T$ needs $\sqrt{\operatorname{Var}Y}<2$, not $|Y|<2$; true) | Same as (3) with each staple keeping its four plaquette fields, direct test one preassigned plaquette, plus single-vertex trees and disjoint forests; every even cube $n\ge4$. | Same as (3). |
| C(8)-(12). Curvature | HOLDS | $\beta>6/(6\sqrt2-2)$; any common measurable $K_{xy}$ with $\Gamma_2(f)\ge K|\nabla f|^2$ for all smooth invariant $f$ (bridge generator, product round metric or regular quotient), every pin pair: $\bar\nu\{K>-\delta\}\le(1-p)^J$ and mean $\le-\delta+o(1)$. With $o(N)$ directions discarded: violation with probability $\to1$ only. | Integrated Bochner; test-specific or eigenfunction-only bounds; other metrics, generators, conditional or two-scale criteria; mean bound after discarding; $\beta\le0.925$. |
| C(13)-(16). KP six-cycles | HOLDS | KP (13) for the vertex-incompatible connected-bond expansion of $L(x,w)$ with separate absolute six-cycle activities fails at $x=w=\mathbf1$ (periods $\ge8$, all $\beta\ge1011/1000$), and with probability $\to1$ for near-flat $x$, all $y$; even on the six-cycle subsystem alone. | Clique-aware criteria (Fernández-Procacci, Shearer); grouped, resummed or differentiated activities; other expansions; $\beta<1011/1000$. |

Scope findings, in one place:

1. B, lines 134 and 234: "exclude a uniform TN bound" is true for (TN)
   with $\mathcal Q_{\rm all}$. The note does not say that (TN-free),
   which suffices for TN-M1r (1), is not covered. Scope inflation by
   omission. Line 228 (GUIDE) has the same limit.
2. B, line 40: needs the monotonicity hypothesis of line 52 to bear on
   (TN-a). Mild.
3. B, line 201: incomplete reason; the inequality holds (see B.3).
4. A, line 575: should add "when $S$ contains the cell indicators". Mild.
5. C: the note is accurate. The brief's paraphrase "negative mean even
   after discarding $o(N)$ directions" claims more than line 192 proves.

Verification done here: all load-bearing steps by hand; exact replays
`python3 -I ym4d-m1r51/check_constants.py` (14 PASS) and
`python3 -I ym4d-gbn12/check_cycles.py` (461/466/478) agree with my hand
arithmetic and hand counts. Lean replays not run here. Same model family
as earlier lane checks; this is not an independent derivation of the
notes' strategy, only of their steps.

RESULT: All three obstructions HOLD as proved (B(10) with one corrected justification at line 201, no change to the bound); scope findings: B's forest and plaquette floors use the outer law $m_{-2\beta x}$, so they exclude (TN)/(7.1) with pinned ends but not (TN-free); B line 40 needs the line-52 monotonicity; A line 575 needs "S contains the cell indicators"; C's mean bound is not proved after discarding $o(N)$ directions (the note does not claim it).
