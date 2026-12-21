# TP142. Simultaneous Wilson insertions in three spatial directions

21 December 2026 UTC. Working argument, OpenAI, same lineage. Independent verification remains open. This concerns supplied pure four-dimensional isotropic SU(2) Wilson theory alone. The two heat inputs below remain unproved. In particular the argument does not give the required small defect at fixed physical size.

## 1. A different pair of sufficient estimates

Use probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$, both spatial half weights, all time links and vertex projection. On every spatial rectangle use its ordinary physical transfer $R$ divided by its own Perron root. Write $P_0$ for the commuting average of eight flat center flips, $Z_t^0=\operatorname{Tr}P_0 R^t$, $Z_t=\operatorname{Tr} R^t$. Retain precisely the first finite crossing and motion hypotheses of [AP138 §§1–2](application138.md), in particular dyadic $m\to\infty$, spacing $1/m$, $\beta_m=O(m^6\log^2(2m))$, $s=m^{12}$ and $S=s/m$.

Take $v$ even with $v/m\to\infty$, $v=m^{1+b+o(1)}$, $0\le b<2$. At those couplings assume
$$
 r(v)=B(v)C(v)/A(v)-1\le1/108,\qquad
 G=\log Z_{2d}^0(s^3)\le S^{\delta+o(1)},\qquad
 2d/m\sim C_*\log S,\quad C_*>0.                              \tag{1}
$$
Here $\delta$ is the early heat exponent, distinct from the fixed motion level $\delta_{\rm mot}$ in CQ111. The first uses exactly [the two orientations (1)](orientation141.md) at $M=v$, including the raw normalizers and the doubling. Its physical length diverges. By itself the available physical edge from it tends to zero. The second uses the original very large side, the full neutral trace and a possibly much shorter period. The next estimate is a three-dimensional version of [AP118 (7)](packing118.md). It trades the earlier late test on that very large side for the first test in (1), which supplies control on rectangular tori with several short sides at once.

Let $K\gg\log m$ mean $K/\log m\to\infty$, let $L$ be $vK\log m$ rounded up to a stride as in §4 and take $L=o(s)$. On the stationary cylinder of side $s$ consider the differenced local mark $U$ in §4, with supremum $\le e^{O(K)}$, and its reflected return $c_d$ across $2d$ steps. On the **first** input of (1), with the raw Gram bound there and any fixed $A_0>0$, whenever $c_d\ge S^{-A_0}$,
$$
 \boxed{\quad Z^0_{2d}(s^3)\ge(1-o(1))(1+D c_d)^N,\qquad
 N\asymp(s/L)^3,\quad D\asymp(L/m)^3.\quad}                       \tag{2}
$$
One may use every translation in each of $N$ cells as alternatives, one insertion at most per cell. The same raw field is used throughout a word. The cost $K$ enters a separation in each coordinate. Charging a whole transverse plane its joint supremum would limit the number of occupied cells in that argument to order $s/L$.

Here are consequences for **all** strictly buffered, gauge-invariant, local families of uniformly bounded raw second norm, with arbitrarily small positive event probabilities. On both inputs of (1) and the named comparison and angular inputs in §4 the common completion has simple vacuum and centered edge at least $(3-\delta)/C_*$ for
$$
                  0\le\delta<3(11-b-\alpha)/11 .                  \tag{3}
$$
Use $\alpha=9$ by the elementary boundary comparison, or $\alpha=16/5$ on the extra [RC118 (1)–(2)](rare118.md) likelihood hypotheses. For families with supremum at most a fixed power of $m$, use $\alpha=0$ for that smaller class. At $v$ of order $m\log^2 m$ these upper endpoints are $6/11$, $117/55$ and $3$, respectively. At $v\asymp m^{3/2}$ the likelihood option gives $219/110$, versus $73/110$ from a single packing direction under the different late test of AP118 with RC118. Neither late input is inferred from the other here.

## 2. What is needed on the shorter circles

In §§2–3 assume the first input of (1). Write $\mathcal E$ for any bound $O(e^{-cL/v})$ with $c>0$ allowed to decrease a fixed number of times. Fixed positive roots, polynomial factors in $m$ and $e^{O(K)}$ preserve this convention. Consider all ordinary four-tori with sides in $[L,s]$, allowing a chosen length to reach $2s$. We use the following two facts in any axis.

* With those other three lengths fixed, $Z_t^0-1\le\mathcal E$ and $Z_t\le 8(1+\mathcal E)$ for $L\le t\le 2s$.
* On a single slab leaving a complementary gap at least $L$, its ordinary torus probability agrees with the stationary infinite cylinder at those three lengths to $\mathcal E$ in total variation. Thus the expectation of one box mark of widths at most $L$ on sides $\ge 6L$ differs from its ordinary $s^4$ expectation by at most $\mathcal E$ times its supremum, by changing one side at a time.

Here are the details, including the charged alternative. Choose the unit-coefficient list of [CR141 §§1–3](critic141.md) supplied by [CR142 (1)](critic142.md), and keep it fixed. Indeed $(7/3)/108+12/108^2=11/486<1/44$, and $1/108<1/100$. Its log heat on the cube of side $2t_0$, $t_0=\lfloor L/3\rfloor$, at time $t_0$ is $O(e^{-cL/v})$ by that induction. Enlarge each side to its required length $Y$ using CR141 (5) at $x=t=t_0$. Each factor is at most $(Y-t_0)/t_0$. At most polynomial loss occurs. This list includes the neutral trace. The ordinary bound follows by $Z_t\le 8Z_t^0$ since every twisted electric integral is positive. Also the ordinary log top per spatial site on any such rectangle differs from the bulk by $\mathcal E$, by monotonicity and the pressure bound of CR141 §3 on the initial cube.

Use [FX138 (1)–(4)](flux138.md) with the following length choices. In a fixed box take powers at $L,2L$. Read the projected partition in each other direction, dividing by the original ordinary top power. Both normalized values are $1+O(\mathcal E)$ by the preceding neutral and pressure bounds, since even the full four-volume is polynomial. Their difference is one fourth the sum of $x(1-x)$ in the same positive crossed list with powers $x$ at $L$. It contains every ordinary charge with zero bit in that direction. For each singleton charge the sum of distances to $\{0,1\}$ is $\mathcal E$ and the sum of powers is at most $1+\mathcal E$. Thus it has either no leader or one leader within $\mathcal E$ of one. A charge using any missing singleton has small sum by FX138 (1). For sums of retained bits use the probability proportional to the eight electric integrals at **both** lengths. Each retained bit fails with probability $\mathcal E$ in either distribution, so the union bound gives charge sums $1+O(\mathcal E)$ at both lengths. Subtraction and rounding now work even for the all-odd charge. There is at most one leader per charge and the rest have summed $L$th powers $\mathcal E$.

Every retained real eigenfunction $f$ of unit stationary norm and eigenvalue $\lambda$ satisfies $\||f|-1\|_2\le\mathcal E$ by the neutral gap at $L$ and absolute-value contraction in the stationary Dirichlet form. Also $E|f(X_w)-f(X_0)|^2=2(1-\lambda^w)\le\mathcal E$ for every $w\le 2s$. In the trace with one slab mark multiply its stationary integrand by $f(X_0)f(X_w)$ and replace that factor by one in $L^1$ as in FX138 §3. On the remaining arc each retained coefficient differs from its full-period coefficient by $\mathcal E$. The discarded trace norm there is at most the discarded sum at $L$. Division by the actual $Z_t\ge1$ proves the second fact even for slabs longer than half the circle.

In particular a fixed number of local scalar factors in separated boxes have expectation equal to the product of their individual $s^4$ expectations up to $\mathcal E$, under the following geometry. In each used coordinate there are two intervals of width $L$ on a circle of length $6L$, with both gaps $2L$. Put at most one box at any corner of this product, with width at most $L$ in every remaining coordinate of length $s$. Each factor is gauge invariant with supremum $e^{O(K)}$. Split the two groups in one axis, compare the whole observation to the stationary cylinder using one empty gap, and split across the other gap by the neutral operator bound from the first fact. Local gauge-invariant box marks preserve flat charge because each cut can be moved off that box by vertex gauges. This remains true for their products. Compare each group back and repeat in the other axes. Up to sixteen factors suffice. The same proof bounds an ordered product of local matrices of polynomial dimension in operator norm by expanding entries at this last, bounded-size stage.

## 3. A partial trace with a spatial buffer

We give the tensor estimate that extends the last fixed-size calculation to polynomially many cells. For a row space $\mathscr H$, a finite option space $E$, and an operator $A$ on $\mathscr H\otimes E$ with Hilbert–Schmidt entries,
$$
 \|A(R^L\otimes I_E)\|^2\le Z_{2L}\,
               \|\operatorname{Tr}_{\mathscr H} A^*A\|.            \tag{4}
$$
Indeed decompose a unit input as $\sum_i e_i\otimes u_i$ in an eigenbasis of $R$. The $i$th column $A_i u=A(e_i\otimes u)$ has $A_i^* A_i\le\sum_j A_j^*A_j$. In fact, putting $J_A=\operatorname{Tr}_{\mathscr H}A^*A$ and $C=A(R^L\otimes I)$, the triangle inequality and Cauchy give
$$
 \|Cu\|^2\le\bigg(\sum_i\lambda_i^L\sqrt{\langle u_i,J_Au_i\rangle}\bigg)^2
 \le Z_{2L}\langle u,(I\otimes J_A)u\rangle .
$$
This proves (4), with optimal constant for arbitrary matrices. In finite dimension take $A$ mapping $e_i\otimes e_j$ to $1_{i=j}$ times one fixed unit vector. Then $J_A=I$ and $\|C\|^2=Z_{2L}$. Only the **physical** heat enters this trace cost. Without the buffer a rank-one projection onto a maximally entangled unit vector in dimension $h$ has norm one and reduced square $I/h$.

Use a grid in any subset of the four coordinates of period $s$, with one or more intervals of width $L$ in each, separated cyclically by at least $7L$. A singleton interval is allowed. The other coordinates can have the two intervals of §2 or one fixed interval on the large circle. A cell indexed by the grid coordinates carries a finite option space of polynomial dimension. Its mark is a matrix product in a specified order of at most one local matrix per corner in the other coordinates. Identity factors are allowed. All matrix entries are gauge-invariant functions of the links in their respective boxes. They have norm $e^{O(K)}$ at most and each individual target mean must be a contraction. Use the ordinary $s^4$ mean or a stationary mean in any axis on the original spatial cube, which differs by at most $\mathcal E$ by §2. Write $M_i$ for a cell mark, $U_i$ for the product of the indicated means in the same order. Then
$$
              \left\|E_{\rm torus}\bigotimes_i M_i
                           -\bigotimes_i U_i\right\|\le\mathcal E . \tag{5}
$$
An arbitrary placement of the tensor factors can be restored by a common permutation. All link integrations above are on **one** ordinary torus with the specified periods.

Prove (5) by induction in the number of grid coordinates. With none it is precisely the bounded-corner calculation of §2. In a chosen grid direction consider one interval. Denote by $B$ its marked width-$L$ transfer with the tensor product of all marks in this interval, and by $U$ the tensor product of their targets. Suppress identity matrices on the option spaces. Define
$$
                  A= R^L(B-R^L\otimes U) R^L .
$$
This operator has Hilbert–Schmidt entries at fixed cutoff. The partial trace in (4) is $Z_{6L}$ times the ordinary expectation on a circle of length $6L$ of
$$
                      (M^{\rm rev}-U^*)(M-U),                       \tag{6}
$$
where $M$ denotes the full interval tensor and the other copy is reflected and adjointed. The copies have gaps $2L$ on both arcs. This follows by gluing the six width-$L$ transfers in $A^*A$, with the two adjacent pads on each empty arc. Each term of the expansion is a tensor over the remaining cells, with any matrix multiplication **within** a cell. The first term has twice the previous number of possible corners. Reflection and adjunction send each individual target to its adjoint by symmetry of the reference $s^4$ law. For stationary targets use their corresponding reflected reference means, which differ by $\mathcal E$ from these adjoints per local matrix by §2. Equivalently choose the reflected stationary functional giving exactly that adjoint. The induction hypothesis applies to the two-copy term and to both one-copy terms. Multipliers outside the expectation are contractions. The four leading terms cancel. Thus (6) after expectation has norm $\mathcal E$ with **no sum over the exterior option dimension**.

By (4) and §2,
$$
        \|R^L B R^{2L} - R^{4L}\otimes U\|\le\mathcal E.            \tag{7}
$$
Replace the padded intervals one by one. Each padded factor has norm at most $1+\mathcal E$, each intervening power norm at most one. At least one remaining empty arc of length $\ge L$ can be kept for the partial trace, at cost $Z_L\le 9$ for large $m$. Indeed partial tracing $(R^L\otimes I)D$ costs at most $Z_L\|D\|$ by the diagonal expansion. The number of intervals is polynomial, so telescoping costs $\mathcal E$ after dividing by the full ordinary trace. The replaced factors give exactly the target. This proves (5). When the first coordinate is time and has just one interval one can take the ground entry in (7) instead. This proves the same estimate on the stationary cylinder without first bounding the supremum of the entire word.

The use of (4) **after centering the whole interval** matters. Padding a bare marked slab can give a constant bound per slab larger than one. Iterating it over a plane loses control. Estimating each option pair separately at this stage can pay the exponential dimension of the joint list. Conversely averaging the reflected copy over a fresh field makes the square in (6) a different operator. Here reflection gives an adjoint on the common Wilson circle.

## 4. The one-cell estimate and the full word

Here are details of the one-cell input, to separate the early heat from [NC120 §2](match120.md)'s earlier bound on the remainder trace. Fix a dyadic integer $w$ large enough to contain the local supports, $l=wm$, $J=s/l$. Let $F$ be a centered real gauge-invariant box mark in a strictly future slab with raw second norm at most one on the stationary cylinder $\pi$ of side $s$, and $\|F\|_\infty\le e^{O(K)}$. Use a common translation of the box when taking raw spectra. Let $W_j$ be the stride-$l$ spatial shifts and take
$$
                  U=b_0(1-W_1)F
$$
with sufficiently small fixed $b_0>0$. Two facts suffice. The raw Gram of all $J^3$ spatial stride translates of $U$ on $\pi$ has norm at most one. The raw mass of $F$ in the first spatial strip $|q_1|\le\eta$ tends to zero in upper limit as $\eta\downarrow0$.

**Angular justification.** Adapt [CR113 §§2–3](critic113.md)'s diagonal filter, keeping the charged leaders. On the $s^4$ torus the §2 error for comparisons with $\pi$ on a slab of width $\le 3s/4$ may be taken $O(e^{-cs/v})$, by running §2 with length $s/8$ in place of $L$. The same comparison holds on the diagonal torus of CR113 §2 for slab widths $\le s/4$. Indeed its axial transfer has a closing translation by $s/2$. Every retained real leader is simple within its character, hence spatial shifts act by real signs and the even shift fixes it. The long remainder still has exponentially small trace norm. Use the modulus argument of §2 and the actual shifted trace divisor. This works for every choice of the coordinate pair separately. Slab comparison absorbs $e^{O(K)}$ and all fixed polynomial factors.

Subtract the ordinary $s^4$ mean and split into the sixteen mid-cell reflection parities as in CR113. The change of mean from $\pi$ is exponentially small. For any one piece let $\mu$ be the ordinary torus raw squared spectral masses at stride $l$ in all four directions. Up to fixed norm factors the needed estimate is
$$
 \mu(0)\le C v/s,\qquad
 \mu(q)\le \frac{C}{J^4\max_i\sin^2(q_i/2)}\quad(q\ne0).        \tag{8}
$$
In axial direction $i$ and transverse $j$, use CR113's polynomial $p_n$ and filter $G$ with even $n=30\log S+O(1)$ in its §2. Its diagonal Cauchy bound uses only the tilted raw second norm, the cancellation of the two infinite-series multipliers there and tails with coefficient sum $\le[6(2/3)^{20}]^n$. Thus the axial reflected norm squared of $G$ is bounded on the tilted law. The shifted filter and its reflection fit the above slab and their coefficient product is at most $9^n$. Transfer this bound **directly to stationary time in axis $i$** by the comparison just proved. With $\lambda=r_a^l$ for a transfer eigenvalue $r_a$ the modulus multiplier there is $\lambda^{2+n/2}|1-e^{iq_j}/2|^n p_n(\lambda)$. It is $\gtrsim (3/2)^n$ when $\lambda\ge3/4$, $|q_j|\ge\pi/2$. Thus the corresponding stationary reflected squared mass is $O(S^{-20})$. This uses the tilted diagonal positivity and polynomial construction of CR113, without assuming its ordinary full-trace hypothesis.

Project the piece onto any transverse stride labels to obtain $Y$, of axial parity $\varepsilon$, and put $a=E_{s^4}|Y|^2$. The projection has coefficient sum $\le J^3$. For the insertion kernel $K_Y$ across one stride let $\nu$ give $\lambda=r_a^l$ the stationary reflected weight $|(K_Y)_{a0}|^2$ off the vacuum (here the subscript $a$ labels a state). Its total is at most $a+O(e^{-cs/v})$ by raw contraction and slab comparison. **Only neutral states occur** because the insertion commutes with every flat sign. At lag $k=1,\ldots,J/2$ the torus raw correlation is
$\varepsilon\int\lambda^{k-1}d\nu+O(e^{-cs/v})$
by comparison of the entire pair to the stationary cylinder, kernel transposition and centering. The negative lags are conjugates. The neutral transfer rate from CR141 gives $(1-\lambda)^{-1}\le C v/l$ for large $m$. Summing the two geometric series therefore gives the same formula as CR113 (6), now without an outer thermal divisor,
$$
 J\|\Pi_{i,q}Y\|_{\rm raw}^2=f(q)+O(e^{-cs/v}),\qquad
 f(q)=a+2\varepsilon\int\frac{\cos q-\lambda}{1-2\lambda\cos q+\lambda^2}\,d\nu .
$$
The midpoint and truncated tails are exponentially small. In particular any one zero angle has mass $O(v/s)$.

When a transverse angle is restricted to $I=[\pi/2,2\pi/3]$, the filter bound gives $f(q)\le 9a+O(S^{-15})$. Keeping $I$ while dropping each of the other three exact labels in turn shows that the mass of $I$ with any specified triple is $O(J^{-3})$. With the triple fixed, for $u\in I$ the comparison $f(q)\le C(f(u)+O(e^{-cs/v}))/\sin^2(q/2)$ for $q\ne0$ follows for negative parity from $f(u)\ge a$ and $f(q)\le 3a+O(e^{-cs/v})$. For positive parity subtract $f(\pi)\ge-O(e^{-cs/v})$ and use the residual nonnegative integrand proportional to $(1-\lambda)(1+\cos q)/[(1+\lambda)(1-2\lambda\cos q+\lambda^2)]$. Average over $u\in I$ and choose the largest angle. Recombine the finitely many pieces by Cauchy to get (8). This derivation keeps the two cyclic orders. In particular it does not replace an ordinary torus with a projected law when the charged trace is large.

The spatial translation Gram eigenvalues of $U$ on the torus are $4b_0^2 J^3\sin^2(q_1/2)\sum_{q_0}\mu(q)$. By (8) these are bounded by $C b_0^2$. At a fixed $q_1$ the nonorigin contribution summed over the other three coordinates is $O(1/J)$ by shells. This gives the strip assertion. Transfer the Gram and strip to $\pi$ using the whole common time slab and the polynomial number of translations. The Gram bound persists on any subset, and adding the constant option is allowed by exact centering of the difference.

**Activation.** Take $N=\lfloor s/(8L)\rfloor^3$ spatial cells of width $L$ with stride $8L$ in all three directions. In each use $D\asymp_w(L/m)^3$ stride-$l$ translations of $U$, leaving room for the shifted support. Origins in different cells belong to the same grid. Include the constant as option zero. Use only real marks in (9). Let $u_i$ be the column of these random variables at cell $i$ and $M_i=u_i u_i^*$. The stationary mean is a contraction by the Gram estimate. Apply (5) in stationary time with time the first coordinate, one interval covering all insertions. For each tuple $a$ of options let $f_a$ be the product of its chosen entries and $v_a=V(f_a)$ its stationary future prediction. Then
$$
        \sum_a |v_a\rangle\langle v_a|\le (1+\mathcal E)P_0.       \tag{9}
$$
Indeed the raw word Gram is exactly the expectation of the tensor product in (5), and the prediction map is a contraction. Each local option is neutral by the movable cut argument, including links crossing a periodic seam.

Write $c_d=\langle V(U),R^{2d}V(U)\rangle$. For a tuple with $k$ nonconstant factors use the scalar version of (5) with each occupied mark the product of its time reflection and its translate across gap $2d$, divided by $c_d$. These means are one in stationary time. Their widths are $O(m\log S)<L$ and the suprema are $e^{O(K)}$ by the lower cutoff on $c_d$. Thus
$$
       \langle v_a,R^{2d}v_a\rangle=(1+O(\mathcal E))c_d^k .
$$
This error is uniform in the tuple and is relative even for very small products. Summing this lower bound and tracing (9) against $R^{2d}$ gives (2). It would be invalid to multiply returns of independently redrawn probes to obtain the left side.

## 5. Rates and limits

In (3) take $K=m^{\alpha+\epsilon}$ with $\epsilon>0$ small enough that $G/N\to0$, $L=o(s)$. Taking logarithms of (2) gives $c_d\le O((G+1)/(ND))\le S^{\delta-3+o(1)}$. Use $A_0=4$ to cover smaller returns as well. The spectral weight of $V(U)$ through any $E<(3-\delta)/C_*$ tends to zero by multiplication by $e^{2dE/m}$. Divide the spatial difference multiplier off on $|q_1|>\eta$ and estimate the remaining strip for $F$ by raw contraction and §4, then send $\eta$ down to zero. This includes energy zero.

Here is the comparison at the actual calibration. The §2 bounds with $s/8$ in place of $L$ give [NF138 (1)](match138.md)'s pressure and neutral estimates on the large cube. As in [AP138 §1](application138.md), at fixed coupling the propagated bounds give uniqueness among translation-invariant Gibbs states by taking space to infinity, and the ordinary torus, stationary cylinder and this Gibbs law agree on an open half-cell in variation to $O(e^{-cs/v})$. For any nonnegative reading in a fixed physical box take its Wilson conditional mean given the exterior of a slightly larger box. Changing the crossing faces and normalization costs at most $e^{O(\beta_m m^3)}$ times its mean. Since $s/v=m^{11-b+o(1)}$ and $b<2$, applying the variation bound to the common conditional mean gives relative comparison with error $O(e^{-cs/v})$ on every such window. This compares arbitrary raw second norms as well as their absolute paired products. The motion of the specified finite crossing consequently transfers.

For the elementary option in (3), replace a raw unit by that conditional mean on a box still in the strictly buffered future. It has the same stationary reflected vector, since all past tests are exterior, raw norm at most one and supremum $e^{O(\beta_m m^3)}\le e^{O(K)}$. For the likelihood option, clip the real unit at $e^{K/2}$ before centering. The remainder has raw norm at most one, supported on mass at most $e^{-K}$. On RC118's inputs its reflected norm tends to zero. In detail, compare the whole distant pair to the Gibbs law by the relative estimate, apply RC118 (1) at order four to the absolute pair, and interpolate back to the buffer by positivity as in RC118 (2). The cost $e^{O(m^{16/5}\log^{6/5}(2m))}$ is absorbed by the two $4/3$ norms of the remainder. Centering costs $o(1)$. Handle complex marks by real parts and imaginary parts. The replacement or clipping is made for a single generator before activation.

Take space first and one common fixed-window limit as in AP138 §2, including all products satisfying the same raw and buffer conditions. A spare part of the time buffer gives strong continuity. Polynomial approximation on the contraction spectrum passes the exclusion through every strictly smaller energy to the closed centered span. Thus for any nonzero centered survivor, after any previous wait, a further physical interval $t>0$ gives norm ratio at most $\exp[-(3-\delta)t/C_*]$, and the vacuum is simple on that completion. No uniform relative estimate for vanishing cutoff vectors is obtained by interchanging those limits. Totality on a larger interacting theory, construction and independent verification remain separate.

## 6. A lower alternative at the actual crossing and the price of the test

There is a finite-running consequence with no early heat assumption. Take $v/m\asymp\log^2 m$. On the same calibration inputs define
$$
 g_*=-\tfrac14\log\big[(1-\sqrt{1-2\delta_{\rm mot}})/2\big] .
$$
For every fixed $C_*>0$ and $E>g_*$, at each sufficiently large cutoff either $r(v)>1/108$ or
$$
               \log Z^0_{2d}(s^3)\ge c_E S^3 e^{-2d E/m},
      \qquad 2d/m\sim C_*\log S .                               \tag{10}
$$
Use the bounded CQ111 motion witness with $K=\log^2 m$, centered and rescaled by a fixed factor after the following spectral test. The unscaled stationary return difference between $4m$ and $8m$ is at least $\delta_{\rm mot}/2-o(1)$ by [AP138 (2)](application138.md)'s motion calculation and §5. The weight function $z(1-z)$ with $z=e^{-4H}$ is at most $e^{-4E}(1-e^{-4E})<\delta_{\rm mot}/2$ above $E$, and the raw squared norm is at most one. Hence there is a uniformly positive weight through $E$. By (8) choose a fixed thin strip in the first spatial coordinate removing less than half this weight. The difference preserves a positive weight there off the strip. Therefore $c_d\ge c'_E e^{-2d E/m}$, above a fixed inverse power. In (2), $D$ is at most polylogarithmic here and $D e^{-2d E/m}\to0$. The logarithmic error $\mathcal E$ of (9) and its scalar counterpart is smaller than every fixed inverse power. This proves (10) even when its right side vanishes. Thus a fixed deficit bound on this later box forces a cubic cost at the earlier time. A bound $G\le S^{\delta+o(1)}$ in that branch requires $C_* g_*\ge 3-\delta$. This last restriction also follows for bounded families by taking the upper and lower edges in §5.

For an explicit early test take two independent projected circles at $2d$ and one fresh conditional assignment as in [CP140 §2](common140p.md). The half-period arcs have the raw projected kernel, with signs averaged before normalization. If $z$ is the probability of a switched assignment then
$$
             2z=Z^0_{4d}/(Z^0_{2d})^2,\qquad e^{-2G}\le2z\le e^{-G}.
$$
The first identity follows from symmetrizing the two possible endpoint orders. The inequalities use positivity, a unit Perron coefficient and contraction. A lower bound $2z\ge e^{-S^{\delta+o(1)}}$ suffices. With $z\ge z_0>0$ specified, $\lceil1/(\xi\eta^2 z_0)\rceil$ independent complete trials suffice for relative error $\eta$ except with probability $\xi$ by Chebyshev. The ideal Haar cost is at most $3e^{12\beta_m(2d)s^3}$ proposals per trial in expectation on CP140's implementation. At $v$ use the independent orientation trials of [the two-orientation test §1](orientation141.md) with cost at most $3e^{12\beta_m v(2v)^3}$ each in expectation. These are precision costs, with no inference about uniform bounds from finite sampling. A common field or reused outer label across independent trials changes the experiment.

A positive level with energy $S^{-2}$ in physical units in the neutral list costs nearly one unit at $v$, including when its stationary mass tends to zero arbitrarily fast. It would violate the first test by [the crossed identity (4)](orientation141.md) if present there. An extra such level added only to the large-box early trace changes $G$ by at most $\log2$ and can escape the early test. The inclusion of every intermediate rectangle in §2 is essential to this distinction. In the zero-deleted massless Bose control the modes $0<|j|_\infty\le S/(12C_*\log S)$ each have bounded thermal exponent and already cost order $(S/\log S)^3$, violating (3)'s early allowance. For mass $\mu>3/C_*$ the inequality $\sqrt{\mu^2+|p|^2}\ge(1-\epsilon)\mu+\epsilon |p|$ for small fixed positive $\epsilon$ and three geometric sums give vanishing large-box early log heat. At $v/m\to\infty$ the ordinary aspect-two box in that massive control likewise has vanishing excess, using physical spatial side $2v/m$. These are spectral controls, without any identification of a scalar twist table with Wilson theory.

**Decision.** Test the raw lower on $z$ at $2d$ together with the later projected orientation inequality, on precisely the same finite calibration. The one-dimensional packing would require a far larger lower on $z$ under the likelihood assumptions. The two errors to attack are the actual switched probability and the later defect. A better full-box estimate of either would change this choice. The present proof supplies no such upper on normalized Wilson heat. In particular (10) blocks taking the early coefficient $C_*$ arbitrarily small. A nontrivial interacting continuum identification remains separate.

## 7. What transfers from the tensor sources

Continued [the saved OpenAI reading](reading-openai.md) and [RG141 §5](tensor141.md) against the following selected primary TeX in openai/math at d8a83e95f2784780115951f4e26343f0de305676. These are direct repository files, without a mirror, reconstruction, manuscript-wide verification or replay of any claimed formal proof. No number-theoretic conclusion enters.

* [Euclidean geometry, intro.tex 39–58][e1], [exact.tex 180–265][e2] and [diagonal.tex 293–324][e3]. Common names can be shared, but each ordered operand stream is still matched. A surviving assignment must give the required tensor entry. In (6) the product on each cell contracts its repeated index before any independent tensor product across cells. Counting all matrix entries after that contraction would destroy the estimate.
* [Arithmetic tensor geometry, main.tex 457–518][a1] and [7089–7143][a2]. The identity-block argument keeps a norm error and a divisible error separate, and the segment proof uses the exact bijection to an initial word and successive differences before triangularizing end permutations. No independent word law is available here. In place of counting independent shared labels, (4)–(7) obtain uniform control even on a vector entangled across the cells.
* [Adelic comparison, main.tex 386–437][h1] and [14375–14403][h2]. The global height pays expected local losses. Correcting two labels at a time works in the distance proof because only pair distances enter there. Pairwise control of marks cannot prove (9). [Simultaneous comparison, main.tex 704–817][s1] uses compatible limits and a common law for all scales, and [998–1030][s2] uses monotonicity before summing first derivatives. Here (5) holds on the same full list before any spectral tests. Neither height nor arithmetic divisibility has a Wilson substitute in this argument.
* [Dedekind application, main.tex 5816–5849][z1], [5880–5955][z2] and [7341–7411][z3]. The frequency of an activated signal has a binomial cost, and removing the known carry still requires a fresh factor. In (2) the entire binomial is earned in one heat sum by (9) and the normalized returns. There is no presumption of fresh gauge fields after a cut.

An additional comparison is Hideaki Nishikawa and Tomotaka Kuwahara, [Lemma S13 and Proposition S14, pp. 23–24](https://arxiv.org/pdf/2612.29166#page=23), also [Claim 3, p. 9](https://arxiv.org/pdf/2612.29166#page=9). They take partial traces before applying Cauchy, keeping the operator order and avoiding the norm of an inverse marginal. The particular order in (6) is likewise forced. Their conditional mutual information estimate for a local quantum spin Hamiltonian supplies no unconditional mixing or heat bound here. The Wilson proof uses the real positive pad and its sharp price in (4). Compare Pablo Costa Rico and Pavel Shteyner, [Lemma 3.1 and Proposition 3.3, p. 6](https://arxiv.org/pdf/2601.14158#page=6), on local diagonalization and the distinction between diagonal data and the spectrum of a partial trace. No partial-trace theorem is used as an input.

Targeted default-branch and open-PR searches for Wilson partial trace packing, angular filter and projected heat activation returned no matches. The finite runner [tensor142.py](tensor142.py) tests the strengthened form of (4) by rational principal minors and an equality case. Its six-link two-state sum gives ordinary divisor $65/64$ and partial-trace diagonal $19/32,11/32$ before division. Dropping the adjoint, exchanging the order, dropping the divisor in the probability comparison or independently sampling the second mark changes the answer. It also tests the activated weights, rare binary directions, projection and threshold arithmetic. Run `python3 -B -W error tensor142.py`. These tests give no bound on the physical input integrals.

[e1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L58
[e2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/exact.tex#L180-L265
[e3]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/diagonal.tex#L293-L324
[a1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L518
[a2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7089-L7143
[h1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L437
[h2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14375-L14403
[s1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L704-L817
[s2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L998-L1030
[z1]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5816-L5849
[z2]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5880-L5955
[z3]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7341-L7411
