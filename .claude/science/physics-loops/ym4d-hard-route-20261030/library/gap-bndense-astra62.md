# Repo search

Row 2002, Codex research at `90723a64c`. The target-specific prior note is absent at this commit. The lead's November 8 search found a free Gaussian input in PR 10141, `research/ym4d/library/tp1.md` lines 71–88. I checked it, the one-step **lower** correlation bound in the soft route on PRs 10114 and 10133 (`MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 145–166), and the cube-coupling hypothesis on main (`research/mass-gap/library/gap-ds-gauge.md`, lines 83–99). Row 1996's closest Poincaré hit uses the vacuum law on main (`gap-skeleton-max.md`, line 143). A fresh search for the response labels outside the lane on main and PRs 10114, 10133, 10134, 10141 and 10144 found no match. The registry search found no other owner. [Lead search](prior/repo-search-2026-11-08.md) · [Literature search](gap-bn-lit-luna.md) · [Registry](open-registry.md)

**CITED.** Rows 1992 and 1993 supply the implication to infinite-time decay. Rows 1994 and 1999, checked in 1998 and 2000, supply the free-endpoint and forest representations and the induced-matching bound. Row 2001 tested the heat-bath route numerically. None of its numbers enters this proof. The closer twist results are rows 839 and 849. Row 1196, line 141, identifies the missing control of the cancellation in the flat spin twist curvature. The computation below concerns that periodic spin integral. The nearest Lean files here treat ring recoupling and the rational constants of the earlier source bounds. [Row 1992](gap-ec-fable.md) · [Check 1993](gap-ec-fable-check-astra62.md) · [Row 1994](gap-bn-astra62.md) · [Row 1999](gap-bnfull-astra62.md) · [Row 2001](gap-boxgap-guide-astra62.md) · [Row 1196](gap-solve-abc-check-astra.md) · [Haar file](../lean/haar/Haar.lean) · [Earlier constants](../ym4d-bnfull/BNFull.lean)

**CITED.** At `31a47c543775`, Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the single-bond convolution (outline 2197–2226), transfer trace (2315–2335) and exact conditional slice density (2475–2498, GL14). Their plateau discussion says the estimate gives “no spectral gap above the invariant subspace” (3717–3720). CA-I 47616–47634 uses Tadeusz Balaban's operator estimates at the trivial background for a constrained quadratic form. I checked these ranges through the chunk and obligation indexes. The neutral-source bound below is a question from row 1992. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

## Target and result

Use $\beta=51/50$, the unit round link metric and $|z|^2=\sum_e|z_e|^2$. The action is $S(w)=\sum_p\operatorname{Re}w_p$, with one term per unoriented plaquette. The target under $m_\theta\propto\exp(\sum_e\theta_e\cdot w_e+\beta S(w))$ is $|\operatorname{Cov}(g,\sum_e z_e\cdot w_e)|^2\le L|z|^2 E|\nabla g|^2$. It requires one $4\beta^2 L<1$ and one $n_0$ for every three-torus with even periods at least $n_0$, every field with $|\theta_e|\le2\beta$, every real quaternion array $z$, and every smooth real $g$. Distances between links below are graph distances between their tails.

The main obstruction is (4a). Change a full-strength field only at distance at least $3n/8$ from a unit source. The change can have arbitrarily small fixed total norm. The exact neutral source of the orbit representation then changes by an amount bounded below independently of $n$, even after subtraction of the best scalar constant. Equation (8) gives a positive result in the integrated law for high-frequency sources in pattern a and the uniform field. The all-source bound stays open.

## The neutral source on a dense support

**PROVED.** Put $u_z(w)=\sum_e z_e\cdot w_e$ and $q_e(s,a)=s_xa_es_y^{-1}$ for $e=(x,y)$. Use unit quaternions, one positive orientation per link, and normalized Haar measure $ds$ at the vertices. Define

\[
 K_\theta(a)=\int e^{u_\theta(q(s,a))}\,ds,\qquad
 N_{\theta,z}(a)=D_\theta\log K_\theta(a)[z].
\]

These are gauge invariant in $a$. Write $\mu_{a,\theta}$ for the normalized integrand and $\bar m_\theta$ for the measure $K_\theta m_0/E_0K_\theta$ on the original link space. Its integral on invariant tests is the orbit marginal. Since $m_0$ is gauge invariant, Haar averaging the field weight gives, for every smooth invariant $h$,

\[
 \operatorname{Cov}_{m_\theta}(h,u_z)
   =\operatorname{Cov}_{\bar m_\theta}(h,N_{\theta,z}),\qquad
 D_\theta N_{\theta,z}(a)[z']
   =\operatorname{Cov}_{\mu_{a,\theta}}(u_z,u_{z'}).                 \tag{1}
\]

For the first equality average $1,h,u_z,hu_z$ with the field weight. For the second, differentiate the finite positive integral and its denominator. Smoothness and differentiation follow by compactness. Also $E_{m_\theta}|\nabla h|^2=E_{\bar m_\theta}|\nabla h|^2$, since fixed gauges act by isometries. On a forest $K_\theta$ is constant. Row 1999 (10)–(12) then gives the constant and the chord loops in $N_{\theta,z}$. Here (1) keeps the varying orbit weight.

**CITED starting point.** A uniform field $t\,1$ at $a=1$ gives the periodic nearest-neighbour $O(4)$ spin model at coupling $t$. The seam twist and the spin transfer are in row 839, Proposition TB2, with the corrected bound in row 849, §§4 and 6. That bound controls the weight of odd charge. Row 1908, §3, proves the periodic infrared bound by reflection and gives a hand bound on its integral. The issue here is the size of the full angular charge and its effect on the *link* covariance in (1). [Row 839](gap-compress-opus.md) · [Check 849](gap-compress-check-astra.md) · [Row 1908](gap-cafail-link-astra62.md)

## A current on two distant planes

**PROVED by hand.** Take an even cube of side $n$, the uniform field $\theta=t\,1$, $t=2\beta$, and the flat background $a=1$. Fix a unit imaginary quaternion $i$. Write $J_e=i\cdot q_e$ and let $S_r$ contain the positive direction-1 links with tail in plane $x_1=r$. Write $C(e,f)=\operatorname{Cov}_{\mu_{1,\theta}}(J_e,J_f)$. For all sufficiently large even $n$ there is a number $D_n$ such that

\[
  c_t n\le D_n\le t n,\qquad
  \sum_{f\in S_r}C(e,f)=-\frac{D_n}{t^2n^2}
  \quad(e\in S_0,\ 1\le r<n).                                   \tag{2}
\]

Here $c_t>0$ depends only on $t$. All currents in (2) are linear functions of links. Each sum has a sign.

**The spin estimates.** Put $V=n^3$, $M_r=n^{-2}\sum_{x_1=r}s_x$ and $\bar s=n^{-1}\sum_r M_r$. In row 1908's notation $I_3=2G_3$, where $G_3$ is the integral of $[2\sum_d(1-\cos k_d)]^{-1}$ in normalized momentum measure. Its §3 proves $4G_3<6/5$ by hand. At $t=2\beta$ this gives $b=1-4G_3/t>0$. The same section proves $\liminf E|\bar s|^2\ge b$ and the component Fourier bound $V/(t\lambda_k)$ for each nonconstant mode, with $\lambda_k=2\sum_d(1-\cos k_d)$. The spins here are unit spins, and the action counts each bond once, as in that proof.

Set $X_r=M_r^0+\mathrm i M_r^i$, using the two components in the quaternion plane spanned by $1,i$. Then $|X_r|\le1$. Global rotation invariance and Jensen give $S=E|X_0|^2=E|M_0|^2/2\ge E|\bar s|^2/2$. Thus $S\ge\eta=b/4$ once $n$ is large enough. Also

\[
 B=E|X_0-X_{n/2}|^2
 \le \frac{16}{t V}\sum_{k=1}^{n-1}\frac{1}{4\sin^2(\pi k/n)}
 \le \frac{4}{t n}.                                                \tag{3}
\]

Indeed the plane average selects transverse momentum zero. Translation invariance kills distinct Fourier modes in the squared difference. Each of the four spin components has the preceding Fourier bound and $|1-(-1)^k|^2\le4$. For the last inequality use $\sin(\pi k/n)\ge2\min(k,n-k)/n$ by concavity. The sum of $1/j^2$ over $j\ge1$ is at most $1+\int_1^\infty u^{-2}\,du=2$.

**The transfer calculation.** Rotate the field on one plane of crossing bonds from $t\,1$ to $t\exp(i\phi)$. Write $Z(\phi)$ for the spin integral, and $F(\phi)=\log Z(\phi)$. On the complex $L^2$ space of a plane use the transfer kernel $T(s,s')=A(s)\prod_x\exp(t s_x\cdot s'_x)A(s')$, where $A(s)=\exp[(t/2)\sum_{xy\ {\rm in\ plane}}s_x\cdot s_y]$. This is a bounded Hilbert–Schmidt kernel at each finite $n$. It is positive since the exponential dot kernel is a sum of tensor Gram kernels with positive coefficients. Taking products and multiplying by the two half weights preserves positivity. Integration round the circle gives $Z(0)=\operatorname{Tr}T^n$. The global left rotation $s\mapsto\exp(i\phi)s$ acts on a plane by a unitary $U_\phi$ which commutes with $T$. A seam twist inserts this unitary in the trace, up to the orientation of $\phi$. Complex conjugation pairs opposite angular charges, so either orientation gives

\[
 Z(\phi)/Z(0)=\sum_{m\in\mathbb Z}p_m e^{\mathrm i m\phi},\qquad
 p_m=\operatorname{Tr}(P_m\rho),\qquad \rho=T^n/Z(0),
\]

where $P_m$ is the $m$-th circle Fourier projection. These projections resolve the identity by Fourier expansion under the circle action. The weights are nonnegative, sum to one, and $p_m=p_{-m}$. Smoothness of the finite integral implies $D_n=\sum_m m^2p_m<\infty$. In fact apply Fatou to $(1-\cos(m\phi))/\phi^2$, then use its bound $m^2/2$ for dominated convergence. This also gives $-F''(0)=D_n$.

Diagonalize $\rho$ separately on each charge space, including its kernel. Write $r_j$ for an eigenvalue in this basis and $m_j$ for its charge. Let $X$ multiply by the plane observable $X_0$. Left multiplication of a spin by $\exp(i\phi)$ multiplies its first complex coordinate by $e^{\mathrm i\phi}$. Thus in the pullback convention $X_{ij}=0$ unless $m_i=m_j+1$. The operator $X$ is normal. Its squared row norm and squared column norm at each index agree, and both are at most one. Consequently

\[
 S=\sum_{ij}(m_i-m_j)r_j|X_{ij}|^2
  =\sum_{ij} m_i(r_j-r_i)|X_{ij}|^2 .
\]

Factor $r_j-r_i=(\sqrt{r_j}-\sqrt{r_i})(\sqrt{r_j}+\sqrt{r_i})$ and use Cauchy–Schwarz. The first squared factor, summed with $|X_{ij}|^2$, equals $B$. To see this, expand the square. The diagonal terms give $2S$, and the cross term is twice $\operatorname{Tr}(\rho^{1/2} X^*\rho^{1/2}X)$. The two factors $T^{n/2}$ place the two plane insertions at distance $n/2$. For the second factor use

\[
 \sum_{ij}m_i^2(\sqrt{r_j}+\sqrt{r_i})^2|X_{ij}|^2
 \le 2\sum_j (m_j+1)^2r_j+2\sum_i m_i^2r_i=4D_n+2 .
\]

Finite charge variance justifies the sums, and symmetry gives mean charge zero. Thus $S^2\le B(4D_n+2)$. By (3), $D_n\ge t n\eta^2/16-1/2$. In particular take $c_t=t\eta^2/32$ for all sufficiently large even $n$. This step uses both the order in a plane and the small mean-square difference between two planes.

**From charge to links.** Two twists $\phi,\psi$ on distinct planes have log integral $F(\phi+\psi)$. Independent left rotations on whole planes move a twist to the next cut and preserve every in-plane dot product. Equivalently commute the rotations through $T$ in the trace. The mixed derivative at zero has no second derivative of the action, since the cuts are disjoint. It is exactly $t^2\sum_{e\in S_0,f\in S_r}C(e,f)$. It equals $-D_n$. Translations parallel to the planes give the second part of (2). Finally distribute the twist as $\phi/n$ on all $n$ planes and differentiate twice. This gives

\[
 D_n=\frac{t}{n^2}E\sum_{e\parallel1}\operatorname{Re}q_e
      -\frac{t^2}{n^2}\operatorname{Var}\sum_{e\parallel1}J_e\le tn .
\]

The bound in (2) concerns the second derivative **at zero twist**. Its proof does not extrapolate a quadratic approximation to a fixed angle.

## Which local estimates fail

**PROVED, at the exact uniform field.** Restrict to $8\mid n$. Put $I=\{0,\ldots,n/8-1\}$ and $H=I+n/2$. On all direction-1 bonds with tail plane in $I$, put the source $i/(n\sqrt{|I|})$, and set it to zero elsewhere. Call it $z_I$, and define $z_H$ in the same way. Each has norm one. The distance between their tail sets is at least $3n/8$. Summing (2) gives

\[
 \operatorname{Cov}_{\mu_{1,t\,1}}(u_{z_I},u_{z_H})
    =-\frac{D_n}{8t^2 n}\le-\frac{c_t}{8t^2}.                    \tag{4}
\]

Thus there is no function $v(r)\to0$ which bounds the absolute conditional covariance by $v(r)|z||z'|$ for all such separated link sources on every orbit. This excludes an approximation of the conditional covariance matrix in $\ell^2$ operator norm by matrices of range $r$ with a volume-independent error tending to zero. Test the error against $z_I,z_H$ and take $3n/8>r$. It also excludes a common summable tail on individual matrix entries. For each $e\in S_0$, summing the absolute values in (2) over $n/4\le r\le3n/4$ costs at least $c_t/(2t^2)$ when $4\mid n$. On the opposite plane at least one link $f$ has $|C(e,f)|\ge c_t/(t^2 n^3)$. Boundedness of the covariance matrix in operator norm alone makes no such assertion.

The same failure holds if the local bound is required on almost every orbit with a common deterministic $v$. At each finite $n$ the conditional covariances vary continuously with $a$, since the integrands are continuous on a compact product and the denominator is positive. A strict violation persists on an open set. Its orbit weight is positive because $m_0$ has a strictly positive density and $K_\theta>0$. No lower bound uniform in $n$ on that weight is used. Row 1999 (14) used vertex derivatives of a long spin test. Equation (4) has two unit *linear link* sources and an equal-time covariance, with no derivative of a test.

**PROVED, finite changes of the field.** Fix any $\epsilon>0$. There is $h_{t,\epsilon}>0$ such that on all sufficiently large cubes with $8\mid n$, one can change the uniform field $\theta$ to a full-strength field $\theta'$ only on $H$, with $\|\theta'-\theta\|_2\le\epsilon$, and obtain

\[
 \inf_{u\in\mathbb R}\ \sup_a
 |N_{\theta',z_I}(a)-N_{\theta,z_I}(a)-u|\ \ge h_{t,\epsilon}.   \tag{4a}
\]

The largest change on any one link tends to zero as $n^{-3/2}$. In particular no modulus tending to zero with the distance from the changed field to the source can bound (4a) uniformly on the orbits, even with an arbitrary constant subtracted for each pair of fields. This version asks for no derivative bound on the proposed approximation.

To control a finite twist, put $f(\phi)=Z(\phi)/Z(0)$. Spread $\phi/n$ over all direction-1 links. The finite integral is entire in $\phi$ and agrees with the single-seam expression on the real line, hence also off it. At $\phi=\mathrm i h$ the sine term in the exponent is imaginary. Taking absolute values of the integrand gives

\[
 E_p\cosh(hm)\le \exp\{t n^3(\cosh(h/n)-1)\}.
\]

Here $p$ is the charge law in the transfer calculation. Its Fourier series can be evaluated at $\mathrm i h$ since shifting the coefficient integral to either edge of any wider strip bounds its coefficients exponentially. At $h=n^{-1/2}$ the right side is at most $e^t$ by $\cosh x-1\le x^2$ for $|x|\le1$ (sum the series using $(2j)!\ge2^j$). Thus $E_p m^4\le24e^t n^2$. Choose $a_0>0$ with $a_0^2\le c_t/(8e^t)$ and $\sqrt8\,t a_0\le\epsilon$. At $\phi=a_0/\sqrt n$, symmetry of the charge law and $\sin u\ge u-u^3/6$ for $u\ge0$ give

\[
 -f'(\phi)\ge\phi D_n-\phi^3 E_p m^4/6
       \ge c_t a_0\sqrt n/2.
\]

The sine bound follows by integrating $1-\cos u\le u^2/2$. The real partition ratio satisfies $0<f\le1$ from its positive integral and its Fourier weights. Hence $-F'(\phi)\ge c_t a_0\sqrt n/2$.

Let $k=n/8$. On the $k$ cuts of $H$ set $\theta'_e=t\exp(i\phi/k)$, leaving all other fields real. The chord of an angle is at most its arc, so the per-link change is at most $8t a_0/n^{3/2}$ and the total norm is at most $\sqrt8\,t a_0$. The connection $\theta'/t$ is flat. On each plaquette the direction-1 phases cancel, since they depend only on $x_1$. Thus each endpoint field of this comparison also comes from two identical flat neighbours in row 1992. Adding a test angle $\psi/k$ on the cuts of $I$ gives the flat-orbit log integral $F(\phi+\psi)$. Differentiating at $\psi=0$ gives

\[
 N_{\theta',z_I}(1)=\frac{\sqrt{k}}{tn}F'(\phi)
              \le-\frac{c_t a_0}{2t\sqrt8}.
\]

For the original uniform real field $N_{\theta,z_I}(a)=0$ for **every** $a$. A common left rotation of the vertex spins conjugates all links, preserves the real field, and averages each imaginary component to zero. For the new field integrate $K_{\theta'}(a)N_{\theta',z_I}(a)$ in *product Haar* $da$. At fixed $s$, changing $a_e$ to $q_e$ preserves this product. The field weight then factorizes, and its imaginary mean on $I$ is zero. The integral is zero. Since $K_{\theta'}>0$, some $a$ has $N_{\theta',z_I}(a)\ge0$. The two values prove (4a) with $h_{t,\epsilon}=c_t a_0/(4t\sqrt8)$. Product Haar served only to locate the second background. Both the supremum and the essential supremum in the Wilson orbit marginal have the same bound by continuity and full support.

**PROVED, for the value of the neutral source modulo constants.** Let $a^+$ be the identity and $a^-$ the identity with a minus sign on one whole direction-1 seam. Both are flat. Give every direction-1 link the same field $t\exp(i\alpha/n)$, and give the other links $t\,1$. Denote this field by $\theta^\alpha$. Every link has full admitted strength. Multiplying a background link by the central minus sign changes the sign of its field in the orbit integral. Moving the twists to one seam therefore gives

\[
 K_{\theta^\alpha}(a^+)=Z(\alpha),\qquad
 K_{\theta^\alpha}(a^-)=Z(\alpha+\pi).
\]

Use the corrected Proposition TB2 of rows 839 and 849 at $t>4G_3$. It gives $\liminf(1-Z(\pi)/Z(0))\ge b^2/32$. Thus for $d=b^2/64$ and all sufficiently large even $n$, $F(0)-F(\pi)\ge d$ by $-\log x\ge1-x$. The function $F(\alpha)-F(\alpha+\pi)$ takes opposite values at $0$ and $\pi$. By the mean value theorem, at some $0<\alpha_n<\pi$ its derivative is at most $-2d/\pi$. The array $\partial_\alpha\theta^\alpha$ has norm $t\sqrt n$. For its unit direction $z$ at $\alpha_n$, (1) gives

\[
 |N_{\theta^{\alpha_n},z}(a^+)-N_{\theta^{\alpha_n},z}(a^-)|
      \ge \frac{2d}{\pi t\sqrt n}.                                \tag{5}
\]

There is also a single-link version with lower bound $2d/(\pi t n^2)$. Indeed $z$ has one common unit direction divided by $n^{3/2}$ at each of the $n^3$ direction-1 links. At least one of those single-link differences has the stated size.

Every restriction of $a^+$ and $a^-$ to a graph with no cycle of odd direction-1 winding is gauge equivalent. To see this, multiply the seam signs along paths from a root to each vertex in the graph. Even seam parity on cycles makes the resulting vertex signs path independent. Their endpoint products are precisely the edge signs. Hence any function of the collection of these *restricted gauge orbits* takes the same value at $a^+$ and $a^-$. This includes arbitrary functions of all contractible Wilson loops. It includes local invariant terms on patches of radius below $n/4$. It allows an arbitrary additive constant depending on the field and the source. By (5) the uniform error of any such approximation is at least $d/(\pi t\sqrt n)$ for a unit source and at least $d/(\pi t n^2)$ in the single-link test. This rules out a volume-uniform exponentially small remainder at radii proportional to $n$. The field differs from the uniform real field by at most $t\pi/n$ per link. The path example following row 1999 (12) gave an exponentially small winding signal. Here the lower bound is algebraic at full strength.

## A bound under the full Wilson law

**PROVED by hand.** Set $\beta=51/50$, $t=2\beta$. One may take $L_*=(126/127)/t^2$ for all the fields and source classes below, on every rectangular torus with even periods at least four. The test $g$ is any smooth real function. Here $v_x$ is any deterministic imaginary quaternion at each vertex, $\|v\|^2=\sum_x|v_x|^2$, and the source is

\[
 z_e=v_x\theta_e-\theta_e v_y,\qquad e=(x,y).
\]

* For any full-strength field $\theta_e=t H_e$ with $|H_e|=1$, require $\sum_e|v_x H_e-H_ev_y|^2\ge9\|v\|^2$. In the uniform real field this includes the whole spectral subspace of the graph Laplacian with eigenvalues at least 9.
* In pattern a, $\theta=t\,1$ in directions 1 and 2 and vanishes in direction 3. Require $\sum_{e\parallel 1,2}|v_x-v_y|^2\ge(127/16)\|v\|^2$. This includes the upper band of the two-dimensional Laplacian, with arbitrary dependence on the third coordinate. In particular $v_x=(-1)^{x_1+x_2}b_{x_3}$ has quotient 8 for any nonzero array of imaginary quaternions $b$. Both field and source may be carried to another frame by a periodic vertex gauge.

**Ward identity.** Under $w_e\mapsto e^{s v_x}w_e e^{-s v_y}$, the speed is $Y_e=v_xw_e-w_ev_y$. Haar measure and the Wilson action are fixed. The derivative of $u_\theta$ is $-u_z$ since multiplication by an imaginary quaternion is skew for the Euclidean scalar product. Differentiating the integral of $g$ times the density gives $Eu_z=0$ and

\[
 \operatorname{Cov}(g,u_z)=E\langle\nabla g,Y\rangle,\qquad
 E|Y|^2=6\|v\|^2-2\sum_{e=(x,y)}v_x\cdot (E\operatorname{Ad}_{w_e})v_y.    \tag{6}
\]

Here $\operatorname{Ad}_w v=wvw^{-1}$ and all expectations in (6) use the full $m_\theta$. Squaring the speed on each link proves the second identity.

**One-link adjoint mean.** Write $a_m(r)$ for the mean first coordinate on $S^{m-1}$ tilted by $\exp(r s_0)$. Row 1994 proves $a_m=r/(m+r a_{m+2})$ by integration by parts and $a'_m=\operatorname{Var}(s_0)>0$. The four plaquettes meeting $e$ are linear in $w_e$, also when it occurs inversely because quaternion conjugation is real linear. Given the other links the tilt is $B=\theta_e+\beta\sum_{i=1}^4 p_i$, where each $p_i$ is the product along a three-link staple and $r=|B|\le6\beta$. For $B=r\,1$, conjugation invariance makes the conditional adjoint mean scalar. For $w=s_0+\mathbf s$, conjugation on an imaginary vector has matrix $(2s_0^2-1)I+2\mathbf s\mathbf s^T+2s_0[\mathbf s]_\times$, of trace $4s_0^2-1$. The spherical density of $s_0$ is proportional to $(1-s_0^2)^{1/2}e^{r s_0}$. Integrating the derivative of $(1-s_0^2)^{3/2}e^{r s_0}$ gives $r E(1-s_0^2)=3a_4(r)$. Thus the scalar is $1-4a_4(r)/r=a_4(r)a_6(r)$. For general $B\ne0$, left multiplication by $B/r$ rotates the real tilt into $B$. The adjoint mean acquires an orthogonal left factor. At $r=0$ it vanishes by Haar invariance.

We claim that under the full law, for every admitted field,

\[
 \|E\operatorname{Ad}_{w_e}\|_{\rm op}\le q=15/32 .               \tag{7}
\]

Put $y=r^2$ and $b_m=r a_m(r)$. Since $51^2=2601<2625$, we have $\beta^2<21/20$, and hence $y\le36\beta^2<40$ and $r<20/3$. For $r>0$ the variance inequality gives $a_4(r)^2+3a_4(r)/r\le1$. At $a_4=4/5$ the left side would exceed $16/25+9/25=1$. Thus the norm of the conditional mean of *any* link is at most $A=4/5$. Also $b_m=y/(m+b_{m+2})$, with all $b_m\ge0$. In particular $b_{10}\le y/10<4$, $b_8\ge y/12$, and

\[
 a_4(r)a_6(r)=\frac{y}{24+4b_8+y}\le f(y)=\frac{y}{24+4y/3}.
\]

Here the average over the staples improves the bound. The middle link of each staple is parallel to $e$. Its tail is the tail of $e$ shifted by one of the four transverse unit steps. Middle links from distinct staples share no plaquette, since their offsets have torus distance two. Given all remaining links, those two links are therefore independent. The corresponding staple products are isometries of the respective middle links with the other factors fixed. Their conditional means have norm at most $A$, so $|E(p_i\cdot p_j)|\le A^2$ for $i\ne j$. Conditioning just one middle link gives $|Ep_i|\le A$. Expanding $|B|^2$ with $|\theta_e|\le2\beta$ gives

\[
 E y\le(8+16A+12A^2)\beta^2
   =\frac{712}{25}\beta^2<30,
\]

since $712\cdot21=14952<15000$. The function $f$ is increasing and concave (its derivative is $24/(24+4y/3)^2$). Conditional expectation, the triangle inequality and Jensen now give $\|E\operatorname{Ad}_{w_e}\|_{\rm op}\le f(E y)\le f(30)=15/32$. This proves (7).

**The cost.** In the full-strength case use $2|v_x||v_y|\le |v_x|^2+|v_y|^2$ in (6), so $E|Y|^2\le(6+6q)\|v\|^2$. In pattern a, independent constant gauge rotations on each horizontal plane preserve the field and all plaquettes. For a vertical link, rotating just one endpoint plane by any fixed unit quaternion makes its marginal left or right invariant. Its adjoint mean vanishes. Only four horizontal incidences per vertex remain in the cross term, and $E|Y|^2\le(6+4q)\|v\|^2$. Cauchy–Schwarz in (6) proves the requested covariance inequality on the two source classes with the common constant

\[
 L_* = \frac1{t^2}\max\left\{\frac{47}{48},\frac{126}{127}\right\}
       =\frac{126}{127}\frac1{4\beta^2}.                           \tag{8}
\]

Indeed $(6+6q)/9=47/48$ and $(6+4q)/(127/16)=126/127$. The Laplacian statements follow from the identity $\langle v,\mathcal L v\rangle=\sum|v_x-v_y|^2$ over the active directions, applied to each real component.

**PROVED, all wavelengths for linear tests.** In the uniform real field and in pattern a take the same sources $z_e=v_x\theta_e-\theta_ev_y$ with *arbitrary* $v$. For any test $g=u_y$ the squared response constant is at most $(24/25)/t^2$. In fact global conjugation makes $Ew_e=c_e\,1$, where $|c_e|\le4/5$ by the one-link estimate. Inactive vertical links in pattern a are Haar and have $c_e=0$. Testing (6) on $u_y$ gives the exact covariance

\[
 \operatorname{Cov}(u_y,u_z)=\sum_{e\ {\rm active}} (c_e/t)\,y_e\cdot z_e .
\]

It has absolute value at most $[4/(5t)]|z|\,|\operatorname{Im}y|$. On each link the spherical gradient of $y_e\cdot w_e$ has square $|y_e|^2-(y_e\cdot w_e)^2$. Conjugation invariance makes the scalar–imaginary cross moment zero and the imaginary second moment matrix equal to $(E|\operatorname{Im}w_e|^2/3)I\le I/3$. The expected squared gradient is therefore at least $2|\operatorname{Im}y|^2/3$ after summing the links. Squaring gives the stated constant.

**Limit of the direct rotation argument.** In the uniform field the same estimate from below gives $E|Y|^2\ge6(1-q)\|v\|^2$. Two deterministic vertex rotations give the same source precisely when their difference is constant on this connected graph. On a cube let $v_x=i\cos(2\pi x_1/n)$. Its mean is zero, and $\sum_e|v_x-v_y|^2=4\sin^2(\pi/n)\|v\|^2$ by the cosine addition formula. Even after minimizing over all constant shifts of $v$, the squared norm of the representing field divided by $|z|^2$ is at least

\[
 \frac{6(1-q)}{4t^2\sin^2(\pi/n)}.
\]

It grows at least as a fixed positive multiple of $n^2$ by $\sin u\le u$. This statement is about Cauchy–Schwarz with the deterministic generator in (6) under the integrated law. The dual Dirichlet norm can be smaller than the norm of that particular vector field.

## Verification and summary

**PROVED by hand, author only.** The flat-orbit twist curvature $-F''(0)$ is between $c_t n$ and $tn$. The lower bound uses the Fourier control of plane differences and the charge-one plane observable in the transfer trace. It gives (4) for the derivative of the neutral source and (4a) for finite field changes after the best constant is subtracted. This obstruction applies whenever $t=2\beta>4G_3$, which includes the requested window. Equation (5) also excludes exponentially accurate recovery from contractible loops alone. Rows 839, 849, 1908 and its check 1914 supply the earlier spin inputs. [Check 1914](gap-cafail-link-astra62-check-opus.md)

**PROVED by hand, author only.** At $51/50$ the full Wilson law satisfies the strict budget for all smooth tests in the source sectors of (8). In the uniform field and pattern a the bound for linear tests extends to every wavelength of the stated rotation sources. Low-frequency rotation sources with nonlinear tests, arbitrary scalar or transverse sources, and sources in the unmarked direction of pattern a still require estimates.

**ARGUED scope.** The obstruction requires control on individual orbits with one common error. In (1) the Wilson law averages the neutral source with a field-dependent weight. The proofs give no volume-independent lower bound on the weight of the exceptional orbits. This leaves the unrestricted (BN′) and the infinite-time (M-1r) at this coupling open.

All estimates above have written proofs. The exact Python replay of the rational comparisons passed. The optional Lean 4.36.0 file restates the closed integer comparisons with `import Init` and `by decide`. Its intended trusted base is the Lean kernel with Init. The lead-side kernel replay and a second-provider reading of this note are pending. No numerical simulation or native evaluator was used. Reproduce the rational checks with `python3 ym4d-bndense/check_constants.py` from the lane folder. On the lead's installation add `--lean` to run the kernel file and print the axiom reports. [Replay](../ym4d-bndense/check_constants.py) · [Lean source](../ym4d-bndense/BNdense.lean)

RESULT: PROVED a volume-uniform obstruction to recovering the neutral source from nearby fields on each gauge orbit, even modulo constants, starting at the uniform field. PROVED the response budget $4\beta^2 L=126/127$ for the high-frequency rotation sources of (8) under the full law, including pattern a. Full (BN′) and (M-1r) at $51/50$ remain open.
