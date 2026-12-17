# SH40. Separation of entire local records at the noisy crossing

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, match40. Working argument conditional on the local Wilson estimates specified in §1. No independent or formal verification. No framework axiom.

## 1. Claim and strategy

Take the ordinary isotropic four-dimensional pure Wilson SU(2) law, normalized from product probability Haar and action
$\lambda^2 H_W=\beta\sum_p(1-\operatorname{Re}U_p)$ with $\operatorname{Re}$ the half-trace and $\lambda=\sqrt\beta$. Use even tori whose minimum period divided by $m$ tends to infinity, or take time infinite first at fixed spatial cutoff in the Perron order. Assume
$$
                m^{3/2}=o(\lambda),\qquad \lambda\le m^9.             \tag{1}
$$
Take $I$ to be **all** raw internal links of a cube of side $m$ and $O$ all links avoiding the concentric cube of side $Dm$, $D$ large and fixed. Rounding by bounded amounts is immaterial. With total variation in the convention $\sup_E |P(E)-Q(E)|$,
$$
 \limsup_{m\to\infty}\mathbb E\|\mathcal L(I\mid O)-\mathcal L(I)\|_{\rm TV}
             \le C/D .                                            \tag{2}
$$
In particular the buffer can grow arbitrarily slowly in physical units by monotonicity. No estimate uniform over values of $O$ is intended.

[XC39](crossing39.md) puts [CE37](coexist37.md) in (1) on its premises. Section 7 applies (2) to the vacuum of any countable extension by bounded local readings, including several-time products. The positive spectrum still reaches zero on retaining the calibrated reading, by [PA39](pa39.md). This is a result about the hidden **zero** space of that local construction. It does not identify the interacting physical net or handle [AR39](arms39.md).

The earlier [P33E](period33-ext.md) controls entropy for a smaller raw box. Here a single comparison of all links with a free law would pay for the whole volume. We use a gauge on an open cube, adding independent Gaussian divergence. We first bound the low spatial and temporal averages of that gauge from the **original** Wilson measure. Given a surrounding record, the Hessian in these coordinates is a small form perturbation of a componentwise Laplacian. Repeated couplings on nested cubes damp the initial discrepancy in energy norm. Each harmonic part is tested **after** coupling by volume averages. This avoids using a trace estimate on a cut surface or imposing a fixed boundary law. A final change of density handles discontinuous readings.

Use a dyadic open cube $Q$ of side $M\asymp Dm$ between the inner and outer cubes with center within a fixed lattice distance of their common center. Keep $Q$ and a fixed proportional margin embedded. All power estimates below are at $M\to\infty$ with $D$ fixed. Eventually $M^{3/2}\le\lambda\le M^{10}$ and $M^3/\lambda^2\to0$. Write $\lesssim$ for bounds allowing fixed powers of $\log M$ and $\le C$ for ordinary bounds. Call an event negligible if its probability is $O_N(M^{-N})$ for every fixed $N$.

Here are the Wilson inputs, all in one ordinary law, on the indicated embedded lifts.

* [H17.3](heat17.md) for elementary scaled chords and [CT34 §6](collar34.md) for higher moments of rectangles, used as in [PC39 (2)](paths39.md). A loop of $O(\log M)$ straight runs in a box of side $r\le C M$ has scaled chord $\lesssim g(r)=\sqrt r+r^2 M^{-1.12}$ in every required order through $C\log M$. Hence all polynomially many prescribed loops used below obey these bounds simultaneously outside a negligible event, by enlarging the logarithmic power and applying Markov. The same holds for elementary scaled faces.
* [PC39 (1)](paths39.md), its proof for changes of frame, [DA33.2](divergence33.md) and the centered singleton decomposition of CT34 §6 at dyadic $u\le c\sqrt\lambda$. In detail, for the prescribed inner tree $P^x$ at a face $x$ and color $e_\alpha$, the raw invariant derivative $D^x_\alpha$ inserts $h_x(y)\operatorname{Ad}_{(P_y^x)^{-1}}e_\alpha$ at the tail of edge $y$. It has zero Haar divergence. Here $|h_x(y)|\le C k_3(y-x)$ supported at distance $O(u)$, $|d h_x(y)|\le C k_4(y-x)$, $k_j(z)=(1+|z|)^{-j}$. The discrepancy
$$
   L^x_\alpha=e_\alpha\cdot\lambda\operatorname{Ad}_{P_x^x}\operatorname{Im}U_x
                          -\lambda D^x_\alpha H_W
$$
has second norm $\lesssim u^{-2}$ and fourth norm $\lesssim u^{-3/2}$. Here and below an index on a path denotes a vertex, with incident objects indexed by their base. For an arbitrary coefficient field $a$ the raw divergence $\delta a=\lambda^{-1}\sum X_j^*a_j$, with adjoints in the Wilson measure, satisfies
$$
 \|\delta a\|_2^2\le C\mathbb E(\|a\|_{\ell^2}^2+
                       \lambda^{-2}\|\nabla_{\rm raw}a\|_{\rm HS}^2).
                                                                    \tag{3}
$$
We also use the frozen curl estimate in the proof of PC39. Only the local estimates are imported. In particular no seeded phase, small heat or gap is assumed.

## 2. Coordinates and deterministic bounds

Use the open cubical cochain complex on the product of four paths, with forward coboundary $d$ and counting adjoints. On one-forms let
$$
 E(v)^2=\|dv\|_2^2+\|d^*v\|_2^2,\qquad
 \mathcal M(v)=\sup_{z,\,1\le r\le C M}r^{-1}\|v\|_{\ell^2(B_r(z))}.
$$
Colors are separate. Use fixed $C$ large enough to include the box. In deterministic formulas the norms are counting norms. The Hodge Laplacian $\Delta$ is the sum of scalar second differences with Dirichlet ends along component axes (on the edges of a path) and Neumann ends on the others (on vertices). Indeed mixed terms cancel by the signs in $d$, leaving the one-dimensional incidence matrix times its transpose or the reverse. Thus $E$ controls all component first differences, the normal components on the two end layers of their own axes and $M^{-1}\|v\|_2$. Write $G_j$ for the inverse on $j$-forms, killing constants for $j=0$. Then
$$
 v=d^*G_2 dv+dG_0 d^*v .
$$
The kernels of the inverses and their first and second differences are bounded by $C k_2,C k_3,C k_4$, respectively, using the natural even or odd reflections. To see this, extend about the ends to period $2M$ in every axis, with opposite signs for edge components in their own axes, zero on the reflection edges. There are boundedly many images and their periodic distances are bounded below by the corresponding direct distances up to an additive constant. On the period decompose the Fourier multiplier $1/\sum_j|e^{ip_j}-1|^2$ off zero by smooth dyadic frequency annuli of radius $b$ down to $1/M$. With $j$ differences an annulus contributes at most $C_N b^{2+j}(1+b|z|)^{-N}$ by summing $N$ times by parts in a largest coordinate. Each multiplier difference costs $O(1/(Mb))$ on its enlarged annulus by differentiation, with the last bounded number of modes estimated directly. Sum the geometric bounds. The same proof on the infinite lattice uses ordinary integration by parts.

In particular
$$
 \mathcal M(v)\le C E(v),\qquad
 \|a v\|_2\lesssim \mathcal M(a) E(v),\qquad
 \|G_0d^*a\|_\infty\lesssim\mathcal M(a).                           \tag{4}
$$
For the first restrict the inverse one-form Laplacian to a ball, with absolute row sums $O(r^2)$. For the second bound $aG_1 a$ by the weighted row test with weights $|a|$, using $\sup_x\sum_y k_2(x-y)|a_y|^2\lesssim\mathcal M(a)^2$ by shells. One can shift components by bounded distances in these estimates. The third follows by shells and Cauchy. We also use $\|k_3*(a v)\|_2\lesssim\mathcal M(a)\|v\|_2$ by duality and the same row argument, since $k_3*k_3\le C k_2$ by splitting into the two near balls and dyadic exterior shells. A kernel bounded by $C k_4$ acts on $\mathcal M$ with logarithmic cost by translation and summation.

Fix a root $q$ at a corner, and initially transform links along the monotone dyadic tree $T$ of PC39 to identity. Let $B$ denote the scaled imaginary parts of the resulting links and $V^T$ the links. By the loop bound all real parts are positive except on a negligible event. At seam size $s$ the scaled chord is $\lesssim g(s)$ and the number in any ball of radius $r$ is at most $C(r^4/s+r^3)$, by counting coordinate seams. Summing dyadic $s$ gives the following two bounds for $B$:
$$
 \|B\|_{\ell^p(B_r)}\lesssim r^{4/p}+M^{.88}r^{3/p},\qquad p=1,2.    \tag{5}
$$
A kernel bounded by $C k_4$ preserves these bounds up to logarithms by translation. A $k_3$ kernel sums their absolute values to $O_{\log}(M)$, or $O_{\log}(r+M^{.88})$ if cut at radius $r$.

Independently take $\eta$ standard real Gaussian on the mean-zero vertex space in each color, realized by subtracting the average of independent normals. Use the chart
$$
 U_e(A)=\sqrt{1-|A_e|^2/\lambda^2}+A_e/\lambda,\quad
 d^*A=\eta,\qquad \mathcal M(A)<M^{1.40},                         \tag{6}
$$
with imaginary quaternions. Require $U_e(A)=G_z U_e G_{z'}^{-1}$ for $e=(z,z')$, $G_q=1$ using the original links. Here $G_z$ with a vertex subscript is the gauge, distinct from the form inverses.

**Existence with high probability.** Write $G_z=g_z T_z$, $g_z=(1+u_z/\lambda)/|1+u_z/\lambda|$ with $u_q=0$ imaginary. Then $A=B-du+R$, where $R$ is bounded on each edge by
$$
 C\lambda^{-1}(|B|+|du|)(|B|+|u_z|+|u_{z'}|).
$$
This follows by subtracting the value at equal endpoints and $B=0$ before Taylor expansion. In a ball of small scaled arguments the difference estimate replaces one factor by its corresponding difference and sums both choices, taking maxima for unchanged factors. Solve
$$
 u=[G_0 d^*(B+R)-G_0\eta]_q ,
$$
where brackets subtract the value at $q$. Both $G_0\eta$ and its gradient have polylogarithmic supremum outside a negligible event, by the kernel squares and Gaussian tails. Use the norm given by the maximum of the ratios in (5) for $du$ and $M^{-1}\|u\|_\infty$. The linear terms are polylogarithmic, and on twice such a ball the Lipschitz cost of the nonlinear term is $O_{\log}(M/\lambda)=o(1)$ by (5). Contraction gives (5) for $A,du$, hence $\mathcal M(A)\lesssim M^{1.38}$. Also
$$
 |g_y-1|\lesssim M/\lambda,\qquad
 |g_y-g_z|\lesssim (r+M^{.88})/\lambda\quad (|y-z|\le r).          \tag{7}
$$
For the second use $u= [G_0 d^* du]_q$ and split at $2r$, using $C r k_4$ farther away.

**Uniqueness on the chart.** Two solutions differ by an anchored gauge $g$ with $|dg|\le C(|A|+|A'|)/\lambda$ by the edge relation. The last bound in (4) applied to $dg$ makes $g$ uniformly near identity. Use the same expansion starting at $A$, subtracting the zero solution. The exact remainder difference is bounded by $C\lambda^{-1}((|A|+|du|)|u|_{\rm ends}+|A||du|)$, by smoothness and the identity at $u=0$. Now $\mathcal M(du)\le C M^{1.40}$ and $\|u\|_\infty\lesssim\mathcal M(du)$. The equation $u=[G_0d^*R]_q$ forces $\mathcal M(du)=0$. The linearized operator is likewise invertible. This argument does not select among copies outside (6).

Work with the joint law restricted to successful (6), renormalized, losing negligible total variation. For raw differentiations one can use a Lipschitz cutoff equal to one at $\mathcal M(A)\le M^{1.39}$, zero at $\mathcal M(A)\ge M^{1.40}/2$, extended by zero off the chart. The transition is negligible. The chart inverse is smooth locally by invertibility, and compactness of the gauge group prevents loss of a solution in the interior of the chart at a limit point. All derivatives below have polynomial bounds on cutoff support, as follows also from §3. Thus differentiating the cutoff costs a negligible error by the weak product rule or smooth approximation. The other high probability bounds are used for estimates only, without differentiating indicators.

## 3. Gauge derivatives and the density

For an infinitesimal raw left insertion $t$ on links of $Q$ let $w_e=\operatorname{Ad}_{G_z}t_e$ and $\xi_z=(\partial G_z)G_z^{-1}$. Differentiating the transformed link gives
$$
 \lambda^{-1}\partial A=J_A w+T_A\xi,\qquad
 J_A w=\operatorname{Im}(w U(A)),\quad
 T_A\xi=\operatorname{Im}(\xi_z U(A)-U(A)\xi_{z'}).
$$
Thus $J_A=I+O(|A|/\lambda)$, $T_A=-d+P_A$, $|P_A\xi|\le C|A||\xi|_{\rm ends}/\lambda$. In the case of a variation in the independent normals use $w=0$ and $\xi=\lambda(\partial G)G^{-1}$, with left side $\partial A$ instead. In the two cases respectively
$$
 \xi=[G_0d^*(J_Aw+P_A\xi)-G_0 l]_q, \qquad
 l=0\ \text{or the variation in }\eta.                           \tag{8}
$$
The feedback in supremum norm is $O_{\log}(\mathcal M(A)/\lambda)$ by (4). For raw variations $\|\xi\|_\infty\le C\|t\|_2$, since $k_3$ is square summable. For normal variations the corresponding bound costs $O(\sqrt{\log M})$ by the square sum of $k_2$. These are row bounds on the entire gradient.

We give a more precise estimate for $D^x_\alpha$, $u\le M^{.745}$, and for normal insertion of color $e_\alpha$ at $x$ projected off constants. Set $R_y=\operatorname{Ad}_{G_y(P_y^x)^{-1}}$ wherever needed in $Q$. In the first case set $v=R_x e_\alpha$, in the second $v=e_\alpha$. The leading part of $\xi_y$ is $b_y v$, where $b=[G_0d^* h_x]_q$ (restrict the edges to $Q$), or $b=-[G_0\delta_x]_q$ respectively. Put $\theta=M^{.88}/\lambda$, $\tau=M/\lambda$. On the high probability event,
$$
 \begin{split}
 |b_y|&\le C(k_2(y-x)+k_2(q-x)),\\
 |\xi_y-b_y v|&\lesssim
 \theta(k_1(y-x)+k_1(q-x))+\tau k_2(q-x)+\tau^2.                 \tag{9}
 \end{split}
$$
Indeed the tree comparison by PC39 (2) and (7) gives $|R_y-R_x|\lesssim\theta$ throughout the active $h_x$ patch. This applies also if the inner path leaves $Q$, by comparing the two closed words in the enlarged lift. The direct error in (8) is bounded by $\theta$ times the first line. For the feedback on $b v$, use $\|A\|_\infty\lesssim M^{.88}$ on the decaying part and $k_3*k_2\le C k_1$ by shells. On the constant part use (5), giving $\tau k_2(q-x)$. All further terms cost $O_{\log}(\tau^2)$ by (5) and (8). Thus the derivative of $A_y$ in the units on the left of (8)'s defining variation is a **color-independent scalar times $v$**, with error bounded by the second line of (9) allowing neighbors. In the raw case $D^x_\alpha(R_x e_\alpha)=[\xi_x,R_x e_\alpha]$, since the inner tree variation commutes with its own color. This bracket costs $O_{\log}(\theta+\tau k_2(q-x)+\tau^2)$.

For the joint density keep the original links outside $Q$ and the inverse change of frame at its vertices. Equivalently parameterize each anchored gauge orbit by its tree representative and its original Haar vertex coordinates, root fixed. In the new variable $A$ the internal link density up to constants is
$$
 e^{-\lambda^2 H_Q(A)-\|d^* A\|_2^2/2}
 \prod_e(1-|A_e|^2/\lambda^2)^{-1/2}\,|\det d^*T_A|.             \tag{10}
$$
Here $H_Q$ includes the plaquettes wholly in $Q$. Other action terms involve only the outermost links of $Q$, original outside links and frame variables. To see (10), first use tree Haar coordinates on $U(A)$, keeping the orbit coordinate fixed. Replacing its vertex Haar parameters by $d^*A$ has absolute Jacobian $|\det d^*T_A|$ times a constant from $\lambda$, with domain rooted vertex variations and codomain mean-zero vectors. The tree representative has unchanged Haar measure, and the original Haar vertex parameters can be composed with these new ones without a density change. The product displayed is the hemisphere Haar density in $A$. Uniqueness makes this one change of variables on (6), without multiplicity. In particular using the density leaves the exterior Wilson weighting intact.

Write the negative logarithm of (10) as $E(A)^2/2+V(A)$. For the determinant part $V_d$ one has without logarithmic loss
$$
 |V_d''(A)[h,k]|\le C\lambda^{-2}\|h\|_2\|k\|_2 .               \tag{11}
$$
Indeed $S=(d^*T_A)^{-1}d^*$ has bounded row second norms by (8) with an arbitrary edge source replacing $J_A w$. The differentiated trace gives one product of $T'_A[h]S,T'_A[k]S$ and one trace of $T''_A[h,k]S$. The former factors have Hilbert–Schmidt norms at most $C\|h\|_2/\lambda,C\|k\|_2/\lambda$, and the diagonal of the latter costs $C|h_e k_e|/\lambda^2$ per link. Restricting only the inverse to mean-zero gauge parameters in place of anchored ones would change this calculation.

The rest $V_l$ is local and satisfies, with $\epsilon=M^{-.08}$,
$$
             |V_l''(A)[h,k]|\le C\epsilon E(h)E(k).               \tag{12}
$$
In fact the Haar term costs $C M^2/\lambda^2$ relatively. Expand the face action using half the squared chord. After its quadratic term the cubic term is $\lambda^{-1} dA\cdot Q_2(A)$, where $Q_2$ sums cross products of pairs of oriented edges in face order, with signs. The remaining second derivative is bounded by $C\lambda^{-2}$ times squared local amplitude times the two local variations. Use (4) with neighboring shifts. In the cubic Hessian the terms with $dh$ or $dk$ use (4) once. In $\langle dA,Q_2''[h,k]\rangle$ sum by parts before bounding. Interior differences of the translated face products put one difference on either factor. At a missing neighboring face every nonzero product contains a component normal to that side or a first difference up to a bounded constant. More explicitly, at a $j$ end in the $ij$ face, terms involving a $j$ edge use its controlled end value, and the two parallel $i$ edges occur in a cross product, zero at equal values by antisymmetry (also after polarization). Their difference is controlled by $E$. Cauchy and (4) give (12) since $M^{1.40}/\lambda\le M^{-.10}$. The local bound can be used with $k$ replaced by any cutoff of $k$ equal to it on all faces meeting the support of $h$.

## 4. Two estimates on the actual gauge field

The needed input to the coupling is
$$
   (\mathbb E\|A\|_2^2)^{1/2}\le C M^2,\qquad
   \mathbb E|\langle f,A\rangle|\le C\quad(|f|\le M^{-3}).          \tag{13}
$$
All weights are deterministic. Estimates with scalar weights acting on color vectors imply the componentwise versions by a fixed finite sum. This section uses the original raw law with the independent normals and the cutoff convention of §2, not a Gaussian model for the field. Put $Y_x=\lambda\operatorname{Ad}_{G_x}\operatorname{Im}U_x$ for internal faces.

### 4a. Changing to the random gauge

We claim for weights on a ball of side $r\le C M$, $|w|\le r^{-2}$,
$$
                     \|\textstyle\sum w_x Y_x\|_{L^2}\le C.        \tag{14}
$$
First the bound holds in $T$. For $r\ge\lambda^{1/10}$ use PC39 on a box at scale $r$ with a local tree, multiplying all colors by one common trunk from the global root. For $r<\lambda^{1/10}$ replace the local paths by the lower and upper row paths as in the last paragraph of PC39. The path changes cost $O_{\log}(r^2\sqrt r/\lambda)$ in second norm **summed absolutely** by CT34 and H17.3. Here the CT34 moment calculation can use reduced scale $v\asymp M^{.74}$ for $r\le v$ or $v\asymp r$ for $r>v$, in either case with $v^2\le\lambda$. The lower–upper path correction in [AN34 (5)](scalar34.md) is covered by the same estimate. Use its time-odd row bound as in PC39. In both arguments the trunk is just a common rotation. To change the resulting paths to $T$ use PC39's first comparison at outer scale $M$ with the actual weights. Its proof for the full box uses only $\|w\|_2\le C$, $\|w\|_1\le C M^2$, the path run bound and $\|k_3{\bf1}_{\le C u}*|w|\|_2\le C u$ for $u\asymp M^{.72}$. These hold at every $r$.

Partition into cells of side $l\asymp M^{.96}$ and freeze $g$ at one vertex $c$ per cell. Relative to $T$ the constant rotations cost $O_{\log}(\tau(1+M/l)^2)=o(1)$ by the $T$ bound on the pieces, using balls of size $\min(r,l)$ and (7). For the difference between $G$ and the frozen frame use the singleton proof of PC39 with $u\asymp M^{.745}$. At face $x$ its coefficients in inner colors are components of
$$
 C_{x\alpha}=R_x e_\alpha-
       \operatorname{Ad}_{g_c T_x(P_x^x)^{-1}}e_\alpha ,
 \qquad |C_{x\alpha}|\lesssim b=M^{.96}/\lambda .
$$
The raw gradient row norm costs $O(\sqrt M)$ by (8) and the tree derivatives. Also
$$
       |D^x_\alpha C_{x\alpha}|\lesssim b+\tau k_2(q-x)+\tau^2 .
$$
For the first term of $C$ use (9). For the frozen term write $(Dg_c)g_c^{-1}=\xi_c-\operatorname{Ad}_{g_c}((DT_c)T_c^{-1})$. The leading direction in (9) differs from the frozen vector by $O_{\log}(b)$. Each insertion in $T_c$ or $T_x$ also has direction within $O_{\log}(\theta)$ of the corresponding endpoint direction, by the loop estimate, comparing in the $T$ frame before the common rotation $g_c$. The sum of absolute multipliers along a tree path is bounded by shell summation. This is the same-color cancellation.

For clarity the product rule splits the difference sum into the divergence of the field
$$
       a_y=\sum_{x,\alpha} w_x C_{x\alpha} h_x(y)
                                    \operatorname{Ad}_{(P^x_y)^{-1}}e_\alpha
$$
(componentwise for $C$) and $\sum w_x(C_{x\alpha}L^x_\alpha+
\lambda^{-1} D^x_\alpha C_{x\alpha})$. The latter costs
$O_{\log}(M^2 b u^{-2}+M^2(b+\tau^2)/\lambda+\tau/\lambda)$ in second norm since $\sum |w_x| k_2(q-x)\le C$. For the divergence the frozen curl proof of PC39 gives second norm
$$
         \lesssim b+b\theta u+b u/\sqrt\lambda+\sqrt M u/\lambda .
$$
Indeed the curl of the frozen inner insertions costs $b\|k_4{\bf1}_{\le Cu}\|_1\|w\|_2$, the replacement by a common deterministic transport costs $O_{\log}(b\theta u)$, the final-face Hessian error in the square costs $O_{\log}(b^2u^2/\lambda)$ and the scaled full gradient norm costs $O_{\log}(\sqrt M u/\lambda)$. For this freezing one may use an auxiliary dyadic tree covering the whole enlarged support (including varied edges outside $Q$), as all comparison loops still have $O(\log M)$ runs. As in PC39 the one-link bracket is covered by Cauchy. All powers are negative, in particular $2+.96-1.5-2(.745)=-.03$. This proves (14).

### 4b. Short potentials

Let $K=(d^*G_2,dG_0)$ and truncate its kernels by distance to $s\asymp M^{.30}$ to obtain $K_s$. Define
$$
 Z=K_s(Y,\eta),\qquad B_1=A-Z .
$$
We have
$$
 \sup_i\|Z_i\|_{L^4}\lesssim1,\quad
 \|A\|_{L^2(\ell^2)}\le C M^2,\quad
 \|B_1\|_{L^2(\ell^2)}\lesssim M^2/s.                              \tag{15}
$$
First, on balls of radius $r\le C s$ the fourth norm of the $T$ sum in (14) is $O_{\log}(1)$. For a scalar sum $S$ use the singleton decomposition with $u\asymp M^{.6}$, testing against $S^3$. The residual and differentiated rotation cost $O_{\log}(r^2(u^{-3/2}+1/\lambda))\|S\|_4^3$, since the absolute path sum of $h_x$ is bounded. In $\lambda^{-1}D^x_\alpha S$ the direct insertion has coefficients bounded in fourth norm by $C k_4(z-x)+O_{\log}(\theta) k_3(z-x)$ at face $z$: freeze the common color and final face as in PC39. The path term per face costs $O(1/\lambda)$ in fourth norm. Thus the derivative of the cube costs
$O_{\log}(1+r\theta+r^4/\lambda)\|S\|_4^2$ by shell sums with the two weights. This bounds $\mathbb E S^4$ as asserted. For the $r^{-2}$ weights first rotate the $T$ sum by one common $g_c$, with $c$ in the ball. By (7), the remaining change to $G$ costs $O_{\log}(r^2(r+M^{.88})/\lambda)\le O_{\log}(M^{-.02})$ by absolute values. Each shell in $Z$ then costs $O_{\log}(1/r)$, and the Gaussian term has bounded fourth norm by $k_3$ square summability.

For $K(Y,\eta)$ its entire second norm at each site is bounded by a constant, and the part beyond $s$ by $C/s$, by (14) and the Gaussian kernel squares. Write $Q(A)=dA-Y$, with $|Q(A)|\le C\sum_{\partial x}|A|^2/\lambda$ on a face. From $A=K(Y,\eta)+K(Q(A),0)$ and (4) the last term costs $O_{\log}(M^{1.40}/\lambda)\|A\|_{L^2(\ell^2)}$, absorbable. For $B_1$ bound $|A|^2$ by $|Z|^2+|B_1|(|A|+|Z|)$. Use the fourth moment just obtained and the $O(M)$ absolute kernel sum for $Z^2$. For the rest use (4) and $\mathcal M(Z)\lesssim M s$ outside negligible events by the absolute kernel bound. Thus
$$
  \|B_1\|_{L^2(\ell^2)}\le C M^2/s+
     O_{\log}(M^3/\lambda)+ O_{\log}(M^{1.40}/\lambda)\|B_1\|_{L^2(\ell^2)} .
$$
This proves (15). In these estimates powers on exceptional events are harmless since chart variables are polynomially bounded and the Gaussian sources have polynomial moments.

### 4c. Cancellation in the quadratic term

For $|w_x|\le M^{-2}$ we show
$$
                   \mathbb E|\langle w,Q(A)\rangle|=o(1).         \tag{16}
$$
Taylor expansion gives signed cross products of two incident link colors divided by $\lambda$, plus a remainder bounded by $C\lambda^{-2}\sum_{\partial x}|A|^3$. The latter costs $O_{\log}(M^2 M^{.88}/\lambda^2)$ by (5), (15). For neighboring component lists $i,j$ (one fixed relative placement per site), expand
$$
 A_i\times A_j=Z_i\times A_j+A_i\times Z_j-Z_i\times Z_j+
                      (B_1)_i\times(B_1)_j .
$$
The last term after weighting and division costs $O_{\log}(M^2/(s^2\lambda))$. For each remaining type it suffices to bound $\sum_i w_i Z_i\times X_j$ in first norm by $o(\lambda)$ with $X=A$ or $Z$. The coefficients in $K_s$ are scalar in color.

For the $Y$-part of $Z_i$ expand $Y_x$ by the singleton formula at $u\asymp M^{.68}$ with coefficients $R_x e_\alpha$. The divergence contribution is $O_{\log}(s u)$ in second norm. In detail its raw vector field is a sum with coefficients
$$
  w_i (K_s)_{ix} (R_x e_\alpha\times X_j)
                 h_x(y)\operatorname{Ad}_{(P_y^x)^{-1}}e_\alpha
$$
in each output component. By (15) the $\ell^2$ norm over $i$ of $|w_i|\|X_j\|_{L^2}$ is $O_{\log}(1)$. Each $\lambda^{-1}\nabla_{\rm raw} X_j$ has row norm $O_{\log}(1)$: for $A$ use (8), for $Z$ the direct face differentiations use the square sum of $k_3$, and varying the gauge costs $O_{\log}(s/\lambda)$ by (8). The scaled derivatives of both rotations are bounded by $O(\sqrt M/\lambda)$ in row norm. Apply Young twice with absolute kernel sums $O(s), O(u)$ in (3). The residual and derivative on $R_x$ cost $O_{\log}(M^2s(u^{-2}+1/\lambda))$ in first norm, using Cauchy and (15).

The remaining term has the factor
$$
           \sum_\alpha R_x e_\alpha\times
                          (\lambda^{-1}D^x_\alpha X_j).
$$
For $X=A$ the leading part is zero by (9). Summing its error with weights $|w_i| k_3(i-x){\bf1}_{|i-x|\le s}$ costs at most
$$
      O_{\log}\big(M^2\theta+M s\theta+s\tau+M^2s\tau^2\big).     \tag{17}
$$
Indeed $k_3 k_1$ sums logarithmically, while $\sum_x k_a(q-x)\le C M^{4-a}$ for $a=1,2$. For $X=Z$ differentiate each $Y_z$ in its sum. The direct face term equals $(dh_x)(z) R_x e_\alpha$ up to $O_{\log}(\theta)k_3(z-x)$, by (7), the loop estimate and the final face chord. Terms from frame variation are $O_{\log}(1/\lambda)$ by (8). This case costs $O_{\log}(M^2\theta+M^2s^2/\lambda)$, since $\sum_{x,z} k_3(i-x) k_3(j-z) k_3(z-x)\le C$ for neighboring $i,j$. In particular replacing the near insertion error by a uniform error *before* summing would lose powers here.

For the $\eta$-part use ordinary Gaussian divergence in the independent normals, with mean-zero projection on the source index. Its second norm is $O_{\log}(s)$ by the Gaussian version of (3) with no scaling, obtained by commuting the derivative through its adjoint. Indeed the normal gradient rows of $A$ cost $O_{\log}(1)$ and those of $Y$ cost $O_{\log}(1/\lambda)$ by (8). The derivative on $X=A$ gives (17) with the normal version of (9). For $X=Z$ its direct Gaussian derivative is scalar in color and disappears, while the remaining estimate is $O_{\log}(M^2s^2/\lambda)$. The projection causes no additional term because the variation (8) already uses the projected source, or equivalently because the field is constant in the mean Gaussian coordinate. The cutoff derivative convention of §2 applies to both divergences. All the bounds preceding division are $o(\lambda)$, the largest power in (17) being $2+.88-1.5=1.38$. This proves (16).

Finally $\langle f,A\rangle=\langle K^*f,(Y+Q(A),\eta)\rangle$ with $|K^*f|\le C M^{-2}$ for $|f|\le M^{-3}$. Apply (14), (16) and the Gaussian second moment before restriction to (6). This gives (13) including the constant independent of the final physical buffer.

## 5. Couplings in the chart

Here and below expectations in the chart mean normalized restriction. They may also average over original exterior links and vertex coordinates. Choose an interior cube $J$ of freely varied link coordinates, away from the edges where exterior plaquettes touch $Q$. For fixed other coordinates $b$ in (10), the energy $E$ on variations supported in $J$ is a Euclidean norm. The conditional density there is the restriction to (6) of a globally defined density with Hessian between $1-C\epsilon$ and $1+C\epsilon$ in that norm, in the sense of convexity and Lipschitz gradient. **Only inside (6)** do we use locality.

Here are details of the extension and the negligible cost of restriction. In the full $E$ metric, (11)–(12) make $\nabla V$ Lipschitz with constant $L=C\epsilon$ on the closed chart ball. Extend $F=V+L E^2$ first. It is $L$-strongly convex with $3L$-Lipschitz gradient there. For $p_y=\nabla F(y)$ on the ball, its jets satisfy
$$
 F(x)-F(y)-p_y\cdot(x-y)\ge |p_x-p_y|^2/(18 L).
$$
In $E$ coordinates take the supremum over $y$ of
$p\cdot y-F(y)+|p-p_y|^2/(18L)$. It is $1/(9L)$-strongly convex and at $p_x$ the supremum is attained at $x$ by the jet inequality. Its convex conjugate agrees with $F$ and has $9L$-Lipschitz gradient, by the strong monotonicity of the subgradient and uniqueness of the maximizer. Subtract $L E^2$ to give the extension of $V$ used for every $b$. This device does not assert convexity of the original Wilson potential outside the chart.

For such a global conditional density $\pi_b$ with potential $U$ in interior energy coordinates we use Poincaré with constant 2. Indeed the diffusion $dX=-\nabla U(X)dt+\sqrt2\,dW$ has invariant density proportional to $e^{-U}$ by integration by parts, and two solutions with common Brownian motion contract at rate at least $1/2$ by differentiating squared distance. For smooth potentials the derivative flow gives $|\nabla P_t f|^2\le e^{-t} P_t |\nabla f|^2$. Integrate $-\partial_t\int(P_t f)^2d\pi_b=2\int |\nabla P_t f|^2 d\pi_b$ to infinity, using the contraction for convergence on Lipschitz functions. Convolution approximation of the potential preserves the two curvature bounds and gives convergence by quadratic tails and Lipschitz drift, extending the result and stationarity to the stated regularity. The global conditional moments of any fixed order in $E$ are bounded by powers of $M$ uniformly for $b$ extendible to the chart. Indeed the gradient at a chart completion is polynomially bounded by (8), (10) and the trace formula. The minimizer is within twice that gradient norm and integration by parts against powers of the distance to it gives the claim, since dimension is $O(M^4)$.

Let $p$ be its probability of the chart. Use a cutoff equal to one through $\mathcal M(A)\le M^{1.40}/2$, zero at the boundary, of bounded energy Lipschitz norm by (4). If $r$ is the fraction of the restricted conditional law beyond the inner half, its variance is at least $p(1-r)(1-p)$, and Poincaré bounds it by $C p r$. Hence $1-p\le C' r$ including $r\ge1/2$. On averaging over $b$ from the actual restricted chart law this error is negligible by §2. We can work with global conditional draws, charging negligible errors even for polynomially bounded moments by Cauchy, and restore exactly the restricted marginals by maximal coupling (keep successful draws and resample failures). This argument requires no lower bound on $p$ for rare conditions.

Take a pair of records each having the true restricted marginal. Their outer data, including $O,O'$, may be coupled. Denote their difference on $Q$ by $W$. Suppose $J$ and a surrounding cube $J^+$ have sides comparable with $M$, separated by a fixed fraction of $M$ from one another and embedded inside $Q$. Define
$$
 B(W,J^+)=\|\nabla W\|_{\ell^2(J^+)}+M^{-1}\|W\|_{\ell^2(J^+)},
$$
with ordinary component first differences. Resample both interiors of $J$ conditionally, retaining both exteriors. Let $h$ be the energy-minimizing extension of $W$ from outside $J$, hence componentwise harmonic on $J$. An energy projection gives
$$
      B(h,J^+)\le C B(W,J^+).
$$
Indeed cut $W$ off between $J$ and $\partial J^+$ with gradient $O(1/M)$. Its projection onto variations in $J$ is exactly $W-h$, with $E(W-h)\le C B(W,J^+)$. Write $W'$ for the new discrepancy. We can arrange
$$
 \mathbb E E(W'-h)\le C\epsilon\,\mathbb E B(W,J^+)
                                   +C M^3/\lambda^2+o(1).         \tag{18}
$$
For the proof start two stationary global conditional diffusions, for the two fixed outside records, driven by the same Brownian motion in $J$ energy coordinates. Each has its own correct stationary marginal at every time. For their difference minus $h$, the quadratic drift is exactly minus that vector by energy orthogonality. On simultaneous chart membership the remaining drift has norm bounded by
$$
 C\epsilon \big(B(W,J^+)+ E(W_t-h)\big)
           + C M\lambda^{-2}\|W_t\|_{\ell^2(Q)} .
$$
For (12), multiply $W_t$ by the cutoff used for the projection, equal to one also on the neighboring faces, and apply the bound along the segment inside the convex chart. For (11) use the full discrepancy and $\|v\|_2\le C M E(v)$ on the testing variation. On chart failure the global Lipschitz estimate and polynomial moments incur negligible averaged cost. By stationarity, restoration and (13), $\mathbb E\|W_t\|_2\le C M^2$ at every time. Integrate the resulting scalar norm inequality with damping $1-C\epsilon$, say to time $M$, to get (18) after restoring the restricted draws. Bounds in the initial norm are polynomial. Conditioning here resamples each marginal by its own kernel even given the **pair** of exteriors. In particular a coupling initialized independently given $O,O'$ preserves each conditional marginal given $O,O'$ at every stage.

## 6. Removing the volume cost

Write $J^-$ for a still smaller concentric cube separated from $\partial J$ by a fixed fraction of $M$. For the harmonic $h$ in (18),
$$
 \mathbb E\big(M\|h\|_{\infty,J^-}+M^2\|\nabla h\|_{\infty,J^-}\big)
               \le C\big(1+\mathbb E E(W'-h)\big).                 \tag{19}
$$
Here the primed variable matters. For a point $z$ separated from $\partial J$, $h(z)$ is a deterministic linear combination of its values in $J$ with coefficients bounded by $C M^{-4}$. Indeed cut off the infinite scalar Green function with pole $z$ by a bump one near $z$ and supported in an interior ball of comparable radius. Its Laplacian equals the pole plus an annular error bounded by $C M^{-4}$ using the kernel bounds and first and second cutoff differences. Pair against $h$ and sum by parts. For differences of $h$ use a difference of poles before cutoff, gaining $M^{-1}$. First apply the value identity on an intermediate cube to $h=W'-(W'-h)$. The part from $W'$ has expected modulus at most $C/M$ by (13) on its two actual marginals, and the rest at most $C E(W'-h)/M$ by Cauchy and Poincaré on the box. Then apply both identities from $J^-$ into this intermediate cube using absolute sums, giving (19) without paying for a supremum over the original random volume readings.

Consequently
$$
     \mathbb E B(W',J^-)\le C(1+\epsilon\,\mathbb E B(W,J^+)).
$$
Start with independent full records, retaining $O,O'$ throughout. Use 30 nested triples with next $J^+$ the preceding $J^-$ and proportional margins, all within the region of sides from $3M/4$ down to $M/3$, making each margin a sufficiently small **fixed** fraction. The initial expectation is $O(M^2)$ by (13). Since $(C M^{-.08})^{30} M^2=o(1)$ we get a bounded expectation. One further step now gives $\mathbb E E(W'-h)=o(1)$ by (18), and (19) has bounded right side. On the concentric cube $P$ of side $8m$ it follows that
$$
 \mathbb E\big(\|\nabla W'\|_{2,P}+m^{-1}\|W'\|_{2,P}\big)
                \le C m/M+o(1).                                  \tag{20}
$$
Indeed the harmonic value costs $O(1/M)$, the derivative $O(1/M^2)$, and for the remainder use $\|v\|_{2,P}\le C m E(v)$ by (4). Take $D$ large enough that $P$ is within $J^-$. All constants in the displayed leading terms are independent of $D$.

**Final total variation step.** Resample an interior cube $J_0$ of side $4m$ inside $P$. Given both exteriors of $J_0$, let $W'$ be the difference of records from (20), second minus first. Use $k=(1-\chi)W'$, with $\chi=1$ on $I$, zero outside the cube of side $3m$, $|\nabla\chi|\le C/m$. This is a translation taking the fixed first exterior to the second, unchanged on $I$. For this last argument the pair just before resampling, including its old interiors, is fixed. Use an independent conditional draw for the first interior. Denote the translated **global conditional** law by $\nu$, and the second global conditional law by $\pi$. Poincaré on $\sqrt{d\nu/d\pi}$ and Cauchy give
$$
 \|\nu-\pi\|_{\rm TV}\le
 C\left(\mathbb E_\nu\|\nabla\log(d\nu/d\pi)\|_{E^*}^2\right)^{1/2},
$$
since the variance is one minus the squared affinity. Use truncation if needed. On simultaneous chart membership before and after translation the gradient norm is bounded by
$$
 C\big(\|\nabla W'\|_{2,P}+m^{-1}\|W'\|_{2,P}\big)
                   + C M\lambda^{-2}\|W'\|_{2,Q}.
$$
For the quadratic term and (12) use a cutoff of $k$ within $P$ with gradient cost $C/m$, equal to $k$ on all faces meeting $J_0$. Use (11) on the full $k$ for the second term. The exception is negligible on average: both old records and the new first draw are within $\mathcal M\le M^{1.39}$ except for negligible probability by §2 and §5. Then the translated draw satisfies $\mathcal M\le 3 M^{1.39}< M^{1.40}$ by the triangle inequality. On the exception the global gradient Lipschitz bound times $E(k)$ suffices. Taking the conditional square root **before** averaging and using (13), (20), the expected total variation is at most $C m/M+o(1)$. Restoration of restrictions costs a negligible error. The translation leaves the central coordinates unchanged, so this bounds the expected total variation between conditional laws of $A$ there.

By conditional preservation in §5 and convexity of total variation, the same bound holds for comparing the central marginals given $O$ and $O'$ respectively, then comparing with the common unconditional marginal. For the original law the gauge orbit of $I$ has this comparison by measurable projection and removal of the negligible restriction (equivalently compare joint law with product marginals). Finally conditionally on $O$ each orbit of the central raw links carries its invariant probability by the vertex gauge symmetry supported on the central vertices. Averaging over these independent Haar rotations is the same kernel for every $O$ and reconstructs the full raw law. This proves (2). Uniformity for finite tori gives the Perron result first for finite exterior windows by convergence of bounded cylinder expectations, or weak convergence and lower semicontinuity of variation. Increase the windows by conditional approximation. No interchange with $m\to\infty$ is used.

## 7. Vacuum, adverse controls and next estimate

At spacing $a=1/m$, in any countable joint limit on (1) of uniformly bounded Wilson readings with bounded physical support, using the time-reflection-positive buffered system with compatible translates and reflections on a common mesh as in [MC35 §§2–3](matching35.md), two fixed finite words decorrelate under integer physical time shifts as the shift tends to infinity. Indeed put the first word in a cube of side a fixed multiple of $m$, then (2) applies with $D$ proportional to the separation divided by that multiple. This also holds across cutoffs for **any** diverging physical waits in the stationary Perron law, or diverging physical periodic distances on tori, by using each fixed buffer first. The limiting raw law is mixing on its entire $L^2$ space by cylinder density. For centered future words their reflected return thus tends to zero. With the positive transfer and the strictly buffered reconstruction of [MC35 §3](matching35.md), the entire kernel is the constants by density and the spectral theorem. This works for arbitrary bounded local nonlinear functions varying with cutoff and their finite products. The approximation need not be uniform over all limit vectors. Additional independent static labels, volume-spanning words and unbounded families without uniform approximation by bounded ones are outside the argument.

On [CE37](coexist37.md), conditional on its premises, XC39 and the local inputs above, this supplies the simple local vacuum in CE37 (2) for any such extension of local readings. Thus adjoining the static winding variables gives the tensor product there, with vacuum multiplicity $\dim L^2(\mu)$, at least eight. A sign constant over spacetime and read locally would give expected variation $1/2$ against its own exterior copy, violating (2). With a symmetric two-state Markov sign of physical loss rate $\gamma$, the one-point versus one distant point variation is $e^{-\gamma T}/2$, tending to zero only in the moving case. A common phase could therefore survive a single-slice test if hidden from that slice, but cannot survive (2) as a bounded local word. Conversely, separation alone cannot select a positive edge. On including PA39, that single reading has centered fixed-increment return ratio tending to one for all diverging physical waits on its premises. The mass-shifted Gaussian control in [MA39](matching39.md) instead gives a pair threshold and a strict contraction for every wait. The distinction is between absolute loss of memory and relative decay of a surviving signal.

A next test at lower coupling is to remove the full-volume term $M\lambda^{-2}\|W\|_2$ in (18) by estimating the off-diagonal trace of the inverse anchored gauge derivative across the annulus. Even success there would still leave the power margins in (14) and (16) to improve. In particular applying (2) directly at the separate unsmoothed first crossing is unjustified.

**Source and verification record.** Used the branch record and local input proofs specified in §§1, 4, plus [AN34 §§2–3](scalar34.md). A limited GitHub main search for Coulomb gauge, Brascamp and boundary influence, and an open pull-request query for Coulomb gauge, gave no matching proof among the material located. Pierre-François Rodriguez, [Decoupling inequalities for the Ginzburg-Landau gradient models](https://arxiv.org/pdf/1612.02385), introduction (0.4) and §2, (2.7)–(2.14), proof through (2.31), considers interpolation between an actual boundary and another draw with sprinkling for increasing events. Arnak S. Dalalyan and Avetik Karagulyan, [Improved Guarantees for Langevin Monte Carlo with Average Smoothness](https://arxiv.org/html/2605.31413v1), §3 around (15)–(21), compare a coupled step with a stationary diffusion. Here both marginals use conditional continuous diffusions and no discretization estimate. The determinant, changes of gauge, canceling test and successive restrictions are derived here. No continuum regularity or other-model mixing theorem is imported. The [diagnostic](shield40.py) and [log](SHIELD40.txt) test finite identities, changed signs, powers and controls. They do not establish the asymptotic estimates. Recheck the rooted Jacobian, (9), (14), (16) and restoration after (18) independently before relying on the conclusion.
