# Repo search

FINISH row 2066, checkout `27870c39d`. Author's research text, GUIDE role, no change of status. Paths beginning with `library/` or `parts/` are relative to this lane. Account paths are relative to the Sussman–Alpoge source repository at `31a47c543775`.

**CITED.** Searched `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). No hits for `one[- ]vertex` near `face|wire|response`, `open.face` near `one[- ]vertex`, `Ricard.{0,12}Xu` or `M3-L1`. Method terms included Wilson cubic, Gaussian transport, three-gluon vertex, crossing kernel, quaternion staple and one-link convolution.

- Row 455, `research/ym4d/library/out-gw.md`, main 993–1005 and PR 10141 911–922, pairs the linear curl with half the ordered commutator sum. This is the bare cubic used below. It credits Tadeusz Balaban, CMP 102b, (39), (94)–(98). See also row 80, `library/lit-balaban.md`.
- In `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`, PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, Lemma 2.2, gives the one-link density proportional to the exponential of the link quaternion dotted with the weighted staple sum. PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md`, (5), gives the fundamental convolution multiplier $I_2(\beta)/I_1(\beta)$. Row 1341, `library/gap-blockstep-astra62.md`, line 155, identifies the two-staple marginal as a convolution square. These results leave its derivative in the six outer links open.
- `parts/witness.md`, (3.8), gives the alternating plaquette 3-form. `library/witness-blocked-tree-limit.md`, (B-6), contracts it with three loop currents. `library/witness-running-tests.md`, (B1), transports a tadpole-free cubic using the full Gaussian covariance. None gives a matched face matrix.
- Row 2045, `library/gap-crux-sketch-astra62.md`, (6)–(8), supplies the square sum, free shell split and cubic variance diagnostic. Rows 2032 and 2035 concern a closed-box defect. Row 2048, `library/gap-crux-skeleton-combined.md` §§0a, 3.7, 4.5, 7, specifies this open test. Check 2059, C10, gives alternative sufficient forms with no known converse.
- Ethan Sussman and Levent Alpoge, with Claude and Codex, give the Wilson action and the crossing kernel in `YM4_sketch_500.tex`, 240–260, 2775–2795, 2820–2849. The SU(2) relative trace is a quaternion dot product. The coordinate-cut kernel is a product of central kernels before the gauge average. In `theorem_0_complete_account_raw_{I,II,III}.tex`, I 559–593 gives gauge invariance, II 60440–60470 gives reflection positivity, and III 95692–95715 gives vanishing Hessian moments under affine- and constant-annihilation hypotheses. These statements leave the open wire derivative to compute.

The row-specific prior note is absent. Row 531, `library/prior/repo-search-2026-11-08.md` §3, uses M3 for a reduced tagged current. The target terms gave no owner in `library/open-registry.md`. Follow-ups for the face change and the Dirichlet cubic gave no relevant prior result. Source ranges were located through row 244, `library/sa-index/`.

## Which open tensor is tested

Take two elementary plaquettes in planes $(n,1)$ and $(n,2)$ crossing the same face, with a common link in the normal direction $n$. Keep every link variable at the two ends. The ordinary open colour entry is nonzero. A change on the common link alone fails. One joint change on the end-layer variables cancels the entry in both planes. These are first derivatives at the flat saddle. Row 2045 leaves the interacting shell basis, reference density and conditioned cube to construct. Applying the result to $g_r$ requires that identification on the chosen shell.

**PROVED (open Wilson kernel).** Label the common lower endpoint 0 and the other two lower endpoints 1 and 2. Let $u_i$ and $v_i$ be the tangential links from 0 to $i$ in the lower and upper layers. Let $h_z$ go from the lower to the upper layer at $z=0,1,2$. In a unitary representation $R$ put $\operatorname{tr}_R=\operatorname{Tr}_R/\dim R$. Use the fundamental representation for SU(2). Define $c_g(w)=\exp((\operatorname{Re}\operatorname{tr}_R R(w)-1)/g^2)$. Thus $g^{-2}$ is the coefficient of the normalized Wilson action in this test. A different positive normalization multiplies the log response by that same factor.

Split $h_z=a_z^{-1}b_z$. This is an exact isometry on a group index. For fixed $a_z$, the variable $a_z^{-1}b_z$ has Haar law in $b_z$. Integration in $a_z$ then proves the isometry for every squared norm and every pairing. A mark on $h_z$ becomes the same mark on $a_z^{-1}b_z$. Three independent splits give the original three independent links. We can also keep $h_z$ fixed by setting $b_z=a_z h_z$. In particular the calculation can be read in the original link chart with the lower or upper half frames set to the identity.

Write $\xi=(a_0,a_1,a_2,u_1,u_2)$ and $\zeta=(b_0,b_1,b_2,v_1,v_2)$. Put $p_i=a_0u_i a_i^{-1}$ and $s_i=b_0 v_i b_i^{-1}$. The entire crossing tensor of these two plaquettes is the kernel

$$
 K_g(\xi,\zeta)=\prod_{i=1}^2 c_g(p_i s_i^{-1}).                                      \tag{1}
$$

Indeed $p_i s_i^{-1}$ is conjugate to $u_i h_i v_i^{-1}h_0^{-1}$. The trace in $c_g$ is part of the Wilson action of one plaquette. Both arguments of (1) are free. One can pair them with two independently chosen functions, or retain all their matrix coefficients. No boundary gauge projector, trace over the face, or identification $\xi=\zeta$ occurs.

## The coefficient in ordinary link variables

**PROVED.** Use anti-Hermitian Lie algebra matrices and $\langle X,Y\rangle=-\operatorname{Re}\operatorname{tr}_R(XY)$. Use a faithful representation, so $\|X\|^2=\operatorname{tr}_R(X^*X)$ is positive for $X\ne0$. Set $a_z=e^{gA_z}$, $u_i=e^{gU_i}$, and use $B_z,V_i$ on the other side. Define

$$
 x_i=A_0+U_i-A_i,\qquad
 q_i=\tfrac12\big([A_0,U_i]-[A_0,A_i]-[U_i,A_i]\big).
$$

Write $y_i,t_i$ for the same expressions in $B,V$. Then $\log p_i=g x_i+g^2 q_i+O(g^3)$. To see the sign, multiply the three exponential series through degree two. Subtract half the square of their linear sum when taking the logarithm. Each ordered pair leaves half its commutator. The open path matrix itself has $R(p_i)_{mn}-(e^{gx_i})_{mn}=g^2(q_i)_{mn}+O(g^3)$ in the chosen representation. The log of the relative holonomy is

$$
 g(x_i-y_i)+g^2\big(q_i-t_i-\tfrac12[x_i,y_i]\big)+O(g^3).
$$

For an anti-Hermitian log $Z$, the odd powers have imaginary trace. Hence $\operatorname{Re}\operatorname{tr}_R e^Z=1-\|Z\|^2/2+O(\|Z\|^4)$. Cyclicity gives $\langle x-y,[x,y]\rangle=0$ for every $x,y$. It follows that

$$
 K_0=\exp\!\left(-\tfrac12\sum_i\|x_i-y_i\|^2\right),\qquad
 \frac{K'_0}{K_0}=-\sum_i\langle x_i-y_i,q_i-t_i\rangle.                    \tag{2}
$$

The prime differentiates in $g$ with the displayed Lie algebra arguments held fixed. Formula (2) gives the whole first variation on this patch, including its dependence on both end frames.

**PROVED (three free colours).** Let $T_a$ be an orthonormal generator basis and write $f_{abc}=\langle[T_a,T_b],T_c\rangle$. Extract the coefficient of $A_0^a U_i^b V_j^c$ in (2). Only the pairing of $V_j$ with $[A_0,U_i]/2$ contributes. Its value is

$$
 {\cal V}^{ij}_{abc}=\tfrac12\delta_{ij} f_{abc}.                             \tag{3}
$$

In SU(2) take the unit imaginary quaternions $T_1,T_2,T_3$ with $T_1T_2=T_3$. Their commutator is $2\sum_c\epsilon_{abc}T_c$. Thus (3) is $\delta_{ij}\epsilon_{abc}$ with **no colour index summed**. In unsplit physical coordinates $h_z=e^{gH_z}$, take $a_z=h_z^{-1}$ and $b_z=1$. Then the coefficient of $H_0^aU_i^bV_j^c$ is $-\delta_{ij}f_{abc}/2$. Both planes have the same sign in either orientation convention.

There is a direct check using physical links. Set $a_0=e^{gT_1}$, all other frames to the identity and $u_i=e^{gT_2}$, $v_i=e^{gT_3}$ in both planes. The actual normal link is $h_0=e^{-gT_1}$. In each plaquette the quaternion scalar part of $e^{gT_1}e^{gT_2}e^{-gT_3}$ is $\cos^3 g+\sin^3 g$. Each product with one or two distinct imaginary units has zero scalar part and $T_1T_2(-T_3)=1$. The coefficient of $g$ in $\log K_g$ is therefore $+2$ for the pair. The same witness in a compact nonabelian Lie algebra uses $A,B$ with $[A,B]\ne0$ and $V=[A,B]$. The single-plane coefficient is then $\|[A,B]\|^2/2$. It vanishes for commuting colours.

## One face change for both planes

**PROVED (matched change).** On the joint face space $E=G^3\times G^2$, use the map

$$
 F(a,u)=(a,p),\qquad p_i=a_0u_i a_i^{-1}.                                   \tag{4}
$$

It keeps the shared $a_0$ once. Its inverse takes $u_i=a_0^{-1}p_i a_i$. For each fixed $a$, left and right Haar invariance on the two $u_i$ proves that $F$ preserves product Haar measure. Thus $U_F f=f\circ F$ is unitary on the joint face. The original operator is $K=U_F C U_F^{-1}$, where $C$ has kernel $\prod_i c_g(p_i s_i^{-1})$ in the **independent** coordinates $(a,p),(b,s)$. This equality follows by substitution with the integration variable on the right. In a gluing $\int f(\xi)h(\xi)\,d\xi$, the substitution is the identical change for both factors. In matrix notation one tensor receives $U_F$ and its neighbour receives $U_F^{-1}$. It works for unequal external fields, every uncontracted index, and every pulled-back mark.

For a unitary representation $D$, the open entry at a path is

$$
 D(p_i)_{mn}=\sum_{k,l}D(a_0)_{mk}D(u_i)_{kl}\overline{D(a_i)_{nl}} .
$$

The free indices $m,n$ can be different. Taking tensor products keeps both paths open. More explicitly, let $Jf(a,u)=f(p_1,p_2)$. This pads by the constant function of the frames and applies $U_F$. Haar invariance gives $J^*J=1$. If $C_{\rm path}$ is the central two-link operator on $G^2$, (1) is $J C_{\rm path}J^*$ with **both external arguments free**. The full unitary $U_F$ also acts on tensors outside the image of $J$. This identity does not assign a reference density to the frame variables.

At polynomial degree $M$ in row 2045 the unmarked boundary features span a finite space of products of entries and their conjugates. The substitution (4), its inverse and the link split send these to finite sums of such products. The Haar identity makes the pullback an isometry onto its image. Choose orthonormal bases in the two spans, padding if needed. Its matrix and adjoint give the two changes on the wire. No new representation cutoff is needed. A local marked integral uses the mark composed with the inverse change. Group the bounded patch first if a mark meets a split link. The unsplit construction below keeps the original assignment of marks to physical links.

Set $p_i=e^{gX_i}$ and $s_i=e^{gY_i}$. For unitary matrices,

$$
 \operatorname{Re}\operatorname{tr}_R(e^{-gX}e^{gY})
   =\operatorname{Re}\operatorname{tr}_R(e^{-gY}e^{gX})
   =\operatorname{Re}\operatorname{tr}_R(e^{gX}e^{-gY}).
$$

The first equality takes the adjoint. The second uses cyclicity. Hence $C_g(X,Y)$ is even in $g$ at **every pair** of scaled arguments. Its removable limit at zero is $K_0(X,Y)$ from (2). Its linear term is identically zero. All statements here concern the vacuum kernel with arbitrary free indices. A specified mark can have its own linear term.

The infinitesimal matrix can be read off without a trace argument on a sewn face. Make the fixed linear identification $U_i\leftrightarrow x_i=A_0+U_i-A_i$ in the Lie algebra chart, keeping $A$. The change (4) now reads $x_i\mapsto x_i+gq_i+O(g^2)$ with

$$
 q_i(A,x)=\tfrac12\big([A_0+A_i,x_i]+[A_0,A_i]\big),\qquad
 L=\sum_i q_i(A,x)\cdot\partial_{x_i}.                                      \tag{5}
$$

Invariance of the trace pairing makes each $\operatorname{ad}(A_0+A_i)$ skew-adjoint. Its trace is zero, so $L$ has zero divergence and is formally skew-adjoint on compactly supported smooth tests. The exponential-chart Haar density has zero linear term, since inversion sends $gX$ to $-gX$ and preserves Haar measure. After removing the common scalar Jacobian of rescaling, this gives the same tangent pairing as Lebesgue measure. The kernel of $[L,K_0]$ is therefore $(L_\xi+L_\zeta)K_0$, exactly (2). The inverse face change subtracts this commutator. The second $L$ is the **same operator** evaluated on the other argument. This verifies the signs at both ends independently of parity.

**PROVED (sew just the common link).** A change restricted to the shared physical link has a stronger test. Leave the six outer links free. Their two staples are $S_i=u_i h_i v_i^{-1}$, with $\log S_i=g s_i^{(1)}+g^2 s_i^{(2)}+O(g^3)$. The two tensors meeting on $h=h_0$ are $c_g(S_1h^{-1})$ and $c_g(h S_2^{-1})$. Sew only $h$ and divide by the value at identity outer data. Call the resulting open kernel $H_g$. Row 1341, `library/gap-blockstep-astra62.md`, line 155, identifies the two-staple kernel as a convolution square. Here we need its first derivative in the raw outer links.

Put $h=e^{gZ}$ and $d=s_1^{(1)}-s_2^{(1)}$. The linear correction in the two log weights is $-\sum_i\langle s_i^{(1)}-Z,s_i^{(2)}\rangle$ by (2). The free $Z$ integral has mean $(s_1^{(1)}+s_2^{(1)})/2$ by completing the square. The identity is its unique group saddle at zero boundary, the Hessian is positive, and the fixed-box domination argument below applies with this one integration variable. Thus

$$
 H_0=e^{-\|d\|^2/4},\qquad
 H'_0/H_0=-\tfrac12\langle d,s_1^{(2)}-s_2^{(2)}\rangle .                    \tag{5a}
$$

For $S_1=e^{gT_1}e^{gT_2}$ and $S_2=e^{gT_3}$ this ratio is $+1/2$. Indeed $s_1^{(2)}=T_3$ and $s_2^{(2)}=0$. A matched matrix on $h$ and its inverse, or an isometry and its adjoint, preserve this sewn kernel at **all** outer arguments. Split the identity-data scalar equally between the two halves. If both normalized halves had zero derivative in the fixed pairing after the change, the product rule would give zero in (5a). This rule holds for finite differentiable matrices. For Hilbert-space halves it holds if they are differentiable in the common $L^2$ norm, by Cauchy–Schwarz. This excludes simultaneous first-order removal on the shared wire alone under that regularity, with raw exterior data. A field-independent scalar cannot remove a coefficient that changes sign when the first two colour directions are interchanged.

This test also has an exact repair if each *outer* packet carries all three links of its staple. On each packet keep $u_i,v_i$ and replace $h_i$ by $S_i=u_i h_i v_i^{-1}$. The inverse is $h_i=u_i^{-1}S_i v_i$, and conditional Haar invariance gives the same isometry proof as (4). Now **each half tensor**, with the common link still open, has the form $c_g(e^{gX}e^{-gZ})$ and has zero first derivative. The common link uses the identity on both sides. This version needs the whole staple on its exterior packet. Formula (4) instead uses a joint end layer. Neither construction supplies an off-face field to a matrix on the original link alone.

**PROVED (placement on an actual cut).** There is a version using the unsplit physical links and no auxiliary frame. Assign each normal link to its lower site, as in the outgoing-link convention of row 2045. On the lower face packet keep $h$ and replace $u_i$ by $h_0^{-1}u_i h_i$. The upper packet keeps $v_i$. These are different packets. At a seam that carries the lower packet both incident tensors use exactly that substitution and its dual. On the upper seam both use the identity. The rule is periodic if applied to disjoint slabs from even layers to odd layers, with the same parity pattern at each transverse site. It acts across one lattice spacing. The change uses links based on that layer. Exterior tensors, including local marks, use its inverse. Distinct tangential edges have distinct targets and leave all frame controls fixed, so their substitutions commute even at a shared endpoint. On an open layer or even torus, group the edges by their three directions and by the parity of the tail in that direction. Within each of the six classes the edges have disjoint endpoints. This gives a schedule of bounded range and depth. The elementary two-plane change needs five links.

This realization passes the selected crossing on both planes. It also shows the limit of the construction. In the next slab the formerly upper tangential links meet a new set of normal links. Fix the other frames used for the change to the identity there and vary the new normal link. The witness following (3) survives, with its sign set by orientation. Also, a tangential plaquette on one layer is only conjugated by its endpoint frame changes. Its Wilson action still has its cubic. A success on the selected crossing gives no simultaneous cancellation on all the surrounding tensors.

## Check with the interior of a Wilson cube integrated

**PROVED (ordinary Dirichlet face variables, fixed finite cube).** Take the lattice box $[0,N]^4$, $N\ge1$. Keep all bonds contained in its boundary free with values $e^{gy_e}$. Assign a plaquette to the cube containing its base site in $[0,N)^4$, using positive coordinate directions. Write $\omega_p=1$ on assigned plaquettes and zero otherwise. This counts each plaquette once on tiling. Every omitted plaquette of the closed box lies wholly in its boundary. Write $I_g(y)$ for the interior Haar integral divided by its value with identity boundary. This function specifies an open tensor on **all** boundary arguments.

Fix a forest by taking one bond in direction $-4$ from each strictly interior vertex towards the face $z_4=0$. A gauge change, equal to the identity on the boundary, sets those links to one. Indeed the required vertex values are the successive path products from the roots. For fixed forest links all remaining interior links undergo left and right Haar translations. The forest integrals are then integrals of one. On this slice let $Hy$ be the extension of $y$ that minimizes $Q(Z)=\tfrac12\sum_p\omega_p\|dZ(p)\|^2$, with zero forest coordinates. Here $dZ(p)$ is the oriented sum around $p$. The interior Hessian is positive definite. A zero with zero boundary has zero curl. Swapping adjacent coordinate steps across a plaquette and deleting backtracks makes its path sums independent of path in a box. It is a gradient, its potential is constant on the connected boundary, and the zero forest bonds give that same value at every interior vertex. Thus the zero is unique and $Hy$ is linear in $y$.

For each oriented plaquette let $Z_1,\ldots,Z_4$ be its signed step values in order. Define $V_p(Z)=\langle dZ(p),\sum_{\ell<m}[Z_\ell,Z_m]/2\rangle$. The complete first derivative is

$$
 I_0(y)=e^{-Q(Hy)},\qquad
 \frac{I'_0(y)}{I_0(y)}=-\sum_p\omega_p V_p(Hy).                            \tag{6a}
$$

Here is why this is a derivative of the Wilson integral. With identity boundary a zero of the group action has every plaquette holonomy equal to one. Faithfulness gives this from $\operatorname{Re}\operatorname{tr}_R R(w)=1$. The same path swaps and the fixed forest give the identity configuration. Compactness now gives a positive action outside any fixed small chart, also for $e^{gy}$ near the identity. That part is exponentially small at this fixed $N$. In the chart write the unscaled action as $S(v,b)$ for interior and boundary logs. It has zero constant and linear terms. Its interior Hessian is positive at the origin and stays positive on a smaller ball. Taylor expansion in $v$, and $\|\partial_v S(0,b)\|\le C\|b\|$, give $S(v,b)\ge c\|v\|^2-C'\|b\|^2$ there. After $v=gz$, $b=gy$, differentiating $S(gz,gy)/g^2$ costs at most $C(\|z\|+\|y\|)^3$. This follows by integrating its Hessian along the radial segment and bounding the third derivative of $S$. With a smooth cutoff inside the chart, a polynomial times $e^{-c\|z\|^2+C'\|y\|^2}$ now dominates the differentiated integrand. The common rescaling power cancels in $I_g$. The Haar factors are even to first order. These bounds justify passage of the derivative through the fixed-box integral.

The degree-three term in the action is $\sum_p\omega_p V_p$ by the ordered-product formula above. Complete the square in $Q$. The interior free field is $Hy$ plus a centered Gaussian with covariance a bond matrix times the identity in colour. The quadratic form has exactly this colour structure. In the mean of $V_p$, one noise factor or three have zero mean. Pairing two noise factors contracts two indices of $f_{abc}$ with $\delta_{ab}$ or its permutation. The contraction is zero because cyclicity makes $f$ alternating. Thus the mean is $V_p(Hy)$, also zero at $y=0$. This proves (6a) with the normalization in its statement.

For an explicit two-plane boundary test take $n=3$ and arbitrary Lie algebra elements $A,B,C$. Use the boundary values of the field

$$
 Z_3(z)=A,\qquad Z_1(z)=Z_2(z)=B+z_3 C,\qquad Z_4(z)=0 .
$$

It equals $Hy$. Its forest values vanish, its curls on the oriented $(3,1)$ and $(3,2)$ plaquettes are $C$, and all other curls are zero. At every bond varied in the minimization the two incident plaquettes in each transverse direction have opposite signs and unit weights. The constant curls therefore give zero first variation of $Q$. Strict convexity proves the claim. On either active plaquette the word is $e^{gA}e^{gY}e^{-gA}e^{-gX}$ with $X=B+z_3C$ and $Y=X+C$. Its second log coefficient is $[A,Y]-[Y,X]/2$. Pairing with $C$ leaves exactly $\langle[A,B],C\rangle$. Each orientation has one assigned plaquette at each of the $N^4$ base sites. Therefore

$$
 \frac{I'_0(y)}{I_0(y)}=-2N^4\langle[A,B],C\rangle.                         \tag{6b}
$$

For the three unit quaternions this is $-4N^4$. This second experiment uses a different boundary field from (3) and integrates the full interior. It shows why an argument based only on oddness of an interior Gaussian, or only on the even crossing kernel, would give a wrong answer for the undeformed open cube. The boundary data in (6b) extend across the box. They give no lower bound on a high-frequency shell after projection.

## What reaches the square sum

**PROVED (a matrix test of the projection).** Work first on a bounded symmetric domain of rescaled face variables, with fixed test functions. Include the square roots of the Haar densities at both ends, after removing the common scalar from rescaling. Those densities have zero first derivative. In the raw chart the kernel $K'_0$ is odd under simultaneous sign reversal of both arguments by (2). Its value at the two-plane witness is nonzero. Take small neighbourhoods of the two arguments on which the kernel has one strict sign. The matrix element between their indicator functions is nonzero by integration. Compress to their span and the span of their reflected indicators. The orthogonal compression commutes with sign reversal. Conjugating the compressed derivative by sign reversal negates it and preserves its trace. Its trace is zero and its matrix element remains nonzero. Assign this finite space to one fine factor, take its density $\tau=I/\dim$, and keep the coarse factor scalar. Row 2045's conditional functional $\phi(Y)=\operatorname{Tr}(\tau^{15/16}Y)$ kills the derivative. The residual $D=B-\phi(B)\tau^{1/16}$ **retains** the derivative. Scalar half weights only rescale it. This is a fixed compression detecting an actual open entry. It gives no uniform lower bound in the shell label.

In the recoded variables the derivative vanishes before either projection. The first surviving term of the bare crossing kernel is explicit. For one path pair,

$$
 \log c_g(e^{gX}e^{-gY})
 =-\tfrac12\|X-Y\|^2+
   \frac{g^2}{24}\left(\operatorname{Re}\operatorname{tr}_R\big((X-Y)^4\big)+
                         \|[X,Y]\|^2\right)+O(g^4).                          \tag{7a}
$$

To verify it, the degree-four trace polynomial, multiplied by $24$, has terms $X^4-4X^3Y+6X^2Y^2-4XY^3+Y^4$ under the trace. In $(X-Y)^4$ the six mixed words with two of each letter give four copies of $\operatorname{tr}_R X^2Y^2$ and two of $\operatorname{tr}_R XYXY$. The difference is $-\operatorname{tr}_R[X,Y]^2=\|[X,Y]\|^2$. The parity identity gives the stated remainder. In SU(2) the first trace in the parentheses is $\|X-Y\|^4$ since the square of a pure quaternion is minus its squared length. The two plaquette coefficients add in the log.

On any fixed bounded chart $\Omega$, the matrix exponential series and its derivatives converge uniformly on the closure. Equation (7a) gives $\sup|K_g^{\rm rec}-K_0|\le C_\Omega g^2$, also after including the smooth even Haar densities. An integral kernel bounded there by $h$ has Hilbert–Schmidt norm at most $h\,|\Omega|$. Its $S_{16}$ norm is at most its Hilbert–Schmidt norm, by the same inequality for singular values. Orthogonal compression preserves the bound. For a fixed reference the residual projection costs at most two. The conditional map $\Pi_r$ is contractive and tensoring with $\tau_r^{1/16}$ preserves the norm. These estimates apply to the fixed patch and chart.

At finite cutoff $M$ the algebraic sewing and the parity also hold for row 2045's polynomial weight. The Wilson saddle used in (2), (6a) and (7a) has an explicit finite-cutoff realization. Set $s=g^{-2}(1+\operatorname{Re}\operatorname{tr}_R R(w))\in[0,2/g^2]$. The relative error of the exponential truncated after degree $M$ obeys

$$
 e^{-s}\sum_{k>M}\frac{s^k}{k!}\le 2^{-(M+1)}e^s\le e^{-2/g^2}
 \qquad(M\ge 8/g^2).
$$

The first bound follows by summing the exponential series at $2s$. The second uses $\log 2=\int_1^2 dt/t\ge1/2$. At any fixed number of plaquettes $P$ the ratio of the truncated weight to the exponential lies between $(1-e^{-2/g^2})^P$ and one, even after integration against positive Haar measure. The field-independent scalar per plaquette cancels in the normalizations. Thus the same first coefficients follow along this cofinal choice of finite $M$, with an error smaller than any power of $g$. This argument gives no uniform shell or volume estimate.

**ARGUED (next exact test).** Specify the finite face and shell spaces on each seam, including the corner indices, the factor densities and the half weights. In that basis compute the open derivative $\dot T_x$ for the selected shell insertion. Formula (6a) gives the bare vertex functional before this split. Let $L_f$ act on wire $f$ and by the identity on the other factors. For fixed weights $W^\pm$ and fixed product reference, set $J_r C=C\otimes\tau_r^{1/16}$. With the incoming inverse convention, exact removal of the shell's linear coefficient asks for

$$
 (1-J_r\Pi_r)\Pi_{r+1}\cdots\Pi_J
 \left[(W^-)^{-1}\left(\dot T_x-\sum_{\rm in}L_f T_x^0
                   +\sum_{\rm out}T_x^0 L_f\right)(W^+)^{-1}\right]=0 .      \tag{7b}
$$

Here $T_x^0$ is the free tensor. Each $L_f$ occurs on both tensors incident to $f$. If weights or conditional maps vary, differentiate their factors as well. Equation (5) solves the matched equation for the specified crossing before projection. The neighbouring slab, the tangential action and the conditioned propagator still enter the whole-cell equation. Row 2045, (8), gives flat finite-range noises and leaves this conditioned propagator open.

**GUESSED (M3-L1).** After that compatibility test, bound the free residual, the remaining regular-chart terms beginning at $g_r^2$, and the part outside the charts, in the same weighted $S_{16}$. The desired estimate is $A(2^{-\eta r}+(1+r)^{-1})$ with $A,\eta$ chosen before $r_0,j,M$. A linear coefficient that decays with frequency can also meet this estimate. A fixed unsuppressed coefficient of order $g_r$ is the term this GUIDE tests.

**CITED (consumer).** Éric Ricard and Quanhua Xu's martingale inequality gives the finite product-density estimate used in row 2045, (6), with $q-1=15$. If the preceding shell estimate holds, its tail contribution is at most

$$
 30 A^2\left(
  \frac{2^{-2\eta(r_0+1)}}{1-2^{-2\eta}}+\frac{1}{r_0+1}
 \right).
$$

This follows from $(u+v)^2\le2u^2+2v^2$, the geometric series and $(r+1)^{-2}\le1/r-1/(r+1)$. With $g_r^2$ of order $1/r$, an upper bound $C g_r$ alone gives a harmonic majorant. To infer divergence of the actual series one would need a lower bound on enough actual shells. After a uniform tail bound one still needs the retained enclosure of M3-L2 and the size test of M3-L3. [Ricard and Xu, Theorem 1 and its iteration](https://arxiv.org/abs/1405.0431).

## Verification

The proof uses trace identities, Haar substitution and a fixed-dimensional Gaussian integral. The diagnostic `ym4d-onevertex/check_words.py` takes a different algebraic path. It multiplies ordered exponential series over the rationals and reduces their words by cyclicity and adjoint reversal of the real trace. All six checks passed for the raw cubic in each plane, the sewn cubic at the Gaussian mean, the recoded cubic and quartic, and the affine Dirichlet plaquette. Each identity has a hand proof above.

`ym4d-onevertex/OneVertex.lean` contains seven supplemental theorems covering the open colours, two-plane sign, sewn numerator, recoded mixed colours, both face inverse laws and central-weight parity. Replay with `sh ym4d-onevertex/replay.sh` from the lane. The script requests Lean 4.36.0 with one thread. The source imports only `Init` and uses kernel reduction and rewriting. It requests the axiom dependencies of all seven statements. The Lean source SHA-256 is `c13ee332469a85a92e8f66868c733fcc08662430a43b78eb43d5b9c7c2e02f85`. The intended trusted base is the Lean 4.36.0 kernel and its core environment. The laptop had no accessible executable for that version. The script exited 127 before elaboration, so kernel replay and its axiom report are pending. No compiled evaluator, numerical fit or unchecked computation supplies a proof step.

## Summary

The raw open face sees the alternating three-colour tensor. Sewing only the common link leaves the value $+1/2$ in (5a), which rules out a repair on that wire alone with raw exterior data. With the endpoint frames available, one unitary change removes the entire linear crossing term in both planes. The first remaining crossing term is (7a), of order $g^2$. In the ordinary Dirichlet cube the full first derivative (6a) can survive integration of the interior. Rule 12(h) limits the inference to these face presentations. A compatible assignment for the projected whole-cube response (7b) is the next test.

RESULT: Raw SU(2) crossing fails the linear cancellation test. The joint endpoint-frame recoding passes it on the specified two-plane crossing with one matched wire matrix. M3-L1, the other form L leaves and the Yang–Mills mass gap remain open.
