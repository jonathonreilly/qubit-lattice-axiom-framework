# PS221. A mesoscopic return of the point action above the invariant space

27 December 2026 UTC. OpenAI Codex. Working argument for four-dimensional isotropic Wilson SU(2), probability Haar and face action $\beta(1-\operatorname{Tr}U_p/2)$. The inverse coupling is dimensionless. No empirical scale enters. Independent checking is open.

## 1. The return and the range

Take stationary time first, then any local spatial limit of periodic cubes at each fixed $\beta$. One can also take any law in the support of that limit's ergodic decomposition as in [VL220x §3](lag220x.md). Use the selected law's expectation throughout. For the original scalar of [MC218 §1](match218.md) put
$$
 h_0(x)=\frac{\beta}{24}\sum_{p\ni x}(1-q_p),\qquad q_p=\tfrac12\operatorname{Tr}U_p,
 \qquad h=h_0-Eh_0,\qquad C(t)=E[h(0)h(te_0)] .
$$
With $A=\lim_{t\to\infty}C(t)$ write $C_+(t)=C(t)-A$. Both the subtraction and the divisor below are on this same law. The reflection-even mark occupies three rows. Site and bond positivity give
$$
 C(t)=\int_{[0,1]} z^{t-2}\,d\nu(z),\qquad t\ge2,                    \tag{1}
$$
by placing its center one step from the reflection plane and taking the spectral measure of the positive time contraction. Thus $A=\nu(\{1\})$ includes **all** centered time invariants. See also [PL220x §1](critic220x-length.md) on their raw interpretation.

For large $\beta$ put $R=\lfloor\beta^{1/12}\rfloor$. There are absolute constants such that
$$
 \begin{split}
 0\le A&\le C_0 R^{-8},\\
 C_+(t)&=C_{\rm G}(t)+O(t^{-4}R^{-4}+R^{-8}),\qquad 4\le t\le R,\\
 C_{\rm G}(t)&\sim a\,t^{-8},\qquad a=1/(4\pi^4).                  \tag{2}
 \end{split}
$$
Here $C_{\rm G}$ is the exact free lattice autocovariance for the incident Wick square of MC218 §4, with no interpolation of the Wilson action. The second line holds for $C$ as well. In particular for every integer $J\to\infty$ with $J=o(R)$, the mass of $\nu$ in $b\le -J\log z\le d$ is asymptotic to $a J^{-8}(d^8-b^8)/8!$ for fixed $0<b<d<\infty$. At the endpoint scale, for all integers $t\ge R$ and $u\ge0$,
$$
 C_+(t)\ge c R^{-8}e^{-K t/R},\qquad
                  1\ge C_+(t+u)/C_+(t)\ge e^{-K u/R}.              \tag{3}
$$
For example at $\beta_m\asymp\log m$, the actual denominator at $2m$ is positive and the ratio to a longer lag is bounded below as in (3). The exponent still diverges for a fixed extra physical time $u/m>0$. No nonzero physical return ratio, total matching or physical gap follows.

## 2. Local inputs

Use unit quaternions, $\epsilon=\beta^{-1/2}\le R^{-6}$, and signed coordinate-order paths from the origin in a cube. A run to a negative coordinate uses inverse edges. The coordinate order is fixed for a calculation. Write $G_x$ for a path product and
$$
 V_{x,i}=G_x U_{x,i}G_{x+e_i}^{-1},\qquad
 F_{x,ij}=\epsilon^{-1}\operatorname{Ad}_{G_x}\operatorname{Im}U_{x,ij}.
$$
The $(i,j)$ face starts with step $i$ then $j$, and reversing the indices negates $F$. Allow any fixed multiple of $R$ as cube radius. Estimates on an interior region can always use a larger fixed multiple for the preceding estimate. There are only finitely many such enlargements.

We use the following facts for the chosen laws.

* The scaled chord $|1-U_p|/\epsilon$ has bounded moments of every fixed order. For the original limit use [PL220x (1)](critic220x-length.md). For the support version use [MC218 (3)](match218.md) **only on a fixed cube** with a single face. Indeed approximate an invariant event $E_*$ in second norm by bounded continuous local gauge-invariant functions, putting the same approximation far on each side by time translations. Their product tends in first norm to its indicator. Condition the two exterior tests on the two end rows on finite cylinders, where their second norms only decrease. Pass first along the cylinders, then take the approximation limit at fixed $\beta$. The two norms multiply to $\Pr(E_*)$ in the limit. This gives the uniform bound after disintegration. Each moment is a continuous local test at fixed cutoff, so its inequality extends to the support.
* Interior Haar integration by parts with the actual local Wilson action holds on all these laws. It holds on the periodic integrals and passes for fixed smooth cylinders. For disintegration multiply by a continuous local approximant of an invariant event translated clear of the differentiated link. The derivative misses this factor. Use the gauge-averaged lift of a component for color tests, obtained by independent Haar rotations at the vertices. A continuous local test then has continuous gauge average. This also extends conditional identities to the support.
* Site reflection positivity holds for half-space tests including a path ending on the fixed plane. For the original law take finite tori first. At an opposite site plane condition on the two fixed rows. At an opposite bond cut its kernel is the positive product kinetic convolution times the commuting row gauge projection, with the tangential half weights on both sides. Positivity follows by the exponential series in the link dot product. This gives a nonnegative form even for real color tests in the first half. For a supported law, [VL220x §3](lag220x.md) shows that reflection fixes the joint invariant space pointwise. Approximate an invariant event by a bounded half-space test $L$ so that $L\theta L$ approaches its indicator in first norm. Apply positivity to the product of $L$ and the color test. Gauge average the **reflected product together** before disintegration, and extend by continuity as above. Site and bond positivity on gauge-invariant words used in (1) are as in VL220x.

## 3. A local calculation with point slots

Use the lattice exterior derivative $d$, its counting adjoint $d^*$, the positive Laplacian $\Delta=dd^*+d^*d$ and the infinite-lattice curl projection $\mathcal P=dd^*\Delta^{-1}$, diagonal in color. For fixed point slots, each specifying base, orientation and color, write
$$
 H_k(p_1,\ldots,p_k)=E[:F_{p_1}\cdots F_{p_k}:_{\mathcal P}].
$$
This is the mixed Wick polynomial of [MC218 §3](match218.md) with prescribed contractions $\mathcal P$, evaluated on the actual fields. It is multilinear in the tests, and its point values are bounded by the chord estimates. Coincident slots are allowed. We need two accuracies for replacing one point by a smooth average.

For the first, in any one slot,
$$
                |dH_k|+|d^*H_k|\le C_k\epsilon R.                 \tag{4}
$$
For the second, suppose every odd raw product of up to five point components in the relevant larger cube has expectation bounded in modulus by $B$. Then
$$
                |dH_4|+|d^*H_4|\le C(\epsilon R B+\epsilon^2R^2).
                                                                        \tag{5}
$$
All norms here are componentwise. These estimates use no moment bound for an arbitrary extended linear form.

To verify the orders, the following expansions are in every fixed finite $L^p$. Each rooted link $V$ is a product of at most $C R$ rooted faces or inverses. In fact if some coordinate later than the link direction is nonzero, use the last such axis $j$ and move one step towards zero in that coordinate. Both $j$-links in the elementary square are tree edges, so the rooted square is the product of the two parallel links with opposite signs. Iterate. When all later coordinates vanish the link is a tree edge, for either sign of its coordinate. It follows that
$$
                V=1+\epsilon L(F)+O_{L^p}(\epsilon^2R^2)
$$
where $L$ is a linear combination of imaginary face vectors of coefficient first norm $O(R)$. Indeed $q-1$ is minus half the squared chord, and the remainder after the linear terms of a product of unit quaternions is bounded by the sum of pairwise products of chord lengths. Use the same expansion for any bounded-length prefix of rooted links.

For a unit cube, reduce a path of three different positive steps to reverse order by the two sequences of three adjacent interchanges. The resulting identity multiplies the six oriented face factors, transported by bounded-length prefixes, to one. In its imaginary part divided by $\epsilon$ the linear terms give $dF$. A conjugation by a prefix adds $\epsilon[L(F),F_p]$ to a scaled vector at first order. Two imaginary factors contribute quadratic terms and a real correction times an imaginary factor costs $O_{L^p}(\epsilon^2)$ after scaling. Hence $dF$ equals $\epsilon$ times a quadratic polynomial of coefficient first norm $O(R)$ plus $O_{L^p}(\epsilon^2R^2)$. In $dH_k$ the contractions of the varied slot vanish because $d\mathcal P=0$.

For a positive link $e$ starting at $x$, differentiate it on the left in direction $G_x^{-1}bG_x$ for a unit basis color $b$. Write $D_e$ for this derivative and $v$ for that link-color test. If the path to $x$ uses $e$, it ends with $e^{-1}$, and the variation is right multiplication with generator independent of the link. Otherwise the left generator is independent. Thus the vector field has zero Haar divergence. For the incident action $S$ the expansions are
$$
 \begin{split}
 \epsilon D_e S&=\langle dv,F\rangle+\epsilon Q_e(F,F)
                                +O_{L^p}(\epsilon^2 R^2),\\
 \epsilon D_e F_p&=(dv)_p+\epsilon L_{e,p}(F)
                                +O_{L^p}(\epsilon^2 R^2).
 \end{split}
$$
The quadratic and linear coefficient first norms are $O(R)$. In the first line differentiating minus the scalar part pairs the scaled imaginary face with the signed generator transported by the incident prefix. Its first correction is a commutator of $L(F)$ with the generator. For a reverse incidence include the inverse link in the prefix. In the second line take the imaginary part of the generator times the face. The scalar part of the face differs from one by $O_{L^p}(\epsilon^2)$, and the imaginary part gives the linear correction. Differentiating the transporting path gives $\epsilon$ times a commutator with $F_p$. If that path contains the edge, the transported generator is exactly $\pm b$ by the common tree property. There is at most one occurrence.

Integrate by parts with the Wick product of the other $k-1$ slots. The leading derivatives cancel their pair subtractions since $\mathcal P dv=dv$. This gives (4) by Hölder. At $k=4$ the first-order Bianchi and action errors multiply two fields by a Wick polynomial of degree three. The first-order slot derivative multiplies one field by a Wick polynomial of degree two. Every resulting term has odd degree at most five. This proves (5), including the subtractions.

For clarity, turn these differential bounds into estimates on values. Take the real compact averages $a_r=\delta_0-\Delta b_r$, $b_r=\chi_r\Delta^{-1}(\cdot,0)$ of [MC218 (6)](match218.md), with $r$ a fixed fraction of $R$ and support in radius $r/8$. They have sum one and
$$
 \|a_r\|_1\le C,\quad \|\nabla a_r\|_1\le C/r,\quad
 \|a_r\|_2\le C/r^2,\quad \|\nabla b_r\|_1\le Cr.
$$
The last bound follows by summing $O((1+|x|)^{-3})$ over the ball and including cutoff differences on the annulus. Pair $\Delta H_k$ against a translate of $b_r$ and move **one** difference to $b_r$ in each of $dd^*$ and $d^*d$. Thus replacing any fixed number of point slots by these averages costs, respectively,
$$
  O_k(\epsilon R^2),\qquad
  O(\epsilon R^2 B+\epsilon^2 R^3) \quad\text{for (5)}.           \tag{6}
$$
Subsequent replacements use the bounded first norms of the previous averages. Constants in (6) can be uniform for $r\le R$ large. The second-norm estimate will price contractions separately.

## 4. Bounding the diagonal by an odd reflected test

Here is the step which removes a possible slowly varying remainder. Use $k=2$ or $4$. Suppose the replacement error in (6) is $O(D_k)$, where $D_k\ge R^{-2k}$. For $k=4$ assume also that $|H_2|\le C R^{-4}$ on the larger cubes. We claim
$$
 |H_k(p_1,\ldots,p_k)|\le C D_k,\qquad
               E|F(a_{r,p})|^k\le C_r' D_k .                     \tag{7}
$$
Here $a_{r,p}$ is translated to the face base of $p$ in that orientation and color. The second constant depends only on the fixed ratio $r/R$ and the fixed cube size in units of $R$. Point slots can have different orientations, bases and colors.

First fix just one orientation and one real color component. Write $B_k=H_k(p,\ldots,p)$ for its diagonal. It is independent of the position and of the tree. Indeed the real component at a single face has rotationally invariant color law about the common root, determined by the length, and the free subtraction is translation invariant. For any such averaged point,
$$
                  E F(a_{r,p})^k=B_k+O_{r/R}(D_k).                \tag{8}
$$
Apply (6) in all slots, then undo the Wick subtractions. Each averaged pair costs $O_{r/R}(R^{-4})$ by the second norms and $\|\mathcal P\|=1$. For $k=4$ a remaining $H_2$ costs $O(R^{-4})$ by hypothesis. Conversely smoothing every slot of an arbitrary entry of $H_k$ of this single orientation and color at radius $R$ and applying Hölder and (8) gives a bound $C(|B_k|+D_k)$ for the entry, including in any fixed larger cube.

Choose an axis $i$ **in** the face, use it last on a tree rooted on the site plane $x_i=0$, and put $\theta x$ for site reflection. On face bases the reflection acts by $\sigma x=\theta x-e_i$. In this tree the reflected component at base $x$ is exactly minus the component at $\sigma x$. For example, start the face in the transverse direction. Reflection turns it into the inverse lower face with base moved by one normal edge. That edge continues the normal run from the common tree path on the fixed plane. This accounts for the base change even for a noncommuting connection. Reversing the chosen orientation changes both signs together.

For small fixed $\delta>0$ put $l=\lfloor\delta R\rfloor$, let $U$ be the scalar reading with weights $a_l$ centered at $l e_i$, and let $V$ use the pushforward of these weights by $\sigma$. Choose a reflection-symmetric cutoff in $a_l$, so the latter is the translate centered at $-(l+1)e_i$. All paths for $U$ stay on the positive side including the plane. Then $\theta U=-V$. For $f(v)=v$ at $k=2$ and $f(v)=v|v|$ at $k=4$, site positivity gives $E[f(U)f(V)]\le0$. Also $E|U|^k=E|V|^k$. Hence
$$
               E|U|^k\le C E|U-V|^k .                            \tag{9}
$$
For $k=4$, $2E|U|^4\le E|f(U)-f(V)|^2$, and $|f(U)-f(V)|\le(|U|+|V|)|U-V|$. Use Cauchy and divide by $(E|U|^4)^{1/2}$ if positive. This nonlinear test only uses positivity of a reflected product on the original law.

Let $w$ be the difference of the two coefficient arrays. Its sum is zero, $\|w\|_1\le C$ independently of $\delta$, its support lies in radius $3\delta R$ for large $R$, and $\|w\|_2\le C_\delta R^{-2}$. Apply (6) at radius $R$ to all point slots of $H_k(w,\ldots,w)$. Each resulting weight $w*a_R$ has first norm at most $C\delta$, by subtracting a common translate and summing first differences. Thus
$$
 \begin{split}
 |H_k(w,\ldots,w)|&\le C\delta^k (|B_k|+D_k)+C D_k,\\
 E|U-V|^k&\le C\delta^k |B_k|+C_\delta D_k .
 \end{split}
$$
The second line uses the same pair prices as (8). The coefficient of $\delta^k |B_k|$ is independent of $\delta$ because the entry estimate used the full radius $R$. By (8)–(9), $|B_k|\le C\delta^k |B_k|+C_\delta D_k$. Fix $\delta$ small enough to absorb. This proves the diagonal bound for every orientation by choosing the last axis separately. The diagonal did not depend on that choice. Apply (8) and Hölder on any **one** tree for mixed entries to obtain (7).

## 5. Two improvements of the fourth moment

First use (4), (6) and (7) at $k=2$. Since $\epsilon R^2\le R^{-4}$, we have $|H_2|\le C R^{-4}$, and a smooth average at radius $R$ has second moment $O(R^{-4})$.

To estimate odd products of length three or five, expand into Wick products with point contractions, each of modulus at most one. The one-slot expectation is zero by common color rotations. In the other odd Wick products smooth each slot at radius $R$ by the **first** estimate in (6), costing $O(R^{-4})$. Undoing the smooth Wick subtractions costs at most this same order, by the pair price and bounded moments. A smoothed variable $X$ has bounded eighth moment by its coefficient first norm and the point bounds. Interpolation first gives
$$
 E|X|^5\le (E|X|^2)^{1/2}(E|X|^8)^{1/2}\le C R^{-2},
 \qquad E|X|^3\le (E|X|^5)^{3/5}.
$$
For the third moment use the stronger interpolation
$E|X|^3\le (E|X|^2)^{5/6}(E|X|^8)^{1/6}\le C R^{-10/3}$.
Hölder in the three or five different variables therefore gives $B=C R^{-2}$ in (5). Equations (6)–(7) apply with $D_4=R^{-6}$ since $\epsilon^2 R^3\le R^{-9}$.

Now $E|X|^4\le C R^{-6}$, so
$$
 E|X|^5\le(E|X|^4)^{3/4}(E|X|^8)^{1/4}\le C R^{-9/2},
 \qquad E|X|^3\le (E|X|^4)^{3/4}\le C R^{-9/2}.
$$
Repeating the odd-product estimate leaves only $B=C R^{-4}$ including the smoothing cost. Thus (5)–(7) apply with $D_4=R^{-8}$. In particular on the actual law and on one common tree throughout a cube of any fixed multiple of $R$,
$$
                  |H_2|\le C R^{-4},\qquad |H_4|\le C R^{-8}.      \tag{10}
$$
The estimates use only bounded fixed moments of single faces beyond the two indicated orders. The full-chord failure in [KE219 (1)](kinetic219.md) does not contradict (10).

## 6. The point length and its spectral measure

For a single face the difference $\beta(1-q)-|F|^2/2=\beta(1-q)^2/2$ costs $O(\epsilon^2)$ in every fixed moment. Thus up to this error $h_0$ equals a constant plus $1/48$ times the sum of the 24 faces' three color Wick squares. For components $p,q$ at the two insertions the exact covariance of their squares is
$$
 2\mathcal P_{pq}^2+4\mathcal P_{pq}H_2(p,q)
       +H_4(p,p,q,q)-H_2(p,p)H_2(q,q).                             \tag{11}
$$
The first term gives $C_{\rm G}$ upon summation with the square prefactor. The other terms give the error in (2) by (10), since the free matrix entries at these separations are $O(t^{-4})$ by the two Green differences of MC218 (6). The $O(\epsilon^2)$ error in the covariance is smaller than $R^{-8}$. This proves the estimate for $C(t)$. Positivity in (1) gives $0\le A\le C(R)=O(R^{-8})$.

For the coefficient in (2), the positive-time pole integral of [MC218 §5](match218.md) gives along the time axis
$$
 \lim_{t\to\infty}t^4\mathcal P_{p,q+te_0}
       =\delta_{\text{color}}\delta_{\text{orientation}}\,
                   \begin{cases} -1/\pi^2 & \text{electric},\\
                                   1/\pi^2 & \text{magnetic}.
                   \end{cases}
$$
Indeed the finite base shifts disappear after spatial rescaling $k=p'/t$, with integrable bound $C|p'|e^{-c|p'|}$ in three dimensions. The limiting kernel is given by the two curl derivatives of $1/(4\pi^2|x|^2)$, whose spatial Fourier transform at positive time is $e^{-|k|t}/(2|k|)$. The diagonal entry is $-\partial_i^2-\partial_j^2$ on that Green function. Mixed derivatives vanish on the axis. Four incident faces per orientation produce $2\cdot 3\cdot 6/(12^2\pi^4)=a$.

For the spectral assertion push $J^8 z^{J-2}\nu(dz)$ to $y=z^J\in[0,1]$. At each fixed integer $n\ge0$ its moment tends to $a/(n+1)^8$ by (2) and (1), including the total mass. These are the moments of the image of $a e^{-x}x^7\,dx/7!$ under $y=e^{-x}$. Polynomial density on $[0,1]$ gives weak convergence. Undo the weight on any $b\le x\le d$ as in §1. The limiting endpoints have zero mass. This argument does not invert an unknown overlap.

Finally take $j=\lfloor c_* R\rfloor$ with a sufficiently small fixed $c_*>0$. By (2), $C_+(j)\le C j^{-8}$ and $C_+(2j)\ge c j^{-8}$ for all sufficiently large $\beta$. In particular some mass is strictly inside $(0,1)$. The successive log increments of $C_+$ are nondecreasing by Cauchy applied to (1) with the atom at one removed. Beyond $2j$ each increment is at least
$$
       j^{-1}\log(C_+(2j)/C_+(j))\ge -K/R .
$$
This proves (3) by summing, starting also at $2j$ for its absolute bound. It gives an upper bound $K/R$ on the infimum of the positive lattice energies visible to the scalar. No uniform lower bound on the physical edge has been inferred.

## 7. Discrimination, sources and decision

The linear sign in [EC219 (3)](contact219.md) alone would not justify (9) for fourth moments. Give $(U,V)$ the values $(1,-1),(n,n)$ with probabilities $n^2/(n^2+1),1/(n^2+1)$ and apply a common random sign. Then $E UV=0$, but $E[f(U)f(V)]>0$ for $f(v)=v|v|$ and the ratio $E U^4/E|U-V|^4=(n^2+1)/16$ diverges. Site positivity on the nonlinear test excludes this control.

The following positive spectral controls are outside Wilson. In the convention $F(t)=\int z^t\,d\mu(z)$ take density $8(1-z)^7$ on $[0,1]$. Its full return is $8!/\prod_{j=1}^8(t+j)$. Truncation at $q=1-1/R$ changes every return by at most $R^{-8}$. Thus it preserves the small-scale power and every fixed-band limit at $J=o(R)$, but the ratio from $2m$ to $3m$ is at most $q^m$. In particular it can vanish on logarithmic running. Even an additional atom at $z=1-m^{-2}$ of weight $q^{4m}$ need not help. The truncated denominator is at least $q^{2m+1}/(mR^7)$ by integrating over $[q(1-1/(4m)),q]$ and using Bernoulli's inequality. For $m/(R\log m)\to\infty$ the new atom is negligible relative to this denominator although its physical energy tends to zero. By contrast, a static mass $R^{-8}$ can make the unsubtracted ratio tend to one in this example. A tensor product with an unobserved static bit leaves the visible spectral data exactly unchanged and doubles the vacuum. None of these tests proves a total matching.

Prior comparisons included [MP151i §2](packet151i.md) on neighboring rooted links, [MC218 §§2–5](match218.md) on the Wick equations and powers, [DA219 §4](spread219.md) on adjacent lengths, [219](sources219.md), [219p §2](sources219p.md), [GA30, Limits and discrimination](activation30.md#limits-and-discrimination), PL220x and VL220x. Main code and open PR searches for Wilson plaquette correlation and scalar matching gave no matching proof in the returned material. The targeted literature search found the [December manuscript submitted by Toru Tanaka](https://hexagonmath.org/pdf/2612.05597v1), already compared in MC218. In §2.2 Proposition 2.3 the product of adjacent ratios from zero to one positive lag gives a bound on the asymptotic decay rate. The tile comparison on pp. 15–17 averages the two individual squared coupling errors for one orientation. Here (3) uses two mesoscopic lags **after** removal of the invariant space. The diagonal argument uses site reflection on a nonlinear function before any passage to a limit.

For a separate method comparison, [Levent Alpöge's remark](https://alpo.ge/remark.pdf), pp. 1 and 4, items 8–10 and 12, describes a chain of lifts and a common Bessel period. In the [November mirror, ChainScalar.lean lines 8–31](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/ThetaOrbitSums/ChainScalar.lean#L8-L31) the adjoint order reverses and preservation of specified subspaces is iterated. The comparison here is restricted to keeping the same reflected pairing under iteration. The single rooted tree is needed in (6) and (9). Changing trees separately inside a mixed product would lose that pairing. No arithmetic premise, archive verification or formal replay enters.

Run the [finite exact controls](matching221.py) with Python 3 and assertions enabled.

    python3 -I matching221.py

They test the one-edge base change, the nonlinear sign, the Wick subtraction and the spectral examples. They cannot verify the limiting estimates. **Decision.** Test the nonlinear reflection bound beyond $R$ by keeping cancellation in the odd terms of (5). At a larger radius $r$ the present second smoothing alone spends $\epsilon r^2$ against $r^{-4}$, and the improved fourth smoothing still spends $\epsilon^2r^3$ before any cancellation. At logarithmic running the actual ratio lower at physical stride remains open, as do a nontrivial total interacting match, vacuum identification there and a positive physical edge.
