# PF106. What winding products add to a prediction on changing Wilson corridors

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, period106. Same-family working proof, independent verification open. No empirical or framework input.

On the normalized four-dimensional Wilson SU(2) law, a long ordered product of **nonlinearly averaged transverse sections** adds little to the best prediction of a slow signal from any retained part of the relative section data. The bound holds through changes of corridor at successive redraws and at arbitrarily small signal mass. It allows all the flags of a shifted spatial redraw defined below. A separate estimate uses the actual nonerased interiors too. A prediction from the relative data alone remains possible.

Use [RE105](row105.md)'s finite spatial side $n\ge8$, $\beta\ge2$, probability Haar, plaquette cost $\beta(1-\operatorname{ReTr} U_p/2)$, infinite time first, stationary row $X=X_0$ and positive normalized transition $P$. Write $\mathcal E(f)=\langle f,(1-P)f\rangle$. Include both neighboring rows and the temporal rails in the probability space. Given these and the other links, selected row links have exactly the conditional Wilson density since both Perron factors are then fixed.

## 1. A transverse section and an ordered product

Use one spatial direction. A section consists of $k_i$ parallel positive links at one longitudinal coordinate $i$, e.g. one link at each point of a transverse $b\times b$ square. Transport each link to common source and target frames using transverse links and call the resulting matrices $M_a$. Choose the transverse paths in advance. In the target slice use paths along a spanning forest of the nearest-neighbor graph on this section, extended to a common root when necessary. Factor
$$
 R_i=M_1,\qquad M_a=B_a R_i,\qquad B_1=1 .
$$
This is product Haar in $R_i$ and the other $B_a$ before inserting the density. Different sections must use disjoint longitudinal links. Their transverse paths may be shared. Let $Z$ contain all $B_a$ and every unselected raw link, including the neighboring rows and rails. One can use additional exterior times.

For a single product select $m$ sections with distinct longitudinal coordinates. A factor can be any measurable SU(2) function of the transported section satisfying $L((M_a h)_a)=L((M_a)_a)h$, hence $L=A_i R_i$ with $A_i$ known given $Z$. Use each selected rotation exactly once in its product. Interposed SU(2) matrices fixed given $Z$, inverses of factors and arbitrary ordering are allowed. In particular take the quaternion normalization of a nonzero real weighted sum of transported links, using $M_1$ on zero, with weights determined by relative shapes. This includes the SU(2) version of one projected average over a link and its spatial staples with tree transports. With consistent frames and covariant coefficients a closed product gives gauge-invariant character tests. The estimates allow even noninvariant functions of the product. They do not include arbitrary repeated smearing.

Take $M$ such products $Y=(Y_1,\ldots,Y_M)$, no section reused. Sections from **different** products may interact in the same face. In each product, conditional on $Z$ and all rotations from other products, its rotations are independent. No face contains longitudinal links at different longitudinal coordinates. For the density $p_i$ of one remaining rotation on the unit three-sphere,
$$
 \int |\nabla\log p_i|^2p_i=-\int(\Delta\log p_i)p_i\le K_i=18\beta k_i .                 \tag{1}
$$
The equality is integration by parts. A face with just one selected link of this section contributes at most $3\beta$ to $-\Delta\log p_i$, by the linear coordinate eigenvalue. A face with two contributes at most $8\beta$. Indeed up to constants and cyclic shifts its half trace is $\operatorname{Re}(A R_i B R_i^{-1})$, a constant plus a matrix coefficient of the adjoint rotation with absolute value of the nonconstant part at most one. The eigenvalue is eight, also obtained by differentiating along the three unit imaginary quaternion directions twice and summing. On the forest edges the transported target-side link is identity and this term is constant. If $h$ transverse adjacencies include $t$ forest edges the price in units of $\beta$ is at most $3(6k_i-2h)+8(h-t)\le18k_i$. In each connected component of size $s\ge2$, $h_{\rm comp}\le2s\le4(s-1)$ since the transverse degree is at most four. Isolated vertices contribute no pairs. Without the forest convention $24\beta k_i$ always works.

For the unitary irreducible $D_d$ of dimension $d\ge2$ put $u(R)=\operatorname{Re}\langle v,D_d(R)w\rangle$ for unit vectors. Then $-\Delta u=(d^2-1)u$ and $|\nabla u|^2\le(d-1)^2(1-u^2)$. Indeed the symmetric power of degree $d-1$ has infinitesimal weights $i(d-1-2j)$, $0\le j<d$, along any unit direction. The negative sum of the three generator squares is scalar by invariance and its trace gives the eigenvalue. For any unit direction the derivative vector is real-orthogonal to $D_d(R)w$ and has norm at most $d-1$. Project $v$ to that orthogonal complement and take the supremum over directions. Hence by (1),
$$
 (d^2-1)|E u|\le \sqrt{K_i}(d-1)\sqrt{1-(Eu)^2},
 \qquad \|E D_d(R_i)\|_{\rm op}\le (1+(d+1)^2/K_i)^{-1/2}.                \tag{2}
$$
The first inequality integrates the Laplacian against $p_i$ and uses Cauchy. The second chooses the phase for the matrix entry. Both hold without centrality.

Thus the conditional product density relative to probability Haar is within
$$
 \epsilon_j=\sum_{d\ge2} d^2\prod_{i\in j}(1+(d+1)^2/K_i)^{-1/2}                 \tag{3}
$$
of one uniformly, by multiplying the Fourier matrices and summing as in [BL27 §2](independent27.md). Use the estimate when $\epsilon_j<1$. For $K_i\le K$, $K\ge1$, $m\ge 4\lceil K\rceil$, one has
$\epsilon_j\le C(1+9/K)^{-(m-4\lceil K\rceil)/2}$.
Indeed Bernoulli's inequality on the reserved factors gives the summable majorant $d^2/(1+(d+1)^2)^2$. In particular $\epsilon_j\le C'e^{-c m/K}$. Different counts per product are allowed. For a bare path the same argument selects any within-path face-independent links, conditioning on all others. No within-path loss on a straight line is needed even beside another line.

## 2. The common Haar comparison costs squared errors

Write $\nu$ for product probability Haar. Conditional on $Z=z$, the joint density $q_z$ of $Y$ obeys
$$
 \int q_z^{-1}d\nu\le B=\prod_{j=1}^M(1-\epsilon_j^2)^{-1},\qquad
 \rho^2=1-B^{-1}\le\sum_j\epsilon_j^2 .                               \tag{4}
$$
Indeed conditional on previous products each next density $a$ still lies in $[1-\epsilon_j,1+\epsilon_j]$, by averaging the fixed-other-rotations estimate. Since $1/a\le(2-a)/(1-\epsilon_j^2)$, its Haar integral costs at most $(1-\epsilon_j^2)^{-1}$. Integrate reciprocals in reverse order. This uses one actual joint law. The products need not be independent. The same reasoning allows coefficients chosen using $Z$ and earlier products in a fixed order, as long as those earlier products use no future rotations.

Let $S$ be **any** subrecord of $Z$. For $f=f(S,Y)$ put $c(S)=\int f(S,y)d\nu(y)$. Subtracting the conditional mean inside Cauchy against $1-1/q_Z$ gives
$$
 |E[f\mid Z]-c(S)|^2\le (B-1)\operatorname{Var}(f\mid Z).
$$
All quantities exist in $L^2$ at each finite cutoff for square-integrable $f$ by the uniform positive lower density. Taking conditional variance about the best $S$-measurable constant and using total variance yields
$$
 E\operatorname{Var}(E[f\mid Z]\mid S)\le \rho^2 E\operatorname{Var}(f\mid S).
                                                                  \tag{5}
$$
By duality the same contraction holds from $Z$ to $(S,Y)$ after subtracting the $S$-projection. For $S$ constant, events in $Y$ and in $Z$ of equal mass $p>0$ thus have directed relative escape at least $(1-p)(1-\rho)$. This includes an arbitrary second decoder on disjoint raw data. Independent private seeds can be adjoined on the respective sides. If the location itself encodes the exterior, displaying it counts as side information.

Compared with [BL27D](independent27-dense.md), the gain is a square-root count for normalized $L^2$ tests, no simultaneous link allocation between products, and the nonlinear transverse factors in (1)–(3). The earlier uniform *joint density* estimate is a stronger metric. The improvement to (5) cannot simply be used in that metric. For bare straight products one can also insert BL27's Bessel error in (4). On that estimate $M=e^{D\beta+o(\beta)}$ bare products of length $\lceil A\beta^2\rceil$ suffice for (5) to vanish when $A>2D$, versus $A>4D$ for BL27D's sufficient uniform comparison. All products here must use the specified disjoint links.

## 3. Changes of prediction during redraws

For any full row function $F$, use $Q=E[F\mid Z]$. Since $X_1\subset Z$,
$\|F-Q\|_2^2\le\|F\|_2^2-\|PF\|_2^2\le2\mathcal E(F)$.
Apply (5) by duality to $Q$ and bound the orthogonal error by its norm. Then
$$
 \boxed{\quad
 \|E[F\mid S,Y]-E[F\mid S]\|_2\le
 \rho\|F-E[F\mid S]\|_2+\sqrt{2\mathcal E(F)} .\quad}                       \tag{6}
$$
This concerns the optimal predictions of the **same** function of the whole row. For a centered unit vector with spectrum in $[e^{-aH},1]$ one may **replace** the second term by $\sqrt{1-e^{-2aH}}$ by the preceding sharper bound, even after any prior wait and renormalization.

Use [PS105 (4)](period105.md)'s rare success $I$, $p=EI>0$, escape $\phi$, separation $N$, and smoothed $F$ with $\|F\|_2^2\le p$, $\mathcal E(F)\le p\phi/N$. At each of $T$ stationary row updates evaluate the difference in (6), denoted $G_h$, for a prescribed possibly different $S_h,Y_h$ on the current row and its fresh continuation. Independent schedules can be conditioned on. By stationary marginals before selection, squaring (6), summing, and dividing by $p$,
$$
 \Pr\{\max_{h\le T}|G_h|>u\mid I=1\}
 \le u^{-2}\left(2\sum_h\rho_h^2+4T\phi/N\right).                   \tag{7}
$$
No disjointness between times of the scan is required. With $T=O(N)$, $\phi\to0$, a uniform $m$-section lower bound and at most $M$ products per step, the right side tends to zero for fixed $u>0$ if $m/(K\log(2MT))\to\infty$. For example one winding product of length $n$ per step allows $b=o(\sqrt{n/(\beta\log(2T))})$. For a single reading drop the time cost. A decoder choosing which of a fixed family of products to use after seeing their values is covered by giving it the entire tuple, subject to disjointness within the tuple. Arbitrary selection of the tests in (7) after inspecting the state is not justified.

## 4. Include the flags of the next shift

Here is a smooth variant of [RE105](row105.md) for disjoint closed side-two cubes, as in a single color of [RU105](wrap105.md). Its erased law still uses only spatial faces. The hard cutoff in RE105 has a jump and (1) cannot simply be applied after conditioning on its flags.

Orient the six interior links out of the center and write them $g u_i$ with $u_1=1$. This is product Haar on $g,u_2,\ldots,u_6$. In one cube let $z$ be the RE105 exterior, $S_0(u)$ its spatial scaled action including closed wall faces and $A_z(gu)$ that action plus the twelve incident temporal face costs. Set $C_0=81$ and write
$$
 Q_z(v)=\int e^{-A_z(gv)}dg,\quad
 D_0=\int e^{-C_0 S_0(u)}du,\quad
 H_z=\iint e^{-C_0(S_0(u)+A_z(gu))}\,du\,dg ,
 \qquad e_z(v)=\frac{H_z}{2 D_0}e^{-C_0 S_0(v)}.                     \tag{8}
$$
These are unnormalized. One has $e_z(v)\le Q_z(v)/2$. To see this, the twelve spatial faces through the center have chords $|u_i W_{ij}-u_j|$ with wall transports $W_{ij}$ for perpendicular neighbors. Each of the five other directions has a path of length at most two from direction one. Telescoping the two paths for $u,v$ and using the squared triangle inequality gives
$\beta\sum_i |u_i-v_i|^2\le40(S_0(u)+S_0(v))$.
Each temporal half squared chord for $gv$ is at most twice its old value plus $|u_i-v_i|^2$. Thus $A_z(gv)\le C_0(S_0(v)+A_z(gu))$. Integrate in $g$ and then against $e^{-C_0 S_0(u)}du/D_0$. This proves the claim.

On the raw path draw each erasure with probability $e_z(v)/Q_z(v)$, independently given the path. Integrating the center gauges gives precisely the split (8). Given walls, flags, and nonerased quotient links, the erased quotient laws are independent $e^{-C_0 S_0(v)}dv/D_0$, even if also given $z$. The gauge argument of RE105 restores uniform center gauges after dropping $z$, since the rule is invariant when the adjacent rails transform too. Thus RE105 (3)–(4) apply unchanged to this scan.

On $A_z(gv)\le t$ the erasure probability is at least $\lambda_t>0$ independent of $\beta,n,z$. In fact $Q_z(v)\le C\beta^{-3/2}$ by a single temporal chord at the anchor and $D_0\le C\beta^{-15/2}$ by integrating leaves of a five-edge spanning tree of the spatial chords. These bounds follow from Haar ball volume comparable to $r^3$ for chord radius $0<r\le1$ and Gaussian integration. In $H_z$, integrate each of the six raw links within $\beta^{-1/2}$ of its exhibited value. Each face has at most two such links so its new scaled cost is at most twice the original plus four. Hence $H_z\ge c_t\beta^{-9}$, enough for the ratio. The candidate coins in RE105 and RU105 can therefore be used with $\lambda_t$ and correspondingly changed trial counts. This proof needs neither a hard cap nor a supremum over gauges.

Now include **all flags** of this next placement in $Z$, allowing them also in $S$. The likelihood in each cube is $l=e_z(v)/Q_z(v)$ or $1-l$. On any one section rotation,
$$
 |\nabla\log l|\le C\beta,\qquad
 |\Delta\log l|+|\Delta\log(1-l)|\le C\beta^2 .                     \tag{9}
$$
Indeed each log integral in (8) has first derivative equal to the averaged derivative of the exponent and second derivative equal to the averaged second derivative plus a variance. All face words and their first two derivatives are bounded by absolute constants before scaling, including the fixed six-link quotient transformation. The transverse frames are held fixed under the rotation. For the complement use $0<l\le1/2$ and differentiate. A closed cube depends only on the indicated local links and rails. At most $k_i$ boxes of this color touch a section. Select within each product longitudinal indices of cyclic distance at least three so no likelihood factor touches two of its rotations. The conditional density is the original Wilson density times these actual likelihoods, with the normalization constant. Thus (1)–(7) hold with $K_i=C\beta^2 k_i$. For a winding average one can use every third section, dropping a last section if necessary at the cyclic join, and put skipped links in $Z$, losing only a constant in length. This includes the upcoming flags, without assuming they are independent of the current field. It does not automatically give nonerased raw interiors at selected sections.

## 5. Retain even the nonerased interiors on the shifted grid

For one update (8) write $D$ for the complete RE105 record of walls, flags and nonerased quotient links. Consider $M$ ordered products, each crossing $r$ prescribed distinct stars of this color, **one** selected longitudinal link per star and no star assigned twice. Each selected link appears exactly once as itself or its inverse in its own product. Other factors may use the remaining row links but no selected ones. For example choose centers at intervals three along a winding line, omitting an end center if necessary for periodic separation. Let $S$ be any subrecord of $D$ containing the flags, possibly the entire record. There are constants $c,C>0$ independent of the coupling, side and signal mass such that for PS105's $F$,
$$
 \boxed{\quad \|E[F\mid S,Y]-E[F\mid S]\|_2^2
 \le C p\left(M e^{-c r/\beta}+\phi/N\right).\quad}                \tag{10}
$$
This bounds the predictive gain from supplementing even a partial record with products through the actually redrawn sites. For $S=D$ the comparison also follows directly from RE105 (3). The point is that such a conclusion does not follow by monotonicity for a coarser $S$.

Indeed fix $t=10^6$, $\lambda=\lambda_t$ of §4. Let $U$ denote failure of $A_z\le t$ on at least half the prescribed stars of some product before seeing flags. By [RU105 §2](wrap105.md) the simultaneous exterior norm bound is at most
$\delta=M 2^r\exp[(62\cdot48-t/12)\lceil r/2\rceil]$
by disjointness of their weakened faces. As there,
$E[F^2{\bf1}_U]\le2p\delta+12p\phi/N$.
On $U^c$ at least $r/2$ stars per product have independent conditional erasure probabilities at least $\lambda$. Given the raw path, a lower binomial tail bounds the chance of fewer than $\lambda r/4$ erasures by $e^{-\lambda r/16}$ per product. Let $G$ mean every product has at least $\lambda r/4$ erasures. Consequently
$$
 E[F^2{\bf1}_{G^c}]\le (2\delta+M e^{-\lambda r/16})p+12p\phi/N .    \tag{11}
$$
The coefficient of $\phi/N$ is paid once.

Given $D$, also reveal every raw row link except the selected ones in erased stars. Call this enlarged record $Z'$. Given $D$, the erased **raw** stars have independent spatial densities proportional to $e^{-C_0 S_0}$ by §4. Thus unrevealed links are conditionally independent with (1) bounded by $12 C_0\beta$, from four linear spatial faces. On $G$ apply (3)–(5) on each $S$-fiber with $\rho^2\le C M e^{-c r/\beta}$, using the trivial bound by one for small $r/\beta$. Here the available indices are known from flags. The other factors including any unerased selected links are fixed given $Z'$. Use $Q'=E[F\mid Z']$ as in (6), now with
$\|F-Q'\|_2^2\le E\operatorname{Var}(F\mid D)\le2\mathcal E(F)$
by RE105 (3). On $G^c$ the squared projection gain integrates to at most (11) since $G\in S$. This proves (10). In particular over $T$ successive prescribed changes as in (7), divide the sum of (10) by $pu^2$. The gain vanishes simultaneously for $T=O(N)$, $\phi\to0$ and $r/(\beta\log(2MT))\to\infty$. Products and the subrecord may vary at every step. Taking the forthcoming flags at the current configuration uses the true two-sided continuation and posterior rule. Substituting a prior weight or an independent replica would change the experiment.

## 6. Adverse tests, replication and decision

The common reference in (4) is essential. A fair hidden sign $X$ with $M$ conditionally independent signs of means $\epsilon X$ has squared correlation with their sum $M\epsilon^2/(1+(M-1)\epsilon^2)$. Thus (4)'s square-root count for correlation is of the correct general order given only the section error hypotheses. A claim of count-free contraction is false there. Repeating the **same** sign gives no gain. Even for one independent Haar matrix $Y$, the pair $(Y,XY)$ with $X=\pm1$ central reveals $X$ exactly. Thus two products reusing rotations with different corrections cannot be processed by (4) on the strength of their individual bounds. A readout of all microscopic shapes and all intermediate transports is not one product.

For a separate slow comparison take an independent hidden bit with probability $p$ and transition $P_*=\Pi+e^{-aE}(1-\Pi)$, $\Pi$ the stationary refresh. Adjoin fresh Haar products independent of this bit on every row. For $S$ revealing the bit all gains in (6) are zero, for fixed $E>0$ and for $E\downarrow0$. At $aj\to D>0$ the respective returns are $e^{-DE}$ for fixed energy and one in the vanishing-energy limit. The massless Maxwell control in [BL27 §4](independent27.md) already passes bare long-loop erasure. Neither example supplies a Wilson gap. [CW105](critic105.md) uses whole strings of contractible readings and its own spatial interaction. The derivative and star split above use the ordinary spatial faces, but do not rule out a decoder using only relative shapes or a changing correction inferred from all the intermediate rotations.

One conditional experiment needs the stationary row, the fresh two-sided continuation and the true integrals in (8). There is one posterior Bernoulli draw per star. An erased raw star can be sampled by product Haar rejection from $e^{-C_0S_0}$ with expected proposals at most $e^{72 C_0\beta}$, using at most 36 spatial faces, each of cost at most $2\beta$. This does not supply an efficient vacuum or conditional-mean oracle. A scan costs $T$ such transitions. A full independent repetition selected at the original success costs $1/p$ initial trials on average. For relative error $\xi$ on a positive conditional failure probability $v$ at failure level $\eta$, $\lceil1/(v\eta\xi^2)\rceil$ independent selected experiments suffice by Bernoulli variance, assuming the tests themselves evaluable. For $h$ fresh conditional samples of the products with one shared exterior, (4) costs $B^h$ by independence given that exterior. Reusing a single sample does not make this law. Nor does this sampling bound replace the actual predictor by an empirical fit.

**Next test.** Compare predictors from the relative transverse data themselves at two disjoint shifted placements. For a decoder built from several products through the same sections, first control the relative products after keeping one overall rotation. The $(Y,XY)$ example excludes counting the same microscopic rotations twice. A positive lower bound on the full scan change, a physical gap, nontrivial total matching and vacuum uniqueness remain open.

## 7. Sources and scope of the analogy

Read [the prior notes](sources105-slow.md), [PS105 §6](period105.md), [the earlier source record](reading-alpoge.md), RE105, RU105, CW105 and BL27/D at 595b260be. Searches of default-branch code and open PRs for winding corridors, smeared products, Fisher information with holonomy and thin graph with Wilson did not identify this estimate. No priority claim. Barry Simon and Laurence Yaffe's [perimeter paper](https://doi.org/10.1016/0370-2693(82)90815-2) was located by abstract only. Sourav Chatterjee's [Lemmas 12.2–12.3](https://arxiv.org/pdf/2006.16229#page=32) condition on a straight side, with one-representation norm loss from density bounds. See also Rajan Gupta, David Daniel and Jeffrey Grandy [eq. (3.1)](https://arxiv.org/pdf/hep-lat/9304009#page=5) for the APE projected average with four spatial staples, there for SU(3). The argument uses neither their numerical findings nor an asymptotic smearing assumption.

* Levent Alpöge with Claude, [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1, 3 n. 4, 4 items 8–10, 12, 14–16. Iterated lifts between definite unitary groups at length of order $\sqrt X$ seek multiplicity. Norm, level and divisibility costs, a common Bessel period via seesaw and averaging across characters are distinct requirements. In the [November mirror][nov], Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 127–185, the valuation induction requires in particular integral preservation, local lower bounds, intertwining and a duplicate-free list. A complementary product commutes to the input. The selected list incurs a negative prime-power correction.
* Under Development/AbelianVarietyTheory/Proofs in that mirror, DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 15–43 passes the translate into the test under double-step and last-step laws. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 uses tower existence, bottom and two rung inputs and even length at least two. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 uses module, rapid decay, local finiteness, period and family laws. The expansion uses one coefficient list across the index sum, distinct $c_I c_I$ and $c_V c_K c_K$ factors, and vanishing at every shifted argument.
* Separately, Alpöge, an anonymous collaborator and Claude, [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M40988.lean 12–16 defines the integrated fourth-power cutoff. M29208 18–39 requires nonnegative shares totaling at most one, one outside finitely many primes, and defines full and displaced finite comparisons. M56340 18–35 uses five arithmetic inputs and a parameter package for the $C\ell^{2c+8}/m$ price. M62381 21–49 adds the scale input and uses $m=\lceil\sqrt x\rceil$ and $\delta<1/2$ to absorb logarithms. M98999 12–109 uses $0<\delta\le1/2$, nonnegativity and separate $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ charges. M13249 24–37 assembles the implications. Both mirrors were read at the linked revisions, without byte comparison to the archives or a Lean replay.
* The concrete adaptation is a common Haar mean **before** averaging conditional variances, reverse-order integration paying each distinct product's error, then a separate displacement cost for changing placements. No arithmetic result or zero estimate implies a Wilson inequality. [Finite checks](period106.py) and [output](PERIOD106.txt) test algebra and adverse controls only.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
