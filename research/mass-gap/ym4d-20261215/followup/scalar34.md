# AN34. Angular estimates, a second action coefficient and finite-time inverse moments

16 December 2026 UTC. Exploratory working argument, conditional on the unseeded inputs of [DA33](divergence33.md), [SC33](scalar33.md) and the local tree estimates specified below. Ordinary isotropic Wilson SU(2) with probability Haar, $\lambda=\sqrt\beta$ large, $J=\log(2\lambda)$, all finite periods even and at least $4096\lambda^{5/8}$. The notation $\lesssim$ allows fixed powers of $J$. No seed, change of the Wilson law or model identification is assumed.

**Mean and windows.** Write $e=\beta\mathbb E H/|\Lambda|$, $H=\sum_p(1-\operatorname{Re} U_p)$, $c_*=9/2$ and $\epsilon=\lambda^{-2-1/200}$. On the tori and their stationary time limits there is a common real constant $d$ with
$$
 e=c_*+d/\beta+O(\epsilon).                                      \tag{1}
$$
We give a convergent local Gaussian prescription for $d$ without evaluating it. On SC33's $n^3$ cylinder use exactly its $\chi,F,Q,\nu_k,\mathcal R$ and $\eta=\lambda^{-5/24}$. Its normalized log-coupling mean on $[X,X+W]$, $0<W\le1$, at fixed $n$ satisfying the margin at the upper end, obeys
$$
 \overline{|\chi-c_*|}
 \le C J_-^C\lambda_-^{-5/12}+C\epsilon_-/W,\qquad
 \lambda_-=e^{X/2}.                                             \tag{2}
$$
Thus even a fixed **additive** width in $\beta$ suffices, or width $\lambda_-^{-a}$ for $0<a<1/200$. This improves the untruncated inverse estimate in mean by SC33.2. To see (2) use $\chi=e-\partial_{\log\beta}e$ and (1) at both endpoints. The difference of the explicit $d/\beta$ terms costs $O(W/\beta_-)$, and SC33.6 bounds the negative part throughout. No derivative of an error estimate is taken.

**At every coupling.** For integer $T\ge 2$, $V=n^3T$ and $b=\epsilon\sqrt V\le1$, set $L_T(r)=\min(T,(1-r)^{-1})$. Then
$$
 \sup_k\int L_T\,d\nu_k\le C,\qquad
 \sup_{|k|_\infty\le\eta}
 \int_{1-r\le\eta} L_T\,d\nu_k
 \le C[J^C\lambda^{-5/12}+T^{-2/3}+b^{2/3}].                  \tag{3}
$$
This prices even the mass below $1/T$ at $T$, including the actual fine constant. For example $n\asymp T\asymp\lambda$ is allowed and the second bound tends to zero. The moment is fully inverse on $1-r\ge1/T$. By orthogonality these are simultaneous bounds in the input coefficient norm. On any subspace with $Q^*Q\ge cI$ they hold in the actual image norm with an extra factor $1/c$ (for the low part apply the spectral and momentum projections after normalization). The separated-site floor SC33.7 suffices there. A floor for just the fine constant suffices for that character.

## 1. From one mean estimate to (3)

Let $p(\beta)=|\Lambda|^{-1}\log Z(\beta)$. For any real cube weights $a_z$ with $|a_z|\le1/2$,
$$
 \log\mathbb E\exp\sum_z a_z F_z
 \le\sum_z [p(\beta(1-a_z))-p(\beta)-a_z e].
                                                                    \tag{4}
$$
Indeed along any axis the whole array of weights with first coordinate $j$ modifies a **single** step. Reversal leaves each cube unchanged, and tangential faces carry equal halves on the two ends. A crossing face has nonnegative coupling because each of its four incident cubes contributes one quarter. Thus the step is a positive operator, by the exponential Gram expansion, commuting gauge projection of the crossing and identical tangential multipliers. Schatten Hölder for the trace of the product bounds its log by the mean logs with one step repeated throughout the axis, as in [S19](sharpen19.md). Repeat in each axis. Each final partition repeats one and the same cube weight everywhere, and the constants for centering sum exactly as displayed. For the cylinder pass at fixed supports and spatial cutoff by Perron convergence. The mean estimate below uses only patches of side $O(\lambda^{0.52})$ and the DA33 elementary and local moment bounds. More precisely (1) alone uses at most the DA33 period margin $1024\lceil\lambda^{5/8}\rceil_{\rm dyadic}$, which is met throughout the indicated shifts by the factor 4096 above.

Integrating $p'=-e/\beta$ gives the upper bound
$$
 (c_*/2+C/\beta+C\|a\|_\infty)\|a\|_2^2+C\epsilon\|a\|_1.
$$
Specifically the two smooth contributions per cube are $c_*[-\log(1-a)-a]$ and $(d/\beta)a^2/(1-a)$. Take $a=\pm s/\sqrt V$ on $T$ consecutive full slabs, zero elsewhere, with $s=b^{1/3}$. Use $\cosh x\ge 1+x^2/2$ and the exponential upper bound for both signs. The normalized box sum has variance at most $c_*+C(b^{2/3}+\beta^{-1}+V^{-1/2})$. This variance is
$$
 V_T(0),\qquad
 V_T(k)=\int_{-\pi}^\pi P_T(\omega)\widehat C(\omega,k)\frac{d\omega}{2\pi},
 \qquad P_T=T^{-1}\left|\sum_{l=0}^{T-1}e^{il\omega}\right|^2.
$$
By SC33's spatial monotonicity all $V_T(k)\le V_T(0)$. The nonnegative contact term plus $2\int\sum_{l=1}^{T-1}(1-l/T)r^{l-1}\,d\nu_k$ dominates $c\int L_T\,d\nu_k$ by retaining the first half of the sum. For the sharper bound take $h=\max(\eta,T^{-1/3})\le1/10$, treating smaller $T$ by the first bound. On $|\omega|\le h$ subtract $\widehat C(h,k)$, whose lower bound is SC33.6. The lost kernel mass outside is $O(1/(Th))$. The difference is a nonnegative integral by SC33.5, with integrand
$$
 \frac{2(1-r^2)(\cos\omega-\cos h)}
 {((1-r)^2+2r(1-\cos\omega))((1-r)^2+2r(1-\cos h))}.
$$
For $1-r\le\eta$, $|\omega|\le(1-r)/2$ it is at least $c/(1-r)$, and the $P_T$ mass there is $\ge c\min(1,T(1-r))$ by restricting further to $|\omega|\le1/T$. Use just covariance positivity on the omitted region. This proves (3).

**Anisotropic windows.** For each $k$ separately both estimates of (3) hold with $V=T\prod_i m_i$, where $m_i=n$ for $k_i=0$ and $m_i=\lceil1/|k_i|\rceil$ otherwise, in centered angular units. Retain $b=\epsilon\sqrt V\le1$ and the low-frequency restriction for the second estimate. Use the same time weights. In a zero direction use the unit constant spatial vector. In any other direction use the $\ell^2$-normalized triangle $(m_i-|x|)_+$ on that circle, with $2m_i-1\le n$ since $n|k_i|\ge2\pi$. The product weights have unit second norm, first norm $O(\sqrt V)$ and sup norm $O(1/\sqrt V)$, giving the same variance upper bound by (4). In the unitary Fourier convention their spatial squared coefficients form a product probability on $p$. Each factor puts at least $c$ on $|p_i|\le |k_i|$ and has second moment $\le C k_i^2$. Indeed for $m_i>1$ its transform before squaring is proportional to $P_{m_i}$, giving probability $\ge c m_i/n$ per such point by $m_i |k_i|\le2$. The second moment follows by Parseval on one forward difference. For $m_i=1$ use the uniform distribution.

The spatial average dominates $c V_T(k)$ by monotonicity. For the low estimate, on $|\omega|\le h$ use the baseline lower bound $c_*-C[J^C\lambda^{-5/12}+h^2+|p|^2]$ at every $p$ by SC33.6 and positivity. On the indicated smaller spatial box **add** $\widehat C(\omega,k)-\widehat C(h,k)$ to that lower bound, by monotonicity and SC33.6 at $(h,k)$. The average therefore retains a constant times the same inverse kernel. Here $V^{-1/2}\le (\prod m_i)^{-2}+T^{-2/3}$ by weighted arithmetic-geometric means and $m_i\ge c/\eta$ at low $k$. No volume cost remains for coordinates bounded away from zero.

**Changing a finite period's coupling.** For an ordinary torus of $V_0$ cells, $\beta'=\beta e^{-w}$, $0\le w\le1/2$, its full path laws satisfy
$$
 D_{\rm KL}(\mu_\beta\Vert\mu_{\beta'})
 = V_0[p(\beta')-p(\beta)+(\beta'/\beta-1)e(\beta)]
 \le C V_0(w^2+\epsilon w)
$$
by (1). When $\epsilon\sqrt{V_0}\to0$, choose $W=(\epsilon/\sqrt{V_0})^{1/2}$. Uniformly for $0\le w\le W$ total variation tends to zero by Pinsker. For spatial side $n$ in this torus, (2) supplies such a $w$ with stationary cylinder $|\chi(\beta')-c_*|=o(1)$ because $\epsilon/W\to0$. Also $|\beta'-\beta|$ can be made $o(1)$ by reducing $W$ to $\min(W,\beta^{-1}\lambda^{-1/400})$. This transports expectations of uniformly bounded tests between the two **finite** tori. There is no total-variation comparison of the infinite paths, no transport of an unbounded inverse moment and no matching assumption.

## 2. Mixed angular derivatives on one crossing

Work first on the actual finite circle, reading any chosen axis as time. In temporal gauge on one crossing let $X,Y$ be the spatial fields and
$$
 Z_e=\lambda\operatorname{Im}(X_eY_e^{-1}),\quad
 A=h(X)\cdot Z,\quad B=h(Y)\cdot Z,\quad |h(X)|\le M.
$$
Here $|h|$ uses the Euclidean norm on the whole link list and $h$ is any smooth array of imaginary quaternions in left coordinates. Expectations are after setting the temporal links to identity on this step, leaving the full return path integrated. For any fixed finite $p\ge2$ **of the form** $p=2j$ with $j$ odd,
$$
 \|A\|_p+\|B\|_p\le C_p(M+\|A-B\|_p).                           \tag{5}
$$
The density is the product of $K(X,Y)=\exp[\beta\sum_e(\operatorname{Re}(X_eY_e^{-1})-1)]$ with a positive semidefinite kernel. The latter is the ordinary return transfer power sandwiched by spatial half weights, divided by the partition. This follows by gauging the upper endpoint with the crossing links, using invariance of the projected return. Write $X(s)_e=\exp(sh_e(X)/\lambda)X_e$ and likewise $Y(t)$. Integrate $\partial_s^j\partial_t^j K(X(s),Y(t))|_0$ against that same return kernel. The result is nonnegative by the Gram expansion, applying the same derivative to both lists of features, or by taking finite differences on both sides first. After dividing the differentiated kernel by $K$, the product of the first derivatives of its log is $-A^j B^j$. Every log derivative of order $l\ge2$ is bounded by $C_l M^l$ using $\lambda^{2-l}\le1$ and Hölder on the list of links. The rest costs $C_j M^2(M+|A|+|B|)^{2j-2}$. Now $|A^{2j}-A^j B^j|\le C_j|A-B|(|A|+|B|)^{2j-1}$ and $A,B$ have equal absolute moments. Hölder gives (5). No derivative of $h$ enters this calculation. Fixing temporal gauge on a longer open segment containing the step gives the same one-step marginal. The additional ordinary steps without gauge projection commute with the projection and combine with the projected return into the same projected power.

In (6) and all the sorting estimates, use embedded paths and strips in a common lift with every coordinate span strictly below the corresponding half period. For a straight positive line of length $m\le C\lambda^{2/3}$ use $h_e(X)$ equal to a fixed unit color transported back by the prefix of the line up to the tail of $e$, zero off the line. Then $M=\sqrt m$, $\|A-B\|_p\le C_p m^2/\lambda$ by telescoping prefixes using the elementary moments of [H17](heat17.md). More explicitly $\|X_e-Y_e\|_{2p}\le C_p/\lambda$ since this is the crossing plaquette chord. The length-$m$ strip product is the reverse ordered product of $X_eY_e^{-1}$ conjugated by the lower prefixes, by cancellation. Subtract identity and linearize the product, with error bounded by the sum of pairwise products of chord lengths. Real deviations are quadratic as well. Thus (5) gives
$$
 \|1-W(m,1)\|_p\le C_p\sqrt m/\lambda
                                                                    \tag{6}
$$
for all fixed finite orders by increasing the order if necessary. Splitting into strips gives $C_p R^{3/2}/\lambda$ for rectangles of sides $\le CR$ when $R\le C\lambda^{2/3}$. The same bound holds for loops comparing two monotone paths of lengths $O(R)$, even by moving a unit step at a time through the other coordinate blocks of a coordinate-ordered path. For dyadic paths and paths with a bounded number of coordinate blocks we also use $CR/\lambda$ in second norm and $CR^{11/9}/\lambda$ in fourth norm by W10.6 and DA33.R. In these cases sorting segments costs at most the product of the sums of the corresponding powers of their lengths as in [S11](stokes11.md). Bounded extra backward steps are harmless.

## 3. The annulus in one common frame

For a spatial edge array $q=(q_e)$ define a three-vector at one crossing by
$$
 S(q)=\tfrac12\sum_e q_e
  (\operatorname{Ad}_{P_e(X)}+\operatorname{Ad}_{P_e(Y)})Z_e,
$$
where $P_e$ is the coordinate-ordered spatial path from a common root to the tail in the slice. All paths below lie in a box of width $O(R)$. The vector is odd under endpoint interchange and equivariant under simultaneous spatial gauge changes, transforming at the root. When several steps are used, transport these vectors along the temporal root line to the first root, or set the temporal links to identity throughout that open segment. Their squared sums are gauge invariant. For a specified color reading at the outer root take temporal gauge throughout the open segment from that root, as allowed after (5).

For fixed $q$ the lag-$l$ inner product in expectation is $-K_l(q,q)$ with $K_l$ positive semidefinite for $l\ge1$ within the segment. Indeed let $U$ be the projected scalar transfer and $U_c$ the crossing on root-adjoint vectors with spatial halves and corresponding Haar projection as in [W10.6](ward10.md). Both are positive. With the marked one-step operator $D_q$ from scalar to vector one gets
$$
 K_l(q,q)=\operatorname{Tr}(U^{P-l-1}D_q^*U_c^{l-1}D_q)/
             \operatorname{Tr} U^P,
$$
where $P$ is the actual period of the chosen axis. To see the sign, insert $S(q)$ in the unprojected symmetric step. This intertwines the two simultaneous gauge actions by equivariance. Averaging the boundary gauge changes projects to the stated spaces, with the temporal link at the root acting by the adjoint inside the charged interval. In reverse order the scalar product insertion is minus its adjoint by endpoint oddness. The polarized forms are real symmetric by the same trace formula. Equivalently on an open segment gauge away all temporal links and keep the projected scalar return, since the marked steps map scalar invariants into the root-equivariant subspace and back. Write $K_0(q,q)=\mathbb E|S(q)|^2$.

For any $m$ with $2m<P$, testing $2m$ consecutive equal rows and expanding the nonnegative squared sum gives $\sum_{l=1}^{m-1}K_l\le K_0$. Indeed the factor $2(1-l/(2m))$ is at least one there. Cauchy on each $K_l$ therefore gives
$$
 \mathbb E\left|\sum_{t=1}^m S_t(q_t)\right|^2
 \le 3\sum_t K_0(q_t,q_t)                                      \tag{7}
$$
for arbitrary different rows. One must still control the difference term in (5) at $p=2$.

Use the singleton residual $A_R=X-Y$ and outer dyadic frame $G$ of DA33 §§2–3 at radius $R$ (the letters $X,Y,A$ now resume that notation). Take $R$ a power of four, with offset $-\lfloor64R/3\rfloor$ in each coordinate. The algebra before the norm in DA33.4 is
$$
 A_R=\langle q_R,F^G\rangle+\sum_x w_x b_x\cdot F^G_x+E_R,\qquad
 \|E_R\|_p\le C_p R/\lambda^2 .                                \tag{8}
$$
Here $F^G$ is a rooted scaled imaginary face field, $q_R$ supported on the cutoff annulus with $|q_R|\le C R^{-4}$, $w_x,b_x$ exactly the local transport and cube terms of [W11.4](signed11.md) with $|w_x|\le C(1+|x|)^{-3}$. Bounded multiplicities and shifts are implicit. The error uses H17 on the real-part terms. Treat each annular face orientation in its own first-axis temporal gauge, choosing the sign of $Z$ appropriately. Use the same outer root, a straight time trunk and then coordinate-ordered spatial paths. The upper path goes one step higher and returns by the inverse temporal link at the tail. Either transported face is the original one in a different frame. The difference, written in $G$, is a coefficient $b_x$ given by an adjoint difference from identity applied to a unit color (up to sign). Its loop compares those two paths from the same root.

Consequently the annular term equals a sum of at most six color readings of the vectors in (7), plus such rotation errors with weights $CR^{-4}$. The $A-B$ term of (5) for one row also consists of two such errors **in that row**, subtracting the common $G$ reading. At fixed $p$ its crude bound is $C_p R^{-1}\sqrt R/\lambda$ since the two spatial paths compare by strips (6) in temporal gauge. Therefore the sum of the symmetric-in-paths, time-odd readings alone has $p$-norm $\le C_p(R^{-3/2}+\sqrt R/\lambda)$ by (5) and summing over time. We next use (7) for the sharper second norm.

## 4. A tail estimate for the signed sum

We detail the estimate on growing patches. Take $R,u\le C\lambda^{0.52}$. Write $D=\sum_x w_x b_x\cdot F^G_x$ for any of the following groups.

* Local terms in (8) on one dyadic shell $1+|x|\asymp r\le CR$, with $s_x$ its DA33 seam scale, $s_x\le Cr$, $|w_x|\le Cr^{-3}$.
* Annular rotation errors on the whole annulus or in a single time row, with $r=R$, $s_x=R$. Use $|w_x|\le CR^{-4}$ for the whole annulus and $|w_x|\le CR^{-3}$ in the single row. The latter **enlarges** the actual row by $R$.

For $\alpha(u)$ an upper bound for $\|A_u\|_4$ in each inner singleton tree, we claim
$$
 \|D\|_2\lesssim \lambda^{-1}r^{-1/4}
       +\lambda^{-1-1/20}+r^{11/9}\lambda^{-1}\alpha(u).   \tag{9}
$$
We give the estimates to avoid assuming cancellation of random frame coefficients.

Use exactly the separately centered deterministic trees $P^x$ of DA33.9 at scale $u$, all on the same links. Expand each rotated component as inner score plus $A_u$. The latter costs the last term in (9) by two fourth norms, since $\|b_x\|_4\le Cs_x^{11/9}/\lambda$ and $\sum |w_x|s_x^{11/9}\le C r^{11/9}$ by the seam count. With inner scalar potential $h^x$ the score sum is $\delta a$ plus the product-rule correction in DA33.9, where the coefficient vector on the link with tail $y$ is
$$
 a_y=\sum_x w_x h^x_y\operatorname{Ad}_{(P^x_y)^{-1}} c_x,\qquad
 c_x=\operatorname{Ad}_{P^x_x G_x^{-1}} b_x .
$$
For the correction one can use $Cs_x/\lambda^2$ per unit weight instead of $Cs_x^2/\lambda^2$ in DA33.11. Indeed the compared suffixes there have length $O(s_x)$ with geometrically decreasing blocks, so W10.6 segment sorting costs $Cs_x/\lambda$ in second norm. For an annular path change, the same assertion follows directly. Differentiate a term $\xi\cdot\operatorname{Ad}_{L_x(P^x_x)^{-1}}e_\alpha$ with the inner generator in color $e_\alpha$, where $L_x$ is either path to $x$. The differentiated inner path commutes with $e_\alpha$. Each remaining insertion is a commutator of the transported colors at the insertion and at $x$, times the signed potential at the positive tail. Their difference costs $CR/\lambda$ by sorting the outer path suffix and the inner path between that tail and $x$. The latter lies in a common cell of side $O(R)$ by the inner offset, also if $u<R$. For the last reversed temporal link one uses the prefix through the reversed edge to its positive tail. The absolute potential sum along the path is bounded as in DA33.11. Thus the entire correction costs $\lesssim r/\lambda^2$.

**Kernel estimates.** Put $K(z)=(1+|z|)^{-3}$, $G_2(z)=(1+|z|)^{-2}$, $f_x=|w_x|s_x$. We use
$$
 \|K*f\|_{\ell^2}\lesssim 1,\quad
 \|f\|_{\ell^2}\le C r^{-1/2},\quad
 \|K*(|w|s^{11/9})\|_{\ell^2}\lesssim r^{2/9}.               \tag{10}
$$
Indeed $K*K\le C G_2$ by splitting into the two half-distance balls and the dyadic outer shells on the cover. On any ball of radius $1\le l\le Cr$ the enlarged-seam count $C(l^4/d+l^3)$ at scale $d\le Cr$ gives $\sum f\lesssim r^{-3}(l^4+rl^3)$, also valid for annular weights. In the enlarged row the ball holds $O(l^3)$ points of weight $f_x\le CR^{-2}$, giving this same bound. Hence $\sum f\lesssim r$, $\sup_z(G_2*f)_z\lesssim 1/r$, proving the first assertion. The second uses $\sum s_x^2\le Cr^5$ on a local shell or direct counting on the annulus. The third follows from the first. All convolution bounds include truncations at the actual supports, with common lifts possible by the margins. In particular
$$
 (\mathbb E\|a\|^2)^{1/2}\lesssim\lambda^{-1},\quad
 \left(\sum_y\|a_y\|_4^2\right)^{1/2}\lesssim r^{2/9}/\lambda.
$$

**The derivative term.** Derivatives on the inner rotations cost $C\sqrt u|b_x|$ in Hilbert–Schmidt norm per unit coefficient. Those on outer common prefixes cost at most $C\sqrt R$ times the sum of the local word deviations as in DA33.6, because the prefix conjugates the words. The sum has second norm $\le Cs_x/\lambda$. This includes the derivative on $G_x^{-1}$. For annular changes the full outer paths can be counted as local with $s_x=R$. These rotation contributions to $(\mathbb E\|\nabla a\|_{\rm HS}^2)^{1/2}$ are $\lesssim\sqrt{R+u}/\lambda$ by (10). All remaining derivatives have norm $\le C\sqrt{s_x}$ and are supported within $Cs_x$ of $x$. Squaring their sum and contracting the potential index costs at most
$$
 C\sum_{x,z:\ s_z\le s_x,\ |z-x|\le Cs_x}
 |w_xw_z|\sqrt{s_xs_z}\,G_2(x-z)\lesssim r^{-1/2}.             \tag{11}
$$
For a local shell the inner sum of $\sqrt{s_z} G_2$ without weights is $O(s_x^2)$ by summing dyadic radii $l\le Cs_x$ with ball bound $C(l^4+l^3\sqrt{s_x})$ from the same count restricted to $s_z\le s_x$. Thus (11) costs $Cr^{-6}\sum s_x^{5/2}\le Cr^{-1/2}$. On the annulus, including the enlarged row, use $|w_x|\sqrt{s_x}=f_x/\sqrt{r}$ and (10) for $\lesssim1/r$. This proves the required bound on the derivative term after division by $\lambda$.

**The action Hessian.** Use the exact DA33.2 identity before taking absolute values. For fixed link coefficients let $d_U a$ on a face be the oriented sum of its four left generators transported by the successive prefixes to the face base, including the reversed edge in a negative occurrence. Differentiating its real action twice, with the coefficients frozen, gives
$$
 \sum_{i,j}a_i a_j X_iX_jH
 \le \|d_U a\|^2+C\sum_p |1-U_p|\sum_{e\in\partial p}|a_e|^2 .
$$
Indeed the product of four inserted exponentials times the old holonomy gives exactly the square at final holonomy one, and changing just that last factor costs the displayed error. Its expectation is $\lesssim\lambda^{-3}r^{4/9}$ by (10) and H17. In $d_U a$ rotate each row separately to its inner face frame. The constant transport part has $(\mathbb E\|\cdot\|^2)^{1/2}\lesssim r^{-1/2}/\lambda$ by $|dh^x_y|\le C(1+|y-x|)^{-4}$ from [W10](ward10.md), the logarithmic truncated first norm and (10). The error from transporting along at most four inner framed links costs
$$
 \lesssim \lambda^{-2}u^{11/9} r^{2/9}
$$
by two fourth norms and the last bound in (10), since each such link deviation has fourth norm $\le C u^{11/9}/\lambda$. These estimates use triangle inequalities after undoing each individual rotation. The Lie bracket term of DA33.2 costs at most $C\lambda^{-2}\mathbb E(\|a\|^2+\|\nabla a\|_{\rm HS}^2)$. Combining these bounds gives (9), since $(11+2)\cdot0.52/9<1-1/20$.

## 5. Improving the inner fourth norm and taking a local limit

At any radius $v\le C\lambda^{0.52}$ the sum of all local and annular rotation errors $D_v$ in (8) has
$$
 \|D_v\|_{100}\lesssim v^{3/2}/\lambda,\qquad
 \|D_v\|_4\lesssim v^{11/9}/\lambda.
$$
The first bound follows from (6), Hölder with the elementary field and summing the seam weights. For the second, interpolate the fourth moment of a bounded rotation coefficient with its pointwise bound to order $4/(1-1/J)$ and use the elementary field at order $4J$. For $u\asymp\lambda^{0.36}$ the time-odd estimate of §3 and (8) therefore give $\alpha(u)\lesssim\lambda^{-0.54}$. Apply (9) at $v\asymp\lambda^{0.44}$ with these inner rows, obtaining $\|D_v\|_2\lesssim\lambda^{-1}$ since $0.44\cdot11/9<0.54$. Interpolating with the order-100 bound gives $\|D_v\|_4\lesssim\lambda^{-0.66}$, since the weight on the second norm is $24/49$ and the high norm costs $\lambda^{-0.34}$. The time-odd part costs $\lesssim\lambda^{-0.66}$ as well. Thus $\alpha(v)\lesssim\lambda^{-0.66}$.

Take $R\asymp\lambda^{0.52}$, using powers of four at all three radii. Apply (9) with inner scale $v$. For the actual one-row difference of (5) the bound is $\lesssim R^{-1}(\lambda^{-1} R^{-1/4}+\lambda^{-1-1/20}+R^{11/9}\lambda^{-1-0.66})$, undoing the row enlargement. Equation (7) costs the square root of the number $O(R)$ of rows on this second norm. For the $M$ part of (5) the aggregated cost is $O(R^{-2})$.
For dyadic $L\asymp\lambda^{1/25}$ let $A^{[L]}$ consist of just the local $w_x b_x\cdot F_x^G$ of (8) with $1+|x|<L$. Hence
$$
 \|\lambda A_R\|_2\lesssim1,\qquad
 \|\lambda(A_R-A^{[L]})\|_2\lesssim
 L^{-1/4}+\lambda^{-1/20}+R^{11/9}\lambda^{-0.66}+\lambda R^{-2}
 \lesssim\lambda^{-1/100}.                                      \tag{12}
$$
Here (9) is summed over dyadic local shells and applied to the full annular changes. In particular $0.66-0.52\cdot11/9>1/100$. No positive power of a spatial period enters.

**Extracting the coefficient.** For one plaquette use [QW21.1](matching21.md) in the outer tree,
$$
 \lambda^2(\mathbb E B_p-3/4)=
 \tfrac12\sum_{\xi}\mathbb E[(\lambda A_R)^2+
                 \lambda^2(D_0-a_R)]+\tfrac12\mathbb E B_p^2,\qquad
 D_0=\mathcal L(2X-Y)-(1/2-a_R),\quad a_R\le CR^{-4}.
$$
The sum uses three basis colors and $B_p=\beta(1-\operatorname{Re}U_p)$. Here $a_R=\|P\delta_p-dh\|_2^2$ as in QW21.1 and $\lambda^2 a_R$ is negligible at the rate of (12). In $D_0$ subtract the identity value in each local insertion as in QW21.9–10, so the sum of the deterministic values is exactly $1/2-a_R$. The discarded shell $r\ge L$ of $\lambda^2 D_0$ costs $Cr^{-6}\sum s_x^2\le C/r$ in first norm. These are dyadic costs. Replace $B_p^2$ by $|F_p^G|^4/4$ with first-norm error $O(\lambda^{-2})$ by H17.

Define $d_{p,L}$ by the displayed formula with these local truncations, omitting $a_R$ and using the leading Taylor terms under the centered three-color Gaussian law of covariance $P=dd^*\Delta^{-1}$ on each color (here the $d$ in the projection denotes coboundary). Specifically, replace $\lambda b_x$ by its first differential at identity on the linearized words, and $\lambda^2 D_0$ by the quadratic terms of its insertion discrepancies. Use the signed swap lists of [N17.3](norm17.md) for every linearized framed link, keeping the plaquette fields themselves for rooted faces. For real deviations use $\operatorname{Re}V-1=-|V-1|^2/2$. These prescriptions also fix the sign of the Hessian term. Use a fixed coordinate order for all sorts. On this inner set the potentials are uncut and the dyadic suffixes stabilize, since $\lfloor64R/3\rfloor$ has fixed residue modulo any dyadic side $a\le64R$ when $R$ ranges over powers of four. All suffixes lie in one common aligned cell of side $CL$ with a fixed dyadic factor by the seam-avoiding offset. Thus $d_{p,L}$ does not read the torus or $\beta$.

For the comparison error, in any fixed finite norm each scaled link deviation costs $O(L^2)$ and its difference from the linearized swap list costs $O(L^4/\lambda)$, by the unit-swap proof of N17.3 using H17 at the needed orders. The real component has the same error. Taylor remainders for the bounded local words therefore cost $O(L^4/\lambda)$ per unit weight for $\lambda b_x$, and $O(L^6/\lambda)$ for the quadratic insertions since their linear terms vanish on imaginary deviations. This follows by expanding the fixed products, using the unit quaternion identity for single real deviations before replacing the two factors by linear terms. The weights in $A^{[L]}$ have first norm $O(L)$ and those in $D_0$ bounded first norm. Squaring and taking expectations costs at most $C L^8/\lambda$ in all. The resulting polynomials have degree at most four and absolute coefficient sum $O(L^6)$ by the list lengths. Their moments per monomial differ from the stated Gaussian ones by $\lesssim\lambda^{-1/2}$ by N17.5–6 as in [M19](match19.md), since the cell fits within a patch of radius comparable to $\sqrt\lambda$ and $L/\lambda\le C\lambda^{-1/2}$. One can choose that tree to have the identical suffixes. Changing a common prefix effects one simultaneous color rotation, which cancels in the color sum. Equivalently integrate a common conjugation first. No product of independent local limits was used.

Thus
$$
 |\lambda^2(\mathbb E B_p-3/4)-d_{p,L}|
 \lesssim\lambda^{-1/100}+L^8/\lambda+L^6/\sqrt\lambda.
$$
Use $L$ and $2L$ at the same $\lambda=L^{25}$ in any admissible box. This makes the dyadic differences summable with tail $O(L^{-1/4}\log^C(2L))$. Summing the limits for the six orientations gives $d$ in (1), absorbing logarithms in the stated slack. We did not assume interchange of perturbation theory and a growing-volume limit.

## 6. A narrow analytic spike and scope

Here is a control for the inference from (1), (4), positivity and the low-frequency comparison to an **uncapped** pointwise bound. For each large even $n$ put $\lambda_0=n$, $\beta_0=n^2$, $b_0=\lambda_0^{-2-1/200}$, $r=1-n^{-4}$. At each site use independent bounded energies $x\in[0,1]$ with reference density proportional to $x^{c_*-1}$ and weight $e^{-\beta x}$. Add a single common time chain of signs with symmetric two-state transition $P$ having eigenvalues $1,r$. Give it transfer
$$
 P(\sigma,\sigma')\exp[-(\beta/\beta_0-1)n^3 b_0(1+(\sigma+\sigma')/2)].
$$
This is a positive diagonal sandwich of $P$, analytic with simple Perron root on the positive real axis. The factor at $\beta=0$ is included in the fixed reference. At every spatial site take the mark to be $\beta$ times the arithmetic mean of the two endpoint energies $x+b_0(1+\sigma)/\beta_0$, then center. This is a comparison family indexed by $n$, outside Wilson theory.

For $\beta\asymp\beta_0$ its $e=c_*+O(b_0)$ by the gamma integral with exponentially small tail and bounded sign term. It satisfies (4) by convexity on the independent site energies, time trace Hölder on the sign transfer, and convexity of the homogeneous sign pressure on the spatially averaged tilt in each step. The independent part has covariance transform $(c_*+O(e^{-\beta/2}))\cos^2(\omega/2)$, and the sign part is nonnegative, time-monotone in $\cos\omega$ and confined to spatial zero momentum. Thus the low-frequency lower comparison holds and the true cut floor is at least $c_*/4-o(1)$. Yet at $\beta=\beta_0$ the fine constant has a spectral atom at $r$ of mass $n^3 b_0^2(1+r)^2/4$. It contributes $O(n^{-1/100})$ to the capped moment at $T=n$, and order $n^{3-1/100}$ to the full inverse. The sign contribution to $\chi$ is $n^3 b_0^2(1+r)/(1-r)$. These formulas use both half weights. A narrow spike is compatible with all these pressure and scalar comparisons. The control does not obey the whole Wilson angular calculus.

The remaining issue is to bound the true Wilson inverse contribution past $T$, especially for periods beyond the polynomial range, or to prove a matched statement which does not require it. Neither a pointwise uncapped estimate, a matched continuum construction, vacuum uniqueness nor a physical gap follows. The finite [diagnostic](scalar34.py) checks mixed derivatives, the signs in (7), exponents and the endpoint control. Run `python3 -E scalar34.py` here. Same-family exploration by OpenAI GPT-6.3 Astra at max. No independent or formal verification.

Targeted search on 16 December included branch SC33, DA33, W10, W11, M12, QW21, N17, M19, P33, S19 and the earlier scalar arguments. Default-branch searches for Wilson scalar susceptibility and weak-coupling plaquette expansion returned no matches. Open PR searches on susceptibility and Yang–Mills, and on Wilson weak coupling, found no corresponding argument. Literature searches on plaquette susceptibility, Fisher zeros, uniform weak-coupling estimates and perturbative coefficients included B. Allés, M. Campostrini, A. Feo and H. Panagopoulos, [The Three-Loop Lattice Free Energy](https://arxiv.org/pdf/hep-lat/9306001), and B. Allés, A. Feo and H. Panagopoulos, [Asymptotic scaling corrections in QCD with Wilson fermions from the 3-loop average plaquette](https://arxiv.org/pdf/hep-lat/9801003), opening sections. These are perturbative comparisons. No coefficient, remainder estimate or claim of novelty is imported.

A separate GPT-6.3 Astra max reader examined §§2–5, including the charged segment, the row enlargement, (10)–(11), the prefix change and the exponents. That reading prompted the embedded-path qualification before (6). Each orientation uses its own common temporal gauge on an open segment. The norm of a fixed color reading there is bounded by the norm of the vector. No independence between these gauges is used. The integrating lead read the argument and reran the finite checks. The earlier Wilson inputs and all uniformity claims remain subject to independent review.
