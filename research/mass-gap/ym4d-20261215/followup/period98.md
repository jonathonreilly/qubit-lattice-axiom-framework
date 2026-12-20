# PR98. Connected open Wilson ends and a growing seam interval

20 December 2026 UTC. Working proof on the supplied ordinary isotropic SU(2) Wilson lattice, extending [MS97c](mixed97c.md). Same-family algebra checks only. No empirical or framework input.

Use MS97c geometry, $s$ even, $s\ge8$, $V=s^3$, $2\le\beta\le V$, $B\ge6$ even, $j=B-1$, $\ell\ge2$. All row integrals use probability Haar. Write $M=e^{-\beta Y/2}$ for both a function and its multiplier. The two arguments below give a connected **upper** with a positive remainder and a bound uniform through $t=o(\beta^{2/3})$ at subextensive cost for $B\gtrsim\beta^{1/3}$. Neither gives the physical heat estimate.

## 1. Project the open corridor

Let $T'_t=M C_t M$ with $C_t$ the vertex-projected product convolution of one-link densities $e^{t\operatorname{Re}q}/a(t)$, $a(t)=\int e^{t\operatorname{Re}q}\,dq$ in quaternion notation. This scalar change cancels from $D_\ell$. Keep $R=T_\beta/\|T_\beta\|$ with the original shifted Wilson weight. Set
$$
 d_m=\langle M,R^m M\rangle,\quad W_m=M R^m M/d_m,\quad \mu_m=W_m1.
$$
$W_m$ is the joint density of the two ends of an open corridor of length $m\ge1$ with full magnetic weights at both ends. Write
$$
 U_j(t)=\langle\mu_j,C_t\mu_j\rangle,\qquad
 Q_j(t)=\operatorname{Tr}[(W_j-|\mu_j\rangle\langle\mu_j|) C_t].
$$
For every $t\ge0$,
$$
 0\le D_\ell(t)\le \frac{\ell}{\ell-1}\log(1+Q_j(t)/U_j(t)),
 \qquad Q_j(t)\ge0,\quad U_j(t)\ge1 .                  \tag{1}
$$
Indeed $W_j$ is positive semidefinite with $\langle1,W_j1\rangle=1$, so the subtracted operator is positive semidefinite by Cauchy. Also $C_t$ is positive semidefinite with constant eigenfunction of eigenvalue one. The trace of $C_t^{1/2} W_j C_t^{1/2}$ equals $U_j+Q_j$, its top eigenvalue is at least $U_j$ by the rank-one comparison, and its normalized power traces give $D_\ell$ by cyclicity.

The covariance keeps the actual period. For a real test $F$, take an orthonormal real eigenbasis of $R$, with eigenvalues $r_i$ decreasing from one, coefficients $b_i=\langle v_i,M\rangle$ and $f_i=\langle v_i,M F\rangle$. Then
$$
 d_j^2\operatorname{Cov}_{W_j}(F(X),F(Y))
 =\sum_{i<k}(r_i r_k)^j |b_i f_k-b_k f_i|^2 .           \tag{2}
$$
This is the two-column Gram determinant, by finite truncation and passage to the limit. It applies separately to real and imaginary parts. In particular every such covariance multiplied by $d_j^2$ decreases by at least the factor $r_1^h$ on advancing $h$ steps, in the sense of an upper bound. The denominator $d_j^2$ must still be paid.

## 2. Sum only connected terms at every order

For $t>0$ put $c_n(t)=I_{n+1}(t)/I_1(t)$, extended continuously to zero, with $I_k$ the modified Bessel function. Take an orthonormal basis $F_{\mathbf n,a}$ in the invariant part of each product of link matrix coefficient spaces with SU(2) highest weights $\mathbf n=(n_e)$, dimensions $n_e+1$ per representation. Then
$$
 Q_j(t)=\sum_{\mathbf n}\prod_e c_{n_e}(t)
  \sum_a \operatorname{Cov}_{W_j}(F_{\mathbf n,a}(X),
                                      \overline{F_{\mathbf n,a}(Y)}).
                                                               \tag{3}
$$
Each contribution is nonnegative. Indeed the class integral uses density $2\sin^2\theta/\pi$ and character $\sin((n+1)\theta)/\sin\theta$. Integration by parts gives the unnormalized coefficient $2(n+1)I_{n+1}(t)/t$. Divide by $a(t)$ and by the dimension for convolution. Orthogonality and vertex averaging give (3). At fixed $s,t$ the series converge absolutely by the factorial Bessel series and the unprojected diagonal bound $\prod_e\sum_n(n+1)^2 c_n(t)$. No truncation in volume or winding enters.

Every nontrivial invariant support has no leaf. The vertex center signs on one sublattice force $|\mathbf n|=\sum_e n_e$ even. At degree four a square with fundamental links has one normalized basis element $\operatorname{Tr}(U_p)$ by bivalent contraction, normalized by integrating one Haar edge. Thus for $0\le t\le u/A$, $0<u\le1$, with an absolute $A$,
$$
 0\le Q_j(t)-4c_1(t)^4\sum_p\operatorname{Cov}_{W_j}(h_p(X),h_p(Y))
 \le (At/u)^6 Q_j(u).                                      \tag{4}
$$
Indeed $I_{n+1}(t)/I_{n+1}(u)\le(t/u)^{n+1}$ from the positive series, and $I_1(u)/I_1(t)\le A u/t$ there. Each nontrivial link costs at most $(At/u)^{n_e}$. Apply this only on the remaining degrees $\ge6$. The same comparison at larger $u$ holds with $A=2I_1(u)/u$ for $t\le u/A$. At fixed geometry $c_1(t)\sim t/4$ and $U_j(0)=1$, so (1) recovers the leading coefficient of MS97c (4) as an upper. In particular even the remainder vanishes when the two open ends become independent. Comparing normalized ratios also costs $U_j(u)/U_j(t)$.

## 3. An interval growing with the bulk coupling

With $K=\lfloor c_0\beta^{1/3}\rfloor$, $c_0$ sufficiently small, $\beta$ sufficiently large and $j>K$, we get
$$
 \boxed{\log(1+Q_j(t)/U_j(t))\le C V\min\{1,t/\beta^{2/3}\}\quad(0\le t\le\beta).}   \tag{5}
$$
First put $w(x)=\min_g\sum_e |1-x_e^g|^2$. For $o$ the identity row,
$$
 e^{-t(w(x)+w(y))/2}\le C_t(x,y)/C_t(o,o)\le1 .              \tag{6}
$$
The gauge integral is an O(4) unit-vector model with bonds $g_v\cdot O_e g_w$ where $O_e q=x_e q y_e^{-1}$. Expand the bond exponentials. At each vertex the even Haar moments are positive multiples of sums over pairings by Gaussian polar decomposition, and odd moments vanish. Every resulting closed contraction is the trace of a product of orthogonal matrices or transposes, bounded above in absolute value by four and equal to four at identity. This proves the upper, with absolute convergence at fixed geometry. For the lower, gauge each row to realize $w$, then use Jensen under the identity bond law. Its O(4) symmetry gives $E[g_v\cdot O_e g_w]=E[g_v\cdot g_w]\operatorname{Tr}(O_e)/4$, with $\operatorname{Tr}(O_e)/4=\operatorname{Re}x_e\operatorname{Re}y_e$ by quaternion multiplication. Use $1-ab\le(1-a)+(1-b)$ for $a,b\le1$. Applying (6) above to the common read and Jensen below to the independent read gives $\log(1+Q_j/U_j)\le t E_{\mu_j} w$.

### Open ends cost $E_{\mu_j}w\le CV/K^2$

We use the path comparison of [CP97c §§1–3](capture97c.md) and [TW97b §§2–5,8–9](improved97b.md). The two inputs that change are the entropy and the fourth moments. Write $S=A/\lambda$ for the unprojected temporal-gauge transfer of CP97c. Its powers agree with $R$ on invariant vectors. In the open path law $M(X_0)\prod_{i<j}S(X_i,X_{i+1})M(X_j)/d_j$ one has
$$
 d_j\ge\langle M,\psi\rangle^2\ge e^{-CV}\|M\|_2^2 .
$$
Indeed [CM97c §2](common97c.md) gives the lower $e^{-CV} z_*^{2V+1}$ and $\|e^{\beta Y/4}M\|^2\le e^{CV}z_*^{2V-2}$, $z_*=(2\pi^2)^{-1}\beta^{-3/2}$. The three residual powers cost $O(\log\beta)\le CV$. These estimates keep the $V-1$ tree integrations and $2V-2$ spatial face integrations of that proof.

For $1\le i\le K$ and a spatial edge $e$ we claim
$$
 E\exp(c\beta|X_{i,e}-X_{0,e}|^2/i)\le C.                      \tag{7}
$$
First charge all edges together. Completing the squares as in CP97c (4) gives
$E\exp(\sqrt\beta\,u\cdot(X_i-X_0))\le e^{CV+i|u|^2/2}$,
using $\|M\|^2/d_j$ only once. Average $u$ as a centered Gaussian of covariance $(2c/i)I$ in $4N$ real dimensions, $N=3V$, to bound the joint exponential by $e^{CV}(1-2c)^{-2N}$ for $0<c<1/2$.

Now restore the time links. The mark in (7) is the exponential of a multiple of the chord action of the $1\times i$ rectangle. Replicate it over each spatial axis as in MS97c (3). In either transverse direction it is a positive multiplier on one slice. In the edge direction it occupies one crossing. The marked crossing is self-adjoint because reflection interchanges the sides of each rectangle and inverts its holonomy up to conjugation. Positivity of that crossing need not hold. For background transfer $D$ and marked crossing $H$, Schatten Hölder yields
$$
 \operatorname{Tr}(HD^{s-1})
 \le(\operatorname{Tr} H^s)^{1/s}(\operatorname{Tr}D^s)^{1-1/s}
$$
since $s$ is even. The bounded kernels are Hilbert–Schmidt. For a tangential multiplier $P$ use $D^{1/2} P D^{1/2}$ instead. All prior translates lie on that same crossing or slice. The open time boundaries are spatially homogeneous, with full endpoint spatial weights, so the argument applies in all three axes. The $V$th root of the joint bound proves (7). In particular $\beta^2 E|X_{i,e}-X_{0,e}|^4\le C i^2$. This use of one open path avoids multiplying a separate $e^{CV}$ loss on each link.

For the prefix of length $K$ take $f=M/\|M\|$, $g=S^{j-K}M/\|S^{j-K}M\|$, $I=\langle f,S^K g\rangle\ge e^{-CV}$. Its density is $f(X_0)g(X_K)\prod_{i<K} S(X_i,X_{i+1})/I$. Denote the marginal densities by $p_0,p_K$ and $D(p)=\int p\log p$. Direct conditional entropy relative to Haar gives
$$
 {\cal H}(X_{1:K}\mid X_0)-EH
 = K\log\lambda+\log I+D(p_0)-E\log f(X_0)-E\log g(X_K)
 \ge K\log\lambda+\log I+\tfrac12[D(p_0)-D(p_K)] .
$$
Here $H$ includes the half spatial weights in the prefix and the inequality is divergence from $f^2,g^2$. The open moment $E e^{\beta Y(X_0)/4}\le\|e^{\beta Y/4}M\|\|M\|/d_j\le e^{CV}$ gives $\beta E Y(X_0)\le CV$. Comparing $p_0$ to normalized $e^{-\beta Y/2}$ yields $D(p_0)\ge-(2V-2)\log z_*-CV$. Since both arms at $K$ have length at least one, Cauchy gives $p_K(x)\le\|M\|^2 R^2(x,x)/d_j\le e^{CV}z_*^{-(2V+1)}$ by CP97c §1. This proves the entropy lower $K\log\lambda-CV$.

Thus CP97c §3 applies with (7) in place of its (5). In detail the sum of fourth moments of the scaled principal logarithms over the prefix is $O(VK^3)$, unchanged by a common gauge chosen from $X_0$. The quadratic approximation and conditional entropy argument there give for the mean path action $H_*$
$$
 H_*\le CV+C K^2 E w(X_0),\qquad
 K^2 E w(X_0)\le CV+C\sqrt{(K^3/\beta)V H_*}+C(K^3/\beta)H_* .
$$
The second inequality uses TW97b (9.1) at a middle row and the temporal chord sum back to the start. Its size hypothesis holds since $V\ge\beta$. Absorb for small $c_0$ to obtain the $t/\beta^{2/3}$ bound, valid even for $t>\beta$. No restriction of the spatial law was imposed.

### Pay at most a constant per site up to $\beta$

Let $b=1+t\le1+\beta$. The density $\rho=C_t\mu_j$ is obtained by independent link noise from $\mu_j$, since the latter is gauge invariant and the convolution is central. The noise has mean chord action at most $C/b$ by the Haar angle integral (for $t\ge1$, scale the angle by $\sqrt t$ in numerator and denominator). A plaquette chord changes by at most the sum of the four link chords. The open moment above therefore gives $E_\rho Y\le CV/b$. Using $C_t^2\le C_t$, Cauchy and Jensen gives
$$
 U_j(t)\ge\|\rho\|^2\ge
 \frac{(E_\rho e^{-bY})^2}{\int e^{-2bY}}\ge e^{-CV} b^{3(V-1)} .
$$
Here the $2V-2$ independent spatial faces each give at most $Cb^{-3/2}$ in the denominator. Conversely $C_t(x,y)\le e^{CV} b^{3(2V+1)/2}$, because each of the $N$ factors is at most $Cb^{3/2}$ and a spanning tree of $V-1$ normalized factors integrates to one from the leaves. The ratio loses $b^{9/2}\le e^{CV}$, since $\beta\le V$. This proves the second branch of (5) **and** the same bound on $\log(C_t(o,o)/U_j(t))$. It avoids a growing logarithmic loss in the interval $\beta^{2/3}\le t\le\beta$.

## 4. The full seam and its boundary cost

At $t=\beta$ the upper in (1) before its factor $\ell/(\ell-1)$ is **exactly**
$$
 \log(1+Q_j(\beta)/U_j(\beta))=G_B+\log(d_j/d_{j+B}),\qquad
 G_B=\log\operatorname{Tr} R^B .                               \tag{8}
$$
Indeed $M C_\beta M$ is a scalar multiple of $R$. The scalar cancels. The extra log need not be small. A positive comparison with a longer open path controls this cost without assuming any spectral gap. For $p\ge0$ integral replace $\mu_j$ in (1) by
$$
 \xi_{j,p}=\frac{M R^{j+p}M}{\sqrt{d_j d_{j+2p}}}
      =\sqrt{\alpha}\,\mu_{j+p},\qquad
 \alpha=\frac{d_{j+p}^2}{d_j d_{j+2p}}\le1 .
$$
Here the rightmost $M$ is a vector. Write $U_{j,p},Q_{j,p}$ for the replacements. The proof of (1) now pairs $R^{j/2}(M F)$ with $R^{j/2+p}M$ in Cauchy for each test $F$, so $W_j-|\xi_{j,p}\rangle\langle\xi_{j,p}|\ge0$ and $U_{j,p}\ge\alpha$. Formula (3) still holds with each covariance replaced by $E_{W_j}F(X)\bar F(Y)-|\langle\xi_{j,p},F\rangle|^2$. In (2) replace $d_j^2$ by $d_j d_{j+2p}$ and the two $b_i,b_k$ by $r_i^p b_i,r_k^p b_k$. In particular, even the constant now contributes $1-\alpha$. At full strength
$$
 0\le\log(1+Q_{j,p}(\beta)/U_{j,p}(\beta))-G_B
   =\log(d_{j+2p}/d_{j+2p+B})\le CV B/(j+2p).                \tag{9}
$$
Use convexity of $\log d_m$ by the positive spectrum and $\log(d_0/d_m)\le CV$ from §3. This explains both the advantage and the price of lengthening. For example $p=\lceil VB\rceil$ pays a bounded additive log in (9) but $-\log\alpha$ may cost order $V$ if estimated separately. One cannot apply the degree-six statement (4) unchanged to this comparison.

For exact open draws let $k=C_t/C_t(o,o)$. The common read $k(X,Y)$ on $W_j$ estimates $(U_j+Q_j)/C_t(o,o)$. The independent read uses one end each of two independent $W_{j+p}$ draws to estimate $U_{j,p}/(\alpha C_t(o,o))$. Copying a pair at $p=0$ erases the difference. With $p=0$, each read lies in $[0,1]$ and has mean at least $e^{-CV\min(1,t/K^2)}$ for $0\le t\le\beta$ by §3. Independent batches of $\lceil 2 e^{CV\min(1,t/K^2)}/(\epsilon^2\eta)\rceil$ trials per read suffice for joint relative error $\epsilon$ with failure probability at most $\eta$ by variance bounded by the mean. This is absolute accuracy $O(\epsilon)$ in the log comparison at $\epsilon<1/2$. For a small defect the relative cost can be much greater. For $p>0$ one must also evaluate $\alpha$, for example as $(E_{\mu_j} h)^2/E_{W_j}h(X)h(Y)$ with $h=R^p M/M$ by direct integration. No efficient conditional sampler or evaluation of these integrals follows. The repeated spatial marks in (7) are on the same field. They are not independent draws.

**Decision.** Keep the nonnegative open-end expansion (3) for the signed remainder. Retire bounding the whole path by (6) alone. At $aB\sim C_*\log L$, $L=as\to\infty$, even the full-strength allowance $CV$ in (5) permits the nonzero massless Bose contribution $\gtrsim(L/(aB))^3$ of [GA30](activation30.md). For $n\asymp L^3$ independent two-state systems with common energy $m>3/C_*$ the log heat $n\log(1+e^{-maB})$ tends to zero. An extra bit of energy $L^{-2}$ adds at most $\log2$ yet defeats a uniform physical gap. Next bound $\log(1+Q_{j,p}(\beta)/U_{j,p}(\beta))\le L^{\delta+o(1)}$ for some $\delta<1$ with $p=\lceil VB\rceil$, handling the boundary normalization jointly. By (9) this is equivalent at this precision to the GA30 allowance. The control of typical spin contributions is missing. Matching and vacuum simplicity remain separate.

[Exact checks](period98.py) enumerate corridors against the spectral determinant (2), reject dropping one $d_j$, copying endpoints and deleting the boundary term from (8), and test the even crossing identity against an odd crossing. The finite matrices test algebra only.

## 5. Source and search record

Reused [Alpöge reading](reading-alpoge.md), [GA30](activation30.md) and [CM97c §6](common97c.md), with the following direct reads.

* Levent Alpöge's [own November account with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 (including n. 4), 4 items 8–10, 12, 14–16, sketches an iterated unitary theta lift of length of order $\sqrt X$, the multiplicity earned, competing norm and divisibility costs, a seesaw yielding a common Bessel period independent of Hecke characters, and extra averaging with approximate orthogonality. He flags the compression of the account. The Wilson analogue tested here is one common positive form (2) with all representation contributions on it before summing. Its period is Euclidean time. The automorphic period and the Bessel functions in (3) are different objects.
* The separate December Alpöge–Anonymous–Claude release uses [Sutherland's distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening, ERH row and whole-build replay. I read selected Lean in the [unofficial mirror at e4d4ff2f](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M29208 lines 18–39, 50–58 define the nonnegative shares and two scale comparisons. M56340 lines 266–284, 291–328 regroup the common prime sum and multiply a pointwise inequality by the nonnegative share, then lines 343–350 use its upper bound for losses. M62381 lines 21–49 and 68–93 reserve the slack $1/2-\delta$, round $\sqrt x$ upward and check both range ends. M98999 lines 46–109 split the omitted tail, extend the positive partial sum and bound the shifted second scale separately. M13249 lines 24–37 join these inputs. M96684 lines 251–256, 262–286 use a single witness and sum nonnegatively weighted local errors. These steps motivated keeping a common measure and charging $U_j(u)/U_j(t)$ in (4). No archive comparison, Lean replay, arithmetic hypothesis or transfer of a divisibility bound.
* Compared Jean-Michel Drouffe and Jean-Bernard Zuber, [§3.1.3, Table 4 and (3.28)–(3.29)](https://www.lpthe.jussieu.fr/~zuber/MesPapiers/dz_PR83.pdf#page=32), for the SU(2) character expansion. Searched main and open PRs for “ym4d”, “Wilson seam”, “transfer heat”, and the literature for Wilson heat, replica cuts, O(N) loops and SU(2) character coefficients. Compared [PE63](period63.md) and the slow-sector handoff at f0cbe4049. No priority claim.
