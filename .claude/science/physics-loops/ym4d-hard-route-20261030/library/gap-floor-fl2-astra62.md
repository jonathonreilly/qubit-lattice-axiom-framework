# Repo search

**CITED.** The lane is at `c450db370`. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included the two FLOOR row names, “parametric weak-coupling block step”, “first nonlinear coefficient”, “single-step sign”, “bounded finite parts”, “quartic plaquette”, “fourth jet” and “plaquette tadpole”. The direct name search found only unrelated FL2-prefixed labels in `DICT55.md`. The broader searches were capped. The target-specific prior file is absent. The registry's R12 concerns a carry on the bare trajectory. It has no FL2 assignment. [Lead's prior search, §12](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

| Relevant hit | Statement and scope |
|---|---|
| Main and PR 10141, `research/ym4d/library/in1.md` 372–387 and `tp1.md` 211–240 | A formed prefix obeys drift bounds with an additive offset of twice the finite-part bound. The proof leaves the sign of a single increment open. PR 10141, `fp1.md` 142–168, equates two flat fibre minima by a gauge gradient and bounds the curvature cost between 1 and 256 times the coarse cost. This is a quadratic comparison. |
| PRs 10114 and 10133, `ym4d-proof/REVIEW_UNIFORM_ONE_LOOP_COUPLING_ASTRA.md` 39–45, 278–295 | The accumulated one-loop coefficient for an odd-side paired contour mean is $\beta_0 n\log L+a_n-a_0$ with bounded finite parts. This leaves a finite part at one step. The paired contour kernel differs from the straight transporter here. |
| Same soft route, `DETERMINANT_SIGN_ASTRA.md` 3–17, 43–73 | The bare coefficient splits as $N^2 C_L(\kappa)-B_L(\kappa)$. This note signs a scalar term on an interval. Its paired mean has $24L^4$ contour words. |
| Same PRs, `CHARGED_DETERMINANT_SIGN_ASTRA.md` 3–21, 538–571 | The authors propose $b_N\le-N^2$ for $0<\kappa\le\kappa_{\rm sign}(L)$ in their conventions. Their interval uses a finite integral and other bounds for that same odd-side paired mean. The source labels this a proposal for a fresh check. Its hypotheses do not give a finite-coupling return for the straight block. |
| Lane rows 1479 and 1483, Theorem SL | For the normalized contour mean, changing the normalized plaquette loss from $s$ to $s+\gamma s^2$ changes the one-loop Hessian on a one-colour test by $5\gamma\sum_p g_p\phi_p^2$. The result excludes a family containing that whole ray. Its U(1) calculation retains a contour-normalization term. I use its quartic contraction below. [Calculation](gap-k2-signed-readout-fable.md) · [Check and correction](gap-k2-signed-readout-check-astra62.md) |
| Lane rows 1751 and 1754 | Row 1751, §3.3, asks for return on a ball of actions with a connected $C^2$ remainder. Row 1754, (1)–(8b), gives the straight-path Hessian, its tree response and the Wick formula at a fixed torus. Its (9)–(10) already restrict iteration. This note tests one application on the stated norm. [Band](gap-cont-ct4-fable.md) · [First step](gap-floor-fl1-astra62.md) |

The five-ref searches for a high-spin quartic or fourth-derivative obstruction, and for a blocked helicity-modulus bound, returned no relevant result. The lane search located the one-link law used below. [One-link calculation](gap-vmf-lip.md)

## FL2 result

**PROVED for the band in row 1751 when it gives positive $C^2$ room about Wilson.** No finite $y_a$ can make the first nonlinear coefficient have one sign throughout this band. The witnesses have exactly the Wilson input Hessian. Their distance from Wilson in the stated norm tends to zero. The gap between their output coefficients grows without bound in one step. For the account's regular hard block, equation (12) gives this gap in closed form.

**At the bare SU(2) action itself**, the straight-block coefficient has a bulk limit and an explicit two-sided magnitude bound. Its sign remains open. On compact U(1) the corresponding bare decrement lies between $15/256$ and $1/16$ at one loop. The account's analytic class and a restriction to the reached Wilson actions both impose more than the real norm used in the counterexample.

The saved plan was to check prior work, identify both block maps in the source, test the first nonlinear term on the proposed class, and compare the result on U(1).

## Which Wilson step

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, use Tadeusz Bałaban's method. At revision `31a47c543775`, outline QC3 (7957–7987) averages logarithms of transports over a block. CA-I 786–842 defines the hard push-forward. Its straight-path fallback applies on an exceptional set. CA-I 3901–3929 cites the partial-sum bound. Its small-field theorem at 4136–4207 imports an analytic class and coupling ceilings from CMP 109 and 116. CA-II 27042–27118 assumes the flow and one-loop lemma, gives a cumulative estimate and expressly leaves individual signs open. CA-III 36809–36829 gives convergence at rate $C_D L^{-\theta l/8}/(1-L^{-\theta/8})$ under its stationarity and offset hypotheses. Outline B3 (3986–4004), RF10 (20348–20363) and RF23 (20760–20779) specify the lattice trace, error and formation obligations. These statements do not specify a numerical sufficient ceiling for the dyadic kernel. The SU($N$) coefficient cited there has $N\ge2$. The U(1) comparison below uses its own plaquette law. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md) · [Account index](sa-index/ca-full/README.md) · [Bałaban source record, §3](lit-balaban.md)

For row 1754 take the dyadic straight product $W_c$ of the two fine links on coarse edge $c$. Up to its field-independent normalization, the negative coarse log density is

$$
-\log\int \exp\!\left[-\beta S(U)+\alpha\beta\sum_c
\operatorname{Re}(V_c^*W_c(U))\right]\,dU,\qquad \beta=4y,\quad\alpha>0 .
$$

Let $H$ be its Hessian at $V=1$. Use the unit transverse wave $b_q$ on direction-2 links, in a single colour, with momentum $q$ in direction 1. For $q\ne0$ put $w=4\sin^2(q/2)$ and $Y(q)=(b_q^*Hb_q-b_0^*Hb_0)/(4w)$. The bare Wilson Hessian gives $Y(q)=y$ on the input lattice. The same conventions apply on the circle.

## A one-step obstruction at the Wilson action

**PROVED by hand.** Fix $\alpha>0$ and $\kappa>0$. Row 1751's rooted norm is $\|R\|_\kappa=\sup_e\sum_{X\ni e}e^{\kappa|X|}\|R_X\|_{C^2}$ over connected supports. In every positive-radius ball of normalized actions about Wilson, even among shapes with its exact input Hessian, the ordered coefficient is unbounded in both directions. To define that coefficient for a shape $S$, hold $S$, the torus and $q$ fixed, scale the loss to $\tau S$ and the pin strength to $\alpha\tau$, and take the term of order $\tau^0$ as $\tau\to\infty$. Next take the bulk and axial low-momentum limits. Multiplying a shape by a specified $\beta$ tests its membership in an absolute log-density ball at that coupling. Equation (17) and the paragraph after it deal separately with finite-coupling uniform errors.

**The two input actions.** Write $s_p=1-\operatorname{Re}U_p$, with unit quaternions for SU(2) and unit complex numbers for U(1). For an integer $m\ge2$ set

$$
r_m(s)=\frac{m s^2}{1+m^2s},\qquad
S_m^\pm=\sum_p\big(s_p\pm r_m(s_p)\big),\qquad S_W=\sum_p s_p . \tag{1}
$$

Use the density $\exp(-\beta S)$ and the same kernel for both signs. The actions are real analytic, local, gauge invariant and hypercubic invariant. They satisfy $(1-1/m)S_W\le S_m^\pm\le(1+1/m)S_W$. They have the same flat minima, quadratic and cubic terms. Thus they have the same bare readout $y$. These properties also hold for the cosine action on U(1).

On one plaquette, $0\le s\le2$, $\|\nabla s\|\le2$, $\|\nabla s\|^2=4(2s-s^2)\le8s$, and $\|D^2s\|\le4$. Each of the four link maps with the other links fixed is an isometry of the sphere. Along a product geodesic of unit speed the second derivative of the ordered product has norm at most $(\sum_{e\in p}|v_e|)^2\le4$. Direct differentiation gives

$$
0\le r_m\le 2/m,\quad
r_m'=\frac{1-(1+m^2s)^{-2}}m,\quad r_m''=\frac{2m}{(1+m^2s)^3}.
$$

The product rule gives $\|D^2 r_m(s_p)\|\le20/m$. Value, gradient and Hessian together cost at most $24/m$. A fine link belongs to six plaquettes and a plaquette has four links. In log-density units the rooted norm therefore obeys

$$
\|\beta(S_m^\pm-S_W)\|_\kappa\le 144\,\beta e^{4\kappa}/m . \tag{2}
$$

This proves membership in every positive-radius ball centred at Wilson at each fixed $\beta$ for large enough $m$. In normalized action units the factor $\beta$ drops out. The quartic coefficient of the loss on writing $U_e=\exp(v t_e)$ changes by $\pm(m/4)\sum_p |(dt)_p|^4$. Indeed $s_p=v^2|(dt)_p|^2/2+O(v^3)$ and $r_m(s)=m s^2+O_m(s^3)$. Both group laws give the same scalar formula.

**The response to this change.** Take coarse periods at least three. Use a tree in each dyadic cell, rooted at its coarse site. For one colour let $D$ be the fine plaquette curl, let $Q$ sum the two successive fine links on each path, and use counting inner products. On the tree slice set

$$
K=D^*D+\alpha Q^*Q,\quad C=K^{-1},\quad
F=\alpha C Q^*,\quad g_p=(D C D^*)_{pp}.
$$

Row 1754 proves positivity of $K$ there. A change by a gradient vanishing at the roots preserves $D$ and $Q$. The sandwich $DCD^*$ and the lifted curl $DF$ are independent of tree choice. Let $b$ be a unit coarse wave in link direction 2 with momentum $q$ in direction 1. Write $w=4\sin^2(q/2)$. Let $J_S(q)$ be the order-one part of the output readout $Y(q)$ of row 1754, (2), with input shape $S$. All the following finite-volume identities use this normalization.

For a plaquette loss $f(s)=s+\gamma s^2+O(s^3)$ with the same isolated pinned minimum on the slice, the quartic term changes by $(\gamma/4)\sum_p |(Dt)_p|^4$ and all lower terms agree. Thus

$$
J_f(q)-J_W(q)=
  \frac{(n+2)\gamma}{4w}\sum_p g_p |(DFb)_p|^2,
  \qquad \gamma=\pm m\ \text{in (1)},\qquad
  n=3\ \text{for SU(2)},\quad n=1\ \text{for U(1)} . \tag{3}
$$

To prove (3), use the centred Gaussian in (8a) of row 1754. The change of its order-two density correction is minus the change of the quartic loss. For $L_c=(Qt)_c$ in the test colour and $Z=(Dt)_p$ in all colours, integrate by parts twice. If $\ell_c=(QCD^*)_{cp}$, then

$$
\operatorname{Cov}(L_c L_e,|Z|^4)
=\ell_c\overline{\ell_e}\,\mathbb E[\partial_1^2|Z|^4]
=4(n+2)g_p\,\ell_c\overline{\ell_e}.
$$

The underlying bond entries are real. Complex conjugation records the Hermitian pairing for the Fourier test. The minus sign cancels the minus covariance in the Hessian of the negative log density. The diagonal cosine term cancels in the subtraction at $q=0$. At zero momentum a constant fine field fits the coarse field with zero curl and zero pin cost, so $DFb_0=0$. These facts give (3), including the factor $1/4$ that converts $\beta$ to $y$. Equation (1) preserves the unique pinned minimum on the tree slice. For each fixed $m$ the same finite-dimensional Laplace expansion used in (8a) therefore applies. No limit uniform in $m$ has been used. The contraction is the one in row 1483, Theorem SL. The lift, pin and inputs here are those of the straight-path block.

**A lower bound that survives the momentum limit.** For every fine plaquette on these tori,

$$
\frac16\le g_p\le1 . \tag{4}
$$

Indeed $g_p=\sup_A |(DA)_p|^2/(\|DA\|^2+\alpha\|QA\|^2)$ over nonzero denominators. Two opposite parallel edges of the plaquette lie one site apart in a transverse coordinate. At least one lies off all straight coarse paths, which have even transverse coordinates. Put unit field on this edge alone. Its pin is zero and its curl has six unit entries. Projecting to the tree slice by a root-fixed gradient preserves both tests. The upper bound follows from $|(DA)_p|^2\le\|DA\|^2$. This proof applies in one colour to both groups.

Row 1754, (5), gives $h=h_\alpha(w)=(\alpha^{-1}+1/w+6/(32+w)+5/(96+w))^{-1}$ on this wave. Minimization gives $\alpha(b-QFb)=h b$. Substitution in the minimum gives the exact fine curl energy

$$
\|DFb\|^2=h(1-h/\alpha),\qquad
\lim_{q\to0}\frac{h(1-h/\alpha)}w=1. \tag{5}
$$

The limit follows from the printed rational function and holds on every sequence of compatible momenta. In particular the signed change in (3), divided by $\gamma$, has lower limit at least $(n+2)/24$ and upper limit at most $(n+2)/4$. The two shapes in (1) exceed the width of any prescribed interval because their separation is at least $2m(n+2)/24$ in the limit. The norm distance of each from Wilson tends to zero. This comparison cancels the unknown charged Wilson term exactly. The U(1) twin has $3$ in place of $5$ and the same failure. The mechanism concerns fourth derivatives in a real $C^2$ ball.

## The coefficient at the bare Wilson input

**PROVED.** For the straight kernel, the Wilson Gaussian coefficient in (8b) of row 1754 has a bulk limit with an explicit absolute bound. This answers its limit-existence question at this order. The limit of the interacting law at fixed coupling is a separate question.

Use the increasing-coordinate tree from $2x$ to each corner of $2x+\{0,1\}^4$. The field on its 15 bonds is zero. Each other fine link in that cell equals a sum of at most six fine curls with signs, plus at most one straight coarse sum $QA$. For an internal link, compare the tree path followed by that link with the tree path to its tip. Moving the last step into its ordered position uses at most three exchanges of adjacent steps. For a crossing in direction $\mu$, move the two $\mu$ steps to the front of the path. Each of the at most three other steps is crossed at most twice. After the straight pair, the ordered path is the tree path in the next cell. Each exchange contributes one plaquette. All plaquette base points lie in $2x+[0,2]^4$.

Squaring costs at most 7. A plaquette can be read from at most 16 cells, in at most 64 oriented-link formulas per cell, at most six times in each. A given coarse sum can be read by eight crossing links. Thus

$$
\|A\|^2\le43008\|DA\|^2+56\|QA\|^2,\qquad
\lambda I\le K\le M I,\quad
\lambda=\min(1/43008,\alpha/56),\quad M=24+2\alpha. \tag{6}
$$

For the upper bound each curl uses four links, each link enters six curls, and distinct straight paths use disjoint links. $K$ has range one in cell sup distance. In the Neumann series $K^{-1}=M^{-1}\sum_{j\ge0}(I-K/M)^j$ terms of order less than the cell distance $d$ vanish in that matrix element. The sum of the remaining norms is at most $e^{-td}/\lambda$, $t=\lambda/M$. This also proves convergence of each fixed matrix entry on growing tori. Any fixed finite power agrees with the infinite-lattice power once its paths fit, and the geometric tail is uniform. These arguments apply colour by colour to both groups.

**PROVED for the interacting SU(2) law at $V=1$.** The same constants bound the real loss on the entire tree slice. Put $s(U)=1-\operatorname{Re}U$ and $S_\alpha=S_W+\alpha\sum_c s(W_c)$. Then

$$
\lambda\sum_{e\ {\rm free}}s(U_e)\ \le\ S_\alpha(U)\
\le M\sum_{e\ {\rm free}}s(U_e).
$$

In the word for a free link, exchanging two adjacent steps inserts one conjugated plaquette. The paths used in (6) therefore give the same bounds for chord distances to one, by the triangle inequality and invariance of the distance under translations on the group. Squaring uses $\|1-U\|^2=2s(U)$. The direct plaquette and pin words give the upper bound. This argument also holds on the circle.

Here is a finite-coupling consequence for the genuine conditioned Wilson measure. Let $n=3$ or $1$ and $z(t)=\int e^{-t s(U)}\,dU$. Root fixing leaves product Haar measure on $49N_c$ links. The two bounds on $S_\alpha$ trap its partition function between $z(\beta M)^{49N_c}$ and $z(\beta\lambda)^{49N_c}$. The mean of $S_\alpha$ decreases with $\beta$ since its derivative is minus the variance. Comparing $\beta/2$ with $\beta$ gives, for $\beta M\ge1$,

$$
\frac{\langle S_\alpha\rangle_\beta}{49N_c}
\le\frac{2}{\beta}
\log\!\left[16n\,2^n (2M/\lambda)^{n/2}\right].
$$

Indeed the radial density is $c_n\sin^{n-1}\theta\,d\theta$ on $[0,\pi]$. For the upper integral, $1-\cos\theta\ge\theta^2/8$ and $\sin\theta\le\theta$ give $z(t)\le16c_n t^{-n/2}$ by a Gaussian integral. For the lower integral, restrict to $\theta\le t^{-1/2}$ at $t\ge1$. There $\sin\theta\ge\theta/2$ and $t(1-\cos\theta)\le1/2$, giving $z(t)\ge c_n t^{-n/2}/(n2^n)$. Every fine plaquette has $N_c$ cell translates of the same mean. For $\alpha=1$ the logarithm is below $42$ for either group, since $2M/\lambda<2^{22}$ and $16n2^n<2^9$. Hence $\langle1-\operatorname{Re}U_p\rangle_\beta\le4116/\beta$ at every plaquette, uniformly in the torus. This controls a local mean. The signed second spatial moment of a connected covariance in (8b) still requires more information.

The following constants give an explicit size for the perturbation in (1).

$$
A=(164+4\alpha)12^4,\qquad
K_B=10000\,A^4(9/\lambda)^4 t^{-2}(1+16/t)^{12},
\qquad D_\alpha=\alpha^2 K_B/8 . \tag{7}
$$

Then $\sum_z |z_1|^2|B_{0z}|\le K_B$ for the bare Wilson action on every torus, using shortest representatives. To see this, each straight path starts with a tree link. Its colour insertion has a linear term $L$ and a cubic term $N$ with zero quadratic term. In quaternion coordinates these are $t_e^1$ and $-|t_e|^2t_e^1/6$ on its crossing link. In circle coordinates use the same formulas with one component. The connected Gaussian moments for $B$ are the two terms with $N,L$, minus the term with $L,L,S_4+H_2$, plus half the term with $L,L,S_3,S_3$. Here $H_2=\sum_e|t_e|^2/3$ for the SU(2) Haar volume and $H_2=0$ for the circle. Differentiating the logarithm of the Gaussian generating integral gives these terms. Products on disconnected sets of vertices cancel in the logarithm, by grouping Wick pairings by their connected components.

Anchor each local polynomial at its cell. The sum of absolute monomial coefficients for each vertex type in a cell is at most $A$. Indeed there are 96 plaquettes, four pins and at most 64 link volume factors. In a product of four exponentials, the degree-$j$ coefficient has absolute coefficient sum at most $12^j/j!$ for $j\le4$, by the exponential series with at most three components per link. Multiplying quaternion basis elements gives a signed basis element. Each pin carries the extra factor $\alpha$. All legs lie within one cell of the anchor. A Wick line between anchors $x,x'$ thus costs at most $(9/\lambda)e^{-t d(x,x')}$, by (6) and $e^{2t}\le9$. There are at most eight legs, 105 pairings, four lines and four vertices in a term. Retain the exponent on any spanning tree of a connected pairing. Its length $l$ dominates $|z_1|$, and $l^2 e^{-tl/2}\le8/t^2$. Sum the other half of the exponential from the leaves to the root. Each of at most three sums costs at most

$$
\sum_{v\in\mathbb Z^4}e^{-t|v|_\infty/2}
\le \left(1+\frac{2}{e^{t/8}-1}\right)^4
\le(1+16/t)^4.
$$

The sum of the absolute prefactors of the four terms is $7/2$. These bounds give (7). They also give uniform spatial tails. For a tree longer than $R$, spend one further quarter of its exponential to get $e^{-tR/4}$ and sum with $t/4$ in place of $t/2$. Fixed entries converge by (6). Termwise convergence followed by this tail bound gives a common infinite-lattice $B_{0z}$. Finally $(1-\cos(qz_1))/w\to z_1^2/2$ and is bounded by $z_1^2/2$ on the torus. Hence

$$
J_W=\lim_{\Lambda\uparrow\mathbb Z^4,\,q\to0}J_W(q)
    =\frac{\alpha^2}{8}\sum_z z_1^2 B_{0z},\qquad |J_W|\le D_\alpha . \tag{8}
$$

**PROVED error bound for a finite sign test.** For rational $\alpha$, replace every Wick covariance by the first $j+1$ Neumann terms in (6), through power $j$. Call the sum in (8) with that substitution $J^{[j]}$. It is rational. The omitted entry at cell distance $d$ costs at most $\lambda^{-1}e^{-t\max(j+1,d)}$, hence at most $\lambda^{-1}e^{-t(j+1)/2}e^{-td/2}$. Telescope the product of at most four lines and repeat the spanning-tree sum with rate $t/2$. With $K_B(u)=10000 A^4(9/\lambda)^4 u^{-2}(1+16/u)^{12}$ this gives

$$
|J^{[j]}-J_W|\ \le\ (\alpha^2/2)K_B(t/2)e^{-t(j+1)/2}.
$$

Each retained line has range $j$. All vertex anchors in a connected term lie within $3(j+2)$ of its root. Thus a finite rational calculation with those anchors and finite walk powers suffices. For example at $\alpha=1$ take $j=2^{32}$. Here $1/t=43008\cdot26<2^{21}$, $A<2^{22}$, $9/\lambda<2^{19}$ and $1+32/t<2^{26}$. The prefactor is less than $2^{534}$, whereas $t(j+1)/2>1024$. Since $e>2$, the error is below $2^{-490}$. The direct four-dimensional anchor box alone has $(6j+13)^4$ sites. A direct implementation can pad this box by $j+1$ cells on each side for the walks. Evaluation and a Lean check of a rational sign certificate are open. A value outside the stated error interval about zero would certify the sign. The truncation estimate is a hand argument and supplies no numerical sign. The same procedure applies to the circle, where (10) evaluates the sign directly.

This proof also gives a finite limit for each fixed $m$ in (1). Its fourth-degree vertex has finite coefficients and finite range. Its bound can depend on $m$. For the absolute rooted log-density ball of radius $\rho>0$ at a specified $\beta>0$, take

$$
m=2+\left\lceil\max\{144\beta e^{4\kappa}/\rho,\,24(D_\alpha+1)/(n+2)\}\right\rceil .
\tag{9}
$$

Equation (2) gives admission to the ball. The *ordered output correction* for $S_m^+$ exceeds $1$ while that for $S_m^-$ is below $-1$. The input readouts coincide. The decrement has the opposite sign to the output correction. Replacing $1$ in the second entry by any prescribed positive size gives that size in both directions. The constants apply also with $n=1$. For a ball of normalized shapes use (9) with $\beta=1$ in its first entry.

### The compact U(1) Wilson value

**PROVED.** The actual ordered coefficient for the circle at the bare Wilson input satisfies

$$
J_{U(1),W}=-\bar g/8,\qquad
15/32\le\bar g\le1/2,\qquad
\boxed{\ 15/256\le -J_{U(1),W}\le1/16\ }. \tag{10}
$$

Use the same $\beta=4y$, the same stiffness $\alpha\beta$ and the same definition of $Y$. Near the saddle, circle angles add. Write $a_*(b)$ for the minimizer of the cosine action plus the cosine pin. Its first derivative is $F$, and $a_*(-b)=-a_*(b)$ by local uniqueness. The Haar density in angles is constant. At fixed volume the order-one part of the negative coarse log density is $\tfrac12\log\det K(b)$ up to a constant. This follows by centring at the smooth saddle and rescaling by $\sqrt\beta$ as in row 1754. After centring, each of the first two background derivatives of the excess loss vanishes to second order in the fluctuation. Multiplication by the large parameter thus leaves polynomial factors in the rescaled fluctuation under a fixed Gaussian bound. This justifies the two derivatives of the expansion. Differentiating the cosine Hessian gives $K'(0)=0$. Its second derivative gives (11), where $v_c=\alpha(QCQ^*)_{cc}\in[0,1]$.

$$
J_{U(1),W}(q)
=-\frac{1}{8w}\left[
  \sum_p g_p |(DFb)_p|^2+\sum_c v_c |(QFb-b)_c|^2\right]. \tag{11}
$$

In detail the two Hessian blocks are $D^*\operatorname{diag}(\cos Da_*)D$ and $\alpha Q^*\operatorname{diag}(\cos(Qa_*-b))Q$. The trace of $C$ times their second derivatives yields (11). Both costs vanish for a constant coarse wave. The matrix bound $0\le\alpha QCQ^*\le I$ follows by minimizing the quadratic cost at each $b$. In (11) the pin term divided by $w$ tends to zero by (5).

To compute the first term, put $N_c$ equal to the number of coarse sites. At fine site $z$ use the trial wave $u_2(z)=e^{iq z_1/2}/(2\sqrt{N_c})$ and $u_\mu=0$ for $\mu\ne2$. It has $Qu=b$, and its curl has equal modulus on fine plaquettes of type 12. Its cost is $w/\cos^2(q/4)$. The difference from the minimum is exactly $\|D(u-Fb)\|^2+\alpha\|Q(u-Fb)\|^2$. For $|q|\le\pi$ it is at most $(\alpha^{-1}+47/96)w^2$, by row 1754, (6), and $\tan^2(q/4)\le w/4$. Hence replacing $DFb$ by $Du$ in the first sum costs at most $(1+\sqrt2)\sqrt{\alpha^{-1}+47/96}\,w^{3/2}$, by Cauchy–Schwarz and $0\le g_p\le1$. Dividing by $w$ and taking the limit gives the cell average of $g_p$ on plaquettes of type 12.

On cubic tori that average equals the mean over all orientations. Permuting the axes changes the tree slice by a root-fixed gauge choice and preserves the curl covariance. In the bulk the same mean $\bar g$ exists by (6), on any growing rectangles. There are $16N_c$ fine sites, $96N_c$ fine plaquettes and $49N_c$ free fine links per colour. Tracing $CK=I$ gives $\sum_p g_p+\sum_c v_c=49N_c$. There are $4N_c$ coarse links, so the mean of $g_p$ is at least $45/96=15/32$. Also $DCD^*$ is a positive contraction on the image of $D$. There are $16N_c-1$ independent fine gradients and four constant fields in $\ker D$. The trace is at most $3(16N_c-1)$, giving the upper bound $1/2$ in the limit. This proves (10). The trace argument is also the one-colour Gaussian part of SU(2). Its SU(2) one-loop formula has the charged vertices, the SU(2) Haar term and the nonlinear path and plaquette terms in (8a). The sign of their sum at Wilson is still needed. Equation (10) shows why a positive first-step decrement alone cannot distinguish the two laws.

Using this trial wave in (3) gives the exact ordered shift $(n+2)\gamma\bar g/4$. In particular its SU(2) slope in $y$ units belongs to $[75/128,5/8]$. Its U(1) slope belongs to $[45/128,3/8]$. The factor $\bar g$ is the same one-colour Gaussian variance for both groups.

**PROVED at finite coupling for U(1).** There is also an exact, one-sided check on the sign. In the circle integral for the straight block, translate the fine angles by $t a$ when the coarse angles change by $t b$. For a real test $b$ and a fixed real lift $a$, write $\phi=Da$ and $\delta=Qa-b$. The Hessian of the negative log density equals

$$
\beta\,\mathbb E\!\left[\sum_p \cos((Du)_p)\,\phi_p^2+
             \alpha\sum_c\cos((Qu)_c)\,\delta_c^2\right]
-\beta^2\operatorname{Var}\!\left(\sum_p\sin((Du)_p)\,\phi_p+
             \alpha\sum_c\sin((Qu)_c)\,\delta_c\right),
$$

where $u$ is the fine angle at zero coarse background. Haar translation and two differentiations under the compact integral prove the identity. A constant $b$ has a lift with zero $\phi,\delta$, so its Hessian vanishes exactly. For a complex wave sum the two real tests.

Each fine plaquette has an edge off the pinned paths by (4). Given the exterior, that link has the one-link Wilson law on the unit sphere with density proportional to $\exp(sX)$, where $X$ is its coordinate along the staple and $0\le s\le6\beta$. On $S^{d_s-1}$ integration of the divergence of $e^{sX}\nabla X$ gives $(d_s-1)\mathbb E X=s\,\mathbb E(1-X^2)\le2s(1-\mathbb E X)$. The vector mean points along the staple and $\mathbb E X\ge0$ by reflection of $X$. Thus the mean of the real plaquette is at most $2s/(2s+d_s-1)$. This argument uses the unfixed law, with $d_s=2$ on the circle and $d_s=4$ for unit quaternions. It gives $\mathbb E(1-\operatorname{Re}U_p)\ge1/(1+12\beta)$ and $\ge3/(3+12\beta)$, respectively. [One-link law on file](gap-vmf-lip.md)

In the circle identity take $a=Fb$, drop the negative variance and bound the pin cosine by one. Equations (4)–(5) give the finite-volume upper bound and its low-momentum consequence

$$
Y_\beta(q)\le y\,\frac{h}{w}
 -\frac{\beta}{4(1+12\beta)}\,\frac{h(1-h/\alpha)}w,\qquad
\limsup_{\Lambda\uparrow\mathbb Z^4,\ q\to0}Y_\beta(q)
\le y-\frac{y}{1+48y}.
$$

For $y\ge1$ the decrement of this upper bound from $y$ is at least $1/49$. This is a one-sided statement for the unmodified compact U(1) Wilson law, with no expansion in $\beta$. In SU(2) a translated link inserts a generator conjugated by the preceding transport around the plaquette. The four inserted generators need not agree. The scalar lift identity above therefore fails for SU(2) even though the local staple estimate holds.

## The regular hard fibre of the account

**PROVED for the local Gaussian coefficient.** Take one bare step of the actual QC3 average at fixed odd side $L>1$, on cubic tori. At its regular flat fibre, the change of the order-one *output* coefficient when the plaquette loss changes from $s$ to $f(s)=s+\gamma s^2+O(s^3)$ is

$$
\boxed{\quad J_{H,f}-J_{H,W}
=\frac{(n+2)\gamma}{8}(1-L^{-4}) .\quad} \tag{12}
$$

The notation on the left means the ordered low-momentum limit of the **difference** of axial Hessians divided by $4w$. The proof takes this difference at finite volume. It concerns the saddle and the Gaussian normalizer of the local fibre. CA-I 3764–3804 includes a further fluctuation integral in its complete regular increment. The SU(2) Wilson coefficient at $\gamma=0$ cancels in (12).

**CITED inputs.** Let $P$ denote the derivative of QC3, $S_L$ the average of all straight segments in the block, $d_c$ the coarse difference and $r_L$ restriction to block centres. CF4–CF6 give $P=S_L-d_c\sigma$ and $P d=d_c r_L$ on fine site gradients. CF8–CF12 give $\|d_c P a\|\le\|D a\|$ on fine bond fields in dimension four. The pivot derivative $L^{-3}I$ gives full row rank. These formulas use the averaged segments of the account. [Outline 8465–8496, 8521–8554, 8558–8588, 8636–8664](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L8465-L8664) · [Flat-fibre comparison](fp1.md)

**Proof.** On one colour put $W_0=D(\ker P)$ and let $g_p^H$ be the $p$-th diagonal entry of the orthogonal projection onto $W_0$. This is the covariance of the fine curl under the hard Gaussian. Quotient the flat directions in $\ker P$ by a root-fixed tree gauge. The curl then identifies the fluctuation space bijectively with $W_0$ and the quadratic loss is half the squared curl norm. The linear change of variables has constant Jacobian. For background $b$, write $\phi=D a_b$ for the minimum-norm curl subject to $P a_b=b$.

The account's actual quadratic contour gauge gives the same covariance. Its extra term is $\|Gv\|^2/2$. On a site gradient with zero block-centre values, $(Gd\omega)_{y,x}=\omega(x)$ and $P d\omega=0$. For each fixed curl in $W_0$, these gradients vary every internal gauge coordinate freely. Hence $v\mapsto(Dv,Gv)$ on $\ker P$ is a linear bijection onto $W_0$ times the internal gauge space, after removing any redundant constant potential. The Gaussian factors, leaving the projection covariance used in (13). The same splitting with $P a=b$ gives the minimum-norm background curl. This verifies the gauge choice for both groups. [Outline CF2–CF3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L8436-L8463)

The pivot gives smooth local coordinates on each nearby fibre. Two losses with the same terms through degree three in the fine field have the same terms through degree three in these joint fibre and background coordinates. The two stationary points therefore differ by $O(\|b\|^3)$ in the same chart, by the stationarity equation and the invertible sliced Hessian at zero. Consequently the fibre Jacobian evaluated at the stationary point has the same background Hessian in both problems. The change of the Gaussian log determinant to second order in $b$ is just the single quartic contraction. For one plaquette with background curl $\phi_p$ in colour one, the quadratic part in $\phi_p$ of $\mathbb E|\phi_p e_1+Z_p|^4$ is $2(n+2)g_p^H|\phi_p|^2$, since $\mathbb E Z_p Z_p^*=g_p^H I_n$. The factor $\gamma/4$, the two derivatives, and division by $4w$ give

$$
J_{H,f}(q)-J_{H,W}(q)
=\frac{(n+2)\gamma}{4w}\sum_p g_p^H|\phi_p|^2. \tag{13}
$$

The constant mode has a zero-curl lift. Any other contributions at this order depend only on the common lower Taylor terms. This calculation is local at the regular saddle. It requires neither a sharp cutoff derivative nor any assertion about rough fibres.

There are $N_f=L^4N_c$ fine sites. At each nonzero Fourier mode a curl-free vector is parallel to the gradient symbol. The four constant forms complete the space of closed fine one-forms. Their image under $P$ consists of the coarse gradients and four constants, by CF5–CF6. As $P$ is onto, $\dim\ker P=4N_f-4N_c$ and $\dim(\ker D\cap\ker P)=(N_f+3)-(N_c+3)=N_f-N_c$. The projection on $W_0$ thus has trace $3(N_f-N_c)$. Axis permutations preserve $W_0$, so on a cube the mean diagonal for each orientation is exactly $(1-L^{-4})/2$.

The low-momentum lift samples this mean. Set $m_L(q)=L^{-1}\sum_{j=-(L-1)/2}^{(L-1)/2}e^{iq j/L}$. The fine trial field $u_2(z)=e^{iq z_1/L}/(L m_L(q)\sqrt{N_c})$, with the other entries zero and the origin at a block centre, has $S_Lu=b$. Add a fine gradient with $r_L\omega=\sigma(u)$ to get $P(u+d\omega)=b$, with the same curl. By the finite geometric sum, $\|Du\|^2=w/|m_L(q)|^4$. CF12 gives $\|\phi\|^2\ge w$. Orthogonal projection on the affine curl space gives

$$
\|Du-\phi\|^2=\|Du\|^2-\|\phi\|^2
\le w(|m_L(q)|^{-4}-1)\le11 w^2.
$$

For the last bound, $m_L(q)\ge2/\pi>1/2$ for $|q|\le\pi$ by the sine formula. Averaging $1-\cos(qj/L)\le(qj/L)^2/2$ gives $1-m_L(q)\le q^2/24$. Thus $m_L^{-4}-1\le64(1-m_L)\le(8/3)q^2\le11w$, since $q^2\le\pi^2w/4<4w$. Only type-12 plaquettes have nonzero trial curl, all with equal modulus. Since $0\le g_p^H\le1$, Cauchy–Schwarz gives $\sum_p g_p^H|\phi_p|^2/w\to(1-L^{-4})/2$. This proves (12). The two signs in (1) now have limiting separation $m(n+2)(1-L^{-4})/4$ in this hard block, inside arbitrarily small real $C^2$ neighbourhoods.

**U(1) twin.** On the local angular chart every transport adds angles and both means in QC1–QC3 reduce to linear averaging. The hard constraint is exactly $P a=b$ there. Its fibre Jacobian is constant. The Wilson cosine is $1-\cos\theta=\theta^2/2-\theta^4/24+\cdots$. The same differentiation as (11), now on the hard tangent with zero pin term, gives $J_{H,W}^{U(1)}=-(1-L^{-4})/16$. Adding the quartic changes this by $3\gamma(1-L^{-4})/8$. For SU(2) the shift is $5\gamma(1-L^{-4})/8$. The fourth derivative controls the change in both groups, while the absolute SU(2) value also reads the noncommuting vertices.

### A reflection-positive test of the upper decrement

**PROVED.** The absence of a finite upper bound on the decrement persists for plaquette weights with a positive transfer operator. The following normalized shapes are polynomials in $s$ for both groups. For SU(2), let $u_m$ be the normalized character of the $m$-th symmetric power of the defining representation. For U(1), use the equally weighted charges $+m,-m$, so $u_m(e^{i\theta})=\cos(m\theta)$. Let $\mu_j$ be the mean of the $j$-th powers of the weights in the chosen representation. Put

$$
f_m=(1-1/m)s+\frac{1-u_m}{m\mu_2},\qquad m\ge2. \tag{14}
$$

These losses are positive off the identity and have the Wilson Hessian. For SU(2) the weights are $m-2j$, $0\le j\le m$, by the monomial basis of the symmetric power. Their character is $\sin((m+1)\theta)/((m+1)\sin\theta)$. Expansion gives $\mu_2=m(m+2)/3$ and $\mu_4/\mu_2=(3m^2+6m-4)/5$. On the circle they are $m^2$ and $m^2$, respectively. Comparing $\theta^4$ in $f_m=s+\gamma_m s^2+O_m(s^3)$ gives

$$
\gamma_m=\frac{1-\mu_4/\mu_2}{6m}
=\begin{cases}-(m-1)(m+3)/(10m)&\mathrm{SU}(2),\\
-(m^2-1)/(6m)&\mathrm{U}(1).
\end{cases} \tag{15}
$$

Each unit Lie generator in the representation has operator norm at most $m$. Along a unit-speed geodesic of the four links, the first and second derivatives of $u_m$ have magnitude at most $2m$ and $4m^2$. This follows by differentiating the four unitary factors and using $\sum |v_e|\le2$. As $\mu_2\ge m^2/3$, the sum of the uniform value, gradient and Hessian bounds for $f_m-s$ is at most $30/m$. Thus its rooted normalized norm is at most $180 e^{4\kappa}/m$. For every $\beta\ge0$, $e^{-\beta f_m(gh^{-1})}$ is a positive kernel. Each normalized character is the Gram kernel of representation matrices with the normalized Hilbert–Schmidt inner product. Apart from a positive constant, the weight is the exponential of a nonnegative linear combination of two such kernels. Expand the exponential into positive tensor powers. Products over a coordinate link cut are positive, and integration of crossing links compresses by the commuting boundary gauge projection, as in outline AM2–AM4. This proves coordinate reflection positivity on the split tori in use. [Outline 2782–2795, 2834–2854](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2782-L2854)

Equations (3), (10), (12) and (15) send the relative output correction to $-\infty$ as $m$ grows, for each fixed block and either group. Hence the positive-transfer restriction alone cannot bound the decrement from above. These witnesses are distinct fine actions with the same quadratic normalization. Admission to the actual analytic Wilson trajectory would require an additional argument.

## A band centred on the first Wilson image

**PROVED.** The norm obstruction also occurs at the input to a second straight step if the first input is exactly Wilson. Allow a full positive-radius $C^2$ neighbourhood of its image. Let the first and second pin strengths be $\alpha_1\beta,\alpha_2\beta$, both positive. Perturb the intermediate log density by $\mp\beta\sum_p r_m(s_p)$. The added term has zero Hessian at the identity for every $\beta$. Its additional norm is bounded by (2). Carry the unperturbed first density in full in both integrals.

Write $S_{\rm pin,1}$ for the sum of the first pin losses, without its coefficient. Each intermediate plaquette is bounded in chord distance from the identity by the sum of four pin distances and four fine plaquette distances. To see this, replace its four edges by their straight paths one at a time. Tile the resulting fine square by four plaquettes. Successive cancellation of shared edges expresses the boundary word as a product of the four transported plaquettes. Multiplication and conjugation preserve chord distance. Square the sum of eight distances and use $\|1-U\|^2=2s(U)$. A fine plaquette occurs in at most one such square, and an intermediate edge bounds six plaquettes. Thus

$$
\sum_p s_p^{\rm int}\le 8 S_W+48 S_{\rm pin,1}.
$$

For $m>2\max(8,48/\alpha_1)$ both modified joint losses dominate half the unperturbed joint loss. At final field one, zero loss forces fine flatness, intermediate links equal to their straight transports, and trivial holonomy on the final grid. All periods are trivial. Quotient by fine gauges equal to one at final roots, acting at intermediate sites by restriction. The unique zero on the slice is the identity. The linear version of the same argument gives a positive sliced Hessian. This justifies the two-level fixed-volume expansion without any smoothness assumption on the classical image at rough fields. The proof works on SU(2) and U(1).

Let $H_1$ be the intermediate quadratic form after minimizing over the finest field. Taking the fine trial field zero gives $0\le H_1\le\alpha_1 I$ on unrestricted intermediate links. The intermediate covariance at the second saddle is the sliced inverse of $H_1+\alpha_2Q^*Q$, by Gaussian integration of the first layer. Write $g_p^{(2)}$ for its curl variance. The off-path edge test of (4) now gives $g_p^{(2)}\ge1/\alpha_1$. It can be made on the full space since both forms are invariant under the intermediate gradients that vanish at final roots. Write $a_b$ for the minimizing intermediate field at a unit final wave $b$. A fine wave constant in direction 2 with amplitude $e^{iqz_1/4}/(4\sqrt{N_c})$, where $N_c$ now counts final sites, hits $b$ exactly after its two straight sums. Its curl costs $16|e^{iq/4}-1|^2\le4w$ for $|q|\le\pi$. Consequently $\|Qa_b-b\|\le2\sqrt{w/\alpha_2}$. The coarse curl of a straight sum is the sum of four fine curls in a square. Squaring and summing gives $\|d_cQa_b\|\le2\|Da_b\|$. The error $Qa_b-b$ is at the same final momentum, on which $\|d_c\|\le\sqrt w$. Therefore

$$
\liminf_{q\to0}\frac{\|Da_b\|^2}{w}\ \ge\ \frac14 .
$$

The only new quartic vertex in the joint integral is on the intermediate plaquettes. The contraction in (3) uses precisely the intermediate covariance and the lift $a_b$. If $J_{2,\pm}$ denotes the final order-one coefficient at fixed momentum, then

$$
\liminf_{\Lambda\uparrow\mathbb Z^4,\ q\to0}
\big[J_{2,+}(q)-J_{2,-}(q)\big]
\ \ge\ \frac{(n+2)m}{8\alpha_1}. \tag{16}
$$

This comparison also applies to the change across the second step since the intermediate readouts coincide. Thus even a band centred exactly on the first Wilson image must restrict its allowed perturbations if it is to bound the next coefficient. The test varies the incoming action at that second step. The single orbit with all perturbations fixed to zero escapes it. In (16) the U(1) factor is three and the SU(2) factor is five.

## What must replace the real norm

**PROVED.** Prescribing the correct fourth derivative at the identity still leaves the uniform remainder in (8b) out of reach of that norm. In fact a uniform $O(1/\beta)$ remainder is false on the following family on a *single* torus. Fix a nonzero axial momentum, $\eta>0$, and use the normalized losses

$$
f_M(s)=s+\eta s^2\,\frac{Ms}{1+Ms},\qquad M=1,2,\ldots .
\tag{17}
$$

For each $M$ the change starts at order six in the field. Its tree and order-one terms equal those of Wilson. All these shapes fit an arbitrarily small fixed normalized $C^2$ ball by taking $\eta$ small. Indeed $v=s^2 Ms/(1+Ms)$ satisfies $0\le v\le4$, $0\le v'\le2s$ and $v''=2-2(1+Ms)^{-3}\in[0,2]$. The one-plaquette value, gradient and Hessian cost at most $36\eta$ together. At fixed $\beta$, $f_M\to s+\eta s^2$ uniformly on the group. The exact soft integrals and their first two coarse derivatives converge, by compactness and the bounded differentiated kernel. A uniform remainder bound would pass to this last action with Wilson's order-one coefficient. Sending $\beta\to\infty$ now contradicts the strictly positive shift in (3)–(5) at this fixed $q$. This argument applies to both groups, including the compact U(1) action for which the full ordered coefficient is known.

There is a version for a tube of *absolute*, bounded additions to the log density at all large $\beta$. Add $\eta\sum_p s_p Ms_p/(1+Ms_p)$ to the loss in the exponent, without multiplying this addition by $\beta$. Its rooted $C^2$ cost is at most $144e^{4\kappa}\eta$, by the derivative bounds in (2) after removing $1/m$. For each fixed $M$ the addition begins at fourth order in the field. On rescaling, it first enters the density at order $\beta^{-2}$, so its order-one correction vanishes. Its limit at fixed $\beta$ is the addition $\eta\sum_p s_p$. This quadratic addition enters the rescaled density at order $\beta^{-1}$. Twice integrating by parts as in (3), now for $|Z|^2/2$, gives a shift $+\eta\|DFb\|^2/(4w)$, for either group. This again contradicts a uniform $O(1/\beta)$ remainder over the absolute tube. A finite width in coupling and an actual finite-coupling inequality without a claimed uniform asymptotic remainder are separate cases.

**PROVED for a plaquette family.** If $f(0)=0$, $f'(0)=1$ and $f(s)-s$ is holomorphic on a neighbourhood of $|s|\le r$ with supremum at most $E$, Cauchy's formula gives $|\gamma|=|f''(0)|/2\le E/r^2$. On $|s|\le r/2$ the remaining Taylor terms have sum at most $2E|s|^3/r^3$. For the dyadic block (3) and (10) now limit the change of the SU(2) order-one coefficient to $5E/(8r^2)$ and of the U(1) coefficient to $3E/(8r^2)$. Formula (12) gives the corresponding hard-fibre bounds. This is one concrete use of a common radius **and** a common size. In (1) the pole is at $s=-1/m^2$. In (14) the degrees grow and the norms on a fixed complex neighbourhood need separate control. The actual effective action has cubic vertices and couplings between different plaquettes. Those require corresponding bounds in the field variables. Outline RF14 specifies the quadratic, cubic and quartic forms and assumes a comparison of the actual backgrounds. [Outline 20512–20539](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20512-L20539)

**CITED and conditional.** The account already uses a second correction for the *drift*. In its units put $s_k=kc_0-\sum_{l\le k}b_l^0$. On a formed prefix with $|s_k|\le c_2$ and $|b_l-b_l^0|\le c_0/4$, $z_k=x_k-s_k$ obeys $3c_0/4\le z_k-z_{k+1}\le5c_0/4$. This follows at once from $x_k-x_{k+1}=b_{k+1}$. A window in $z$ shifts the raw Hessian window by up to $c_2$. RF44 already uses this cancellation in its tube. The calculation needs the admitted analytic prefix and the error ceiling as inputs. Its U(1) arithmetic with zero comparison slope gives only the signed error, with no positive margin from a logarithmic slope. This is compatible with the nonzero *first* Wilson decrement in (10). [Outline RF22–RF23](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20736-L20779) · [Outline RF44](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21729-L21755)

## Ladder update

- **FL2, full real $C^2$ band — PROVED impossible.** For every $y>0$, every positive radius about Wilson, and every fixed $\alpha>0$, (1)–(9) give two admitted shapes with the same input Hessian and opposite ordered corrections. There is **no finite $y_a$** for a signed coefficient bound on this class. Equation (12) gives the exact quartic response on the account's regular hard fibre. Equation (16) treats a neighbourhood of the first straight Wilson image. Equation (17) also rules out a uniform $O(1/\beta)$ error from matching the flat quartic term alone.
- **FL2, actual SU(2) Wilson flow — OPEN.** At the unmodified bare input, (6)–(8) prove existence and an absolute bound for the straight-block coefficient. **GUESSED** is the value $J_W=-11\log(2)/(12\pi^2)$ in row 1754, (8b). Its sign and the volume-uniform interacting error there remain open. The hard-fibre difference (12) likewise cancels the SU(2) Wilson value. Its U(1) counterpart and the signed bare U(1) value (10) show which part of the effect survives commutativity.
- **ARGUED replacement.** A return proof can restrict to the actions reached by Wilson blocking, or impose common analytic bounds on the actions about their classical images. It needs the signed Wilson value, uniform errors at finite coupling and return to the same bounds on the next scale. These restrictions exclude the norm-ball counterexamples. RF44 supplies an offset-corrected coordinate for already formed account steps. A numerical sufficient threshold for such a return, and hence an FL3 threshold to lower, remain open.

Research text at `c450db370`. PROVED denotes a hand argument under its stated hypotheses. The new arguments are author-only. No Lean evaluation or external numerical calculation enters the proofs.

RESULT: No finite y_a works for signed first nonlinear coefficients on a full positive-radius C² band about Wilson. The hard-fibre quartic response is exact. The bare SU(2) straight-block coefficient has a volume-uniform absolute bound, and its sign and a numerical threshold on the reached flow remain open.
