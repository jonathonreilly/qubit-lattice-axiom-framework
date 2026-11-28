## Repo search

FINISH 1745. Laptop Codex cross-provider check of Claude Fable 5.2, row 1741, at checkout `69cbbc5bc`. Requested runner configuration `gpt-6.2-astra xhigh`. Research text only. The checks below compare the stated inequalities, their constants and their quantifiers against row 1709.

- **CITED.** Searched Markdown and TeX in `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` of the full repository (respectively `8b11ae2bb`, `f76f6c649`, `89faef229`, `1e70c7211`, `c73ad7b17`, in the five-ref order). Terms included `41[- ]squares`, `256/3`, `128/3`, `Langevin tangent`, `two.scale Poincar`, `uniform ... Langevin gap`, `conditional variance of the block force`, `Shen ... Zhu` and `conditional variance decomposition`. The fraction hits include unrelated quadrature in `NATIVE_GAUGE_TRANSFER_WILSON_SECOND_ORDER_MULTIPLIER_BOUNDED_THEOREM_NOTE_2026-09-07.md`. The targeted method search found `research/ym4d/library/out-tpi.md:543` on main. It uses the quadratic precision bound $E_k(a)\ge\|da\|^2$ for fluctuations. That operator acts on fields. Lemma T below needs a Poincaré inequality for functions of a conditional random field.
- **CITED.** On main, `research/mass-gap/library/gap-form-exercise.md:108` reports Shen, Zhu and Zhu's SU($N$) infinite-volume Poincaré inequality and exponential decay for a class of observables at $|\beta_{\rm tr}|<1/[16(d-1)]$. In row 1709's units, $d=4$ and $\beta_{\rm tr}=2/\lambda$, giving $\lambda>96$. `gap-skeleton-max.md:484` already identifies the implication from a uniform Poincaré inequality to clustering. The question for Lemma G is its finite-torus estimate with explicit rate. On PRs 10114 and 10133, `CODEX_REVIEW_SEAM.md:25,44–46` gives total covariance, including the coarse term, on a chain of normalized kernels. Lemma T additionally estimates its coarse gradient. The search gave no earlier 41-square certificate or check of this tower on those five refs.
- **CITED.** In this checkout, `gap-largen-build-astra62.md` (1709), Lemmas 1–3 and Theorem 4, supply the tangent lift, (4), the meaning of (6), and its clustering consequence. Lines 176–178 give an alternating mode with growth $64/\lambda-1$. Corollary 15 gives (18) for a prescribed balanced plane. The check in `gap-largen-build-astra62-check-opus.md` (1731) covers those inputs. Row 1732, `gap-largen-lv2-fable.md:245–257`, gives the single-plaquette identity (S1). Its check in `gap-largen-lv2-fable-check-astra62.md:121–144` (1739) proves the 60-square bound and distinguishes the coefficient count $D(e_0)=32$ from the exact zero remainder. I use both results. The LANGEVIN ladder repeats 1741's result. The named target-prior file is absent. Neither the November 8 repo digest nor the open-statement registry assigns this cross-check to another row.
- **CITED.** Sussman and Alpoge, with Claude and Codex, outline at the supplied revision `31a47c543775`. The `sa-index` chunk 01 entries at 396–413 and 687–779 distinguish exact mass preservation from a specified marginal and give $d_\eta^*d_\eta+Q^*Q\ge I$ on scalar lattice fields. The source at those lines gives a two-point example for the first distinction and a block Neumann estimate for the second. CA-III, Proposition `10.7:prop-clustering-mass-gap` at 108223ff., takes decay or a spectral hypothesis as input. The chunk files and obligations index returned no match for this Langevin tangent or the two-scale conditional Wilson gap. The quotation record `lit-balaban.md` (CMP 122b, Theorem 1) concerns ultraviolet stability under coupling hypotheses. None of these supplies the uniform conditional gap in (B1).

The line numbers below refer to `gap-largen-lv4-fable.md`. PROVED denotes a written argument. CITED identifies an input. ARGUED and GUESSED retain their research meaning. The exact pass criterion for (F1) is zero residual in every real trace coefficient, including translates and inverse-link corners.

## The square identity and the coupling window

**Lines 24–30 and 55–89. Theorem F and (F1) HOLDS — PROVED.** Write $\langle u,v\rangle=\operatorname{Re}\tau(u^*v)$. There is one diagonal second derivative per link of a plaquette and one mixed derivative, with coefficient two, per unordered pair. Their order matters. The following check uses the derivatives themselves.

- At a corner use the base at that corner. Vary the leaving link and the arriving link alone. The trace is that of $e^{s w_s}h e^{-t w_t}$. Its mixed derivative is $-\operatorname{Re}\tau(w_s h w_t)$, including when either occurrence is inverse. Thus $|P|^2=|w_s|^2+|w_t|^2$ minus twice this mixed derivative. For the arriving link alone, $\tfrac12|B|^2=|w_t|^2-\operatorname{Re}\tau(h w_t^2)$. Every link arrives once.
- The other two mixed derivatives pair opposite links. In the path order of 1709, Lemma 7, they are $\operatorname{Re}\tau(hA_i A_j)$ for $(i,j)=(1,3),(2,4)$. Expansion of $|A_i h^*+A_j|^2$ gives the two link norms minus twice this derivative. This is precisely the part of (S1) that survives as $\Pi_1,\Pi_2$. Each of the four link norms has now occurred four times, once on the diagonal and three times in pairs. This proves (I1).
- Since $P+B=w_s+w_t$, expansion gives $3|P|^2+\tfrac32|B|^2=|w_s+w_t|^2+\tfrac12|2P-B|^2$. This proves (I2) and (I3). Over all pairs of eight ends the sum of the plus-squares is $6\sum_s|w_s|^2+|\sum_s w_s|^2$. Subtract the four collinear plus-squares. The parallelogram identity gives exactly (I4). There are six faces per link and two ends per link. Summation yields $3(24E-T)-8E=64E-3T$, the bracket in (F1). There are five site squares and six squares on each of six plaquettes per site, hence 41. These identities use a positive trace to infer the inequality.

**Independent exact recomputation — HOLDS.** I expanded $6[(64/3)E-T-\mathrm{RHS}_{\rm squares}]$ on the infinite lattice modulo translates, with $\mathrm{RHS}_{\rm squares}$ the right side of (F1). I used one link word per oriented face, inserted both tangent letters in every ordered pair of its four factors, and formed the squares independently from the eight site ends. On inverse factors the insertions precede the inverse and each has a minus sign. The comparison included the wraparound corner. The five integer weights were $128,-6,-2,-1,-6$ for $E,T$, the five site squares, the 24 corner squares and the 12 opposite-pair squares. The respective counts of nonzero coefficient keys before combining were **4, 60, 28, 76, 16**. The combined residual had **zero** nonzero coefficients. Changing 128 to 127 left **four**. The reproducible expansion is below. This was a fresh Python integer calculation. No Lean kernel or compiled decision procedure checked it. The proof is the preceding trace and inner-product calculation. The formal computation remains unchecked.

**Lines 28, 65–75, 93, 103–104 and 149–156. The $Q=E$ certificate HOLDS AFTER CORRECTION of $D(e_0)$. Failure for $\lambda\le64$ HOLDS — PROVED.** Rotations of $v$ preserve its norm. The lift gives $\mathcal G_NE=-E+(4/\lambda)T$ at every $N\ge2$. This proves (F2), with $a=b=1$, $\delta=1-256/(3\lambda)>0$ and $N_0=2$. For the local version of (6), assign each face derivative to its positive face base and each end to its site. Each reassignment subtracts a translate and adds the original term. All offsets lie in $[-1,1]^4$. The form has radius zero and the certificate has radius one. As already checked in 1739, (5) defines $D(e_0)=2\cdot4\cdot2^2=32$. The *actual* remainder $\mathcal R e_0=0$ permits the sharper bound zero. At $256/3$ this certificate loses its strict margin.

On an even torus use the lower two-colour block of 1709:176–178, with identity on the other colours. On that block $U_{x,i}=(-1)^{\sum_{j<i}x_j}I_2$ and $v_{x,i}=(-1)^{\sum_jx_j}b_iX$ with $\sum b_i=0$, $b\ne0$ and $0\ne X\in\mathfrak{su}(2)$. Then $d^*dv=16v$ and $T=16E$. Thus $\mathcal G_NE/E=64/\lambda-1\ge0$, including equality at 64. A single such torus of arbitrarily large even side and an unbounded sequence of ranks refute a uniform positive margin. This obstruction concerns $Q=E$. The interval $64<\lambda\le256/3$ remains undecided by these tests. At $N=2$, $\beta=8/\lambda$ gives $\beta<3/32$ and Poincaré constant at least $(1-32\beta/3)/2$. For $U(1)$, $T=-\sum_p\cos(\arg h_p)|(dv)_p|^2\le16E$ by the lattice curl symbol, whose squared norm is bounded by $\sum_i|e^{ik_i}-1|^2\le16$. The abelian lift has no $-E$. At the identity a nonzero curl-free tangent already excludes strict contraction.

**Lines 87–99. Relaxed maximum HOLDS — PROVED. Sharpness on actual fields is GUESSED.** Put $x=\sum|B|^2/E$ for $E>0$. (I4) and the triangle inequality give $\sum|P|^2/E\ge(\sqrt8-\sqrt{x})_+^2$. For $x\le8$ the resulting bound on $T/E$ is $16+2\sqrt{8x}-3x/2$. It peaks at $x=32/9$, value $64/3$. For $x\ge8$ the bound is at most 20. Equality in this scalar relaxation imposes no lattice compatibility. When every $h=-I$, $B=0$ gives $T\le16E$ directly. A corner-only test loses compatibility: take both ends on each axis equal, two axes $+X$ and two $-X$, $|X|=1$. Choose $h=+I$ for equal signs and $-I$ for opposite signs. The corner cost is 16 against the site target 32.

The stationarity argument at line 95 **HOLDS AFTER CORRECTION** at the central sign field. A constant connection on a periodic torus need not be an infinitesimal periodic gauge transformation. For an alternating top tangent the linear variation in the link perturbation $c$ is invariant under *one*-site translations: translating the background multiplies it by flat central link signs, and translating the tangent changes its overall sign. Both leave the Hessian value invariant. Averaging reduces the first variation to constant $c$. Vary any one constant direction at a time. Its holonomies stay $-I$ exactly, so $T(t)\le16E=T(0)$ on both sides of zero. The derivative vanishes. Linearity handles the four means. This local stationarity and the reported searches on $SU(2)$ do not give the global supremum.


## The radius-one test

**Lines 31 and 108–136. (R1) and the necessary condition $\lambda>128/3$ HOLD — PROVED.** The sufficient and necessary two-sided condition for uniform positivity of this family is $12|\eta|<1$. Indeed $|C|\le12E$, and the identity field and the alternating example attain the two endpoints. Line 114's one-sided condition presumes $\eta\ge0$.

For one incidence let $g=\tau(hv^2)$, so $c=2\operatorname{Re}g$. At the distinguished link orient $h$ to end in $U_e$. Along its horizontal noise in direction $X$, $g(t)=\tau(h e^{tX/2}v^2 e^{tX/2})$. Formula (3) of 1709 therefore gives
$$
 \sum_X g''(0)=(-1/2+N^{-2})g-\tfrac12\tau(h)\tau(v^2).
$$
Each of the other three links adds $-(1-N^{-2})g$. The vertical damping adds $-g$. These are the first two terms of (R1). The fibre drift differentiates $v^2$ to $\{D_vb_e,v\}+[v^2,b_e]$. In the trace, the latter commutator and the variation $h b_e$ of $h$ leave $b_eh v^2$. Differentiation at the other three links gives the last sum with the inverse-link sign as printed.

For clarity the two tests can even be evaluated at finite rank. Use the alternating lower block at A with identity above it. Here $b=0$, $D_vb=(32/\lambda)v$ and $\operatorname{Re}\tau h=1-4/N$. At B all links are identity, $b=0$, $D_vb=-(2/\lambda)d^*dv$. Summing the six incidences per link gives
$$
 \frac{\mathcal G_N C(A)}{E}=\frac{768}{\lambda}-48-\frac{24}{N}+\frac{48}{N^2},\qquad
 \mathcal G_N C(B)=(60-48/N^2)E+(48/\lambda)\|dv\|^2 .
$$
The constants in lines 126–132 are the limits of these values. In particular the displayed A value for $\mathcal G_0 C/E$ is a limit even for the leading operator, since its unmarked trace varies with $N$. A rank-uniform strict margin requires $\eta<1/60$ at a curl-free B and
$$
 (64/\lambda)(1+12\eta)<1+48\eta
$$
at A. Positivity makes the left side positive. Thus $1+48\eta>0$, and the ratio $(1+12\eta)/(1+48\eta)$ decreases on the admissible interval. At $\eta=1/60$ it is $2/3$. This excludes equality at $128/3$ as well. There is no sufficiency claim at that number. Line 138's estimate near $84.9$ can be checked by hand. For $\eta>0$, put $y=\eta\lambda=9/50$ and $x=12-C/E$. The four staple-drift terms per incidence cost at most $8(24/\lambda)|v_e|^2$. The anticommutator costs at most $4|D_vb_e||v_e|$; the row and column sums of 1709's $J$ give $\sum_e|D_vb_e||v_e|\le48E/\lambda$. Six incidences per link give $2304E/\lambda$ in total. With $\sum_{p,e}|v_e|^2\operatorname{Re}\tau h_{p,e}\le6E$, (R1) then yields
$$
 \lambda\mathcal G_0Q_\eta/E\le-\lambda+K+2304y/\lambda,\qquad
 K=64-48y+\frac{128}{6-9y/2}.
$$
Indeed maximize $4F(x)+y(9x/2-48)$ by completing the square in $\sqrt{x}$ for $x\le8$; on $x\ge8$ its slope is $-2+9y/2<0$. Substitution gives $\lambda-K-2304y/\lambda=108223/1102875>0$ at $\lambda=85$. As a further check, it has negative sign at $84.90$ and positive sign at $84.91$. Thus the crude bound gives strict **pointwise leading drift** already at 85 for this weight. At $\lambda=85$ it even gives strict full drift for $N\ge10$: (R1) adds only $4y C/(N^2E)\le48y/N^2$ to the scaled bound, and $48y/100=54/625<108223/1102875$. This gives G3's pointwise hypothesis at those ranks. The source does not exhibit a finite square identity (6) for this weight. The arithmetic above is rational.

**Lines 43–53 and 140–156. Other two-point tests.** The radius-zero classification **HOLDS** for the stated outgoing-star support. Independent gauges at the four heads remove the $U_i$ after the four $w_i$ are fixed. The adjoint of the simple algebra $\mathfrak{su}(N)$ has one invariant real symmetric pairing up to scale (complexify to the simple adjoint module). This gives the Gram matrix in line 47. Axis permutations give $cE-\beta D_+$. Normalize $c=1$. At A the outgoing sum vanishes. The horizontal derivative of each $w_i$ is a conjugate of $[X,v_i]/2$, so (3) gives $\mathcal G_ND_+=E$. At the constant curl-free B, $\mathcal G_N w_i=-w_i$ there (half from horizontal rotation, half from fibre damping). The same quadratic noise contributes $E$, giving $\mathcal G_N D_+=-2D_++E=-7E$. Thus $\beta<1/7$ and $64/\lambda<1+\beta$ are necessary. In particular $\lambda>56$. **PROVED** for these tests.

For one edge-simple odd-area family of perimeter $s$ and $n_\gamma$ incidences per link, put $u=n_\gamma\eta$. The other-link noise in (R1) has $s-1$ summands and the self-link contribution is unchanged. Its total damping is $s+1/2-s/N^2$. The large-rank tests become $2(s+1)u<1$ and $(64/\lambda)(1+2u)<1+2su$. With ellipticity, they give $\lambda>64(s+2)/(2s+1)$ for $s>1$. This **HOLDS** for the single $s=8$ family, giving $640/17$, and the single-family bounds decrease to 32. Even-area loops have the same lower-block sign at A and B. Line 147's unrestricted mixture conclusion **FAILS** as a consequence of these tests. For perimeters 4 and 8 take incidence-weighted coefficients $u_4=-17/80,\ u_8=13/80$. Then $\sum |u_s|=3/8<1/2$ ensures ellipticity by the triangle inequality. Write $U=\sum u_s=-1/20,\ S=\sum s u_s=9/20$. At $\lambda=32$, B has $2(S+U)=4/5<1$ and A has $2(1+2U)=9/5<1+2S=19/10$. Both tests pass. This is a counterexample to the inference, without a certificate for the mixture. Row 1709, Lemma 6 tests a single marked link. Its Lemma 8 does cover A under the stated return condition; neither lemma establishes that its long loops are necessary.


## From a Langevin gap to spatial clustering

**Lines 36, 158–180. Lemma G HOLDS — PROVED.** Use the link metric $-N\operatorname{Tr}(vw)$ and row 1709, Lemma 2, **CITED**, for the original Wilson semigroup $P_t$. Let $r=d(A,B)$. Under the stationary law, condition on the starting field. The expectation of the transition covariance at time $T$ is bounded by (4). The remaining term is $\operatorname{Cov}_\mu(P_TF,P_TH)$. Integration by parts and the assumed gap give
$$
 \frac{d}{dt}\operatorname{Var}_\mu(P_t F)=-2\mu|\nabla P_tF|^2
 \le-2\gamma\operatorname{Var}_\mu(P_t F),\qquad
 \operatorname{Var}_\mu(F)\le L(F)^2/\gamma.
$$
Cauchy–Schwarz gives the second term of (G1), including its factor $e^{-2\gamma T}$. For $c_1=48e/\lambda-1/2>0$, taking $T=r/[2(c_1+\gamma)]$ gives exactly (G2). A version valid at **every** $\lambda>0$ replaces $c_1$ throughout (G2) by any positive $c\ge c_1$, for example $c=48e/\lambda$. The unqualified rate in the summary and Theorem B needs this convention at $\lambda\ge96e$.

**Lines 178–185. Corollary G3 HOLDS — PROVED under its stated enlarged-system hypotheses.** The elliptic reversible generator on the compact connected product has a smooth first nonconstant eigenfunction. The tangent identity (2) holds for any smooth log density on that product. Apply the drift inequality for $\hat Q$ along the lift, then Cauchy–Schwarz, to bound the gradient of the semigroup by $\sqrt{b/a}\,e^{-\kappa t}\|\nabla G\|_\infty$. For the eigenfunction the left side is $e^{-\hat\gamma t}\|\nabla G\|_\infty$; its gradient is nonzero somewhere. Sending $t$ to infinity gives $\hat\gamma\ge\kappa$. A function of the fine links has exactly its fine Dirichlet energy in the product metric. Apply the joint Poincaré bound to that function and then Lemma G to its Wilson marginal. Only the contraction rate needs a uniform positive lower bound in this eigenvalue argument. The range of the form can depend on the volume. The construction uses the full finite-rank generator. A leading polynomial estimate alone must first pay its remainder as in (5).

The centre test still applies at every side where one claims a rank-uniform gap. A normalized Polyakov trace $P$ has zero mean by the centre twist. Apply Poincaré to its real and imaginary parts. Each of its $M$ links has derivative norm at most $1/N$ for each part, so $\mu|P|^2\le 2M/(\gamma N^2)$. This excludes each *breaking side* from that gap claim. The definition of $L_c$ as the supremum of breaking sides does not assert that every smaller side breaks. Nor does an integrated estimate follow from deleting a rare set: the estimate must bound the term integrated over that set. The probability ascribed to the exact exceptional configurations in line 185 has no such justification; see 1739's correction to 1732:186.

## The block law, its harmonics and the two-scale bound

**Lines 37 and 187–205. The block tower HOLDS AFTER CORRECTION — PROVED with the following scope.** Let the fine side be a multiple of $L$. The straight paths have disjoint fine-link sets. Haar translation gives the same $z_a$ on every path, so integrating the whole conditional kernel gives one pointwise in $U$. Gauge transformations at endpoints conjugate the link product, and each crossing path receives exactly the centre factor of its coarse link. This proves (P1) and (P2), including the corresponding symmetries of the marginal. Lemma 1 uses smoothness; a Polyakov *bound* also needs a gap or contraction. One can normalize a kernel based on a nonunitary sum of paths by a field-dependent denominator. The advantage here is the constant denominator.

The full tower has log density, up to constants,
$$
 \Phi_0(U)+\sum_{k,c} a_k N\operatorname{Re}\operatorname{Tr}
       ((V^{(k)}_c)^*W_c(V^{(k-1)})).
$$
Its log density divided by $N^2$ is a trace polynomial with rank-free coefficients. The density is its exponential. With all the other links fixed, each occurrence of a given link in a term is single. Thus its conditional density has the single-staple form, and the splitting in 1709, Lemma 3 applies on the full product with the actual level and link labels. For a translated local representation one may use coarse cells with the finitely many link types in each cell. After integrating out earlier levels, the penultimate field conditioned only on the next level has density proportional to $\exp(\Phi_{k-1}+a_k N\sum\operatorname{Re}\operatorname{Tr}(V_c^*W_c))$. In general $\Phi_{k-1}$ has no first-harmonic restriction. At the first step the fine fluctuation law does retain it. At later steps it also holds in the full joint law when all remaining link variables are conditioned on.

**Line 203. The one-link bound (18) HOLDS on that first-harmonic domain; its verbatim path and staple extensions FAIL as deductions.** For a balanced plane fixed by the other links, the half-turn flips $D_v^2\Psi$, increases the log weight by $2D_v^2\Psi$, preserves Haar measure and maps the adverse event to a disjoint event. This gives the exact factor $(1+e^{2\alpha Nk})^{-1}$ for any staple strength. The path proof, however, selects links sharing no interaction. A block loop has $L+1$ links; two fine links sharing no plaquette can share that loop. For a one-step joint law the graph joining any two links in an interaction has degree at most $\Delta=18+L$. For fixed planes, the selection argument on that graph gives at least $(j+1)/(\Delta+1)$ independent positions on a path of length $j$ (no shared interaction, conditional on their complement), and at most $\Delta^j$ such paths from a fixed start. This supplies replacements for 19 and 18. More levels require the degree of the full interaction graph. The original constants require a separate argument.

The low-rank argument in 1709, Theorem 19, uses $N>2r$ and $\|A\|_{\rm op}\le12$; its constants depend on that bound. A new block staple may increase it. The conditional matrix result in Theorem 20 applies when $A=(3/4)I$ up to the corresponding Haar change of variables, with the stated rank and parity. Its Wilson exterior construction is specific. For example, a coarse link conditioned on its fine path has staple singular values all equal to $a$; for $a<1/2$ its single-link drift satisfies $\mathcal G_N E/E\le-1+2a<0$ at every point. Thus the expanding-plane conclusion cannot hold verbatim for every such link.

**(P5) HOLDS — PROVED.** For a coarse tangent $w$, a fine displacement $Y_e$ on the path of $c$ gives $|D_{e,Y_e}D_w\Psi|\le aN^2|Y_e||w_c|$ by trace Cauchy–Schwarz. A fine displacement of length one on that link has $N|Y_e|=1$. Square the dual norm on each link, then sum over the disjoint paths. The result is
$$
 |\nabla_U D_w\Psi|^2\le a^2 L\,N^2 E(w).
$$
There is no factor counting either colour planes or coarse links.

**Lines 207–231 and 266. Equations (H1)–(H4) HOLD — PROVED under the stated gap for the variance bound. The identification of higher harmonics with the variance FAILS.** Fix all other coarse links. Set $V(t)=V e^{tv}$ on the chosen link, $f(t)=\Phi'(V(t))$, $\psi(t)=\Psi(U,V(t))$. Write $\mathbb E_t$ and $\operatorname{Var}_t$ for the fine conditional law there. Differentiating the compact integral gives
$$
 f'=\mathbb E_t\psi',\qquad f''=\mathbb E_t\psi''+\operatorname{Var}_t(\psi').
$$
The same identities hold on a product geodesic $w$, with $\psi''$ as in (H1). For the balanced half-turn, $\psi(t+\pi)-\psi(t)=2\psi''(t)$. The exact defect for the blocked comparison is
$$
 f(t+\pi)-f(t)-2f''(t)
 =\log\mathbb E_t\exp\{2(\psi''-\mathbb E_t\psi'')\}
       -2\operatorname{Var}_t(\psi').
$$
The logarithmic term is nonnegative by Jensen. Dropping it gives (H2), an inequality. Integrating the translated density over the adverse event proves (H3). In fact its image is disjoint when $\alpha>\theta$, since the log increment changes sign at the image. The bound improves to $(1+e^{2(\alpha-\theta)Nk})^{-1}$. The conditional Poincaré inequality and (P5) give $\operatorname{Var}_t(\psi')\le a^2LNk/\gamma_f$ since $N^2|v|^2=Nk$. This proves (iv). In (H4) the mean term is at most $2aE(w)$, giving $\Lambda'\le2a+2a^2L/\gamma_f$.

There is a direct check of the failed identification within the positive Wilson law. On this circle the operator $f(t+\pi)-f(t)-2f''(t)$ kills frequencies $0,\pm1$. Its average around the circle is zero, as is the average of the Fourier projection onto higher modes. For $a>0$ and $v\ne0$, $\operatorname{Var}_t(\psi')>0$ at every $t$. Indeed the conditional density is strictly positive, the path product can take every value in $SU(N)$, and the force takes different values at $W_c=V(t)e^{\pm\pi v/2}$. The variance therefore cannot be either of these higher-mode quantities. For the simple product-Haar fine prior, independent Haar path products even give constant $\Phi'$ with positive force variance. What (H1) identifies exactly is the increase of the marginal Hessian over the conditional mean joint Hessian. (H2)–(H4) give usable bounds without identifying a Fourier coefficient.


**Lines 232–242. Lemma T HOLDS — PROVED.** The earlier soft-route check `CODEX_REVIEW_SEAM.md` on PRs 10114 and 10133, lines 25 and 44–46, already gives total covariance and its iteration for a chain of normalized kernels. In its example the conditional covariance vanishes while the total covariance is $70/27$. Use that decomposition here with both observables equal to $F(U)$. It leaves a coarse variance to estimate.

Put $g(V)=\mathbb E[F\mid V]$. The mean of the conditional variance costs at most $\gamma_f^{-1}\nu|\nabla_UF|^2$. Differentiating the normalized integral gives $D_w g=\operatorname{Cov}(F,D_w\Psi\mid V)$. For **each unit coarse tangent** the conditional Cauchy–Schwarz bound, conditional Poincaré on both factors and (P5) give
$$
 |D_wg|^2\le(a^2L/\gamma_f^2)\mathbb E[|\nabla_UF|^2\mid V].
$$
Take the supremum over unit $w$ at that $V$. This gives the full squared gradient with no dimension factor. Apply the coarse gap $\gamma'$ to $g$ and add the first cost. The result is exactly (T1). This proof accepts any smooth positive fine prior. In particular the loss of the first harmonic at an intermediate marginal leaves Lemma T intact.

**Lines 38–39, 244–271 and 328–339. Theorem B HOLDS AFTER CORRECTION — PROVED as a conditional implication.** Fix $L,n,a,\gamma_f,\kappa'>0$ as in (B1)–(B2), with integer $L\ge2,n\ge1$, and $\lambda>0$. Supply the actual marginal-pair conditional gaps at every level, uniform over the next field. At the top, (B2) is a smooth pointwise drift inequality for the **full** generator. A polynomial certificate with controlled remainder can imply it. For $Q'=E$ the full drift is exactly
$$
 \mathcal G^{(n)}_N E=-E+(2/N^2)D_w^2\Phi_n .
$$
Thus $\Lambda_n<1$ gives $\kappa'=(1-\Lambda_n)/2$. That curvature test remains meaningful for a nonpolynomial $\Phi_n$. It does not itself exhibit a finite trace-polynomial identity of the kind defined in 1709 (6).

Write $C_k$ for the inverse optimal Poincaré gap at level $k$. The G3 eigenfunction argument gives $C_n\le1/\kappa'$. Lemma T gives $C_{k-1}\le1/\gamma_f+\theta C_k$, $\theta=a^2 L/\gamma_f^2$. Hence
$$
 C_0\le \gamma_*^{-1}=\gamma_f^{-1}\sum_{j=0}^{n-1}\theta^j+
                 \theta^n/\kappa'.
$$
For every compatible fine cube $M=L^n M'\ge3$ one obtains
$$
 |\operatorname{Cov}_\mu(F,H)|\le(c^{-1}+\gamma_*^{-1}) L(F)L(H)
             e^{-\gamma_*d(A,B)/(c+\gamma_*)},
 \qquad c=48e/\lambda ,
$$
or the printed $c=c_1$ whenever $c_1>0$. The gaps and upper bound on $a$, and $n,L$, must give constants uniform in $M'$ and $N\ge N_0$. If $n$ varies with volume, the displayed inverse bound grows as $\theta^n$ only when $\theta>1$; it grows linearly at $\theta=1$ and stays bounded for $\theta<1$. The rate has the corresponding behavior for fixed positive $c$. The theorem covers the divisible tori, and their periodic weak limits for smooth cylinder tests at fixed rank. Row 1709 asks for **every** $M\ge3$. Infinitely many large tori have incompatible side. An all-volume version needs a blocking or comparison estimate for them. A physical transfer-gap application on cylinders also needs bounds in the corresponding space and time geometries.

**Soft kernels, lines 39 and 258–266. The displayed lower bound HOLDS; the unconditional $a<1/2$ assertion FAILS as an inference — PROVED.** Write $x=a^2L/\gamma_f$. The H4 estimate certifies $\Lambda'<1$ if $2a+2x<1$. In that case $\kappa'=(1-2a-2x)/2$ is an allowed lower bound for the top gap. Substitution into (T1) gives $\gamma_f(1-2a-2x)/(1-2a)\le\gamma_f$, as printed. The condition $a<1/2$ alone controls only the direct curvature. At $a=0$ the top law is Haar and the fluctuation law is the original fine law.

For example, a kernel-only bound fails in the class of smooth priors allowed in Lemma T. At even $N$ take $v=i\,\mathrm{diag}(I_{N/2},-I_{N/2})$. Give one path product a smooth prior approaching equal masses at $+v,-v\in SU(N)$ (a mixture of two smooth positive concentrated densities, pulled back by the product). Other disjoint paths can have Haar priors. At $V=I$ the two limiting weights are equal, $\psi''=0$ on them and $\psi'=\pm aN^2$. Thus $(2/N^2)D_v^2\Phi'/E(v)$ tends to $2a^2N^2$. For any fixed $0<a<1/2$ choose an even $N$ making this greater than one, then a smooth approximation preserving the strict sign. This example tests the kernel argument. The claimed uniform threshold for the Wilson prior would need further Wilson input. The Gaussian one-variable calculation in line 262 is algebraically correct. The claim about typical backgrounds and the suggested error of order $p$ are **GUESSED** in the Wilson application. Equation (B2) takes a supremum, and the variance proof also needs control of coarse derivatives on the bad backgrounds.

**Group and ladder conclusions.** For $U(1)$, conditional variance decomposition and locality still give the implication from uniform gaps. Use the abelian metric and omit the $SU(N)$ Ricci damping. A periodic one-link log density has nonnegative second derivative somewhere, so the $Q'=E$ strict drift test fails. Masslessness of the top marginal of *every* finite tower does not follow: failure of a conjunction leaves open which gap fails. The integration and Cauchy–Schwarz proof of T works on other compact groups with their chosen metric and the corresponding mixed-derivative bound. The balanced-plane half-turn requires the group and tangent specified in H2. For $SU(2)$ all finite-rank gap implications apply. In H3 with $N=k=2$ the displayed exponential is $e^{-8(\alpha-\theta)}$. The $e^{-4(\alpha-\theta)}$ at line 271 is a weaker bound. The strong-coupling base at $\beta<3/32$ survives. Both the uniform fluctuation gap and the top drift margin for a useful tower at order-one $\lambda$ remain open. The suggested ladder entries and the author's floating searches at lines 273–339 confer no further claim.

## Reproduce the exact coefficient check

The following is the integer expansion used above. Run it with `python3 -I -B`. It uses no packages outside the standard library. A key is a real cyclic trace word modulo a common lattice translation. All words compared have exactly two skew letters, so the adjoint of a whole word has positive sign. The star on each individual summand of a square still carries its own sign. The calculation visits six faces and 16 ordered Hessian insertions per face. Its size is independent of the rank and volume.

```python
from collections import Counter
from itertools import combinations

origin = (0, 0, 0, 0)
def move(x, i, n=1):
    return tuple(t + (n if j == i else 0) for j, t in enumerate(x))

# Each word is a tuple of (link base, axis, kind). +/-1 are U and U*, 0 is v.
def star(w):
    return (-1)**sum(k == 0 for _, _, k in w), tuple((x,i,-k) for x,i,k in reversed(w))

def trace_key(w):
    reduced = []
    for x,i,k in w:
        if k and reduced and reduced[-1] == (x,i,-k):
            reduced.pop()
        else:
            reduced.append((x,i,k))
    while len(reduced)>1:
        x,i,k = reduced[0]
        if not k or reduced[-1] != (x,i,-k):
            break
        reduced = reduced[1:-1]
    reduced = tuple(reduced)
    sign, adj = star(reduced)
    assert sign == 1 and sum(k == 0 for _,_,k in reduced) == 2
    keys = []
    for seq in (reduced, adj):
        for j in range(len(seq)):
            q = seq[j:]+seq[:j]
            base = q[0][0]
            keys.append(tuple((tuple(a-b for a,b in zip(x,base)),i,k) for x,i,k in q))
    return min(keys)

def square(target, weight, terms):
    for a,u in terms:
        sign, adj = star(u)
        for b,v in terms:
            target[trace_key(adj+v)] += weight*a*b*sign

def end(x,i,forward):
    if forward:
        return 1, ((x,i,1),(x,i,0),(x,i,-1))
    return -1, ((move(x,i,-1),i,0),)

energy, hess, sites, corners, opposite = (Counter() for _ in range(5))
ends = []
for i in range(4):
    square(energy, 1, [(1, ((origin,i,0),))])
    p, m = end(origin,i,True), end(origin,i,False)
    ends += [p,m]
    square(sites, 1, [p,(-m[0],m[1])])
square(sites, 1, ends)

for i,j in combinations(range(4),2):
    # Walk around the face, making the signed geodesic insertions from the edges.
    step = [(i,1),(j,1),(i,-1),(j,-1)]
    x = origin
    edges, starts = [], []
    for axis,orient in step:
        starts.append(x)
        y = move(x,axis,orient)
        edges.append((x if orient==1 else y,axis,orient))
        x = y
    h = tuple(edges)
    def derivative_word(marks):
        out = ()
        for r,(x,ax,k) in enumerate(edges):
            u = ((x,ax,k),)
            ins = ((x,ax,0),)*marks.count(r)
            out += u+ins if k==1 else ins+u
        return out
    transported = []
    for r,(x,ax,k) in enumerate(edges):
        for t in range(4):
            hess[trace_key(derivative_word((r,t)))] += k*edges[t][2]
        # h^{-1} times the single-insertion word is the right-frame tangent.
        transported.append((k, star(h)[1]+derivative_word((r,))))
        a,sg = step[r]
        b,prev = step[r-1]
        s,ws = end(starts[r],a,sg==1)
        t,wt = end(starts[r],b,prev==-1)
        hc = h[r:]+h[:r]
        # 2P-B = 2 w_s - w_t - 3 h_corner w_t.
        square(corners, 1, [(2*s,ws),(-t,wt),(-3*t,hc+wt)])
    for r,t in [(0,2),(1,3)]:
        a,u = transported[r]
        b,v = transported[t]
        square(opposite, 1, [(a,u+star(h)[1]),(b,v)])

def residual(weights):
    z = Counter()
    for w,part in zip(weights,(energy,hess,sites,corners,opposite)):
        for key,k in part.items():
            z[key] += w*k
    return {k:v for k,v in z.items() if v}
print("Nonzero keys in E,T,site,corner,opposite:",*[sum(v!=0 for v in p.values()) for p in (energy,hess,sites,corners,opposite)])
print("Nonzero residual coefficients:",len(residual((128,-6,-2,-1,-6))))
assert not residual((128,-6,-2,-1,-6))
print("Control changing 128 to 127:",len(residual((127,-6,-2,-1,-6))))
```

## Verdicts

| Row 1741 item | Verdict |
|---|---|
| (F1), 41 squares, and failure of $Q=E$ at and below 64 | HOLDS |
| (F2) above $256/3$, with exact remainder zero and $D(e_0)=32$ | HOLDS AFTER CORRECTION |
| Necessary $128/3$ threshold for the radius-one family | HOLDS |
| Lemma G, (G2) in its stated range, and Corollary G3 | HOLDS |
| Full block tower and the claimed one-link transfers | HOLDS AFTER CORRECTION |
| Lemma H, (H1)–(H4) | HOLDS |
| Higher harmonics equal the conditional variance | FAILS |
| Lemma T with the specified mixed derivative bound | HOLDS |
| Theorem B on compatible tori with a positive locality constant | HOLDS AFTER CORRECTION |

RESULT: The 41-square identity HOLDS, with zero residual in independent integer code and a hand proof. Q=E works for lambda > 256/3 and fails for lambda <= 64. The radius-one family requires lambda > 128/3 and has strict pointwise drift at lambda = 85 for N >= 10. Lemmas G and T HOLD. The tower and Theorem B HOLD AFTER CORRECTION on compatible tori under both gap inputs. The identification of higher harmonics with conditional variance FAILS. The order-one gap remains open.
