# Repo search

FINISH row 1999, at `f7413aeb4`. Research text. The target-specific prior file is absent. The lead’s November 8 digest covers older targets. Its closest hits concern free Gaussian covariance and a one-step plaquette correlation. The exact response labels in this checkout lead to rows 1992, 1993, 1994 and 1996. The open registry has no entry under these labels. [Lead’s digest](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

**CITED.** Rows 1992–1993 give the implication to infinite-time decay. Row 1994 gives the zero-field estimate (1) and identifies a neutral plaquette response in (6)–(7). Row 1996 found tools at strong coupling and for two-dimensional laws. This note uses (1), (6) and (7) at $\beta=51/50$. [Row 1992](gap-ec-fable.md) · [Check 1993](gap-ec-fable-check-astra62.md) · [Row 1994](gap-bn-astra62.md) · [Literature row 1996](gap-bn-lit-luna.md)

**CITED, scope of the search.** Main at `8b11ae2bb` has a four-dimensional cube coupling in `research/mass-gap/library/gap-ds-gauge.md`, lines 83–99. PR 10141, `research/ym4d/library/tp1.md`, lines 71–88, assumes a Gaussian covariance estimate. PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 77–166 in the soft-route folder, proves a positive one-step correlation for a vacuum state. I use its local operator inequality below. PR 10133 has the same local-block text. An outside-lane search on main and the local refs for PRs 10114, 10133, 10134, 10141 and 10144 found no occurrence of the BN response labels. The search in this lane included the Lean files. Row 1995 owns the averaged-neighbour question.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the one-bond convolution at outline lines 2197–2226. Lines 3717–3720 state the limit of their plateau estimate. Their CA-I lines 47616–47634 use Tadeusz Balaban’s operator estimates at a trivial background. These are different from the spatial Wilson response. I located the passages through the outline and CA-I indexes at `31a47c543775`. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [CA-I index](sa-index/ca-4.12-4.19/README.md)

The closest Lean files check finite recoupling and ring data, and the exact fractions of row 1994. [Haar](../lean/haar/Haar.lean) · [Row 1994 constants](../ym4d-bn/BNConstants.lean)

## Target and results

Use one orientation per link $e$, normalized product Haar, and the unit round metric in each factor. For $P_p=\operatorname{Re}w_p$ and $u_z=\sum_e z_e\cdot w_e$ the law has density proportional to $\exp(u_\theta+\beta\sum_p P_p)$. Write $R(\theta)$ for the least $L$ such that $|\operatorname{Cov}_\theta(g,u_z)|^2\le L|z|^2 E_\theta|\nabla g|^2$ for all smooth $g$ and real quaternion arrays $z$, where $|z|^2=\sum_e|z_e|^2$. The full input needs one $L<625/2601$ for every torus whose three even periods are at least one common $n_0$, and every field with $|\theta_e|\le2\beta$.

Equation (16) gives **$L=5/21$ for every field on an induced matching, at full admitted strength**. Equation (15) reduces the unrestricted problem to one finite-box heat-bath gap with a specified threshold. That gap is open. Equations (9) and (14) give two obstructions on the actual Wilson law.

## A three-link field forces a response at every distance

**PROVED by hand.** Use normalized Haar measure and the product round metric on unit quaternions. Write $P_p=\operatorname{Re}w_p$ and $u_e=\operatorname{Re}w_e$. Each unoriented plaquette is counted once. On a periodic three-torus take $p_0$ in a coordinate plane, $e$ one of its four links, and $p_d$ its translate through $d$ planes in the third direction. All three periods are at least four. Let $T$ be the third period. For any $\beta>0$ put a field $t\,1$ on the other three links of $p_0$ and zero elsewhere, with $0<t\le2\beta$. Set
\[
 a(s)=\frac{\int q_0 e^{s q_0}\,d\sigma(q)}{\int e^{s q_0}\,d\sigma(q)},\qquad
 \eta=\frac{e^{-36\beta}}{16\{1+1/[4a(\beta)^4]\}} .
\]
Here $q_0=\operatorname{Re}q$. Pair $q_0$ with $-q_0$ to see that $0<a(s)<1$ for $s>0$. For $1\le d\le T/2$,
\[
 \operatorname{Cov}_{m_\theta}(P_{p_d},u_e)
   =a(t)^3\operatorname{Cov}_{m_0}(P_{p_d},P_{p_0})
   \ \ge\ a(t)^3\eta^d .                                      \tag{8}
\]
The equality is row 1994 (6). The lower bound is for the full finite periodic measure. Its constants are independent of all three periods.

**Transfer proof.** Read the third direction as time. Denote the two-dimensional slice variables by $U$. On slice Haar $L^2$ let $A(U)=\exp[(\beta/2)\sum_{p\ {\rm in\ slice}} P_p(U)]$ act by multiplication. Let $P$ average vertex gauges. It is an orthogonal projection by Haar invariance. Define $k$ as the product of the single-link kernels $e^{\beta U_e\cdot V_e}/\int e^{\beta q_0}d\sigma$. It is positive as an operator. Each term of the exponential series is a nonnegative multiple of an inner product of tensor powers. The kernel is also strictly positive pointwise. Simultaneous vertex gauges are isometries on each link, so $k$ commutes with $P$. The physical transfer is $D=AkPA$. It is positive as an operator, has a strictly positive continuous kernel, and satisfies $DP=PD=D$. In the periodic integral, the intervening time links are exactly the independent vertex gauges in $P$ at each step. Multiplying the kernels around the circle gives every spatial plaquette weight from two factors $A$ and every other plaquette weight from one $k$. The suppressed one-link normalizers cancel in ratios. This gives the periodic trace formula, including the projection at the closing step. Continuous kernels on this compact space are Hilbert–Schmidt, so the kernel trace formulas used here, each with at least two factors, involve trace-class operators.

Let $W(U)=P_{p_0}(U)$, $m=E_0 W$ and let $F=W-m$ act by multiplication. Write $C(d)=\operatorname{Cov}_0(P_{p_0},P_{p_d})$. For $B=A D^{T-1}A$,
\[
 C(1)=\frac{\operatorname{Tr}(B F k F)}{\operatorname{Tr}(B k)} .
\]
Indeed $F$ and $A$ commute with $P$, and $D^{T-1}$ absorbs the projection from the singled-out transfer. The operator $B$ is positive trace class and has a positive kernel.

Write $H$ for the four links of the marked plaquette, $O$ for the other slice links. The decomposition is $k=k_H\otimes k_O$. Under product Haar, $EW=0$ and $EW^2=1/4$ because integrating one link makes the holonomy Haar, with four symmetric coordinates. The operator $k_H$ fixes $1$ and sends $W$ to $a(\beta)^4W$. In the single-link kernel the mean of the second quaternion at fixed first quaternion $U_e$ is $a(\beta)U_e$, by spherical symmetry. Reversal is real linear and the four distinct links enter multilinearly. Thus on $\operatorname{span}\{1,W\}$, Cauchy–Schwarz in the two eigenspaces, and positivity on their orthogonal complement, give
\[
 k_H\succeq c\,|F\rangle\langle F|,
 \qquad c=\{1+1/[4a(\beta)^4]\}^{-1}.
\]
Here $F$ inside the outer product is the function on $H$. Its squared inverse-square-root norm is $m^2+1/[4a(\beta)^4]$ and $|m|\le1$. This is the rank-one inequality of PR 10114. Tensor with $k_O\succeq0$ and multiply on both sides by $F$. In the numerator this leaves the kernel $c\,F(U_H)^2 k_O(U_O,V_O)F(V_H)^2$ as a lower bound **in operator order**. Tracing against $B\succeq0$ preserves that inequality.

At fixed $U_O,V_O$, let $b_*(U_O,V_O)$ be the minimum of the kernel $B(U,V)$ over $U_H,V_H$. It is positive. Vary $U_H$. The two first-end factors $A(U)$ together contribute log oscillation at most $2\beta p_H$, where $p_H=5$ counts the marked plaquette and its four neighbours. The first gauge-averaged crossing kernel costs at most $2\beta |H|$ because each of the four changed dot products varies by at most two at fixed gauges and next slice. These ratio bounds survive the positive integrations for the remaining steps. The other end has the same bound. Consequently
\[
 b_*\le B(U,V)\le e^{4\beta(5+4)} b_* .
\]
In the numerator lower bound integrate $F^2$ against Haar at each end. Each integral is $1/4+m^2\ge1/4$. In the denominator use the upper kernel bound and the normalization of $k_H$. The common positive integral of $b_* k_O$ cancels. This proves $C(1)\ge\eta$. Pointwise positivity enters through $B$ and $k_O$ only after the operator comparison.

Finally, diagonalize the compact positive $D$ with eigenvalues $\lambda_i\ge0$. For $1\le d<T$ the trace for $C(d)$ is the $d$th moment of $\lambda_j/\lambda_i$ with weights
\[
 \lambda_i^T |\langle i,Fj\rangle|^2/\operatorname{Tr}(D^T),
 \qquad \lambda_i>0.
\]
Zero eigenvalues in the first index contribute nothing since $T-d>0$. The weights sum to $C(0)=\operatorname{Var}_0 W\le1$, and $C(1)>0$. Jensen applied to the normalized weights gives $C(d)\ge C(1)^d/C(0)^{d-1}\ge\eta^d$. This proves (8). The moment argument also occurs for charged rectangles in rows 1153 and 1171. The local-block result on the soft branch uses the vacuum. The kernel $B$ extends that comparison to the finite periodic trace. [Row 667, transfer construction](gap-transfer.md) · [Row 1153](gap-solve6-astra62.md) · [Row 1171](gap-solve14-astra62.md)

**PROVED obstruction.** Suppose an integration-by-parts proof for the source $u_e$ represents its covariance with every smooth $g$ as $E_\theta\langle\nabla g,V\rangle$. Split $V=G+J$, with $G$ arbitrary and tangent to the vertex gauge orbit almost everywhere, and $J$ square integrable. The coefficients of either field may depend on the entire configuration. Gauge invariance gives $\langle\nabla P_{p_d},G\rangle=0$ pointwise. Only the four components on $p_d$ enter the other term. Each squared derivative of $P_{p_d}$ is at most one because, in its own link, it is a coordinate composed with an isometry. Cauchy–Schwarz and (8) give
\[
 E_\theta\sum_{f\in p_d}|J_f|^2
       \ \ge\ \tfrac14 a(t)^6\eta^{2d}.                       \tag{9}
\]
Thus no fixed radius for the support of $J$ suffices. This holds with three arbitrarily weak fixed fields, on every indicated torus, including at $51/50$. It rules out an exact local extension of (1) even if an unrestricted gauge-tangent field is added. A representation with $J$ cut off short of $p_d$ must allow an error at least $a(t)^3\eta^d/2$ in the dual of the gradient norm. Estimate (9) integrates every link of the actual isotropic law. The exponential lower tail is compatible with a bounded total energy.


## Response on an extensive forest

**PROVED by hand at $\beta=51/50$.** Take even periods at least four and fix an integer $D\ge1$. Let the field support be a forest $\mathcal F$ with at most $D$ edges in each component. Include isolated vertices among its components. Put $\delta=\max_e|\theta_e|\le1$. The number of components is unrestricted. A *chord* is a lattice edge outside $\mathcal F$ whose endpoints belong to the same tree. It closes one simple loop with the tree. Write $W_e$ for the real part of the holonomy around that loop.

Orient the tree path from the tail to the head of each chord $e$. For a field link $b$ use the quaternion $a(|\theta_b|)\theta_b/|\theta_b|$ in its given orientation and its quaternion conjugate in reverse orientation. Denote the ordered product along the path by $M_e$. For $z=(z_e)_e$, put
\[
 N_z=\sum_{e\ {\rm chord}}(z_e\cdot M_e)W_e .
\]
Let $b_{\mathcal F}(\theta)$ be the supremum of $|\operatorname{Cov}_0(h,N_z)|$ for $|z|\le1$ and smooth gauge-invariant $h$ with $E_0|\nabla h|^2\le1$. Write $R(\theta)$ for the best squared response constant of the question on this torus. There is a finite $C_D$ depending only on $D$ such that
\[
 b_{\mathcal F}(\theta)\ \le\sqrt{R(\theta)}
 \ \le\ (1+C_D\delta)
       \{\sqrt{11/50}+C_D\delta+b_{\mathcal F}(\theta)\}.          \tag{10}
\]
In particular, there is $\delta_D>0$ such that **all sources and tests** satisfy the strict budget with one common $L$ on every such forest without chords and $\max_e|\theta_e|\le\delta_D$. A perfect matching on an even torus is an example. The field can thus occupy a positive fraction of the links and have total strength growing in proportion to the volume. Row 1994 controlled the sum of field strengths.

**Proof of the change of variables.** For each forest edge orient away from its component root for this construction. Reverse both the link and its field by quaternion conjugation if needed. There is a smooth map $J_\theta$ of one sphere which sends Haar to density proportional to $e^{\theta\cdot q}$ and differs from the identity in $C^1$ by at most $C|\theta|$ for $|\theta|\le1$. To verify this, take $\theta=t c$, $|c|=1$, and polar angle $s$ from $c$. Keep the angular direction in $S^2$ and map $s$ to $\widehat s$ by equating the normalized integrals up to $s$ of $\sin^2 u$ and up to $\widehat s$ of $e^{t\cos u}\sin^2 u$. They have positive derivatives in the interior. At zero each integral is $s^3$ times a smooth positive function of $s^2$ and $t$. Taking the positive cube root and inverting shows that $\widehat s/s$ is smooth in $s^2,t$ there. The complementary integrals give the same fact for $(\pi-\widehat s)/(\pi-s)$ at the opposite pole. These formulas give a smooth spherical map at both poles. It is the identity at $t=0$. Compactness gives the stated uniform derivative bound by integration in $t$, and rotations give the same constant for every $c$.

Let $Q_v$ be the ordered path product from the root to $v$ and $\widehat Q_v$ the product after applying $J_{\theta_b}$ to each path edge. Define $h_v=\widehat Q_v^{-1}Q_v$ and $\Psi(w)_{xy}=h_x w_{xy}h_y^{-1}$. Then $\Psi$ acts by $J_{\theta_b}$ on tree links. The remaining coordinates $\xi_{xy}=Q_x w_{xy}Q_y^{-1}$ off the tree stay fixed. At fixed tree links the transformation of every off-tree link to $\xi$ preserves Haar. In these coordinates the Wilson action depends only on $\xi$, by gauge invariance. Thus under $m_0$ the tree links are independent Haar and independent of $\xi$. The density for $m_\theta$ adds precisely the separate tree tilts. It follows that $\Psi_* m_0=m_\theta$. This uses the forest Haar change of variables of row 1994, here coupled across two field values.

There is $K_D<\infty$ such that $|\Psi(w)_e-w_e|\le K_D\delta$ and $\|\mathrm d\Psi\|_{\ell^2\to\ell^2}\le1+K_D\delta$. For the first inequality take the products on the two paths, of length at most $D$. For the second, embed the quaternions in $\mathbb R^4$. In each output row the entries of $\mathrm d(\Psi-\mathrm{id})$ are bounded by a constant times $\delta$. This follows from the product rule, the one-link $C^1$ bound, and subtraction of the product at the identity map. Only the source link and its two paths enter, at most $2D+1$ inputs. A tree input can affect only outputs incident to its component, at most $6(D+1)$ links. An off-tree input affects only itself. Squaring each row by Cauchy–Schwarz and then summing proves the operator bound. In particular for $G=g\circ\Psi$,
\[
 \|\nabla G\|_{L^2(m_0)}\le(1+K_D\delta)\|\nabla g\|_{L^2(m_\theta)} .
\]

**Mean over vertex gauges.** Write $\Pi$ for the Haar average over all vertex gauges on the old variables. Set $u_z=\sum_e z_e\cdot w_e$ in this proof. Then
\[
 \Pi(u_z\circ\Psi)=\text{constant}+N_z,\qquad \Pi u_z=0.         \tag{11}
\]
Indeed on a fixed orbit the root gauges and the transformed forest increments are independent Haar. Conditional on the gauges at previous vertices, the gauge at the new child supplies a fresh Haar increment. After $J$ the increments have the tilted laws. For an off-tree edge the transformed link is the product of the inverse tilted path at $x$, the old $\xi_{xy}$ acted on by the two root gauges, and the tilted path at $y$. For distinct roots the mean is zero. For one root its conjugation average replaces $\xi_{xy}$ by $\operatorname{Re}\xi_{xy}=W_e$ because conjugation fixes the real component and averages the imaginary vector to zero. The common path from the root cancels in the remaining product. The mean along the simple path is $M_e$ by independence. A tree link has a constant tilted mean. This proves (11) including arbitrary field directions.

**Fluctuation about this mean.** Write $v_e=z_e\cdot(\Psi_e-w_e)$ and $v=\sum_e v_e$. At fixed $w$, after independent Haar vertex gauges, $v_e$ reads only gauges in the components of its endpoints. Terms on disjoint component sets are independent. For each $e$, at most $12(D+1)$ edges $f$ touch its two components. Also $|v_e|\le K_D\delta|z_e|$. Sum the covariance bound $K_D^2\delta^2 |z_e||z_f|$ over the intersecting pairs and use $2|z_e||z_f|\le |z_e|^2+|z_f|^2$. Averaging $w$ under the invariant $m_0$ gives $\|v-\Pi v\|_2\le K'_D\delta|z|$. This bound counts local overlaps even when there are arbitrarily many tilted trees.

The Haar average $\Pi$ is an orthogonal projection on $L^2(m_0)$ and reduces squared gradient energy by Jensen since gauges act by isometries. Row 1994 (4) gives $\|G-\Pi G\|_2\le10\|\nabla G\|_2$. Decompose the required covariance as
\[
 \operatorname{Cov}_0(G,u_z)
 +E_0[(G-\Pi G)(v-\Pi v)]
 +\operatorname{Cov}_0(\Pi G,N_z).
\]
Row 1994 (1) bounds the first term. The local overlap estimate bounds the second and the definition of $b_{\mathcal F}$ bounds the last. This proves the upper bound in (10), with $C_D$ chosen to dominate $K_D$ and $10K'_D$. For the lower bound take any invariant $h$ in the original inequality. Both $h$ and $|\nabla h|^2$ are preserved by $\Psi$ because it moves points along gauge orbits. Equation (11) gives exactly $\operatorname{Cov}_\theta(h,u_z)=\operatorname{Cov}_0(h,N_z)$ with identical energy in the two measures. If there are no chords, $b_{\mathcal F}=0$. Choose $\delta_D\in(0,1]$ so the right side at $b_{\mathcal F}=0$ is strictly below $25/51$. This is possible by continuity and the strict zero-field bound in row 1994. Its square gives the common $L$.

**Packed three-link fields.** In one of row 1994’s twelve classes, put fields of size at most $\delta$ on three sides of each selected plaquette, with arbitrary quaternion directions. Supports from different plaquettes are vertex-disjoint. On periods at least six each three-edge component has just its fourth side as a lattice chord. A shorter subcomponent has none. Let $B$ be the supremum over the tori of
\[
 \sup_{h}\left(\sum_{p\ {\rm in\ the\ class}}
              |\operatorname{Cov}_0(h,P_p)|^2\right)^{1/2},
 \qquad h\ {\rm invariant},\quad E_0|\nabla h|^2\le1 .           \tag{12}
\]
If $B<\infty$, (10) supplies the strict budget for every source and all these fields whenever their **per-link** strength is sufficiently small. Indeed $b_{\mathcal F}\le B\,a(\delta)^3$ by Cauchy–Schwarz and $a'(s)=\operatorname{Var}_s(q_0)>0$, $a(0)=0$. Conversely, a volume-uniform finite response constant for the packed real fields at even one fixed strength $t>0$ gives $B\le\sup_\Lambda\sqrt{R(\theta)}/a(t)^3$ by (7) of row 1994. Hence finiteness in (12) is precisely the missing input for a positive interval of small intensities on these packed triples. A uniform neutral Poincaré inequality would imply (12). Indeed $|\nabla\sum_p c_pP_p|^2\le4\sum_p c_p^2$ on this vertex-disjoint class, so applying Poincaré to both tests and then using covariance Cauchy–Schwarz gives a uniform $B$. This argument gives no uniform upper bound for (12).


**Test of extending (12) to all forests.** Remove one edge $e$ from a coordinate circle $C$ of length $n$ and put $t\,1$, $0<t\le1$, on the resulting path. For $h=W_C$ the real winding holonomy, (11) gives $\operatorname{Cov}_\theta(h,u_e)=a(t)^{n-1}E_0 W_C^2$. Indeed the simultaneous central sign on all links crossing one coordinate cut preserves every plaquette and changes the sign of $W_C$. Hence $E_0 W_C=0$ and $\operatorname{Cov}_0(h,A)=0$ for *every* observable invariant under this cut, including any function of contractible Wilson loops. Given the other links, $e$ has density at least $e^{-8\beta}$ relative to Haar. The squared loop has Haar mean $1/4$ in this link, so $E_0W_C^2\ge e^{-8\beta}/4$. Thus an upper estimate for the invariant-test covariance that vanishes whenever all those zero-field covariances vanish fails even on one path. The size of this missed term can decay with the winding length.

## What fails for a dense field after conditioning on its gauge orbit

**PROVED obstruction for a second class of proofs.** Fix any $\beta$ in the requested window. Use the uniform admitted field $\theta_e=t\,1$, $t=2\beta$, on an even cubic torus of side $n$. For a background $a=(a_e)$ write
\[
 q_{xy}(s)=s_xa_{xy}s_y^{-1},\qquad
 d\mu_a(s)\ \propto\ \exp\!\left(t\sum_{xy}\operatorname{Re}q_{xy}(s)\right)
                \prod_x d\sigma(s_x).
\]
This is the conditional law along the orbit. Indeed average $m_0$ over Haar vertex gauges before inserting the field weight. On each orbit the Wilson factor is constant. Dividing the weighted gauge integral by its integral of $1$ gives the displayed kernel and weights the quotient law by this positive normalizer.

Consider proofs which, after removing the mean on **each** orbit, require a common $K$ in
\[
 |\operatorname{Cov}_{\mu_a}(g(q(s)),\langle z,q(s)\rangle)|^2
 \ \le K |z|^2 E_{\mu_a}\sum_x|\nabla_{s_x}g(q(s))|^2          \tag{13}
\]
for every smooth function of links and every $z$. The derivatives here act on the **vertex** quaternions. They are the derivatives available to a gauge integration by parts. Each vertex differentiates its six incident links by isometries, and each link has two endpoints. Cauchy–Schwarz thus bounds the sum of squares by twelve times the squared product link gradient. A volume-free estimate of the form (13) would therefore bound fluctuations about the orbit mean by the expected link energy. In fact its best constant on the flat orbit $a=1$ grows at least as $c(t)n^2$, $c(t)>0$. For each sufficiently large $n$ and each $K$ below the flat-orbit test ratio, (13) fails on an open set of orbits of positive measure. The set may depend on $K$ and $n$. Thus the obstruction also applies to a bound required almost everywhere.

**The spin input, CITED with its normalization.** At $a=1$, $\operatorname{Re}q_{xy}=s_x\cdot s_y$, with one term per unoriented bond. Put $V=n^3$, $\bar s=V^{-1}\sum_x s_x$, $\mathcal L$ the positive graph Laplacian and
\[
 G_3=\int_{[-\pi,\pi]^3}\frac{d^3k}{(2\pi)^3\,2\sum_{i=1}^3(1-\cos k_i)} .
\]
The Fröhlich–Simon–Spencer inequalities rebuilt in row 1908, §3, give
\[
 \liminf_{n\to\infty} E|\bar s|^2\ge 1-4G_3/t,\qquad
 E\left|\sum_x f_x s_x\right|^2\le \frac{4\sum_x f_x^2}{t\lambda}
       \quad(\mathcal L f=\lambda f,\ \lambda>0).
\]
Specifically, reflection and Cauchy–Schwarz maximize the partition function with shifted spin differences at zero shift. Its second derivative in a scalar eigenmode gives $1/(t\lambda)$ for each of the four spin coordinates. Parseval gives the first bound. The zero momentum is omitted before taking the Riemann-sum limit. Row 1074 bounds $4G_3$ from above by using $2\sum(1-\cos k_i)\ge4|k|^2/\pi^2$ and replacing the momentum cube in the radial upper integral by a ball of equal volume. Its radius $R$ satisfies $R^3=6\pi^2<64$, and this comparison gives $4G_3\le R/2<2$. The elementary bound $\pi<22/7$ follows by integrating $x^4(1-x)^4/(1+x^2)$ on $[0,1]$ as in row 1908. Thus $t=2\beta>2$ suffices. [Row 1908, §3](gap-cafail-link-astra62.md) · [Check 1914](gap-cafail-link-astra62-check-opus.md) · [Row 1074, §2](gap-bridge-exercise-check-astra.md) · [Check 1983](gap-direction-fable-check-astra62.md)

**A test which is a function of links.** On the flat orbit a common right rotation of the spins changes no link. A single spin or a component of the magnetization would fail this test. Fix a unit imaginary quaternion $j$ and let $f_x=\cos(2\pi x_1/n)$, $\lambda=4\sin^2(\pi/n)$. Define
\[
 z_{xy}=(f_x-f_y)j,\qquad
 H(s)=V^{-1}\sum_{x,y}(f_x-f_y)\,j\cdot(s_xs_y^{-1}).
\]
Choose once and for all a lattice path from each $x$ to $y$ and replace $s_xs_y^{-1}$ in this formula by its link path product. This defines a smooth polynomial $g(q)$ on the full link space with $g(q(s))=H(s)$ at $a=1$. At each vertex, each of the two positions in the ordered pair contributes a gradient of norm at most $V^{-1}\sum_y|f_x-f_y|\le2$. Thus $\sum_x|\nabla_{s_x}H|^2\le16V$. Summing squared bond differences gives $|z|^2=\lambda V/2$, since the cosine has squared norm $V/2$ for $n\ge4$.

Let $X_f$ generate $s_x\mapsto\exp(\epsilon f_x j)s_x$ at every vertex. Haar invariance and differentiation of the density give
\[
 t\,\operatorname{Cov}_{\mu_1}(H,\langle z,q\rangle)=E_{\mu_1}X_f H .
\]
The scalar product with $j$ of the derivative of $s_xs_y^{-1}$ is $(f_x-f_y)\operatorname{Re}(s_xs_y^{-1})$. The real derivative of the action is $-t\langle z,q\rangle$, whose mean is zero by the same identity tested on $1$. Translation invariance makes $\sum_y E(s_x\cdot s_y)=V E|\bar s|^2$ independent of $x$. Expanding the square now gives
\[
 EX_fH
 = V^{-1}\sum_{x,y}(f_x-f_y)^2 E(s_x\cdot s_y)
 = V E|\bar s|^2-\frac2V E\left|\sum_x f_x s_x\right|^2
 \ \ge\ V E|\bar s|^2-\frac4{t\lambda}.
\]
Set $b=(1-4G_3/t)/4>0$. The first term divided by $V$ has liminf at least $4b$, and $V\lambda\ge16n$ by $\sin(\pi/n)\ge2/n$. Hence $EX_fH\ge bV$ for all sufficiently large even $n$. The test gives
\[
 \frac{\operatorname{Cov}_{\mu_1}(H,\langle z,q\rangle)^2}
 {|z|^2 E_{\mu_1}\sum_x|\nabla_{s_x}H|^2}
 \ \ge\ \frac{b^2}{8t^2\lambda}
 \ \ge\ \frac{b^2 n^2}{32\pi^2 t^2}.                          \tag{14}
\]
The same Ward identity on $H=\langle z,q\rangle$ gives $t\operatorname{Var}_{\mu_1}(\langle z,q\rangle)=\sum_{xy}(f_x-f_y)^2 E\operatorname{Re}q_{xy}\le|z|^2$. Thus even a bounded equal-time variance for this source coexists with the growing conditional response.

For fixed $n$, use the same $g$ and $z$ while varying $a$. All integrands and vertex derivatives in (13) are continuous on compact products, and the normalizer is positive. A strict violation persists in a neighbourhood of $a=1$. The orbit kernel is unchanged by changing the representative, after a right translation of each $s_x$ which preserves its metric. The neighbourhood has positive measure since the Wilson law with field has a positive density. This proves the measure assertion. The earlier flat-layer test in rows 1908 and 1983 uses the spins themselves. In (14) both the test and the linear source descend to link variables, and the estimate uses the centered conditional covariance. The full link Dirichlet form in (BN′) also charges derivatives transverse to the orbit. Equation (14) concerns exactly the vertex form in (13).


## A finite-box input for every field

**PROVED conditional implication.** The following single input, **Box$(m,\kappa)$**, suffices at $\beta=51/50$. Choose $m\ge2$. Take all three positive coordinate links with tail in $\{0,\ldots,m-1\}^3$. Keep every plaquette meeting this set $B$, fix all its exterior links arbitrarily, and allow every admitted field on $B$. For the resulting conditional law $\nu$, require
\[
 \sum_{e\in B} E_\nu\operatorname{Var}_e h
        \ \ge\ \kappa\,\operatorname{Var}_\nu h
 \quad\hbox{for every }h,\qquad
 \kappa>\frac{\beta}{\sqrt3}\left(1+\frac{6}{m}\right).                    \tag{15}
\]
Here $\operatorname{Var}_e$ conditions on all other links. The side and $\kappa$ are chosen once. The choice $m=64$, $\kappa=2/3$ meets the threshold because $\beta/\sqrt3<3/5$ by $17^2<3\cdot10^2$, and $(3/5)(35/32)=21/32<2/3$. The gap $2/3$ in that box is an open input. The box and its boundary have continuous link variables, and (15) tests every square-integrable function in the box. I have no converse for the isotropic Wilson law. The prior finite-gap and worst-exterior formulations are rows 750 and 1474. The count and threshold here are for the response constant in row 1992. [Row 750, projection criterion](gap-crux-exercise-astra.md) · [Row 1474, §2.2](gap-k2-t2-representation-fable.md)

**Proof.** On the physical three-torus in field $\theta$, write $Q_e=1-E_e$ for the orthogonal projection which subtracts the conditional mean in one link, and $H=\sum_e Q_e$. Put $H_B=\sum_{e\in B}Q_e$. On each fibre of the exterior, (15) bounds $H_B$ below by $\kappa$ on the complement of its constants. It gives $H_B^2\ge\kappa H_B$ by the spectral theorem, also after integration over the exterior. Every element of the kernel of $H$ has zero conditional variance in every link. The density is everywhere positive relative to product Haar, so successive Haar averages in all links leave this element fixed and give a constant. If two links share no plaquette, their joint conditional at fixed other links factors. The corresponding projections commute and their anticommutator is positive.

Take periods at least $2m+4$. Each link lies in $m^3$ translates of $B$. Each pair occurs at most $m^3$ times. In $m^3 H^2-\sum_x H_{B+x}^2$ the diagonal cancels. Commuting pairs have nonnegative contribution. For each interacting pair use $Q_eQ_f+Q_fQ_e\ge-\rho(Q_e+Q_f)$, where $\rho=\beta/\sqrt{12}$. The two-link proof below is uniform in the exterior and field. A shift of one unit in one base coordinate loses $m^2$ common placements, and unit shifts in two coordinates lose $2m^2-m$. Around a given positive $i$-link, for each transverse direction $j$, the face on the $+j$ side has other link bases shifted by $0,i,j$ from its tail. The face on the $-j$ side has shifts $-j,-j,i-j$. Hence the total lost placements per $j$ are $6m^2-m$. The two transverse directions together lose at most $12m^2$ placements per link, each with coefficient $\rho$. Summing the local inequalities gives
\[
 H^2\ge(\kappa-12\rho/m)H .
\]
Thus the global heat-bath gap on full $L^2(m_\theta)$ is at least $\gamma=\kappa-12\rho/m$ for every admitted $\theta$. Condition (15) gives $\gamma>\beta/\sqrt3$.

On one link the conditional is proportional to $e^{b\cdot q}$ for a fixed vector $b$, including both the field and the staples. Its Poincaré gap is at least three for every $b$ by row 814, D1–D7, checked in row 824. Its covariance matrix is bounded by $I/4$ by taking a unit coordinate as the chord-Lipschitz test in row 785, Theorem V, checked in row 790. Thus
\[
 \operatorname{Var}_\theta(g)\le\frac{1}{3\gamma}E_\theta|\nabla g|^2,\qquad
 \operatorname{Var}_\theta(u_z)\le\frac{1}{4\gamma}|z|^2 .
\]
The second bound applies the heat-bath gap directly to $u_z$, since resampling $e$ changes only its $e$ summand. Covariance Cauchy–Schwarz gives $L=1/(12\gamma^2)<1/(4\beta^2)$. This proves (BN) and (BN′) from (15) and supplies the infinite-time implication by rows 1992–1993. The local gap is exact prior work even though row 1992 describes a numerical one-link control. [Row 814](gap-shape-exercise-astra.md) · [Check 824](gap-shape-check-opus.md) · [Row 785](gap-vmf-lip.md) · [Check 790](gap-vmf-lip-check-opus.md)

**A uniform two-link estimate, PROVED.** Fix an interacting pair and condition on all its other links. The common plaquette gives $\beta s\cdot s'$ after a fixed orthogonal change of the second quaternion (multiplication, reversal and cyclicity of the real part). The other terms are linear fields in the two spins. Write $K h(s)=E[h(s')\mid s]$ on the two centered marginal spaces, and $K^*$ for the reverse conditional expectation. Differentiating the conditional density gives
\[
 |\nabla_s Kh|^2\le(\beta^2/4)\operatorname{Var}(h(s')\mid s).
\]
Indeed a derivative in a unit tangent direction is a covariance with the corresponding linear spin coordinate times $\beta$. Use the single-spin covariance bound above and take the supremum over directions. Apply the single-spin gap three to $Kh(s)$ at fixed $s'$, then integrate over $s'$. The two variance decompositions give
\[
 \|Kh\|^2-\|K^*Kh\|^2
      \le(\beta^2/12)(\|h\|^2-\|Kh\|^2).
\]
The joint two-spin density divided by the two marginal densities is continuous and positive on the compact product, so $K^*K$ is compact. A centered eigenfunction of eigenvalue one would agree almost surely with a function of $s$ alone by zero conditional variance. Strict joint positivity makes this function constant. For every other eigenvalue $d$, the displayed inequality gives $d(1-d)\le(\beta^2/12)(1-d)$. Thus $\|K\|\le\rho$. This proof estimates the pair after all exterior linear fields have been included.

In centered pair $L^2$, functions $u$ of $s$ and $v$ of $s'$ satisfy $|\langle u,v\rangle|\le\rho\|u\|\|v\|$. The map $(u,v)\mapsto u+v$ from their Hilbert direct sum therefore has squared operator norm at most $1+\rho$. Its product with its adjoint is $E_e+E_f$ on that centered space. Thus $Q_e+Q_f$ has spectrum at least $1-\rho$ there and vanishes on constants. Squaring gives the pair inequality used in the placement count.

**Attack on (15).** Testing on a nonconstant function of just one link and using total variance gives $\kappa\le1$. In particular $m\le8$ cannot work with (15), since $\beta>1$ and $7/4>\sqrt3$. Next, suppose one bounds each noncommuting pair separately by
\[
 Q_e Q_f+Q_f Q_e\ \ge -b_{ef}(Q_e+Q_f)
\]
and takes the least of the resulting coefficients $1-\sum_{f\sim e}b_{ef}$. Even optimal pair constants cannot start this proof of a positive gap. At zero field, every pair on a common plaquette in the interior needs $b_{ef}\ge a(\beta)$.

To see the last assertion, fix the remaining links. Take the other two links of the common plaquette equal to $1$. Each of the other three plaquettes through $e$ supplies a staple. Set their values to $1,\exp(2\pi j/3),\exp(-2\pi j/3)$, which sum to zero, and do the same for $f$. The following choice verifies that this is possible. In each such face use the edge opposite its marked edge as its adjustable variable, with all other links initially $1$. For a parallel pair in direction $i$ separated by $j'$, the two triples of adjustable $i$-edges are on opposite outer rows and at the two transverse heights above and below the respective marked edge. They are disjoint. For a perpendicular pair take their common vertex as origin and orient both away from it by coordinate reflections. The three opposite edges for each mark run parallel to it, translated to the other side of the in-plane axis or by one step in the third coordinate. The other mark’s remaining in-plane face extends in the opposite direction from the common vertex. Its other two faces use the other axis and the third coordinate. Thus each adjustable edge occurs in just one of the six remaining faces. These choices work at interior links with the whole patch inside $B$. If the selected edge occurs reversed, use its conjugate to set the indicated staple.

The two-link law is now $e^{\beta s\cdot s'}$ after an isometry on the second quaternion. For parallel links this is the ordinary dot product. For links directed out of the same corner it follows by taking the real part of $s(s')^{-1}$. Reorientations are isometries. For a unit coordinate $v$, set $U=v\cdot s+v\cdot s'$. Conditional averaging of either spin gives $a(\beta)$ times its neighbour by rotational symmetry. Hence $(Q_e+Q_f)U=(1-a(\beta))U$. Use $Q_eQ_f+Q_fQ_e=(Q_e+Q_f)^2-(Q_e+Q_f)$ to get the required lower bound on $b_{ef}$. For the integrated box, localize the test by a smooth function of the other links supported near this exterior. Both projections commute with that function, and the two-link moments are continuous with a strictly positive marginal density. Distinct pair constants can have different worst exteriors. The method being tested takes those constants separately.

An interior link has twelve such neighbours. Row 1994’s one-bond proof gives $a(\beta)>a(1)>6/25$ for $\beta>1$. Thus $1-12a(\beta)<0$ even at $\theta=0$, where (1) already proves the required integrated response. Row 1992 counted twelve suprema of mixed Hessians. The calculation here is for the best separate **projection** inequalities, on the actual two-link law. A proof of the finite-box input must retain joint terms or use a different estimate. The value of the box gap in (15) at $51/50$ is open.


## Full admitted strength on an induced matching

**PROVED by hand.** On every even three-torus with periods at least six, suppose the field support is an induced matching. Thus the marked bonds have distinct endpoints and the only lattice edges joining marked vertices are the marked bonds themselves. Every marked quaternion field may take any direction and any strength up to $2\beta$. At $\beta=51/50$, for **all** smooth $g$ and **all** $z$,
\[
 |\operatorname{Cov}_\theta(g,u_z)|^2\le\frac5{21}|z|^2 E_\theta|\nabla g|^2,
 \qquad 4\beta^2\frac5{21}=\frac{867}{875}<1 .                \tag{16}
\]
For example, on tori with periods divisible by four, mark a direction-one bond at each vertex with all three coordinates divisible by four. The number of marked bonds is the volume divided by $64$. No limit of small total or per-link strength is used in (16).

**A staple estimate.** For a link $e$ write $s=w_e$, let $B_e$ be $\beta$ times its four staples, and put $q=B_e-(B_e\cdot s)s$. When $\theta_e=0$, the conditional link law is the one-spin tilt at $B_e$. The link integration by parts (3) of row 1994 gives
\[
 E|q|^2=3E(B_e\cdot s)=3E[|B_e|a(|B_e|)]\le12\beta\,a(4\beta)<9.   \tag{17}
\]
For the last strict bound use row 1994’s sphere recursion $a_d(r)=r/(d+r a_{d+2}(r))$, with $a=a_4$. Its positivity gives $a_8(4)<4/8$ and $a_6(4)>4/(6+2)=1/2$. All $a_d$ increase by their variance identity. Hence $a_4(4\beta)<4\beta/(4+2\beta)<7/10$ at $\beta=51/50$, and $12\beta(7/10)<9$. If the field on $e$ is its only incident field at either endpoint, remove that field for (17). In the cleared law, rotation at one endpoint preserves the law and $|q|^2$ and acts transitively on $s$. Haar averaging shows that $s$ is Haar and independent of $|q|^2$. Reinserting the field changes only the distribution of $s$. Thus (17) still bounds $E|q|^2$, and $s$ and $|q|^2$ remain independent.

A vector field $F$ below *represents* a centered source $U$ if $E_\theta\langle\nabla g,F\rangle=E_\theta[gU]$ for every smooth $g$. We construct such a field for each unit source $c\cdot s$ and estimate its mean square. The symbol $T$ in this section denotes a tangent vector on the source link, extended by zero on the other links.

**A source next to a marked bond.** Orient the source link from $x$ to $y$, where $x$ is paired with $x'$ by the marked bond and $y$ is free. Reversing a stored link conjugates its quaternion and source and preserves its metric. Write $v=w_{xx'}$ in this orientation. Conditional on $v$, rotate at $x$ by $h$ and at $x'$ by $v^{-1}h v$. This keeps $v$ fixed. Every other field remains fixed as a function of the links, and the Wilson weight and conditional Haar measure are invariant. At $y$ use the usual independent gauge rotations. The paired action moves $s$ by left multiplication, the action at $y$ by right inverse multiplication. Besides the source link the paired action moves nine links (four at $x$ and five at $x'$), and the other action moves five. These two sets are disjoint since $y,x'$ have the same lattice parity.

Let $X_{ij}$ be the infinitesimal actions just described, $i=x,y$, $j$ an imaginary quaternion unit in an orthonormal triple. For a quaternion $d$ transforming like $s$, set $h_d=c\cdot d$ and
\[
 V(d)=\frac13\sum_{i=x,y}p_i\sum_j(X_{ij}h_d)X_{ij},
 \qquad p_x=5/14,\quad p_y=9/14,\quad
 v_0=9p_x^2+5p_y^2=45/14 .
\]
At fixed $v$, $X_{ij}^2h_d=-h_d$. Both integrations by parts give that $V(d)$ represents $h_d$ (its mean vanishes). This applies to $s$ and $q$. Put $u=c\cdot s$, $T=\nabla_e u/3$ and $A=V(s)-T$. The component of $V(s)$ at $e$ is $T$, so $A$ and $T$ have disjoint link supports. The free rotation at $y$ gives $E h_d^2=E|d|^2/4$. On each moved neighbour the three generators resolve an orthonormal tangent frame, also at $x'$ because conjugation by $v$ is an isometry on the generators. Their squared coefficient sum before division by three is $|d|^2-h_d^2$. On $e$ use convexity of squared norm with the weights $p_i$. These facts give
\[
 E|T|^2=\tfrac1{12},\qquad E|A|^2=\tfrac{v_0}{12},
 \qquad E|V(q)|^2\le\tfrac{1+v_0}{12}E|q|^2 .
\]
At either end $\sum_j(X_{ij}u)(X_{ij}h_q)=s\cdot q-(c\cdot s)(c\cdot q)$. Its mean vanishes because $s\cdot q=0$ pointwise and a joint right Haar rotation averages the last product to $(s\cdot q)/4$. On the neighbours this proves $E\langle A,V(q)\rangle=0$. On $e$, resolving $T$ in each of the two frames proves $E\langle T,V(q)\rangle=0$. Link integration by parts using $\Delta_e u=-3u$ gives a second representative $T+V(q)/3$ of $u$, as in row 1994 (3). Average this representative with $T+A$. By (17) its squared norm in mean is at most
\[
 \frac1{12}+\frac14\left(\frac{v_0}{12}+
                  \frac{1+v_0}{12}\right)=\frac5{21}.          \tag{18}
\]
For a source with two free endpoints use row 1994 (1), including its representing field, at cost $11/50$.

**A source on a marked bond.** Write $\nu$ for the single-spin law tilted by the given $\theta_e$. Clearing the field as above shows that this is exactly the $s$ marginal. Put $U=c\cdot s-\nu(c\cdot s)$. Choose the weak one-spin solution $T(s)=\nabla\phi(s)$ defined by $\int T\cdot\nabla h\,d\nu=\int U h\,d\nu$. It exists by Riesz in the mean-zero energy space using the gap three of row 814. The covariance bound of row 785 and that gap give $\int|T|^2d\nu\le1/12$ by testing on $\phi$. The constructions below use $T(s)$ only under an integral or at fixed $s$.

First lift the motion $T$ to the vertices. Vary $s$ by rotating just its tail, with imaginary generator $T s^{-1}$, or by rotating just its head with generator $-s^{-1}T$. Either lift alone represents $U$. To see this for the tail, fix the representative with $s=1$ by rotating the tail. At fixed $s$ the change preserves Haar on all other links, removes $s$ from the Wilson factor and preserves the other field terms. The distribution of the other coordinates is therefore independent of $s$, whose law is $\nu$. The derivative on reversing this change is the tail lift. Integration of the defining weak identity proves the claim. Fixing the bond by rotating its head gives the head lift. Their average is $T+A$, where the ten other links carry the corresponding half generators and $E|A|^2=(5/2)E_\nu|T|^2$.

For a second representative, use the weak equation on the single link with test $g e^{B_e\cdot s}$ at fixed other links. The true link conditional is this additional tilt of $\nu$. The result is $E[gU]=E[\nabla_e g\cdot T]+E[g r]$, $r=T(s)\cdot q$. To represent $r$, hold $s$ fixed and rotate its two endpoints by $h$ and $s^{-1}h s$. Call the three generators $Y_j$. This preserves the conditional law on all other links. The imaginary vector $q s^{-1}$ transforms by conjugation with $h$. Thus $Y_j(q s^{-1})=[j,q s^{-1}]=2j\times(q s^{-1})$, with the cross product in the imaginary quaternions. It follows that $\sum_j Y_j^2r=-8r$ and $\sum_j(Y_jr)^2=4(|T|^2|q|^2-r^2)$. The conditional rotation average gives $E r^2=E(|T|^2|q|^2)/3$. Integration by parts at fixed $s$ shows that
\[
 J=\tfrac18\sum_j (Y_j r)Y_j
 \quad\hbox{represents }r,\qquad
 E|J|^2=\tfrac5{12}\,E_\nu|T|^2\,E|q|^2 .
\]
Indeed each triple moves the ten neighbours in orthonormal frames and has zero component at $e$. The product of expectations uses the independence in (17). Also $A\cdot J=0$ pointwise. For each generator $Y_j$, the five tail links contribute $5(T s^{-1})\cdot j/2$ to $A\cdot Y_j$. The five head links contribute its negative after conjugation by $s$. Therefore the average of $T+A$ and $T+J$ represents $U$ with mean squared norm at most
\[
 \frac1{12}\left(1+\tfrac14\{\tfrac52+\tfrac5{12}\,9\}\right)
     =\frac{41}{192}<\frac5{21}.                              \tag{19}
\]

**All sources at once.** Contract each marked bond to a component, leaving the free vertices as singleton components. Choose independent central signs on these components, constant at the two endpoints of each marked bond. They preserve the law by isometries. Every unmarked source and its representing field transform, relative to this isometry, with the product of the two endpoint component signs. For (18) the compensating generator has its marked bond $v$ fixed by all these signs, and the staples transform with the sign of $s$. For the free-endpoint fields this is the sign calculation in row 1994. Marked-bond fields have trivial sign because $s$, $q$, $T(s)$ and the generator frames in (19) transform with the marked bond fixed. Distinct unmarked edges have distinct unordered component pairs. Two free vertices have at most one connecting edge. Bipartiteness prevents a free vertex from neighbouring both ends of one marked bond. The induced-matching condition excludes a link between distinct marked components. Averaging one differing sign therefore kills each cross inner product except possibly between two marked sources. Their representing fields have disjoint link supports, again because the matching is induced. Scale each unit source by $|z_e|$, sum the fields, and apply Cauchy–Schwarz. Equations (18)–(19) and (1) give (16).


## Verification and summary

**PROVED by hand, author only.** At $51/50$, (16) meets the row-1992 budget for an induced matching of arbitrary size, strength and quaternion directions. For bounded tree components, (10) gives the exact neutral loop source and bounds the cost of the other modes. This proves the budget at weak per-link strength on chordless forests, including perfect matchings. For the packed triples, a finite uniform constant in (12) suffices for a positive interval of weak per-link fields.

**PROVED conditional on one finite-box input.** Box$(m,\kappa)$ in (15) implies the full (BN′). One sufficient pair is $m=64$, $\kappa=2/3$. The variance and Poincaré constants of each one-link law, the uniform two-link estimate and the passage from boxes to the torus are supplied. The separate-pair method fails already at zero field.

**PROVED obstructions.** Three field links force the lower tail (9) on any exact integration-by-parts vector field after subtraction of any gauge-tangent part. In the uniform admitted field, the centered orbit estimate (13) costs at least $c n^2$ on the flat orbit, with a link test and a linear link source. The failure persists on open sets at each sufficiently large side. Both results leave room for a finite integrated response with the full link gradient.

**ARGUED scope.** Pattern a of row 1992 has a nonzero field around every horizontal plaquette. The forest and matching bounds leave this case open. The full-strength field in (14) tests the choice of conditional energy. It supplies no violation for the full gradient of the integrated measure. **GUESSED in row 1992’s GUIDE only.** The two-flat-neighbour pattern may be close to the worst field. No extremizer or numerical response estimate is used in these proofs.

The estimates and geometric counts are hand derivations. The [exact fraction script](../ym4d-bnfull/check_constants.py) passed the rational comparisons. The [Lean script](../ym4d-bnfull/BNFull.lean) records the corresponding closed natural-number checks for the lead. Its intended trusted base is Lean 4.36.0, `Init`, and kernel reduction with ordinary `decide`. A lead-side replay and an independent check of the analysis are pending. No numerical sample or externally computed bound is a proof step.

RESULT: PROVED at beta = 51/50 for full-strength fields on induced matchings, L = 5/21. PROVED the full all-field implication from Box(m,kappa), and the obstructions (9) and (14). The box gap, unrestricted (BN′), and unconditional infinite-time (M-1r) at this coupling remain open.
