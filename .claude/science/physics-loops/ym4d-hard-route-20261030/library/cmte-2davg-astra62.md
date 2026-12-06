# Row 2204 · Gibbs boundary averages in the two-dimensional O(4) long step

Repository revision `f6167a150492b949fef3fe76e802ea3bdbb6b71f`. The finite-cell stiffness, quaternion Ward identity and Fourier variance argument used here are due to OpenAI. [Sharp mass bounds for the two-dimensional O(4) model][o4]

## The averaged class on one page

**PROVED by hand, using the cited O(4) estimates of OpenAI.** The signed first-moment bound $\mathbb E H_c\preceq hI$ permits a negative eigenvalue in the paper's conditional covariance. An expectation of the **positive excess** does give two consecutive long steps. The price is a small, scale-dependent tail allowance.

Fix the bare bound $b\le B$, with $B$ sufficiently large, and a final side $S_*$ with $\log(2+S_*)\le16B$ as in OpenAI. Use $p=4+\log B$ throughout both cuts. A sufficiently large constant $p$ independent of $B$ also works. At side $R\le S_*$ and running ceiling $h$, require for each cell used at that side

$$
 \mathbb E_{\pi_c}\big[(\lambda_{\max}(H_c)-h)_+\big] \le
 e_B(R),\qquad e_B(R)= B^{-2}(R/S_*)^p. \tag{A}
$$

Here $\pi_c$ is the restriction of **one ambient Gibbs field** to the boundary of $c$. Apply the condition in each finite torus separately. The constants are uniform in its size, strengths and right twists. The class controls $\mathbb E_{\pi_c} H_c\preceq (h+e_B(R))I$. The quantity that decreases is the upper ceiling certified with this excess budget.

For $A_0\log B\le h\le B$, set $L=\lceil\exp\sqrt{h\log B}\rceil$ and require $S=LR\le S_*$. There is a fixed $C_*$ such that the parent satisfies the **same** condition (A) at

$$
 h^+=h-\pi^{-1}\log L+C_*\log B,\qquad e_B(S).
 \tag{B}
$$

Take $A_0$ sufficiently large for (B) to be a strict gain of order $\log L$. The risk at a fixed parent pin is the conditional probability that some child exceeds $h+1/8$. If this risk exceeds $L^{-q}$, the bare bound charges at most $B$ to the parent's positive excess. Under the reached parent law the total charge is at most $8B L^{q+2} e_B(R)\le e_B(S)$, with $q=p-4$. For every other parent pin, smooth regularization of the noise preserves the precision required for OpenAI's variance gain.

Thus (B) can be applied twice whenever both inputs are in the long regime and the final side is admissible. In particular start at $R=1,\ h=b=B$ for arbitrarily large $B$. The initial excess vanishes by the bare contact bound. At the second step the only running input is (A) for the intermediate squares under their sewn Gibbs law. The allowance is conservative and can be extremely small at the first scale. Applicability to a four-dimensional measure would require its own stiffness, moment and tail estimates.

## The law and the stiffness at two cuts

**CITED (OpenAI).** On $Q(S)=\{0,\ldots,S\}^2$, a boundary ring consists of all boundary spins. For an oriented edge let $t_e+s_e=q_yU_eq_x^{-1}$ be its real and imaginary parts. Use $w_e=b_e$ in the interior and $w_e=b_e/2$ on tangent boundary edges. For a constant real $3\times2$ field $A$, put $X_Q=S^{-1}\sum_e w_e s_e\cdot A_{\mu(e)}$. At a fixed pin $\xi$, $H_Q^\xi[A]$ is $S^{-2}\sum_e w_e\mathbb E_\xi t_e |A_{\mu(e)}|^2-\operatorname{Var}_\xi X_Q$. In particular $H_Q^\xi\preceq bI$ for $|b_e|\le b$. OpenAI's (3.16) is the Hessian of the *ring action* along a scalar rotation. The total-variance formula for a constant field is on the same page, immediately after (3.19). OpenAI's long-step choice is $v=h+1,\ c_0=1/2$, when $h$ is sufficiently large compared with $\log B$. [OpenAI, pp. 13, 15–17 and 25, (3.4)–(3.5), (3.16)–(3.21) and §3.8][o4]

**PROVED (sewing).** Fix a finite ambient Gibbs system $\Lambda$, for example a periodic torus large enough to contain the squares. Write $\pi_Q$ for its marginal law on $\partial Q$. Let $Z_Q(\xi)$ be the unnormalized pinned integral including the tangent half-weights. Tile $Q$ by $L^2$ cells of side $S/L$. With $\eta$ the *new* ring spins and $\omega_c=(\xi,\eta)|_{\partial c}$, the next cut law is

$$
 K_Q^\xi(d\eta)=\frac{\prod_{c\subset Q} Z_c(\omega_c)}{Z_Q(\xi)}\,d\eta,
 \qquad
 \pi_Q(d\xi)=\frac{Z_Q(\xi) Z_{\rm out}(\xi)}{Z_\Lambda}\,d\xi. \tag{1}
$$

Here $d\eta,d\xi$ are products of normalized Haar measures, each distinct vertex counted once. $Z_{\rm out}$ integrates the exterior with the complementary edge weights. At fixed rings the interior integrals factor because no bond joins two different interiors, and the two half-weights on a seam add to its full weight. Integrating the product proves both normalizations. If a larger square $P$ is first divided into squares $Q$, the joint law is $\pi_P K_P\prod_{Q\subset P}K_Q$. Substituting (1) cancels every intermediate $Z_Q$, leaving $Z_{\rm out,P}\prod_c Z_c/Z_\Lambda$ times Haar on the distinct rings. Thus projecting gives exactly the ambient marginal at either cut. A calculation done with a detached cell's free boundary law instead would omit $Z_{\rm out}$.

**PROVED (two exact decrements).** Write $\bar H_Q=\int H_Q^\xi\,d\pi_Q$, $j_Q=L^{-1}\sum_c\mathbb E_{\omega_c}X_c$, and

$$
 D_Q[A]=\int\operatorname{Var}_{K_Q^\xi}(j_Q(A))\,\pi_Q(d\xi).
$$

The contact term is additive with factor $L^{-2}$. At fixed $\xi$, total variance splits the current variance into $L^{-2}\sum_c\mathbb E_{K_Q^\xi}\operatorname{Var}_{\omega_c}X_c$ and $\operatorname{Var}_{K_Q^\xi}j_Q$, since $X_Q=L^{-1}\sum_c X_c$ and the interiors are conditionally independent. Integrate over $\xi$. If $P$ has $L_2^2$ children $Q$, each with $L_1^2$ children $c$, the two substitutions give

$$
 \bar H_Q[A]=L_1^{-2}\sum_{c\subset Q}\bar H_c[A]-D_Q[A],\qquad
 \bar H_P[A]=(L_1L_2)^{-2}\sum_{c\subset P}\bar H_c[A]
             -L_2^{-2}\sum_{Q\subset P}D_Q[A]-D_P[A]. \tag{2}
$$

The form $D_P$ uses the currents of the $Q$'s at the *coarser* cut. Both decrements are nonnegative. For every ambient law fixed as above, $\bar H_c\preceq hI$ reproduces the same ceiling twice. A long step needs a quantitative drop of order $\log L$ in the regime of OpenAI's (3.51). Equation (2) by itself gives only zero as a uniform lower bound on $D$.

[o4]: https://raw.githubusercontent.com/openai/math/4eaee87548250b2682affda7d05d947c05554bae/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf

## A negative eigenvalue under the homogeneous Gibbs law

**PROVED.** For arbitrarily large $b=B$, there is one ceiling $h$ for the Gibbs **mean** Hessian of every unit cell on all sufficiently large unpinned square tori, even allowing OpenAI's signed strengths and fixed right twists. On the homogeneous untwisted torus at that ceiling, OpenAI's long-step covariance $vI-H_c-c_0P_a$ has a negative eigenvalue on a set of positive Gibbs probability for every choice of the auxiliary axis $a$.

*Proof.* Give the torus $N$ sites, $2N$ unoriented edges and the positive coordinate orientation. Write $\tau_e=\mathbb E t_e$. Global left multiplication conjugates every bond quaternion and preserves the Gibbs law, so $\mathbb E (a\cdot s_e)^2=\mathbb E(1-t_e^2)/3$. For a real site function $f$, rotate $q_x$ by $\exp(t a f_x)$ on the left. Write $D$ for the derivative and $\mathcal A=-\sum b_e t_e$. The real and $a$ components of a bond rotate through $t(f_y-f_x)$. Haar integration by parts, first on $a\cdot s_e$ and then on $D\mathcal A$, gives

$$
 \mathbb E[(a\cdot s_e)D\mathcal A]=\tau_e(\nabla f)_e,\qquad
 \mathbb E(D\mathcal A)^2=\sum_d b_d\tau_d(\nabla f)_d^2
                       \le b\sum_d(\nabla f)_d^2 .
$$

This uses OpenAI's rotation calculation on a torus with no fixed site, so every $f$ is admissible. [OpenAI, pp. 13–14, (3.6)–(3.8)][o4]

The supremum of $(\nabla f)_e^2/\|\nabla f\|_2^2$ over nonconstant $f$ is the $e$-diagonal of the orthogonal projection onto gradients. The projection in this sentence uses the *unweighted* torus graph. Its diagonals are equal by edge symmetry and their sum is its rank $N-1$, so each equals $(N-1)/(2N)$. Cauchy–Schwarz and $\mathbb E(1-t_e^2)\le 2(1-|\tau_e|)$ now give, for every strength and twist profile,

$$
 b(1-|\tau_e|)\ \ge\ \frac{3(N-1)}{4N}|\tau_e|^2. \tag{3}
$$

Fix $1/2<d<3/4$. For all sufficiently large $N$ and then all sufficiently large $b$, uniformly in those $N$, (3) implies $b|\tau_e|\le b-d$. Indeed, if $b(1-|\tau_e|)<d$, its right side is at least $\frac{3(N-1)}{4N}(1-d/b)^2>d$, a contradiction. A unit cell has no interior spins. Its Hessian in direction $\mu$ is the scalar $(b_{e_1}t_{e_1}+b_{e_2}t_{e_2})/2$ on color space, from its two parallel edges. The two spatial directions have zero cross term. Thus $\bar H_c\preceq hI$ with $h=b-d$ for every unit cell. This is in the long regime, and the torus side can exceed both proposed parent sides.

Now take every strength equal to $b$ and every twist equal to $1$. When the four spins agree the horizontal eigenvalue of $H_c$ is $b$. On the color $a$ horizontal vector, the Gaussian covariance would then be $h+1-b-1/2=1/2-d<0$. Continuity gives a whole open neighborhood with this sign. For an explicit probability bound choose a Haar cap $U$ of radius $r>0$ so that $b\cos(2r)>h+1/2$. Conditional on all spins outside the four vertices, their joint density relative to product Haar is at least $\exp(-2bm)$, with $m$ the number of bonds incident on the four vertices. This follows by comparing the largest and smallest possible incident weights in the exponential. Hence the bad event has probability at least $\exp(-2bm)\operatorname{Haar}(U)^4>0$, also after (1) is used to sew the cell to its surroundings. A real conditional covariance must be positive semidefinite almost surely. This disproves the implication from the mean hypothesis to (3.17) with the published long-step parameters. The probability lower bound proves that the prescribed Gaussian fails to exist. A repair can still charge the magnitudes and probabilities of the offending eigenvalues.

## A long step at a parent pin with controlled conditional risk

**PROVED, with OpenAI's analytic estimates as cited inputs.** Use the regime of (B), $h\le B$. For a fixed parent pin $\xi$, put

$$
 U=\{\exists c\subset Q:\lambda_{\max}(H_c)>h+1/8\},
 \qquad r_Q(\xi)=K_Q^\xi(U).
$$

There is a fixed $q_0$ such that for any $q\ge q_0$, $r_Q(\xi)\le L^{-q}$ implies $H_Q^\xi\preceq h^+I$. This is a conditional assertion about the Gibbs law at that pin. All integrations by parts in its proof take place in the full augmented law at $\xi$.

**1. A Gaussian at every ring.** For each unit color $a$ let $P_a$ be the orthogonal projection onto the two spatial components of color $a$. Put $v=h+1,\ c_0=1/2$ and $C=vI-H_c-c_0P_a$. Choose a smooth probability density $\gamma$ supported inside $(1/8,1/4)$. Use spectral calculus with

$$
 f(s)=\int\max(s,t)\gamma(t)\,dt,\qquad
 \widehat C_c=f(C),\qquad E_c=f(C)-C .
$$

Then $\widehat C_c\succeq I/8$, $E_c\succeq0$, and $f(s)=s$ on $[1/4,\infty)$. The excess $E_c$ vanishes off $U$ and $\|E_c\|\le (b+c_0+1/4-v)_+$ everywhere by $H_c\preceq bI$. The scalar functions $f,\sqrt f$ have bounded first derivatives. Their matrix derivatives are bounded in this fixed dimension because in an eigenbasis each entry is multiplied by a divided difference bounded by the scalar derivative bound. This includes coincident eigenvalues. Both matrix functions commute with orthogonal conjugation.

Use OpenAI's augmented current (3.18), with $\widehat C_c$ for $C_c$. Explicitly, add to $j_Q(F)$ the sum $L^{-1}\sum_c(\sqrt{\widehat C_c}\,n_c+a n_{0,c})\cdot F(z_c)$, where $z_c$ is the cell anchor, $n_c$ is standard Gaussian in six dimensions and $n_{0,c}$ has covariance $c_0 I_2$. All primitive noises are mutually independent and independent of the rings. For a constant $A$, total variance gives

$$
 H_Q^\xi[A]=v|A|^2-\operatorname{Var}_\xi J(A)
                 +L^{-2}\sum_c\mathbb E_\xi E_c[A]. \tag{4}
$$

The last term lies between zero and $O(B)r_Q(\xi)|A|^2$. It increases the stiffness upper bound and must be charged against the variance gain.

**2. The moving base and the exceptional integrals.** Use the potential, Gaussian splitting and ring rotation from OpenAI (3.20), substituting $\widehat C_c^0=f(vI-H_c^0-c_0P_a)$ at the base rings $\omega^0=e^{-a\theta}\omega$. At fixed angle, the rings are Haar rotated, and each noise is orthogonally rotated and translated by a function of the preceding variables. The triangular change therefore has the same constant Jacobian. At fixed base the new potential consists of the original positive quadratic in the angle parameters, the ring action, and the noise squares with $\sqrt{\widehat C_c^0}$. These matrices are constant in the base-fixed derivatives. Smoothness, compact rings and Gaussian decay give OpenAI's commuting integration-by-parts identity (3.21), without a boundary term from $U$. [OpenAI, pp. 16–17, (3.18)–(3.21)][o4]

Write $\rho=L^{-1}\|\nabla\theta\|_\infty+L^{-2}\|\nabla^2\theta\|_\infty$ as in OpenAI. The original angle law comes from $n_0$ and is unchanged. For the required fixed $n$, (3.24) gives $\Pr_\xi(\rho>B^{-n})\le e^{-B^3}$. Let $T_{\rm bad}=U\cup\{\rho>B^{-n}\}$. Off $T_{\rm bad}$, $C_c\succeq3I/8$ at the physical rings. The conjugation estimate (3.15), with the rotation $-\theta$, gives
$\|C_c^0-O_c(\theta)^T C_c O_c(\theta)\|\le P(B)\rho$, since $O_c=\operatorname{Ad}(\exp(a\theta(z_c)))$ fixes $a$. Take $n$ large enough that this is $<1/8$. Both matrices then lie in the region where $f$ is the identity. This controls the base encountered by the change of variables using the risk of the *physical* cut. [OpenAI, pp. 15–16, (3.13)–(3.16), and p. 18, (3.24)][o4]

Below $P(B)$ denotes a polynomial whose coefficients and degree may depend on the prescribed accuracy, uniformly in $R,L,\xi$, as in OpenAI.

- **Hessian and current moments.** In (3.25) the three anchored matrices are $H_c^0,\widehat C_c^0,c_0P_a$. Off $T_{\rm bad}$ their sum is $vI$. Thus (3.16) and the same sampling and conjugation estimates give $\partial_u^2 V\le(v+B^{-N_0})\|\nabla u\|_2^2$ there, to the fixed accuracy $N_0$ of the band argument. Everywhere the Hessian upper bound is $P(B)\|\nabla u\|_2^2$, by (3.13), (3.22) and $\|\widehat C_c^0\|\le P(B)$. Also $\|J(F)\|_k\le P_k(B)L\|F\|_2$ for each fixed moment order $k$ and admitted band, by (3.13), (3.22) and the conditional Gaussian moments. These bounds use the paper's uniform *crude* moment estimates, which have no running-ceiling hypothesis. [OpenAI, pp. 14–15, (3.9)–(3.14), and pp. 17–18, (3.22)–(3.26)][o4]
- **Transverse derivative.** For $F\perp a$ the physical derivative of $j_Q$ is still (3.29). Differentiating the anchor conjugation of $\sqrt{\widehat C_c}$ and the rotation of $n_c$ gives the noise part of $2J(uF')$, $F'=-a\times F$, by conjugation equivariance. The deterministic drift is (3.31) with hats. Off $T_{\rm bad}$ it cancels the anchored $H_c$ term to the error in (3.32), since $F\perp a$ and $H_c+C_c=vI-c_0P_a$. On $T_{\rm bad}$ the uncancelled drift is bounded by $P(B)\|F\|_2\|\nabla u\|_2$, using (3.13)–(3.14), (3.22)–(3.23) and the uniform matrix bounds. This bound applies to the scalar linear functional of the coefficients of $u=\sum d_i u_i$ with $|d|\le1$ in (3.27), hence bounds the Euclidean norm of its whole error array. The non-anchor derivative of $\sqrt{\widehat C_c}$ is bounded globally by $P(B)L^{-1}N_c(\nabla u_i)$, by the derivative part of (3.15) and the divided-difference bound above. In physical variables this coefficient depends only on the rings and the direction. The independent $n_c$'s therefore give exactly the squared-error estimate of (3.33). Thus (3.28) incurs at most an additional $P(B)\Pr_\xi(T_{\rm bad})\|F\|_2^2$ in its squared error, up to increasing fixed constants. [OpenAI, pp. 18–19, (3.27)–(3.33)][o4]
- **Ward pairing.** In the total-covariance calculation of the uncentered defect (3.34), the additional term has absolute value bounded by $L^{-2}\sum_c\mathbb E_\xi |F_c^*E_cG_c|\le O(B)r_Q(\xi)\|F\|_2\|G\|_2$, by (3.22). The microscopic Ward identity (3.8) still cancels the contact before the leading-symbol replacement. This gives (3.35) to its prescribed accuracy. [OpenAI, pp. 14 and 19–20, (3.8), (3.34)–(3.35)][o4]

**3. A fixed exponent suffices.** Fix the moment orders, target accuracies and the bandwidth exponent $J$ of OpenAI §§3.5–3.7 first. Choose $A_0$ large enough for $L\ge B^{10J}$ and $\log L\le h$. The Hessian in (3.21) is tested on a *random* vector $Y$. To charge the bad event, use its everywhere upper bound and the deterministic gradient Gram bound in (3.27) or §3.7. Cauchy–Schwarz bounds its bad contribution by

$$
 P(B)\Pr_\xi(T_{\rm bad})^{1/2}\sum_i\|Y_i\|_4^2 . \tag{5}
$$

The tests are $Y_{pi}=J(G_p^r u_i)$ in §3.6.2 and $Y_i=J(G_i^{A'})/|k_i|$ in §3.7. Each has fourth norm at most a fixed polynomial in $B,L$ by the current bound above. The subscript $p$ in $Y_{pi}$ is OpenAI's auxiliary frequency index. Indeed the cutoffs have polynomial derivatives in $B$, all retained frequencies are $O(L)$, and a centered first difference of a trigonometric function is bounded by its continuum first derivative. There are $O(L^2)$ indices of each kind. The extra sum over $p$ with weights $|k_p|^{-2}$ therefore also costs at most a fixed polynomial. In particular (5) is charged even when $Y$ is concentrated on exceptional rings. The other new errors are the drift and Ward errors just bounded and the last term of (4). This lists all uses of the running covariance in (3.19)–(3.35). The subsequent two-color estimate, the crossed derivative bound and the variance quotient use these inequalities, the commuting identity, and deterministic Fourier estimates. [OpenAI, pp. 20–24, (3.36)–(3.51)][o4]

There are consequently fixed $d_1,d_2,m$ such that every new error at the required interfaces, including the summed Hessian errors, is bounded by $C B^{d_1}L^{d_2}(r_Q(\xi)+e^{-B^3})^{1/2}$ in the indicated test normalization, and $B^{-m}$ suffices for the accuracies used in §§3.6–3.7. The exponents here depend only on the already fixed estimates. Fix $q_0>2(d_1+d_2+m+2)$ after choosing $m$ for those accuracies. Then $r_Q(\xi)\le L^{-q}$ for $q\ge q_0$, $B\le L$ and $\log L\le16B$ make this bound $O(B^{-m})$. In particular the explicit choice $q=\log B$ works for all sufficiently large $B$. This fixes the allowance before either cut without a numerical value for any of OpenAI's polynomial constants.

Apply OpenAI's frequency argument (3.39)–(3.50) with these inputs. For each $|A|=1$ choose an imaginary unit perpendicular to both columns of $A$. With the paper's cutoff $\chi$, write $I_\chi=\int\chi^2=1+O(B^{-2})$. The reciprocal-square sum over its main annulus is $T=(2\pi)^{-1}\log L+O_J(\log B)$, and $T_w$ is the total weight in (3.38). For $W=\sum_i\partial_i^*Y_i$ the commuting identity and integration by parts give $\mathbb E_\xi W=0$ and, to the paper's fixed inverse-power accuracy,

$$
 \operatorname{Cov}_\xi(J(A),W)=v I_\chi T+O(B^{-N_*}),\qquad
 \mathbb E_\xi W^2\le v^2 I_\chi T/2+C[vT^2+v(v+T_w)]+O(B^{-N_*}).
$$

The first expression is the second pairing of (3.43). The second uses (3.44) with the exceptional contribution (5), and (3.45) for the crossed term. Cauchy–Schwarz gives the variance quotient (3.50). In the long regime its leading term is $2 I_\chi T$, giving (3.51),

$$
 \operatorname{Var}_\xi J(A)\ \ge\
 \pi^{-1}\log L-C_J\big(\log B+(\log L)^2/v\big).
$$

All constants are uniform in $A$ and $\xi$ subject to this one risk test, which itself is independent of $A$. Substituting in (4), using $v=h+1$ and $(\log L)^2/v=O(\log B)$, proves $H_Q^\xi\preceq h^+I$ for (B). Increase $A_0$ after fixing $C_*$ so that $C_*\log B\le (\log L)/(2\pi)$. This proves a positive long-step saving. [OpenAI, pp. 23–25, (3.43)–(3.53)][o4]

## Reproduction under the next cut

**PROVED.** At the actual parent marginal, (1), a union bound and Markov's inequality give

$$
 \int r_Q\,d\pi_Q
 \le \sum_{c\subset Q}\pi_c\{\lambda_{\max}(H_c)>h+1/8\}
 \le 8L^2e_B(R),\qquad
 \pi_Q\{r_Q>L^{-q}\}\le 8L^{q+2}e_B(R).
$$

On the complementary parent set the conditional step proved $H_Q^\xi\preceq h^+I$ in all directions. On the displayed exceptional set $(\lambda_{\max}H_Q^\xi-h^+)_+\le B$, since $h^+>0$ and OpenAI's bare contact bound (3.5) applies. Therefore

$$
 \mathbb E_{\pi_Q}(\lambda_{\max}H_Q-h^+)_+
 \le 8B L^{q+2}e_B(R)\le e_B(LR). \tag{6}
$$

The last inequality follows from $p=q+4$ and $L^2\ge8B$. It holds irrespective of correlations among the child pins. Apply (6) first to the $Q$'s in (2). Apply it again with $P$ as parent and those $Q$'s as children. The law of their pins in the second calculation is the projection of $\pi_P K_P$ in (1), exactly the $\pi_Q$ in the first output. In particular the bad conditional mass can grow after sewing. Its charge at the second step is at most $8B L_2^{q+2} e_B(L_1R)\le e_B(L_2L_1R)$. A bound under an isolated-cell law would have a different weight. For $\nu_0(d\xi)\propto Z_Q(\xi)d\xi$, (1) gives $\pi_Q(E)=\mathbb E_{\nu_0}[Z_{\rm out}{\bf1}_E]/\mathbb E_{\nu_0}Z_{\rm out}$. The proof of (6) uses the actual weights throughout.

For the homogeneous torus set $R=1,\ b=B,\ h_0=B$, take $h_{i+1}$ and $L_{i+1}$ from (B) at $h_i$, and $S_*=L_1L_2$. Choose any torus that contains this square without a periodic self-identification. The initial pointwise bound gives (A) with zero excess. For large $B$, $B/2\le h_1\le B$, so both steps are long and $\log(2+S_*)=O(\sqrt{B\log B})<16B$. The final mean is bounded in matrix order by

$$
 \bar H_{S_*}\preceq
 \left(B-\pi^{-1}\log(L_1L_2)+2C_*\log B+B^{-2}\right)I . \tag{7}
$$

At the intermediate side the running hypothesis used in the second step is (6). More generally the same two substitutions start at any admissible (A) for which the two long steps fit. The inequality $(\mathbb E c)^2/\mathbb E v\le\mathbb E(c^2/v)$, $v>0$, follows from Cauchy–Schwarz applied to $c/\sqrt v,\sqrt v$. It supplies neither the conditional law (1) nor the positive-excess estimate (6).

**PROVED (a genuinely nonuniform input).** An actual Gibbs family in OpenAI's signed/twisted local class satisfies (A) while the prescribed conditional covariance has a negative eigenvalue. Tile an even torus by disjoint blocks of two by two *vertices*. In each block keep the four cycle bonds of strength $b$, put the central right twist $-1$ on one vertical bond, and set interblock strengths to zero. The Gibbs law factors over cycles. Write the spins in cyclic order $x_0,x_1,x_2,x_3$ with the twist on $30$. The log weight divided by $b$ is

$$
 F=x_1\cdot(x_0+x_2)+x_3\cdot(x_2-x_0).
$$

Maximizing over $x_1,x_3$ and applying Cauchy–Schwarz to the sum of the two norms gives the maximum $2\sqrt2$. Equality requires $x_0\perp x_2$, $x_1=(x_0+x_2)/\sqrt2,\ x_3=(x_2-x_0)/\sqrt2$. At every maximizer all four twisted bond real parts equal $1/\sqrt2$. For fixed $1/\sqrt2<k<1$, compactness now gives an energy loss $g>0$ on $\{\max_e t_e\ge k\}$. The open set $F>2\sqrt2-g/2$ has positive product Haar mass $a$. Bounding the numerator and denominator of the cycle probability separately gives $\Pr(\max_e t_e\ge k)\le a^{-1}e^{-bg/2}$.

At any unit cell $H_1$ is the half-sum contact in each direction. If its top eigenvalue exceeds $kb$, some incident active bond exceeds $k$ in real part. The cell meets at most four cycles, so its positive-excess expectation at $h_0=kb$ is at most $4ba^{-1}e^{-bg/2}$. With $B=b$, $S_*=L_1L_2$ for this start and $p=4+\log B$, this is smaller than $B^{-2}S_*^{-p}$ for all sufficiently large $b$, since $p\log S_*=O(\sqrt b\,(\log b)^{3/2})=o(b)$. Yet in an active plaquette an open set near four equal spins has horizontal Hessian arbitrarily close to $b>kb+1$. This set has positive Gibbs mass. Even the *total* local noise target $vI-H_1$ has a negative direction there. The regularized proof covers this start for two long steps. The published pointwise running hypothesis at $h_0=kb$ is false on this family.

## The reflected midpoint and the O(2) control

**PROVED (matched pins).** Take a two-dimensional spin cylinder with reflection-symmetric untwisted couplings, matched outer spin rows, and their opposite fixed-axis rotations $t,-t$. Reflection fixes the central row $z$. Split its tangent weights equally between the two halves and let $K_t(z)>0$ be the half-cylinder integral. Reflection gives the unnormalized midpoint density $K_t(z)K_{-t}(z)\,dz$. At $t=0$ write $d\mu=K_0^2\,dz/\int K_0^2\,dz$ and $I(z)=-(\log K_t(z))''|_0$. The product's log score vanishes at every $z$, and its log second derivative there is $-2I(z)$. For any retained midpoint data $w=w(z)$, differentiate its unnormalized density relative to the $t$-independent pushforward of Haar and also the total mass. Differentiation passes under the integral by compactness. For minus-log curvatures with a common normalization $V>0$, this yields

$$
 H(w)-H_{\rm parent}
 =\frac{2}{V}\left(\mathbb E_\mu[I\mid w]-\mathbb E_\mu I\right),
 \qquad \mathbb E_\mu[H(w)-H_{\rm parent}]=0. \tag{8}
$$

This is the 2D counterpart of the team's 4D reflection calculation. With general square rings the score $j_Q$ can fluctuate at fixed outer boundary, and (2) retains $D_Q$. The gain in (B) is measured from a running ceiling. For a unit $A$ the exact difference $h-\bar H_Q[A]=(h-L^{-2}\sum_c\bar H_c[A])+D_Q[A]$ displays both the slack and the conditional-current variance. Counting an averaged matched-pin difference as a positive contribution would add zero. See row 2067, identity (4), in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-slab-astra62.md:56–65`.

**PROVED (location of the O(2) failure).** For a circle bond put $s_e=\sin(\vartheta_y-\vartheta_x+\alpha_e)$, $t_e=\cos(\vartheta_y-\vartheta_x+\alpha_e)$. The derivative for the angle change $\vartheta_x\mapsto\vartheta_x+t u_x$ is $D_u s_e=t_e(u_y-u_x)$. This is the contact part of OpenAI's (3.7). The Lie bracket vanishes identically. Already the two-perpendicular-color extraction used to prove (3.12) is unavailable. Even granting all the required crude moments, there is no nonzero transverse $A'=-a\times A$ for the variance test. Setting its bracket field to zero makes $G_i^{A'}$ and $Y_i$ zero. The second pairing in (3.43) loses its entire $vI_\chi T$ main term. Equations (1), (2), smooth positive noise, and (8) still make sense in the circle model. The logarithmic variance saving used for (B) fails at its nonabelian numerator. [OpenAI, pp. 13–15, (3.7)–(3.12), pp. 18–19, (3.28)–(3.29), and p. 23, (3.43)][o4]

**CITED (independent physical control).** The 2D plane rotator at low temperature has a power-law lower bound on spin correlations, which excludes a mass gap. Fröhlich and Spencer proved this result. Van Engelenburg and Lis give a second proof, with the square-lattice statement in Theorem 1(ii). [Fröhlich and Spencer, Commun. Math. Phys. 81 (1981), 527–602](https://doi.org/10.1007/BF01208273) · [Van Engelenburg and Lis, p. 2, Theorem 1(ii)](https://arxiv.org/pdf/2110.09465#page=2)

## Scope and verification

**PROVED (signed mean).** The signed-mean hypothesis allows the deterministic covariance $vI-\bar H_c-c_0P_a\succeq I/2$. With this covariance in (3.18), total variance gives $\bar H_Q[A]=v|A|^2-\int\operatorname{Var}(J(A)\mid\xi)\,d\pi_Q$, by (2). In the base Hessian calculation the anchored sum now contains $H_c^0-\bar H_c$ in addition to $vI$. Its contraction against the random test vectors in (5) is an additional term. Estimating this term and the corresponding transverse drift using only the signed mean is the first unproved analytic step for that repair. The counterexample (3) concerns the original prescribed covariance. The successful induction (A)–(B) instead pays the positive excess. The failure of the literal mean substitution is technical in the sense of the question.

**ARGUED (4D use).** The 2D template specifies three inputs for a 4D argument. They are the positive stiffness excess at the reached boundary, integrable estimates for the rotations and currents, and the stiffness cost on exceptional parents. In (6) that last charge uses the crude pointwise 2D bound $H_Q\preceq bI$. A 4D estimate paying this charge under the Gibbs law remains open. The 4D full-face obstruction concerns a different Hessian and gives no estimate of this expectation. See the row 2082 check of Theorem 2.2 in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon-check-astra62.md:125–127`.

**CHECKED by the author for source identity.** The OpenAI PDF was downloaded at commit `4eaee87548250b2682affda7d05d947c05554bae` into a new empty scratch directory. Its local Git blob hash matched the downloaded object's identifier, `183a4c262dd64ddcfad7a10c356e7dd852a8b674`. For reproducible line references in the PDF, number the lines of each printed page using pypdf 6.11.0, `page.extract_text().splitlines()`, starting at one. The cut and conjugation are on p. 15, lines 21–44, the augmentation on p. 16, lines 7–32, the transverse drift on p. 19, lines 14–50, the signal on p. 23, lines 14–26, the variance quotient on p. 24, lines 39–57, and the parameter choice on p. 25, lines 6–21. [OpenAI, original PDF][o4]

The new implication and counterexamples are author hand proofs. Independent review remains pending. The arguments use analytic inequalities throughout. No finite computation, numerical experiment or Lean replay was needed.

RESULT: PROVED two consecutive O(4) long steps for the Gibbs positive-excess class (A), with gain (B), by hand using OpenAI's cited estimates. The signed mean alone fails to justify (3.17) on homogeneous Gibbs tori. This is a technical failure of that construction. The reflected matched-pin gain averages to zero, and O(2) loses the bracket numerator in (3.43). The first unproved step for a signed-mean-only repair is the tested Hessian and drift bound under the sewn law. The 4D tail estimate is open.
