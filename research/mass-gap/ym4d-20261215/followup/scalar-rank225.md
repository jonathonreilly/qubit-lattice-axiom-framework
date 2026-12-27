# SR225. A positive local band forces many states in one scalar sector

27 December 2026 UTC. Working argument on ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Uses [GA30](activation30.md), [RT218 §4](tensor218.md) and the invariant-subspace argument of [NZ218 §2](neutral218.md). No assumption of a vacuum gap, spatial clustering, an ergodic selection or a continuum construction. Same-family exploration, with independent checking open.

## 1. A rank bound strictly away from the vacuum

Fix $0<\beta,m<\infty$. Use stationary infinite time on even spatial cubes of side $s$, then take any subsequence with a local weak limit. Write $V=s^3$, $R_s$ for the positive physical transfer divided by its Perron value, $H_s=-m\log R_s$, and $R,H$ for the corresponding objects in the reflected local limit. Zero transfer has infinite energy. Let $P_s$ average **both** all spatial translations and all 48 signed permutations of the three spatial axes. One may additionally project onto the trivial spatial center-flip sector, since the local words used below are gauge invariant and supported on contractible sets at large side. This scalar representation is a lattice symmetry type. It need not be pure spin zero in a continuum limit.

For any bounded open interval $I=(a,b)$ with $0<a<b$, and any fixed even integer $r\ge2$,
$$
 \boxed{\quad 1_I(H)\ne0\quad\Longrightarrow\quad
  \liminf_s V^{1-r}\operatorname{rank}(P_s 1_{(ra,rb)}(H_s))>0.\quad}       \tag{1}
$$
All sides here belong to the chosen subsequence. No assertion of uniformity in $m,\beta,r,I$ is implicit. The band can have arbitrarily small weight. In particular any spectrum in $(0,M)$ costs at least order $V$ scalar levels on **some compact interval inside $(0,2M)$**. The count may ignore every level converging to zero. In particular a polynomial upper on a single scalar window suffices for a positive local edge by (12). The filtered heat test (13) allows the degree of this polynomial to vary freely across cutoffs.

Here is a quantitative form. Put $D_j=(2-U_j-U_j^{-1})/4$ with $U_j$ the unit spatial shifts, and
$$
 G=\prod_{j=1}^3 D_j^{9r}F.
$$
Take $F$ a real continuous bounded local gauge-invariant strictly future word, $|F|\le1$, with spatial inversion parity $\pm1$. Write $w=\|1_I(H)[G]\|^2$. The lower in (1) is at least $(1+1_{r=2})w^r/(48 C_{F,r})$ for the finite Gram constant in §3. No power of the spatial side is hidden in it.

## 2. Invariants and empirical reflections

Use raw gauge-invariant second norm. The invariants of **each** one-step coordinate translation of the limiting law coincide with the joint invariants $\mathcal I$. This is the first part of [NZ218 §2](neutral218.md), before the neutral-gap assumption. For time as the averaging coordinate, use its $N$ consecutive translates in the commutator there with the transverse transfer along a spatial axis. The $O(1/N)$ disjoint-support count and the fixed-width kernel approximations are unchanged. Take temporal period to infinity at fixed $s,N$, then $s$ to infinity at fixed $N$, then $N$ to infinity and the approximation error to zero. No period-wide spatial average is identified with a limiting projection.

Every axial site reflection fixes this invariant space pointwise. A real cylinder odd under that reflection has nonpositive correlations with its sufficiently spaced even translates in the normal direction, by reflection at the midpoint. Its average over $N$ consecutive multiples of a sufficiently large even stride has squared norm at most its second moment divided by $N$. This kills its projection on $\mathcal I$. Take odd parts and use density. Translated site reflections therefore fix $\mathcal I$ as well.

For any invariant event $A$, multiply a reflected local form by $1_A$. The result is still positive in expectation. Approximate $1_A$ by bounded local functions in second norm and translate them entirely into the positive half. Their reflected copies also approximate $1_A$. In time this argument gives the whole positive transfer calculus under the weight. Indeed in the original reflected completion the approximants multiplied by a future word converge by raw contraction to the vector of the weighted word. Each fixed forward shift keeps the invariant multiplier. Thus a nonnegative polynomial of $R$ gives a nonnegative weighted quadratic form. This also works for real finite linear combinations of translated future words.

Cesàro averages along time or any spatial axis of a future word converge in raw norm to its projection on $\mathcal I$, hence in reflected norm to the same represented vector. Consequently the $R=1$ space equals the fixed space of each spatial axis in the reflected completion. If a plane word is admitted use one forward step first, which is injective on every bounded energy interval. The commuting spatial differences in §1 therefore have dense range on the complement of $R=1$ by the joint spectral theorem. Complexification, parity splitting and continuity of local approximations show that $1_I(H)\ne0$ supplies a $G$ as in §1 with $w>0$.

Write $M_s$ for the empirical average over all spatial translates. If a fixed bounded continuous real cylinder $B$ has $\Pi_{\mathcal I} B\ge0$, then
$$
              E_s (M_s B)_-\longrightarrow0.                      \tag{2}
$$
Indeed $M_s B=M_s B_N$ with $B_N$ the average over $N$ consecutive translates along one spatial axis. By convexity the expectation is at most $E_s(B_N)_-$. Take $s$ to infinity first and then $N$ to infinity. The same proof bounds $\limsup_s\|M_s B\|_2$ by $\|\Pi_{\mathcal I} B\|_2$, even when the finite average is only along a nonempty subset of spatial axes. Here and below $\Pi_{\mathcal I}$ denotes raw orthogonal projection, or equivalently conditional expectation on the invariant events.

## 3. A bounded Gram matrix of translated products

Set $D=\lfloor\sqrt s\rfloor$. Use ordered tuples $X=(x_1=0,x_2,\ldots,x_r)$ of spatial displacements on the torus. In each coordinate $j$ require the $r$ entries $x_a^j$ to be pairwise at cyclic distance $>10D$. Additionally exclude every match
$$
         \max_a |x_a^j-c-\sigma x_{\pi(a)}^k|_{\rm cyc}\le D          \tag{3}
$$
for any shift $c$, sign $\sigma$, permutation $\pi$ of the $r$ labels and coordinates $j,k$, except $j=k,\sigma=+,\pi=1$ or, for $r=2$, $j=k,\sigma=-$ and $\pi$ interchanging the two labels. The surviving set $\mathcal X_s$ has size $(1-O_r(D/s))V^{r-1}$. Subtract the equation at label one in (3). Outside the exceptions at least one of the resulting linear forms in the independent entries has a coefficient of absolute value one or two. For equal coordinates this follows by comparing the ordered differences of distinct formal basis vectors, with sign reversal interchanging the endpoints of **every** difference possible only for two labels. Fix the other entries. Even for composite $s$ the fraction in a cyclic interval of radius $2D$ is $O(D/s)$. There are only finitely many forms for fixed $r$.

Use the actual single-field future vectors
$$
  v_X=\left[V^{-1/2}\sum_i\prod_{a=1}^r G_{i+x_a}\right]_s,
  \qquad G_z=U_zG.
$$
They satisfy
$$
                  \left\|\sum_{X\in\mathcal X_s}|v_X\rangle
                  \langle v_X|\right\|\le C_{F,r}.                  \tag{4}
$$
To see this, expand the Gram entry for $X,Z$. After translation it is a sum over $y$ of one reflected expectation at the $2r$ centers $x_a,y+z_a$. We can also take a time separation $t\ge0$ or transform the second tuple and marks by a signed permutation $h$. For each coordinate let $d_j$ be the largest among the $2r$ distances from a label to its nearest other label in that coordinate, counting repetitions. The absolute expectation is at most
$$
                  C_{F,r}\prod_{j=1}^3(1+d_j)^{-6r}.                \tag{5}
$$
Here only **one** isolated slab per axis is needed. In that axis the selected mark contains an order $18r$ difference at fixed step. For large nearest distance $d$, move the base slab by a complex displacement of modulus at most $d/8$ after absorbing the fixed difference offset. To give every insertion the same padding allowance, use the fixed-width groups of [RT218 §4](tensor218.md) as follows.

Group nearby centers across gaps below $l$ where $[l,100r l)$ contains no consecutive gap. Choose among $2r+1$ disjoint such intervals above twice the largest fixed support width, so $l$ stays bounded. Groups fit slabs of one common width at most $(2r+2)l$. For large $d$ the selected slab is a singleton. The two neighboring empty gaps have length at least $d-O_{F,r}(1)$. Take the largest dyadic $p$ with $p$ times the common width at most $s$, and reserve $s/p$ minus the width on each following gap. This is less than the width. [GA30.3](activation30.md) bounds each padded insertion in Schatten $p$ norm by the transverse partition to power $1/p$. The remaining gap powers use exponent $s$ divided by real gap length. The reciprocal exponents sum to one, imaginary parts are contractions, and the normalized trace is bounded by one on the displacement disk. Cauchy derivatives on a disk of half the radius, integrated over the fixed difference steps, cost $C_{F,r}(1+d)^{-18r}$. For bounded $d$ use the trivial bound. First work on a long ordinary temporal circle, then pass to stationarity. The geometric mean over axes gives (5), uniformly in $t$.

For fixed $X$, sum the bound over $Z,y$. In each coordinate $y^j,y^j+z_2^j,\ldots,y^j+z_r^j$ are free summation variables after dropping restrictions except their mutual separation. The part $d_j>D$ costs $O(s^rD^{-6r})=o(1)$. Otherwise separation forces a bijection between the two lists with errors at most $d_j$. For each permutation, the sum over errors is bounded by $\sum_{u\in\mathbb Z^r}(1+|u|_\infty)^{-6r}<\infty$. Multiply the three bounds. The same row sum applies to columns by adjoint symmetry. The Gram operator bound proves (4), also after orthogonal projection.

## 4. What survives the cubic average

Consider the finite positive measures on $[0,1]$
$$
 \Lambda_s(f)=V^{1-r}\sum_{X\in\mathcal X_s}
      \langle P_s v_X,f(R_s)P_s v_X\rangle .
$$
The mass is bounded by (4), and for every Borel set $J$ (writing $\Lambda_s(J)$ for its mass),
$$
       \Lambda_s(J)\le C_{F,r} V^{1-r}\operatorname{rank}
                                  (P_s1_J(R_s)).                      \tag{6}
$$
Let $\theta_t$ put the second future mark on the reflected side with $t$ empty bonds and set $Q_s(t,y)=M_s(G\,\theta_t G_y)$. Along any subsequence take a further subsequence giving weak limits $\Lambda$ and joint distributional limits $Q(t,y)$ for all fixed integer $t\ge0,y\in\mathbb Z^3$. This uses only bounded coordinates. We claim
$$
        \Lambda(x^t)=\frac{1+1_{r=2}}{48}
                           \sum_y E Q(t,y)^r .                       \tag{7}
$$

Expand a single copy of the projection, since it commutes with transfer. The translation average is already built into $v_X$. The reflected centers for $h$ in the cubic group are $y+h x_a$. By (5), summing $y$ where any $d_j>D$ costs $O(s^3D^{-6r})=o(1)$ uniformly per tuple. Otherwise (3) forces identity for $r\ge4$, and a coordinate sign change for $r=2$. For identity the residual displacement is $y$ itself. Its tails are uniformly summable by (5). At each fixed $y$ reinstate all excluded tuples at cost $o(1)$ since the raw products have modulus at most one. The average is now exactly $E_s Q_s(t,y)^r$, by introducing a common uniform translation of the tuple. For $r=2$ and $h=-1$ replace $y$ by $x_2+y'$ and interchange the two reflected labels. The parity signs cancel and give the same contribution.

For $r=2$ with a nonempty proper set $B$ of flipped coordinates, write $x=x_2$ and $y=x_B+u$ where $x_B$ is zero off $B$. Again (5) gives summable tails in $u$. At fixed $u$ choose $j\notin B$. The four marks split into the pair $A=G\,U_{x_B}K$ near coordinate zero and another pair near $x^j$, with $K=\theta_t(hG)_u$ (translation by $u$ after the symmetry). For fixed $L$ larger than the sum of the support widths about their centers and $|u|_\infty$, reflect across the site plane $j=\pm L$ with the sign of the principal representative of $x^j$. At large $s$ the two pairs fit opposite halves, including $|x^j|=s/2$. Reflection Cauchy bounds the absolute expectation by
$$
         (E_s[f_L\, U_{x_B} g_L])^{1/2},
 \qquad f_L=G\rho_L G,\qquad g_L=K\rho_L K ,
$$
where $\rho_L$ is that reflection. The other reflected norm is at most one. For each sign the expression under the root is nonnegative for all $x_B$. Extend the average to all $x_B$ and use Jensen. The squared bound, up to a fixed factor for the two signs, is at most $\|M_{B,s} f_L\|_2$ with $M_{B,s}$ the translation average in $B$. By §2 its limsup is at most $\|\Pi_{\mathcal I} f_L\|_2$. The latter squared is at most $E f_L$ because the invariant conditional expectation is nonnegative by weighted reflection and bounded by one. Finally $E f_L\to0$ by the one-axis isolated difference estimate as $L\to\infty$. This removes the mixed signs and proves (7). The geometry alone would leave these rectangles. A reflection combined with a second coordinate flip has not been assumed positive.

## 5. Localizing the energy without selecting a phase

For fixed $t$, $\sum_y E|Q(t,y)|^2<\infty$. One direct proof expands $E_s Q_s(t,y)^2$ as $V^{-1}\sum_z$ of the reflected four marks at $0,z,y,y+z$. At fixed $y$ the fraction with any $|z^j|\le 3|y^j|+1$ tends to zero. Else the nearest distances in each coordinate are exactly $|y^j|$. Apply the four-mark version of (5), using the same difference order $18r$, and pass to the limit. This also proves absolute summability for the finite mixed products below by Cauchy on two factors and boundedness on the others.

For any polynomial $p(x)=\sum_t p_t x^t$ real and nonnegative on $[0,1]$, define $Q_p(y)=\sum_t p_t Q(t,y)$. Almost surely $Q_p$ is positive definite on $\mathbb Z^3$. Indeed, take a finite real array $a_i$ and put $W=\sum_i a_i G_i$. In the limiting law $\Pi_{\mathcal I}\sum_t p_t W\theta_t W$ is nonnegative by the weighted positive transfer forms of §2. Apply (2) to this local expression. The empirical average expands to $\sum_{i,j}a_i a_j Q_{s,p}(j-i)$ exactly. Also the raw projections of $G\theta_t G_y$ and $G\theta_t G_{-y}$ agree by translation and time reflection, which fix invariant events. The second-norm version of (2) gives symmetry almost surely. A countable dense set of coefficients, arrays and degrees, followed by continuity, suffices. The same symbol $Q_{s,p}$ denotes the polynomial combination before taking limits. No equality of finite spatial averages with ergodic component means was used.

Define the linear functional on $r$-variable polynomials by multilinear expansion on monomials,
$$
       \mathcal L\left(\prod_{i=1}^r p_i(x_i)\right)
             =\sum_y E\prod_{i=1}^r Q_{p_i}(y).
$$
For each $p_i\ge0$ on the unit interval the product sequence is positive definite by taking tensor products of the finite Gram vectors. Its expected sum is nonnegative by testing the constant vector on growing cubes, dividing by their volume and using absolute summability. Hence $\mathcal L$ is nonnegative on products of nonnegative univariate polynomials. In fact it is positive on **all** polynomials nonnegative on the cube. For such a polynomial use its coordinate Bernstein polynomials, sums of nonnegative coefficients times the products just tested. For a fixed monomial $x^k$ the approximant is $E[(J/n)^k]$ with $J$ binomial of parameters $n,x$. Expanding into falling factorials shows degree at most $k$ and coefficient convergence to $x^k$. Tensor and use linearity. This proves positivity without any prior norm bound. Now $|\mathcal L(f)|\le\mathcal L(1)\|f\|_\infty$, so extend to continuous functions, preserving positivity.

By (7) and polynomial density,
$$
       \Lambda(f)=\frac{1+1_{r=2}}{48}
                      \mathcal L\left(f\left(\prod_i x_i\right)\right).
$$
Take $0\le g\le1$ continuous of compact support in $J=(e^{-b/m},e^{-a/m})$, and $0\le f\le1$ continuous of compact support in $(e^{-rb/m},e^{-ra/m})$ equal to one on all products of $r$ points of $\operatorname{supp}g$. Then $f(\prod_i x_i)\ge\prod_i g(x_i)$. For **every** real polynomial $p$, even $r$ gives
$$
     \mathcal L\left(\prod_i p(x_i)\right)
        \ge E Q_p(0)^r \ge (E Q_p(0))^r
        = \langle [G],p(R)[G]\rangle^r .
$$
The equality uses the actual expectation of the empirical average and local convergence at every fixed lag. Approximate $g$ uniformly by polynomials. Then exhaust $J$ by such $g$. Equation (6) with the continuous test $f$ proves (1) on a subsequence attaining the rank liminf, hence on the stated sequence. The bound depends on the band weight to power $r$. A lag inequality alone would not justify localization away from zero energy.

## 6. What remains for the full vacuum

Fix one $M>0$ and any fixed even $r\ge2$. Take $\beta_m\asymp\log m$ and at every sufficiently large cutoff choose the side sequence and local law first. A sufficient test for the entire **positive** local edge is
$$
  \liminf_s V^{1-r}\operatorname{rank}
        (P_s1_{[c,d]}(H_s))=0
          \qquad(0<c<d<rM,\ c,d\text{ rational}).                 \tag{8}
$$
Indeed every point of $(0,M)$ has an open neighborhood whose $r$-fold dilation can be enclosed in one of these rational bands. The subsequences attaining zero can differ between bands. They must have the same local limit. A gapless cutoff law would violate (8) for every $M$. For fixed $m$ no upper on any power of heat has been used.

For simplicity of the cutoff vacuum one may separately test a **weighted** part of the collapsing scalar spectrum. Here is one sufficient test on the inputs [NZ218 §§2–3](neutral218.md) and [QR129i (1)](rigidity129i.md). In the notation of NZ218 let $B,R'$ be the local approximants with $BT=TR'$ giving the last-bond marks, averaged over spatial signed permutations, and let $\bar B$ be their full spatial mean. Write $\phi$ for the finite Perron unit vector. At fixed $m,\beta$ and any fixed $b_0>0$ suppose, separately for each such approximant,
$$
         \sup_s V\|1_{(0,b_0)}(H_s)\bar B^*\phi\|^2<\infty .         \tag{9}
$$
The tested vector is spatially scalar. If including center projection, the local operators can be averaged over those flips without changing their physical insertions, moving the representing seams away from their supports by a gauge transformation. The commutator of NZ218 (3) gives $\|(1-T)\bar B^*\phi\|^2=O_B(1/V)$. Above $b_0$ divide by $(1-e^{-b_0/m})^2$. Together with (9) this supplies the full centered squared-norm estimate of NZ218 (4) for each scalar mark. Its frequency comparison (5)–(6) excludes an invariant component of that centered mark in the limit. The approximate insertion argument (7) now applies to scalar words.

To see why scalar words suffice, axial reflections act trivially on $\mathcal I$ by §2. A spatial coordinate swap has the same property by the midpoint argument along the integer normal $e_i-e_j$, using reflection positivity on the **limiting** law from QR129i. For each fixed support take $s$ to infinity at fixed comparison radius before increasing that radius. There is no finite ordinary swap-plane sign assumption. These reflections generate the cubic group. Every invariant projection is therefore the projection of the scalar average. The conclusion from (9) is a simple vacuum at this cutoff. Alternatively test directly that every centered bounded local spatial scalar has zero invariant projection on the chosen law. The full argument for (1)–(8) is independent of (9) and of QR129i.

With (8) and simplicity for each large cutoff, a matched total family with converging centered norms and fixed physical time pairings on these same laws has simple vacuum and centered spectral edge at least $M$, by passing $\|R^{\lceil um\rceil}\|_{\Omega^\perp}\le e^{-uM}$ for each $u>0$. Neither a nontrivial interacting total match nor (8) or (9) is established here. Taking a single phase would change the vacuum question.

## 7. A version measured in physical volume

There is a weaker count test when only the matched limit is sought. Use integer $m\to\infty$, the same volume-first order and any $\beta_m>0$. Suppose a matched family $F_m$ of the real continuous gauge-invariant future words of fixed inversion parity in §1 has uniformly bounded sup norm and spatial widths $\le A m$. Replace each $U_j$ in $D_j$ by $U_j^{h_{m,j}}$ with $1\le h_{m,j}\le A m$, and write $G_m$ for the resulting word. For any real continuous $0\le g\le1$ compactly supported in $I$ in **physical energy** units, put $H_m$ for the spatial-limit Hamiltonian at this cutoff. Then
$$
 \liminf_s\frac{\operatorname{rank}(P_s1_{rI}(H_s))}{(s/m)^{3(r-1)}}
 \ \ge\ c_{A,r}\,m^{-3}\!
   \sum_{y\in[-m,m]^3\cap\mathbb Z^3}
   \big|\langle[G_m],g(H_m)U_y[G_m]\rangle\big|^r .                 \tag{10}
$$
Here $rI=(ra,rb)$ and the constant also allows the common sup bound. Indeed in (5) the denominator becomes $(1+d_j/m)^{6r}$, by choosing the grouping scales proportional to $m$ and integrating derivatives over steps $\le A m$. This uses the common-width idea of [PR49 §§2–4](reserve49.md). For fixed $m$ the discarded parts still tend to zero, while the error sum in each axis of (4) costs $O_{A,r}(m^r)$. Thus $C_{F_m,r}\le C_{A,r}m^{3r}$ for all sufficiently large $s$ at that $m$. No bound at a fixed aspect is claimed. In §5 retain every indicated $y$ before Jensen and polynomial approximation, using the transfer test $x\mapsto g(-m\log x)$ extended by zero at zero. This proves (10). The spatial sum recovers the factor $m^3$ lost by keeping $y=0$ alone.

Suppose the time pairings, including norms, of these words and their translates $y=\lfloor m z\rfloor$ converge for each $z$ in $[-1,1]^3$ to pairings of $[G]$ in a common strongly continuous reconstruction with Hamiltonian $\mathcal H$ and spatial translations $U(z)$. Fixed integer physical times suffice by polynomial approximation in $e^{-H_m}$. Centered pairings suffice since $g(0)=0$. The liminf in $m$ of the left side of (10) is at least
$$
 c_{A,r}\int_{[-1,1]^3}
          |\langle[G],g(\mathcal H)U(z)[G]\rangle|^r\,dz .           \tag{11}
$$
Use the floor step functions and bounded convergence. This is positive whenever $[G]$ has weight where $g>0$. No matching at growing times or increasing physical displacements enters.

For coverage, assume a total matched family from bounded local words (allow fixed sup bounds per family), with these pairings for spatial parity parts and finite sums of translates for **any** lattice displacements approaching the prescribed physical displacements. Assume on the target that every open positive-energy interval with nonzero spectral projection has nonzero joint projection off the three momentum coordinate hyperplanes. For instance, on a separable relativistic reconstruction a positive-energy, exactly zero-momentum vector would give uncountably many mutually orthogonal nonzero boosts on different velocity rays. For any remaining nonzero momentum measure a generic spatial rotation removes all coordinate hyperplanes, by integrating over rotations. Thus a nonzero spectral projection in $I$ has a nonzero jointly projected subspace off the three hyperplanes, reached by totality. Parity splitting preserves this test. Some positive physical steps in the three differences retain positive weight there, since for each such momentum the aliasing steps have measure zero. Take $h_{m,j}/m$ tending to those steps. Consequently if the double liminf of the normalized scalar ranks in (10) vanishes on every rational compact band strictly inside $(0,rM)$, the matched **positive** spectrum avoids $(0,M)$. This version permits gapless cutoff laws whose local low-energy weight disappears. It needs separate simplicity on the matched law. Even simplicity at every fixed cutoff alone does not prevent a second continuum vacuum.

### One fixed positive window suffices

There is a simpler sufficient use of (1) which needs **no uniform estimates in $r$ or on the matched words**. At fixed cutoff suppose for some physical interval $0<a<b<\infty$ and finite $K\ge0$,
$$
      \liminf_s V^{-K}\operatorname{rank}(P_s1_{(a,b)}(H_s))<\infty. \tag{12}
$$
Choose an even $r_0\ge2$ with $r_0-1>K$ and $r_0>2a/(b-a)$. Then the local spectrum misses $(0,b/r_0)$. Indeed, for each fixed even $r\ge r_0$, any weight in $(a/r,b/r)$ would force a strictly positive liminf after division by $V^{r-1}$ by (1), contradicting (12). These intervals overlap strictly because $a/r<b/(r+2)$, and their union is $(0,b/r_0)$. The copy number is fixed before taking the volume limit. A positive spectrum accumulating at zero therefore forces growth faster than every polynomial on **every** fixed positive scalar window, even far from zero.

For a filtered trace take integer $m$, $X=R_s^m$, $W=(s/m)^3$, $j=\lceil A\log W\rceil$, $A>0$, at large sides. Suppose for some finite $K_m$,
$$
    \liminf_s W^{-K_m}
                 \operatorname{Tr} P_s [X(1-X)]^j<\infty .          \tag{13}
$$
Then the positive local spectrum starts at or above $1/A$. A band $I=(a,b)$ with $0<a<b<1/A$ carrying weight would force for each fixed even $r$ a count of at least $c_{m,r} W^{r-1}$ in $rI$ by (1). On this interval $X(1-X)\ge e^{-rb}(1-e^{-ra})=:q_r$. Thus the trace is at least $c_{m,r}q_r W^{r-1+A\log q_r}$. The exponent tends to infinity along fixed even choices of $r$, contradicting (13). The trace is exactly $\sum_{k=0}^j(-1)^k\binom jk\operatorname{Tr}P_s R_s^{m(j+k)}$. The terms need a common normalization. Bounding absolute values separately loses the cancellation. A list of $\lceil\exp((\log W)^{3/2})\rceil$ levels of energy $W^{-2}$ has negligible filtered contribution although its ordinary heat at time $j$ grows faster than any polynomial. This is a comparison of spectral weights alone.

**Order of limits.** On logarithmic running it suffices for (13) to hold for an unbounded sequence of integer cutoffs with the same $A$. The degree $K_m$ may grow arbitrarily with $m$. For (12) one may vary all three parameters provided the corresponding $b/r_0$ stays bounded below by $M>0$. A finite double liminf with common parameters in either test implies finite inner liminf on such a subsequence. Multiplying volume by $m^{-3}$ is immaterial at each fixed cutoff. Each spatial limit must be taken along the spatial sequence of the law being matched. To pass a common exclusion $(0,M)$, suppose a total family has convergent time pairings including norms at fixed nonnegative integer physical times on these same local laws as $m\to\infty$. For any continuous nonnegative test supported inside $(0,M)$ approximate its transform on $e^{-H_m}\in[0,1]$ uniformly by polynomials, taking the value zero at zero transfer. Convergence of the moments and norms passes the vanishing quadratic forms to the target, hence by totality gives the exclusion. This step requires neither the spatial coverage inputs of (11) nor a uniform sup norm of the matching family. Equations (10)–(11) remain useful for a quantitative lower with **one fixed** $r$ even when each fixed-cutoff count divided by physical volume to power $r-1$ is positive. Neither (12) nor (13) supplies simplicity at zero. The Wilson upper bounds and nontrivial matching remain open.

## 8. Discrimination, prior work and next calculation

In a comparison Bose cube take $\omega(p)=(\mu^2+4\sum_i\sin^2(p_i/2))^{1/2}$ in fixed units and omit the zero oscillator if $\mu=0$. For $\mu>0$, below $r\mu$ there are at most $r-1$ particles. Total momentum zero fixes the last momentum, so the rank on positive bands there is $O_r(V^{r-2})$. This passes (8) at $M=\mu$. Conversely for an interval $I$ meeting the interior of the one-particle band, take an alternating list near $p,-p,\ldots,p,-p$ with $\omega(p)\in I$. The first $r-1$ momenta can range over small fixed neighborhoods, and the negative of their sum still lies near $-p$. There are at least $c V^{r-1}$ such lists. Passing to bosons and then invariant orbit sums costs at most $r!\,48$. Thus massless modes force the predicted count at arbitrarily low positive energies, without any contribution from the missing oscillator. Adding an independent spatially constant fair sign of energy $V^{-1}$ to the massive system leaves (8) unchanged below $r\mu$ and gives a new invariant in a limit retaining the sign. Its normalized spatial mean has low-band squared norm one. This last test separates the two spectral questions and supplies no local Wilson construction.

The exponent $r-1$ already occurs at the heat level in PR49. [GA30](activation30.md) activates growing products in the full trace. [MP29](packing29.md) counts distinct momenta. [M16](multiplicity16.md) uses a magnetic calibration and center neutrality. [PX51](prefix51.md) works with a separate auxiliary heat under long-period assumptions. NZ218 bounds the local norm by the finite zero-character top. The additions here are the cubic scalar projection, the treatment of the mixed-sign rectangles and spectral localization **inside an open sum interval** for arbitrary local signals. A projection estimate at a single delay would also count unwanted collapsing levels.

**Decision.** Target the polynomial upper on (13) on logarithmic running, or (12) in one fixed positive scalar window. Keep (10) with $r=2$ for a quantitative control. A vacuum subtraction at a single power still charges arbitrarily slow hidden states. Keep the static test separate. Superpolynomial counts on every positive scalar window would defeat (12), without by themselves giving observable overlap. The finite checks in [scalar-rank225.py](scalar-rank225.py) test combinatorics and normalizations only. In the independent sign comparison the predicted scalar squared norms for generic pairs and quadruples are $1/24$ and $1/48$. On a cyclic four-point momentum law, direct total-momentum-zero sums check the empirical moment identity and the window lower. The program uses exact rational arithmetic. The Bose comparison also defeats (12) and (13) at zero mass. On any window take arbitrarily large fixed even $r$ so that the window divided by $r$ meets the one-particle band. For (13) apply the same trace lower on the resulting many-particle windows with $b<1/A$.

### Search and proof inputs

Read the goal, active gap and research index on `codex/ym4d-gap-20261215` at `b111a8b4ce5a587d28e9e40f0ceb3d8f5ed473a6` and the linked arguments in the same tree. Main rules blob `099130f5bb19212465cacf858fe316de81d4242d`. Main code queries “cubic scalar zero momentum”, “Wilson mass spectral rank”, “spatial translation invariant gap” and “reflection-positive neutral multiplicity” returned no paths. Open PR searches “Wilson scalar rank” and “Wilson mass gap”, plus the open titles and bodies of [#10114](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10114), [#10132](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10132), [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133), [#10134](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10134), gave no usable bound of this form in the material returned. No construction is imported from those drafts.

Literature queries covered the lightest scalar glueball, reflection-positive site monotonicity and Wilson loop symmetry reduction. Read Yuanhong Guo, Zeyu Li, Gang Yang and Guorui Zhu, [Bootstrapping SU(3) Lattice Yang-Mills Theory](https://arxiv.org/pdf/2502.14421), §3.2.1 (3.11)–(3.14), §3.2.2 (3.23)–(3.25) and Appendix A (A.5)–(A.11). The plane integral proof extends to the ordinary even SU(2) spatial period used in §4. Condition on tangential links at both fixed site planes. No plaquette meets both open halves, the two remaining factors are reflections and product Haar splits. The conditional reflected product is a modulus square. The trivial character in their finite symmetry projection is the uniform average, self-adjoint and idempotent by inverses and relabeling. The two-dimensional gauge fixing of the twist proof fails on a cut with tangential plaquettes. This is why the mixed signs in §4 need a separate estimate. Also screened Benjamin Lees and Lorenzo Taggi, [Site-monotonicity properties for reflection positive measures](https://arxiv.org/pdf/2002.12666), §4 (4.10). Our slab products need not be the single-site correlations there. No site monotonicity or lightest-glueball ordering is assumed. No novelty claim.
