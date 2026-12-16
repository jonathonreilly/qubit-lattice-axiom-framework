# UT34H. Larger boxes for coherent cube actions

16 December 2026 UTC. Same-family exploratory extension of [UT34+](tensor34-plus.md), conditional on [P34H](period34-high.md) and its unseeded Wilson inputs. Use its elementary moments, Green and signed Ward identities, the frozen action Hessian calculation in [AN34 §4](scalar34.md), and the local signed swaps of [N17.3](norm17.md). Sections 1–5 below need no assumption on the mean action or pressure expansion. We use the one ordinary normalized law on even periods at least $4096\lambda^{5/8}$ and take the time limit at fixed spatial cutoff. Put $J=\log(2\lambda)$, with $\lesssim$ allowing fixed powers of $J$. Powers used as spatial radii are rounded down dyadically.

Take the elementary cube action and the exact $G_s,\Gamma_s,K_s$ of UT34+. Fix $0<\delta<1/4$. For
$$
 n\le\lambda^{7/5-\delta},\qquad h\le c_\delta J,\qquad
 V=\begin{cases}\lfloor\sqrt\lambda\rfloor_{\rm dyadic}&n\le\lambda^{4/5},\\
 \lfloor\lambda^{3/4}\rfloor_{\rm dyadic}& n>\lambda^{4/5},
 \end{cases}
$$
use all unordered $h$-sets at pairwise cyclic spatial sup distance at least $10^4 V$, $h\ge1$. Then for some $a_\delta>0$,
$$
       \sup_{s\in\mathbb Z_{\ge0}}\|G_s-K_s\|\le\lambda^{-a_\delta}. \tag{1}
$$
The fraction of excluded labels is $O(h^2(V/n)^3)=o(1)$. UT34+ §3 applies with the new separation. The normalized comparisons retain the isolated fine constant in degree one. Here and below take $c_\delta$ sufficiently small. We specify separately a shorter argument reaching $n\le\lambda^{1-\delta}$.

## 1. Direct consequence of P34H

For the singleton Ward row $A_i=X_i-Y_i$ of P34H, (H1) and (H3) give
$$
 \|A_i\|_p\lesssim v^{-3/2},\qquad
 \lambda^{1/3}\lesssim v\le\sqrt\lambda,                          \tag{2}
$$
using dyadic floors as endpoints. Indeed the rectangle cost through $C v$ is $\lesssim\sqrt v$ and $\sqrt v/\lambda\le v^{-3/2}$. Use (H4) below this range. Orders up to $J/32$ suffice in (2) by taking the next even order and spending the factor 16 inside (H3). This statement allows all offsets with its prescribed margins.

Use the good offset of DA33.3 centered at $i$ for the quadratic identity QW21.1. For the local common sides $s_x$ on a dyadic shell $r\asymp1+|x-i|$, one has $s_x\le C r$ and $\sum s_x^b\lesssim r^{3+b}$ for $b\ge1$. The identity discrepancy $D_{ii}$ consists of a marked term and a weighted sum of quadratic local deviations with weights $\le C(1+|x-i|)^{-6}$ by QW21.9–10. The scaled local link chord is $\lesssim s_x$ in the needed orders, even for $s_x\le C\lambda^{3/4}$. Up to $\sqrt\lambda$ use (H1), and above it subdivide each rectangle into $O((s_x/\sqrt\lambda)^2)$ pieces, at scaled cost $\lesssim s_x^2\lambda^{-3/4}\lesssim s_x$. Sorting the dyadic paths uses only logarithmically many segment pairs. Thus $\|D_{ii}\|_p\lesssim\lambda^{-2}$ since $\sum_r r^{-6}r^5=O(1)$ on dyadic shells.

Consequently at radius $v\le\sqrt\lambda$ the centered action has a local representative in the sense of [UT34 §1](tensor34.md), of norm $\lesssim v^{-3}$ at all orders up to a sufficiently small fixed multiple of $J$. Use QW21.1, (2), and the conversion $B_i=|F_i|^2/2+B_i^2/(2\beta)$, with $F_i$ the scaled imaginary face. UT34+ §2 now applies through $V=\lfloor\sqrt\lambda\rfloor_{\rm dyadic}$, using the old close-pair estimate through $1024R$, $R=\lfloor\lambda^{1/3}\rfloor_{\rm dyadic}$, and two disjoint representatives at radius $\lfloor d/1024\rfloor_{\rm dyadic}$ from there to $1024V$. Here $d=\max(s+1,|x-y|_\infty)$. The new unmatched cost is $n^3 V^{-6}$. The positive permanent difference in UT34.4 therefore gives (1) with this choice of $V$ on all $n\le\lambda^{1-\delta}$. The remaining sections justify the larger ceiling in (1).

## 2. A high-moment estimate on one shell

Assume $n>\lambda^{4/5}$. Use a good outer frame at $i$, radius
$\lfloor\sqrt\lambda\rfloor_{\rm dyadic}\le v\le V$. For an inner radius $u\le v$ let $\alpha(u)$ bound $\|A^x_\alpha\|_{4p}$ on a good singleton tree at $x$ of side $64u$, uniformly over positions and colors. We only use $u\ge\lfloor\sqrt\lambda\rfloor_{\rm dyadic}$. Write $K(y)=(1+|y|)^{-3}$. In the decomposition (H2) of P34H, consider
$$
                 D=\sum_x w_x b_x\cdot F_x^G
$$
of one of the following types. Here $G$ is the outer frame.

* A shell $r\asymp1+|x-i|$, $|w_x|\le C r^{-3}$, with the local coefficients in (H2).
* A change of frame in the annular sum, $r=v$, $|w_x|\le C v^{-4}$, or a **single time row multiplied by $v$**, $r=v$, $|w_x|\le C v^{-3}$ on a three-dimensional row. For each orientation choose the first axis as time. The paths to $x$ start at the common outer root, follow the time trunk and then coordinate-ordered spatial steps on the lower slice. Also allow the path going one step higher before the spatial steps and returning along the reversed temporal edge at $x$. For each path subtract the reading in the outer frame. Thus $b_x$ is a difference of the adjoint rotation and identity applied to a unit color as in AN34 §3.

We claim, for even $p\ge4$ at the orders used below,
$$
 \boxed{\displaystyle
  \|D\|_p\lesssim
  r^{-1/2}\lambda^{-1}+\lambda^{-9/8}+r\alpha(u)/\lambda .}       \tag{3}
$$
All estimates are uniform for the one-row version **after** multiplying by $v$.

Take $s_x=v$ on the annular sets, otherwise the local common side. The path estimate of §1 gives $\|b_x\|_{4p}\lesssim s_x/\lambda$. Put $f_x=|w_x|s_x$. Then
$$
 \|f\|_1\lesssim r,\quad \|f\|_2\lesssim r^{-1/2},\quad
 (K*f)(y)\lesssim (r+|y-i|)^{-2}.                              \tag{4}
$$
Indeed the first two estimates follow on shells from the good offset sums above. On a ball of radius $1\le l\le C r$ the seam count gives $\sum f\lesssim r^{-3}(l^4+rl^3)$, also valid for the annular weights, including a single row. Summing $K$ on dyadic balls gives $\lesssim r^{-2}$ near the shell, and outside use the first norm. Use common lifts of the supports. For a monotone path the sum of the last bound is $\lesssim r^{-1}$ by counting $O(l)$ occurrences in any radius-$l$ ball. The same holds with a bounded extra backward step.

Rotate into the inner trees as in P34H §2. With its $c_{x,\alpha}=b_x\cdot\eta_x$, $d^x_{\alpha,y}$, $Y^x_\alpha$, $\mathcal L^x_\alpha$ and
$$
 W_*=\sum_{x,\alpha} w_x c_{x,\alpha}Y^x_\alpha,\quad
 a_y=\sum_{x,\alpha} w_x c_{x,\alpha}d^x_{\alpha,y},\quad
 \mathcal L_a=D_a/\lambda ,
$$
we have $\|D-W_*\|_p\lesssim r\alpha(u)/\lambda$, $\|Y^x_\alpha\|_{4p}\lesssim1$ for the bounded $\alpha(u)$ used here, and
$\|a_y\|_{4p}\lesssim\lambda^{-1}(r+|y-i|)^{-2}$ by (4). Thus its path sum costs $\lesssim1/(r\lambda)$, and the square sum of these norms is $\lesssim\lambda^{-2}$ on the finite support. Apply the exact product rule (H6),
$$
 \|W_*\|_p^2\le
 \|W_*\|_p\left\|\sum w_x\mathcal L^x_\alpha c_{x,\alpha}\right\|_p
 +(p-1)\|\mathcal L_a W_*\|_{p/2}.
$$

**The first coefficient.** It costs $\lesssim r/\lambda^2$. For local terms the derivative bound before summation is $\lesssim s_x/\lambda^2$. Common outer prefixes contribute a commutator with the deviation of a local word. The suffix insertions have tails $z$ within $C s_x$ of $x$ in the same outer cell of side $O(s_x)$. Where the generator is nonzero the inner path from $x$ to $z$ via the shared ancestor also has length $O(s_x)$, by the good inner offset at $x$, including the case $u\le C s_x$. Therefore the rotated colors differ by $\|\eta_z-\eta_x\|_{2p}\lesssim s_x/\lambda$ by sorting. At identity all remaining insertions parallel to $\eta_x$ pair to zero by the perpendicularity in (H2). Differentiating the color itself costs $O(1)$ before division by $\lambda$, multiplied by the coefficient deviation. This uses the bounded sum of $K$ on every path. For an annular change use $s_x=v$ throughout and compare the whole paths as in AN34 §4. More explicitly $c_{x,\alpha}$ is a difference of two terms $\xi\cdot\operatorname{Ad}_{L_x(P_x^x)^{-1}} e_\alpha$ for the two paths $L_x$ and inner tree path $P_x^x$. Differentiated inner path insertions commute with $e_\alpha$. Along $L_x$ the generator at a varied tail differs after transport from the endpoint color by $\lesssim v/\lambda$ in norm by sorting the paths. This holds on the reversed last step by transporting through the reversed edge to its positive tail. The commutator thus has the same cost. Division by $\lambda$ and (4) prove the bound.

**Derivatives of $c$ inside $\mathcal L_a W_*$.** Differentiating the rotations in $\eta_x$ and common prefixes costs $\lesssim\lambda^{-3}$ after summation, by the $a$ path sum, a local deviation $s_x/\lambda$, the factor $1/\lambda$ and $\sum f\lesssim r$. Every remaining path has length $O(s_x)$, with $s_x=v$ allowed on the annular sets. The uniform bound $\lesssim1/(\lambda r^2)$ for each $a_y$ now gives total cost $\lesssim1/(r\lambda^2)$, including $Y^x_\alpha$ by Hölder. Taking one shell at a time is essential to this uniform bound.

**Derivatives of the inner generators.** As in P34H §2, $\|D_a d^x_{\alpha,y}\|_{2p}\lesssim K(y-x)/(r\lambda)$ by the improved path sum, on the support $|y-x|\le C u$. Use $\|X_y H_W\|_{4p}\lesssim1/\lambda$ for an invariant derivative of the unscaled action. Thus the total cost is $\lesssim u/\lambda^3$ since the truncated kernel has first norm $O(u)$ and $\sum f\lesssim r$.

**Both derivatives on the action.** For a fixed field $a$ let $d_U a$ be its oriented sum around a face with generators transported to the face base. The frozen Hessian obeys
$$
 \left|\sum_{y,z}a_y a_z X_yX_z H_W\right|
 \le \|d_U a\|_{\ell^2}^2+
       C\sum_{p'} |1-U_{p'}|\sum_{y\in\partial p'} |a_y|^2.
$$
Indeed differentiate the ordered product of the four inserted exponentials with the old face holonomy last. At holonomy one the negative real second derivative is the squared sum of the transported generators. The absolute change is bounded by the displayed error. Its $p/2$ norm is $\lesssim\lambda^{-3}$ by (4) and elementary moments.

For each inner row rotate to its own face frame in the first term. The identity insertion part has $\ell^2$ norm of componentwise $L^p$ norms $\lesssim r^{-1/2}/\lambda$ by $|dh^x(y)|\le C(1+|y-x|)^{-4}$, truncated first norm $O(J)$ and (4). The direct rotation error at that face has at most four inner link deviations, each $\lesssim u/\lambda$ by §1. It costs $\lesssim u/\lambda^2$ in the same norm by $K*f$ in (4). Undoing the rotation for each term preserves its norm. The triangle estimate needs no common orientation among inner trees. This proves a cost $\lesssim r^{-1}\lambda^{-2}+u^2\lambda^{-4}+\lambda^{-3}$ for the frozen term.

Combining the estimates in (H6) and using $u,r\le C\lambda^{3/4}$ yields (3). In particular the $u/\lambda^3$ term under the square root is at most $\lambda^{-9/4}$.

## 3. Improved localized singleton

The annular term in (H2) is the sum of lower-path readings and the changes of paths in §2. Use the mixed angular derivative estimate UT34+ (2) on each lower row. The Euclidean coefficient norm is $O(v^{-5/2})$. The difference term in that estimate is the difference between lower- and upper-path readings in temporal gauge. Express it by subtracting the original outer path from each, so the normalized row bounds in (3) apply. For a fixed color take the open-segment temporal gauge based at the outer root as in AN34 §3, or bound the vector length first, which is unchanged by any common rotation on the row. The projected return gives the same single-step marginal. Summing over $O(v)$ rows cancels the factor $1/v$ undone from their normalization. The annular cost is therefore
$$
 \lesssim v^{-3/2}+\lambda^{-1}v^{-1/2}+\lambda^{-9/8}
                     +v\alpha(u)/\lambda .
$$
Summing the dyadic local shells in (3) contributes $\lesssim\lambda^{-1}+v\alpha(u)/\lambda$. Include also the real-part error $O_{\log}(v/\lambda^2)$ of (H2). First take $u=\lfloor\sqrt\lambda\rfloor_{\rm dyadic}$, for which $\alpha(u)\lesssim\lambda^{-3/4}$ by (2). This gives
$$
 \|A_i(v)\|_p\lesssim v^{-3/2}+\lambda^{-1},
                 \qquad u\le v\le V.                           \tag{5}
$$
Now use $v=V$ and take $u=\lfloor\lambda^{5/8}\rfloor_{\rm dyadic}$, so $\alpha(u)\lesssim\lambda^{-15/16}$ by (5). Take $L=\lfloor\lambda^{1/5}\rfloor_{\rm dyadic}$. Let $A^{[L]}$ consist just of the local terms $w_x b_x\cdot F_x^G$ of (H2) on $1+|x-i|< L$. Retaining the small shell cost in (3) gives
$$
 \|A_i(V)-A^{[L]}\|_p
 \lesssim L^{-1/2}/\lambda+\lambda^{-9/8}+V\lambda^{-1-15/16}
 \lesssim\lambda^{-11/10}.                                      \tag{6}
$$
All real-part errors are included. This iteration has fixed depth. For example take even $p\le J/10^6$ in (6), allowing increases to the next angular order, Hölder products and the inner $4p$ orders of (3) at both stages. Each stage calls (3) at order at most $2p$ for $p\ge4$, and hence needs the preceding bound at most at $8p$. The chord bounds used under Hölder in each stage require only a fixed multiple of that order. Smaller orders follow by monotonicity.

## 4. Centering the remaining polynomial

Write a single elementary action as $B$ and use the three colors of its row. By QW21.1 and the action conversion,
$$
 \lambda^2(B-\mathbb E B)\doteq
 \left\{\tfrac12\sum_i[(\lambda A_i)^2+\lambda^2D_{ii}]
                   +\tfrac12 B^2\right\}_{\rm centered}.        \tag{7}
$$
The constant $a_V$ cancels. All replacements below have representatives supported in a patch of radius $100V$ around the marked face. Norms are under the one law.

By (5)–(6), replacing $A_i$ by $A^{[L]}$ in (7) costs $\lesssim\lambda^{-1/10}$, and truncating the discrepancy to the same local shells costs $\lesssim L^{-1}$ by §1. Also $B^2$ can be replaced by $|F_i^{\rm vec}|^4/4$ with error $\lesssim\lambda^{-2}$, where $F_i^{\rm vec}$ denotes the vector of all colors. The local terms can now be replaced by a polynomial $U$ of degree at most four in outer rooted elementary colors on a common cell of side $O(L)$. Its absolute coefficient sum is $\lesssim L^4$. Here are the detailed costs.

* On a local side $s=s_x$ replace each scaled imaginary framed link by its signed swap sum of $O(s^2)$ rooted elementary faces. Its norm error is $\lesssim s^4/\lambda$. To see this, sort the two paths after cancelling their common prefix, within their common cell. At most $C s^2$ interchanges enter. The product remainder is bounded by a constant times the square of the sum of elementary chords. Each conjugating path differs from the dyadic path by a loop sortable in $O(s^2)$ unit swaps. The same error bound follows by Hölder. A single real deviation of a unit quaternion is minus half its squared chord.
* Thus in $\lambda b_x$ take the linear terms at identity with those signed lists. The error is $\lesssim s^4/\lambda$ and coefficient sum $O(s^2)$. Since $\sum_{r\le L}r^{-3}\sum_{x\text{ on shell }r} s_x^b\lesssim L^b$ for $b>1$, the resulting quadratic for $\lambda A^{[L]}$ has coefficient sum $\lesssim L^2$ and error $\lesssim L^4/\lambda$. Squaring costs the **same** order in norm since $\|\lambda A^{[L]}\|_{2p}\lesssim1$ by (5)–(6) and $L^4/\lambda=o(1)$.
* In $\lambda^2 D_{ii}$ take the quadratic terms with the same signed lists. Linear imaginary terms vanish by same-color insertion. For each local word the error is $\lesssim s^6/\lambda$ by the product expansion, using the real deviation identity first. The coefficient sum per unit weight is $O(s^4)$. Summing with $r^{-6}\sum s_x^b\lesssim r^{b-3}$ on dyadic shells gives error $\lesssim L^3/\lambda$ and coefficient sum $\lesssim L$. The bounded marked term satisfies the same estimates. The good offset supplies a common cell for all participating suffixes, including the swap lists.

It remains essential to center $U$ against the actual law. Every elementary color row $X_j$ of the polynomial is in the one outer frame. For each row $i$ used for integration by parts choose its **own** good inner frame at radius $u=\lfloor\lambda^{5/8}\rfloor_{\rm dyadic}$ and use (5). Let $\eta_z^\alpha=\operatorname{Ad}_{G_z(P_z^i)^{-1}} e_\alpha$ and $c_\alpha=e_{\rm target}\cdot\eta_i^\alpha$ with $i$ denoting the face base in this formula. For a remaining monomial $\phi$,
$$
 X_i\phi\doteq
 \sum_\alpha[c_\alpha A^i_\alpha+ \mathcal L^i_\alpha c_\alpha]\phi
 +\sum_j\left(\sum_\alpha c_\alpha\mathcal L^i_\alpha X_j\right)
           \partial_j\phi .                                   \tag{8}
$$
The first bracket costs $\lesssim\lambda^{-15/16}+\lambda^{-1}$ by (5) and bounded path sums of $K$. The second bracket differs from $\Sigma_{ij}$, the infinite projection times the color delta, by $\lesssim\sqrt L/\lambda$. Indeed the plateau covers all targets. In a direct insertion replace $\eta_z^\alpha$ by $\eta_i^\alpha$ at each of the four tails. Both their inner and outer comparisons use common ancestors within $O(L)$, by the inner offset centered at $i$ and the common outer cell. The rotation difference and the outer framed link deviations cost $\lesssim\sqrt L/\lambda$ by (H1). Summing over $\alpha$ restores the target color. The path commutator costs $\lesssim1/\lambda$ by kernel summability and the scaled elementary moment. This uses no all-offset version of (5).

Recursively apply (8) only to deterministic contractions. A monomial of degree at most four becomes its Gaussian Wick expectation plus a local representative of norm $\lesssim\lambda^{-9/10}$, using H17.3 on the bounded number of remaining factors. Summing with the coefficient bound costs $L^4\lambda^{-9/10}\lesssim\lambda^{-1/10}$. Centering doubles the error and eliminates the deterministic expectation. Consequently (7) gives
$$
 B-\mathbb E B\doteq D,\qquad
 \|D\|_p\lesssim\lambda^{-21/10}                                \tag{9}
$$
for $2\le p\le c_* J$ with an absolute sufficiently small $c_*>0$, for example $10^{-10}$ after the allowances in §3. The actual representative includes every replacement error. No assertion is made for individual fixed exterior values.

## 5. Summation and conditional application

Sum the 24 face representatives to obtain (9) for a cube. On $n>\lambda^{4/5}$ first match every pair with $d\le1024V$, a partial matching with the stated separation. Only distances above this threshold are unmatched. Within that matching use the close-pair calculation of §1 through $1024R$. For $1024R< d\le1024V$ use (2) or (5) on two disjoint patches at radius $v=\lfloor d/1024\rfloor_{\rm dyadic}$. Their product costs $\lesssim d^{-6}+\lambda^{-4}$ by QW21.1 and the discrepancy bound of §1. The fixed-lag spatial row cost is $\lesssim R^{-3}+V^3\lambda^{-4}$. Beyond $1024V$ use (9) at each unmatched endpoint. Thus the UT34.4 sum over unordered sets and all bijections gives
$$
 \sup_s\|G_s-K_s\|\le 2h(C+\Delta)^{h-1}\Delta,\qquad
 \Delta=CJ^C(\lambda^{-1/2}+n^3\lambda^{-21/5}).
$$
This proves (1) by decreasing $c_\delta$ for both the moment orders and the exponential factor. Without §4, (5) alone gives $\Delta=CJ^C(\lambda^{-1/2}+n^3\lambda^{-4})$ and the ceiling $\lambda^{4/3-\delta}$. Exact outer centering is included by the infinite-lag limit. The smaller boxes use §1’s separate estimate, with $V=\lfloor\sqrt\lambda\rfloor_{\rm dyadic}$ there and $\Delta=CJ^C(\lambda^{-1/2}+n^3\lambda^{-3})$. The cut floors, all-coefficient sparse-grid contraction, fine symmetric low-frequency contraction and lower spectral windows of UT34+ §3 follow with $V$ in the separation and fine bandwidth, by the same operator proof. In degree one the cut floor applies to every sufficiently small fixed neighborhood of zero because the reference symbol at cut time is positive and continuous there.

## 6. The second action coefficient and pressure windows

For all even periods at least $4096\lambda^{11/15}$, the argument also gives, with $e=\beta\mathbb E H_W/|\Lambda|$,
$$
  e=9/2+d/\beta+O(J^C\lambda^{-21/10}).                         \tag{10}
$$
With the additional odd-row inequality [AN34.7](scalar34.md), (10) holds already for all even periods at least $4096\lambda^{5/8}$. In either case $d$ is the common coefficient of AN34 when both estimates apply. No value of that coefficient is assumed.

Only the first norm of the error in (7) is needed for this claim. We detail the two choices of radii. Use powers of four rounded down for the outer radius $v$. In each case the tree and all smaller patches from §§2–4 fit with room, regardless of their orientation. The condition $n>\lambda^{4/5}$ there was used only for embedding a radius as large as $\lambda^{3/4}$ and for the separation fraction. The estimates on a single local representative need just the indicated patch margins.

* Without the odd-row input, take $v\asymp\lambda^{11/15}$, and inner radius $u\asymp\lambda^{5/8}$. As in (6), $v^{-3/2}=O(\lambda^{-11/10})$, $v\alpha(u)/\lambda\lesssim\lambda^{-11/10}$, and all remaining bounds still apply.
* With the odd-row input take $v\asymp\lambda^{5/8}$, $u=\lfloor\sqrt\lambda\rfloor_{\rm dyadic}$. In §3 replace the lower reading on each time row by the average of lower and upper readings. Each path change is controlled by (3). For an orientation in temporal gauge the averaged row is time-odd. Its second norm is at most a constant times $v^{-5/2}$ plus the cost of the lower-minus-upper difference by the angular calculation. The difference is bounded by
  $$
   C J^C v^{-1}(\lambda^{-1}v^{-1/2}+\lambda^{-9/8}+v\alpha(u)/\lambda)
  $$
  by the normalized one-row estimate (3), applied to each path after subtracting the old frame. AN34.7 bounds the second norm of the sum of the time-odd rows, with their actual weights, by $\sqrt3$ times the square root of the sum of their squared second norms. The time interval is $O(v)$ with twice its length strictly less than the corresponding period. This replaces $v^{-3/2}$ by $v^{-2}$ in the second norm of the annular sum. The full annular rotation errors still pay (3). Now $v^{-2}\lesssim\lambda^{-5/4}$, $v\alpha(u)/\lambda\lesssim\lambda^{-9/8}$ by (2), and the omitted real-part error is $\lesssim v/\lambda^2$. This proves $\|A_i(v)-A^{[L]}\|_2\lesssim\lambda^{-11/10}$ with $L\asymp\lambda^{1/5}$, and $\|\lambda A_i(v)\|_2\lesssim1$. The higher moments used to prove (3) are still available from (2), independently of the odd-row summation. In the polynomial comparison (8) use the separate bound (5) at the good inner radius $\lfloor\lambda^{5/8}\rfloor_{\rm dyadic}$, not the new second norm on the old outer tree.

For a fixed plaquette orientation the **uncentered** version of (7) gives
$$
 \lambda^2(\mathbb E B-3/4)=
 \tfrac12\sum_i\mathbb E[(\lambda A_i)^2+\lambda^2 D_{ii}-\lambda^2a_v]
                  +\tfrac12\mathbb E B^2 .
$$
The deterministic tail $a_v\le C v^{-4}$ contributes at most $O(\lambda^{-1/2})$ after scaling. The preceding second norms control the first-norm error in squaring $\lambda A_i$ by Cauchy. Thus §4 gives
$$
   |\lambda^2(\mathbb E B-3/4)-d_L|\lesssim\lambda^{-1/10},\qquad
   d_L=\mathbb E_{\rm Wick}U ,
$$
using all original factors in (7). In particular $d_L$ is evaluated **before** the final centering in §4. Use the parameter-independent grid convention of AN34 §5. For an outer power of four $v$, the lower corner relative to the face is $-\lfloor64v/3\rfloor$ in each axis, of fixed residue modulo any fixed dyadic side dividing $64v$. This follows from $64v\equiv1\pmod 3$. Keep the signs and the sorting order fixed. Within the core all potentials are uncut, the suffixes stabilize and the polynomial coefficients therefore depend just on $L$ and the orientation. At $\lambda=L^5$ compare $L$ and $2L$ on the same admissible torus. Multiplying $L$ by two changes only fixed factors in all bounds. Hence $|d_L-d_{2L}|\le C L^{-1/2}\log^C(2L)$, and summing the dyadic tail proves convergence at this rate. Replacing each $d_L$ by its limit and summing over six orientations proves (10). The proof does not differentiate an error bound.

Assume also the pressure inequality AN34.4 and SC33's Fourier and pressure identities, with the lower frequency comparison there. Use a factor $8192$ instead of $4096$ in the respective margin to cover homogeneous pressure shifts $|\Delta\beta|\le\beta/2$. Then AN34.2–3 hold with
$$
    \epsilon=CJ^C\lambda^{-21/10},\qquad b=\epsilon\sqrt{n^3T}
$$
and with the same replacement at the lower endpoint for the averaged bound. Indeed the smooth term of (10) contributes $O(W/\beta_-)$ in the endpoint difference on a log-coupling window of width $W\le1$, and the error costs $O(\epsilon_-)$ before division by $W$. In the exponential estimate AN34.4 the pressure remainder is at most $C\epsilon\sum_z|a_z|$ by integrating $p'=-e/\beta$, so the same argument with $s=b^{1/3}$ applies for $b\le1$. No Gaussian coupling of different volumes enters.

In particular let $T\to\infty$ and $n^3T\le\lambda^{21/5-\xi}$ for fixed $\xi>0$ above the required lower period margin. The coefficient floor of (1) at $h=1$ applies for some fixed small $\delta>0$. On the entire image of the fine band $|k|_\infty\le\eta=\lambda^{-5/24}$, uniformly for unit $f$ in the actual cut norm,
$$
 \int_{1-r\le\eta}\min(T,(1-r)^{-1})\,d\nu_f(r)=o(1),
$$
where $\nu_f$ is the spectral measure of $\mathcal R$ on $f$. Indeed $b\to0$ and the coefficient squared norm is bounded by the cut squared norm divided by the uniform floor. Distinct fine momenta remain orthogonal after the spectral projections. For example $n\asymp\lambda^{13/10}$ and $T\asymp\lambda^{1/4}$ give $\|\mathcal R^T f\|^2=o(1/T)$ by this estimate in the band and the exponential bound off it. A pointwise uncapped inverse estimate remains open.

## Scope and evidence

The direct gain in §1 was proposed by the integrating lead. Sections 2–4 use P34H's power test, AN34's row comparison and frozen Hessian idea, and UT34+'s separation and counting. The [UT34 source record](tensor34.md) and [P34H](period34-high.md) give search and reading scope. The [finite diagnostic](tensor34-high.py) checks the powers, order budget, seam and kernel counts. The shared slow scalar of UT34 still tests the location price. The massless Wick law already gives the window asymptotics. All powers are lattice quantities and these spaces need not cover any full matched low-energy sector. OpenAI GPT-6.3 Astra at max, same-family exploration without independent verification, physical gap or priority claim.

The integrating lead checked the shell estimates, polynomial replacement, geometry and pressure argument and reran the [diagnostic](TENSOR34-HIGH.txt). Separate readers checked the row powers, moment orders and disjoint matching. All these readings were in the same model family.
