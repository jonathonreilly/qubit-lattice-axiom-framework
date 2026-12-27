# PS222. Separating the local fourth-order term in Wilson point returns

27 December 2026 UTC. Working argument on the supplied pure four-dimensional isotropic SU(2) Wilson law. The premises are [PS221 §§2–4, 6](matching221.md), the coordinate paths of [PS221a](matching221_extra.md), the Green bounds of [PS221b §2](matching221_power.md) and the extension of the local inputs in [PS221c](matching221_gibbs.md). No empirical scale or framework axiom enters. Independent checking is open.

## 1. Claim

Use probability Haar, face action $\beta(1-q_p)$ with $q_p=\operatorname{Tr} U_p/2$, and any translation-invariant Gibbs law at each fixed sufficiently large $\beta$. In the periodic vacuum construction take stationary time and then the local spatial limit before refinement, as in PS221. Put
$$
 R=\lfloor\beta^{1/6}\rfloor,\quad \epsilon=\beta^{-1/2}\le R^{-3},\quad
 h_0(x)=\frac{\beta}{24}\sum_{p\ni x}(1-q_p),\quad h=h_0-Eh_0,\quad
 C(t)=E[h(0)h(te_0)] .
$$
Then the conclusions of PS221 (1)–(3) hold at this $R$, uniformly over those laws. In detail, with the three-row convention and **on the same law**,
$$
 C(t)=\int_{[0,1]} z^{t-2}\,d\nu(z)\quad(t\ge2),\qquad
 A=\nu(\{1\}),\quad C_+(t)=C(t)-A .
$$
The estimates are
$$
\begin{split}
 0\le A&\le C_0 R^{-8},\\
 C_+(t)&=C_{\rm G}(t)+O(t^{-4}R^{-4}+R^{-8})\qquad(4\le t\le R),\\
 C_+(t)&\ge cR^{-8}e^{-Kt/R},\qquad
 1\ge C_+(t+u)/C_+(t)\ge e^{-Ku/R}\qquad(t\ge R,\ u\ge0).
\end{split}                                                        \tag{1}
$$
The second line also holds for $C$. Here $t,u$ are integers. For the exact free lattice covariance of PS221, $t^8 C_{\rm G}(t)\to a=1/(4\pi^4)$. For every $J\to\infty$ with $J=o(R)$ and fixed $0<b<d<\infty$, the $\nu$-mass of $b\le-J\log z\le d$ is asymptotic to $aJ^{-8}(d^8-b^8)/8!$. The same estimates on the magnetic sublist with the same coefficient $\beta/24$ use $a_B=1/(8\pi^4)$.

## 2. Point and smooth bounds

Use one common rooted coordinate tree per calculation and the actual components $F=\epsilon^{-1}\operatorname{Ad}_{G_x}\operatorname{Im} U_p$ of PS221 §2. Write $P=dd^*\Delta^{-1}$, diagonal in color. Write $H_k$ for the expectation of the $P$-Wick product of $k$ slots on these fields as in PS221 §3. For estimates let $B_k$ bound the absolute point entries on a cube of any fixed multiple of $R$, uniformly in orientation, location, color and tree, allowing coincidences. Use $B_0=1$, $B_1=0$ by color rotations, and omit negative indices. Let $M_k$ bound the $k$th absolute moment of each individual component smoothed with $a_r$ of PS221 §3 at $r/R$ in a fixed compact subinterval of $(0,1]$. An exponent $s$ means $O(R^{-s})$. All fixed moments start bounded. We only use finitely many successive enlargements of the cube at each fixed degree.

Here are the costs of replacing a point slot by its average using PS221 §3, moving one difference onto the cutoff Green kernel. The resulting absolute weight is bounded by $CK(z-x)$ for $K(v)=(1+|v|)^{-3}$, with a cutoff at radius $O(R)$. A free contraction is bounded by $CL(v)$ for $L(v)=(1+|v|)^{-4}$. Both have bounded sums on any coordinate segment, $\sum_{|v|\le CR} K(v)\le C'R$ and $K*L$ is bounded. We take sup distances in four dimensions. All bounds absorb bounded lattice shifts.

* First order costs at most a constant times
$$
                 R^{-1}B_{k+1}+R^{-2}B_{k-1}+R^{-3}B_{k-3}.       \tag{2}
$$
  For common color only the first term occurs. Indeed the quadratic force and cube terms have one local field and one local or segment field. The two fields couple by a vector product, so they cannot contract with one another or with the output color. With no pair the price is $\epsilon R^2$. Pairing the local field with a fixed slot uses $K*L$, and pairing a segment field uses the segment sum of $L$. Each saves one power of $R$. The direct differentiated slot is supported on its four edges and has at most one segment field. The frame derivative is exactly linear on a path with bounded $K$ sum. Both first derivatives of the correction vanish for output and slot of identical color as in PS221b §3. These statements follow by multiplying the extra monomial into the untouched Wick product and summing contractions with no pair inside that product.
* For order $n=2,3,4$ the price per pattern with a remaining Wick product of degree $j$ is
$$
 R^{1-2n} B_j\quad\text{without a contraction},\qquad
 R^{-2n} B_j\quad\text{with at least one contraction}.              \tag{3}
$$
  Here $j\equiv k+n\bmod 2$. Full contraction requires $k\le n+2$. If $k=n+2$, a full contraction costs only $O(\epsilon^n)$. The summed remainder after these orders is $O(R^{-9})$.

To justify (3), expand each rooted link as its ordered product of $O(R)$ rooted faces and inverses from PS221 §3. For each face use the exact imaginary part and
$$
 q=1-\epsilon^2 |F|^2/2-\epsilon^4 |F|^4/8+O_{L^p}(\epsilon^6).
$$
Indeed with $v=1-q$, $\epsilon^2|F|^2=2v-v^2$ and the discrepancy is a polynomial $O(v^3)$ on $[0,2]$. The scaled chord bound gives every fixed finite $p$. Expand products to order four by iterated telescoping with unit remainders. Five selected chord differences cost $O_{L^p}(\epsilon^5 R^5)$ by Hölder and ordered counting. Terms of higher degree among at most four selected differences satisfy the same bound after substituting the scalar expansion. This applies also to products of a bounded number of such links, their inverses and conjugations. In the imaginary part of the signed cube identity divided by $\epsilon$, first choose at least one imaginary face so this division uses an explicit factor $\epsilon$. In the force there is already one scaled imaginary face. A direct differentiated face uses a transported generator and that face. Frame differentiation requires no higher terms.

Consequently the force and cube coefficient of order $n$ has $n+1$ fields with at least one local to the equation site, at most $n$ segment indices and a bounded number of segment choices per index. A direct derivative has $n$ fields and occurs at an incident edge only. Indices may be ordered or repeated. The total cost without contractions is bounded by $\epsilon^n R^{n+1}$, and the error by $C\epsilon^5 R^6$. Any direct derivative or any term with fewer than $n$ free segment indices already saves one power. Otherwise the $n$ segment fields have separate indices. Drop order restrictions. A contraction involving such a field saves a sum by the segment bound of $L$ even when its partner is a different segment field. The only other possible pair uses the local field and a fixed slot, saving a sum by $K*L$. For $k=n+2$ every extra field in a full contraction must pair to a distinct fixed slot, so sum each segment first and then the local $K*L$, or use the finite edge list for a direct derivative. A repeated index can be bounded by allowing independent sums of the positive majorants. This proves (3).

For even $k$, the diagonal absorption of PS221 §4 applies with the replacement error plus the price of the smooth Wick subtractions. A free pair of smooth tests costs $O(R^{-4})$, and the remaining raw smooth moments use Hölder. For the reflected test take $f(v)=\operatorname{sgn}(v)|v|^{k/2}$, continuous and bounded on the support at fixed cutoff. The convex approximation proof of PS221c for a common root applies verbatim. The sign of the reflected product and Hölder give
$$
 2E|U|^k\le E|f(U)-f(V)|^2
       \le C_k(E|U-V|^k)^{2/k}(E|U|^k)^{1-2/k}.
$$
For $k=2$ use the linear test directly. The $k$ differences of the smoothed weights cost $C_k\delta^k$ on the diagonal, absorbed by fixing $\delta$ small. The argument uses the last-axis tree for each orientation only to bound the tree-independent diagonal. On any one tree, smoothing and Hölder then give the mixed bounds. For odd $k\ge3$ simply smooth all slots. The raw smooth product costs at most $(M_{k-1}M_{k+1})^{1/2}$ by Hölder and Cauchy, with analogous bounds for lower degrees in smooth subtractions. This rule uses moment bounds, so one can always take $M_j$ to be the actual supremum.

Here is the resulting iteration. Bounds for an even range include both $B_k,M_k$ unless restricted to one color. All ranges concern each fixed degree, with degree-dependent constants.

1. The rough replacement error $O(\epsilon R^2)$ gives exponent 1 on every positive even degree. If these degrees have exponent $s=1,2,3$, the odd $B_k$ for $k\ge3$ have exponent $s$ by (2)–(3) and smoothing. Hence even degrees have exponent $s+1$. In particular at order two a full contraction costs at most $R^{-4}$ even at $k=2$. This gives exponent 4 on even degrees and 3 on odd degrees.
2. Successively one obtains
$$
\begin{array}{c|ccccc}
 \text{range} & k\ge5\ \mathrm{odd} & k\ge4\ \mathrm{even}
 & k\ge5\ \mathrm{odd} & k\ge6\ \mathrm{even} & k\ge7\ \mathrm{odd}\\
 \text{exponent} &4&5&5&6&6 .
\end{array}                                                        \tag{4}
$$
   For odd degrees $\ge5$ the last term in (2) still has degree at least two. Order two uses an odd remainder of exponent at least 3 or a vanishing first moment. At order three full contraction costs $O(\epsilon^3)$ at $k=5$ and is impossible for $k>5$. For even degrees $\ge4$ the first term of (2) gains one on the preceding odd range, and the second gains two on an odd bound of at least 3 for $k=4$ and at least 5 for $k\ge6$ in their respective steps. The last term vanishes at four and gives at least 6 thereafter. Order two costs $O(R^{-6})$ for a full contraction at four, $O(R^{-7})$ or better for nonempty even remainders. At order three the odd estimate gives exponent 8. Smooth subtractions in these ranges gain four on a lower remaining moment, or involve at least two pairs if fully paired.
3. For common color at $k=6$, (2) now costs $O(R^{-7})$ and no order-two full contraction exists. The same absorption gives $M_6=O(R^{-7})$ individually for every component. If $M_4=O(R^{-d})$, $5\le d\le8$, then
$$
 B_5\le C(R^{-7}+R^{-(d+7)/2}).                                   \tag{5}
$$
   In (2) use exponents $6,5,4$ on $B_6,B_4,B_2$. At order two the uncontracted remainder has degree seven for the force or cube and five for a derivative. Contracted odd remainders have exponent at least 3 or vanish, so (3) suffices. The smooth fifth moment uses $M_4,M_6$. A single smooth subtraction costs $O(R^{-4}(M_2 M_4)^{1/2})$.

## 3. Removing the common-color contact

At $k=4$ a complete second-order contraction can cost $O(\epsilon^2)$, larger than $R^{-8}$. For one common color define the symmetric deterministic array on faces
$$
 T(p_1,p_2,p_3,p_4)=
 \sum_w\prod_{i=1}^4 P(w,p_i)
    -\sum_{i=1}^4\prod_{j\ne i}P(p_i,p_j).                         \tag{6}
$$
The sum uses each positively oriented face once in the single-color matrix. It converges absolutely by the column second norms. We show that $\widetilde H_4=H_4-\epsilon^2 T$ has no such complete term in either differential equation.

In a full contraction at this order, every added field pairs with a fixed slot of the chosen color. Thus keep only that component in every polynomial variable. All conjugations then disappear because the quaternions commute and have unit norm through the order required. The imaginary cube equation for scalar components has second coefficient $[d(F^3)-(dF)^3]/6$ on the left, by multiplying the signed faces, equivalently by the formal expansion of $\sin(\sum_i \pm\arcsin(\epsilon F_i))/\epsilon$. This is only coefficient extraction at zero. Moving that coefficient to the right and pairing with the three other slots kills $(dF)^3$ since $dP=0$. The six permutations in the other term give $-d_1\prod_{j\ne1}P(p_1,p_j)$, exactly $d_1T$.

The force in that color is linear. The direct differentiated face has scalar multiplier $q$ on $(dv)_{p_i}$ for the edge test $v$ in PS221 §3. Its quadratic coefficient $-F_{p_i}^2/2$ has two pairings. Summing over the differentiated slots gives
$$
 -\sum_{i\ne1}(dv)_{p_i}\prod_{j\ne1,i}P(p_i,p_j).
$$
This is $\langle dv,T(\cdot,p_2,p_3,p_4)\rangle$. Indeed $Pdv=dv$ cancels the first sum in (6) against the $i=1$ term and evaluates the other three. This verifies both equations, including repeated fixed slots.

Every nonempty order-two contribution to $H_4$ is $O(R^{-8})$ by (3) with $B_6$ of exponent 6 for the uncontracted force, and exponents at least 4 after any pair or for a direct derivative (which always saves one power). At order three use the odd exponent 3. At order four any pair saves one power and the unpaired even bound suffices. Thus by (2), (5) the replacement error for $\widetilde H_4$ is $O(R^{-8}+R^{-(d+9)/2})$.

The corrected diagonal is independent of the tree and location. For any four smooth tests, including the differences in PS221 §4, the value of $T$ is $O_\delta(R^{-8})$. Each test and its image under $P$ has second norm $O_\delta(R^{-2})$, so apply Cauchy to two factors in each sum and bound the other two by their second norms. The smooth Wick subtractions also cost $O_\delta(R^{-8})$ using $B_2$. The diagonal argument therefore applies to $\widetilde H_4$ with the **same raw reflected test**. It improves $d$ to $\min(8,(d+9)/2)$, giving $5\to7\to8$. In particular
$$
                M_4=O(R^{-8}),\qquad B_5=O(R^{-7}).                \tag{7}
$$
Only the point equations used the correction. No change of observable has been made.

## 4. The time-first tree and three positions

For the rest of the argument take time **first** in the coordinate tree. Each rooted link is expanded by peeling only axes later than its own direction. All segments in the equation at $z$ therefore have time $z_0+O(1)$, including those for the temporal link. This statement does not concern a frame derivative, whose full path is handled separately. For $D=1+\max_{i,j}|(p_i)_0-(p_j)_0|$ on three point slots, we need
$$
 \begin{split}
 |H_3(p_1,p_2,p_3)|&\le C(R^{-6}+\epsilon D^{-3}),\\
 |H_3(w,a_R,b_R)|&\le C R^{-6}.
 \end{split}                                                       \tag{8}
$$
In the second line $w$ is a point and the other two arguments are signed averages at arbitrary bases with their own orientations and colors. This line controls a signed sum before absolute values.

For $H_3$ every replacement term except the complete first-order contraction costs $O(R^{-6})$. Indeed (2) uses $B_4,B_2$ with exponents 5 and 4. At second order use the odd bound 3 and at third order even a full contraction saves one power by (3). The all-smoothed value costs $O(R^{-6})$ by $M_2,M_4$ and the zero first moment.

First vary the slot $x$ leaving the time extremes $b,c$ fixed. A complete force or cube term costs, up to exchange and constants,
$$
        \epsilon\sum_z K(z-x)L(z-b)(1+|z_0-c_0|)^{-3}.             \tag{9}
$$
This uses the sum of $L$ on segments at time $z_0+O(1)$ against $c$. To bound (9), note that the sum of $K(z-x)$ on any ball of radius $s\ge1$ is $O(s)$ uniformly in $x$, by shell counting or decreasing rearrangement. Hence
$$
 \sum_{|z-b|\ge D/4}K(z-x)L(z-b)\le C D^{-3}
$$
by dyadic shells. In the complement the last factor in (9) is $O(D^{-3})$ and $K*L$ is bounded. A direct derivative at $b$ gains $O(D^{-3})$ from the other contracted field on its segments. A frame derivative gains $L(b-c)$ times a bounded path sum of $K$. This proves the required first replacement cost.

Now vary $b$ with $c$ fixed and $x$ already averaged. For any of the averaging weights $a$ one has uniformly
$$
 \sum_y |a(y)|L(z-y)\le C R^{-4}\log(2R),\quad
 \sum_y |a(y)|K(z-y)\le C R^{-3}.
$$
Use $\|a\|_\infty\le C R^{-4}$ from PS221b §2, bounded first norm and shell counting. An averaged segment contraction costs $O(R^{-3}\log(2R))$. When the local field pairs with the averaged slot, the remaining sum
$$
 \sum_{|z-b|\le CR} K(z-b)(1+|z_0-c_0|)^{-3}
$$
is $O(\log(2R))$ by three-dimensional shells on each time slice. When the segment field pairs with the averaged slot, use $(K*L)(b-c)\le C D^{-2}$ by PS221b (3). The respective bounds before multiplication by $\epsilon$ are $O(R^{-4}\log^2(2R))$ and $O(R^{-3}\log(2R)D^{-2})$, both $O(D^{-3})$ as $D\le CR$. A direct derivative at $c$ gains $K(c-b)$ and one at the averaged slot gains $O(R^{-3})$ from its averaged $K$. A frame derivative uses the bounded path sum and an averaged free pair.

For the last variation both other slots are averaged. The product of the local and segment bounds times $\sum K\le CR$ is $O(R^{-3})$ or smaller. The direct derivative uses the averaged $K$, and the frame derivative again uses an averaged pair. This proves (8), with the second line following by this last variation alone. Integrating the **absolute** point bound in (8) against absolute averaging weights in respectively one and two slots gives $O(R^{-4})$ and $O(R^{-5})$. Each time marginal costs $O(R^{-1})$ and the inverse cube of one plus the maximum distance to the remaining fixed time is summable in two time coordinates.

## 5. The two incident pairs

For one component repeated on a face $p$ and one repeated on a face $q$, incident at sites separated by $4\le t\le R$ on the time axis, we claim
$$
       |H_4(p,p,q,q)|\le C(R^{-8}+R^{-5}(1+t)^{-3}).                \tag{10}
$$
Use the time-first tree for all four slots, possible since the squared lengths in the action sum are tree independent. Replace slots by $a_R$ averages in the order $p,q,p,q$. In the first two replacements the three other slots include **two fixed points at different original times** up to the bounded incident shifts. In the last two they include **at least two previously averaged slots**. The all-smoothed answer costs $O(R^{-8})$ by (7) and the smooth pair bounds. The zero-pair first-order error costs $O(R^{-8})$ by $B_5$. Double pairings at first order leave $B_1=0$. All terms after first order except the complete second-order terms already cost $O(R^{-8})$, as in §3 without the common-color restriction.

At first order write $a$ for the paired or differentiated slot, $b,c$ for the remaining two and $x$ for the varying point. The estimates to bound, apart from bounded shifts and multiplicities, have the four forms
$$
\begin{split}
 &\epsilon\sum_z K(z-x)L(z-a)\sum_{s\in\Gamma(z)} |H_3(s,b,c)|,\\
 &\epsilon\sum_z K(z-x)\sum_{s\in\Gamma(z)} L(s-a)|H_3(z,b,c)|,\\
 &\epsilon K(a-x)\sum_{s\in\Gamma(a)} |H_3(s,b,c)|,\\
 &\epsilon\sum_{z\in\text{path to }a} K(z-x)|H_3(a,b,c)|.
\end{split}                                                        \tag{11}
$$
Here $\Gamma(z)$ is a bounded union of local lists and coordinate segments of total length $O(R)$ at time $z_0+O(1)$. When both $b,c$ are averaged take their signed contraction into $H_3$ **before** these majorants. The coefficients outside $H_3$ depend only on $x,z,a$ and the segment index, so this step uses precisely the second line of (8).

For an early replacement, if $b,c$ are the two fixed separated positions, (8) gives $O(R^{-3}(1+t)^{-3})$ on the triple uniformly. The sums outside it in (11) cost at most $C\epsilon R$. Otherwise $a$ and, say, $b$ are the two fixed separated positions. In the first line the triple gives $CR^{-3}(1+|z_0-b_0|)^{-3}$, so (9) supplies the required time gain against $L(z-a)$. In the second line the segment sum and the triple give a product of time factors centered at $a_0,b_0$, one necessarily $O((1+t)^{-3})$. Sum $K$ at cost $O(R)$. The direct and frame derivatives have triple diameter at least $t-O(1)$. These bounds give the second term of (10).

For a late replacement with $b,c$ both averaged the signed $O(R^{-6})$ estimate in (8) suffices against $C\epsilon R$. Otherwise $a$ and at least one of $b,c$ are averaged. In the first line use the averaged $L$, the segment length, and the one-average absolute triple bound. Including $\sum K$ gives $O(\epsilon R^2 R^{-4}\log(2R) R^{-4})$. In the second line use the averaged segment contraction and the one-average absolute triple bound, giving the same order. The direct derivative costs at most $O(\epsilon R^{-3}R R^{-3})$ by the averaged $K$ and the point bound. The frame derivative costs $O(\epsilon R^{-5})$ by the two-average absolute triple bound and uniform path sum. All are $O(R^{-8})$.

For a complete second-order contraction the force or cube has one local factor $L$ against a fixed slot and two segment factors, interpreted as local lists where necessary. In an early replacement the two separated slots either both use segment factors, gaining $(1+t)^{-3}$ from one of them, or use a local and segment factor, giving (9). The direct derivative is at one of the three slot locations with two remaining factors at that time up to bounded shifts. One factor must reach a separated time. In a late replacement at least one segment factor is averaged, even for a direct derivative since it hits only one slot. This gains $O(R^{-3}\log(2R))$ while the local $K*L$ is bounded or the derivative has only finitely many edges. These bounds multiply $\epsilon^2$ and suffice for (10). This finishes the estimate for every choice of the two colors.

## 6. The centered length, spectrum and information

Keep the correction to the point length in the covariance. For each face,
$$
        \beta(1-q_p)=\tfrac12 |F_p|^2+\tfrac{\epsilon^2}8 |F_p|^4
                              +O_{L^2}(\epsilon^4).
$$
The covariance of a quartic at $p$ and a quadratic at $q$ is $O((1+t)^{-8}+R^{-4})$. Expand each moment into $P$ pairs and Wick remainders. All nonempty remainders of the even products cost $O(R^{-4})$ by the bounds on $B_2,B_4,B_6$. Among full pairings centering cancels all without a crossing, leaving two crossing factors. The product of two corrections costs $O(\epsilon^4)$ by bounded moments. Thus the error from using only the leading squares is $O(\epsilon^2((1+t)^{-8}+R^{-4})+\epsilon^4)$.

For the covariance of the leading squares use PS221 (11), with the actual scalar coefficient $1/48$ for each component and face. The $P B_2$ term costs $O(t^{-4}R^{-4})$ and the product of diagonal $B_2$ terms costs $O(R^{-8})$. In (10) use $R^{-5}(1+t)^{-3}\le R^{-4}t^{-4}$. This proves (1) for $C$. Positivity gives $0\le A\le C(R)$, so removing **all** invariant mass gives the same error. The axial free coefficient, compact moment argument for $J^8 z^{J-2}d\nu$ and log convexity at two lags $\lfloor c_*R\rfloor,2\lfloor c_*R\rfloor$ now apply as in PS221 §6. In particular choose $c_*>0$ sufficiently small that the relative error at both lags is small, then use monotonicity of successive log increments after the second lag. This proves the remaining claims of §1.

The proof was termwise in the incident faces. Keeping the twelve spatial faces gives the magnetic statement, with a single-row spectral representation. Under the additional two-arm and gradient hypotheses in [PS221c, quantitative consequence](matching221_gibbs.md), the very same difference and optimization thus give
$$
 \liminf_{s\to\infty}s^{-3}i_{s,u}(\nu_{\rm Gibbs})
       \ge c\beta^{-2}R^{-17}e^{-Cu/R},\qquad u\ge1,                \tag{12}
$$
where $s$ is the spatial side, and the limit is first at fixed $\beta,u$. This excludes the proposed information upper with a fixed positive physical rate for $m=o(R)$, by sending $u$ to infinity at each such large cutoff. At $\beta_m\asymp\log m$ it does not exclude it.

## 7. Tests and next decision

At logarithmic running, (1) still allows $C_+(3m)/C_+(2m)$ to vanish. For a positive model spectrum use density $8(1-z)^7$ on $[0,1]$ in the convention $\int z^t\,d\mu$. Keeping the whole spectrum gives the limiting ratio $(2/3)^8$. Cutting at $1-1/R$ removes mass $R^{-8}$ and gives ratio at most $(1-1/R)^m$. Cutting at $1-1/m$ instead gives a positive physical lower edge with a nonvanishing ratio by scaling $x=m(1-z)$ and dominated convergence. A static unseen tensor factor changes the vacuum multiplicity while leaving all these scalar data unchanged. The [exact finite tests](physical222.py) check the contact, signs, power counting and the separation of scalar controls. They do not check the analytic estimates or the limiting constructions.

A targeted comparison used Tatsuhiro Misumi, [arXiv:2612.00849](https://arxiv.org/pdf/2612.00849), §V D pp. 27–29, especially (86), and §VI p. 36 before (116). At a factorized Gaussian cut the linear connected coefficient is a product of two one-field overlaps by differentiating the off-diagonal block. For the two even Gaussian polynomials in §6 those overlaps vanish directly by parity. The fourth derivative calculation on p. 36 separates the quartic vertex and paired cubic vertices. Here the full contraction at common color removes the commutators and leaves (6), including the scalar observable terms. Misumi uses fixed compact size and flux on $\mathbb R^2\times T^2$. No expansion or spectral conclusion there is imported. Local comparisons were PS221a–c above. The main code queries “Wilson plaquette Wick” and “curvature contractions” and open PR queries “Wilson plaquette” and “mass gap” returned no matching proof in the reviewed results.

Next retain the time separation also in the nonempty remainders of (3), especially $B_2$ in the order-two fourth equation and $B_4$ in the first-order triple. The critical test remains a positive lower for the same subtracted ratio at an additional physical time, with an interacting total match on that tuning. A single scalar cannot exclude hidden states, establish uniqueness of the unselected vacuum or give the physical gap. No construction for general compact simple groups follows.
