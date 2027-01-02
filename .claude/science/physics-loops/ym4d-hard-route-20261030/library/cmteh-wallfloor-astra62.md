# FINISH row 2248 — Which wall does the stiffness measure?

Research note at revision `3a9e1aba3104a0ccdaab2d06c0ce4bd07b6150be`. All lattice lengths count links. The height step holds the spatial side and Wilson coupling fixed, with $s'=s\ge2$ and both $d,sd$ integral. The question is whether a response to two flat boundary holonomies distinguishes propagation from a charge supported near one boundary, and what it would cost to recover the one-wall stiffness on a positive band.

Throughout, **PROVED** denotes a written derivation, **CHECKED** identifies a verification and its author, **CITED** identifies prior work by path and line, and **ARGUED** marks an open estimate or an interpretation. The quantitative band has to be imposed on the original stiffness unless stated otherwise.

**PROVED.** For $d\ge4$ the leading one-wall stiffness $16dn\,u^{3n}$ comes from an adjoint at that wall. The sector with odd SU(2) centre charge on both walls contributes $4dn\,u^{nd}$ to leading order, with $u=I_2(\beta)/I_1(\beta)$. A centre evaluation of the connected ratio measures the probability of this sector exactly. Its mixed fourth derivative at the identity, taken on the logarithm, is positive for $\beta>0$ and equals the variance of a pinned curvature at a symmetric cut. Recovering the original stiffness requires an additional integer-spin contribution. Equation (12) bounds part of its cost at every coupling. Equations (14)–(18) give a finite-height test and the estimates still needed on the positive band.

## 1. The two transfers and the sign

**PROVED.** Use Haar probability, plaquette weight $\exp(\beta\,\mathrm{tr}(U_p)/2)$, integer heights $d\ge1$, $n\ge3$, and $\beta\ge0$. Write $A_g$ for the spatial slice with direction-1 links $g$ on the wrap and all other links equal to one. Its spatial plaquettes are trivial. Let $k^o_r(A,B)$ omit both end slices' spatial plaquettes. With $W_s(z)=\exp(\beta\sum_{p\subset z}\mathrm{tr}(z_p)/2)$, use

$$
 k_r(A,B)=W_s(A)^{1/2}\,k^o_r(A,B)\,W_s(B)^{1/2}=B_t^r(A,B).
$$

The physical-time transfer $B_t$ is symmetric. Inserting the complete intermediate slice integrates each free link once and supplies $W_s(z)$ once. Thus the displayed kernels sew against Haar $dz$. The full two-wall $Z_r(g,h)$ differs from $k_r(A_g,A_h)$ only by a constant independent of both angles and of $r$ at fixed $n,\beta$. The same endpoint convention cancels out of the pin curvature. A slice gauge transformation constant $v$ at the lower wall and $w$ at the upper wall, with identity in the interior, gives

$$
 Z_r(vgv^{-1},whw^{-1})=Z_r(g,h).
$$

For $r=1$ the same temporal link is multiplied on the left and the right. At a completely specified far pin the lower conjugation still works with $w=1$. Hence each flat-wall angle is separately even, and any derivative with exactly one derivative at a wall vanishes there. Putting $e^{\theta i\sigma_3}$ on every direction-1 link of a wall is related to $A_g$, $g=e^{n\theta i\sigma_3}$, by the periodic site-frame change $e^{x_1\theta i\sigma_3}$ on representatives $0,\ldots,n-1$. The pinned curvature is $q_r(z)=-\partial_\phi^2\log k_r(A_{\exp(\phi i\sigma_3)},z)|_0$. Write $q_r=q_r(\mathbf1)$ and $H(r,n)=(r/n)q_r$. The change of variables gives $\partial_\theta^2=n^2\partial_\phi^2$ on the lower wall.

**CITED.** The wall convention, frame change and one-wall charge formula are in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md`, lines 42–51 and 59–88. The sewing convention is in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md`, lines 131–149. The missing $W_s$ for the omitted-wall convention was identified in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 38–44.

**PROVED.** For the other transfer, advance around $x_1$. A section has coordinates $(t,y)$, $y\in(\mathbb Z/n)^2$. Its free edges comprise the $t$-edges and the transverse edges at interior heights. On their product Haar space let $P$ average the gauge frames of the interior vertices. Let $R_b(g),R_t(h)$ rotate the lower and upper endpoints. They commute with one another and with $P$. A direction-1 plaquette couples consecutive copies of its section edge by convolution with $\kappa(U)=e^{\beta\,\mathrm{tr}(U)/2}$. The intervening direction-1 links implement $P$, and the exceptional wrap implements the two endpoint rotations. Writing $K$ for the product of these convolutions and $W$ for multiplication by the within-section plaquette weight, the closed chain gives, up to the common wall constant,

$$
 Z_d(g,h)=\operatorname{Tr}\!\left[T^nR_b(g)R_t(h)\right],\qquad
 T=W^{1/2}KP W^{1/2}.
$$

One can take inverse endpoint actions with the opposite convention for pullbacks. SU(2) characters are real and invariant under inversion. $K$ commutes with $P$, and both $KP$ and $W$ commute with the two constant endpoint actions.

For spin $j$, write $D_j=2j+1$, $c_j=4j(j+1)/3$, and $b_j=\int\kappa\,\chi_j$. The Haar angle formula $2\sin^2\alpha\,d\alpha/\pi$ gives $b_j=I_{2j}-I_{2j+2}=2D_j I_{2j+1}/\beta$. This follows by integrating the adjacent cosines, or by integration by parts in their difference. The power series $I_k(\beta)=\sum_{l\ge0}(\beta/2)^{2l+k}/(l!(l+k)!)$ follows by expanding $e^{(\beta/2)(z+z^{-1})}$ on the unit circle. Thus the eigenvalue on a one-link spin block is $b_j/D_j\ge0$, strictly positive for $\beta>0$. At $\beta=0$ only the trivial block survives. The trace on a link is $\sum_jD_jb_j=e^\beta$, so $KP$ and $T$ are positive trace class. The same construction in the physical-time direction, with all spatial-site frames averaged, proves $B_t\ge0$. [NIST DLMF, integral 10.32.3](https://dlmf.nist.gov/10.32.E3), [series 10.25.2](https://dlmf.nist.gov/10.25.E2) and [recurrence 10.29.1](https://dlmf.nist.gov/10.29.E1).

On the joint isotypic space $V_j\otimes V_k\otimes\mathcal M_{jk}$, $T$ acts only on $\mathcal M_{jk}$. Consequently

$$
 \frac{Z_d(g,h)}{Z_d(1,1)}
   =\sum_{j,k}p_{jk}\frac{\chi_j(g)}{D_j}\frac{\chi_k(h)}{D_k},\qquad
 p_{jk}=\frac{\operatorname{Tr}(\Pi_{jk}T^n)}{\operatorname{Tr}T^n}\ge0,\qquad
 \sum p_{jk}=1.                                                    \tag{1}
$$

The diagonal centre $(-1,-1)$ agrees here with an interior gauge transformation, because extending $-1$ to every vertex acts trivially on every edge. Thus the two spins have the same parity of $2j,2k$. Reflection in height gives $p_{jk}=p_{kj}$. Conditional on $j,k$ the two torus weights $K_b,K_t$ are independent and uniform on their respective lists $-2j,-2j+2,\ldots,2j$ and $-2k,\ldots,2k$ in steps of two. Their conditional second moments are $c_j,c_k$, by summing squares in an arithmetic progression. Consequently $q_d=\mathbb E K_b^2=\sum_{j,k}p_{jk}c_j$ and $H=(d/n)\mathbb E K_b^2$. Differentiation of (1) is justified by the smoothness of the finite-volume angle kernel and rapid decay of its two-variable torus Fourier coefficients. At a fixed far $h$, the top factor $\chi_k(h)/D_k$ can change sign. The joint probability belongs to the expansion at the flat identity pair. In particular $q_d(z)=-k_d''(A_1,z)/k_d(A_1,z)$ is a curvature at a general pin.

**PROVED.** For the ratio $\mathcal R_d(g,h)=Z_d(g,h)Z_d(1,1)/[Z_d(g,1)Z_d(1,h)]$ define

$$
 C_d=\partial_\phi^2\partial_\psi^2\log\mathcal R_d(e^{\phi i\sigma_3},e^{\psi i\sigma_3})\big|_{0,0}
     =\operatorname{Cov}(K_b^2,K_t^2)=\operatorname{Cov}_{p}(c_j,c_k).
                                                                    \tag{2}
$$

The first angle derivatives and the mixed first–first derivative vanish by the independent wall symmetries. The remaining subtraction in the logarithm is exactly $\mathbb E c_j\,\mathbb E c_k$. Multiplication of $Z$ by arbitrary positive individual wall factors leaves $\mathcal R$ invariant.

The sign in (2) uses an additional property. For $N_r=k_r(A_1,A_1)$, form the real Gram vectors $v_\phi=B_t^{r/2}\delta_{A_{\exp(\phi i\sigma_3)}}$, so $\langle v_\phi,v_\psi\rangle=k_r(A_{\exp(\phi i\sigma_3)},A_{\exp(\psi i\sigma_3)})$. This notation is legitimate also at odd $r$. Approximate each evaluation by smooth point masses, use positivity of $B_t^r$, and complete in its quadratic form. Continuity of the kernel makes the point masses Cauchy there. The same argument with second symmetric differences, using the continuous mixed fourth derivatives, constructs $v''_0$ in norm. With $v=v_0$, $q_r=q_r(\mathbf1)$, set $w=-v''_0-q_r v$. Differentiating the Gram identity gives

$$
  q_r=-\langle v''_0,v\rangle/N_r,\qquad
  \langle w,v\rangle=0,\qquad C_r=\|w\|^2/N_r\ \ge 0.             \tag{3}
$$

The sign reverses for $-\log\mathcal R$. Positive joint weights alone would allow a negative covariance. For $r=2m$, $v_\phi(z)=k_m(A_{\exp(\phi i\sigma_3)},z)$, so (3) has the directly sewn form

$$
  C_{2m}=\operatorname{Var}_{P_{m,m}}\!q_m(z),\qquad
  P_{l,r}(dz)=k_l(A_1,z)k_r(z,A_1)\,dz/N_{l+r}.                    \tag{4}
$$

In particular adding a pin-independent curvature to every $q_m(z)$ cannot change this variance.

In fact $C_r>0$ for every finite slab and $\beta>0$. If it vanished, the evaluation functional $L(f)=\partial_\phi^2 f(A_{\exp(\phi i\sigma_3)})|_0+q_r f(A_1)$ would have zero $B_t^r$-norm by (3). Cauchy–Schwarz against any slice evaluation would give $B_t^r L=0$. The smooth row $B_tL$ is spatially gauge invariant. On invariant $L^2$, the one-step transfer is injective since its positive one-link eigenvalues are all nonzero and its spatial multiplier is invertible. It follows that $B_t L=0$, also directly when $r=1$. To see the contradiction, write $B_t=M_s K_t P_t M_s$, with spatial multiplication $M_s=W_s^{1/2}$, spatial-site gauge projection $P_t$, and product convolution $K_t$. Along the flat family $M_s$ is constant, so $K_tP_t L=0$. Take the gauge-invariant polynomial $f(A)=\mathrm{tr}\,\mathrm{Hol}_{x_1,y}(A)-2$ for one fixed $y$. It has finite one-link spin support, so $K_t^{-1}f$ exists on that finite span. Testing against it would give $L(f)=0$, whereas along the seam $f=2\cos\phi-2$ gives $L(f)=-2$. At $\beta=0$ the kernel is constant and $C_r=0$. For finite equal rotations, Gram positivity likewise gives $\mathcal R_r(g,g)\ge1$ by Cauchy–Schwarz.

## 2. Count the first charges on one spatial section

**PROVED.** A comparison with $W=1$ turns the strong-coupling calculation into a count on one graph. Put $u_j=b_j/(D_j b_0)=I_{2j+1}/I_1$ at $\beta>0$, $u=u_{1/2}=\beta/4+O(\beta^3)$, and divide $K$ by $b_0^E$, where $E=(3d-2)n^2$ is the number of free section edges. Call the resulting projected convolution $S$. There are $M=(3d-1)n^2$ within-section plaquettes involving a free link. Thus $e^{-\beta M}\le W\le e^{\beta M}$. The nonzero eigenvalues of $W^{1/2}S W^{1/2}$ are those of $S^{1/2}W S^{1/2}$, also after restriction to any joint isotype. The min–max principle bounds every eigenvalue between $e^{-\beta M}$ and $e^{\beta M}$ times the corresponding eigenvalue of $S$. For every nonnegative sector weight $f(j,k)$, the unnormalized $f$-trace at $W=1$ therefore brackets the true $f$-trace within factors $e^{\pm n\beta M}$, with $b_0^{nE}$ removed throughout. This comparison applies to eigenvalues before taking their $n$-th powers.

In $S^n$, label each edge $e$ by a spin $l_e$. Its weight is $\prod_e u_{l_e}^{\,n}$. The two indices on an edge transform at its endpoints. Haar projection at an interior vertex retains exactly the invariant tensors of its incident representations. This description follows directly from the product basis of one-link matrix elements and the definition of $P$. Let $b=\sum_e2l_e$. Since

$$
 0\le u_{r/2}\le(\beta/2)^r/(r+1)!,\qquad r\in\mathbb N,
$$

degree $b$ starts at order $\beta^{nb}$. The bound follows term by term from the series for $I_{r+1}/I_1$. The dimensions before projection are at most $\prod_e(2l_e+1)^2$. Any squared wall weight is at most $b^2$. The mixed fourth derivative costs at most $b^4$. The factorial factors give absolutely summable majorants in any fixed finite box near $\beta=0$.

Here are the minimal graphs. In the support of a nonzero tensor, every touched interior vertex has at least two distinct incident occupied edges. A nonzero lower spin needs an occupied bottom edge. From that edge follow a walk through interior vertices without immediately reversing, stopping at the first boundary or the first repeated vertex. Reaching the top takes at least $d$ edges, with equality only along a straight vertical column. Returning to the bottom takes two distinct bottom edges and at least one edge between their upper tips. Equality at three is the path up, across one transverse bond, and down (the U). A first interior repeat uses a cycle of length at least three in addition to the initial edge, even on the $n=3$ torus. These statements use $n\ge3$. The minimum for a bottom mark is $d$ at $d=1,2$, and three at $d\ge3$. At the minimum, the occupied edges are fundamental. The top and bottom marks on a column are both spin $1/2$. On a U the two bottom indices are $V_{1/2}\otimes V_{1/2}^*=V_0\oplus V_1$. Interior two-index contractions have multiplicity one by Schur orthogonality. A different spin or an additional occupied edge strictly increases $b$.

There are $n^2$ columns and $2n^2$ unoriented transverse bonds. The traces on the two end indices of a column and of a bottom U are respectively

$$
 u^{nd}\chi_{1/2}(g)\chi_{1/2}(h),\qquad
 u^{3n}|\chi_{1/2}(g)|^2.
                                                                    \tag{5}
$$

For the U the bottom squared charges sum to $8$ (weights $0,0,2,-2$). For the column the sums of bottom squares and of products of bottom and top squares are each $4$ (all four weight pairs have unit squares). In plaquette language these states wrap the $x_1$-circle, giving a fundamental sheet of $3n$ plaquettes returning to one wall or a cylinder of $nd$ plaquettes between the walls. No extra orientation multiplicity occurs for the self-dual fundamental. The full trace after removing $b_0^{nE}$ starts at one. Applying the comparison to positive marked traces and then dividing by that full trace gives

$$
 H(d,n)=
 \begin{cases}
 4dn\,u^{nd}(1+O_{d,n}(\beta)), & d=1,2,\\
 60n\,u^{3n}(1+O_n(\beta)), & d=3,\\
 16dn\,u^{3n}(1+O_n(\beta)), & d\ge4 .
 \end{cases}                                                       \tag{6}
$$

The last error's height uniformity is justified next. **CHECKED by the author of row 2248** against the plaquette-by-plaquette calculation in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md`, lines 98–140. Here the equality case and its coefficient came from the spectrum on one section with the magnetic weight bracketed. The two calculations share the Wilson character normalization.

**PROVED (arbitrary complete far pin).** In the spatial trace the far direction-1 links of a rough pin become site-dependent upper frames $U_a$ in transition $a$. Far transverse links enter the within-section multipliers $W_a$. Plaquettes wholly in the far pin can be omitted since their positive factor cancels. The $U_a$ are unitary, act only on the top endpoints, commute with $S$, and preserve every bottom isotype. Each $W_a$ also preserves bottom isotypes and satisfies $\|W_a-1\|\le e^{\beta M}-1$. Expand the product of the $n$ transitions in $W_a=1+(W_a-1)$. On bottom isotype $j$, Schatten Hölder with $n$ copies of $S$ bounds the absolute trace error by

$$
   (e^{n\beta M}-1)\operatorname{Tr}_{j} S^n .
$$

Indeed the other factors have operator norm at most one or $e^{\beta M}-1$, and $\|S|_j\|_n^n=\operatorname{Tr}_j S^n$. The same bound summed with $c_j$ bounds the second derivative, since every factor commutes with a common bottom rotation. At $W_a=1$ the leading U has no upper endpoint, so every $U_a$ acts as the identity on it. The column sees the character of the ordered far longitudinal holonomy at its $y$. Thus at $d=1,2$ its contribution to $q_d(z)$ is $2u^{nd}\sum_y\chi_{1/2}(\prod_a z_1(a,y))$, with additive error $O_{d,n}(\beta^{nd+1})$. At $d=3$ add that column term to $16n^2 u^{3n}$ with the same error order. The order of multiplication is the path order around the wrap. A top seam $-1$ reverses the column sign. It leaves the U unchanged. At $d\ge4$ the U is the entire leading term, independent of every far link.

For an explicit $\beta$-test uniform over heights, use only the section at height four. Put

$$
  E=10n^2,\quad x=4E(\beta/2)^n,\quad \eta=e^{11\beta n^3},\quad B=16n^2u^{3n},\qquad
  L_0=\eta-1+\eta\,x/(1-x),\quad
  L_2=(\eta-1)B+\eta\sum_{\ell\ge4}\ell^2 x^\ell.
$$

If $\beta>0,\ x<1,\ L_0<1,\ L_2\le B$, then for all $r\ge4$ and all pins,

$$
 \frac{B-L_2}{1+L_0}\ \le\ q_r(z)\ \le\ \frac{B+L_2}{1-L_0}
 .                                                                 \tag{7}
$$

For the proof, at $W_a=1$ the trace magnitude at edge degree $\ell$ is bounded by $x^\ell$. Indeed $(r+1)^2\le4^r$, the number of weak compositions of $\ell$ among $E$ edges is at most $E^\ell$, and each weight is bounded as above. A bottom mark costs at most another $\ell^2$. The normalized denominator at zero angles therefore differs from one by at most $L_0$, allowing for the Hölder error. The marked numerator differs from $B$ by at most $L_2$, since all other marked degrees exceed three. This proves (7) at height four. For $r>4$, the zero first derivative at each pin and physical-time sewing express $q_r(z')$ as the average of $q_4(z)$ with density proportional to $k_4(A_1,z)k_{r-4}(z,z')$. This preserves (7). In particular $L_0=O_n(\beta)$, $L_2/B=O_n(\beta)$ as $\beta\downarrow0$, proving (6) with the asserted uniformity in the pin and height. The inequalities $L_0,L_2/B\le1/16$ suffice for $H(s'd)/H(d)\ge s'(15/17)^2>1$ for $s'\ge2$. They are restrictive finite-volume criteria and contain no unspecified error constants. On $n\ge As'd$ they also give $H(d)\le (17/15)B/(As')$. The factor $e^{11\beta n^3}$ shows directly the limitation on using this particular certificate at large $n$.

## 3. A connected measurement with a definite first surface

**PROVED.** Let $p_-(r)=\sum_{2j\ {\rm odd}}p_{jk}$, with both indices summed, and write $Q_-(r)=\sum_{2j\ {\rm odd}}p_{jk}c_j$, $Q_+(r)=\sum_{2j\ {\rm even}}p_{jk}c_j$. Thus $q_r=Q_-+Q_+$. In (1), the two parities always agree. Multiplication of every direction-1 seam link, including the free ones, by $-1$ is another way to see $Z_r(-g,-h)=Z_r(g,h)$. Each plaquette has zero or two such signs. At the central endpoints this gives

$$
 \mathcal R_r(-1,-1)=(1-2p_-(r))^{-2},\qquad
 p_-(r)=\tfrac12\big[1-\mathcal R_r(-1,-1)^{-1/2}\big].           \tag{8}
$$

The square root is fixed by $Z_r(1,-1)>0$. In particular $0\le p_-<1/2$. The negative lower-wall second derivative of $[Z_r(g,1)-Z_r(g,-1)]/[2 Z_r(1,1)]$ at the identity measures $Q_-(r)$ in the original Wilson normalization. The connected ratio gives a distinct curvature contrast with exact subtraction of both endpoint factors. The far centre pin gives $q_r(-1)=(Q_+-Q_-)/(1-2p_-)$, so that

$$
 \left.\partial_\phi^2\log\mathcal R_r(e^{\phi i\sigma_3},-1)\right|_0
 =q_r(1)-q_r(-1)=\frac{2(Q_--p_-q_r)}{1-2p_-}.                    \tag{8a}
$$

At fixed $r,n$ this connected response has leading term $+8n^2u^{nr}$ by (9). At general coupling its sign is that of the odd conditional mean of $c_j$ minus the even one, as in (11). The odd-sector probability (8) avoids a sign assumption on their difference.

To obtain an odd wall representation in $S^n$, retain the section edges of odd $2l_e$ modulo two. At every interior vertex their degree is even, since the central element acts trivially on an invariant tensor. On the bottom their total number of ends is odd. At least one component therefore joins the two walls, by the evenness of the total number of odd-degree vertices in a finite graph. It contains at least $r$ edges. At total degree $r$ there is just one straight column with all labels fundamental. The argument also rules out any pair of disjoint same-wall sheets in this channel. Write $a_{jk}$ for the coefficient of $\chi_j(g)\chi_k(h)$ in the unnormalized $Z_r$. At every fixed $r,n$, comparison on joint isotypes gives

$$
 \frac{a_{1/2,1/2}}{Z_r(1,1)}=n^2 u^{nr}(1+O_{r,n}(\beta)),\qquad
 X(r)=4n^2u^{nr}(1+O_{r,n}(\beta))\quad (X=p_-,Q_-).                   \tag{9}
$$

Other odd spin pairs have strictly higher degree. In particular $\log\mathcal R_r(-1,-1)=16n^2u^{nr}(1+O_{r,n}(\beta))$, with positive sign. The odd stiffness $H_-(r)=(r/n)Q_-(r)$ has

$$
 \frac{H_-(s'd)}{H_-(d)}
       =s'\,u^{(s'-1)nd}\big(1+O_{d,n,s'}(\beta)\big).
                                                                    \tag{10}
$$

For $d\ge4$, $Q_-(d)/q_d=\tfrac14 u^{n(d-3)}(1+O_{d,n}(\beta))$ whereas $H(s'd)/H(d)\to s'$. Thus a decaying propagating sector and a rising total response occur in the *same* slab.

**PROVED (smallest aspect-allowed side).** If the spatial lattice also allows $n=2$ with distinct positive-direction bonds, the sole step at that side in $n\ge As'd$ is $d=1$ to $2$, $A=1,\ s'=2$. The transfer, parity, Gram and sewing identities are unchanged. The minimum carrying a bottom mark at height one is one vertical edge. At height two one edge leaves an unmatched interior index, and with two edges invariance forces the same spin on the two successive vertical edges reaching the top. A return to a distinct bottom point still costs at least three edges. This proves the $d=1,2$ cases of (6) and the marked cylinder calculation (9)–(10) for this step, including the two distinct parallel transverse bonds on the period-two torus. The all-height claims about the three-edge floor above use the source's $n\ge3$.

**PROVED (which derivative sees the cylinder).** A column contributes $+4n^2u^{nd}$ to the leading mixed moment in its odd sector. Equivalently, its contribution to $\log\mathcal R$ at first order in the cylinder activity is $n^2u^{nd}[\chi_{1/2}(g)-2][\chi_{1/2}(h)-2]$. The U at either wall drops out of this connected expression. For $1\le d\le6$ the actual first term of $C_d$ is $+4n^2u^{nd}(1+O_{d,n}(\beta))$. To see the range, weight the trace by $c_jc_k$. Either a component of its edge support connects the walls (cost at least $d$), or distinct components carry the two end marks (cost at least $3+3$ by the walk argument). For $d<6$ equality at $d$ is the column alone and $q_d^2$ is higher order. At $d=6$ two U's, one at each wall, tie with the column. They have disjoint edges and vertices. Their contribution $(16n^2)^2u^{6n}$ cancels the leading $q_d^2$ exactly. The sector comparison controls the error on each moment by a relative $O_{d,n}(\beta)$ before subtraction.

For $d>6$ the same disjoint pair gives and cancels the entire order $6n$. This cancellation alone does not compute the leading mixed fourth derivative at all later orders. Correlations in integer-spin sectors can also propagate. The sign of the conditional covariance follows by projecting the physical-time transfer onto its even or odd subspace for the global spatial seam flip. The resulting kernels on flat walls are $[Z_r(g,h)\pm Z_r(g,-h)]/2$ up to the common constant. Each is a Gram kernel because the flip is a commuting orthogonal involution. On conditioning (1) on that parity, (3) applies after division by its positive identity value. For $\beta>0$ the odd trace is positive since a fundamental column defines a nonzero invariant subspace, $u_j>0$, and the sector comparison is strict there. Total covariance therefore gives the all-height lower bound

$$
 C_d\ \ge\ p_-(1-p_-)
       \left(\frac{Q_-}{p_-}-\frac{Q_+}{1-p_-}\right)^2 .           \tag{11}
$$

In particular the right-hand side is $4n^2u^{nd}(1+O_{d,n}(\beta))$ at fixed size. Formula (9) identifies a channel whose leading term is known for every height without assuming that the cylinder dominates the full $C_d$ for $d>6$.

**PROVED (commuting controls).** Both SU(2) sources in (2) may already lie in the same fixed maximal torus. The U trace is still $|2\cos\phi|^2=1+\chi_1(g)$, since its two indices are contracted through independently integrated SU(2) matrices. Commuting sources preserve the adjoint term. In compact U(1) with Wilson weight $e^{\beta\cos\alpha}$, integer flux conservation holds at each interior section vertex, by the one-link Haar integral. The net bottom flux is the negative of the net top flux. Thus the flat-wall integral depends on $\phi-\psi$, and a returning path has exactly zero charge. A nonzero flux needs at least one unit on every transverse height cut. The minimum costs $d$ edges per section and is reached only by a straight column of unit flux in either orientation. Equivalently the spatial convolution has eigenvalues $I_m/I_0$ and the same bounded-$W$ comparison applies to the positive flux sectors. With $v=I_1/I_0=\beta/2+O(\beta^3)$ the two orientations give $2n^2v^{nd}\cos(\phi-\psi)$ in the vacuum-normalized trace to leading angle-dependent order. Hence $H_{\rm U(1)}=2dn\,v^{nd}(1+O_{d,n}(\beta))$, and $H_{\rm U(1)}(s'd)/H_{\rm U(1)}(d)\to0$. Unlike SU(2), U(1) permits a mixed first–first derivative, $\partial_\phi\partial_\psi\log Z|_0=q_d$. Its mixed second–second log derivative is the fourth cumulant of the single flux, with no general nonnegative-sign conclusion from (2) because the first–first pairing also enters. **CITED** for the one-wall control in the primary note, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md`, lines 152–158.

## 4. The price of discarding the integer sector

**PROVED (one U, all couplings).** A localized comparison gives a lower bound even without a small-$\beta$ expansion. For every $r\ge2,\ n\ge3,\ \beta>0$,

$$
 Q_+(r)\ \ge\ \tfrac12 e^{-28\beta n}
       \frac{\sum_j 2c_jD_j^2u_j^{3n}}{\sum_jD_j^2u_j^{3n}}
 \ \ge\ 4b_0 e^{-\beta-28\beta n}\,u^{3n}.                       \tag{12}
$$

Fix one U through level one and keep its $3n$ wrapping plaquettes. Delete every other plaquette containing any of their **free** links. At each longitudinal step, the two free longitudinal links at the tips each meet six plaquettes, of which two are kept. Their only shared plaquette is the kept one across the joining bond, so eight longitudinal plaquettes are deleted. Within a section each of the two vertical edges meets four plaquettes, and they share exactly one, below the joining bond. The joining edge meets that shared plaquette and three more (one above it and two transverse). This gives $N_\perp=10n$ within-section deletions and $N_{\rm del}=18n$ total. These counts use $n\ge3$ and hold already at height two. The retained integral factors as $Z_U(g)Z_{\rm rest}(g,h)$ for all $g,h$ because the two integration sets are disjoint and shared prescribed wall links supply their fixed values.

To bound the curvature, compare individual sector traces. Deleting longitudinal plaquettes replaces the associated one-link convolutions by projections onto constants. The original convolution dominates this projection since $b_0\ge1$ by Jensen and every other eigenvalue is nonnegative. The tensor-product order is preserved and compression by the same $P$ preserves it. For the within-section factors, $W\ge e^{-\beta N_\perp/n}\widetilde W$, since the deletions repeat at each $x_1$. A tilde denotes the deleted model. On each joint isotype compare first the convolutions with $W$ fixed, then compare the potentials using the common nonzero spectra of $W^{1/2}\widetilde S W^{1/2}$ and $\widetilde S^{1/2}W\widetilde S^{1/2}$ (here use unnormalized convolutions). Min–max bounds the full sector numerator below by $e^{-\beta N_\perp}$ times the deleted numerator after $n$ steps. At identity the original full partition function is at most $e^{\beta N_{\rm del}}$ times the deleted one by pointwise comparison. Thus every positive sector mark in the full law is at least $e^{-28\beta n}$ times the same mark in the deleted law.

For the isolated tube, gauge projection at each of its two internal vertices forces all three edge spins to agree, with a unique contraction. Hence $Z_U(g)/b_0^{3n}=\sum_j u_j^{3n}|\chi_j(g)|^2$ up to angle-independent normalization. It is centre even and its curvature is the quotient in (12), since its generator is the difference of two independent weights, each of mean zero and variance $c_j$ within spin $j$. The rest has positive spatial sector traces by the same transfer proof (one may delete the tube's remaining plaquettes as well). Its even probability is $[1+Z_{\rm rest}(1,-1)/Z_{\rm rest}(1,1)]/2\ge1/2$. In the product law the even bottom moment is the rest's even moment plus its even probability times the tube curvature. This follows by differentiating the product's even projection at the identity, where the first derivatives vanish. Finally the fundamental contributes $8u^{3n}$ to the tube numerator and $\sum_jD_j^2u_j^{3n}\le\sum_jD_j^2u_j=e^\beta/b_0$, since the normalized convolution is an average of unitaries and $0\le u_j\le1$. This proves (12).

This lower bound costs a perimeter proportional to $n$, independently of the height and transverse volume. It accounts for one specified tube. It gives no upper bound on all tubes and their correlations. **CITED** for the earlier whole-layer deletion and its $e^{-5\beta n^3}$ comparison, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 160–171. Integer spin also includes propagating states. Treating all $Q_+$ as localized would overestimate the purely endpoint contribution. Charging all of it when using only $Q_-$ recovers the original $H$ exactly.

## 5. A finite-height test on the specified band

**PROVED.** Set $s=s'\ge2,\ b=sd,\ H=H(d,n)$. In this section every kernel has the same $n,\beta$. Sewing the two **unnormalized** kernels with their half slice weights and using the zero derivative at each complete pin gives

$$
 q_b=\mathbb E_{P_{d,b-d}}q_d(z),\qquad
 H(b,n)\le H-c\min(H,1)
 \ \Longleftrightarrow\
 q_d-q_b\ \ge\ T_{\rm req}:=\frac{n}{sd}\big[(s-1)H+c\min(H,1)\big].
                                                                    \tag{13}
$$

For $H>0$ the right side of (13) is equivalent to $\mathbb E_{P_{d,b-d}}q_d(z)\le q_d(1)[1-c\min(1,1/H)]/s$. The estimate uses the physical cut density from (4). Replacing that density by Haar measure, by a separately normalized transition, or by a supremum loses (13). **CITED** for the original sharing target, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-shortstep-fable.md`, lines 193–213.

Here is an all-coupling way to test (13) using the connected measurement. In (3) take $r=d$, $V=B_t^{b-d}$, and define

$$
  \Xi_{d,b}=\frac{N_d N_{2b-d}}{N_b^2}-1,\qquad
  y=\frac{N_d}{N_b}Vv-v.
$$

By the semigroup law, $y\perp v$, $\|y\|^2/N_d=\Xi_{d,b}$, and

$$
  q_b-q_d=\frac{\langle w,y\rangle}{N_d},\qquad
  |q_b-q_d|\le\sqrt{C_d\,\Xi_{d,b}},\qquad
  H(b,n)\ge sH-\frac{sd}{n}\sqrt{C_d\,\Xi_{d,b}} .                 \tag{14}
$$

Indeed $\langle v,Vv\rangle=N_b$, $\|Vv\|^2=N_{2b-d}$, and differentiating the first row of $k_b$ inserts $-v''_0=w+q_dv$. This proves all three assertions by (3) and Cauchy–Schwarz. For even $d=2m$ the signed inner product has a direct probabilistic interpretation. Under $P_{m,m}$ put

$$
 t(z)=\frac{N_d\,k_{b-m}(z,A_1)}{N_b\,k_m(z,A_1)}.
$$

Then $\mathbb Et=1,\ \operatorname{Var}t=\Xi_{d,b}$, and $q_b-q_d=\operatorname{Cov}_{P_{m,m}}(q_m(z),t(z))$. Formula (13) requires this covariance to be at most $-T_{\rm req}$, and (14) tests whether its two variances permit that size. The Gram version gives the same test at odd $d$.

For example, on the explicit window $1/4\le H(d,n)\le1$, at any $\beta>0$ and $n\ge2Ad$, a doubling with the requested gain necessarily satisfies

$$
 C_d\left(\frac{N_d N_{3d}}{N_{2d}^2}-1\right)
 \ \ge\ \left[\frac{(1+c)nH}{2d}\right]^2
 \ \ge\ \frac{(1+c)^2 A^2}{16}.                                  \tag{15}
$$

The stiffness window constrains the initial height. The flat kernel at $3d$ appears only in the bound. A certified smaller product at a point of that window would disprove sharing there. A larger product still needs the negative signed correlation in (13). For a general $[\varepsilon_0,h_1]$ the corresponding lower bound is $\big[A((s-1)\varepsilon_0+c\min(\varepsilon_0,1))\big]^2$. This is a necessary band test, with no extrapolation in height or coupling.

**PROVED (what must be paid).** The exact improvement from the odd mark and the exact cost of restoring the rest obey

$$
 \underbrace{Q_-(d)-sQ_-(b)}_{\text{gain from the odd sector}}
 \ \ge\
 \underbrace{sQ_+(b)-Q_+(d)}_{\text{cost of restoring the integer sector}}
       +\frac nd\,c\min(H,1)                                     \tag{16}
$$

if and only if (13) holds. At fixed $d\ge4,n$ the right-hand cost before the $c$-term is $16(s-1)n^2u^{3n}(1+O_{d,n,s}(\beta))$, whereas the odd gain is $4n^2u^{nd}(1+O_{d,n,s}(\beta))$. The sign of the net gain is then negative. The uniform pin bound at height four gives the same failure under the true law. For every fixed finite $A,s$, one can use $d=4,\ n=\lceil4As\rceil$ and continuity in $\beta$ to hit every sufficiently small positive lower cutoff by choosing a $\beta_1>0$ satisfying (7)'s strict step test throughout $(0,\beta_1]$, and applying the intermediate value theorem between zero and $H(4,n;\beta_1)>0$. This does not place the failure in a prescribed order-one interval. **CITED** for the scope of the original counterexample, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 117–123.

**PROVED (a sufficient spectral estimate with separate inputs).** Let $\lambda_0,\psi_0$ be the top eigenvalue and unit positive eigenfunction of the physical-time transfer on the spatial three-torus. Its kernel is continuous and strictly positive. Compactness gives a norm-attaining eigenvector, taking absolute values in its Rayleigh quotient gives a positive maximizer, and strict positivity forbids a sign-changing maximizer. The positive eigenfunction is everywhere positive by the eigen-equation, and orthogonality then gives simplicity. Smoothness follows from the kernel. The spatial seam flip commutes with the transfer, so $\psi_0$ is even. Define

$$
 G_d=\lambda_0^d|\psi_0(A_1)|^2/N_d,\quad
 \rho_-=\|B_t|_{\rm odd}\|/\lambda_0,\quad
 J_-(d)=\sum_{2j\ {\rm odd}}p_{jk}c_jc_k .
$$

Here $0<G_d\le1$ and $0\le\rho_-<1$ at each finite $n,\beta$. The orthogonal projector $P_-$ onto the odd subspace in *physical time* inserts the kernel difference in (8). Thus $\|P_-v\|^2=N_dp_-(d)$ and $\|P_-v''_0\|^2=N_d J_-(d)$. Bounding $-\langle P_-v''_0,V P_-v\rangle/N_b=Q_-(b)$ and retaining just the ground state in $N_b$ gives

$$
  Q_-(b)\le \frac{\rho_-^{(s-1)d}}{G_d}\sqrt{p_-(d)J_-(d)}.        \tag{17}
$$

This is an upper estimate for the transmitted curvature at the next height using odd-sector data at the initial height. In particular the following quantitative estimates would suffice on the desired band. For some fixed $0<\gamma<1,\ c>0$, establish uniformly at the physical $n,\beta,d$

$$
  s\,\rho_-^{(s-1)d}\sqrt{p_-(d)J_-(d)}
       \le (1-\gamma)G_d Q_-(d),\qquad
  sQ_+(sd)-Q_+(d)
       \le \gamma Q_-(d)-\frac nd\,c\min(H,1).                    \tag{18}
$$

Equations (16) and (17) prove the implication. The first inequality demands an odd spectral rate relative to a boundary overlap and marked moment. The second demands the missing upper control on the integer-spin cost. The all-coupling bound (12) goes in the opposite direction, and controls only a single tube. Positivity gives neither inequality in (18). The signed condition (13) also tests cases outside this sufficient criterion.

**PROVED (test of a possible upper bound).** Let $Q_+^0(r)$ denote the normalized integer-spin moment of the positive $S^n$ trace with $W=1$. The graph sum defining it has the factorial one-link tail of Section 2. The same min–max comparison gives the explicit enclosure

$$
 e^{-2\beta(3r-1)n^3}Q_+^0(r)\ \le Q_+(r)\le\
 e^{2\beta(3r-1)n^3}Q_+^0(r).                                    \tag{19}
$$

There is a quantitative problem with using this enclosure in (18). In the uniformly distributed lower twist $\theta=\phi/n$ only $n^3$ time–direction-1 plaquettes change. For the log weight $S_{\rm W}$, $-\partial_\theta^2 S_{\rm W}\le\beta n^3$ pointwise because the fundamental generator squares to $-1$. The variance of $\partial_\theta S_{\rm W}$ is subtracted from this expectation in the free-energy curvature. Hence $H(d,n)\le\beta d$. On **every** starting point in the band, $\beta\ge\varepsilon_0/d$. The upper multiplicative factor in (19) at $r=d$ is therefore at least $e^{4\varepsilon_0 n^3}$. The factor $\eta$ in (7) is at least $e^{11\varepsilon_0 As n^2}$. In particular (7)'s $1/16$ test cannot certify a point of the example band in (15).

For fixed $0<\beta<\infty$ one can see the loss directly. The supremum $\nu=\sup_{j>0}u_j<1$ since the normalized one-link convolution has a strictly positive kernel with unique constant maximizer, and $u_j\to0$. At $r\le n$ the unmarked $S^n$-trace is between one and $[1+(e^\beta/b_0-1)\nu^{n-1}]^{(3r-2)n^2}=1+o(1)$ as $n\to\infty$, by dropping the Gauss constraints for the upper bound. A U contributes to $Q_+^0(r)$ at every $r\ge2$, giving at least $16n^2 u^{3n}$ before division by this trace. The upper endpoint of (19) consequently diverges in this limit even with $r\le n$. No membership in the band is inferred from that limit. Using the absolute size of all within-section weights has lost the local cancellation needed for an upper estimate.

**PROVED (the pure endpoint limit).** A complementary price uses the wall curvature of the vacuum wave function, $q_\infty=-\partial_\phi^2\psi_0(A_{\exp(\phi i\sigma_3)})|_0/\psi_0(A_1)$. Taking the component of $w$ along the ground state and using $w\perp v$ yields

$$
 |q_d-q_\infty|
   \le \sqrt{C_d(1-G_d)/G_d}.                                     \tag{20}
$$

Indeed $\langle w,\psi_0\rangle=(q_\infty-q_d)\langle v,\psi_0\rangle$ and the component of the unit $\psi_0$ perpendicular to $v$ has norm $\sqrt{1-G_d}$. For fixed finite $n,\beta$, $q_r\to q_\infty$. To justify the derivatives, factor $k_r(A_g,A_h)=\langle k_1(A_g,\cdot),B_t^{r-2} k_1(A_h,\cdot)\rangle$ for $r\ge2$. A twice-differentiated endpoint row is in $L^2$. Dividing by $\lambda_0^{r-2}$, the remainder off $\psi_0$ is bounded in operator norm by $(\lambda_1/\lambda_0)^{r-2}$. The limit factorizes into the two ground overlaps, and its connected mixed derivative is zero. Equation (17), used at a fixed initial height and arbitrary larger height by the same proof, gives $Q_-(r)\to0$ and hence $Q_+(r)\to q_\infty$. Equation (12) gives a strictly positive lower bound for $q_\infty$ at each $\beta>0$. If one subtracts this exact floor and writes $\Delta_r=q_r-q_\infty$, the exact condition for recovering $H$ includes a height-independent price multiplied by $s-1$,

$$
       \Delta_d-s\Delta_{sd}\ge (s-1)q_\infty+\frac nd c\min(H,1).
$$

No sign for $\Delta_r$ is assumed. Neither the fixed-volume convergence rate nor the ground overlap in (20) has been bounded uniformly on $n\ge Asd$.

## 6. Physical units and a periodic endpoint

**PROVED (units).** With lattice spacing $a$, let $D=da$ and $L=na$. The test runs from $D$ to $sD$ at fixed $L,\beta$ with $L\ge AsD$. In the usual four-dimensional SU(2) Wilson convention $\beta=4/g_0^2$ specifies the dimensionless bare coupling. A uniform boundary field $E_{\rm phys}$ in the chosen generator convention gives $\theta=-da^2 E_{\rm phys}$ and $\phi=-DL E_{\rm phys}$. Dividing its quadratic response by the physical volume $DL^3$ gives $H=(D/L)q_d$. The two angle curvatures and $C_d$ are dimensionless. A mixed fourth field derivative per four-volume would instead equal $D^3L\,C_d$. The geometry and field convention are also given in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md`, lines 91–103 and 145–149 (**CITED**).

For $\beta>0$, the elementary strong-coupling activities can be written

$$
  u^{nd}=\exp[-\sigma_{\rm sheet}LD],\quad
  \sigma_{\rm sheet}=a^{-2}\log(1/u),\qquad
  u^{3n}=\exp[-m_{\rm U} L],\quad m_{\rm U}=3a^{-1}\log(1/u).
$$

Their leading stiffness prefactors are $4DL/a^2$ and $16DL/a^2$ respectively. These exponents price the specified graphs. A renormalized string tension or physical wall mass would require control of the remaining graphs and of the limit in $a$. The all-coupling tube bound (12) has exponent $-[28\beta+3\log(1/u)]L/a$, in addition to its prefactor. In (17) the spectral rate instead has the exact finite-box energy $m_-(L,\beta,a)=-a^{-1}\log\rho_-$, so that $\rho_-^{(s-1)d}=e^{-m_-(s-1)D}$. In physical units the first inequality of (18) asks for $(s-1)D m_-\ge\log[s\sqrt{p_-(d)J_-(d)}/((1-\gamma)G_dQ_-(d))]$. Strict positivity of the finite-box energy gives no such uniform estimate as $a,\beta,L$ vary.

**PROVED (what an exit could control).** At height $r$, write $p_{00}$ for the joint singlet weight in the spatial transfer. By wall exchange,
$2Q_+=\sum_{\rm even}p_{jk}(c_j+c_k)$. A nontrivial integer spin has $c_j\ge8/3$, and an odd spin has $c_j\ge1$. Therefore

$$
     1-p_{00}\ \le\ p_-+\tfrac34 Q_+\ \le\ q_r .                  \tag{21}
$$

The joint singlet differs from the bottom singlet marginal, as noted in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteh-checkwallcharge-astra62.md`, lines 69–73 (**CITED**). At a cube $r=n$ the last quantity equals $H$. A bound on (8) can supply the first term on the right. An independent estimate on the integer sectors can supply the second. Within the joint singlet sector, excited states still have zero wall charge. The flat Dirichlet evaluation in physical time weights eigenstates by $|\psi_\alpha(A_1)|^2$ and can give zero weight to an excited state. A periodic transfer trace counts each such state with its multiplicity.

**PROVED (conditional bridge), ARGUED (its Wilson estimate is open).** On a periodic spatial section $\Sigma$, put $\Theta_\beta(n;\Sigma)=\sum_{\alpha>0}(\lambda_\alpha/\lambda_0)^n$. One precise bridge would use boundary probes $f_i$, including neutral probes, with positive weights $w_i$. If $\sum_i w_i|\langle f_i,\psi_\alpha\rangle|^2\ge b_*>0$ for every excited eigenstate, a bound on

$$
    \sum_i w_i\langle f_i,(B_t/\lambda_0)^n
                    (1-|\psi_0\rangle\langle\psi_0|)f_i\rangle
$$

implies the same bound divided by $b_*$ on $\Theta_\beta$, by expansion in eigenstates and positivity. A resolved family of probes or an integration over pins may be needed for coverage. Both coverage and the weighted upper bound with the physical periodic measure would have to be proved. In particular one would need estimates also on the stretched spatial boxes $(qn)^j\times n^{3-j}$ (side lengths repeated, $j=0,1,2,3$). For example the periodic criterion in row 2078 uses $\Theta_\beta(n;\Sigma_j)\le1/q$ on all four boxes with its specified $q$. Two time doublings raise the purity bound to its fourth power, and the four orientation steps bound the periodic free-energy defect. This is a possible consumer for an estimate with neutral coverage. Neither a small Dirichlet odd signal nor control of (2) alone supplies that coverage. The calibrated trajectory would further need estimates uniform in its lattice spacing, couplings and allowed aspect ratios through the exit. **CITED** for the periodic quantities and thresholds, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-band-carbon.md`, lines 217–254 and 256–262, and for its distinct two-clause band target, lines 288–295.

## Verification and remaining estimate

**CHECKED by the author of row 2248.** The fixed revision identifies the task at `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md`, lines 2318, 2331 and 2338. The spatial spin-network count above checks the one-wall coefficient by a different calculation. The physical-time Gram calculation checks the sign by a different transfer direction. The new band estimates have an author check only.

**CHECKED by the Lean 4.36.0 kernel.** `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-wallfloor/WallMarks.lean` verifies the fundamental moments in (5), the product subtraction for two isolated U's, shortest simple wall paths from one bottom point on the $3\times3$ transverse torus at height four, the numerical inequality in (7)'s sufficient test, and the tube's deleted plaquettes at $(r,n)=(2,3),(4,4)$. For those two boxes a separate enumeration gives eight longitudinal and ten within-section deletions per wrap step, matching the general count in (12). The general graph and transfer arguments are written proofs. Preflight passed using the pinned helper and its dependency in scratch after the sparse checkout omitted the dependency. The SSH alias did not resolve. The session was already on the Mac mini with the designated replay volume, so the file ran directly there in the assigned row folder, with 67% free memory immediately before launch, one Lean worker, `-M 4000` and exit zero. There was no Monte Carlo or floating-point input. The complete kernel output is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-wallfloor/replay.txt`. The axiom output verbatim is

~~~text
'WallMarks.fundamental_marks' does not depend on any axioms
'WallMarks.disconnected_returns_cancel' does not depend on any axioms
'WallMarks.odd_torus_first_paths' does not depend on any axioms
'WallMarks.relative_error_step' does not depend on any axioms
'WallMarks.tube_neighbors_and_price' does not depend on any axioms
~~~

**ARGUED (open).** To deduce a decrement of the original stiffness on an order-one interval, the signed cut response in (13) must be controlled uniformly, or the odd contraction and integer-sector price in (18) must both be bounded there. The perimeter lower bound and the small-coupling strip do not establish either outcome on that window.

RESULT: PROVED the $16dn\,u^{3n}$ single-wall coefficient with pin and height control, the positive mixed covariance, the leading $4n^2u^{nd}$ propagating odd weight, an all-coupling perimeter lower bound on the discarded curvature, and the finite-height test (14)–(15). FAILED to establish a decrement or a violation in a prescribed order-one band. The first unproved step is the signed sharing estimate (13) on that band, or sufficient uniform control of the odd transmission and the integer-spin cost in (18).
