# SS136. Two Wilson packets from an isolated mass without a gap in the other channels

21 December 2026 UTC. Working derivation for [MP112 §§1,4](match112.md), ordinary pure isotropic Wilson SU(2) in four dimensions, probability Haar and plaquette exponent times half trace. Use the same volume-first phases, axial reflection and transfer inputs, common refinement, [MA63](match63.md) clustering and [MC55](mass55.md) cone and spectral type as in [DP135](matching135.md). Require the row Markov representation of [PH70 §1](phase70.md) in time. In finite transfer terminology use both magnetic halves, integrated time links and actual Perron normalization. No empirical input or independent verification.

**Claim.** Keep DP135 §5 input 2, an isolated occupied mass $a>0$ in the positive-energy mass law of a centered bounded buffered mark $F$ with the raw translation modulus there. Drop input 1, the gap on the whole bounded sector. The reducing Lebesgue component of countably infinite multiplicity throughout
$$
                 E>\sqrt{4a^2+|p|^2}                                      \tag{1}
$$
still follows in the bounded completion. This includes DP135's local span and single-product conclusions as detailed below. The isolation and occupation input is open on the proposed trajectory. The estimates of §§1–3 require neither input. In particular §3 constructs a total family on the bounded completion, with rapidly decreasing commutators on an explicit dense domain.

## 1. Bounded insertions and energy restrictions

Place each bounded Euclidean mark inside a common slab $[-h,h]$ in physical time, $h>0$. Include its reflected conjugate among the allowed marks. Let $K$ denote the insertion from one face to the other on the bounded completion. Its norm is at most the mark bound. Indeed the stationary bilinear form against functions on the two endpoint rows is bounded by that constant times their second norms by Cauchy. Compress the ultraproduct of these operators to the buffered completion as in [MA51 §1](match51.md). The same argument applies here by the stated row input. At any positive gap after an insertion a bounded buffered word again gives a bounded buffered word. Since each positive transfer preserves that completion and is self-adjoint, the orthogonal part vanishes in these pairings. Consequently for increasing real centers $c_i$ with gaps $>2h$ the ordered raw expectation is exactly
$$
 \langle\Omega,K_1 e^{-(c_2-c_1-2h)H}K_2\cdots K_n\Omega\rangle .
$$
This uses the actual marks at these centers and allows arbitrary spatial translates. Face rounding is absorbed in strict gaps. The adjoint is the insertion of the reflected conjugate. A mark with its early face placed at $b>0$ gives $e^{-bH}K\Omega$.

Write $A=e^{hH}K e^{hH}$ **only between finite energy caps**. Use $A(t)=e^{-itH}A e^{itH}$. For a Schwartz function $f$ with smooth compactly supported transform $\widehat f(s)=\int f(t)e^{-its}dt$, set
$$
                     B_f=\int f(t) A(t)\,dt.                         \tag{2}
$$
From inputs of energy $\le L$ the output has energy $\le L+\sup_{s\in\operatorname{supp}\widehat f}|s|$, and on these inputs the norm is bounded by the two exponential cap costs times $\|K\|\|f\|_1$. Indeed the multiplier on output and input energies is $\widehat f(E_{out}-E_{in})$. On caps this follows first for finite spectral partitions and then by convergence of bounded evolutions in norm on compact times. Thus larger caps are consistent. All finite products below start on the vacuum or on fixed finite energies. We do not claim a bounded operator $A$ on the whole space. Real time derivatives can be taken by changing the Schwartz functions. Spatial translates use $U_x=e^{ixP}$ by conjugation.

We use a simple functional calculus estimate repeatedly. In an ordered vacuum expectation with $q$ internal energy intervals, a smooth multiplier $m(x_1,\ldots,x_q)$ of $x_j=e^{-H_j}\in[0,1]$ between the respective adjacent $K$'s costs at most
$$
                   C_q \|m\|_{C^{2q+2}}\prod_i\|K_i\| .             \tag{3}
$$
Expand $m((1+\cos\theta_j)/2)$ in a cosine series. Integration by parts gives the asserted absolute coefficient bound and every cosine gives a contraction polynomial on the corresponding interval. This applies also with extra contractions in the intervals and to multilinear expressions against bounded endpoint vectors. On bounded energies it agrees with the spectral partition definition, by uniform polynomial approximation of each term and the summable majorant. Smooth compact energy multipliers can thus be evaluated either by Fourier time integration or (3), first on caps. For the cosine construction all functions vanish near $x_j=0$ when the energy is smoothly cut off above.

## 2. Interchanging neighboring smeared insertions

In a vacuum expectation of any fixed finite number $n\ge2$ of factors (2) with fixed smears, the change on interchanging two adjacent factors at spatial distance $R$ is
$$
                               O_N((1+R)^{-N})                        \tag{4}
$$
for every $N$. Constants are uniform in the positions of **all** the marks, which have fixed bounded supports before translation. Distance here is between translation centers. The point of the proof is to handle the other marks even if they lie between the interchanged pair.

Choose a signed spatial axis with a center displacement at least $R/\sqrt3$. Split the marks into two groups by the largest empty interval between the two centers on this axis. The gap between supports is $d\ge cR$ for large $R$, since there are at most $n-2$ other marks. The constant may depend on $n$. Name the marked pair $A$ on the left, $B$ on the right. Give every mark a label $s=0,1$ according to spatial group. Place $A$ at time zero and $B$ at time $z$. Give preceding spectators real base centers $\ldots,-2D,-D$ and following spectators $D,2D,\ldots$, $D>10h+10$. Add $sz$ to every spectator center. The two possible orders are chronological at $z=b,-b$, respectively, $b=2h+1$.

**The raw strip.** At all real $z$ the expectation is a pairing across the spatial gap of two fixed groups with relative tangential time translation $z$. Thus it is holomorphic for $|\Im z|<d$, bounded by the product of the mark bounds. Indeed the spectral multiplier across any slightly smaller gap $d'$ has modulus at most $e^{-(d'-|\Im z|)H_x}$ by the cone. This fact still holds if each of the exterior base gaps $D$ is increased independently by a nonnegative integer. Count the gaps from the preceding spectators to the fictitious center zero, and from zero to the following spectators, omitting the internal interval of the pair. There are $q=n-2$ such gaps. Inserting an increase moves the more remote spectators with that gap. Only the base centers change. The bound is uniform in the increases.

**Compensating the spectators.** By common real-time invariance fix the real time of $A$ at zero in the integrals, subtracting its integration variable $u$ from all other times. Integrate each spectator against its shifted test $f_j(t+u)$. In the desired expectation its external intervals now have the multiplier
$$
 M_u(E)=\prod_{j\ {\rm spectator}}\widehat{f_j(\cdot+u)}(E_{j-1}-E_j)
           \prod_{k\ {\rm exterior}}e^{2hE_k} .
$$
Here $E_j$ denotes the energy immediately after the indicated slot in order from the bra to the ket, with endpoint energies zero. The two energies abutting the pair are among the exterior variables whenever there is a spectator on that side. Otherwise use zero. This convention assigns the two half compensations in each external interval, including the half on the pair. The spectral support is bounded independently of $u$ by walking from the two vacuum ends through the spectators. All derivatives of fixed order grow at most polynomially in $|u|$.

For the exterior gaps put $\delta_k=s_{next}-s_{prev}$ using label **zero** at the fictitious center on either side. For $|\Re z|\le b$, form
$$
               m_{u,z}(x)= M_u(E)\prod_k e^{(D-2h+\delta_k z)E_k},
                  \qquad E_k=-\log x_k.                            \tag{5}
$$
This is smooth up to the boundary by the energy cutoff and entire in $z$. At $\Re z=b$ the compensated raw expression leaves the middle factor
$$
             K_A e^{-(z-2h)H} K_B e^{zE_{right}},
$$
and at $\Re z=-b$ it leaves
$$
              e^{-zE_{left}} K_B e^{-(-z-2h)H} K_A.
$$
These formulas multiply $M_u$. For example the gap to the following spectator in the first order uses $D+\delta_k z-z$, and the gap from the preceding spectator in the second order uses $D+\delta_k z+z$. These are exactly the two chronological expressions for the formal centered insertions at $0,z$, including their endpoint translations. This check is important when the spectators are on the same spatial side.

**An actual holomorphic function.** Replace (5) by its tensor Bernstein polynomial of degree $J$ in each variable. Expand in ordinary powers of $x_k$. Each monomial is realized by the integer increases of the base gaps in the raw strip. Use the entire coefficients of the polynomial and the corresponding raw expectations to form $C(z)$. Throughout $|\Re z|\le b, |\Im z|\le d/2$, it is bounded by $C_0 3^{qJ}$, by the binomial expansion and bounded values of (5). For $q=0$ take the original raw expression.

On the two vertical sides (3) gives errors $O_N(d^{-N})$ from the corresponding chronological expressions if $|u|\le d^{1/2}$ and $J$ is a sufficiently large fixed power of $1+d$, depending on $N$. Indeed the Bernstein error in $C^k$ is at most $C_k J^{-1/2}\|m\|_{C^{k+1}}$ for fixed $q$. Differentiating the binomial sum replaces samples by scaled forward differences, averages of derivatives on cells of size $k/J$ with prefactor $1+O_k(1/J)$. The remaining binomial sampling has mean absolute displacement $O_k(J^{-1/2})$ by its variance. Apply successively in the coordinates. Derivatives of (5) on the rectangle cost only powers of $1+d$ because its energy support is fixed. The actual exterior propagators in the raw formula are contractions on the two sides, so (3) applies to the polynomial error without differentiating them. The chronological values themselves are uniformly bounded there by the fixed exterior caps, the middle contraction and the spectator first norms, independently of imaginary displacements.

Consequently $C(z)$ is bounded by a fixed constant on the narrower rectangle $|\Im z|\le d/4$. To see this apply the maximum principle to $\log|C|$ after subtracting a constant and
$$
            C_1(1+J)\cos(\alpha\Re z)
                    \cosh(\alpha\Im z)/\cosh(\alpha d/2),
                 \qquad \alpha=\pi/(4b).
$$
This harmonic majorant costs $o(1)$ on the narrower rectangle. Using the polynomial coefficient bound directly against a Schwartz tail would fail.

Integrate $C(z)f_B(u+z/i)$ up the two vertical sides to heights $\pm d/4$. The horizontal pieces cost $O_N(d^{-N})$ by the preceding bound and rapid decay on each fixed imaginary strip, from Fourier inversion by parts. Replace the sides by their chronological formulas and extend them to infinite height with the same error. These two integrals divided by $i$ give the two desired smeared orders at fixed $u$. Indeed on finite middle energy caps shift the contour back to $\Re z=0$ using the entire bounded-energy formula. The band of $B$ then makes the middle cap redundant beyond a fixed value, since the energy on its other side was bounded. On the original vertical sides remove the cap by the strict middle delay and dominated convergence. Finally integrate against $f_A(u)$, restoring $|u|>d^{1/2}$ at rapid cost by the capped operator bounds in §1. This proves (4).

## 3. Two consequences before any particle assumption

Call a smear positive if its energy transfer support is compact in $(0,\infty)$. Thus $B_f^*\Omega=0$. Taking adjoints in (2) uses the reflected conjugate mark and conjugate test. All estimates below allow different fixed positive smears.

First, (4) implies
$$
        \|[B_1(x),B_2(y)]\Omega\|=O_N((1+|x-y|)^{-N}).             \tag{6}
$$
Here parentheses denote **spatial** translates only. Expand the squared norm, interchanging just the two ket factors in each relevant term. Arbitrarily high powers in (4) absorb the square root. The same holds for common real-time translates by invariance.

Second consider
$$
 \langle B_1(x) B_2(y)\Omega,B_3(x') B_4(y')\Omega\rangle
   -\langle B_1(x)\Omega,B_3(x')\Omega\rangle
      \langle B_2(y)\Omega,B_4(y')\Omega\rangle .                   \tag{7}
$$
Assume each of $x,x'$ is at least $ct$ to the left of each of $y,y'$ on the first axis and that all four positions have norm $\le Ct$, for fixed $c,C>0$ and $t\ge1$. Put $r=\max(|x-x'|,|y-y'|)$. Then (7) is $O_N((1+r)^{-N})$. Indeed choose the annihilator at the bra endpoint of the longer displacement and move it all the way to the right. Every crossed distance in this move is at least $\min(r,ct)$, and the final term vanishes. Do the same in the separated pairing. No bound on connected four-point functions at short separation was assumed.

For fixed displacements $x'-x,y'-y$, (7) tends to zero **uniformly** as $t\to\infty$ in this geometry. Use (4) to order the two left factors together, preserving the internal order in each pair. In the three internal intervals the vacuum expression has smooth multiplier
$$
       \prod_{j=1}^4 \widehat f_j(E_{j-1}-E_j)
                \prod_{k=1}^3 e^{2hE_k},\qquad E_0=E_4=0 ,
$$
using the appropriate adjoints. Its support is bounded in the internal energies. Approximate it to any fixed tolerance by a polynomial in $e^{-E_k}$ via (3), first extracting $e^{-D_0\sum_k E_k}$ for a fixed $D_0>0$. The raw expression for each monomial is now four marks with positive fixed Euclidean gaps. Apply the axial cluster estimate of [DP135 (3)](matching135.md) to the two spatial groups. For fixed displacements the group sizes are bounded at fixed polynomial degree. Replacing the separating interval by the vacuum amounts to putting $E_2=0$ in the multiplier, with the same approximation accuracy by (3). The resulting two factors are precisely the two disconnected pairings. Send $t$ to infinity before removing the tolerance. This proves the assertion. In fact no rate of clustering besides decay for fixed bounded groups is needed here.

**Totality without a spectral assumption.** Take all bounded slab marks and all smears in (2), allowing both transfer signs and zero. Their finite products on $\Omega$, including the identity, span an invariant dense domain $\mathcal D$ of bounded-energy vectors in the bounded completion. Indeed for each original buffered word $e^{-bH}K\Omega$ choose $\widehat f_L$ smooth compactly supported, equal to $e^{-(b+h)E}$ times a smooth cutoff tending to one for $E\ge0$, with cutoffs between zero and one. Then $B_{f_L}\Omega\to e^{-bH}K\Omega$ by dominated convergence. This can also be done after imposing any smooth compact output energy filter. The operators on $\mathcal D$ are closable since their adjoints contain the indicated reflected smears there. If working first with raw-continuous marks take the translation averages of [MS116 §2](matched116.md), dense in reflected norm. For each $v\in\mathcal D$ the squared commutator argument of (6), now with the additional factors of $v$ on both ends, gives
$$
        \|[B_f(x), B_g(y)]v\|\le C_{v,f,g,N}(1+|x-y|)^{-N}
          \quad(N>0).                                               \tag{7a}
$$
The smears can use different marks. Constants for fixed products are uniform in all spectator positions. The calibrated motion therefore occurs in this closure. This is decay for energy-filtered insertions, without an exact spacelike commutation assertion. No density in the extra rare sector of the full raw second-norm completion has been shown.

## 4. A two-packet isometry

Now use the occupied isolated mass $a$ of the first paragraph. Write $w(k)=\sqrt{a^2+|k|^2}$, and let $\rho$ be the momentum law of the original $[F]$ on this shell. It is equivalent to Lebesgue measure by MC55 (1). For rational $c$ use
$$
        D_c=\{(k,l): k_1/w(k)<c<l_1/w(l)\}.
$$
In sufficiently small momentum boxes choose a positive smear with transform one on the shell there and zero on all other support of $[F]$ over that box. Isolation permits this by continuity, including when there are other masses below $a$. The mark in (2) is $F$ repositioned into $[-h,h]$. If its original early face was $b_0>0$, then $[F]=e^{-b_0H}K_F\Omega$. Hence in this box $B_f\Omega$ is the original shell vector multiplied by $e^{(b_0+h)w(k)}$. Absorb the reciprocal in the test below.

For $g$ smooth compactly supported in such a box put $g_t(k)=e^{itw(k)}e^{-(b_0+h)w(k)}g(k)$ and form
$$
     C_t(g)=\int \check g_t(x) e^{-itH}B_f(x)e^{itH}\,d^3x,
     \qquad g_t(k)=\int \check g_t(x)e^{ix\cdot k}d^3x .
$$
These are bounded maps on every fixed energy cap. Their vacuum vectors are independent of $t$ and equal to the test $g$ times the original shell vector. In particular $\dot C_t(g)\Omega=0$. The derivative acts by differentiating the wave or the real-time translate of the smeared operator. Both terms have fixed compact energy-transfer bounds.

For two boxes whose product has closure in $D_c$, the packets are separated in the first coordinate by a fixed multiple of $t$ except for tails of first norm $O_N(t^{-N})$. More precisely the retained $x/t$ lie in fixed small neighborhoods of $\nabla w$ on the corresponding compact supports. Their norms are bounded and their first components lie strictly on the indicated sides of $c$. Off these sets integration by parts with the gradient of $tw(k)-k\cdot x$ divided by $i$ times its squared norm gives rapid decay in $t+|x|$ by the strict gradient lower bound there. Each transform and its derivative have first norm $O((1+t)^3)$ by the trivial bound on the retained region. By (6) and the fixed energy caps,
$$
 \Big\|\frac{d}{dt} C_t(g)C_t(j)\Omega\Big\|
           =\|[\dot C_t(g), C_t(j)]\Omega\|=O_N(t^{-N}) .
$$
Thus the norm limit $Z(g\otimes j)$ exists. No common lower gap entered this derivative estimate.

For two such products using the same $c$, substitute (7) into their inner product, discarding the rapid tails. At fixed displacements $u=x'-x,v=y'-y$ the integral of the absolute packet weights over $x,y$ is bounded independently of $u,v,t$ by Cauchy and Plancherel, since the wave phases have modulus one. The uniform limit and integrable majorant from §3 now remove (7) by dominated convergence in six variables. Restoring tails in the two disconnected terms gives precisely
$$
         \langle Z(g\otimes j),Z(g'\otimes j')\rangle
            =\langle g,g'\rangle_\rho\langle j,j'\rangle_\rho .      \tag{8}
$$
Thus finite sums give a well-defined isometry extending to $L^2(D_c,\rho\otimes\rho)$ by density. Patch choices cause no ambiguity. Spatial translations intertwine by construction with total momentum $k+l$. Acting by $e^{-isH}$ replaces $t$ by $t+s$ and the tests by $e^{-isw}$ times themselves. This gives energy $w(k)+w(l)$. Hence the range reduces translations. We have constructed an isometry for each $c$, without prescribing identifications between distinct $c$.

## 5. Where the component lies

Use the last coordinate argument of [DP135 §5](matching135.md). At fixed $p=k+l$, varying $k_1$ differentiates total energy by $k_1/w(k)-l_1/w(l)<0$ on $D_c$. Every point of (1) is reached for some $c$ by taking $k=p/2-r e_1$, $l=p/2+r e_1$ with $r>0$. Countably many charts with fixed small open two-dimensional fiber boxes suffice. On disjoint successive base differences take one chart at a time. Equivalence of the measure to Lebesgue in those coordinates gives the asserted infinite-multiplicity component. Orthogonality across base differences follows from the joint spectral projections.

For clarity, this component lies in the fixed bounded span of DP135 (8) without needing a bound on any real-time operator outside caps. At each fixed $t$ retain the separated part of the packet integral in §4. Before the common unitary, each integrand is a product $B_f(x)B_{f'}(y)\Omega$. Its two interval energies are the output energy and the energy between the two insertions. The multiplier, including the half compensations, is smooth and compactly supported in these two energies. Use (3) with the output interval paired against a unit vector, extracting $e^{-D_0(E_{out}+E_{middle})}$ first with $D_0>b_0$. Thus the integrand is in the closed span of
$$
        e^{-i_0 H} K_F(x)e^{-i_1H}K_F(y)\Omega,\qquad i_0,i_1\ge D_0 .
$$
These are ordinary future products with the **left mark earlier**, at any indicated delays. Their first-coordinate separation exceeds $2W$ for large $t$. DP135 §5's continuation from (8) contains all these products and their common translations. The omitted tails vanish in norm as $t\to\infty$. This gives inclusion of the isometric ranges. The same separate analyticity argument in the final subsection of DP135 §5 now yields one bounded product with an absolutely continuous component equivalent to Lebesgue on (1). In particular the assertion about a single product retains its raw continuity and diagonal reflection inputs.

## 6. Controls, sources and remaining tests

* On two independent sectors, a massive free scalar and a massless free scalar, a mark restricted to the first sector sees no second-sector modes. For instance take a real smooth compactly supported test in a future box with nonzero projection on the massive shell. The sine of the smeared massive field is bounded. Its one-particle component is nonzero by the Gaussian identity $E[X\sin X]=E[X^2]e^{-E[X^2]/2}$ and linear Gaussian regression. Its other odd Wick powers have masses at least $3a$ in the free Fock representation since sums of future mass-$a$ vectors have mass at least the number of vectors times $a$. Thus a whole-space gap is genuinely different from the remaining hypothesis. Omitting the massless factor leaves the gapped control. Both have (1) already by free pair addition. Neither demonstrates interactions.
* A hidden orthogonal sector untouched by all the marks is outside the density argument in §3. Even a mode with gap tending to zero there would leave its conclusions on the generated space intact. The physical matching and exclusion of such extra directions remain separate. Within the bounded completion (7a) covers every finite product on its stated domain. It gives no norm estimate uniform over all bounded-energy unit vectors. The route to a gap from this result would still need information on low energies of the generating marks. To drop isolation in §4 one must control the derivative on off-shell weight. Even a second sharp frequency $w'$ in the same window contributes a term proportional to $|w-w'|$ with no decay in $t$. Motion of the MP112 witness gives no atom by itself.
* Compared the branch index, MA51 §§1–3, MS116, MP112, DP135 and the primary scattering arguments. In particular MA51 uses exterior words in opposite orthants and a zero-width limit. Here the slab has fixed width, and the calculation with the fictitious center compensates any spectator layout. Main code and open PR searches for Euclidean Haag Ruelle, commute Wilson transfer and Bernstein commutator returned no matching argument in the inspected results. The crossover and October recovery PR descriptions concern other claims.
* Wojciech Dybalski, [Haag-Ruelle scattering theory in presence of massless particles, pp. 1–2](https://arxiv.org/pdf/hep-th/0412226#page=2), starts from “a net” of local algebras and targets stable massive particles with additional massless excitations. Sven Bachmann, Wojciech Dybalski and Pieter Naaijkens, [Theorem 4.8, (4.28)–(4.30)](https://arxiv.org/pdf/1412.2970#page=18), use “disjoint velocity supports” and commute derivatives in the construction of their scattering states. We use that strategy. The essential replacement estimates here are (4) and (7) for the Euclidean slab insertions. No locality or regularity theorem about their other models is used.
* [Finite diagnostics](match136.py) test the two temporal orders and spectator locations through seven slots by exact path exponents, the binomial coefficient cost and bias, velocity thresholds and the harmonic majorant. Holding the spectator offsets fixed in (5) fails 1,404 of the 3,450 tested interval identities. These checks give no Wilson asymptotic estimate. In reviewing the proof, test particularly the order of removing the middle cap, the use of the two exterior energies on opposite sides of (5), and the two sequential limits in (7).
