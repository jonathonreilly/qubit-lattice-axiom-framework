# TB153i. Narrow positive bands through the full array

22 December 2026 UTC. OpenAI Codex. Working proof pending independent verification. [HB152i](bands152i.md) controls broad bands by two restrictions on tensor products. Here the centers and the relative errors are determined for another family. We use the Gaussian feature behind [LM152i (3)](motion152i.md), [TM153i](motion153i.md)'s derivative accounting and the conditional rotations in [TA153i](array153i.md). A term at order zero of an inverse estimate needs the **two-row** correlation with its sharp deficit. An upper by a one-row square would lose a factor two in the energy.

## 1. Statements

Use TP's polar loop on the separated boxes in [TU153i §1](uniform153i.md), the isotropic Wilson transfer and its actual Perron transform $P$. For any fixed $M>0$ and fixed positive integer $l_*$ take
$$
 \begin{gathered}
 w\text{ dyadic},\quad s\ge4(J+4w),\quad w\to\infty,\quad
 w^4\log^2\beta=o(\beta),\quad\beta\to\infty,\\
 r=J/(\beta w^2)\to0,\qquad rw/\log\beta\to\infty,\qquad
 1\le N\le\beta^M .                                                   \tag{1}
 \end{gathered}
$$
Here $N$ boxes must fit. For example take the dyadic floor of $\beta^{1/5}$, $J=\lfloor\beta^{13/10}\rfloor$ and all the boxes in TU's packing for $s$ of polynomial growth, choosing $M$ large enough. Then $r\asymp\beta^{-1/10}$ and $N\asymp s^3/(Jw^2)$.

For labels $\alpha\in\{0,\ldots,l_*\}^N$ use $f_\alpha=\prod_j\chi_{\alpha_j}(W_j)$, $k=\#\{j:\alpha_j>0\}$ and $\Lambda_\alpha=\sum_j\alpha_j(\alpha_j+2)$. Spectral measures are for $E=-\log P$ as in TM. Uniformly over **all nonzero labels**, including $k=N$, for each fixed $\epsilon>0$,
$$
 \|f_\alpha\|_2^2=1+o(1),\qquad
 \sigma_{f_\alpha}\{|E/(r\Lambda_\alpha)-1|>\epsilon\}=o(1).
                                                                        \tag{2}
$$
There is a sequence $\epsilon_\beta\downarrow0$ along the given run for which the same holds. In particular for every $1\le k\le N$ the number of neutral levels with multiplicity in
$[(1-\epsilon_\beta)3kr,(1+\epsilon_\beta)3kr]$
is at least $(1-o(1))\binom Nk$. More generally take any collection of nonzero labels and the **union** of their corresponding bands. The count is at least $(1-o(1))$ times the number of labels. This avoids adding counts from overlapping intervals.

The positive neutral heat, excluding the top, satisfies for all real $B\ge1$
$$
 \operatorname{Tr}_{\rm neutral} P^B-1\ \ge\
 (1-o(1))\left\{\left(\sum_{l=0}^{l_*}
   e^{-B(1+\epsilon_\beta)r l(l+2)}\right)^N-1\right\}.               \tag{3}
$$
All small errors can be chosen independent of $B$. These statements give lower counts and a lower heat bound. Neither controls the missing low-energy projections on other row functions.

## 2. Exterior and exceptional weights

Take $H=\lfloor w/8\rfloor$. In the basic conditioning $\mathcal E$ of TA §2 use endpoints $-H,H+1$ and halo width $H$. Keep the longitudinal links of both enlarged squares free strictly between the endpoints in all boxes. Use temporal gauge on this interval, by fixed time links with identity transformation on row zero. Free sections remain independent, including across distinct boxes. The loop at either row 0 or 1 can be rotated as in TU, using the paths at that row. For a short prediction below we also use different endpoint times and halo widths explicitly indicated there.

For box $j$ let $Q_j$ be the maximum of $\beta|1-U_f|^2$ over all faces in the local $(J+O(1))\times O(w)\times O(w)$ box and time interval, including faces touching its moving links and the strips for source **and target** frames. Include one layer around the paths as needed. The lists can be taken disjoint between boxes by the gaps and transverse margins. Include the faces between a transverse anchor path at adjacent longitudinal coordinates and its translate. There are at most $\beta^{C}$ faces per box for some absolute $C$ by (1). The box random variables depend only on their own free links and the common exterior. For a fixed small $a>0$ set
$$
                  Z_j=\mathbb E[e^{aQ_j}\mid\mathcal E].
$$
For every set $I$,
$$
               \mathbb E\prod_{j\in I} Z_j\le\beta^{C_1 |I|}.         \tag{4}
$$
Indeed conditional independence removes the conditional expectations together. Bound each exponential of a maximum by a sum of exponentials and apply [TM138 (1)](tails138.md) to one face per box, with $2a\le1/4$. This also works when the time endpoints are changed below.

Fix $L$ large compared with $M,C_1$ and the fixed labels. Call a box good when $Z_j\le\beta^L$. At a good exterior $\mathbb E[Q_j\mid\mathcal E]\le L\log\beta/a$. For any fixed $D$ the conditional chance that $Q_j>C_D\log\beta$ is at most $\beta^{-D}$ with $C_D$ sufficiently large. In estimates costing at most $C Z_j$ on bad boxes we will use
$$
 \mathbb E\prod_{j\in I}\big(C Z_j\mathbf1_{Z_j>\beta^L}\big)
                         \le\beta^{-D|I|}.                            \tag{5}
$$
For this choose $4a\le1/4$ at the start. Conditional Jensen bounds the joint second moments by (4) with $2a$ and a possibly larger $C_1$. On the bad event $Z_j\le\beta^{-L}Z_j^2$. Thus any prescribed $D$ is available by taking $L$ large first. Below choose $D>4M+20$, and increase constants as needed. For a single nonzero label $l$ write $\lambda=l(l+2)$.

On good boxes both marginal laws of $W(0),W(1)$ under $\mathcal E$ differ from Haar in density supremum by $O_D(\beta^{-D})$. Indeed the temporal score cost is at most $C\beta K/H$. The boundary cost is at most $C\beta H w/H$ and the internal error at most $C\beta K H w^2\,\mathbb E[Q_j\mid\mathcal E]/\beta$, by the list bound of TA (4) or the same estimate with every face bounded by the maximum. These are $O(\beta K/H)$ by (1). Apply TP (7) and sum the Fourier matrices as in TA (6), giving $C e^{-crH}$. No joint independence of rows zero and one is asserted.

## 3. One inverse step

For a real gauge-invariant row polynomial $g$ in ambient quaternions, let
$$
 \mathcal K_g(x,y)=\sum_{m\ge0}\frac{\beta^{-m}}{m!}
                 \langle\partial^m g(x),\partial^m g(y)\rangle
$$
on the temporal-gauge crossing. The term at zero is $g(x)g(y)$. Then
$$
             \int e^E\,d\sigma_g\le
                      \mathbb E\,\mathcal K_g(X_0,X_1).               \tag{6}
$$
For clarity, write $\Omega$ for the unit Perron function, $\lambda_0$ for the Perron value, $D_s$ for the spatial half weight and $C(x,y)=\exp(\beta(x\cdot y-n_s))$ for the temporal kernel on $n_s$ links. With invariant functions the unprojected $D_s C D_s$ gives the same action as the projected transfer. The stationary crossing in temporal gauge has density $\Omega(x)D_s(x)C(x,y)D_s(y)\Omega(y)/\lambda_0$. Its row marginal is $\mu=\Omega^2\,dx$. If $\psi(x)$ is the exponential feature of LM (3), take the two vectors
$$
 \int \frac{\Omega D_s}{\sqrt{\lambda_0}}(x)\,
                 g(\partial_x/\beta)\psi(x)\,dx,\qquad
 \int \frac{\Omega D_s}{\sqrt{\lambda_0}}(y)\,v(y)\psi(y)\,dy .
$$
For real invariant $v$ their inner product is $\langle g,v\rangle_\mu$ since differentiation of $C$ inserts $g(y)$. The first squared norm is the right side of (6) by the product rule on $C$, the second is $\langle v,Pv\rangle_\mu$. Differentiation acts only on the feature. Taking the supremum of the squared pairing over the second quadratic form proves (6), first on finite spectral intervals and then by monotone convergence. A kernel component would also be detected by the pairing. No inverse of gauge projection has been used.

In each active box use instead of $H_i$ the polynomial
$$
 B_i=M_i\sum_{b=0}^{b_*}\binom{2b}{b}4^{-b} u_i^b=b_i H_i,\quad
 u_i=1-|M_i|^2,\qquad 0\le b_i\le1,\quad
 1-b_i\le C_{b_*} u_i^{b_*+1}.
$$
Here $b_*\ge2$ is a sufficiently large **fixed** integer. Use the symmetric power and the unchanged closing paths as in TM. Call the result $g_j$ for label $l$, put $g=\prod g_j$ over the active labels and take $g_j=1$ elsewhere. There is no extra damping here. On either row, deterministically
$$
 u_i\le C w^2 Q_j/\beta,\qquad
          U_j=\sum_i u_i\le C J w^2 Q_j/\beta.                      \tag{7}
$$
Indeed compare to the anchor along the ribbon of at most $2w$ faces. On a good box, except with conditional probability $\le\beta^{-D}$, every $u_i\le C_D w^2\log\beta/\beta\le C_D\beta^{-1/2}$ eventually. Since $J\le\beta w^2$, choose $b_*$ so the product of all $b_i^l$ in the box differs from one by $O(\beta^{-D})$ there. In particular on good boxes $\mathbb E[g_j(X_a)^2\mid\mathcal E]=1+O(\beta^{-D})$ for $a=0,1$ by §2.

Using (4)–(5), the probability of any bad box is $O(N\beta^{-D})$. Conditional independence on the all-good event now gives $\|g\|_2^2\ge1-O(N\beta^{-D})$. By TA (7), applied to the unconditional marginal with $H=\lfloor w/8\rfloor$ as allowed by (1), $\|f_\alpha\|_2^2=1+O(\beta^{-D})$ since $\log(2N)=O(\log\beta)=o(rH)$ and the Haar square is one. Consequently
$$
  \|f_\alpha-g\|_2^2\le\|f_\alpha\|_2^2-\|g\|_2^2=O(N\beta^{-D})=o(r).
                                                                        \tag{8}
$$
This uses the nonnegative attenuation on every configuration, including those at which individual factors vanish.

## 4. Positive derivative orders on one box

Use the row sum $R_j(x)=\mathcal K_{g_j}(x,x)-g_j(x)^2$. Uniformly on good exteriors for $a'=0,1$,
$$
 \mathbb E[R_j(X_{a'})\mid\mathcal E]\le 2\lambda r+o(r).
                                                                        \tag{9}
$$
On any exterior the same quantity is at most $C Z_j$. Here is the accounting for the undamped polynomial. TM (5) before taking expectations bounds the longitudinal linear cost by
$$
 2r|\nabla\chi_l(W)|^2+C_l r\,U_j/J .
$$
Use the radial derivative zero on the sphere, fixed polynomial degrees and the differential estimate there. TM (7) bounds the other linear terms by $C(w+\log(2w)+U_j\log(2w))/\beta$. These statements use the order-one tangent projection for $B$ and bounded derivatives on the ball, valid for every fixed $b_*$ above. The expectation of the first term is $2\lambda r+o(r)$ on good boxes by §2. All other costs are $o(r)$ there by (1), (7) and $\mathbb E[Q_j\mid\mathcal E]=O(\log\beta)$.

For higher orders the TM (8)–(10) counting proof applies with the damping parameter zero. Each mean now occurs a bounded number of times depending on $l_*,b_*$. Use the uncollected expansion as in TM. The connected lists have total weights
$$
 D_1\le C r+C vQ_j,\qquad D_{\ge2}\le C J w\log(2w)/\beta^2=o(r),
 \qquad v=r w^4\log(2w)/\beta .
$$
Here $v\log\beta=o(r)$. The higher orders are bounded by
$C\{D_{\ge2}e^{D_1+D_{\ge2}}+D_1^2 e^{D_1}\}$.
For $0\le v'\le a$, conditional Jensen gives $\mathbb E[e^{v'Q_j}\mid\mathcal E]\le Z_j^{v'/a}$. On good boxes this gives $\mathbb E[e^{C vQ_j}-1\mid\mathcal E]=o(r)$ for any fixed $C$. Use $x^2e^x\le C(e^{2x}-1)$ on $x=CvQ_j$ and keep the deterministic $O(r^2)$ separately. This proves (9). The same estimates bounded simply by $C e^{aQ_j}$ give the claimed bound on arbitrary exteriors. By Cauchy (9) bounds the absolute conditional expectation of the **positive-order part** of $\mathcal K_{g_j}(X_0,X_1)$ as well.

## 5. The deficit at order zero

We prove on good exteriors
$$
 |\mathbb E[g_j(X_0)g_j(X_1)\mid\mathcal E]|
                                  \le 1-\lambda r+o(r).             \tag{10}
$$
All expectations in this section are conditional on the basic exterior. The following vector fields use **all** $m=2J$ sections in their order of traversal. For a unit imaginary quaternion $A$, let $R_i$ denote the product preceding section $i$, including any connector, using the unit polar factors at zero. In its traversal orientation rotate this factor on the left with generator
$$
                         R_i^{-1} A R_i/m .
$$
For forward traversal use left multiplication of the underlying links as in TP. For reverse traversal use right multiplication with the **negative** generator transported by the target frame, so the adjoint rotates on the left. Apply the same section field at times between $-H$ and $1$ with a linear ramp on each side of zero, vanishing at these endpoints. Use zero further on. Use the transverse cutoff of TU with width $h'=\lceil\sqrt H\rceil$ within the free region. The axes use transports at zero, with their prescribed extension. Denote the resulting derivation by $V_A$. It is linear in $A$.

Under the flow of $V_A$ the measured $W(0)$ rotates by $\exp(\theta A)$ on the left. Indeed a prefix with $d$ traversed factors rotates on the left by $\exp(\theta d A/m)$, by induction. Thus each conjugated generator stays fixed along the flow. All magnitudes $|M_i(0)|$ stay fixed and the flow is triangular in the free sections, Haar preserving there. The alternative factor at zero from TP also has the required equivariance. Differentiation under the integral is legitimate because all section multipliers are constant along each orbit, the derivatives of the smooth action along it are bounded at fixed sizes and the exceptional zero sets are null. No transverse derivative of a singular polar map is needed. In particular $g_j(X_1)$ is fixed.

Write $\mathcal S$ for the full local action. For every unit $A$ the following upper holds pointwise with the same error for all directions,
$$
       V_A^2\mathcal S
        \le\frac{\beta K}{m}
           \left(1+\frac1H+C\frac{h'}w+
                       C\frac{H}{wh'}+C\frac{Hw^2 Q_j}{\beta}\right).
                                                                        \tag{11}
$$
There is no mixed action between free sections. Along this flow the fixed-axis Hessian of each section is divided by $m^2$. Apply TP §2 and the face lists of TA §2, at source or target as dictated by the orientation. Temporal faces cost at most $\beta(K+Cwh')(1/H+1)$ per section before division. The other two costs are at most $C\beta H(w/h'+K w^2 Q_j/\beta)$. This proves (11). On a good exterior the error in parentheses beyond one tends to zero in first norm by (1).

Let $A_b$ be the three unit coordinate generators, $V_b=V_{A_b}$, $S_b=V_b\mathcal S$, $F=g_j(X_0)$ and $\phi_b=V_b F$. These $\phi_b$ are the left angular derivatives of $\chi_l$ on $W(0)$ times the same attenuation as $F$. All their first and second $V$ derivatives are bounded at fixed $l$, since these fields act on $W(0)$ by left multiplication and preserve the attenuation. Hence
$$
        \mathbb E\sum_b\phi_b^2=\lambda+o(1).
$$
Define $D_0=\sum_b(\phi_b S_b-V_b\phi_b)$. Haar integration by parts gives $\mathbb E[D_0 G]=\mathbb E\sum_b\phi_b V_b G$. For its second moment use
$$
 \mathbb E(\textstyle\sum_b\phi_b S_b)^2
       =\mathbb E\sum_{b,c}\phi_b\phi_c\,V_b V_c\mathcal S+O(1)
       \le\frac{\lambda+o(1)}{2r}.
$$
To justify the equality without differentiating the prefix axes transversely, use a fixed direction $A$ twice. For any angular weight $u$ here,
$\mathbb E[u(V_A\mathcal S)^2]=\mathbb E[u V_A^2\mathcal S]+\mathbb E[V_A^2 u]$.
Polarize this identity with $u=\phi_b\phi_c$ for each pair. Only the symmetric quadratic form is meant in the displayed sum. Its contraction with $\phi_b\phi_c$ is bounded by (11) times $|\phi|^2$ pointwise. Use $\beta K/m=1/(2r)$. Thus $\|D_0\|_2^2\le(\lambda+o(1))/(2r)$ by the bounded correction. Pair it with $F\pm g_j(X_1)$. In both cases the pairing is $\lambda+o(1)$, so both squared norms are at least $(2\lambda-o(1))r$. The two marginal squares from §3 are $1+o(r)$. This proves (10), including the sign needed for products of conditional expectations.

## 6. Combine boxes, then localize the spectrum

The feature polynomial in (6) factors over boxes, since their row link sets are disjoint and the order factorial cancels the interleavings. In the chosen crossing gauge each factor depends only on its free section data and the exterior. By (9)–(10) the conditional expectation of each factor has absolute value at most $1+\lambda r+o(r)$ on good boxes, at most $C Z_j$ on all others. Multiply, expand by the exceptional subset, and apply (5). This gives
$$
 \int e^E\,d\sigma_g
    \le\prod_{j:\alpha_j>0}
       (1+\alpha_j(\alpha_j+2)r+o(r)+\beta^{-D})
    \le\exp\{(1+o(1))r\Lambda_\alpha\}.                              \tag{12}
$$
In particular, putting $m_g=\|g\|_2^2$, Jensen for the probability measure $d\sigma_g/m_g$ and (8) give
$$
 \int E\,d\sigma_g\le m_g\log\left(\frac{\int e^E\,d\sigma_g}{m_g}\right)\le(1+o(1))r\Lambda_\alpha.
$$
The mass error in (8) is $o(r)$ even when only one box is active. The first moment conclusion refers to the polynomial $g$, with no inverse claim for the singular polar function.

Here is the opposite tail for $f_\alpha$. Fix a small constant $\rho>0$, set $t=\lfloor\rho H\rfloor$ and now use the exterior on $-H<l<t$ with halo $\lceil\sqrt\rho H\rceil$. A fixed inverse power of $\beta$ for one exceptional box would be too large here. In this paragraph use the weighted good boxes of **TA (4)–(5)** at the new exterior, with simultaneous failures costing $e^{-cJ|I|}$. As in TA (6), on such a good box
$$
 |\mathbb E[\chi_l(W_j)\mid\mathcal E]|
    \le(l+1)\exp\{-(1-C\sqrt\rho)\lambda rt\}.
$$
Indeed the TA normalized cost is $1+O(\sqrt\rho)$ and for the fixed alphabet the logarithm error is $O(rt/J)=o(1)$ relative to the exponent. On failures take the trivial $l+1$ bound. Squaring the conditional product, expanding over failures and conditioning down to $X_t$ gives
$$
 \|P^t f_\alpha\|_2^2\le
 \prod_{j:\alpha_j>0}
  (\alpha_j+1)^2\big(e^{-2(1-C\sqrt\rho)\lambda_{\alpha_j} rt}
                            + e^{-cJ}\big),\qquad
 \lambda_l=l(l+2).                                                     \tag{13}
$$
For fixed $\epsilon\in(0,1)$ choose $\rho$ sufficiently small in terms of $\epsilon$. Since $rt\to\infty$ and $J/(rt)\to\infty$, (13) implies
$\sigma_{f_\alpha}\{E\le(1-\epsilon)r\Lambda_\alpha\}\le e^{-c_\epsilon rt\Lambda_\alpha}$
eventually. By (8) the same mass is $o(1)$ for $g$. Thus
$\int(1-E/(r\Lambda_\alpha))_+\,d\sigma_g=o(1)$
by taking $\epsilon$ arbitrarily small. The first moment upper from (12) proves the same for the opposite positive part. This proves (2) for $g$ and then for $f_\alpha$ by (8) and contraction of projections. All comparisons are uniform over the finite alphabet and the number of active labels. A diagonal choice gives the asserted shrinking widths.

Finally the unconditional joint density estimate in §3 gives a Bessel bound $1+o(1)$ for **all** $f_\alpha$ together. Indeed they are orthonormal under product Haar and any linear combination has squared row norm at most this factor times its squared Haar norm. The trace of the projection on a union of the stated bands in the neutral space is therefore at least the sum of the projected squared norms of the associated readings divided by this bound. This proves the count. For (3) use the positive operator $P^B$ with the top removed on that space. Each nonconstant label contributes at least $(1-o(1))\exp(-B(1+\epsilon_\beta)r\Lambda_\alpha)$ by its own band, with no requirement that bands be disjoint. Summing gives (3).

The readings are supported on thin but long spatial sets. The first energy found at $3r$ corresponds to physical energy of order $Jr$ at inverse spacing $J$, which diverges. Multiplicity and narrow localization in (2) do not exclude a lower state elsewhere. The result supplies no interacting physical edge or nontrivial continuum construction.
