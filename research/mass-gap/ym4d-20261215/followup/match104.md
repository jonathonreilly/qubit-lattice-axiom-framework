# MC104. A transported plaquette estimate and the action variance without a logarithm

20 December 2026 UTC. Same-family working derivation. No independent review. Pure isotropic four-dimensional Wilson SU(2), probability Haar, weight $\exp(-\beta H)$ and $H=\sum_p h_p$, $h_p=1-\operatorname{Re}U_p$ with real part the half trace. No empirical input.

## 1. Result

On an even four-cube of side $b\ge\beta^{3/2}$ with **arbitrary fixed tangential boundary links**, at large $\beta$,
$$
       b^{-4}\operatorname{Var}(\beta H)\ge c-C/\beta,\qquad c=9/2.       \tag{1}
$$
Use [MC103 §§2–5](match103.md) with the changes below. The new ingredient is a signed estimate for two scaled plaquettes even with a multiplier depending on **both** plaquettes and on arbitrarily many other links. It uses the total leading mean, with no expansion of the next coefficient. We give a short proof of the needed mean to avoid a high-order input in (1).

Under the phase and matching inputs of MC103 §1, replace $e_*$ in (2) there by $e=1/\beta$, increasing the fixed constant in that formula as needed. The same ordered matching and simple vacuum hold with this stronger normalization, still for every $m\ge\beta^2$. Under the additional ordinary-torus mean bound in MC103 (3), the mean over $[X,2X]$ of the sum of the **old MC103** radial contrasts over all dyadic scales, taking a supremum within each scale, is $O(1/\log X)$. The stronger normalization has a bounded mean count and even an exponential tail for that sum. There is also an unconditional restriction within these matching inputs. On **every** ordered subsequence, even at pressure corners, the limiting single centered point return obeys $\int_0^1 t^3 C(t)\,dt<\infty$. Thus this normalization cannot deliver a nonzero $t^{-8}$ short-distance profile with any fixed logarithmic correction. None of these estimates proves survival.

## 2. A small positive power in the leading mean

Write $V=b^4$. For some $\gamma>0$, uniformly in the boundary,
$$
                    \beta E H/V\le c+C\beta^{-\gamma}.              \tag{2}
$$
For details set $l=\lfloor\beta^{1/100}\rfloor$ and keep it fixed for $u\in[\beta/2,2\beta]$. Tile a periodic cube of side a large multiple of $l$ by disjoint vertex sets $\{0,\ldots,l-1\}^4$ and their translates. In each use the rooted tree of positive coordinate paths in fixed order. Gauge the tree links to identity. The remaining links and links joining boxes have product probability Haar reference, by first conditioning on the tree links. There are $n=4(l-1)l^3-l^4+1$ remaining internal links per box. Write $D$ for oriented incidence from these links to internal plaquettes, with tree values zero, acting on each of three colors. Then
$$
       \|D\|\le C,\qquad \|x\|_2\le C l^4\|Dx\|_2.
$$
Indeed sorting the path to a link start followed by that link uses at most $Cl$ swaps. The sorted path is the tree path to its end. For each link use even the bound $Cl^2\|Dx\|_\infty$, then sum squares. The same argument bounds the chord of each gauged link by $Cl^2$ times the maximum plaquette chord, using unitary invariance.

Delete crossing faces for an upper bound. In a single box the integral where some face chord exceeds $\beta^{-1/3}$ costs at most $\exp(-c'\beta^{1/3})$. Else write the links as $\exp(x_j)$ in imaginary quaternions, with $|x|_\infty\le C l^2\beta^{-1/3}$. The face product minus one differs from its linearization by at most $C\|x\|_\infty$ times the sum of the incident $|x_j|$. In square norm over faces the error is thus at most $C l^{10}\beta^{-1/3}\|Dx\|_2$. Since the defect is half the squared chord, the internal action is between $1\pm C l^{10}\beta^{-1/3}$ times $\|Dx\|_2^2/2$. Haar in these coordinates has density $c_H(\sin|x_j|/|x_j|)^2$. The Gaussian integral
$$
      I(u)=c_H^n\int_{\mathbb R^{3n}}\exp(-u\|Dx\|_2^2/2)\,dx
$$
is at least $\exp(-C l^4\log\beta)$ by the upper operator norm, so the deleted tail is negligible. Shifting $u$ by the indicated relative error costs $O(l^4 l^{10}\beta^{-1/3})$ in log.

For the lower bound use the slightly larger Gaussian precision. Write $x$ as the linear image of a standard normal vector with operator norm at most $C l^4/\sqrt\beta$. Project the normal vector onto the span of the rows giving links incident to the box boundary, of dimension $O(l^3)$. Restrict this projection to radius $l^{-4}$ at probability cost at most $C l^3\log(2l)$ in negative log, by restricting each coordinate. Independently restrict the orthogonal complement to norm at most $C l^2$ at probability at least $1/2$ by its second moment. Thus $\|x\|_\infty\le C l^6/\sqrt\beta\le\beta^{-1/3}$ and the boundary links are within $C/\sqrt\beta$ of identity. The same action comparison applies directly on this chart and the Haar correction costs $O(l^4\beta^{-2/3})$ in log. Restrict the joining links to that boundary radius at log cost $O(l^3\log\beta)$ per box. Every crossing face now costs $O(1)$ in the exponent, since any internal link on it touches the boundary.

Taking the thermodynamic limit, and then comparing the fixed-boundary cube to that pressure by deleting faces meeting its boundary planes in a tiling by side $b$ (cost $O(\beta/b)$ per site), gives
$$
 V^{-1}\log Z_{\rm fixed}(u)
  =l^{-4}\log I(1)-\frac{3n}{2l^4}\log u+O(\beta^{-1/100}\log\beta).
$$
The boundary deletion leaves exactly the same interior integrals, with spare Haar factors of mass one. Apply convexity with the **same** $l$ at $\beta$ and $\beta(1-\beta^{-1/300})$. Since $3n/(2l^4)=c+O(1/l)$, (2) holds with $\gamma=1/300$. The argument uses no derivative of the error.

## 3. A linear adjoint for a single curvature

Put $P_p=\sqrt\beta\,\operatorname{Im}U_p$ in its base frame, $d_p=|1-U_p|$. Write averages over translated placements with weight $1/V$ and only allowed starts. All second norms below include this average. In particular $\|d_p\|_2\le C/\sqrt\beta$ by (2). For fixed orientations and displacement, $r=1+|x_p-x_q|_\infty$, and any scalar $W$ with $|W|+\sup_i|X_iW|\le C$ uniformly, we claim
$$
       \frac1V\sum_{\rm starts}|E[P_p^a W P_q^d]|
                       \le C(r^{-3}+\beta^{-\gamma/2}).              \tag{3}
$$
The first face must be at distance at least $10L$ from the boundary, $L=\lfloor\beta^{1/16}\rfloor$. The sum can use any subset of these starts, and $W$ can vary with the start. The absolute value is **outside** the Wilson expectation. Here and below $X_i,Y_i=X_i^*, M_{ij}=X_iX_jH$ are as in [MC101 §2](matching101.md).

Use the ordinary coboundary $d$ and scalar lattice Green kernel $G$ of [W10](ward10.md) on each 2-form component. For the unit face $\delta_p$ set
$$
 g=\chi((\cdot-x_p)/L)d^*G\delta_p,\qquad
 v_{j} = g_j T(x_j)^t e_a,\qquad
 Q_p^a=\beta^{-1/2}\sum_i Y_i v_i.
$$
Here $j$ runs over links, $i$ over their individual colors. The rotation $T$ transports from the start to $x_p$ by the signed coordinate path based at $x_p$ as in W10. Use a smooth cutoff equal to one through radius one and zero past two. Then $|g_j|\le C(1+|x_j-x_p|)^{-3}$, $\|g\|_1\le CL$, $\|g\|_2\le C$. Also
$$
       (dg)_p=1/2,\qquad \|dg\|_2^2=1/2+O(L^{-4}).
$$
Indeed $dd^*G$ projects onto exact two-forms, of Fourier rank three among six away from zero, with equal integrated diagonal by symmetry. Cutting off leaves the central entry unchanged. The squared tail and transition cost is $O(L^{-4})$ by the first two Green differences.

For each orientation and color in the full interior average, writing $a_0$ for its number of starts divided by $V$, we have
$$
 \overline{E Q_p^a P_p^a}=a_0/2+O(\beta^{-1/2}),\qquad
 \overline{E (Q_p^a)^2}
 =a_0\|dg\|_2^2+O(L/\sqrt\beta+L^2/\beta).                            \tag{4}
$$
In the first identity move $Y_i$ onto $P_p^a$. Only four links contribute. In their insertion frames the derivative divided by $\sqrt\beta$ is the signed unit insertion up to $O(d_p)$, with a further short-loop error $O(\beta^{-1/2})$ in averaged first norm. For the second identity the exact sum is
$$
 E\sum_{i,j} v_i M_{ij}v_j+
 \beta^{-1}E\sum_{i,j}\big[(X_jv_i)(X_iv_j)-v_i[X_i,X_j]v_j\big].
$$
The last two terms cost $O(L^2/\beta)$ since any single-edge derivative of a transport is bounded. In the first sum only neighboring links occur. After transport, a plaquette Hessian differs from the signed flat insertion by $O(d_{p'})$ for its own face $p'$ plus the errors of moving its short prefixes through the two paths. These require $O(L)$ elementary swaps by the coordinate ordering, hence cost $O(L/\sqrt\beta)$ in averaged first norm by (2). The absolute neighboring sum of the $g$ products is bounded by $C\|g\|_2^2$. This proves (4).

Sum the squared residuals over the 18 face and color choices per start. Since $|P_p|^2\le 2\beta h_p$, (2) gives at most $9+O(\beta^{-\gamma})$ for the total field square per site. The twice-mixed term subtracts 18 and the adjoint square restores 9 up to the errors in (4) and $O(L/b)$. Consequently
$$
          \sum_{\rm types}\overline{E|P_p^a-Q_p^a|^2}
                          \le C\beta^{-\gamma}.                      \tag{5}
$$
No assumption on how this budget is divided between face types or boundary conditions is necessary. In (3) replace $P_p^a$ by $Q_p^a$ at cost $C\beta^{-\gamma/2}$ by Cauchy. Move its adjoint onto $WP_q^d$. Differentiating $W$ costs $CL/\sqrt\beta$ by (2), and differentiating $P_q^d$ costs $Cr^{-3}$ by the four local weights. This proves (3).

For example, (5) bounds the averaged squared conditional mean of the **untransported** $P_p^a$ given all links except those in the support of $g$ by $C\beta^{-\gamma}$, since $Q_p^a$ pairs to zero with every exterior test. Gauge symmetry can make this example vacuous. Estimate (3) keeps the transporting links in the test.

## 4. Applying the signed estimate to the two endpoints

Keep [MC103 (4)–(9)](match103.md), including its moment estimate, scale $R$ the dyadic floor of $\beta^{1/4}$, matrix $A$, anchor weights, $M_p=D_p^tD_p+K_p$, and expansion $a_\alpha B_\alpha+L_\alpha+N_\alpha$. Enlarge the discarded boundary layer by a fixed multiple of $R$ so all paths, strips and (3) have room. Its cost per site $O(R\log(2R)/b)$ is $O(1/\beta)$. All anchor offsets relative to the translated pair can be fixed before taking the estimates, with bounded total weight as in MC103 §4.

A unit-width straight strip of length $l'\le Cr$ has end-path difference of second norm at most
$$
            C\beta^{-1/2}\left(\sqrt{l'}+l'\beta^{-\gamma/4}\right).
$$
Move the unit step one place at a time through the long run, telescoping the **quaternion products**. Each difference is $U_p-1$ between unit products, allowing conjugation and inversion for orientation. The real part $-h_p$ costs $O(\beta^{-3/4})$ per step in second norm by MC103 (4) at truncation one. For the imaginary parts square the sum. Each pair is $\beta^{-1}$ times a bounded number of terms in (3), since each prefix, suffix or reorientation uses each edge a bounded number of times. In particular the single-edge derivative of the multiplier is uniformly bounded independently of strip length. The sum of $(1+|i-j|)^{-3}$ along the strip is $O(l')$. This proves the estimate, also for rotations by Lipschitz continuity.

Set $z=r^{-1/2}+\beta^{-\gamma/4}$ and $w=r^2/\sqrt\beta+r\sqrt{\beta/b}$. With $X_\alpha=X_{p,\alpha}+X_{q,\alpha}$ of MC103, this gives
$$
 \|X_\alpha\|_2\le Cr z/\sqrt\beta,\quad
 \|B_\alpha-B_{\alpha'}\|_2\le Cr^2 z/\sqrt\beta,\quad
 \|X_\alpha\|_4^2\le C w/\sqrt\beta .                                 \tag{6}
$$
Indeed an ordered anchor path followed by a neighboring step reduces to the new path by at most four straight strips and cancellations. This also handles any fixed plaquette prefix. For $B_\alpha$ move from $p$ to $q$ on a coordinate path between the two bases. Every intermediate point stays above the anchor. Compare the transport through the anchor with that direct path by telescoping over its $O(r)$ neighboring steps, then use the same direct path for the other anchor. The last bound retains the full dependence on $r$ in MC103 (4a).

Here are the trace costs in units $r^{-4}/\beta$, per displacement in the translation average, including Wilson expectation.

* With two $D^tD$ terms, MC103 (9) and the two orthogonal trace cancellations there charge the changed constant square, constant-linear, constant-quadratic and linear square at most $Cz^2$ by (6). For instance the constant-linear cost before division is $Cr^{-7}(\|X\|_2^2+\|B-B'\|_2\|X\|_2)$. The quadratic square costs $Cw^2$ by the last bound in (6). Use Cauchy for the linear-quadratic pair.
* With one $K_p$, the three terms in the last display of MC103 §4 cost at most $C(r^{-2}+z)$, $Cz$ and $Cw$, respectively. The last uses Hölder at $2,4,4$.
* With two $K$ terms, the insertion-frame remainder in MC103 (7) is the sum of a signed scalar $-h_p I$ and a skew matrix linear in $\operatorname{Im}U_p$, allowing the order sign. A pair containing a scalar costs $C\beta^{-1/4}$ by $\|h_p\|_2\le C\beta^{-3/4}$ and $\|d_q\|_2\le C\beta^{-1/2}$. For two skew terms each coefficient, after extracting the two scalar kernel bounds $Cr^{-2}$, is a product of a bounded number of prefix and anchor rotations with bounded single-edge derivatives. Use (3), **before** taking absolute values inside the expectation. The cost is $C(r^{-3}+\beta^{-\gamma/2})$. A transpose changes none of these bounds.

There are $O(s^4)$ displacements at dyadic $r\asymp s$. The sum over $1\le s\le CR$ dyadic of $z+w+z^2+w^2+\beta^{-1/4}$ is bounded, using $R^2/\sqrt\beta\le1$ and $R\sqrt{\beta/b}\le1$. Thus the averaged second trace differs from flat by $O(1/\beta)$ per site. For the first trace use the unchanged short-loop estimate of MC103 §4.

## 5. Removing the derivative logarithm

For $Z=\beta^{-1}\sum_{ij}Y_iY_j A_{ij}$ the other change needed in MC103 (6) is
$$
        E Z^2=2 E\operatorname{Tr}(AMAM^t)+O(V/\beta).               \tag{7}
$$
Use the exact expansion of $X_lX_kY_iY_j$ in MC101 §2. The $Y_iY_j X_l X_k$ term costs $O(VR^2)$ **before** division by $\beta^2$, by MC103 §3. Triple and quadruple bracket terms cost $O(V\beta)$ there by finite range. In two-bracket products terms without a factor $\beta$ cost $O(V\log(2R))$, which is harmless. We detail the two remaining counts.

The bracket $[X_l,Y_i]=-[X_l,X_i]+\beta M_{li}$ has derivative part only for the very same unoriented link, and that derivative acts on this link. In $[X_l,Y_i][X_k,Y_j]A_{ij}$ paired with $A_{kl}$, the order-$\beta$ terms differentiating $M$ require all four links on one plaquette. Otherwise a derivative on link $i$ or $j$ acts on $A_{ij}$, and the outer entries have two matched neighboring pairs. The second bracket product interchanges $k,l$. For an endpoint derivative on $A_{ij}$ the differentiated link starts at that endpoint and points positively. It **cannot occur on the arm ending there**. Fix the other endpoint and an anchor at scale $s\asymp1+|x_i-x_j|$. There are only $O(s)$ possible differentiated starts on its arm. The $O(s^4)$ anchors cancel their weight $s^{-4}$, and the two kernels give $O(s^{-4})$. This costs $O(\beta V\sum_s s^{-3})$ on dyadic scales.

For the mixed terms take $Y_j[X_l,Y_i]X_k$ and move $Y_j$ onto $A_{kl}$. Then $l$ is close to $i$, and $j$ occurs on an arm to $k$ or $l$, while $k$ occurs on an arm to $i$ or $j$. The choice of both arms to the opposite free starts is impossible, since each encountered positive edge starts at a strictly smaller sum of coordinates than its endpoint. If $j$ is on the arm to $l$, fix $i,l$ and the second anchor relative to $l$, giving $O(t)$ choices for $j$ at scale $t$. Then fix the first anchor relative to $i$, giving $O(s)$ choices for $k$ at scale $s$. Reverse the order if $k$ is on the arm to $i$. The anchor counts cancel their weights as above. The total costs $O(\beta V\sum_{s,t}(st)^{-1})$, finite after division by $\beta V$. Relabeling covers the other mixed terms. In both counts the edge derivative condition is necessary even when there is a further derivative on the same kernel. This proves (7).

Now $EZ=0$, $E[Z\beta H]=E\operatorname{Tr}(AM)$. The flat traces per site are $9$ and $9+O(R^{-4})$ by MC103 §5. Since $R^{-4}=O(1/\beta)$, subtracting $Z/2$ inside the variance proves (1).

## 6. Counting the radial contrasts on the actual laws

For each coupling keep a single phase as in [MC101 §§4–5](matching101.md), [MC100 §4](matching100.md) and [MA63 §§1–3](match63.md), including the Gibbs, reflection, cone and joint ergodicity inputs. Fix $b=2\lceil2\beta^{3/2}\rceil$. With $p$ the infinite-volume pressure, write
$$
 D(t)=p(\beta(1+t))+p(\beta(1-t))-2p(\beta)
                  +(c-C_0/\beta)\log(1-t^2)+t^2/\beta,\qquad D(r_m)=m^{-4}.
$$
Use $C_0$ large enough for (1) also at all shifted couplings $|t|\le1/4$. Throughout $m\ge\beta^2$. Use the centered cell $F_x=\beta\sum_{p\subset x}(h_p-E h_p)/4$ and $A_x=m^4r_m F_x$. Integration at the **same** fixed skeleton and the pressure limit give MC101 (7)–(8) with this $D$. In its (9) the modulation cost $b\sqrt\beta/m$ stays bounded, which suffices. The amplitude is polynomial and the remainder in [MC102 (7)](matching102.md) costs at most $C m^4\beta^3\exp(-c_T m/b)$. It tends to zero even after summing the dyadic suprema. Thus MC101's placement bound, MC100's analytic matching and simplicity, and the nontriviality equivalence MC102 (1), (7)–(8) all apply. This permits a one-dimensional completion.

For clarity let $W$ be the stride-$b$ density of the conditional mean of $b^{-2}\sum_{x\in B}F_x$ given the skeleton. Put $U(h)=\operatorname{avg}_{y\in[1,3/2]^4}W(hy)$, $J(h)=U(h)-U(2h)$, $h=b/m$, $Z_m=m^4r_m^2 J(h)$. Let $Z_m^*$ use MC103's root instead with this **same** block. For $I_j=[2^j\beta^2,2^{j+1}\beta^2)$ define
$$
         S=\sum_{j\ge0}\sup_{I_j} Z_m,\qquad
         S_*=\sum_{j\ge0}\sup_{I_j} Z_m^* .
$$
At every coupling of finite second differentiability of $p$ in the sense of MC102 §2 put
$$
          B_\beta=\beta(\beta^2 p''(\beta)-c)+C_0+1.
$$
Then uniformly over the admitted phases
$$
          S\le C\log(1+B_\beta),\qquad
          S_*\le C B_\beta/\log(2\beta).                            \tag{8}
$$
Indeed $B_\beta\ge1$ by (1) and convexity after the logarithmic correction. Apply MC101 (8) with $D$ to $t c_B/b^2$ on arbitrary finite real block arrays and take $t\to0$. The second order inequality gives $0\le W\le 2 B_\beta/\beta$ a.e. by the trigonometric polynomial test. For $h_j=b/(2^j\beta^2)$, $U_j=U(h_j)$, coordinate monotonicity gives $J(h)\le U_{j+1}-U_{j-1}$ on $I_j$. For the old root simply use $m^4(r_m^*)^2\le \beta/\log(2\beta)$ and telescope by parity. For the new one MC102 (3) gives $m^4r_m^2 U_{j+1}\le C$, also $m^4r_m^2\le\beta$. As in MC102 (9) the summand is at most $C\log[(\beta^{-1}+U_{j+1})/(\beta^{-1}+U_{j-1})]$. This proves (8). Both bounds hold for sums of the corresponding fixed positive-buffer returns with constants depending on the buffer and an additional exponentially small remainder, by MC102 (7).

Now add only the ordinary large equal-period mean bound $|u p'_V(u)+c|\le C/u$ of [AN34 (1)](scalar34.md) with its stated inputs. On $[X/2,3X]$ the measure $\partial^2[p(u)+(c-2C_0/X)\log u]$ is positive by (1), and the function is $O(X^{-2})$-Lipschitz by passage of the finite derivative bound. Hence the measure of $[X,2X]$ is $O(X^{-2})$. Its density controls $B_\beta\le 1+C X^3[p''(\beta)-(c-2C_0/X)/\beta^2]$ a.e., so
$$
       \int_X^{2X} B_\beta\,d\beta\le CX,\qquad
       \int_X^{2X} S_*\,d\beta\le CX/\log X,\qquad
       |\{\beta\in[X,2X]: S>K\}|\le CX e^{-c'K}.                     \tag{9}
$$
Use outer measure and upper integral if the phase choice is nonmeasurable. Singularity of pressure on a null set is allowed. Thus the old contrast collapses simultaneously at every allowed running off a set of relative length $O(1/\sqrt{\log X})$ on each dyadic interval, excluding $B_\beta>\sqrt{\log X}$. So do the old positive-buffer returns by the pointwise bound in terms of $B_\beta$, and all fixed nonempty ordered correlations by the first-factor cut of MC102 §4. This is weaker than finite logarithmic measure of the exceptional set. A discrete calibration can lie entirely in it.

## 7. A restriction on the continuum spectrum

For any running of §6 let $d\mu_F$ be the reflected spectral measure of the cell abutting the plane, in one-step energy $E$, and push $(m^4r_m)^2 d\mu_F$ forward by $E\mapsto mE$ to $d\sigma_m$. For a fixed small absolute $\eta>0$,
$$
       \int_{[1,\eta m/b]} x^{-4}\,d\sigma_m(x)\le C,\qquad
       \int_{(0,\eta m/b]} x^{-4}\,d\sigma_m(x)\le C B_\beta .       \tag{10}
$$
Only the second bound needs finite $B_\beta$. Take $k=\eta 2^{-i}$ in MC102 (6), using $h=k$ as the comparison angle in the **kernel proof** of that estimate. No normalization or pressure scale is used there, only (4)–(5) of MC102. Take $\eta$ small enough that all comparison angles are allowed. By the fine-cell multiplier there,
$$
 \int_{(k/(2b),k/b]} E^{-4}\,d\mu_F(E)
        \le C k^{-4}\mu_X((k/2,k]) \le C J(k)
$$
where $\mu_X$ is the reflected measure of the stride block. To cover $mE\ge1$ up to the indicated upper cutoff it suffices to sum those shells with $k\ge b/m$. This telescopes to at most $C U(b/m)$ by monotonicity. Multiplication by $m^4r_m^2$ gives a bounded result at **every** coupling by MC102 (3) at the actual pressure scale. For the second claim sum all shells at cost $C B_\beta/\beta$ by the density bound of §6 and use $m^4r_m^2\le\beta$. An atom at zero is excluded by MA63 at each cutoff.

In a convergent ordered completion let $C(t)$ denote the limiting single centered return at positive physical separation $t$. Then
$$
 \int_0^1 t^3 C(t)\,dt\le C',\qquad
 \int_0^\infty t^3 C(t)\,dt\le C''\liminf B_\beta,                    \tag{11}
$$
setting $B_\beta=\infty$ at exceptional couplings. Indeed truncate to the upper cutoff of (10) in the Laplace transform. Above it the contribution tends to zero at every fixed positive $t$ by the polynomial cell amplitude and $m/b\ge c'm^{1/4}$ since $m\ge\beta^2$. On $[0,1)$ the measure has uniformly bounded mass by the return at physical time one, bounded by §6. Use integer separation $\lceil tm\rceil$, then Fatou and $\int_0^\infty t^3 e^{-tx}dt=6x^{-4}$. In particular $t^4 C(t)\to0$ at zero, and also at infinity under the finite liminf hypothesis, by monotonicity and integration on $[t/2,t]$. The earlier small-$m$ Wilson control in MC100 §7 lies outside the range. No identification of the action's continuum scaling dimension enters. The same ultraviolet restriction holds at the old MC103 normalization using its own pressure bound.

## 8. Controls, source comparison and decision

* Constant raw density has zero radial difference. A nonzero normalization alone is inconclusive. A free scalar of mass $M\ge0$ has point return $\int e^{-t\omega_p}d^3p/((2\pi)^3 2\omega_p)$ with $\omega_p=\sqrt{M^2+|p|^2}$. Its fourth inverse moment is $1/(12\pi^2 M^2)$ for $M>0$, by integrating $p^2/(p^2+M^2)^{5/2}$, and infinite for $M=0$. A massless scalar pole in this return is thus excluded when $\liminf B_\beta<\infty$ by (11). But a positive mixture with squared masses $s\in(0,1)$ and mixing measure $s\,ds$ has finite fourth inverse moment and edge zero. The density $\int_0^1 s/(s+|q|^2)\,ds$ is bounded with positive radial contrast. Even full rotation invariance of this comparison would not force a gap.
* A mode at physical energy $g\downarrow0$ with squared weight $g^4$ satisfies (10) with unit cost but can dominate late normalized returns. An independent two-level factor with rate tending to zero and unobserved by every action word can produce another vacuum in a larger completion while changing the logarithm of heat by at most $\log 2$. The ordered-space simplicity statement depends on MA63 and the MC100 face controls. No claim about that larger space or the required [GA30](activation30.md) heat estimate follows.
* The loss in using (3) without the derivative condition is substantive. A sign chosen from the two plaquette components can turn their product into its absolute value. For independent centered unit normals this expectation is $2/\pi$ at every distance. Likewise (9) is an interval estimate. Smooth narrow pressure peaks as in MC103 §7 can escape a statement about a prescribed discrete sequence.

**Source comparison.** For the use of a localized squared score loss compare Søren Christensen, Jan Kallsen, Claudia Strauch and Lukas Trottner, [Projection-based filtering in high dimensions via score-based diffusions, Theorem 2.7 and proof, pp. 8–9, Lemma A.1 and proof, pp. 19–20](https://arxiv.org/pdf/2510.23197#page=19). In that lemma $E(|Y|\mid X)<\infty$ a.s., $\{X\in D\}\subset C$ and $Y1_C\in L^2$. The square loss restricted to $C$ has the ordinary conditional mean as minimizer on $D$ a.e. because the cross term there vanishes by conditioning, and the rest of the loss can be minimized separately off $D$. Their drift application uses independent initial data on the support, unit exponential time and standard normal noise. Distance from the support exceeding $\delta$ forces displacement at least $\delta$, allowing that restriction in the loss. Here the geometric restriction is an interior set of starts. More importantly the Wilson adjoint is **not** an assumed conditional mean. The mixed term and its squared norm are computed separately in (4). Their common leading trace forces the error in (5), and only then can one test against a moving multiplier. No independent sampling theorem or diffusion assumption is applied to Wilson.

Compared W10, AN34 (1), MA63, MC100–103 and GA30. Default-branch searches for Wilson susceptibility score and Wilson conditional variance and an open-PR search for Wilson susceptibility returned no hits. No priority inference. [Exact finite self-checks](match104.py) exercise the score contraction, the directed path count, strips and the scale sum. They cannot verify the thermodynamic or transfer inputs.

**Decision.** Under the stated inputs abandon the MC103 normalization for a nonzero limit along the full continuous large-coupling range. A single selected trajectory still requires direct tests. At the new normalization test (10) first against the intended short-distance behavior. For a more singular profile the entire bounded-pressure-scale strategy in (10) must change. Separately, to test collapse at this new normalization seek the next conditional variance coefficient, comparing it to $2d/\beta$ from the smooth part of AN34's mean by adding a local cubic adjoint to $Z$. Equality of the coefficients would leave less room for a separated signal. A positive contrast, common physical heat estimate, totality and uniqueness on the intended full continuum space remain open.
