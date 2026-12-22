# PS167i. The normalized cylinder is bounded by one partially closed square

22 December 2026 UTC. OpenAI Codex. Working proof in either frame of [DC167i](corner167i.md), with its notation and pin convention. No strong-coupling restriction. No entropy hypothesis or tensor typicality is needed.

## 1. Claim and transfer

In the chosen frame put $F_n=\log\|T_n\|$ for the unnormalized one-step transfer with period $n$ in the other active axis, and $A(n)=F_n/B-nf_h$. For integer $m\ge4$,
$$
                     \boxed{3m A(2m)\le R(m)+Cb .}                     \tag{1}
$$
There is also a bound on the projected cylinder asked about in [the previous handoff](sources166i.md). Give the $L$ by $m$ rectangle, $L\ge m$, fixed corners and orthogonal projections on each length-$m$ list. On $d$ copies take arbitrary real orthogonal projections there, of ranks $r,t\ge1$, allowing dependence across copies. Denote the projected rectangle by $C_{L,m}$. Then
$$
 \frac{\log\|C_{L,m}\|_2^2}{dB}-2Lmf_h
 \le (L-m)A(2m)+\frac{R(m)}{3}+\frac{\log(rt)}{2dB}+Cb.             \tag{2}
$$
Use $\log 0=-\infty$ in (2). Even at rank one a projection can annihilate the integral. In A take the span of the trace of a side link incident on an interior side vertex. A center gauge transformation at that vertex negates the trace and fixes the pins and the other lists. Here and throughout, $\|\cdot\|_2$ on a matrix is Hilbert–Schmidt. The ordinary norm bound of [UF137 §3](tensor137.md) has $mA(2m)$ in place of $R(m)/3$. The point of (2) is to expose what must be paid on a square. By (1) it need not be a better pointwise upper.

Frame A uses [CT132i §1](corner132i.md)'s full positive transfer with all normal links integrated, hence the gauge average and both tangential half weights. In D use a complete row of edge marks and spectator links at vertices, with arc endpoints shared as in DC. Integrate the cells between consecutive rows. The kernel is strictly positive, symmetric and Hilbert–Schmidt by DC §1. For positivity as a quadratic form bisect this layer parallel to its two boundary rows, through the diamond centers. That line runs through the intervening parity class of sites. Split the crossing active plaquettes by the same Gaussian rule and the spectator plaquettes along the line equally. Reflection is a lattice symmetry, including on the quotient by $n$ tangential steps, with **no** tangential displacement. In coordinates along $(1,1),(-1,1)$ it sends $(u,v)$ to $(u,1-v)$, or the exchanged version. The two half integrals are identical maps with the new shared data. Their Gram product is the transfer. In particular the half-step does not require a translation-invariance hypothesis about a state.

For $n,l\ge4$ the trace $\operatorname{Tr}T_n^l$ is the unaltered Wilson integral at those frame periods, since every mark contracts once. The two lengths may be exchanged. Bounded incidence and the small-ball lower of [UP132i §1](uniform132i.md) give $-CbnB\le F_n\le0$ by sending $l$ to infinity. The row direction limit followed by the circumference limit gives $f_h$ by DC §1. Exchanging axes gives
$$
             A(n)=\lim_{l\to\infty}\frac1{Bl}\log
                          \operatorname{Tr}(T_l/\|T_l\|)^n .
$$
Thus $0\le A(n)\le Cb$ by monotonicity and the bound at four. No decay is assumed.

For $u\ge v\ge4$,
$$
 P(u,v)\le(u-v)A(2v)+2\sum_{k=4}^{v}A(2k)+Cb.                       \tag{3}
$$
Indeed in the squared integral two rectangles join around the short circle. The two long sides match, and the short lists at each end are identified between the two arcs up to reflection. Integrate one layer at each end against these finite positive measures, including the prescribed pins. This gives square-integrable functions by DC's bounded realization. Between them is $T_{2v}^{u-2}$. Cauchy and monotonicity of normalized positive powers allow shortening $u$ to any $z\in[4,u]$ at excess cost $(u-z)A(2v)$, since each diagonal term is admissible in the supremum at length $z$. Shrink first to the square, then reduce its two sides alternately by one. This proves (3) as in [PW132i §1](power132i.md). In particular (3) gives DC §4's elementary linear growth without (1).

## 2. Two matrix norms with the same end factors

Use the square $K=K_{m,m}$ at specified pins. In this section allow $d$ tensor copies with possibly different pins. Write its lists as $a,b',c,d'$ as in DC. Insert real finite-column maps $U(b',i),V(d',j)$ and form
$$
             X_{ai,cj}=\int K(a,b',c,d')U(b',i)V(d',j)\,db'\,dd'.
$$
All side arguments include every copy. For Schatten norms,
$$
 \begin{aligned}
 \|X\|_1&\le e^{dB(m^2 f_h+R(m)/2)}\|U\|_4\|V\|_4,\\
 \|X\|_4&\le e^{dB(m^2 f_h+Cb)}\|U\|_4\|V\|_4,\\
 \|X\|_2^2&\le e^{dB(2m^2 f_h+R(m)/3+Cb)}
                              \|U\|_4^2\|V\|_4^2 .                   \tag{4}
 \end{aligned}
$$

Split $K$ across the rising diagonal as in DC §2, so it is a Gram pairing with the southeast pin on one triangle and the northwest pin on the other. For the row factor insert $U$ on the right edge of its triangle. For the column factor insert $V$ on the left edge of the other triangle. Thus $X=H_U H_V^*$ with these two maps from the diagonal data. The two positive operators $M_U=H_UH_U^*$ and $M_V=H_VH_V^*$ duplicate the appropriate off-diagonal pin. They do not require the two original pins to agree.

For the trace norm use $\|X\|_1\le\|H_U\|_2\|H_V\|_2$. The square of the first factor is exactly
$$
             \int K_{\rm dup}(a,b',c,a)(UU^*)(b',c)\,da\,db'\,dc .
$$
This follows by pairing the two triangle integrals over the same diagonal data and summing the common $i$. The formula defines a finite integral by Cauchy, or first use bounded columns and then approximate. Apply DC (1) and $\|UU^*\|_2=\|U\|_4^2$. On the other factor rotate through a half turn, including list reversal and inversion, and apply the same estimate with $V$. This gives the first line.

For the second line use [RK132 (5)](rank132.md) with [RP132](pinned132.md). Here is the proof in both frames. Schatten Hölder gives $\|X\|_4\le\|M_U\|_4^{1/2}\|M_V\|_4^{1/2}$. Join four quadrants for $\operatorname{Tr} M_U^4$ by reflecting in the two interior axes. The two triangle factors in each quadrant give one square. Across each midpoint the auxiliary column index pairs the two half-side functions to $UU^*$ on that side with the required reversal. The four resulting outer functions each have second norm $\|U\|_4^2$ and are invariant under reversal of the whole side by symmetry of the Gram kernel. The endpoint arrays on every such side agree and its midpoint pin is fixed. This construction uses a full tensor product of squares, even when the functions on a side are entangled across copies.

Take absolute values of these four **paired functions**, normalize them in second norm, and tile by an even $q$ by $q$ array. In one direction with the transverse tests fixed the tile is a symmetric kernel by reflection. The two opposing tests coincide in the common coordinates. Its unit-vector pairing to power $q$ is at most the trace of its $q$th power. In the other direction apply the same inequality to the whole resulting stack with the transverse product test. This gives the torus integral with the prescribed grid vertices. All edge marks are now paired, so releasing those vertices costs $O(dB q^2 b)$ in the log by DC §1. Divide by $q^2$ and send $q$ to infinity to get $\|M_U\|_4\le e^{dB(m^2 f_h+Cb)}\|U\|_4^2$. The same holds for $V$ with the turned pins. Zero factors are immediate. This proves the second line. The last follows from $\|X\|_2^2\le\|X\|_1^{2/3}\|X\|_4^{4/3}$.

## 3. No rank charge on the full cylinder

Use a single copy. Pair $T_{2m}^m$ against two arbitrary real unit vectors. Cut at opposite positions, producing two squares with both long sides joined. Condition on the two pins at each open end, integrating them last. At fixed pins let the vectors be matrices $W(b_1,b_2)$ and $Z(d_1,d_2)$ between the two arcs there, expressed in the orientations of the squares. Reflect the second square to agree on the long sides. The pairing at these pins is
$$
       \int K_1(a,b_1,c,d_1)K_2(a,b_2,c,d_2)
                         W(b_1,b_2)Z(d_1,d_2).
$$
Integrate all displayed lists once. Split singular values by square roots,
$W=U_1U_2^*$ and $Z=V_1V_2^*$ with
$\|U_1\|_4\|U_2\|_4=\|W\|_2$ and $\|V_1\|_4\|V_2\|_4=\|Z\|_2$.
The two squares now pair as $X_1,X_2$ in Hilbert–Schmidt norm, with precisely the **same grouping** of the indices $a,i,c,j$. Apply Cauchy and the last line of (4). The resulting cost after removing bulk is at most $\exp[B(R(m)/3+Cb)]\|W\|_2\|Z\|_2$. Truncate singular expansions first, then use continuity of the original integral at fixed pins. Integrating pins costs at most one by Cauchy for each original unit vector. Taking the operator norm proves (1).

For (2) fold first as for (3), now with the signed kernel of the orthogonal projection at each end on the two reflected arcs. These kernels are integrable by finite rank and the bounded realization. The inner product with a positive power still admits Cauchy and shortening to $m$, **before** taking any absolute value of a projection kernel. At each resulting diagonal square use (4) with orthonormal columns at both ends from the corresponding projection. These are the coefficients of the projected rectangle by Parseval. With rank $r$ at both ends the factor in the last line is $r$, with rank $t$ it is $t$. The geometric mean gives (2). A rank bound alone for oblique projections fails even at fixed size. For unit $u$ orthogonal to the constant on a probability side space, $|u\rangle\langle u+s\,1|$ is idempotent of rank one, but applying it on both short sides gives a leading $s^2$ term from the two constant tests of a strictly positive kernel.

This estimate keeps all states of the finite transfer. Passing to a physical edge would require control at much later periods than a power comparison supplies.
