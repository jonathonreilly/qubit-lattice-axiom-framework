# Row 2240 · Gibbs-averaged stiffness at the O(4) spin exit

Research question at `e6a848ad682de78a80434701e446d1493e0965f7`. For one ambient two-dimensional spin Gibbs field, does a positive-part bound on the cell twist Hessian supply the exterior-conditional current estimate needed for coarse decorrelation? The four-dimensional gauge application is a test of method. This note tracks the clipped-current gain, the two cuts in the spin measure, and the tolerance required at the exit.

**Finding.** **PROVED** below, relative to the analytic estimates identified in the paper, the proposed gain holds at a pin with small conditional risk. At the orientation exit a terminal *mean* excess of order $B^{-D}$ suffices after fixing the rings outside a collar. Two admissible long cuts cost $(8B)^2(L_1L_2)^{q+2}$ on the excess in that law. A single ambient marginal gives its integral over those rings. We give a quantitative transfer through a separator, its price at two cuts, and untwisted Gibbs families on which the conditional estimate can actually be verified. **ARGUED / open** for a general profile at the ordinary one-law tolerance is the step from that marginal to the required exterior or path estimate. We have no Gibbs counterexample to the general exit implication.

## Model, pins and evidence

Work on a finite square torus large enough for the cuts, or in a box with specified outer spins. Use normalized product Haar measure on the free sites. For an oriented edge set $t_e+s_e=q_yU_eq_x^{-1}$, with $s_e\in\mathbb R^3$. Write $b\le B$ for the bare bound. The physical spin ferromagnet has $U_e=1$ and $0\le b_e\le b$. All local identities, moment estimates, cut laws and charged-orientation arguments below allow $|b_e|\le b$ and any fixed right twists. They use left rotations of the spins. The paper imposes zero field and untwisted nonnegative bonds for the subsequent association and arbitrary-local-observable mixing argument in §3.11. That argument concerns the unpinned ferromagnetic laws, including bond weakenings. **CITED** [OpenAI, pp. 13, lines 1–19, and 29, lines 1–11][paper].

**PROVED** from the cell twist derivative. For $Q=\{0,\ldots,S\}^2$, fix **every** spin $\xi$ on $\partial Q$. Give tangent boundary bonds half weight and the other bonds their full strengths, writing $w_e$ for these weights. For a constant real $3\times2$ matrix $A$,

$$
 X_Q(A)=S^{-1}\sum_e w_e\,s_e\cdot A_{\mu(e)},\qquad
 H_Q^\xi[A]=S^{-2}\sum_e w_e\,\mathbb E_\xi t_e\,|A_{\mu(e)}|^2
                      -\operatorname{Var}_\xi X_Q(A).
$$

Here and below the polarized form is used for two tests. For general $A$, insert $\exp(t A_{\mu(e)}/S)$ on the left of each bond quaternion before taking its real part. Differentiating the finite integral gives the displayed contact and score variance. A single-color affine twist can also be moved to the boundary pins. The sum of absolute weights in each direction is at most $bS^2$, hence $H_Q^\xi\preceq bI$ for every $\xi$. No lower bound on $H_Q^\xi$ is needed. Write $\pi_c$ for the law of a complete cell boundary in **one specified ambient Gibbs system**. The running premise, for each cell used, is $\mathbb E_{\pi_c}X_c^h\le e(R)$, where $X_c^h=(\lambda_{\max}H_c-h)_+$. A signed mean of the matrix does not control this statistic. **CITED** [OpenAI, p. 13, lines 20–48 and p. 14, lines 1–8, (3.4)–(3.8)][paper].

**CHECKED by the row 2240 author.** The PDF at revision `4eaee87548250b2682affda7d05d947c05554bae` has Git blob `183a4c262dd64ddcfad7a10c356e7dd852a8b674`. PDF line references here count the lines of each printed page using pypdf 6.11.0, `page.extract_text().splitlines()`, starting at one. The displayed equations also identify each passage. Historical labels below describe the work actually done in the named row.

- **CITED.** Row 2204 gave a hand proof of the clipped gain and transfer (4)–(6). Its author reported no independent review. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-2davg-astra62.md:85–169,212–216` and `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2287`.
- **CITED.** Row 2215 rederived the cut and variance identities and the two tolerance charges. It read the gain argument, graded that part ARGUED, and expressly left the outside-conditional estimate open. Its Lean replay concerned arithmetic of a different-boundary example. Row 2219 cited the crossed estimate in its check of the original pointwise proof. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spinsew-opus.md:45–79,109–141,158–162`, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-2dcheck-opus.md:73–82` and `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md:2298,2302`.

## The clipped gain at a fixed parent pin

**PROVED**, using the paper's pin-uniform current bounds and deterministic band estimates as analytic inputs. Fix a parent $Q$ of side $S=LR$, its boundary $\xi$, and integrate its interior. Write $\omega$ for the *physical* rings of its $L^2$ children, including the fixed parts. Let $K_Q^\xi$ denote their conditional law. Throughout the long step,

$$
 A_0\log B\le h\le B,\quad L=\lceil\exp\sqrt{h\log B}\rceil,\quad
 \log(2+S)\le16B,\quad v=h+1,\quad c_0=1/2 .
$$

Put $U=\{\exists c:\lambda_{\max}H_c(\omega_c)>h+1/8\}$, $r=K_Q^\xi(U)$. We prove the bound when $r\le L^{-q}$, for a sufficiently large fixed $q$ or $q=\log B$ at large $B$. The event and the choice of $q$ work for all unit $A$ simultaneously.

**Covariance and moving rings.** Choose an imaginary unit $a$, and let $P_a$ project each column onto its $a$ component. Put $C_c=vI-H_c-c_0P_a$. Let $f(x)=\int\max(x,t)\gamma(t)\,dt$ for a smooth probability density supported in $(1/8,1/4)$. Set $\widehat C_c=f(C_c)$, $E_c=\widehat C_c-C_c$. Then $\widehat C_c\succeq I/8$, $0\preceq E_c\preceq CB I\,1_U$. In fixed dimension the divided differences bound the matrix derivatives of $f,\sqrt f$ by a constant, also at repeated eigenvalues. Let $J(F)=j(F)+L^{-1}\sum_c(\sqrt{\widehat C_c}n_c+a n_{0,c})\cdot F(z_c)$, with $j(F)=\mathbb E[X_Q(F)\mid\omega]$, $n_c$ standard six-dimensional Gaussians and $n_{0,c}$ independent two-dimensional Gaussians of covariance $c_0I$. All primitive noises are mutually independent and independent of the true spins. Conditional independence of child interiors gives $H_Q^\xi=L^{-2}\sum_c\mathbb E_\xi H_c-\operatorname{Var}_\xi j$ on constant tests. Adding the conditional noise variance gives the exact sign and price

$$
 H_Q^\xi[A]=v|A|^2-\operatorname{Var}_\xi J(A)
                  +L^{-2}\sum_c\mathbb E_\xi E_c[A],
 \qquad 0\le L^{-2}\sum_c\mathbb E_\xi E_c[A]\le CB r |A|^2. \tag{1}
$$

Split the longitudinal noise into its gradient projection with angle $\theta$ and its orthogonal residual as in (3.20). The base rings are $\omega^0=e^{-a\theta}\omega$. With $O_c=\operatorname{Ad}(\exp(a\theta(z_c)))$, the transverse base noise is $n_c^0=O_c^Tn_c-\sqrt{\widehat C_c^0}a\nabla\theta(z_c)/L$. Inverting this change gives the positive drift used in the derivative calculation. These successive changes have triangular Jacobian with constant determinant. In the resulting conditional potential $V$, the base matrices are held fixed when differentiating the angle in directions $u_i$. The commuting derivatives give

$$
 \mathbb E\Big(\sum_i\partial_i^*Y_i\Big)^2
   =\mathbb E\,Y^TV''Y+\sum_{ij}\mathbb E(\partial_jY_i)(\partial_iY_j).
 \tag{2}
$$

Indeed commute $\partial_j$ past $\partial_i^*=-\partial_i+\partial_i V$ and integrate by parts a second time. Gaussian decay at fixed base and smoothness justify both operations on the **whole** law. This never conditions the integration by parts on $U^c$. **CITED** [OpenAI, p. 15, lines 21–44, p. 16, lines 1–32, p. 17, lines 1–48, and p. 18, lines 1–33][paper].

Let $N$ be an arbitrarily large fixed accuracy exponent. Write $d_S$ for the centered nearest-neighbour difference multiplied by $S$ on the rescaled unit square. Use $K=L/B^J$, $M=B^J$, $m=\lceil B^4\rceil$, $\psi=\prod_{\mu=1}^2[1-\cos^{2m}(\pi z_\mu)]$, and $\chi=\psi^2$, with $J$ sufficiently large and fixed. In the long band $K_1=L/B^{4J}$, $K_2=L/B^{3J}$, and $T=\sum_{M\le |k|\le K_1}|k|^{-2}$ on $2\pi\mathbb Z^2$. The auxiliary weight $w(k)$ sums $H^{-2}\exp(-\sqrt{|k|/H})$ over dyadic $H$ from $M$ through $K_2$, and $T_w=\sum_k w(k)$. Write $\rho=L^{-1}\|\nabla\theta\|_\infty+L^{-2}\|\nabla^2\theta\|_\infty$. The unchanged longitudinal projection gives $\Pr(\rho>B^{-n})\le e^{-B^3}$ for the needed $n$. Off $U$, $C_c\succeq3I/8$. On $\rho\le B^{-n}$ the base $C_c^0$ differs from the anchor conjugate of $C_c$ by $P(B)\rho$ using (3.15), since the adjoint fixes $a$. Thus on their intersection both matrices lie above the top of the clipping interval. Here $P(B)$ denotes a fixed polynomial in the specified estimate. Sampling (3.22), the centered difference (3.23) and (3.16) now give $V''[u]\le(v+B^{-N})\|\nabla u\|_2^2$. Everywhere $V''[u]\le P(B)\|\nabla u\|_2^2$. In the first bound the anchored matrix sum is $H_c^0+\widehat C_c^0+c_0P_a=vI$. The second uses the uniform two-sided crude norm estimate (3.13). For deterministic band tests, conditioning **only on the true rings** gives $\mathbb E_n |J(F)|^k\le [C_kP(B)L\|F\|_2]^k$ for each fixed $k$, by (3.13), sampling, and Gaussian moments. This avoids any independence assumption about a random Hessian test.

**Derivative and Ward errors.** Write $F'=-a\times F$ for $F\perp a$. In (3.29) the derivative of $j(F)$ consists of $2j(uF')$, the centered-endpoint remainder, and $L^{-2}\sum H_c(a\,d_Su,F)$. Equivariance of $\sqrt f$ and rotation of the noises give the noise part of $2J(uF')$. The deterministic drift adds the product $\sqrt{\widehat C_c}O_c(\theta)\sqrt{\widehat C_c^0}a$ at the anchor. On the good set it agrees with $C_ca$ to $P(B)\rho$. The surviving contraction $F_c\cdot(H_c+C_c)a\nabla u$ is zero. The sampling, gradient and angle remainders there have norm at most $P(B)[K/L+(K/S)^2+B^{-n}]\|F\|_2\|\nabla u\|_2$. Everywhere the same functional is bounded by $P(B)\|F\|_2\|\nabla u\|_2$. Both are bounds on the single linear functional at $u=\sum d_i u_i,\ |d|\le1$ of (3.27), thus on the Euclidean norm of the error array. The residual square-root derivative obeys $\|\Gamma_c(u_i)\|\le P(B)L^{-1}N_c(\nabla u_i)$ *everywhere* by (3.15) and divided differences. Conditional on true rings, the sum $L^{-1}\sum F_c\cdot\Gamma_c(u_i)n_c$ has its squared norm given by the sum of the noise variances. Summing over $O(K^2)$ directions costs $P(B)(K/L)^2\|F\|_2^2$. Consequently

$$
 \sum_i\mathbb E|\partial_iJ(F)-2J(u_iF')|^2
 \le \epsilon_1\|F\|_2^2,\qquad
 \epsilon_1=B^{-N}+P(B)(r+e^{-B^3}). \tag{3}
$$

For the uncentered Ward defect $vL^{-2}\sum\overline F_cG_c-\mathbb E\overline{J(F)}J(G)$, the only extra term is $-L^{-2}\sum\mathbb E\,\overline F_c E_c G_c$. Its absolute value is at most $CB r\|F\|_2\|G\|_2$. Applying the microscopic Ward identity to the **exact gradient** before replacing its symbol cancels the contact. Thus (3.35) holds with this additional error. **CITED** [OpenAI, p. 19, lines 1–58 and p. 20, lines 1–10][paper].

**The two random tests.** For directions with gradient Gram norm $C_g$, the excess Hessian integral on $U$ is bounded above by $C_gP(B)\sum_i\mathbb E[1_U |Y_i|^2]$ by the everywhere upper bound. Each $Y_i$ is a current of a deterministic field (with the displayed weights below). Conditioning on $\omega$ costs $P(B)L^2 r$ per unit of deterministic squared test norm. For the angular exception use fourth moments and Cauchy–Schwarz at cost $P(B)L^2e^{-B^3/2}$. For the auxiliary family $Y_{pi}=J(G_p^r u_i)$, the weighted sum of squared test norms is $\sum_p b_p\sum_i\|G_p^r u_i\|_2^2\le C T_w$. Here $G_p^r=r\,d_S(\psi\widetilde\phi_p/|k_p|)$, with $\widetilde\phi_p$ the quadrature of the real Fourier mode $\phi_p$, and $b_p=|k_p|^{-2}$ on $2M\le |k_p|\le4M$. Also $u_i=\sqrt{w(k_i)}\psi\phi_i$, the normalized sine and cosine modes are bounded, $\|G_p^r\|_\infty\le C$, and $\sum_i w(k_i)\le C T_w$. For $Y_i=J(G_i^{A'})/|k_i|$ in the main test, $\sum_i\|G_i^{A'}\|_2^2/|k_i|^2\le CT$. The *whole extra Hessian cost* is therefore

$$
 P(B)L^2(r+e^{-B^3/2})\,T_w \quad\hbox{or}\quad
 P(B)L^2(r+e^{-B^3/2})\,T,                                      \tag{4}
$$

respectively. In particular replacing $V''$ by its mean before testing it on $Y$ would give an unjustified estimate.

**Weighted and crossed contractions.** For clarity $r_1,r_2=-a\times r_1$ below are perpendicular colors. Write $U_j=\sum_p b_p\sum_i\mathbb E|J(G_p^{r_j}u_i)|^2$, $D_p=\sum_i\partial_i^*Y_{pi}$ for the first color. Ward gives $\sum_p b_p\mathbb E J(G_p^{r_2})^2\le Cv$. Pair $D_p$ with $J(-G_p^{r_2})$. By (3) the weighted signal is $2U_1+O(\sqrt{\epsilon_1 U_1})$. In (2) the Hessian costs $CvU_1$ plus (4) and inverse powers. Bound the auxiliary crossed term by the sum of squares of its derivative array. Applying (3) to $G_p^{r_1}u_i$ costs $C\epsilon_1 T_w$ in squared errors. The leading squared currents test $G_p^{r_2}u_i u_j$. Their frequency convolution $w*w\le C T_w w$ and the bounded Fourier $\ell^1$ norm of $\psi$ give $C T_w U_2$ up to the negligible band tail. Weighted Cauchy–Schwarz and interchange of colors now give, with $U_m=\max(U_1,U_2)$,

$$
 U_m^2\le C v(v+T_w)U_m+o(B^{-N_*})
$$

after making the errors small as specified below (a negligible $U_m$ already suffices). Extracting spatial coordinates by pairing opposite frequencies and then coordinate reflections as in (3.42) gives

$$
 \sum_{|n|\le4K_1}(M+|n|)^{-2}
 \sum_{\mu=1}^2\mathbb E|J(r_j e_\mu^T\psi^2 e^{in\cdot z})|^2
 \le C v(v+T_w).
 \tag{5}
$$

In that extraction the opposite-frequency sum cancels the interference with the cutoff derivative. Reflections cancel the mixed spatial coefficients, and each remaining diagonal annular sum is bounded below. The symmetric cutoff-shift error is $P(B)S^{-2}$, controlled by the crude current bound. **CITED** [OpenAI, p. 21, lines 1–76 and p. 22, lines 1–73, (3.38)–(3.42)][paper].

For the main test choose $a$ perpendicular to both columns of $|A|=1$, $A'=-a\times A$, $\chi=\psi^2$, $u_i=\chi\phi_i/|k_i|$,
$G_i^{A'}=d_S(\chi A'\widehat k_i\,\widetilde\phi_i/|k_i|)$, with $\widetilde\phi_i$ the quadrature mode. First sum both real modes in each pair, equivalently work in the signed complex modes with conjugation on the first test. The opposite-frequency cross terms cancel. Apply the same-frequency Ward bound with the gradient $G_i^{A'}$, testing it first against itself and then against $\chi\phi_i A'$. In the contact integrals the leading gradient is $\chi\phi_i (A'\widehat k_i)\widehat k_i^T$. In each pairing the color-spatial factor is $|A'\widehat k_i|^2$. The absolute error in the gradient symbol is bounded by $C[m/|k_i|+(|k_i|/S)^2]$, which gives arbitrary prescribed inverse-power accuracy after weighting by $|k_i|^{-2}$ and increasing $J$. The two normalized quadrature modes remove the oscillation in their sum of squares. Sign and coordinate symmetry give $\sum |k|^{-2}\widehat k\widehat k^T=(T/2)I_2$. Thus $\sum\mathbb E Y_i^2=vI_\chi T/2+O(B^{-N_*})$. For the second pairing, (3) supplies $2J(u_iA')$, giving $\sum\mathbb E(\partial_iJ(A))Y_i=vI_\chi T+O(B^{-N_*})$. Both symbol replacements occur inside the contact *after* the Ward calculation. Also $I_\chi=\int\chi^2=1+O(B^{-2})$. The main Gram norm is at most $(1+Cm/M)^2$, so (4) gives the Hessian bound $v^2 I_\chi T/2+O(B^{-N_*})$.

Here the Frobenius bound alone for the **main** crossed term can lose one logarithm. By (3), $D_{ij}=\partial_jY_i$ equals $-2J(G_i^A\chi\phi_j)/(|k_i||k_j|)$ up to summed mean-square error $C\epsilon_1 T$. In complex modes $D'=UDU^T$ and $\sum_{ij}D'_{ij}\overline{D'_{ji}}=\operatorname{Tr}(D^2)$ for real $D$, so the contraction pairs equal total frequencies $n=k+l$. The convolution of $|k|^{-2}|l|^{-2}$ on the annulus is bounded by $CT/(M+|n|)^2$. For $|n|<2M$ the numerator is $C$. For larger $|n|$ it is also $C$ after inserting $\min(1,\min(|k|,|l|)/|n|)$. Indeed when $|k|\le|n|/2$, summing $|k|^{-2}$ gives the logarithm and the extra $|k|/|n|$ makes the radial sum bounded. Interchange $k,l$ and sum the comparable dyadic tail to cover the rest. Each original leading product $G_i^A\chi\phi_j$ already contains a factor $\chi=\psi^2$. Its residual, after factoring out the phase, has a common Fourier $\ell^1$ majorant on shifts $O(m)$, since the normalized cutoff derivatives and centered gradient symbols are bounded. Such shifts preserve the weights in (5) up to constants as $m\ll M$. These estimates with (5) bound the leading array's summed squares by $CTv(v+T_w)$. Hence Cauchy–Schwarz charges the crossed-pair replacement by at most $2[C\epsilon_1 T\cdot CTv(v+T_w)]^{1/2}+C\epsilon_1 T$.

The leading field at frequency $n$ is $e^{in\cdot z}\chi^2 A\widehat k\widehat k^T$. In its spatial component parallel to $n$ replace the symbol by the exact gradient of $e^{in\cdot z}\chi^2 A\widehat k\widehat k^T\widehat n/(i|n|)$. The common Fourier $\ell^1$ errors $O(m/M+(K_1/S)^2)$ after factoring $\psi^2$ are summable against (5) and the preceding convolution. Symmetric-shift and Taylor terms without that factor cost $P(B)L/S^2\le P(B)/L$ in current norm. Using the crude norm for these last terms avoids dividing by the cutoff at its zeros, as required in (3.47)–(3.48). A pairing with one exact gradient costs $Cv$ by (3.35) and its contact, hence $CvT^2$ in total. For two perpendicular *spatial* components the coefficient product is at most $|\sin(k,n)\sin(l,n)|\le\min(1,\min(|k|,|l|)/|n|)$, since $k+l=n$. The improved convolution and (5) cost $Cv(v+T_w)$, also controlling small $n$. This proves the needed $\left|\sum_{ij}\mathbb E D_{ij}D_{ji}\right|\le C[vT^2+v(v+T_w)]+O(B^{-N_*})$ for the clipped current. **CITED** [OpenAI, p. 23, lines 13–58 and p. 24, lines 1–36, (3.43)–(3.49)][paper].

Fix target powers and moment orders first, then $J,n$ large as in the paper (choose the angular threshold exponent before the final increase of $J$), and $A_0$ so $L\ge B^{10J}$, $\log L\le h$. All new errors in (1)–(5) are bounded after the displayed contractions by fixed powers of $B,L$ times $(r+e^{-B^3})^\alpha$ for a fixed $\alpha>0$. The weights $T,T_w\le CB$. Choosing fixed $q$ sufficiently large absorbs those powers since $L\ge B$ and $\log L\le16B$. Thus the stated inverse-power errors hold also for $q=\log B$ eventually. For $W=\sum\partial_i^*Y_i$ its conditional mean at fixed base is zero. Cauchy–Schwarz, (2), and the two pairings give

$$
 \operatorname{Var}_\xi J(A)\ \ge\
 \frac{(vI_\chi T+O(B^{-N_*}))^2}
      {v^2I_\chi T/2+C[vT^2+v(v+T_w)]+O(B^{-N_*})}
 \ \ge\ \frac{\log L}{\pi}-C_J\!\left(\log B+\frac{(\log L)^2}{v}\right).
$$

Here $M=B^J,\ K_1=L/B^{4J}$, and summing the reciprocal squares on $2\pi\mathbb Z^2$ gives $T=(2\pi)^{-1}\log(K_1/M)+O(M^{-1})$. The last inequality follows from $1/(1+x)\ge1-x$, with leading term $2I_\chi T$. Since $(\log L)^2/v=O(\log B)$, (1) proves

$$
 H_Q^\xi\preceq h^+ I,\qquad
 h^+=h-\pi^{-1}\log L+C_*\log B . \tag{6}
$$

Increase $A_0$ once more for a strict decrease. The preceding estimates apply under $K_Q^\xi$ for **each** pin satisfying its risk test, with the same constants for all such pins and all allowed couplings. **CITED** [OpenAI, p. 24, lines 39–57 and p. 25, lines 11–28, (3.50)–(3.53)][paper].

## Two cuts inside a prescribed exterior

**PROVED.** Fix the original outer pins and a separating ring $\Gamma$ enclosing the cells under test. Let $\tau=q|_\Gamma$. Given every exterior microscopic spin, the conditional law inside the ring is the Gibbs integral with pin $\tau$, by the nearest-neighbour action. The same holds if exterior data consist of retained rings including $\Gamma$, since integration of the other exterior spins contributes a constant at fixed $\tau$. If only part of a separator is given, integrate over the missing part in its **reached conditional law**. Choose a collar with a spare outer layer so the cells on which a profile varies lie strictly inside $\Gamma$. The number of coarse cells and the overlap constant stay bounded under this enlargement.

For $c\subset Q\subset P$ let $\eta,\xi,\zeta$ denote, respectively, the new child rings in $Q$, the $Q$-rings in $P$ (including their inherited entries), and $\partial P$. With each free Haar variable counted once,

$$
 \begin{split}
 K_Q^\xi(d\eta)&=Z_Q(\xi)^{-1}\prod_{c\subset Q} Z_c(\omega_c)\,d\eta,\\
 \pi_{P|\tau}(d\zeta)&=
  \frac{Z_P(\zeta) Z_{\rm ext}^{\,\tau}(\zeta)\,d\zeta}
       {\int Z_P(z) Z_{\rm ext}^{\,\tau}(z)\,dz},\\
 \pi_{P|\tau}K_P^\zeta\prod_{Q\subset P} K_Q^{\xi_Q}
 &=\frac{Z_{\rm ext}^{\,\tau}(\zeta)\prod_{c\subset P}Z_c(\omega_c)}
         {\int Z_P(z)Z_{\rm ext}^{\,\tau}(z)\,dz}
       \,d\zeta\,d\xi_{\rm new}\prod_Q d\eta_Q .                    \tag{7}
 \end{split}
$$

Here $Z_{\rm ext}^{\,\tau}$ includes the complementary halves of tangent bonds and integrates the region between $\partial P$ and the fixed separator. The product of child integrals follows by independence of interiors at their full rings. Integration and cancellation of each intermediate $Z_Q$ prove (7). If $\partial P=\Gamma$, hold $\zeta=\tau$ fixed and omit its integration. For overlapping inherited pins, use a point mass there. Conditional expectations of functions of a child ring in (7) use its marginal under the original Gibbs system **with the stated exterior condition**. In detached coordinates $d\nu_P\propto Z_P\,d\zeta$, an exceptional set $T$ of parent rings has mass $\mathbb E_{\nu_P}[Z_{\rm ext}^{\,\tau}1_T]/\mathbb E_{\nu_P}Z_{\rm ext}^{\,\tau}$. This formula also applies to an exceptional mass function in $[0,1]$. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-2davg-astra62.md:29–55,153–169` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spinsew-opus.md:30–51`.

Write $e_c^\tau=\mathbb E[X_c^h\mid\tau]$, and use the appropriate side and ceiling at each cut. At the first cut, conditional Markov applied twice gives

$$
 \Pr(r_Q>L_1^{-q}\mid\tau)
 \le L_1^q\mathbb E[r_Q\mid\tau]
 \le 8L_1^q\sum_{c\subset Q} e_c^\tau .
$$

A low-risk pin costs zero positive excess at $h_1=h^+$ by (6). Every other pin costs at most $B$ by the contact bound. Apply the same argument inside (7), first to $Q$, then to $P$. For two admissible long cuts, in particular $h_1\ge A_0\log B$ at the second and (3.9) at both sides, set $G_i=8B L_i^{q+2}$. Then

$$
 e_Q^\tau\le 8B L_1^q\sum_{c\subset Q}e_c^\tau,\qquad
 e_P^\tau\le G_2\max_{Q\subset P}e_Q^\tau
             \le (8B)^2(L_1L_2)^{q+2}\max_{c\subset P}e_c^\tau.    \tag{8}
$$

The first exceptional charge is part of the second input. Neither bad set is discarded. More generally, if at an intermediate cut a good-pin estimate $u$ is proved only on $T^c$, a probability costs at most $u+\Pr_\tau(T)$, and an excess bounded by $B$ costs $u+B\Pr_\tau(T)$. A cost added at cut one is multiplied by $G_2$ at cut two. All these probabilities are evaluated with the exterior factor in (7). Deleting the conditioning in (8) proves exactly the two-step *ambient* induction under the stated one-field premise. It makes no assertion about the supremum over $\tau$.

**PROVED, including the short regime if it is used.** Two long steps need not bring the ceiling into the short regime. Use (6) while $h\ge A_0\log B$, weakening the bound at the crossing to a positive $O(\log B)$ ceiling if needed. To reach $h_*=B^{-D}$ from there, use the short annuli $K_1=8M,\ K_2=256M$ and put $m_h=\min(h,1)$, $t_h=\delta m_h$, $v=h+t_h,\ c_0=t_h/2,\ L=\lceil B^{11J}\rceil$, for $h\ge B^{-D}$. Use the risk threshold $h+t_h/8$ and smooth floor between $t_h/8$ and $t_h/4$. Off the risk set the physical covariance is at least $3t_h I/8$. All inverse floors, square-root derivatives and longitudinal Gaussian standard deviations now cost fixed powers of $B$ for fixed $D,\delta$. In the preceding proof choose $n$ so $P(B)B^{-n}<t_h/8$, then $J$ and $q$ for these powers. Equations (1)–(5) follow by the same bounds with these new floors. On the short annuli $T,T_w,I_\chi$ are bounded above and below by positive constants. With error $o(B^{-2D})$ in the main pairings, the quotient is at least $c\,v^2/(v^2+v)\ge c'\min(v,1)$. These leading constants are independent of the chosen floor and cutoff accuracies, as in the paper's (3.52), so fixed $\delta$ can be taken less than $c'/4$. The price $CBL^{-q}=o(B^{-D})$ leaves a decrease at least $c'' m_h$ on low-risk pins. Stop at $B^{-D}$, weakening the last ceiling to that value if necessary. Long steps have $t_h=1$. Markov's first factor is $8/t_h$, so the general tolerance multiplier is

$$
 G_i=8B L_i^{q+2}/t_{h_i},\qquad
 \max_c e_c^{\tau}\ \le\ \frac{cB^{-D}}{\prod_i G_i}
 \ \Longrightarrow\ \max_{c_*}e_{c_*}^{\tau}\le cB^{-D}.          \tag{9}
$$

For a nested schedule with terminal side $R_*=R_0\prod_i L_i$, $e_B(R)=cB^{-D}(R/R_*)^{q+4}$ suffices if $L_i^2\ge8B/t_{h_i}$, achieved by the preceding choices. This is a sufficient budget, and the product in (9) gives the actual accounting. The $B^{-2}$ endpoint in row 2204 paid for two long steps. It does not supply the paper's $B^{-D}$ endpoint at its prescribed mesh accuracy. From the $O(\log B)$ crossing, subtracting a constant down to $1$ and then a fixed fraction down to $B^{-D}$ takes $O_D(\log B)$ short steps. Their extra log length is $O_D((\log B)^2)$. The condition $\log(2+S)\le16B$ must hold at every proposed step. **CITED** [OpenAI, p. 25, lines 1–43][paper].

## Which law feeds decorrelation?

**PROVED.** In (3.55), $F(\omega)=-\sum_A\log Z_A(\omega_{\partial A})$ is the action after integrating **microscopic interiors of the coarse cells** $A$. The inequality in the paper is pointwise at every retained coarse ring configuration $\omega$. In its proof, subdivision inside $A$ introduces finer $R_*$-square rings which are integrated *conditional on* this $\omega$. In (3.56)–(3.58) the varying coarse rings are free for Haar integration by parts, with outside rings and the original pins held fixed. A condition fixing all coarse rings inside the collar would remove the variables of that integration. **CITED** [OpenAI, p. 25, lines 44–49, p. 26, lines 1–56, and p. 27, lines 1–2][paper].

Here is a replacement for the pointwise (3.55). Put $M_*=\lceil B^{D+C_0}\rceil,\ s=M_* R_*$. Coarse rectangles have sides in $[s,2s]$. Profiles have bounded cellwise $C^2$ norm in these units, are supported on a bounded number of cells, and vanish on the collar boundary. Let $\mathcal O=\sigma(T_{\rm out})$, where $T_{\rm out}$ records the retained rings on and outside the collar perimeter and the original pins. Write $\mathbb E_\tau$ for expectation at $T_{\rm out}=\tau$. In (7) only $\tau$ restricted to the separating ring enters the interior specification. Set $X_c=X_c^{h_*}$ at side $R_*$. Then for every admissible one-axis profile $f$,

$$
 D_f^2F(\omega)\ \le\
 C\left[h_*+\frac{P(B)+B}{M_*}\right]
 +\frac C{M_*^2}\sum_{c\ {\rm in\ support\ cells}}
                \mathbb E[X_c\mid\omega,\tau].                     \tag{10}
$$

To see this, differentiate the integrals over added rings by rotating those rings and their interiors along an extension of $f$. The second derivative of the negative log integral is the conditional sum of the subcell Hessians minus the variance of the sum of their first derivatives. The anchored gradient test $a\,d_{R_*}f$ has size $C/M_*$ and its cell variation is $O(M_*^{-2})$. Thus each square costs at most $C M_*^{-2}(h_*+X_c)+P(B)M_*^{-3}$ by (3.14), before the added-ring expectation. There are $O(M_*^2)$ squares. The leftover strips have area $O(sR_*)$ per coarse cell. Their contact costs $O(B/M_*)$ since a microscopic difference of $f$ is $O(1/s)$, and their variance is subtracted. This proves (10) for every coarse $\omega$, with the indicated conditional cost.

Let $\bar e_\tau=M_*^{-2}\sum_c\mathbb E[X_c\mid T_{\rm out}=\tau]$ over the same bounded collar. A uniform per-square bound suffices to control this **weighted sum**. Let $\phi_\tau$ be the normalized square root of the density of the free true coarse rings relative to their Haar measure, with $\tau$ fixed. The exterior terms in $F$ are constants along the profile and the conditional normalization has zero profile derivative. The conditional tower law and Haar integration by parts give

$$
 4\|D_f\phi_\tau\|_2^2
 =\mathbb E_\tau(D_fF)^2
 =\mathbb E_\tau D_f^2 F
 \le C\,[h_*+(P(B)+B)/M_*+\bar e_\tau].                           \tag{11}
$$

For one rotation, its pullback is unitary on the free Haar space. Integrating its derivative bounds $\|\phi_\tau\circ\varphi-\phi_\tau\|_2$ by $\|D_f\phi_\tau\|_2$ for unit time. A telescoping product of finitely many such unitaries bounds the norm by the sum of their individual displacements at $\phi_\tau$. Its square is precisely $\mathbb E_\tau|e^{-[F(\varphi\omega)-F(\omega)]/2}-1|^2$. There is no need to transport a good configuration set along a rotation, or to bound a random Hessian uniformly along its orbit.

For the parameter supremum use the paper's uniform crude microscopic score bound (3.11), including under arbitrary outer pins. A compact fixed-axis test has bounded Dirichlet energy, so its microscopic score is subGaussian on scale $\sqrt B$. Conditional expectation gives the same bound for the coarse score. Fixed likelihood moments at rotated data cost $e^{C_pB}$ by the Taylor bound for each factor and Hölder. The resulting tail for the parameter derivative is bounded by $\min(1,e^{CB-ct^2/B})$, hence each fixed $p$-moment is $O_p((1+B)^p)$ by integration above $t=AB$ for a large constant $A$. These inputs are independent of $h_*,\bar e_\tau$. The paper constructs finitely many compact smooth profile families and homotopies, uniformly in the true orientations, branch choices and rectangle aspects. For maximum parameter dimension $d$, take $p>2d$. Morrey gives Hölder-$1/2$ seminorm at most $B^2$ except with probability $O(B^{-p})$, by its $p$-moment bound. A mesh of spacing $B^{-6}$ costs $O(B^{6d})$ specified displacements and leaves $O(B^{-1})$ interpolation error. Chebyshev applied to the square-root displacement in (11) controls either sign of a fixed action displacement of size $\epsilon$, since then $|e^{-\Delta F/2}-1|$ is bounded away from zero. Thus, uniformly for the fixed exterior in question,

$$
 \zeta_\tau(B)
 \le C_{\epsilon,p,d}\left[B^{-p}
     +B^{6d}\{h_*+(P(B)+B)/M_*+\bar e_\tau\}\right].              \tag{12}
$$

Take $D>10d+10$, then $C_0$ large enough for the strip and variation terms. The clean terminal allowance is $\sup_\tau\bar e_\tau=O(B^{-D})$. The weaker condition $B^{6d}\sup_\tau\bar e_\tau\to0$ already suffices for a probability tending to zero. **CITED** [OpenAI, p. 26, lines 25–56, and p. 27, lines 16–44 and p. 28, lines 1–9][paper].

**PROVED.** For (3.59) first adjoin independent Haar $g_X$ at **free coarse vertices**, fixing $g_X=1$ at pinned boundary vertices, and write $\omega=\Phi(g)\widetilde\omega$. In the original joint sampling law $\omega$ and the whole collection $g^{\rm true}$ are independent. At a fixed vertex $v$ let $\mathcal G=\sigma(g_X^{\rm true}:X\text{ any coarse vertex})$ and let $\mathcal O_v$ record the original pins and all true retained spins on and outside its collar perimeter. The one-vertex input is

$$
 \Pr(\mathrm{Bad}_v\mid\mathcal G\vee\mathcal O_v)\le\zeta .        \tag{13}
$$

Always use compatible pins. An essential uniform bound suffices under the specified laws. The finite Gibbs specification also gives a canonical conditional law at every deterministic perimeter assignment. In (13) the test ranges over **all** neighboring trial orientations, center values and allowed bounded endpoint logarithms. The two extended trial profiles agree outside the star. Their action-displacement difference is exactly the incident-star difference, so apply (12) at tolerance $\epsilon/2$. No conditioning on the relative ring configuration $\widetilde\omega$ occurs in this probability estimate.

For a finite set $E$ choose at least $|E|/C_{\rm col}$ vertices with disjoint enlarged collars by bounded coloring. Conditional on all true $g$, the other chosen events are exterior-measurable for each selected collar. Successive use of (13) and then integration over $g$ give $\Pr(\cap_{v\in E}\mathrm{Bad}_v)\le\zeta^{|E|/C_{\rm col}}$. In the **subsequent** disagreement coupling fix $\widetilde\omega$. The orientation law is proportional to $e^{-F(\Phi(g)\widetilde\omega)}\,dg$. At a good vertex the incident change is at most $\epsilon$ for every neighbor assignment. Its conditional density thus dominates $e^{-\epsilon}$ times Haar, including after averaging over unrevealed neighbors. This is valid also under common left rotation away from the pinned boundary. Conditional resampling along an adaptive path preserves each marginal by the tower property. With $\alpha=1-e^{-\epsilon}$, for a specified path $\gamma$ of $r$ tested vertices its failure weight is at most

$$
 \mathbb E\alpha^{\#\mathrm{good}(\gamma)}
 =\mathbb E\prod_{v\in\gamma}[\alpha+(1-\alpha)1_{\mathrm{Bad}_v}]
 \le(\alpha+(1-\alpha)\zeta^{1/C_{\rm col}})^r.
$$

Choosing $\epsilon$ small and then $B$ large beats the bounded-degree path count. This controls the charged expectation at distance from arbitrary compatible boundary pins in (3.61). In unpinned tori of periodic sides at least $Cs$, the resulting bound for Haar-centered one-site $O$ and bounded one-site $O'$ is $\left|\mathbb E\,O(q_x)O'(q_y)\right|\le C\|O\|_\infty\|O'\|_\infty e^{-c d(x,y)/s}$. To obtain the unpinned two-site bound (3.62) the paper conditions again on a coarse boundary separating the first site from the second. The preceding estimates must apply with those pins, or one must prove the corresponding path estimate directly in the law being used. **CITED** [OpenAI, p. 27, lines 1–22, p. 28, lines 1–43 and p. 29, lines 1–10][paper].

**PROVED as a sufficient alternative.** Under each outer law needed by the consumer it would suffice directly to bound the sum of $\mathbb E\alpha^{\#\mathrm{good}(\gamma)}$ over simple length-$r$ paths from a specified vertex by $Ce^{-cr}$. Summing over lengths then gives the required distance tail. A plain summable sequence gives its own tail, which need not be exponential. For example, if the number of paths is at most $C\Delta^r$, it suffices that uniformly on them $\Pr(\#\mathrm{good}<\theta r)\le C e^{-\kappa r}$ with $\kappa>\log\Delta,\ \Delta\alpha^\theta<1$. Split the expectation on the two events to prove this. Merely estimating the event that *every* vertex on a connected path is bad does not bound the mixed products in the expansion: the bad vertices in a subset can be separated by good vertices. A one-vertex annealed bound likewise supplies only the first moment. As a logical diagnostic, a single Bernoulli variable shared by all vertices gives every all-bad path the same small probability. This is not a spin Gibbs counterexample.

## How much can one ambient marginal buy?

**PROVED.** A uniformly priced separator does give a sufficient condition from exactly one law. For each initial square $c$ let $K$ contain its boundary, lie inside the free part of the padded collar and be disjoint from the exterior reveal. It can be $c$ including its interior. Put $W(K)=\sum_{xy:\,x\in K,y\notin K}|b_{xy}|$. Compare the finite-volume conditional densities in $K$ at two full outside assignments. The internal action cancels, and each crossing real part varies by at most two. The unnormalized ratio and the reciprocal ratio of normalizers are each bounded by $e^{2W(K)}$. Integrating one boundary against the ambient Gibbs exterior and averaging the other over completions of the given outside rings yields, for any nonnegative $K$-measurable $Y$,

$$
       \mathbb E[Y\mid T_{\rm out}=\tau]\le e^{4W(K)}\mathbb E Y .
       \tag{14}
$$

This proof permits signs, right twists and the specified original pins. It does not compare a free density with one in which some coordinates of $Y$ have themselves been pinned. That is the reason for padding the collar.

Minimize this price over permissible $K$ separately for each initial cell. With $\Theta=\max_c\inf_K e^{4W(K)}$, after two long steps the outside-conditional tolerance is bounded by $(8B)^2(L_1L_2)^{q+2}\Theta e(R)$. Across a full schedule a sufficient one-law tolerance is

$$
             e(R)\le cB^{-D}\,[\Theta\prod_i G_i]^{-1}.
             \tag{15}
$$

Pay the change of law **once**, upstream, and keep subsequent cuts in that same conditional field. Alternatively apply (14) at the terminal scale to the already propagated ambient excess. For a side-$R$ initial square the universal upstream choice is $\Theta\le\exp(16B(R+1))$, since $4(R+1)$ bonds leave its vertex set. If actual weighted cuts are small the price can be much less. Equation (15), or spare room of that size in an existing budget, proves the desired conditional exit from a single marginal. It does not follow numerically from an arbitrary bound denoted $e(R)$. For instance, with starting allowance $B^{-2}(R/R_*)^p$ the explicit test is $\log\Theta+\sum_i\log G_i+(D-2)\log B\le p\log(R_*/R)+O(1)$. For a given starting law this inequality can be checked before the rerun. The earlier two-cut accounting supplied no uniform bound on that exterior factor. Direct bounds on the **tilted** exceptional masses in (7) can cost much less than a uniform density-ratio comparison. If the same initial excess bound is supplied for every induced Gibbs law with every compatible separating perimeter fixed, (8)–(12) apply separately at each such perimeter with $\Theta=1$ in the accounting. The premise in this brief quantifies the cells of one ambient law and thus does not supply that stronger input.

### Paying for paths through both cuts

**PROVED.** There is a sufficient path hypothesis formulated entirely in the original Gibbs field. Let $Z_v=M_*^{-2}\sum_{c\subset C_v}X_c^{h_*}$ for the full fine squares used in a padded collar $C_v$. In (12) let $d_B$ be the right-hand side with $\bar e_\tau=0$, and put $A_B=C_{\epsilon,p,d}B^{6d}$. Hold all true $g$ fixed. One can fix the entire microscopic exterior of $C_v$ in (11)–(12), since its influence is through the same spin perimeter. Integrating (12) against any nonnegative exterior-measurable $Y$ gives

$$
 \mathbb E[1_{\mathrm{Bad}_v}Y\mid g]\le
 d_B\mathbb E[Y\mid g]+A_B\mathbb E[Z_vY\mid g].                   \tag{P}
$$

At fixed true orientations, for disjoint padded collars the other indicators and their $Z$'s are exterior-measurable. Iterate (P) and use the independence of true $g$ and true spins. For any separated selection $I$ from a path,

$$
 \Pr(\text{all }I\text{ bad})\le
 \mathbb E\prod_{v\in I}(d_B+A_B Z_v).
$$

It suffices that $\mathbb E\prod_{v\in J}Z_v\le a_B^{|J|}$ for every separated subset $J$ of these paths, in each outer law needed at the end. Then coloring each subset in the path expansion gives a length-$r$ cost at most $[\alpha+(1-\alpha)(d_B+A_Ba_B)^{1/C_{\rm col}}]^r$. Taking $a_B=O(B^{-D})$, or $B^{6d}a_B\to0$, supplies summability with exponential decay.

With $Y=1$, (P) gives the annealed one-vertex bound $d_B+A_B\mathbb E Z_v$ from the ambient input alone. The mixed moments have their own two-cut recursion. From the good-pin bound and the bare charge, *pointwise* on the parent ring,

$$
 X_Q^{h^+}\le B1_{\{r_Q>L^{-q}\}}\le
 \frac{8BL^q}{t_h}\sum_{c\subset Q}\mathbb E[X_c^h\mid\partial Q].
$$

For $k$ parents in separated collars (also for cells meeting only on shared boundaries), condition on all their boundaries and the outside spins. Their interiors factor. For one child selected in each, the expectation of the product of the conditional means equals the expectation of the product of the child excesses under this same outer Gibbs law. Summing the choices gives

$$
 \mathbb E\prod_{i=1}^k X_{Q_i}^{h^+}
 \le G^k\,\max_{c_i\subset Q_i}\mathbb E\prod_{i=1}^k X_{c_i}^h .
$$

For two long cuts the cost per selected collar is $(8B)^2(L_1L_2)^{q+2}$. It is raised to $k$, with a geometric constant per collar when the normalized fine-square sums in $Z_v$ are expanded. No unconditional independence of parent rings was used. Small first moments treat exactly $k=1$. A bound for all $k$ is extra input, verifiable for example from the uniform conditional bounds on disjoint collars in the ferromagnets below. This identifies what to measure along paths if a uniform bound at every exterior is too strong.

**PROVED limitation of a first-parent substitution, in an actual Gibbs field.** Consider the disjoint four-cycle torus of row 2204. Each cycle has strength $B$, one central right twist $-1$ on edge $30$, and zero couplings to the other cycles. Its energy exponent divided by $B$ is $x_1\cdot(x_0+x_2)+x_3\cdot(x_2-x_0)$. Maximizing first in $x_1,x_3$ shows that the two norms are equal at a maximum, $x_0\perp x_2$, and all signed bond real parts there equal $1/\sqrt2$. For fixed $1/\sqrt2<k<1$, compactness gives a strictly positive energy loss whenever any real part exceeds $k$. An open set arbitrarily close to the maximum gives a positive Haar denominator. Every unit-square excess at $h=kB$ therefore has ambient expectation $O(B e^{-c_kB})$. Put an active unit square at the lower-left corner of a larger first parent, so that $x_0,x_1,x_3$ lie on the parent boundary. Fix those three spins at $1$. The remaining spin $x_2$ has density proportional to $e^{2B\operatorname{Re}x_2}$, irrespective of the other parent pins. Its unit-cell horizontal Hessian is $B(1+\operatorname{Re}x_2)/2$. The probability of exceeding $kB+1/8$ tends to one, by the same positive-cap energy comparison. Continuity gives positive-marginal neighborhoods with large conditional risk for each sufficiently large $B$. This is the *same* ambient field. The exceptional first-parent rings can be charged in (8). The example has no influence across a buffered terminal collar and gives no counterexample to (13).

The two systems in row 2215 §7 instead compare a rough pinned box with a larger box in which those pins have become free. Its exponential change in the stiffness tail tests using an estimate from the first law on the second. Neither that comparison nor an arbitrary reweighting establishes failure of the actual orientation event under this brief's hypothesis. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-2davg-astra62.md:180–188` and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spinsew-opus.md:109–141`.

## Two nonuniform ferromagnetic tests

### A terminal mean with a diverging worst-pin ratio

**PROVED.** This family tests the exact entrance to (11). Fix $D>10d+10$, let even integers $n\to\infty$, set $B=n^{7/D}$, $j=1/n$, and use even tori large enough for the coarse collars. Give disjoint horizontal dimers $(2i,y)(2i+1,y)$ strength $j$, except for one dimer of strength $B$. Initially give every other edge strength zero. All twists are identity. Use sides $\ell=n^3,n^4,n^5$, with $R_*=n^5$ and $h_\ell=j^2/\ell$. Geometry and estimates below hold for every translated square of these sides, with no periodic self-identification.

For a dimer with an integrated endpoint, the normalized relative quaternion has density $p_J(g)\propto e^{J\operatorname{Re}g}$ against Haar, independently of a fixed other endpoint. Twisting the bond can be undone at the free endpoint, so its contact cancels its current variance. Only tangent horizontal dimers contribute to the constant-field Hessian. There are $\ell/2$ on each horizontal boundary row for even $\ell$, under either alignment. Thus

$$
 H_\ell=\frac1{2\ell^2}\sum_{e\ {\rm tangent}}J_et_e\,P_{\rm hor}, \tag{16}
$$

where $P_{\rm hor}$ projects onto the three horizontal color components. At a fixed padded exterior, these dimer relative quaternions are independent whenever the whole dimers avoid the pinned data, as they do for the test cells in (10). This is an actual specification at every such exterior. In particular (7) cancels intermediate $Z$'s with no residual exterior tilt on a union of whole free dimers.

Let $m_J=\mathbb E_{p_J}\operatorname{Re}g$. Since $m_0=0$ and $m'_J=\operatorname{Var}_{p_J}(\operatorname{Re}g)\le1$, $m_j\le j$. For large $n$, the single strong edge contributes at most $B\le\ell j^2/2$. To exceed $h_\ell$ in (16), the centered sum of the weak real parts must exceed $\ell j/2$. The bound $\Pr(\sum_{i=1}^m (T_i-\mathbb ET_i)>t)\le e^{-t^2/(2m)}$ for independent $T_i\in[-1,1]$ follows by integrating twice the bound $1$ on the second log-mgf derivative (the tilted variance), then optimizing the exponential Markov bound. With $m\le\ell$ this proves

$$
 \sup_\tau\mathbb E_\tau X_c^{h_\ell}
 \le \frac{j\ell+B}{2\ell^2}\exp(-\ell j^2/8).
 \tag{17}
$$

On a square away from the strong edge, an open set of nearly aligned tangent dimers has eigenvalue arbitrarily near $j/(2R_*)=(n/2)B^{-D}$. Its Gibbs probability is positive. Thus (3.55)'s *input* of a uniform terminal bound $H_{R_*}\preceq C B^{-D}I$ fails for every fixed $C$ on these chosen sides. Nevertheless $h_{R_*}=B^{-D}$ and (17) proves (11)–(13). There are genuine nested cuts with side factors $n,n$. Here (16) evaluates the tilted excess directly at **each** side. The prescribed Fourier long-step schedule is tested in the next family. Even multiplying the first exponential tail by two factors $8B n^{q+2}/t_h$ with $q=\log B,\ t_h\gtrsim B^{-D}$ leaves $o(B^{-D})$, since $\ell j^2\ge n$.

A connected version gives every formerly zero edge strength $\delta=e^{-n^2}>0$. At fixed pins on a square of side $\ell$, the log weight changes uniformly by $C\delta\ell^2$. For a unit constant test, the contact changes directly by $C\delta$ and the microscopic current by $C\delta\ell$, while the original magnitudes are bounded by $CB,CB\ell$. Comparing normalized densities in the first and second moments of the current thus gives
$\|H_\ell^\delta-H_\ell^0\|\le C\delta(1+B)^2\ell^4$ when $\delta\ell^2\le1$. For the probability in (17) surround all tangent dimers by a union of whole dimers in the free buffer, of size $O(\ell^2)$. Given any completion outside this union, its spin density differs from the independent dimer law by a factor bounded above by $e^{C\delta\ell^2}$, since only the newly added bonds can cross it. Thus (17) persists with that multiplier and an additive $C\delta(1+B)^2\ell^4$ in the excess. These errors are smaller than every fixed inverse power of $n$, also after the stated two charges. The diverging worst-pin ratio persists. This proves the required outside mean for a strictly positive, inhomogeneous ferromagnet with actual bare maximum $B$.

There is a second check directly on the bad-star test. At zero background only dimers with both endpoints retained can contribute to the coarse action. In a changed star there are $O(s)$ such edges for $s=R_*M_*$. The smooth relative profiles vary by $C/s$ between adjacent sites, so their entire action displacement is bounded by $C(j+B/s)$ at **all** true rings and all allowed trials. For the connected perturbation, each changed coarse cell action differs from its original value by at most $C\delta s^2$, directly by comparing its finite integral. This is $o(1)$ because $s$ grows polynomially in $n$. The bad-vertex event is empty for large $n$ at each fixed $\epsilon>0$. This verifies the consumer independently of the Hessian argument, including partial reveals. Sparsity of the strong interactions is doing real work in this family.

### An untwisted start on which the long-step clipping is active

**PROVED.** This second family tests the scheduled long gain at a genuinely nonpointwise *high* ceiling. Let $R$ be the first even integer $\ge B$, $N=R-1$, $k=R^{-2/3}$. On tori with periods divisible by $2R$ place $N$ horizontal chains of length $R$ in each active $R$-square, one in each interior row joining the two vertical sides. Alternate active and inactive columns of $R$-squares, so all chains have disjoint vertices. Each chain has one bond of strength $k$, all others strength $B$. Give unused edges strength zero for the reference calculation and then strength $\delta=B^{-12}$ for the connected example. The initial ambient measures are unpinned. All specifications below refer to their own reached fields. The zero-background law is used for an explicit bounded comparison only.

For one reference chain, product Haar in one spin and all relative bond variables gives an end-to-end relative density $z=p_B^{*N}*p_k$. This law is unchanged if any single chain spin is fixed. The central strong increment has quaternion mean $m_B$ real, with $1-m_B\le C/B$: put $u=1-\operatorname{Re}g$, whose Haar density is proportional to $\sqrt{u(2-u)}$ on $[0,2]$. The numerator for $\mathbb E_B u$ is $O(B^{-5/2})$ after removing $e^B$, and the denominator is at least $cB^{-3/2}$ by integrating $0\le u\le1/B$. Thus $m=m_B^N\ge c>0$. The $C^2$-Taylor expansion $p_k(g)=1+k\operatorname{Re}g+O(k^2)$ and convolution with a probability give

$$
 -D_a^2\log z(g)=km\,\operatorname{Re}g+O(k^2),\qquad
 |D_a\log z(g)|\le k
 \tag{18}
$$

for every unit color $a$. Indeed $\mathbb E\operatorname{Re}(gU^{-1})=m\operatorname{Re}g$ for the product $U$ of the strong increments, $D_a^2\operatorname{Re}g=-\operatorname{Re}g$, and the first logarithmic derivative is a positive weighted mean of the weak score. Also $\mathbb E_z\operatorname{Re}g=m m_k\le k$.

Inside any translated $R$-square, only chains spanning its full horizontal width on an interior row can have two pinned ends. Every other interior segment integrates to a pin-independent constant. Each spanning chain contributes (18) to its horizontal quadratic form: a normalized constant horizontal twist rotates its right endpoint through the full angle relative to its left. Top and bottom tangent rows have deterministic cost at most $B/R$. There are at most $N$ spanning chains. Take $h_0=kmN/2\asymp B^{1/3}$. On an aligned active square with every boundary spin at $1$, the horizontal Hessian is at least $kmN-O(Nk^2)$. Compactness and positivity of the Gibbs density give an open set of positive probability with $H_c[A]>h_0+1$. The total unregularized noise target has a negative direction on that set.

For **every** boundary assignment of a parent of side $LR,\ L\ge2$, each chain contributing a spanning term on an interior child row contains at most one fixed parent spin. Thus the reference relative endpoints of those chains have independent $z$ laws. The same fixed-child-pin comparison as after (17) gives $\|H_c^\delta-H_c^0\|\le C\delta(1+B)^2R^4=o(1)$, including on the open witness set. Conditional on all other spins, the free vertices of these at most $N$ chains see at most $CR^2$ newly added edges, so their joint relative-event probability is at most $e^{C\delta R^2}$ times its reference probability. If $H_c^\delta$ exceeds $h_0$, then (18), $B/R=O(1)$ and $m\ge c$ force the sum of the centered real parts of the spanning relatives to exceed $c'N$. Applying the log-mgf bound above gives $e^{-c''N}$, uniformly over every compatible parent pin, all translates, and all outside completions off these chains with their stated pins. If there is no spanning chain this excess is zero for large $B$. Hence the ambient excess is at most $Be^{-cR}$ and

$$
 \sup_\xi r_Q(\xi)\le L^2e^{-cR}\le L^{-q},\qquad
 L=\lceil e^{\sqrt{h_0\log B}}\rceil,\quad q=\log B,
$$

for large $B$. In particular (6) really can be run after the separating cut in a strictly positive, nonuniform ferromagnet. Independent-chain comparison supplies the tail under the relevant pinning.

As an independent check on this family's path to the exit, Haar integration by parts gives $\mathbb E_z[-D_a^2\log z]=\mathbb E_z(D_a\log z)^2\le k^2$. In the connected model, comparison on the free chain vertices changes the mean of the sum of the signed reference curvatures by at most $CNk(e^{C\delta R^2}-1)$, using (18)'s absolute bound. The variability due to the other bonds in the pinned child Hessian is already covered by $C\delta(1+B)^2R^4$. In $H_Q^\xi\preceq L^{-2}\sum_c\mathbb E_\xi H_c$, this yields a **newly derived** all-pin ceiling $B/R+Nk^2+o(1)\le3$ for every parent and every translate. Starting from this output, the short-step **inequality** proved above (or clean (3.52) with no risk) reaches $B^{-D}$, and (11)–(13) give the outside-conditional bad-vertex estimate. With the scheduled first long step, $\log(R_*/R)\le \sqrt{h_0\log B}+O_D((\log B)^2)$, within (3.9). Even $Be^{-cR}$ multiplied by the full tolerance product of (9) is $o(B^{-D})$ on this schedule. The direct variance argument justifies the stronger intermediate ceiling independently of the clipped Fourier calculation. Neither family starts from the published conclusion (3.54).

## The circle control and the four-dimensional decision

**PROVED (O(2) bracket).** For a circle bond with phase $\theta_y-\theta_x+\alpha_e$, $s_e=\sin(\theta_y-\theta_x+\alpha_e)$ has derivative $D_us_e=t_e(u_y-u_x)$. In the quaternion algebra the additional term is $(\eta_y+\eta_x)\times s_e$. At constant color it supplies the factor two in (3). The one-dimensional Lie algebra is abelian. It has no perpendicular color for the extraction in (3.12) and no nonzero $A'=-a\times A$. Inserting the bracket field in the main test now gives $Y_i=0$, and the *second pairing* in (3.43), $\sum_i\mathbb E[(\partial_iJ(A))Y_i]$, loses the entire $vI_\chi T$ signal. An annular logarithm or a positive conditional Gaussian alone supplies no positive numerator for this test. The sewn law and the same-axis integration by parts still exist. **CITED** [OpenAI, p. 13, lines 35–48, p. 14, lines 1–8, and p. 23, lines 13–26][paper].

**PROVED (angular fluctuation versus contact).** To see exactly what survives, let $e^{-F(\theta)}d\theta/Z$ be a planar one-site marginal with $F''\le a$, $a\ge0$. Such an angular Hessian bound follows for a buffered site by taking a profile equal to one there and zero at the pins. Rotate all intermediate spins in the integral. Its second derivative is at most the bare contact $b\sum(\nabla f)^2$ by variance subtraction. A radial logarithmic cutoff in a disk of radius $s_0$ has differences bounded by $C/((1+r)\log s_0)$ on radius-$r$ shells, giving $a\le Cb/\log s_0$ for large $s_0$. For $z=\cos\theta$, $Y=\nabla z$, $M=\mathbb E z^2$, one has $|Y|^2=1-z^2,\ \mathrm{div}\,Y=-z,\ \nabla_Y Y=-zY$. Integration of $\mathrm{div}(zY)$ and $\mathrm{div}((YF)Y)$ gives

$$
 \mathbb E z YF=1-2M,\qquad
 \mathbb E(YF)^2=\mathbb E[F''|Y|^2-2zYF]\le a+2,\qquad
 (1-2M)^2\le M(a+2).
$$

This is an actual angular fluctuation bound. The bond contact for the planar generator $J$ contains $-J^2=I$, and is $q_x\cdot q_y$. In the O(3) seed $J_v q=v\times q$ instead has $-J_v^2=I-vv^T$. There the contact is $q_x^{\perp v}\cdot q_y^{\perp v}$, whose mean is bounded by $\sqrt{(1-\mathbb E(v\cdot q_x)^2)(1-\mathbb E(v\cdot q_y)^2)}$. The missing projector prevents this inference in the plane. On an isolated untwisted planar bond the common direction is Haar and $M=1/2$ in every in-plane direction, while the relative-angle density $e^{b\cos\theta}/Z$ concentrates at zero and the contact tends to one. Comparing a closed complement of a small arc with a smaller open arc proves that concentration. The contact diagnostic makes no claim about the current covariance of a whole square. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spintemplate-astra62.md:259–265` and [OpenAI, O(3) preliminary estimates, lines 87–105][o3local] and [lines 649–681][o3].

**ARGUED (4D method choice).** The Wilson SU(2) field consists of link variables weighted by plaquette terms. The present field has site spins weighted by nearest-neighbour quaternion bonds. Its left-rotation bond current, Hessian, two-dimensional band sum and orientation observable belong to that measure. Fubini gives the cut-law identity (7) for a Wilson action once a complete interface of link variables is retained and all plaquette factors are correctly assigned. This is the part available without a new estimate. For a 4D probe the weaker candidate target is a path-weight or separated mixed-excess estimate under the **actual** sewn Wilson law at all outer pins required by its observable. An outside-conditional bound is a sufficient way to prove it. Both would need a specified physical deformation, its own current and exceptional-set price, and a connection to a gauge-invariant observable. The spin examples prove neither bound in 4D. **CITED** `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-spintemplate-astra62.md:269–281`.

**Verification.** **CHECKED by the row 2240 author and the row's gain probe** against the paper's two random test families and the complex crossed contraction. The sharpened physical-ring estimate (4) conditions the second moment of each test directly on true rings. Equations (16)–(18) supply distinct analytic controls on two explicit families. The new results are hand proofs relative to the specified analytic inputs. The three requested notes were read in this pinned checkout. The companion checkout named in the brief was unavailable. No numerical or enumerated finite proof step was used. A remote availability probe returned exit 255 before any Lean job. The gain probe checked the clipped long and short steps against the PDF. A separate row 2240 probe checked the separator comparison, path products, and the boundary and perturbation estimates in both Gibbs families. These are scoped checks. A full independent review of this note is pending.

[paper]: https://raw.githubusercontent.com/openai/math/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf
[o3local]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L87-L105
[o3]: https://github.com/openai/math/blob/4eaee87548250b2682affda7d05d947c05554bae/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/build/sections/preliminary.tex#L649-L681

RESULT: PROVED the clipped small-risk gain, the two-cut tolerance charges, and the coarse charged-orientation exit from exterior-conditional terminal excess, from a separator price covered by the one-law budget, or from sufficient separated path moments. Explicit strictly ferromagnetic families realize the nonpointwise terminal and high-stiffness tests. The unpriced attempt to derive (3.59) from one-vertex means leaves the exterior tilt uncontrolled. O(2) loses both the bracket signal and the projector contact saving. The first unproved general step is control of the exterior-tilted exceptional mass or of mixed excesses along paths at the ordinary one-field tolerance. No Gibbs counterexample to the general exit and no four-dimensional estimate are established here.
