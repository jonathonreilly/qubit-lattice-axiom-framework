# Repo search

Codex, row 1961 (requested runner gpt-6.2-astra, xhigh), checking row 1955 at `9d637ac31`. Research text. This check grants no status. All calculations below are hand arguments. No numerical run or Lean result is used.

- The lead's 8 November digest covers main and PRs 10114, 10133, 10134 and 10141. Its targets are earlier RG obligations. The row 1961 brief names no further remote hit. I found no target-specific prior file or competing entry in the open registry. On PR 10114 at `f76f6c649`, TQ55 identifies the temporal chord and the remaining torus holonomy. LFPRICE allocates bare action to bad blocks and leaves the normalized ratio open. Neither passage gives the shifted bound tested here. [Lead digest](prior/repo-search-2026-11-08.md) · [TQ55, L231–238 and L308–311](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/TQ55.md#L231) · [LFPRICE, L202–237](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/LFPRICE.md#L202)
- Row 1000 treats a pinned sheet. Row 1949 gives GD1 for the full Wilson law and FS for a mean of sharp-loop costs. Row 1954 checks both and gives a precise perimeter obstruction for those costs. Row 1859 specifies the ordered paths and polar map. Its check supplies absolute continuity for the hard block. I use these results with their stated domains. [Pinned sheet](gap-d2-inputs.md#L111) · [GD1](gap-wpar-fable.md#L240) · [Row 1954](gap-wpar-fable-check-astra62.md) · [Block definition](gap-weak-step2-fable.md#L49) · [Hard-block density](gap-weak-fable-check-astra62.md#L22)
- I searched the outline index, including the chunk rows and obligations, and the CA-I 4.12–4.19 index. The close source passages are GL3 on a single link, AM2 and AM4 on the positive, unshifted crossing kernel, and QC1–QC3 on the logarithmic block map. CA-I 4.18 takes Bałaban's stage theorem as an input. These give antecedents for the kernel and explain the different block map. I found no prior check of the six items in those passages. Credit for the outline and account belongs to **Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text**, at `31a47c543775`. [GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197) · [AM2–AM4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2773) · [QC1–QC3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L7963) · [CA-I 4.18](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54985)

## 1. Theorem TG and its three corollaries

**TG, §4.2 steps 1–2 — HOLDS.** Fix finite spatial volume and $y>0$. Write $\phi_{t,l}$ for the spatial link in the temporal frame, $K_{t,l}=\phi_{t,l}-\phi_{t+1,l}$ and $q(u)=1-\operatorname{Re}u=|1-u|^2/2$. Use the kernel convention $(Tf)(u)=\int T(u,v)f(v)\,dv$. For one link the sum in the two Gaussian squares with centers $u$ and $v+h$ is $2|\psi-(u+v+h)/2|^2+|u-v-h|^2/2$. The factor from integration on $\mathbb R^4$ is $(\pi/(2y))^2$. Thus, with $m=|E|$, $\kappa=(\pi/(2y))^{2m}$ and $(\tau_h f)(\psi)=f(\psi-h)$, the sign and normalization give

$$
T_h=\kappa^{-1}A^*\tau_h A,\qquad T_0=\kappa^{-1}A^*A.
$$

In fact $\|A\|_{\rm HS}^2=\kappa\int e^{-yS(u)}du<\infty$. Thus $T_0$ is positive and trace class. Its kernel is strictly positive. In the Rayleigh quotient, taking the absolute value of a real top eigenvector strictly increases the numerator if it takes both signs on sets of positive measure. A normalized top eigenvector $\Omega$ can therefore be chosen nonnegative, and the eigenvalue equation makes it strictly positive. A second real top eigenvector orthogonal to it would take both signs. This proves simplicity and $\lambda_0>0$. Gauge transforms preserve that eigenfunction by simplicity and normalization. On the midpoint space, $\|AA^*\|=\|A\|^2=\kappa\lambda_0$, even if $AA^*$ has a kernel. Also $\|A\Omega\|^2=\kappa\lambda_0$. In the product for $T$ layers there are $T$ unitaries and $T-1$ factors $AA^*$. Expanding $|K-h|^2$ identifies the normalized matrix element with $E_{\rm gs}\exp(y\langle h,K\rangle-y\|h\|^2/2)$. The norm count bounds it by one, including $T=1$. [Row 1955, L124–179](gap-gdt-fable.md#L124)

**Limit defining $E_{\rm gs}$ — HOLDS.** This strengthens the label at L146–149. Keep the spatial torus and the window length $T$ fixed. Set the window's temporal bonds to one. For a bounded residual-gauge-invariant window test $F$, let $K_F$ be the window kernel with the $T$ unshifted factors and insertion $F$, integrated over its interior slices. The bound $|K_F(u,v)|\le\|F\|_\infty T_0^T(u,v)$ makes $K_F$ bounded as an operator. Each unused temporal layer supplies a gauge average $\Pi$. The untouched layers therefore close the window with $\Pi T_0^{N-T}$, since $\Pi$ commutes with $T_0$. The finite expectation is $\operatorname{Tr}(K_F\Pi T_0^{N-T})/\operatorname{Tr}(\Pi T_0^N)$ for $N>T$. Write $P_\Omega=|\Omega\rangle\langle\Omega|$. Since $\Pi\Omega=\Omega$, the trace-norm error in $\Pi(T_0/\lambda_0)^n\to P_\Omega$ is at most $\sum_{j>0}(\lambda_j/\lambda_0)^n\to0$. The summable majorant for $n\ge1$ is $\sum_{j>0}\lambda_j/\lambda_0$. The ratio tends to $\lambda_0^{-T}\langle\Omega,K_F\Omega\rangle$, as claimed. This proof needs no gap uniform in spatial volume.

**TG1 and TG2 — HOLDS.** In TG1 use an independent real Gaussian vector of covariance $I/y$ on all four components per index. Insert $h=M^{1/2}g$ and integrate the nonnegative integrand in either order. Each eigenvalue $m$ of $M$ contributes $(1-m)^{-2}$. The log bound follows from $-\log(1-m)\le m/(1-\|M\|)$. Differentiating the linear-source TG inequality at zero from both signs gives centered chords and covariance bounded by $I/y$. At distinct endpoints, residual gauge rotations act on a single bond by all of $SO(4)$. Its cross-time covariance matrix is therefore scalar on the four components. Orthogonal component tests give zero even on that same bond. L185–188 can assert only that symmetry permits a same-bond cross-time correlation. In TG2, $2q=|\phi_{0,l}-\phi_{T,l}|^2=|\sum_t K_{t,l}|^2$. The only possibly nonzero eigenvalue of $(s/T)\mathbf1\mathbf1^t$ is $s$. Markov gives the stated tail. [L197–217](gap-gdt-fable.md#L197)

**TG3 (FS-T) — HOLDS.** Use the sharp-square cost $c_\ell(Y)$, averaged over the $\ell^4$ starts in its cell. Keep one time axis. Telescoping the spatial product and squaring gives $q(C(z))\le(\ell/2)\sum_{j<\ell}|\Delta_{\lambda_j}(z_0)|^2$. For fixed strip $(\lambda,t_0)$ each $j$ forces one start $z$ and hence one owning cell. The multiplicity in a subset $W$ is **at most** $\ell$ (exactly $\ell$ in the full marked plane). One cell has $\ell$ start times, at most $2\ell-1$ positions along the spatial row, and $\ell^2$ transverse positions. Periodic identification can reduce that count. Thus $|\mathrm{Str}(W)|\le2\ell^4|W|$. Different spatial directions use different links. Each row of $M'=\sum_\sigma\mathbf1_{I_\sigma}\mathbf1_{I_\sigma}^t$ on a given link meets at most $\ell$ intervals of length $\ell$. Symmetry and the row bound give $\|M'\|\le\ell^2$, while $\operatorname{tr}M'=\ell|\mathrm{Str}(W)|$. The coefficient after cell averaging is $1/(2\ell^2)$. Hence TG1 takes $M=sM'/\ell^2$, with norm at most $s$ and trace at most $2s\ell^3|W|$. The log moment is at most $4s\ell^3|W|/(1-s)$. At $s=1/2$ Markov gives exponent $(4\ell^3-yd/2)|W|\le-yd|W|/4$ when $\ell^3\le yd/16$. [L220–243](gap-gdt-fable.md#L220)

## 2. Lemma POLAR and Theorem BV

**POLAR(b), (c), (e) — HOLDS.** Use the coordinate-ordered positive paths of row 1859. Fine and coarse plaquettes are labelled cells. Count each occurrence of a link on a boundary, including on a short periodic side. [Row 1955, L262–314](gap-gdt-fable.md#L262)

- **(a)–(b).** Remove the last face from a strip. The two boundary products differ by one conjugated face or its inverse. Unit multiplication, inversion and conjugation preserve the chord norm. In (b), subtract the straight segment from each suffix transport $g_{j-1}$ and insert $U(\gamma_j)U(S_j)U(\gamma'_j)^{-1}$. The first difference has norm $|g_j-U(S_j)|$. The second is zero for a parallel step and is bounded by the $L$ face chords of the strip for a transverse step. The last suffix is straight, so there is no terminal error. For fixed transverse direction the step coordinates in that direction increase strictly. The $L$ offsets along each strip are distinct on the fine torus. This verifies the count even across a period. A uniform endpoint has mean offset $(L-1)/2$ in each of the three transverse directions. The mean number of faces is $3L(L-1)/2$.
- **(c)–(d), row sum.** Put $u=h_{c,y}$ and $\delta_c=\operatorname{mean}_x|h_{c,x}-u|$. Since $|W_c|\le1$, the triangle inequality gives $1-|W_c|\le|u-W_c|\le\delta_c$. For $r_c>0$, $|V_c-W_c|=1-r_c$, so $|V_c-u|\le2\delta_c$ with no factor $1/r_c$. Telescope the four factors of $V_P$ against the four straight sides. Filling the straight square contributes $L^2$ face occurrences. Each side has coefficient two times the mean strip count. The resulting geometric weights have row sum $B_L=L^2+2\cdot4\cdot3L(L-1)/2=L^2+12L(L-1)$.
- **(e)–(f), column bound.** A marked fine face belongs to at most one tiled straight square of its orientation. In the strip term choose which of its two axes is the long direction $\mu$, then choose its offset $0\le k<L$. The candidate transverse step starts at $w=z-ke_\mu$, which has one owning block. If that step occurs, the endpoint's transverse offset must strictly exceed the offset of $w$ in the step direction. This has fraction at most $(L-1)/L$. Summing over the two axes and $L$ offsets gives at most $2(L-1)$. Each coarse link has six plaquette-side incidences in four dimensions. This counts multiplicity even if opposite sides have the same link label. Including the factor two from (c) gives the upper bound $M_L=1+24(L-1)$. Equality of the maximum column sum with $M_L$ is unnecessary. Weighted Schwarz and $|1-u|^2=2q(u)$ give (f).

**BV — HOLDS.** The fine torus has even sides at least four, each divisible by $L^k$. The one-step weights depend only on geometry. For their $k$-fold matrix product $b$, positivity gives row sums $\le B_L^k$ and column sums $\le M_L^k$. The domain of iteration matters. Row 1859 proves the first polar radius is positive almost surely. The earlier check also proves that its hard image has a density, by a full-rank differential in the crossing links almost everywhere. Absolute continuity can therefore be passed through each of the finitely many steps, starting from the Wilson density. [Row 1866, L20–22](gap-weak-fable-check-astra62.md#L20)

For $\omega_p=\sum_{P\in W}b_{Pp}$ we have $\omega_p\le M_L^k$ and $\sum_p\omega_p\le B_L^k|W|$. Weighted Schwarz bounds $\sum_W q(V^{(k)}_P)$ by $B_L^k\sum_p\omega_p q(U_p)$. Take $s_k=1/[2(B_LM_L)^k]$. Then $t_p=s_k B_L^k\omega_p\le1/2$. Apply GD1 **on the original fine torus** and use $-2\log(1-t_p)\le4t_p$. The log moment is at most $4s_k B_L^{2k}|W|=2(B_L/M_L)^k|W|=c_k|W|$. Markov gives the numerator $yd-4B_L^{2k}$ with denominator $2(B_LM_L)^k$ in L322. For $L=2$ the counts are $4+24=28$ and $1+24=25$. At the **first block step** $s_1=1/(2\cdot28\cdot25)=1/1400$ and $c_1=2\cdot28/25=56/25$. The symbols $s_0,c_0$ at L336–337 name the target constants for that first step. Substitution of $k=0$ into the sequence would instead give $1/2,2$. The tail exponent is strictly negative for nonempty $W$ when $yd>4\cdot784^k$ in the dyadic case. The bare $y$ also bounds any prescribed $0<y_k\le y$ in the moment. [L316–342](gap-gdt-fable.md#L316)

The extension suggested at L348 requires a group-valued projection of the mean. Row 1866 already gives the obstruction for $SU(3)$. The matrix polar part of $(I+e^{2\pi i/3}I)/2$ has determinant $-1$. The verdict above is for $SU(2)$. [Row 1866](gap-weak-fable-check-astra62.md#L22)

## 3. TG*, the lasso and AREA-0

**TG* — HOLDS.** The bound in item 1 used only $\|\tau_h\|\le1$. Replace the $T$ translations by $T$ contractions to get L365. For a measure-preserving bijection $\Theta$, substitute $\psi=\Theta\xi$ in the shifted midpoint integral. The changed left half has exponent $-y(|\xi+H(\xi)-\phi_t|^2-|\xi-\phi_t|^2)$, which gives both signs and coefficients in TG*-shift for $H(\xi)=\Theta(\xi)-\xi$. A flow used as an example must exist and preserve measure at the chosen time. Divergence zero alone does not give global existence. For instance $\nabla(x_1x_2x_3)$ has divergence zero but on $x_1=x_2=x_3=u>0$ it gives $u'=u^2$. The contraction theorem itself assumes an actual operator. [L360–388](gap-gdt-fable.md#L360)

**Lasso identity — HOLDS.** Set $D_i=l_1\cdots l_i$, $D_0=1$. Then $D_i-D_{i-1}=D_{i-1}P_i(U_{p_i}-1)P_i^{-1}$. Sum in the given order. Left and right unit multiplication act by real orthogonal maps. Their transposes carry a test vector to one of the same length. In a weighted mean, count each traversal of a face, with its weight. The triangle inequality bounds the source on that face. The linear averaging operator of row 1949 has $\ell^2$ operator norm at most one in $D=4$, by its row and column sums. Thus a row of that operator, or of its iterates, has squared norm at most one. This applies to the specified averaged sheets. The lasso gives no domination inequality for a field-dependent source, and the iterated polar map includes normalizations. [L390–408](gap-gdt-fable.md#L390) · [Fine and coarse linear sources](gap-wpar-fable.md#L435)

**AREA-0 — HOLDS, including the printed operator order.** Write $u$ for the output configuration and $v$ for the input. For a row of $R$ distinct links let $P_j=u_1\cdots u_{j-1}$ and $Q_j=v_{j+1}\cdots v_R$. The scalar identity intended at L410 is

$$
 F(u)-F(v)=\sum_j\langle P_j^{-1}cQ_j^{-1},u_j-v_j\rangle,\qquad F(u)=\langle c,u_1\cdots u_R\rangle .
$$

Put $h_j=(a/y)P_j^{-1}cQ_j^{-1}$. Completing the squares in the conjugated kernel gives a scalar factor $\exp(a^2R|c|^2/(2y))$ times the kernel with these shifts. To propagate from $v$ to $u$, update link 1 first. Just before update $j$, the coordinates are $(u_{<j},v_j,v_{>j})$. Thus the rightmost operator acts first and the product is $G_R^{h_R}\cdots G_1^{h_1}$. For two links the intermediate state is $(u_1,v_2)$, so $h_1$ sees $v_2$ and $h_2$ sees $u_1$. This also fixes the order for noncommuting quaternion factors.

At fixed spectator coordinates, each factor is the one-link $A^*\tau_h A/\kappa_1$, with norm bounded by $\gamma_0$. Its direct integral has the same upper bound. At $S=0$ the unshifted operator is a tensor product, and the constant ground state gives equality $\lambda_0=\gamma_0^{|E|}$. Untouched links contribute one factor $\gamma_0$ each. Multiplying the one-step bound over $T$ layers telescopes the endpoint conjugations. Division by $\lambda_0^T$ proves L433. Gaussian integration gives the stated area moment for $R$ distinct spatial links. A path with repeated links would need its multiplicities in the gradient or shift cost. Restoring the spatial potential removes the tensor-product equality used here. The interacting AREA-TG estimate is a **GAP**. [L409–435](gap-gdt-fable.md#L409)

## 4. TG-inf on limits of periodic tori

Fix $y>0$. All periods tend to infinity. Supports, sources and the scale of each test stay fixed. The state $\rho$ here is any subsequential local limit of the periodic Wilson laws. Every rectangular torus has reflection symmetry in each coordinate separately. The proof can choose any one axis for time. [Row 1955, L604–660](gap-gdt-fable.md#L604)

**(a), independence of anchor — HOLDS in law.** Write $G_x=U_0(0,x)$ and use the link gauge action $u_{xz}\mapsto g_x u_{xz}g_z^{-1}$. Path cancellation gives $\phi^{(0)}=G\cdot\phi^{(1)}$. Gauge changes at slice 0 send $G$ to $gG$ and fix the *entire* field $\phi^{(1)}$, even a path read at time zero. For a finite set of sites, average this joint identity over independent Haar values $g_x$. The conditional distribution of those $G_x$ given $\phi^{(1)}$ is product Haar. This proves independence by finite marginals. Gauge changes at slice 1 act on $\phi^{(1)}$ by the same time-independent action, so this independent rotation preserves its law. Successive anchor changes give the assertion for any two slices. Translation or time reflection of the original field transports the anchor with it. Anchor independence then gives both symmetries of the framed law. The frames for a single sample are generally different. [L609–624](gap-gdt-fable.md#L609)

**(b), the two crossing layers — HOLDS.** Use anchor 0 and the reflection $\theta:t\mapsto1-t$. Write $b_h(X,Y)=E[(\theta\overline X)r_h^{(0)}Y]$, where $r_h^{(0)}=\exp(y\langle h,K_0\rangle-y\|h\|^2/2)$. On a torus of time length $2n$, the near positive-time bonds go from $0$ to $1$, the far ones from $n$ to $n+1$. Choose the far cut outside both paths to the supports. These two layers of bonds form a matching for $n\ge2$. Condition on their values. On each terminal site set $g_{\rm end}=U_e$ with $g_{\rm start}=1$. Changes of variables on the other bonds preserve product Haar. The observable in the anchor-0 frame is invariant under these gauge changes, since they fix all anchor sites. This argument applies to arbitrary local tests of the **framed** links, including a fixed vector source. The original unframed fixed-source integrand need not have that symmetry. The two sets of crossing bonds now equal one. Holonomy around the time period still resides in the interior bonds.

After this change the lower test uses only the lower half. The upper test can be anchored at slice 1 inside the upper half, since the near crossing bonds are one. Reflection identifies their two half kernels. Split each crossing chord into its two half Gaussians, using variables $\psi$ at the near cut and $\eta$ at the far cut. Denote the upper half integral for a test $X$, with its two boundary Gaussians and all its interior weights, by $B_X(\psi,\eta)$. With the same positive normalizer $D$ in all three forms, the expression on the left before taking the modulus is

$$
 D\int \overline{B_X(\psi,\eta)}\,B_Y(\psi-h,\eta)\,d\psi\,d\eta .
$$

Indeed the near exponent uses $\phi_0-\phi_1-h$, and the far exponent has zero shift. Setting $Y=X,h=0$ gives the positive form $D\|B_X\|_2^2$. Schwarz and translation invariance of $d\psi$ give $|b_h(X,Y)|^2\le b_0(X,X)b_0(Y,Y)$. The integrals for fixed tests in the original anchored variables are bounded continuous cylinder expectations. Taking their limits proves (b) for $\rho$. [L625–638](gap-gdt-fable.md#L625)

**(c), the shift and the insertion — HOLDS.** Use the positive semidefinite form in (b), quotient by its null vectors and complete. Write $\tau$ for advancing the test's time support by one. Time translation and $\theta\tau=\tau^{-1}\theta$ give symmetry of $\tau$ on the local tests. For the seminorm,

$$
 \|\tau X\|^2=\langle X,\tau^2X\rangle\le\|X\|\,\|\tau^2X\| .
$$

In particular the shift preserves null vectors. Iteration gives $\|\tau X\|\le\|X\|^{1-2^{-k}}\|X\|_\infty^{2^{-k}}$ and hence a contraction on the completion. The bound in (b) makes the shifted form vanish in either null argument. Riesz representation defines $J_h$ with $\|J_h\|\le1$ and $J_0=I$. [L640–644](gap-gdt-fable.md#L640)

**(d) and the product formula — HOLDS.** For local upper $Z$, the class of the local upper function $r_h^{(1)}\tau Z$ equals $\tau J_h[Z]$. To test this, move $\tau$ onto $X$ by symmetry, use the definition of $J_h$, then translate the expectation by one. The reflected factor returns to $\theta\overline X$ and the insertion moves from 0 to 1. This argument does not assume that $J_h[Z]$ has a local representative. Build the future factors from the right, each time using the displayed **local** representative of $\tau J_h[Z]$. The full expectation is therefore

$$
 \langle1,J_{h_0}\tau J_{h_1}\tau\cdots\tau J_{h_{T-1}}1\rangle .
$$

There are $T$ insertions and $T-1$ shifts. Their norms are at most one and $\|1\|=1$. This proves TG-inf. [L646–652](gap-gdt-fable.md#L646)

**Consequences and torus lim sup — HOLDS WITH CORRECTION for mixed orientations.** TG1, TG2 and TG3 pass with their stated constants for any single chosen time axis. In particular TG3 permits a mixture of all planes containing that axis. If $W$ needs $m$ nonempty groups with different time axes, Hölder gives, for $0<t<1/m$,

$$
 \log E_\rho \exp\!\left(ty\sum_{Y\in W}c_\ell(Y)\right)
 \le \tfrac1m\sum_{i=1}^m
       \frac{4mt\ell^3|W_i|}{1-mt}
 =\frac{4t\ell^3|W|}{1-mt}.
$$

Thus $t=1/(2m)$ gives the tail $\exp[-yd|W|/(4m)]$ under the same $\ell^3\le yd/16$. One can always group by the six unoriented planes. Hölder alone does not give the common-axis rate for an unrestricted mixture. [L654–659](gap-gdt-fable.md#L654)

For each fixed local continuous moment, every subsequential limit obeys the bound. A subsequence violating it by a fixed $\varepsilon>0$ would have a further locally convergent subsequence, by compactness, giving a contradiction. For the joint event $c_\ell(Y)\ge d$, either apply Markov to the finite-volume moments and take the lim sup, or use the closed-set upper bound for weak convergence. This proves the eventual additive-$\varepsilon$ assertion along the whole sequence. It supplies no explicit size or uniformity for growing $W,\ell,T$. For L660, a contraction on finitely many midpoint links, extended by identity on the other links, fits the same half-integral proof. Its inserted local ratio is the matrix element between the two translated Gaussians divided by their positive overlap, hence bounded and continuous on the compact endpoint fields. This gives the cylinder version of TG*. A single space $L^2$ of infinite product Lebesgue measure is not defined by the finite-volume construction.

## 5. Proposition KS

**KS — HOLDS for the stationary Kogut–Susskind diffusion**, with path traversals counted with multiplicity. Take the product of unit round metrics on $SU(2)=S^3$ and $\Gamma>0$. The Dirichlet-form coefficient in the generator gives quadratic-variation rate $1/y$ in a unit tangent direction. For an ambient coordinate it gives its tangent projection. Here $\sigma_l$ is the weighted traversal count of link $l$ and $\Gamma=\sum_l\sigma_l^2$. The observable $W$ is the convex sum of path holonomies **before** any polar normalization. [Row 1955, L664–683](gap-gdt-fable.md#L664)

The endpoint form of the Lyons–Zheng decomposition cited in row 1955 can be checked directly here. The positive ground state $\Omega$ gives stationary density $\Omega^2$ and generator $\mathcal L=(2y)^{-1}\Delta+y^{-1}\nabla\log\Omega\cdot\nabla$. On the compact product this generator is symmetric by integration by parts against $\Omega^2$. The reversed stationary process $\widehat X_s=X_{T-s}$ has the same law and generator. Put $I=\int_0^T\mathcal L F(X_s)\,ds$. Itô's formula applied in each process's own filtration gives terminal martingales

$$
 M_T=F(X_T)-F(X_0)-I,\qquad
 \widehat M_T=F(X_0)-F(X_T)-I.
$$

Their difference is twice the increment. Each bracket at $T$ is $y^{-1}\int_0^T|\nabla F(X_s)|^2ds$. Independence of the martingales is unnecessary. This derives the needed identity in this model without an external bibliographic assumption.

For $F=\langle c,W\rangle$, vary one link along a unit tangent vector. One occurrence in a path contributes a product derivative of norm one, also for an inverse. Thus the norm of the scalar differential at link $l$ is at most $|c|\sigma_l$, and $|\nabla F|^2\le|c|^2\Gamma$. The exponential martingale bound for each sign, followed by Schwarz on the two half martingales, gives

$$
 E e^{a(F(X_T)-F(X_0))}\le e^{a^2 T\Gamma|c|^2/(2y)}.
$$

For a standard $g$ in $\mathbb R^4$, use the source $\sqrt{sy/(T\Gamma)}\,g$ and integrate. The left side becomes $E\exp[sy|W(X_T)-W(X_0)|^2/(2T\Gamma)]$. The right side is $E e^{s|g|^2/2}=(1-s)^{-2}$ for $0\le s<1$. If $\Gamma=0$, all paths of positive weight have zero length and the increment vanishes. For a countable mixture with finite $\Gamma$, partial sums converge uniformly and have no larger gradient bound, so the same inequality passes to the limit.

**Reading of KS — HOLDS WITH CORRECTION.** For distinct endpoints on the usual three-dimensional spatial lattice, each endpoint star carries total traffic at least one. Schwarz on its six bonds gives $\Gamma\ge1/6$, or $\Gamma\ge1/3$ for disjoint endpoint stars. The estimate holds at every $T$. Its tail has an exponent proportional to $y/(T\Gamma)$ at fixed squared-chord threshold. A choice with $\Gamma$ bounded above independently of path length can therefore give control up to $T$ of order $y$. The estimate controls an increment of the unnormalized sum. The assertion at L697–699 that gauge invariance gives $\Gamma$ of order $1/\ell$ **FAILS as a general statement**. A single traced simple spatial square is gauge invariant and has $\sigma_l=1$ on $4\ell$ links, so $\Gamma=4\ell$. Even an equal-weight mean of the traces of two edge-disjoint squares sharing just their base site has $\Gamma=2\ell$. An upper bound of order $1/\ell$ needs a specified smearing and a traffic count. Even such an increment bound leaves the equal-time loop level open. [L685–701](gap-gdt-fable.md#L685)

## 6. Scale reach and the two-loop coefficient

**§6.3 — GAP as a universal ceiling.** The claim that every method using sharp-path frames stops after $\log_L y$ scales is **argued only**. [Row 1955, L441–454](gap-gdt-fable.md#L441)

| Observable or input | What the estimates establish at fixed $d>0$ |
|---|---|
| Iterated polar plaquette, BV | The displayed tail improves on one when $4B_L^{2k}<yd$. Its certified range has order $\log y$ at fixed $L$. The bound on moments still holds for every $k$ with its $k$-dependent constants. Reading the entire $\ell^4\lesssim y$ range in L445 as proved by BV for the polar variable **FAILS**. BV needs $\ell^{2\log_L B_L}<yd/4$, where $B_L>L^2$. |
| Mean of sharp-square costs, FS and FS-T | The stated ranges are $\ell^4\le yd/8$ and $\ell^3\le yd/16$, respectively, in their respective states. There is also a genuine obstruction for these costs. On tori with all sides at least $\max(4,2\ell)$, row 1954 gives $E c_\ell\ge1-\exp[-\ell/(1+6y)]$ from the single-link estimate of row 1145. At $\ell\ge1+6y$ this exceeds $1/2$. Since $0\le c_\ell\le2$, the chance of $c_\ell\ge1/4$ is at least $1/7$. Thus the exponentially small FS tail cannot persist there as $y$ grows. [Row 1954, sharp-loop obstruction](gap-wpar-fable-check-astra62.md#L83) · [Single-link bound](gap-solve2-astra62.md#L17) |
| Diagonal information alone, sharp-path arguments in general | Row 1949's OPT example satisfies GD1 and has coherent curvature. Row 1954 checks its polar image. That example bounds what follows from GD1 alone. It is a point mass. The Wilson sharp-loop perimeter bound treats a specific observable. Neither result excludes cancellation in a different common frame or in a polar average under the Wilson law. |
| Hamiltonian increment, KS | At bounded $\Gamma$ the exponent has scale $y/T$. This is a different dynamics and an open spatial transport. Its proved inequality gives no upper limit for other methods in the Wilson model. |

Counting $k=\log_L\ell$ gives order $\log_L y$ for lengths that are fixed powers of $y$. The stronger statement that any proof above these lengths must use the proposed class of effective actions has no proof here. The full Wilson GD-T with scale-independent positive constants, an explicit weak endpoint, and the proposed interacting return remain open.

**Two-loop remark — HOLDS WITH CORRECTION as perturbation theory.** Take $y=4/g^2$ and log length $t=\log\ell$. The pure-gauge Caswell–Jones coefficients used in the repository are $\beta_0=11/(24\pi^2)$ and $\beta_1=17/(96\pi^4)$ for $SU(2)$, with $dg/dt=\beta_0g^3+\beta_1g^5$ at two loops. These coefficients are literature inputs. Converting variables gives $dy/dt=-b-b_1/y$, where $b=8\beta_0=11/(3\pi^2)$ and $b_1=32\beta_1=17/(3\pi^4)$. Hence $\alpha=b_1/b=17/(11\pi^2)$ rounds to $0.157$ (use $157/50<\pi<355/113$ to bound it strictly between $313/2000$ and $315/2000$). [Row 1955, L97–105](gap-gdt-fable.md#L97) · [Coefficient convention and attribution](gap-zf-box-s.md#L24)

For a positive endpoint $u=y(t)$ of that **truncated** flow, integrate $du/(1+\alpha/u)=-b\,dt$. The exact relation is

$$
 u=y-bt-\alpha\log\frac{y+\alpha}{u+\alpha}.
$$

Thus the correction has the printed negative sign. Its leading weak-coupling magnitude is $\alpha\log(y/u)$. The difference of the two log terms in magnitude is bounded by $\alpha\log(1+\alpha/u)\le\alpha^2/u$ for $y\ge u$. One must identify the endpoint in this formula. Replacing $u$ by the one-loop label $y-bt$ near a fixed low endpoint is not a uniform expansion as $y\to\infty$. A direct comparison at the **same** endpoint $u$ gives fewer steps than at one loop, by the continuous step count

$$
 \frac{\alpha}{b\log L}\log\frac{y+\alpha}{u+\alpha}
 =\frac{51}{121}\log_L\frac{y+\alpha}{u+\alpha}.
$$

For $y=2^{2800}$ and $L=2$ the leading term at fixed $u$ is $2800\cdot51/121$ steps, before the endpoint term and integer rounding. The quoted hundreds of beta units and roughly a thousand steps describe that order of magnitude. This calculation supplies neither an error estimate for the physical flow at strong coupling nor a refutation of a polar-block moment bound with a one-loop label.

VERDICT: TG, its fixed-volume ground-state limit, TG1–TG3, SU(2) POLAR/BV, TG*, the lasso, AREA-0 and TG-inf hold on the domains above. Mixed orientations cost a Hölder factor. KS holds for the Hamiltonian increment. The universal scale ceiling is argued only. The two-loop coefficient is correct at a matched perturbative endpoint. All-scale Wilson GD-T remains open.
