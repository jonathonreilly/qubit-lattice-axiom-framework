# MC105. Bare Wilson action at larger inverse spacings

20 December 2026 UTC. OpenAI GPT-6.3 Astra/max match105 on 99401bc4b. Working derivation, independent verification open. No framework or empirical input.

## 1. Claim and dependencies

Use the pure isotropic four-dimensional SU(2) Wilson law of [WC104](wick104.md), probability Haar, action $\lambda^2 H=\beta\sum_p(1-\operatorname{Re} U_p)$ with half trace. Take stationary infinite-volume Gibbs laws at fixed coupling first. Assume [XC70 §§1–4](cross70.md), including the transfer of [P34H (H1)–(H4)](period34-high.md) to these laws, and the **raw** full-row conditional independence and axial reversal of [PH70 §1](phase70.md) in each direction. These are branch inputs. In particular, an invariant two-point transfer identity alone would be insufficient.

For any fixed $0<\epsilon<1/4$ the conclusions of WC104 (1)–(3) and §5 hold for
$$
             m\to\infty,\qquad m\le \beta^{1/4-\epsilon}.             \tag{1}
$$
Thus for $h_p=1-\operatorname{Re} U_p$, the bare centered cell
$$
           A_x=\frac{m^4\beta}{4}\sum_{p\subset x}(h_p-Eh_p)
$$
has the separated moments of $\frac12\sum_{a,\mu<\nu}:(\mathcal F_{\mu\nu}^a)^2:$ with covariance $\delta_{ab}dd^*(-\partial^2)^{-1}$ of the linear fields. Convergence is uniform on compact configurations of pairwise distinct points, including equal times away from coincidence. No assertion at contact. On the reflected phases of WC104 the ordered scalar completion has a simple vacuum, is nontrivial and has centered edge zero. This remains inside the range already excluded by the **different** magnetic probes [GX71](gibbs71.md). Section 6 also gives the joint limits for every fixed Wilson loop action and all anchored pairs of loop curvatures, with simple vacuum in the corresponding larger ordered completion.

Put $R$ equal to the dyadic floor of $\sqrt\lambda$. Write $\lesssim$ allowing fixed powers of $\log(2\lambda)$ depending on the fixed list and moment order. Norms below can be taken at every fixed finite order. See (17) for the logarithmic refinement and (18) for the spectral projection on the actual phase transfer. The two changes from WC104 are an all-moment bound on a signed singleton error and summation at distinct centers before taking derivative bounds.

## 2. Time-odd readings with an open color

Use the odd vector of XC70 §3 for one face orientation, taking its first axis as time. Use the same translated spatial paths in each row from the same spatial root, of boundedly many coordinate runs of length $O(R)$. Call its raw version on crossing $i$ in the lower root frame $J_i(q)$. Write $U_i$ for the orthogonal rotation from the upper to the lower root along the actual time link. Reversal gives $-U_i^{-1}J_i(q)$ in the opposite frame, by the average of upper and lower prefixes.

For deterministic arrays $q_i$ with $O(R^3)$ entries per row, supported in $O(R)$ consecutive rows and satisfying
$$
       |q_i|_\infty\le C R^{-4},\qquad
       |q_i-q_{i-1}|_\infty\le C R^{-5}
$$
(extend by zero), we claim, with $P_0=I$, $P_{i+1}=P_i U_i$,
$$
                   \left\|\sum_i P_i J_i(q_i)\right\|_p
                           \lesssim R^{-2}.                          \tag{2}
$$
Relabel the interval from zero. For a single row XC70 (3) gives $\|J_i(q)\|_p\lesssim R^{-5/2}$ at the first size and $R^{-7/2}$ at the difference size. Indeed the coefficient norm at the first size is $O(R^{-5/2})$. Pairing the difference of prefixes with the face variables costs $O_{\log}(R^{-1}\sqrt R/\lambda)$ by (H1) for the width-one strips and XC70 (2) by Hölder. These bounds scale linearly in the size. One can raise the order to the next twice-odd integer.

Let $d_q(X_i)=E[J_i(q)\mid X_i]$ on the entire raw spatial row. Then
$$
  J_i(q_i)-d_{q_i}(X_i),\qquad
  U_i^{-1}J_i(q_i)+d_{q_i}(X_{i+1})
$$
are forward and reverse differences, respectively, by the stated conditional independence including temporal links, and reversal. Multiply the first by $P_i$ and the second by $P_N^{-1}P_{i+1}$ for $N$ the terminal row. Each multiplier uses only the past in the corresponding direction. Sum and estimate the two martingales **before** rotating the second sum back by $P_N$. For fixed even $p$, the norm of either sum is at most $C_p(\sum_i\|J_i(q_i)\|_p^2)^{1/2}$. Indeed in one component expand the $p$th power at each step, omit the conditional linear term and use Hölder. With $M$ the maximum partial-sum norm and $S$ the square sum of difference norms to the power $1/2$, this gives $M^p\le C_p\sum_{l=2}^p M^{p-l}S^l$. Sum over the three components. Adding the rotated sums leaves twice the desired vector and a drift difference. Its interior terms are $P_i d_{q_{i-1}-q_i}(X_i)$ and the two endpoints cost $O_{\log}(R^{-5/2})$. Contraction of conditional means proves (2). This needs no independent crossings.

## 3. The common grid and singleton estimate

Use a single lower-corner dyadic tree as in [W11 (W11.2)](signed11.md) on a cube of side $64R$ with all marks well inside. The fixed list has diameter $O(m)=o(R)$. Choose the offset so every marked base has distance at least $a/L$ to every coordinate seam at dyadic scales $a\ge L$, where $L=C_{\rm list}\log(2R)$. Indeed randomize the four integer offsets over intervals of length $R$ near the centered placement. At each scale the bad fraction per coordinate and mark is $O(1/L)$ including rounding and the bounded number of scales above $R$. Increase the constant and take the union bound. We only require the property for the original marks.

Write $G_x$ for the root path and $V_e=G_x U_e G_y^{-1}$ on an edge $e=(x,y)$. For any original mark $i$ with base $x_i$ write $r_i(z)=1+|z-x_i|_\infty$. Two geometric consequences will be used.

* The entire path to $z$ stays at distance plus one $\gtrsim r_i(z)$ from $x_i$. Indeed its segment setting bits of size $a$ lies on coordinate seams of that size and its points are within $Ca$ of $z$. Split at $a=c r_i(z)$, using the trivial unit bound for small scales if necessary. A monotone path spends $O(b)$ steps in a ball of radius $b\ge1$. Thus the sum of $r_i^{-j}$ along this path is $\lesssim r_i(z)^{1-j}$ for $j>1$.
* Let $s_z$ be the smallest common dyadic cell side covering a fixed neighborhood of $z$ needed for local words. On $r_i(z)\asymp r$, $s_z\lesssim r$, since any splitting large seam there is within $Cr$ of the mark. In any ball of radius $1\le l\le Cr$ the number on that shell at a given dyadic side $a$ is $O(l^4/a+l^3)$, by counting the splitting seams of side $a/2$. Hence the sum of $\sqrt{s_z}$ there is $\lesssim l^4+l^3\sqrt r$. Relative paths after the common prefix have $O(\log R)$ coordinate runs of length $O(s_z)$. Sorting by rectangles using (H1) gives $\|1-V_e\|_p\lesssim\sqrt{s_z}/\lambda$ on those words.

In the notation of WC104 (4) use this tree, with $g_i$ the same cut $d^*\Delta^{-1}\delta_i$ and color $e_a$. For clarity, let $\mathcal D_i$ be the raw vector field with coefficient $v_i(e)=g_i(e)\operatorname{Ad}_{G_x^{-1}}e_a$, $D_i=\mathcal D_i/\lambda$, $X_i=\lambda e_a\cdot\operatorname{Ad}_{G_{x_i}}\operatorname{Im}U_{p_i}$ and $Y_i=\lambda\mathcal D_i H$. The coefficients have zero Haar divergence by the tree, so $E[Y_i f]=E[D_i f]$. We prove
$$
                         \|X_i-Y_i\|_p\lesssim \lambda^{-1}.          \tag{3}
$$

Apply (H2) of P34H at radius $R$. Use (2) on the annulus after replacing the frames by the time trunk and averaged spatial prefixes of [CT34 §6](collar34.md). All these comparison paths start at the **one lower corner of the common dyadic tree**, for every face type. For a given choice of time run a straight time trunk at that corner's spatial coordinates. At every row use exactly the same translated coordinate-ordered spatial path to each spatial tail, independent of the crossing index and of its coefficient, including across zero coefficients. The lower comparison path branches off the trunk at the lower row. The upper comparison path continues one more time step on the trunk, uses that same spatial path in the upper row, then returns to the lower tail along its time link. Thus temporal gauge gives precisely the two prefixes in $J_i$, and any trunk segment before the first active crossing gives a common rotation. In particular the drift differences in (2) involve only changes of weights. The annular coefficients satisfy the difference bound in §2 by one further Green difference and the smooth cutoff in $\delta_i-dg_i-d^*l_i$ of WC104 §2. In detail they are sums of a first cutoff difference times a first Green difference at bounded offsets, since the uncut Hodge identity cancels off the center. The real-part errors of (H2) cost $O_{\log}(R/\lambda^2)$.

It remains to bound sums $\sum_{z,\alpha} w_z b_{z,\alpha} X_{z,\alpha}$, allowing bounded multiplicities and suppressing orientations. For the local terms of (H2), $|w_z|\le C r_i(z)^{-3}$, $\|b_z\|_p\lesssim\sqrt{s_z}/\lambda$. The smooth function $b_z$ of boundedly many local $V$'s has the perpendicular derivative at identity in (H2). For the changes of annular path just made, $|w_z|\le C R^{-4}$ on $r_i\asymp R$, and $\|b_z\|_p\lesssim\sqrt R/\lambda$ by sorting the two paths. Here $b_z$ is a difference of rotation coefficients, also for the upper path with its endpoint rail.

Use **this same tree** for every auxiliary $Y_{z,\alpha}$ at radius $R$. All active cutoffs fit. By (H3) with (H1) at these arbitrary offsets, $\|X_{z,\alpha}-Y_{z,\alpha}\|_p\lesssim R^{-3/2}$. Put $f_z=|w_z|\sqrt{s_z}$, using $s_z=R$ for the annular changes, and $K(z)=(1+|z|_\infty)^{-3}$. We have
$$
  \sum f_z\lesssim R,\qquad (K*f)(y)\lesssim r_i(y)^{-2}.             \tag{4}
$$
In fact a shell $r$ has mass $\lesssim r$. For shells comparable to $r_i(y)$ sum over dyadic distances $l\le Cr$ from $y$, using $r^{-3}l^{-3}(l^4+l^3\sqrt r)$. For other shells use the mass and the larger distance. The annulus obeys these estimates directly. Thus the replacement by $Y$ costs $\lesssim R^{-3/2}R/\lambda$.

Set $W=\sum w_z b_{z,\alpha} Y_{z,\alpha}$ with both indices summed and $a=\sum w_z b_{z,\alpha}v_{z,\alpha}$. Denote the raw field with coefficients $a$ by $\mathcal D_a$. The product rule of (H6) gives, for even $p\ge4$,
$$
 \|W\|_p^2\le
   \left\|\sum w_z D_{z,\alpha} b_{z,\alpha}\right\|_p\|W\|_p
       +(p-1)\|\lambda^{-1}\mathcal D_a W\|_{p/2}.                  \tag{5}
$$
For a local term $\mathcal D_{z,\alpha} V_e$ has bounded size by W11.2 and path summability of $K$. At identity it points along $e_\alpha$, so the indicated component of the derivative of $b_z$ vanishes there. Resetting the local words costs $\lesssim\sqrt{s_z}/\lambda$. For annular paths the unscaled derivative is bounded by a logarithmic factor by summing $K$ on their runs. Thus the first coefficient in (5) costs $\lesssim R/\lambda^2+1/\lambda$.

By (4), $\|a_y\|_p\lesssim r_i(y)^{-2}/\lambda$ at every fixed order. The path estimate above bounds $\|\mathcal D_a b_z\|_p\lesssim 1/(\lambda r_i(z))$ locally, by differentiating each rooted link. On the annular paths use $\lesssim1/\lambda$ by summability on each straight run. Since the auxiliary $Y$'s have bounded norms by (H3) and XC70 (2), differentiating $b$ in the last term of (5) costs $\lesssim\lambda^{-2}$ after summing the weights. Differentiating the raw action gradients in $Y$ gives the Hessian paired twice with $a$, costing $\lesssim\lambda^{-2}$ by finite range, bounded entries and $\sum r_i^{-4}\lesssim 1$ on the support. Finally $\|\mathcal D_a v_{z,\alpha}(y)\|_p\lesssim K(y-z)/\lambda$ by the path sum. A raw first derivative of $H$ costs $O_p(1/\lambda)$ by the incident plaquettes. This last contribution is $\lesssim R^2/\lambda^3$ by (4) and $\sum_{|y-z|\le CR} K(y-z)=O(R)$. This proves (3) by (5). All estimates apply to finite-support DLR variations and include every incident face.

## 4. Multiple insertions

Use the two-label recursion of WC104 §4. Each label brings a factor $m^2$. Among square labels in any one terminal factor there are at most two from a given original cell. If two occur, **their face and color coincide** because they came from the same square. Distinct original cells have separations between $cm$ and $Cm$ in mesh units. In particular the auxiliary marks of §3 never enter the recursion.

Write $K_j=r_j^{-3}$, $B_j=r_j^{-2}$ and $\Pi_{ij}$ for the flat projection entry including color as in WC104. By W11.2 the action of $\mathcal D_i$ on any tree transport to $z$ is a root generator of color $e_{a_i}$ times the deterministic sum
$$
       u_i(z)=\sum_{e\in\operatorname{path}(z)}g_i(e),
                  \qquad |u_i(z)|\lesssim B_i(z).                   \tag{6}
$$
In particular, differentiating a transported vector $\operatorname{Ad}_{G_z^{-1}}c$ replaces the constant root color by $u_i(z)[c,e_{a_i}]$. Iterations give nested brackets and products of the corresponding $u$'s, with no derivatives of those scalars.

For any deterministic scalar weight $b$ on this tree and any fixed unit color $c$, the score $Y(b,c)=\lambda\mathcal D_{b,c}H$ satisfies
$$
                         \|Y(b,c)\|_p\le C_p\|b\|_{\ell^2}.          \tag{7}
$$
Indeed $\mathcal D_{b,c}$ does not change its own coefficients by (6). Hence $\lambda^{-1}\mathcal D_{b,c}Y(b,c)$ is a bounded Hessian contraction of size $C\|b\|_2^2$. Test the adjoint on $Y(b,c)^{p-1}$ for even $p$ and use Hölder. This is useful for terms with no further derivative on the action.

Here are the elementary sums for $k+1$ labels, $k\ge1$, with any two of them carrying $K$ and the other $k-1$ carrying $B$. For $k\ge2$ the sum of the product over the active support is
$$
                  \lesssim m^{-2(k-1)},                             \tag{8}
$$
also with the extra factor $\sqrt{s_z}$. It is $\lesssim m^{-2k}$ if the labels are all distinct, including $k=1$. At $k=1$ for coincident labels, $\sum K_i^2 s_z\lesssim1$ by $s_z\lesssim r_i(z)$. To see (8), the total decay power is $2k+4$. Within a small fixed multiple of $m$ of one center, let $h$ be the sum of the exponents there. The contribution is
$\lesssim m^{-(2k+4-h)}\max(1,m^{4-h})$
by the shell sum of $\sqrt{s_z}$ in §3. Here $h\le6$, or $h\le3$ with all labels distinct. Outside these balls all distances are comparable to each other with list-dependent constants, giving $\lesssim m^{-2k}$. Fixed neighbor shifts do not affect these estimates. Also for $k\ge1$,
$$
       \left\| K_j\prod_{l=1}^k B_{i_l}\right\|_{\ell^2}
            \lesssim m^{-2(k-1)},                                  \tag{9}
$$
improving to $m^{-2k}$ for all distinct. Square the product. The maximal local exponent is ten, or six for all distinct, out of $4k+6$.

We record the resulting estimates for actual ordered applications of $D$, without commuting any two. A first derivative satisfies
$$
 \|D_i X_j-\Pi_{ij}\|_p+\|D_i Y_j-\Pi_{ij}\|_p
       \lesssim R^{-4}+\lambda^{-2}+m^{-2}/\lambda.                  \tag{10}
$$
For $X$ the initial frame rotation gives $u_i(x_j)O_p(1/\lambda)$ and vanishes for equal colors. A raw face insertion with weight $g_i$ equals the oriented flat insertion up to the local $V$ errors. When the colors agree the linear error vanishes, since a product of one imaginary error and the inserted color has imaginary part perpendicular to that color. The single real error is quadratic by unitarity. For $Y$ the rotation of $v_j$ is zero at equal colors and otherwise costs $\lesssim m^{-2}/\lambda$ by (7), (9). The remaining Hessian gives $\delta_{a_i a_j}\langle dg_i,dg_j\rangle$ at flat links, differing from $\Pi_{ij}$ by $O(R^{-4})$ by the two gradient tails as in WC104 (6). Every local error in this product is $O_{p,\log}(\sqrt{s_z}/\lambda)$, and at equal colors it is $O_{p,\log}(s_z/\lambda^2)$ since the real part of two identical color insertions and one imaginary error vanishes in every ordering. Use (8) and the coincident estimate. The same repeated-color cancellation is used in [QW21.9–10](matching21.md).

For $k\ge2$ write $D^k$ for the ordered list of incoming labels. Then
$$
 \|D^k X_j\|_p+\|D^k Y_j\|_p
 \lesssim
 \begin{cases}
    \lambda^{-1}m^{-4}+\lambda^{-2}m^{-2}, & k=2,\\
    \lambda^{1-k}m^{-2(k-1)}, & k\ge3 .
 \end{cases}                                                        \tag{11}
$$
For $Y_j$, expand the derivatives on the coefficients and on $H$. If none of the incoming derivatives reaches $H$, use (7), (9) at cost $\lesssim\lambda^{-k}m^{-2(k-1)}$, since a nested bracket is a fixed color up to its deterministic scalar. Every other term is a local raw action derivative with at least two insertions, prefactor $\lambda^{1-k}$, and at least two weights $K$. Each derivative of a previous coefficient brings its own $B$ by (6). Any additional raw weight $K$ can be bounded by $B$. Thus (8) suffices except for a repeated label at $k=2$. At flat links every such three-label term vanishes. Its color contraction is either the real part of three imaginary insertions, or a dot product with a bracket of two colors. Both vanish when any two colors coincide. The error now has an extra $\sqrt{s_z}/\lambda$ in norm, as required by (8).

For $X_j$ the terms with only frame derivatives cost $\lesssim\lambda^{-k}m^{-2(k-1)}$ by (6) and the bounded face norm. With at least one raw face insertion they cost $\lesssim\lambda^{1-k}m^{-2(k-1)}$ because at least $k-1$ incoming labels are remote. For $k=2$ with all labels distinct both are remote. With a repeated label the flat term vanishes by the same triple product, now pairing the output with the face color. The local frame error is $\lesssim1/\lambda$ at a mark. These arguments follow directly by writing the raw generators in the rooted plaquette word. A derivative inserts a color at a letter or its inverse, or differentiates a transporting coefficient or the final test color. Repeated raw insertions on one letter keep their actual order. No spatial sum over the marked face is needed.

Finally $H'_p=\lambda^2 h_p^2$ has two labels already used, so every incoming label is remote. In (7) of WC104 retain the factor $m^{-2}$ per incoming label by (6) and the bound on nearby $g_i$. Thus
$$
            \|D^k H'_p\|_q
             \lesssim m^{-2k}\lambda^{2-\max(4,k)}                  \tag{12}
$$
where $q$ is any fixed moment order. Indeed a first raw derivative of $h_p$ still has a factor $O_p(1/\lambda)$ from the final holonomy, including when later derivatives hit only that derivative's coefficient.

## 5. Passing to the ordered limit

In WC104 §4 first subtract $3/4$ per face in $\lambda^2 h_p=\frac12\sum_a X_{p,a}^2+H'_p/2$. Move the adjoint part of each label to the remaining factors, combining its own contraction with the subtraction. Pairings between different cells cost $O(1)$ after multiplication by $m^4$. Every other terminal factor tends to zero at every fixed moment order. In (3) the cost is $m^2/\lambda$ up to logarithms. In (10) and the first line of (11) it is bounded by a constant times $m^2/\lambda+m^4/\lambda^2$ up to logarithms. In the second line it is at most $m^4\lambda^{1-k}$ up to logarithms, and in (12) at most $m^4/\lambda^2$ up to logarithms. The same estimates apply to derivatives of $X-Y$. These bounds absorb the logarithms by (1). Hölder and the finite recursion now leave exactly the labeled cross pairings. The one-cell calculation allows replacement of the initial subtraction by the true mean by expansion over subsets. Only center separation and the list diameter entered, proving the compact uniformity.

The continuum coefficient follows from the two Green differences in WC104 §5 and the four translates per orientation canceling $1/4$. The centered return on the time axis is
$$
                       C(t)=9/(\pi^4 t^8),\qquad t>0.                \tag{13}
$$
Finite ordered Grams on reflected phases pass to the limit, and their continuous translations give the ordered completion of [MC100 §4](matching100.md). In each centered word return the disconnected contractions cancel. Every remaining term contains a cross contraction and tends to zero at large separation. Hence the zero-energy projection annihilates every centered word by the spectral theorem, giving vacuum simplicity by density in this completion. A single cell with positive buffer $v$ has positive return $C(2v+t)$ and no positive lower edge, also by the spectral theorem. This uses fixed positive physical separations first and late times afterwards. No uniform claim at a growing separation or totality in another construction is implied.


## 6. Every fixed closed edge word

There is a larger matched system at the very same spacings. Let $W,V$ be arbitrary **fixed finite** closed lattice walks based at the origin, allowing signed steps, repeats and intersections. Translate the entire word to the marked site. Write $[f]_c=f-Ef$ at each cutoff. Take all the observables
$$
 \begin{aligned}
    L_W&=m^4\lambda^2[1-\operatorname{Re}U_W]_c,\\
    T_{WV}&=m^4\lambda^2[\operatorname{Im}U_W\cdot\operatorname{Im}U_V]_c .
 \end{aligned}                                                       \tag{14}
$$
The second is gauge invariant because the two loops have a common base. Fill the oriented edge chain of $W$ by a finite signed plaquette chain $S_W$. For example sort the signed steps by adjacent exchanges contributing elementary squares, then cancel inverse steps. Let $a_W^{\mu\nu}$ be its sum of coefficients in each positive orientation. These numbers are independent of filling, by pairing the boundary with the edge cochain $x_\mu\,dx_\nu$ (unit increments in direction $\nu$ multiplied by the tail coordinate $x_\mu$). Put $\mathcal F_W=\sum_{\mu<\nu}a_W^{\mu\nu}\mathcal F_{\mu\nu}$. Then the joint separated limits are
$$
     L_W\longrightarrow \tfrac12 :|\mathcal F_W|^2: ,
       \qquad T_{WV}\longrightarrow :\mathcal F_W\cdot\mathcal F_V: .
                                                                    \tag{15}
$$
This includes all 21 symmetric pairs of oriented elementary curvatures in the six positive orientations. A zero area tensor gives a null leading reading. No growing walk lengths are allowed here.

For the proof choose the grid of §3 avoiding also the finitely many filling marks. Define $X_{W,a}$ as the corresponding component of $\lambda\operatorname{Im}U_W$ in its base's tree frame, and $Y_{W,a}=\sum_p S_W(p)Y_{p,a}$. The coefficient $g_W$ is the same linear combination of the cut $g_p$. For every fixed moment order,
$$
         \left\|X_{W,a}-\sum_p S_W(p)X_{p,a}\right\|_q
                                    \lesssim \lambda^{-1}.           \tag{16}
$$
Here $q$ is independent of the plaquette index. Indeed in rooted links all the words have factors $V_e$ or their inverses within a fixed distance of the base. The linear imaginary terms in $V_e-1$ cancel exactly by the boundary identity, using the minus sign on inverses. Every remaining product contains at least two deviations of size $\lesssim1/\lambda$ before the factor $\lambda$. Equation (3) now holds for the word. Its unscaled imaginary chord and the full chord have norms $O_{\log}(1/\lambda)$ as well.

Use (6)–(12) with the following precise changes. Each label now carries a bounded list of coefficients within fixed distance of its base, so all the radial bounds hold relative to the base. The new flat entry $\Pi_{WV}$ is the bilinear pairing of the two fillings by the old projection including color. The oriented sum of $g_W$ along $V$ is the sum of $dg_W$ over $S_V$, giving exactly this entry in the cutoff plateau (with the color delta). The tail estimate for the gradient pairing follows by bilinearity. Equations (7)–(9) are unchanged. Two labels at one site may have different words, but they still have **identical color**, including in a term of the dot product. This is the only equality used in the cancellations of (10)–(11). The face-insertion calculation for $X$ now uses a bounded number of letters, also when one link occurs more than once. Equations (10)–(11) for $Y$ still involve the original action Hessian and its higher derivatives. The proof of (12) applies to $\lambda^2(1-\operatorname{Re}U_W)^2$ using the full chord just bounded.

In (14) expand $T_{WV}$ as a sum of products of two labels of like color, initially subtracting $\Pi_{WV}$ in each. For $L_W$ use the same quaternion identity as in §5. When opening a different product the two choices of label need not give equal terms. Keep both, and subtract the actual means at the end by the one-reading estimate. The signed filling sums at distinct centers converge to the area combinations in (15), by WC104 §5 with bounded offsets. This proves (15) without differentiating the error of (16) as if a norm controlled its derivatives.

Time reflection and conjugation take these tests into the same family, including backward paths. For the ordered completion take finite words with strictly distinct positive times and the reflected Grams on the indicated phases, using all fixed shapes. The centered contractions again decay at large delay. The original cell is a finite average of translated single loops with bounded lattice offsets, with the same limiting ordered vector as the sum of the six positive plaquette readings at a common site by (15). Hence (13) witnesses nontriviality and zero edge, and the vacuum is simple on this larger completion. This still leaves arbitrary cutoff-dependent local observables and physical identification open.

### Logarithmic window and actual spectral projections

On the fixed logarithmic losses of P34H the same conclusions hold for
$$
            m\to\infty,\qquad m\le
             \beta^{1/4}/\log^{A}(2\beta)                           \tag{17}
$$
for sufficiently large fixed $A$. Indeed the logarithmic exponents in (3) can be taken independent of the fixed moment order. Equations (H1)–(H3) are used only up to fixed multiples of that order, within their growing ranges eventually, with fixed logarithmic losses. The martingale and Hölder steps have order-dependent constants and a bounded number of norm estimates, with no order-dependent powers of the logarithm required. In (5) one takes a quadratic inequality, irrespective of $p$. The grid loss $L$ has a list-dependent constant and a single power of the logarithm. The powers of $\lambda$ in the rescaled bounds leave strict slack for $k\ge4$ in (11) and $k\ge5$ in (12), even at $m=\sqrt\lambda$. For every remaining derivative bound there are at most four incoming labels, and the logarithmic powers are bounded independently of the fixed list, since the estimates use the upper bound $s_z\lesssim r$ and (6) only a bounded number of times per factor. Fixed word lengths change multiplicative constants. Choose $2A$ larger than these finitely many loss exponents before multiplying factors in Hölder. This gives (17).

For a direct consequence on the infinite-volume Wilson transfer $\mathcal R$ of the selected phase let $\mu_{m,v}$ be the spectral measure of $-m\log\mathcal R$ in the vector of the centered cell $A$ at lattice buffer $\lceil mv\rceil$, $v>0$. For any $0\le a<b<\infty$,
$$
             \mu_{m,v}([a,b])\ \longrightarrow           \frac{9}{7!\pi^4}\int_a^b E^7 e^{-2vE}\,dE.             \tag{18}
$$
Indeed its total mass and the integer moments after pushforward by $E\mapsto e^{-E}$ converge by (13) at delays $0,1,2,\ldots$. Rounding $mt$ for fixed positive $t$ changes the multiplier uniformly by $O_t(1/m)$ by the mean value theorem. One may include any transfer kernel at $E=+\infty$. The displayed density gives exactly the limiting moments by integration. Polynomial density on $[0,1]$ gives weak convergence there, and the limiting measure has no endpoint atoms. This gives a nonzero Wilson projection on every fixed positive band in this calibration. It gives no uniform lower bound for a band shrinking with $m$.

**Controls.** For a scalar comparison at one spatial point take the vacuum plus multiplication by $E$ on the positive energy space with measure
$9(E-M)^7\mathbf1_{E>M}\,dE/(7!\pi^4)$, $M\ge0$, and vector $e^{-v E}$. Its return is $e^{-M(2v+t)} C(2v+t)$ by elementary integration. Both the gapped and gapless examples have simple vacuum and the same leading short-time singularity without buffer. The full fixed-delay law (13) separates them. An extra invariant direct summand invisible to these vectors would spoil the full vacuum assertion. These tests concern the spectral inference only.

**Outside reading.** Austin Brown, Jeffrey S. Rosenthal and Quan Zhou, [Markov Chain CLTs, Theorem 2.6, pp. 8–9](https://arxiv.org/pdf/2609.07819#page=8) ([text inspected here](https://arxiv.cnoctave.top/pdf/2609.07819#page=8)), assume a stationary reversible ergodic chain, integrable state function and a finite-variance central limit theorem. Their proof adds the two directions of the Poisson identity on disjoint adjacent pairs and controls each martingale separately by orthogonality and reversal. Compare Liming Wu's forward and backward method cited there and Sheldon Goldstein, [§4, (4.8)–(4.15)](https://www.numdam.org/article/AIHPB_1995__31_1_177_0.pdf#page=7), where the projection onto gradients need only be in their closure. In (2) the odd **edge** function allows direct conditional centering, with a varying drift difference and separate root rotations. We use neither a central limit theorem nor a square-integrable Poisson solution.

**Search, checks and decision.** Compared the slow handoff, WC104, MC104, XC70, PH70, GX71, P34H, CT34, W11 and QW21. GitHub main search for plaquette Wick and open PR search for Wilson mass gap gave no replacement for the estimate. [Finite tests](match105.py) exercise the signs, grid geometry, label powers and signed fillings. Running Python 3 gave 243 reversible paths with 234 failures on reversing the drift sign, 65,536 tree endpoints, powers through order 80, six nonzero color triples and agreement on all 40,320 permutations of the eight signed coordinate steps. Same-family self-checks only. Reopen on failure of the raw Markov input, uniform arbitrary offsets in (H3), or a missed frame derivative. At $m\asymp\sqrt\lambda$ the local Hessian and signed singleton errors can still cost order one after scaling. Test the connected difference after **true** mean subtraction there. The longer running, nontrivial total matching, full vacuum and physical gap remain open.
