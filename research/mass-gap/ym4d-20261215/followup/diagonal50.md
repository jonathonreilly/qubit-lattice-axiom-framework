# JD50. Simultaneous diagonal displacements in the plane estimate

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead50. Working argument. The key is to retain the two marks at the **same time** in every square. The first difference of the whole plane can be recovered with [QV50](variation50.md). The higher difference has three simultaneous usable projections. Two of those projections charge a common spatial coordinate twice, and the time labels determine how much is saved.

Use four-dimensional pure isotropic Wilson SU(2), half trace, probability Haar, ordinary time period $2n$ with space $B=(2n,p,2n)$ in $x,y,z$, $n,p$ even. Write $Q=Q_{2n}$ for this probability, $Z_i(B)$ for its physical time heat divided by the true Perron power, $D_1=Z_n(B)^2/Z_{2n}(B)$. The coupling $\beta>0$ is arbitrary and unchanged across all rectangles. Take $m,L=n/m\to\infty$, $d$ positive even with $d/m$ bounded above and away from zero, $2d+2<p<n$. All constants below can depend on those support bounds.

Let $G$ average a real gauge-invariant mark $|F|\le1$ supported on $[0,d]\times[-d,d]^3$ over an $r\times r$ plane of translates in $x,z$, with pitch $h=8d$, $r\asymp L$ and $rh\le n/4$. Fix the positive lower and finite upper bounds on $r/L$ before taking limits. Constants may depend on these bounds as well. The lower bound can be chosen arbitrarily small but is then held fixed. Mark support includes link endpoints. For every even $0\le s\le n/4$, $0<\eta\le2$, we obtain
$$
 \boxed{\quad Q\{|G-U_0^sG|\ge\eta\}
       \le C D_1\exp(-c\eta\sqrt L).\quad}                         \tag{1}
$$
In particular for fixed tolerance the exponent is $\sqrt L$ in place of $L^{1/3}$ from [CH47 (2)](chunk47.md). No assumption on the size of the heat enters (1). A large price can make it vacuous.

## 1. Counting repeated projections with paired times

The following elementary bound states the combinatorial input. There are $2v$ vertex labels, grouped in the $v$ prescribed pairs $\{2i-1,2i\}$. Take independent integer variables $t_i$ for the pairs and independent integer variables $x_a,z_a$ for each label, independent also of times. All atoms have mass at most $C/L$. For vertex $a$ use its pair's time $t(a)$ and form the three lists
$$
 A_a=t(a)+x_a,\qquad B_a=t(a)-x_a,\qquad C_a=t(a)+z_a .
$$
For a list $H$ put $w(H)=\prod_a(1+\min_{b\ne a}|H_a-H_b|)^{-2}$. Ties cost one. For $1\le v\le\sqrt L$,
$$
  E[w(A)w(B)w(C)]\ \le\ (C_0v/L^2)^v .                            \tag{2}
$$

**The third list.** Condition on $t,x$. Draw one nearest edge from each vertex for the list $C$, breaking ties arbitrarily. Each connected component has at least two vertices. Keep a spanning tree per component, forgetting directions. The product of the weights on these edges bounds $w(C)$ from above since each retained edge was used at least once. With $c\le v$ components, there are at most $2^{2v}(2v)^{2v-c}$ rooted forests by choosing the roots and then one parent per nonroot. For any fixed forest, prescribe the integer difference on each edge. Successive child variables have probability at most $C/L$ of matching their prescribed differences. Sum the offsets with weights $(1+|k|)^{-2}$, a finite constant per edge. Summing in $c$ gives $(C v/L)^v$ uniformly in the conditioning.

**The first two lists.** Use nearest edges in both colors. Thin each color separately to a spanning forest of its own components. Each vertex still has an edge of each color. Thus in their union each component of size $d'\ge2$ has a cycle, allowing parallel edges of opposite colors. No cycle is monochromatic. Retain one tree and one extra edge forming a cycle in each component. This is possible by starting with a cycle minus an edge and extending the resulting path to a spanning tree. Again the retained edge weights dominate the original product.

Suppose the resulting union has $c$ components and exactly $b$ contain two labels of a prescribed pair. Summing over graphs of this type costs at most
$$
                        C^{2v} v^{2v-c-b}.                         \tag{3}
$$
Indeed order the components temporarily and prescribe their sizes $d_1,\ldots,d_c$ with sum $2v$. Choose the $b$ components, and in each designate two positions for a prescribed pair. The product of the factors $d_i^2$ is at most $C^{2v}$. Among permutations of the $2v$ labels the fraction meeting these $b$ pairings is
$$
       \big[(2v-1)(2v-3)\cdots(2v-2b+1)\big]^{-1}\le(C/v)^b
$$
by the geometric mean of the full list and $v!\ge(v/e)^v$. For each component, rooted trees, an extra edge and the two colors cost at most $C^{d_i}d_i^{d_i+2}$. Divide the permutation count by $\prod d_i!$ for order within sets (the pairing requirement above was a union bound on unordered membership), and divide by $c!$ after summing all ordered size lists. There are at most $2^{2v}$ lists, $d^{d+2}/d!\le C^d$, and $(2v)!/c!\le(2v)^{2v-c}$. This proves (3). Only graphs with exactly the stated number of components containing a pair are priced in the next step.

Fix the colored graph and prescribe all integer differences with one orientation per edge. Given $t$, its tree equations already cost $(C/L)^{2v-c}$ in $x$. On each of the $c-b$ components with distinct pair indices the cycle additionally imposes a nonzero linear equality on $t$ alone. Indeed along the cycle multiply each equation by its color sign to give the coefficient $+1$ on the forward $x$ difference. Summing eliminates $x$. At any color change the coefficient on that vertex's time is $\pm2$ and no other vertex there uses the same pair index. The resulting rows have rank at least $(c-b)/2$. Every nonzero column touches at most two rows since each time has only two labels. A basis of columns must cover all nonzero rows. Condition on the other times and solve for those pivot variables, at probability at most $(C/L)^{(c-b)/2}$ (increasing $C$ if necessary). No lattice invertibility is needed, since a unique real solution allows at most one integer choice. Sum the offsets with the same summable weights as above. Combining with (3), for each $c,b$ the bound is at most
$$
 C^{2v}\frac{v^{2v-c-b}}{L^{2v-c+(c-b)/2}}\le (C'/L)^v
$$
since $v^2\le L$. Polynomially many $c,b$ are absorbed in the constant to power $v$. This proves (2). The power would be wrong if one charged a new time for every vertex. For $v=1$ there is no cycle condition on time at all, and for two pairs the two equations can have opposite rows.

## 2. A mixed stencil on the actual plane

Write $U=U_0^h$, take $a=18$, and
$$
 M=\prod_{u\in\{e_0+e_x,e_0-e_x,e_0+e_z\}} (1-U_u^h)^6.
$$
For $G$ or either time parity part, $\|(1-U)^aG-MG\|_\infty\le C/L$. Indeed in each translated term move back the spatial component of its displacement. Shifts by whole pitches remove only a boundary fraction $O(1/r)$. This comparison is made **before** any partition of the grid. In the following estimate let $G$ denote any of the three choices. For $1\le K\le n/(4h)$ set
$$
 Y=\sum_{i=0}^{K-1}|(1-U)^a U^i G|^2,\qquad
 \boxed{\quad E_Q Y^v\le D_1(Cv/L)^v,\quad 1\le v\le\sqrt L.\quad}    \tag{4}
$$
The term from the deterministic comparison costs at most $C/L$ in $Y$. To bound the other term, enlarge the nonnegative sum with $M$ to $\lfloor n/(4h)\rfloor$ times. Refine each of the time, $x,z$ grids into residue classes modulo a sufficiently large **fixed** integer $A_0$. Use convexity first for the spatial average of stencils squared, then for the $v$-th power of the normalized joint average of these squares over time and residues. It suffices to estimate each triple of classes. Within each, all three grid counts are comparable to $L$. A power of the normalized average chooses $v$ independent base times with replacement. Each square expands with two independent spatial labels and that same time. Independence here refers to finite sums of labels. All marked insertions are on one Wilson field.

For fixed labels, consider each of the three diagonal readings separately, using [PC47 §2](rpcritic47.md), [SC47 §2](scalecritic47.md) at $b=1$ and [GA30.3](activation30.md). Projected anchors in levels have a common offset and step $A_0 h$ times the integers in the corresponding list of §1. Indeed in one class the physical anchors have the form $h(c+A_0 j)$ on each axis. Their projected span is at most $n/2$ and periods in levels are $2n$. Nearest-other spacings therefore use ordinary, noncyclic differences of these integer indices. All levels are even. Other translations in $M$ move by at most a fixed multiple of $h$. Tied labels, including ties from opposite base-time displacements, are treated as a single bounded insertion after expanding differences.

Explicitly, in a reading along $u$ retain the six $u$ differences at each singleton and expand all other shifts, at total coefficient cost $C^{2v}$. The positive diagonal step translates by $u$ and advances two levels. Each marked slab can have common width $w\le C_a h$ in steps. Give each singleton a complex displacement disk of radius $c A_0 h$ times its integer nearest distance, $c$ sufficiently small and $A_0$ sufficiently large. This leaves real gaps larger than $2w$, including after all required shifts, and makes room for the six differences of stride $h$ inside the half disks. The closing tangent translation is kept. With $S$ the unmarked diagonal transfer, the largest dyadic $q\le n/w$ allows padding $n/q-w<w$ for every insertion. Its Schatten $q$ norm is bounded by $(\operatorname{Tr}S^n)^{1/q}$ by GA30.3. The remaining positive real gaps $b'$ use Schatten $n/b'$ norm and imaginary powers have norm at most one. Reciprocal exponents sum to one, since displacements telescope. This gives the normalized bound $D_1$ by the unshifted diagonal price of SC47 (3). Cauchy's formula and integrating the six derivatives charge $(1+\text{nearest distance})^{-6}$ at each singleton, times a constant per label. In the all-tied case ordinary boundedness suffices. This argument is on the same product of marked stencils in every reading.

Take the geometric mean of the three bounds. The price is $D_1 C^{2v}$ times $w(A)w(B)w(C)$, where the weights here are those of (2). Thus (2) bounds the normalized moment by $D_1(Cv/L^2)^v$. Restoring the time count to power $v$ proves (4). In contrast, treating each time separately before taking moments costs $(Cv^2/L)^v$ in (4).

## 3. Tail and scope

Use (4) at $v=\lfloor\sqrt L\rfloor$. By Markov, $Y\le C/\sqrt L$ except on a set of probability at most $D_1 e^{-c\sqrt L}$ after increasing $C$. Use [QV50 (3)](variation50.md) on the time-even part with $u=L^{-1/2}$ and $b=\sqrt L$. By [PC47 (4)](rpcritic47.md) the clipping event has probability at most $CLD_1e^{-c\sqrt L}$ using the small-pitch version there. Since $D_0\le D_1$, the cost $X$ of QV50 is at most $C/\sqrt L$ at that tail scale. In QV50 (4) the choice $s'=c_0\eta\sqrt L$ gives an $e^{-c\eta^2\sqrt L}$ tail. For fixed $\eta$ this suffices, but it does not prove the linear exponent stated in (1).

To get the linear exponent for all heights, take $b=\eta\sqrt L$ and $v=\lfloor b\rfloor$ when $b\ge2$. Now $Y\le C\eta/\sqrt L$ except at cost $D_1 e^{-c\eta\sqrt L}$, using (4) with $v$ capped at $\lfloor\sqrt L\rfloor$ for $\eta>1$. Keep $u=L^{-1/2}$, so $bu^2=\eta/\sqrt L$. Then $X\le C\eta/\sqrt L$ at the required tail scale and $s'=c_1\sqrt L$ works with $c_1$ sufficiently small. For $b<2$ use probability one. Take $k=\lfloor s/h\rfloor-1$ for $s\ge h$, with a residual in $[h,2h)$, omitting the long sum if $k=0$. Apply PC47 (4) to this residual time-even change and both time-odd endpoints, with tail $CD_1 e^{-cr\eta}$ for each fixed fraction of the threshold. For $0<s<h$ compare both endpoints to time $2h$ using strides $2h,2h-s$ and the same odd-part bounds. This proves (1).

**Dependence on the grid.** As jdaudit50 pointed out, the constant in (4) cannot be uniform over arbitrarily small fixed grid ratios. In the $\beta\downarrow0$ limit at each cutoff take a single spatial half-trace plaquette as $F$ and the original unreflected mean. Its translates in space and time in the stencil are independent centered readings on disjoint link sets at zero coupling. Thus $E Y=K\binom{36}{18}\operatorname{Var}(F)/r^2$ and $D_1\to1$. For $K\asymp L$ the first moment already requires a constant of order at least $(L/r)^2$.

Neither rotation nor the label sums factor the stationary spatial fields. The only inputs on the actual Wilson law are those cited above and in QV50. In particular a spatially identical slow sign with polynomial flip probability cannot be inserted into this model for free at bounded diagonal price. Nor does (1) imply uniqueness. A spatially identical sign at energy $e^{-L^2}$ can pass that tail at physical delays of order $L$. A free massless gas on the physical box has a large heat price even with total momentum projected to zero by independent opposite momenta. Its exclusion still needs the physical heat upper.

[Finite counting tests](diagonal50.py) · [output](DIAGONAL50.txt) · [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round50.md). The resulting longer-time test is below. Independent review of the simultaneous disk bounds, repeated-time count and recovery by the two reflected tilts remains open.

## 4. Window for detecting a surviving state

Now use ordinary stationary time first at each even spatial side $n$, the same coupling on all rectangles, and the limit hypotheses of [ZM49](zero49.md). Take $n/m^2\to\infty$, even $j$ with $T=j/m\sim C_*\log L$, $0<C_*<\infty$. Let $R$ be the physical time transfer in stationary coordinates, divided by the true Perron top. Keep the exact spatial mean projection $P$, flat-neutral projection $\Pi_0$, $B_j=\operatorname{Tr} P\Pi_0 R^j$ and $J_P,A_P(q)$ of ZM49 (5) using **distinct** positive eigenvalues strictly below one on that quotient. Put
$$
                       \mathcal W_+=L^{3/2}/\log L.
$$
The ZM49 (5) conclusions now follow under
$$
 \boxed{\quad\log B_j=O(\log L),\qquad J_P\le L^\gamma\
    (0\le\gamma<3/2\text{ fixed}),\qquad A_P(q)=o(\mathcal W_+).\quad} \tag{5}
$$
In particular for $B_j=O(1)$ and $q=\infty$, the log inverse of the projected splitting need only be $o(\mathcal W_+)$. With this bounded heat each extra matched invariant still requires the [NE49 (10)](noise49.md) bounded witnesses with loss $\le e^{-c\mathcal W_+}$, by its contradiction argument using (5). The constants can depend on the finite witness dimension and its stationary Gram bound.

Here are the scale and probability details. Integrating (1) against $2\lambda e^{2\lambda\eta}$ with $\lambda=c_1\sqrt L$ sufficiently small gives $E_{Q_{2n}}e^{2\lambda|G-U_0^sG|}\le C D_1$. Use the proof of [CH47 §§3–4](chunk47.md) verbatim from its (5) onward with $p=6j$. Each time interval of length at most $n/4$ is padded to width $n$. The squared Hilbert–Schmidt price is at most $C Z_n(B)^2$, since its reflected product uses the actual denominator $Z_{2n}(B)$. Five classes at time period $2bn$ therefore cost $5 C^{b/2} Z_n(B)^{2b}/Z_{2bn}(B)$ before the exponential tail. By [SC47 (4)](scalecritic47.md) the log price including the short-side heat $Z_p(2bn,2n,2n)$ is
$$
            O(b(1+g)) - c_\eta\sqrt L,\qquad
          g=\log\operatorname{Tr}R^j\le\log(8n^3 B_j)=O(\log L)
$$
for each fixed tolerance $\eta>0$. This comparison uses the projected heat only to price ordinary circles. No projection is inserted into the displaced products.

Take $b=\lfloor\epsilon\sqrt L/\log L\rfloor$ and $k=\lfloor bn/(2j)\rfloor\asymp\mathcal W_+/\log L$ with fixed $\epsilon>0$ small depending on the tolerance and heat constants. As in [SW47 §2](scale47.md), form a spatial cube with pitch $h$ and the present $r$ in all directions, splitting the $y$ index into $O(\log L)$ classes of spacing at least $4j$ (use modulus $\lceil4j/h\rceil$). Its support fits in half the original side on all axes. If the cube changes by a fixed amount at an even lag through $bn$ fitting the time bound of SC47 (1), one class has a fixed fraction of its $\asymp L/\log L$ planes changing by at least half that amount. SC47 (2) prices each such event by the square root of the preceding exponential bound. Its $2^{O(L/\log L)}$ subset choices, the class count, single trace gap, enlargement and stationary comparison cost $o(\mathcal W_+)$ in log, with a final fixed root $1/32$. The estimate does not need the old wide pitch used to retain low momentum. As in ZM49, the full spatial mean $\bar F$ is the mean of translated cubes, and its change by $\eta$ requires at least an $\eta/4$ fraction of changes by $\eta/2$. Thus
$$
 \sup_{0\le i<k}
 \Pr\{|\bar F-U_0^{d+ij}\bar F|>\eta\}\le e^{-c'_\eta\mathcal W_+}.     \tag{6}
$$
For these lags $2d+(k-1)j\le bn$ eventually.

The [SL47 (6)–(7)](lag47.md) interpolation error for separated events is at most
$$
 e^{A_P(q)}\left[2k e^{J_P-c'_\eta\mathcal W_+}
                       +(J_P/(k-1))^{k-1}\right]=o(1)
$$
since $\log((k-1)/J_P)\ge(3/2-\gamma-o(1))\log L$ when $J_P>0$. A zero remainder needs no estimate. The constant is among the interpolated nodes. Use [ZM49 §§1–2](zero49.md) without any change in the subsequent order of limits. First take cutoffs at fixed tolerance, then send that tolerance to zero. The bound on the nonzero lattice momentum weight at delay $L^2$ uses the ordinary log heat and the original unaveraged prediction. Under the cited positive-time Gram matching and strong continuity on the completion generated by bounded local predictions and the constant, returns at every growing physical wait through $qT$ retain the full limiting zero atom. For $q=\infty$ this would give a simple vacuum. Together with [RR46](rows46.md) on that completion the physical generator $\mathcal H$ then satisfies
$$
 \|e^{-(w+\tau)\mathcal H}f\|\le e^{-3\tau/C_*}\|e^{-w\mathcal H}f\|
        \quad (f\perp1,\ w\ge0,\ \tau>0).
$$
This is a relative bound in the matched limit. The cutoff probability estimate (6) is absolute. Nontriviality and generation of the desired physical theory are distinct obligations.

For example a spatially identical sign of energy $e^{-L^{7/5}}$ defeats (6) even at lag $d+j$ and bounded heat. It could pass the corresponding $L^{4/3}/\log L$ estimate and defeats the old infinite budget. The still slower sign of energy $e^{-L^2}$ evades (6) but fails (5) at infinite $q$. A product of $O(L^3)$ independent signs of fixed physical energy $E$ has full heat tending to one if $C_* E>3$, while the removed-zero free Bose comparison has $\log B_j\gtrsim (L/\log L)^3$ by opposite-momentum pairs and fails even the first budget. None of these comparisons supplies a Wilson heat estimate.
