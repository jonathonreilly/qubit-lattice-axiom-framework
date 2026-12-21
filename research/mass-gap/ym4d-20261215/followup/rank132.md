# RK132. A gain from the actual Wilson boundary vector

21 December 2026. Working proof, same-lineage checks only. Use the pure isotropic four-dimensional SU(2) Wilson action, probability Haar and notation of [CT132i §§1–2](corner132i.md) and [PW132i §§1–2](power132i.md). I obtain, for absolute $C$, every finite $\beta>0$, both spectator periods at least four with product $B$, and all integers $n\ge4$,
$$
 A(n)\le C(\beta+B^{-1})n^{-1/10},\qquad
 a_\beta(n)\le C\beta n^{-1/10}.                                    \tag{1}
$$
The second statement sends the spectators to infinity after the long direction. This improves the exponent $1/11$ in PW132i. The gain comes from two incompatible ways the closing strip could consume its full two-copy allowance.

## 1. The gain to prove

Take $n=L+r$, $L\ge r\ge8$, $r$ even. Abbreviate $P_y=P(L,y)$. We strengthen PW132i (6) to
$$
 L A(n)\le P_r/4+P_{r/2}/2-[P_r-LA(2r)]_+/24+C(\beta+B^{-1}).         \tag{2}
$$
Use exactly the three-piece cut in PW132i §2. Integrate away the spectator slots at the three cut endpoints on each end of the cylinder. This costs at most $C\beta B$ in log on the original positive integral. Call the two equal remaining real tests $w(b,i_1,i_2)$ and $w(d,j_1,j_2)$, of norm at most one. Index 1 denotes the strip half adjacent to $a$ and 2 the half adjacent to $c$ (interchange half names if necessary). Use $H$ for the joined strip and $K$ for the square.

The remaining contraction is a positive semidefinite quadratic form in $w$. The deleted plaquettes touch only the outer rows and first or last step. Reflection in $u$ identifies these modified end maps, giving the form $D^*T_n^{L-2}D$ for a map from the remaining end slots to the first full row. In particular a split into $m$ vectors costs at most $m$ times the sum of their self contractions. After this first deletion no further pointwise comparison on signed tests will be needed without first taking absolute values. We may approximate $w$ by finite-dimensional real orthogonal projections on its three factors since the form is bounded at fixed sizes. All bounds below are uniform in these dimensions.

Relative to the baseline log
$$
 B f L n+B(P_r/4+P_{r/2}/2),
 \qquad X=B[P_r-LA(2r)]_+/4,
$$
we count losses up to $C\beta B+O(1)$. Every component below has norm at most one.

## 2. A small rank can use a periodic comparison

If the Schmidt rank between $b$ and $(i_1,i_2)$ is at most $R\ge1$, expand at each end. The coefficient sum at each end is at most $\sqrt R$. For each pair the square contracted on $b,d$ with unit tests has Schatten four-norm at most $\exp(BfL^2+C\beta B)$ by PW132i (4). Signed tests are permitted by its Gram proof, or by absolute domination in the fourth trace.

Contract $H$ against the two unit short-end tests, allowing arbitrary dependence between halves within one end. The resulting matrix from $c$ to $a$ has trace norm at most $\|K_{L,r/2}\|_2^2$ by the triangle inequality followed by Cauchy on all short labels in PW132i (5). Its squared Hilbert–Schmidt norm is at most
$$
 e^{C\beta B}\min\{\|K_{L,r}\|_2^2,\ \exp(LF_{2r})\}.                   \tag{3}
$$
The first estimate uses the other line of (5). For the second, take absolute values of both short tests in the original nonnegative kernel before squaring. Identify $a,c$ between copies and reflect the second copy in $t$. This forms a cylinder of circumference $2r$. At each $u$ end the two short lists are now **separately integrated**, unlike the identified end in PW132i (2). The test there is a product of the absolute short test and its reflected copy on the other arc. Fill the missing spectator slots with constant one. The end norm is one, and restoring the missing corner and midpoint weights, with the usual end half weights, costs $C\beta B$ in log by bounded incidence. Thus the cylinder is bounded by $\|T_{2r}\|^L$. Interpolating the trace and Hilbert–Schmidt norms halfway to Schatten $4/3$ and applying Hölder to the square gives relative log at most
$$
                         \log R-X.                                   \tag{4}
$$

## 3. Mixed legs save through the square

Retain $i_1$ on the right and $j_2$ on the left. Use arbitrary real orthonormal bases on $i_2$ and $j_1$ for the supported subspaces. At indices $\alpha,\gamma$ on these discarded legs write $W=W_\alpha(b,i_1)$ and $V=V_\gamma(d,j_2)$ for the slices. Then
$$
 \left\|\int K(a,b,c,d)W(b,i)V(d,j)\,db\,dd\right\|_{S_4((c,j)\to(a,i))}
 \le e^{BfL^2+C\beta B}\|W\|_{S_4}\|V\|_{S_4}.                       \tag{5}
$$
Here on the right the two slices are themselves matrices. To verify, the adjacent kernel
$$
 M_W(a,i;d,j)=\int K(a,b,c,d)W(b,i)W(c,j)\,db\,dc
$$
is positive by the diagonal Gram form $Q$ of CT132i. In $\operatorname{Tr}(M_W M_W^*)^2$, glue the four quadrants as in CT132i (3). Each internal half-axis now also matches an auxiliary index. Across the left seam of the northeast quadrant this pairs its top $W(c,j)$ with the northwest top factor. The bottom seam pairs its right $W(b,i)$ with the southeast right factor. The other two seams give the remaining two pairs. Hence each outer side carries $WW^*$ on the two half-sides, one half reversed, of ordinary $L^2$ norm $\|W\|_{S_4}^2$. Symmetry gives reversal invariance. Take the absolute value of this **paired** outer kernel before tiling. The same stack proof as CT132i (3) gives
$\|M_W\|_{S_4}\le e^{BfL^2+C\beta B}\|W\|_{S_4}^2$.

For a singular pair $p(a,i),q(c,j)$ on the left of (5), apply $Q$-Cauchy to $\int p(a,i)W(b,i)\,di$ and $\int V(d,j)q(c,j)\,dj$. The singular value squared is bounded by the two diagonal entries multiplied, for $M_W$ on $p$ and $M_{JV}$ on $Jq$ after the half-turn. $J$ reverses only the long argument. Square and sum using Cauchy and the fourth-moment Jensen estimate of PW132i (4). This proves (5).

Use the same projected indices on the strip with row $(a,i_1)$ and column $(c,j_2)$. The sum over $\alpha,\gamma$ of squared Hilbert–Schmidt norms is bounded by Parseval as in PW132i (5). For squared trace norms the bound in that same display still holds. Indeed the first half matrix has row $(a,i_1)$ and middle argument $x$, projected on $j_1$ alone. The second has middle $x$ and column $(c,j_2)$, projected on $i_2$ alone. Multiply their Hilbert–Schmidt bounds and sum squares separately by Bessel. Thus Hölder and Cauchy as before give a factor against the baseline of
$$
 \left(\sum_\alpha\|W_\alpha\|_{S_4}^2
             \sum_\gamma\|V_\gamma\|_{S_4}^2\right)^{1/2}.            \tag{6}
$$

Write $\rho_z$ for the unnormalized reduced Gram operator on leg $z$ of the current component. For a Haar orthogonal basis on the discarded leg of dimension $h$, the spherical fourth moment gives
$$
 E\sum_\alpha\|W_\alpha\|_{S_4}^4
 =\frac{\operatorname{Tr}\rho_b^2+\operatorname{Tr}\rho_{i_1}^2+
       \sum_{s,t}\operatorname{Tr}[(W_s^*W_t)^2]}{h+2}.
$$
Indeed each row has fourth moment the three delta pairings divided by $h(h+2)$, by rotation invariance and unit norm. Expanding the fourth trace in the original slices gives the displayed pairings. The absolute crossing is at most $\sum_{s,t}\|W_s^*W_t\|_2^2=\operatorname{Tr}\rho_b^2$. By Cauchy and trace at most one, some basis gives
$\sum_\alpha\|W_\alpha\|_{S_4}^2\le\sqrt{3\max(\|\rho_b\|,\|\rho_{i_1}\|)}$
with operator norms. Choose the left basis separately, retaining leg 2.

## 4. Splitting and induction

First project onto eigenvalues of $\rho_b$ larger than $R^{-1}$, a rank at most $R$ component. In the remainder $\|\rho_b\|\le R^{-1}$. Split leg 1 by the windows $(R^{-(k+1)/5},R^{-k/5}]$ for $0\le k<5$ and $[0,R^{-1}]$ for $k=5$. In each piece split leg 2 by the same rule on its current reduced operator, with index $l$. Projections on other legs only decrease earlier reduced operators in quadratic form order. If $k+l\le3$ the product of the two supported dimensions is at most $R^{(k+l+2)/5}\le R$, giving (4). Otherwise (6) is at most $\sqrt3 R^{-(k+l)/20}\le\sqrt3 R^{-1/5}$. There are at most 37 pieces. Take $\log R=5X/6$ to gain $X/6$ up to the admitted error. This proves (2).

In (2) replace the positive part by its argument. Apply PW132i (3) to the two remaining $P$ terms with coefficients $5/24,1/2$. Induct as in PW132i §3 with $s=1/10$ and $r$ the largest even integer at most $4n/37$. For an inductive majorant $D(\beta+B^{-1})n^{-s}$ the coefficient including $LA(2r)/24$ after dividing by $L$ tends to
$$
 \frac{(37/4)^s}{4}\left[2+2^{-s}+
 \frac{1+s}{(33/4)(1-s)}(1+(5/6)2^{-s})\right]<\frac{898424987}{900000000}<1.
$$
The $O((\beta+B^{-1})/L)$ is absorbed for large $n$ and $D\ge1$, and CT132i (2) covers the finite start by increasing $D$. This proves (1).

Run [rank132.py](rank132.py) with Python 3 for rational coefficient bounds, rank windows, and a four-dimensional cubature including crossings of either sign and failure without rotation. These checks do not certify the gluing. At unit coupling $A(j)=j^{-3}, P=P_0$ still passes (2) and PW132i (2)–(3) as scalar data for any sufficiently large constant $P_0$ with sufficiently large absolute initial bound, as does exponential decay. This allows the positive floor of [CF132i (1)](floor132i.md). The gain removes one sixth of the excess of the full-strip two-copy cost over the periodic bound. The remaining short-scale costs still preclude using this argument for the decisive exponential. Seek cancellation before discarding the signed boundary contractions, and keep the [single-period test](single132.md) as the criterion.
