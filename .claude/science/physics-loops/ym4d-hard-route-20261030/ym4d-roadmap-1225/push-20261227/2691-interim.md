**Imagined prompt from David Brydges** (my formulation)

“Start with an exact comparison of the two measures at the scale where screening is supposed to begin. Find the inequality that pays for the volume of that scale. A monopole analogy leaves its coefficient undetermined, a flux ratio can miss neutral states, and reflection positivity can only sharpen decay already obtained. Prove the strongest part of the comparison that survives removal of the cutoff, or give a counterexample to the proposed inference. Test it against a massless theory with the same input bounds.”

## Aim and current status

ARGUED. Keep Jaffe–Witten for every compact simple group, including identification and nontriviality of the continuum theory. A half-flux comparison by itself misses the normalization of local defects. I would first ask how much of that cost cancels between the actual twisted laws, and whether the surviving currents can pin a dual field. No owner action is needed.

**PROVED by hand, pending review. The mass gap remains open.**

* **A cost that cancels to leading order (§§6.8–6.10).** Take the $N^4$ SU(2) Wilson torus with $\beta/\log N\to g\in(0,3/8]$, including the record's $11/(3\pi^2)$. Give each face a bit $b_p$ for negative trace. In **all 64 sectors** with prescribed bits $t$, including the neutral average at magnetic twist $(1,1,1)$, a specified $b_p\ne t_p$ has log probability $-\beta I+O(\beta^{1-\eta})$ for some $\eta>0$. The same leading cost adds for two separated insertions. $I$ is one classical variational problem, $1+20(1-\cos(\pi/10))\le I\le1+\pi^2/8$. A second nearby error conditional on the first is exponentially unlikely in $\beta$. Two cuts, using the energy erased between them, give this comparison without evaluating $I$.
* **Deleting all defects (§6.11).** A cube with odd bit sum marks a dual link. In every sector the probability of no such links is $\exp[-N^{4-gI+o(1)}]$. Simply dropping the gas loses a diverging physical normalization. The leading exponent does not fix the difference of sector free energies.
* **Many defects, no long component (§§6.6–6.10).** On the ordinary torus and with one coordinate twist, with probability tending to one every straight dual coordinate line meets $N^{1-gI+o(1)}$ isolated elementary loops, yet every component has at most $C(g)$ links. Such loops have vanishing physical diameter and cannot supply unit winding. For general twists the count holds on a specified line and on all but a vanishing fraction of lines. No general component cap is claimed.
* **All raw periods can lose the twist (§§6.3–6.5).** In that regime the $6N^2$ coordinate plane parities together approach independent fair signs in every sector. Repair using the cube failures first and all six imposed bits are recovered with error at most $e^{-c\beta N^2}$. Distinguishing the sectors does not determine their weights.
* **A cost at every coupling (§1).** Each cube with odd *prescribed* signs costs at least $c_*\min(\beta^6,\beta)$ in minus log mass ratio, uniformly in the torus. This answers the one-sided question in row 1358. Closed twists have no such cubes. Sections 5–6.2 show how far the bound survives adaptive changes, and how producing many microscopic loops can defeat it.
* **The twisted cube (§3.3).** Activate the odd parts of all thin packets with a common multiplier in the neutral, magnetically twisted integral. At two coarse resolutions on the same fine torus the quotient after volume subtraction has an uncancelled zero or pole within $O(1/\log n)$ of the interval, $n$ cells per coarse side. This rules out a uniform analytic neighborhood for that interpolation. Section 2 gives a separate obstruction at the original weights.
* **Screening (§4).** With both kinds of dynamical loops, two positive partial Fourier sums and sufficiently small log curvatures force a nonvanishing correlation of real fluxes in separated boxes at arbitrarily large scales. Theorem 6 verifies the hypotheses for an interacting gas. No such representation of pure SU(2) is assumed or proved.

**FAILED.** No cold-box bound, compactified reduction or new gap lower bound. The tests leave open summing dense local boundaries before marking only components that see a closed period.

Checkpoint. Goldstein–Guevara, supplied revision 9157b41. Seven method cards. No Lean run, independent review or priority claim. Continuing after (45) using the single-source estimates of the supplied November 4 release on the ordinary reference torus. The immediate issue is integrating a signed remainder divided by the actual gas.

## How the proof really works

CITED. Goldstein and Guevara, supplied paper, §§1.6, 2, 6.2, 7–10, 12.7 and Prop. 3.6. I used their results as a source of methods. I did not audit the construction or rebuild Lean.

* In three dimensions the short scale coupling $g^2 r$ is summable down the scales. Keep the *minimum* fine energy at fixed averages. Lemma 6.2 pastes competitors across collars so an old core's price and the new step pay the new core's price without spending the fractional slack again. The scalar counterterm and weak-field bounds are essential. The W and radial fields are massive. The remaining flux satisfies $\mathrm{div}\,f=2\pi Q$ with integer **point** charges. The W currents are a separate species.
* An absolute error in a rare weight can swamp the weight itself. In §9 the waves reaching the core are held fixed. A remote opposite charge makes a positive torus integral possible. A quiet annulus separates the two integrals up to errors. Divide by a single good partner. The comparison (9.7) is now relative and survives positive mixing. The pair lower bound (9.14) makes the leftover additive error harmless. The result needed is (G3), comparable unit activities of both signs, with small relative variation and other charged terms small.
* In §10 the dual multiplier sees these activities as a cosine. With stiffness $\lambda$ and activity scale $\zeta$, choose $b$ a power of five with $\zeta b^2/\lambda$ small and bounded **below**. This controls the integrated Coulomb interaction up to $b$. At the same time $\zeta b^3$ is a fixed fraction of the large block stiffness $\lambda b$. The larger curvature interactions only see gradients, evenness removes a linear tail, and (G4) pays $(\|V\|+\zeta)\log(\lambda/\zeta)$. Keep compatible action shares together through (10.17) before expanding exclusions. A constrained imaginary shift pays for its own residual phase. The unit charges in Prop. 10.5(c), p. 82, supply the positive potential. The remaining expansion is around a massive field. (2.14) converts the rate from gas sites to a cutoff-independent rate. Prop. 3.6 removes prefactors by the positive spectral measure on a dense set.
* In §12.7 the two partition sums differ only through exceptional objects and a parity. Subtract the local wire fillings. A component with odd residual parity has to meet **every** parallel line, even though an arbitrary winding wire need only cost a length. Mark just the components that see the twist. Their price gives a large zero-free disk and their packing bounds the polynomial degree. This controls a *difference* of masses. It uses the preceding screening estimate.

## 1. A four-dimensional comparison at every coupling

The move from §9 I use is to keep the fields reaching a defect, square with a reflected partner, and compare the resulting **positive functions after arbitrary positive mixing**. Here the useful conclusion will be a strict separation. No dilute expansion is assumed. The distinction in §12 between a local obstruction and a period will determine exactly what this proves.

For a rectangular four-torus of integer periods at least three, write $q(U)=\operatorname{tr}(U)/2$ in the defining representation of SU(2), use probability Haar links, and let
\[
 Z(\tau)=\int\exp\{\beta\sum_p\tau_p q(U_p)\}\,dU,\qquad
 D(\tau)=\#\{c:\prod_{p\subset\partial c}\tau_p=-1\}.
\]
Here $\tau$ is any prescribed array of plaquette signs and $c$ ranges over elementary three-cubes of all orientations. $D$ counts dual links of **inserted** disorder current. These signs are external. They are not measurements of the sign of the dynamical plaquette.

**Theorem 1 (PROVED, hand proof).** For every $\beta>0$ there is $c(\beta)>0$ independent of the four periods and the signs such that
\[
                   Z(\tau)/Z(+)\le \exp[-c(\beta)D(\tau)].                 \tag{1}
\]
The constant can be bounded below on every compact subinterval of $(0,\infty)$. It can be taken of order $\beta^6$ near zero and at least a fixed multiple of $\beta$ for large $\beta$. Only an upper bound on the ratio is asserted. For a flat rectangular sheet of reversed signs on the **dual** lattice the exponent counts its rim. This settles the one-sided question at the end of `record/library/gap-mini-dualstep-fable.md` (row 1358, lines 438–448, as clarified by its check, line 146). The large-$\beta$ part alone has a predecessor in row 1345, (7)–(8). I found no all-coupling proof in the searches described below. No priority claim.

### 1.1 One plaquette under an arbitrary exterior

Identify a unit quaternion with a point of $S^3$. Orient four variables in the order of a plaquette and set $P(X)=\mathrm{Re}(X_1 X_2 X_3 X_4)$. With $X,Y\in(S^3)^4$, let $\mu$ be **any** probability law on eight vectors $a_i,b_i\in\mathbb R^4$ of norms at most 5. For $\sigma=\pm1$ form the function on $\mathbb R^{16}$
\[
 F_{\sigma,\mu}(z)=\int
 \exp\{\sqrt\beta\,z\cdot(X+Y)+\beta\sigma(P(X)+P(Y))
             +\beta(a\cdot X+b\cdot Y)\}\,dX\,dY\,d\mu(a,b).             \tag{2}
\]
Normalize it to a probability density relative to standard Gaussian $\gamma$. The laws $\mu$ for the two signs can be unrelated.

**Lemma 1 (PROVED).** The maximum Hellinger affinity $\rho(\beta)$ between the two families of normalized densities is strictly less than one, uniformly on each compact positive coupling interval.

*Proof.* These families are compact in $L^1(\gamma)$, also with $\beta$ in such an interval. Indeed the parameter measures on a compact set are weakly compact and the integrands are dominated by $\exp(4\sqrt\beta\,|z|+42\beta)$. The normalizers are strictly positive. The square-root map is continuous from nonnegative $L^1$ to $L^2$. Equality in Cauchy–Schwarz would say the two functions are proportional, everywhere by continuity.

Take $z=rX^0$ for any fixed $X^0\in(S^3)^4$ and let $r\to\infty$. Divide both functions by the same integral with only the $z$ term. The resulting product tilts concentrate at $X=Y=X^0$, since this is the unique maximum and Haar has full support. Thus for some positive constant $C$ and every $X$,
\[
              e^{4\beta P(X)} A_+(X)=C A_-(X),\qquad
 A_\sigma(X)=\int e^{\beta(a+b)\cdot X}\,d\mu_\sigma.                    \tag{3}
\]
The partner has made a *diagonal* test available even though the observation sees only a sum.

Take all four oriented links equal to $(\cos t,\sin t,0,0)$. Then $P=\cos 4t$. Both $A_\pm(t)$ are entire, $A_\pm(0)>0$, and on $|t|=R$ their log moduli are at most $80\beta e^R$. Continue (3) analytically. It follows that
\[
 \log |A_+(t)|\le 80\beta e^R+|\log C|-4\beta(\mathrm{Re}\cos 4t)_+ .
\]
On the arc $|\arg t-\pi/2|\le1/(10R)$, for $R\ge1$, the last positive part is at least a fixed positive multiple of $e^{4R}$. Indeed $|\mathrm{Re}\,t|\le1/10$ and $\mathrm{Im}\,t\ge R-1/(200R)$. Thus the circular average tends to $-\infty$, contradicting the submean inequality for $\log|A_+|$ at zero. This proves the strict separation. $\square$

The growth comparison tests the **four-link Wilson interaction** against all positive mixtures of **one-link** fields. Pointwise positivity of the original integral alone would give no separation.


**Small coupling (PROVED).** Extend $P$ multilinearly to four arbitrary quaternions. In (2) the conditional $z$ is a standard Gaussian translated by $\sqrt\beta(X+Y)$, with the hidden law tilted from $dX\,dY\,d\mu$ by $e^{\beta R}$, where
\[
 R=\sigma(P(X)+P(Y))+a\cdot X+b\cdot Y+X\cdot Y,\qquad |R|\le46
\]
(the common factor $e^{4\beta}$ cancels). Hence $\mathbb E P(z)=\beta^2\mathbb E_{\rm tilt}P(X+Y)$. Before tilting, $P(X+Y)$ has mean zero and its product with $R$ has mean $\sigma/2$. In the multilinear expansion any unpaired variable integrates to zero. Only the two pure squares survive, each with mean $1/4$ by Haar invariance. Taylor's formula with $|P(X+Y)|\le16$ gives $\mathbb E P(z)=\sigma\beta^3/2+O(\beta^4)$ uniformly in both exteriors. The second moments for $\beta\le1$ are uniformly bounded by the translated Gaussian description. For densities $p,q$, factor $p-q=(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)$ and apply Cauchy–Schwarz. The squared difference of the two means is at most $4(1-\int\sqrt{pq})(\mathbb E_p P^2+\mathbb E_q P^2)$. Thus $1-\rho\ge c_0\beta^6$ for all sufficiently small $\beta$.

### 1.2 A reflection with a strict loss

**PROVED.** Choose one coordinate as time. Cut the circle midway through one temporal bond layer. The opposite cut goes through a bond layer for even period and a site slice for odd period. For a bond cut let $x,y$ be the adjacent spatial link fields and $\epsilon_l$ the sign on the temporal plaquette erected on spatial link $l$. The temporal links give a Haar vertex frame $g$ so this layer contributes
\[
 \int dg\,\exp\{\beta\sum_l x_l\cdot\epsilon_l(gy)_l\}.
\]
Here $(gy)_{uv}=g_u y_{uv}g_v^{-1}$. The identity uses $\mathrm{Re}(uv^{-1})=u\cdot v$. Introduce independent Haar frames $h,k$ on the two sides, since $h^{-1}k$ is Haar. For each link use
\[
 e^{\beta u\cdot v}=e^{-\beta}\int e^{\sqrt\beta\,z\cdot u}
                           e^{\sqrt\beta\,z\cdot v}\,d\gamma_4(z)
\]
with $u=(hx)_l,\ v=\epsilon_l(ky)_l$. A site cut shares that whole spatial slice with Haar measure and assigns the square root of its spatial weight to either half. All other variables are integrated inside their respective halves. Denote the resulting positive functions by $f,g$ on the shared Gaussian variables and any shared site slice, splitting the constants equally. Thus $Z(\tau)=\int fg$. Their squared norms are $Z(\tau_L),Z(\tau_R)$ for the two reflected doubles. Indeed two copies on the same side have identical crossing signs which cancel in the dot product. The doubled layer has all crossing signs positive. Internal signs are copied, and the site slice, if present, keeps its own signs. This construction works at period three, when each half has just one unshared spatial slice.

For a spatial square $p$ across a bond cut denote the two adjacent spatial signs by $\tau_x(p),\tau_y(p)$. Its three-cube has sign
\[
          \tau_x(p)\tau_y(p)\prod_{l\in\partial p}\epsilon_l .
\]
For a negative cube the signs of the plaquette read in the two Gaussian frames are opposite. Indeed the change of variables to framed links preserves Haar and $P$ under vertex rotations and multiplies $P$ by the product of the link signs on the second side. Inverting a link to orient it round $p$ is an orthogonal change, made also on its Gaussian coordinate.

Now take the two probability laws proportional to $f^2$ and $g^2$. For either law, the density on the four $z_l$ of $p$, conditional on **any subset of other Gaussian links** and optionally on the site slice, has exactly the normalized form (2). To see this, take two independent copies of that half before integrating the interior, with the same shared variables. In the two copies keep the framed four links $X,Y$. Besides $p$, each plaquette meeting them in either copy contains only one of the four, because the periods are at least three. It contributes one linear field of norm at most one in units of $\beta$. There are at most five other plaquettes per link. The opposite cut touches different spatial links. Freeze all remaining variables, including frames and unobserved shared variables. The remaining positive weight is independent of $X,Y$ and of the four $z_l$ and can be normalized into $\mu$. Gaussian integrability follows from bounded link norms. This proves the assertion also after marginalization. Merely controlling a conditional given *all* other readings would not suffice for the next step.

On each bond cut take a maximal link-disjoint collection among its negative squares. A spatial edge belongs to four spatial squares, so one square removes at most $1+4\cdot3=13$ candidates. Let $k$ count **all** negative cubes straddling the bond cuts in this reflection. We have at least $k/13$ disjoint readings. Reveal them successively. At each history the conditional affinity is at most $\rho$ by Lemma 1. Integrating the product of square roots from the last reading backwards gives affinity at most $\rho^{k/13}$ on the selected readings. Integrating out other variables only increases affinity by Cauchy–Schwarz. Therefore
\[
 \log Z(\tau)\le\tfrac12(\log Z(\tau_L)+\log Z(\tau_R))
                  -\alpha(\beta) k,\qquad
 \alpha=-\tfrac1{13}\log\rho>0.                                        \tag{4}
\]
No independence between the readings is required.

### 1.3 Accumulation without loss in the time period

**PROVED.** A cube meeting a bond cut in a doubled array has positive sign. All other cubes are in one half or in the shared site slice. Consequently
\[
 \tfrac12(D(\tau_L)+D(\tau_R))=D(\tau)-k.                              \tag{5}
\]
Maximize $\log Z(\tau)+\alpha D(\tau)/2$ over the finite set of sign arrays on the given torus. If a maximizing array has a negative cube, cut across it in one of its three directions. Equations (4) and (5) put the maximum strictly below the mean of two admissible values. Hence every maximizer is closed. For a maximizer both reflected doubles are again maximizers for *any* such cut.

Reflect a maximizer once in each of the four directions, retaining either double each time. After reflection in direction $i$ the product on every coordinate $ij$ two-torus is positive. All internal $ij$ faces pair, the crossing ones have positive sign and the possible site plane contains no $ij$ face. Reflection in another direction preserves already positive plane products in planes transverse to that direction, since it just copies the planes. Thus the final closed array has trivial periods. It is a coboundary. For completeness, over $\mathbb F_2$ the circle cochain complex splits, by choosing complements to kernel and image, into two one-dimensional cohomology generators (degrees zero and one) and contractible pairs. Tensoring the four complexes, a summand with a pair contracts on that factor. Degree two in the remainder has the six products of degree-one pairs, detected by the coordinate planes (use a single edge for the circle one-cochain). So zero periods imply exactness. A link sign change absorbs a coboundary. The maximum equals $\log Z(+)$, proving (1) with $\alpha/2$.

### 1.4 A rate that survives cutoff removal

**PROVED.** Here is a short proof of the large-coupling supplement, using the directional deletion method of row 1345. If $E$ is a set of plaquettes all parallel to one common direction, replace their factors by 1. Then
\[
       Z_{\rm del}(\tau)\le A(\beta)^{-|E|} Z(+),\qquad
       A(\beta)=\int e^{\beta q(U)}\,dU .                              \tag{6}
\]
Use that direction as time, of period $s$. On the vertex-invariant spatial Hilbert space let $C$ be the tensor product of link convolutions with kernel $e^{\beta x\cdot y}/A$. It is positive trace class by the Gaussian square above (the square factor is Hilbert–Schmidt) and fixes constants. Restriction accounts for integration of the vertex frames, which commute as a projection with these convolutions. A crossing sign translates the corresponding link by $-1$ and a deletion projects onto its constants, losing one scalar $A$. These commute with $C$ and with vertex averaging. After removing the scalars the trace is $\operatorname{Tr}\prod_t H_t U_t$, where $H_t=C^{1/2}M_t C^{1/2}$, $M_t$ is the spatial weight of slice $t$, and each $U_t$ a contraction made of these projections and signs. Trace Hölder gives the bound $\prod_t(\operatorname{Tr}H_t^s)^{1/s}$. Restoring the full electric scalar in each factor gives the mass for one spatial pattern repeated at every time with positive temporal signs. Each such mass is at most $Z(+)$ by §1.3. The deleted scalar factors give (6).

Select at least $D/19$ negative cubes with disjoint faces, greedily, since each face is in four cubes. In each, the six face holonomies transported to a common vertex, oriented and ordered by pasting the cube boundary, multiply to one. For instance start with the bottom, paste the four side faces successively along their common paths with the growing disk, and close with the top. Conjugation transports each new boundary word to the base point, shared paths cancel. The signed product is $-1$. Bi-invariance of the Euclidean chord implies some face has $1-\tau_p q(U_p)\ge1/18$. With $h$ selected cubes sum over at most $6^h$ choices of offending faces. At least $h/2$ chosen faces share a direction by incidence counting. Delete those factors after bounding each by $e^{17\beta/18}$. By (6)
\[
       Z(\tau)/Z(+)\le (6\sqrt{e^{17\beta/18}/A(\beta)})^h
       \quad\text{if the base is below one}.
\]
The Haar cap $q>35/36$ has fixed positive mass, giving $c(\beta)\ge c_\infty\beta$ for sufficiently large $\beta$. Together with §1.1 and compactness this proves (1), for example with a single absolute $c_*>0$ times $\min(\beta^6,\beta)$. No useful numerical value in the intermediate range is claimed. $\square$


## 2. Applying the two-polynomial argument to Wilson sheets

### 2.1 What a thin source forces

Tile the torus by $B^4$ fine-site blocks, with $n\ge 3$ blocks in each direction. A coarse plaquette specifies two crossing cuts and the two remaining block coordinates. Its packet consists of all $B^2$ fine plaquettes crossing those cuts there. Reverse the signs in the packets selected by a coarse bit array $u$, and call the mass $Z_B(u)$. Write $Z_0=Z_B(0)$. All chains here have coefficients in $\mathbb F_2$.

**PROVED.** One has, with $w=\exp(-c(\beta)B)$,
\[
   Z_B(u)/Z_0\le w^{|du|},\qquad
   Z_B(u)=\sum_{\partial S=0} W(S)(-1)^{u\cdot S}.                      \tag{7}
\]
A fine cube straddling all three cuts reads the coarse cube, with $B$ choices of its last coordinate. All others have their packet faces in identical pairs or have none. Thus the counting in (1) is exact here. A change by $d$ of a coarse link array is absorbed by multiplying the links across the indicated block faces by their signs. Fourier inversion gives (7) with
$W(S)=2^{-6n^4}\sum_u Z_B(u)(-1)^{u\cdot S}$.
This sign map and the Fourier observation are predecessors' work, rows 1345 and 1358 §2. The weights $W$ may have either sign.

There are two very different consequences. First, in the **positive** law on $u$ proportional to $Z_B(u)$,
\[
 \Pr(du\ne0)\le 64[(1+w)^{4n^4}-1].                                    \tag{8}
\]
For each admissible $du$ there are 64 cosets of exact arrays, each of equal cardinality. The denominator includes the exact arrays and (7) bounds each nonzero class of defects. Consequently a bounding sheet has $W(S)/W(\varnothing)$ within twice (8) of one. At fixed $\beta>0$ the conclusion now holds as $B$ grows with $n^4w\to0$, including the intermediate couplings.

Second, consider the **signed** law on sheets $S$ of weights $W(S)/Z_0$ and read *only* the coarse plaquettes in a fixed three-dimensional coordinate slice or any subset $F$ of them. For $m=|F|$ and each prescription $s\in\{0,1\}^F$, its marginal is
\[
 p_F(s)=2^{-m}\sum_{\operatorname{supp}u\subset F}(-1)^{u\cdot s}Z_B(u)/Z_0,
 \qquad |2^m p_F(s)-1|\le (1+w^2)^m-1=:\eta_m .                         \tag{9}
\]
Each selected face of $u$ has two distinct transverse cubes which see just that face. This proves (9) by (7). In particular the marginal is positive if $\eta_m<1$. The error is **relative even on very rare events**. There is no absolute-value estimate on the rest of the expansion. For $m\le 3n^3$ the cost is paid with $n^3w^2\to0$. These are marginal *Fourier occupancies*, not the distribution of measurements on Wilson links.

### 2.2 A forced zero before any cluster estimate

CITED motivation. In the supplied paper p. 100, property (S3) of §12.7 (distinct from slab Corollary S3 in the local record), **each** bad component may be multiplied by an arbitrary complex number depending on its data of modulus up to $\exp(3c_8 P^2|o|/4)$ without producing a zero. The eventual application only marks aware components. Can one prove such stability by taking the bad components to carry the Fourier sheets of (7)?

**Theorem 2 (PROVED).** Consider any absolutely summable expansion of the full $Z_B(0)$ resolving the Fourier occupancies on $F$ with marginal (9). For example it may resolve all of (7), summing over arbitrary hidden data with signed or complex weights. In each term let every occupied test face belong to a component, and let occupied test faces sharing a link belong to the same component. The list of occupied test faces owned by a component must be readable from its data. Components may include unused faces, join arbitrarily distant pieces and have additional labels. Suppose that marking any one component type by data is allowed, independently for all components, with modulus up to $\exp(\kappa s_o)$ where $s_o$ is at least the number of its occupied test faces divided by a fixed constant $d$. For each fixed $\kappa>0,d<\infty$ ($d>0$), **nonvanishing under all these marks is impossible** as $n\to\infty$ with $\eta_{3n^3}\to0$. In fact there is an affine marking polynomial with a zero of modulus at most 7 for components of linear extent, and one with a zero of modulus at most $2[4(L+1)]^L$ for components carrying at least $L^2$ faces, $L=\lfloor n/3\rfloor$. The latter radius is $\exp(o(L^2))$. Both tests leave all other components at weight one.

*Proof.* Use coordinates 1, 2, 3 within the slice. Extrude each edge of a square grid of $L$ by $L$ unit cells in directions 1,2 by one unit in direction 3. These faces are our test bits, open when occupied. Edges meeting at a vertex give faces sharing a link.

Here are the elementary crossing facts used below. With independent fair edges the probability of a left-to-right crossing of the square is at least $1/2$. To see it, if the vertices reachable from the entire left side miss the right, draw the duals of the edges between this set and its complement. They are closed primal edges. Every interior dual vertex has even degree (changes around one square). The top and bottom exterior vertices, each obtained by joining the dual exits on that side, have odd degree by the side-to-side change. No exits occur through the left or right. So a dual top-to-bottom crossing exists. Conversely it blocks a primal crossing by planar separation. With the dual exits unwired for the endpoints this crossing is in a rectangle of width $L-1$ and height $L+1$, measured in edges, with horizontal edges along the terminal rows unnecessary. Its probability is at most the probability of a vertical crossing of the square by restricting height and enlarging width. Rotation proves the bound. Increasing events of independent bits are positively associated. Induct on the bits by conditioning on the last. The covariance of the two conditional means is a quarter of the product of their nonnegative increments. Hence both perpendicular crossings occur with probability at least $1/4$.

For the first mark, recognize a component whose own occupied faces give both crossings in this grid. Every horizontal crossing meets every vertical crossing in a vertex, so if both exist there is exactly one such component. The normalized partition polynomial is exactly $1-p+pz$, where $p$ is the signed marginal of the double crossing. This equality is termwise before summation. By (9), for $\eta_m\le1/2$, $1/8\le p\le1$. Its zero has modulus at most 7. A marked component contains at least $L$ faces.

For the area test, use $L$ consecutive extrusion layers. In a single grid at least one particular left-side vertex has probability $\ge1/[2(L+1)]$ of connection to the right by a union bound. Use that same vertex in each layer. Require also that the first horizontal edge from it be open, whether or not it is used by the path. Positive association gives probability at least $1/[4(L+1)]$ per layer. These events use disjoint independent bits in the fair law. Within each layer the extra edge meets the path at the chosen vertex. Between consecutive layers the extra faces share a horizontal edge. Thus the entire event occurs in a unique component and can be tested on that component alone. It uses at least $L^2$ distinct faces. Again the polynomial is $1-p+pz$, now with
\[
 p\ge (1-\eta_m)[4(L+1)]^{-L}.
\]
This proves the claimed bound and contradicts the stated exponential marking budget for large $L$. The normalization in both tests is the original Wilson mass. No other activities have been set to zero. $\square$

**Scope.** Even exponentially accurate *additive* errors per sheet can be dangerous. The first test needs only a fixed small error on a single event, the second uses (9). If a fixed-diameter group of elementary faces is counted as one block, $d$ can absorb its bounded capacity. The theorem allows arbitrary cancellations within any prescribed test pattern. It does not require that the component weights form a product. The same conclusion holds for expanded components whose *net* occupied faces obey the stated ownership rule. If distant components can overlap on test links and cancel there, the rule must be proved for the objects actually marked. In particular no conclusion follows for components defined **after quotienting by all local boundaries**.


## 3. Zeros even with one common real interpolation

A possible objection to Theorem 2 is that its mark looks for a deliberately chosen event. Here the only change is to multiply the odd part of each selected packet by the **same scalar** $t\in[0,1]$. The interpolation is strictly positive on the real interval. In one result all packets are selected. In another result even the ratio left after cancellation is singular close to an interior interval, without a single topological twist.

For a set $J$ of coarse faces put
\[
 P_J(t)=Z_0^{-1}\sum_S W(S)t^{|S\cap J|}
       =[(1+t)/2]^{|J|}Q_J(x),\quad x=(1-t)/(1+t),\qquad
 Q_J(x)=\sum_{u\subset J} x^{|u|} Z_B(u)/Z_0.                            \tag{10}
\]
Indeed on one packet with exponent $X$ the replacement is $\cosh X+t\sinh X$. Thus one is varying the actual integrated Wilson weights, with all unselected packets untouched. The common bulk factor in (10) has no zeros near $[0,1]$. We use a result on propagation of smallness to distinguish a volume factor or a common zero from a genuine obstruction.

### 3.1 Analytic estimate used below

**Lemma 2 (PROVED).** Let $R_n$ be a quotient of polynomials, after any common factors have been cancelled, positive and finite on $[a,b]\subset[0,1]$. Let the total degree be $O(n^k)$, $k$ fixed. Suppose $\log R_n$ is $O(e^{-c n})$, $c>0$, either on a fixed real subinterval of positive length or in the complex disk of radius $c' n^{-k'}$ at $a$ (the branch real at $a$). If $|\log R_n|$ is bounded below by a positive constant somewhere on $[a,b]$, there is a zero or pole within $O(1/\log n)$ of $[a,b]$ for large $n$.

*Proof.* Suppose instead there is none up to distance $\delta=A/\log n$ with $A$ sufficiently large. In the half-sized tube the logarithm is single-valued, with derivative bounded by twice the total degree divided by $\delta$ by summing reciprocal distances to zeros and poles. Starting at a small value, its modulus is bounded by $M=n^{k+2}$ there for large $n$. Set $r=\delta/16$.

For real smallness center a disk at the midpoint of the small interval. In the upper half disk of radius $4r$, the subharmonic function $\log(|\log R_n|/M)$ is nonpositive, and at most $-cn/2$ on the diameter. In the scaled upper unit half disk a harmonic majorant is $-(cn/2)(1-X^2+Y^2-2Y)$, since the bracket is at most one on the diameter and nonpositive on the semicircle. On radius $1/4$ it is bounded below by a positive constant. Reflect for the lower disk. This gives smallness $M e^{-c_1n}$ on radius $r$. For the small complex disk alternative use the three-circles inequality between that disk and radius $4r$ to reach $r$ with bound $M e^{-c_2 n/\log n}$. The inequality follows by comparison of the logarithm of the modulus with the harmonic affine function of log radius on the annulus.

Move in steps at most $r$ along the segment. At each step compare radii $r,2r,4r$ at the old center. The new disk of radius $r$ inherits at least half the exponent in $M e^{-E}$. There are at most $16/\delta+2$ steps to any point. Choose $A>32\log 2$. The final exponent still dominates $\log M$, a contradiction. $\square$

### 3.2 Two bridges inside a contractible box

**Theorem 3 (PROVED).** There are three sets $J,J_1,J_2$ of coarse faces, all in a contractible box, $J$ differing from the disjoint union $J_1\cup J_2$ by only **16 faces**, such that the rational function
\[
                        Q_J(x)/(Q_{J_1}(x)Q_{J_2}(x))                    \tag{11}
\]
has an uncancelled zero or pole within $O(1/\log n)$ of a fixed closed subinterval of $(0,1)$ when $c(\beta)B\ge n$ and $n$ is sufficiently large. Thus there is no size-independent complex neighborhood of the whole interpolation with such zero-freeness, even for the positive, untwisted integrals. The common coordinate change to $t$ preserves this conclusion. No outside construction enters.

*Proof.* First isolate a general estimate. At real $0\le x\le1$ let $C_J$ be the binary space of closed arrays supported in $J$. For any translate inside $\{0,1\}^J$,
\[
      \sum_{u\in v+C_J} x^{|u|}\le\sum_{u\in C_J}x^{|u|}.
\]
Expand the coset indicator in characters of the orthogonal space. Before the translating sign the Fourier sums are products of $1+x$ and $1-x$, all nonnegative. If every member of $C_J$ is exact on the torus, the contribution of $C_J$ itself to $Q_J$ is precisely the right side. Each other coset has a fixed nonzero $du$ and costs $w^{|du|}$ by (7). Therefore
\[
       1\le Q_J(x)/\sum_{u\in C_J}x^{|u|}
            \le (1+w)^{4n^4}.                                         \tag{12}
\]
In particular the relative error here is exponentially small, regardless of the number of terms in the denominator.

Use the dual four-lattice. In directions 1,2 take two disjoint square grids $G_1,G_2$ of side $L=\lfloor n/5\rfloor$ edges one above the other, with a gap of two lattice steps. Join their facing left corners and their facing right corners by two vertical paths of length two. Call the union $G$. In directions 3,4 take the boundary $C$ of a unit square. The dual faces of $J$ are all products of one edge of $G$ and one edge of $C$. Define $J_i$ similarly using $G_i$. This fits in a box with no wrap. Each bridge edge supplies four faces. A closed array means an even number of dual faces at every dual edge. Over a given edge of $G$, closure at its four copies forces all four face bits equal. Closure at the other edges says exactly that the chosen graph edges form an even subgraph $D$. Conversely $D\times C$ bounds $D$ times the filled square. Thus the polynomial in (12) is
\[
            A_G(v)=\sum_{\partial D=0}v^{|D|},\qquad v=x^4.
\]
Write $B_i(v)$ for the analogous sum with precisely the two facing corners odd in $G_i$. An even subgraph uses both complete bridges or neither. Hence
\[
       A_G/(A_{G_1}A_{G_2})=1+v^4(B_1/A_{G_1})(B_2/A_{G_2}).             \tag{13}
\]

For $v\le1/8$ a subgraph with two odd corners contains a simple connecting path of length at least $L$. Removing a selected path leaves an even subgraph. Counting paths by $4^j$ at length $j$ gives $B_i/A_{G_i}\le\sum_{j\ge L}(4v)^j$. For $v=99/100$ each ratio is bounded below by $1/2$, as follows. Open each edge independently with probability $v$ and count the even subgraphs of the open set. Their mean number is $A_{G_i}$. The number with the two prescribed odd vertices is the same if the vertices connect (toggle a path), zero otherwise. The even count is increasing, so positive association proves the ratio is at least the ordinary connection probability.

To check the latter for two corners on one side, take the open cluster of one corner when the other is absent. Its edge cut gives dual closed paths as in §2.2. There are odd numbers of exits on the common side and on the complementary boundary arc. Pairing at even interior vertices gives a dual path from the side to the complementary arc. Erase loops. For a path of $j$ crossed edges, its starting edge lies within $j$ steps of an end of the side unless it can reach the opposite side, in which case $j\ge L$ also suffices for the count. There are at most $2j$ starting edges and at most $4^{j-1}$ continuations each. The failure probability is bounded by $\sum_{j\ge1}2j4^{j-1}(1-v)^j=2(1-v)/(1-4(1-v))^2<1/2$.

By (12) the log of (11) differs from the log of (13) by at most $12n^4w$. Apply Lemma 2 on $[(1/16)^{1/4},(99/100)^{1/4}]$, using the small interval up to $(1/8)^{1/4}$ and the high endpoint. The polynomial degrees are $O(n^2)$. This proves Theorem 3. $\square$

**What this rules out.** A convergence argument uniform under arbitrary local deletions and restorations of odd packet weights all the way to Wilson fails even in a contractible region. A marked-component expansion that never varies the ordinary background this way need not encounter these zeros. For fixed $x$ and a pre-existing *closed* twist $h$, the same comparison gives $Q_{J,h}(x)/\sum_{u\in C_J}x^{|u|}=Z_B(h)/Z_0+O((1+w)^{4n^4}-1)$, where $u$ in (10) is replaced inside $Z_B$ by $h+u$. Indeed the closed terms are exact translates and (7) bounds the rest. So these large responses can be common to two flux sectors. The use of a ratio in (11) proves noncancellation for the **two bridges**, not for the flux ratio.


### 3.3 A homogeneous test on the actual twisted cube

This result removes the selection of a special patch. It uses **all packets with one parameter**, a neutral projection and two ways of tiling the *same* fine box. In contrast with (11), the contradiction comes from the actual period masses. It needs no assumption that a twist costs little.

Let the fine side be $N=2nB$ and take either $j=n$ or $j=2n$ blocks per side. On the $j$-grid write $Z^{(j)}(u)$ for the packet mass. For closed $u$ in class $h$, this is the ordinary fine twisted mass $Z_h$ for both grids. Indeed each fine coordinate two-torus sees the coarse plane product once, and the lifts are closed. For fixed spatial magnetic bits $M$ and all eight possible temporal bits $e$ let
\[
 Z_M^{\rm neu}=\tfrac18\sum_e Z_{(M,e)},\quad a_M=Z_M^{\rm neu}/Z_0,\quad
 S_*=\sum_{h\in H^2}Z_h/Z_0 .
\]
This is precisely the electric projection in `drafts/push/2672-twisted-cube.md`, §6c, for $M=(1,1,1)$. Define the full packet polynomial
\[
 Q_{M,j}(x)=\frac1{8Z_0}\sum_e\sum_{u\subset \mathcal P_j}
               x^{|u|}Z^{(j)}(h_{M,e}+u),                              \tag{14}
\]
using any closed representatives. By (10) this corresponds to activating the odd part of every packet, in the presence of the twists. The two grids give the same physical integral at $x=0$.

**Theorem 4 (PROVED).** For **every** $M\ne0$, if $c(\beta)B\ge n^5$ and $n$ is large, the rational function
\[
                      R_n(x)=Q_{M,n}(x)^{16}/Q_{M,2n}(x)               \tag{15}
\]
has an uncancelled zero or pole within $O(1/\log n)$ of $[0,1]$. Equivalently this holds for the corresponding ratio in $t$. The exponent 16 removes every common bulk factor per coarse site. The power five is a convenience to dispense with any lower bound on $a_M$. When $a_M$ is bounded below it suffices that $c(\beta)B\ge n$ up to a fixed constant factor. All assertions concern a sequence of finite integrals.

*Proof.* At $x=0$ the answer in (14) is $a_M$. At $x=1$ translating by $h_{M,e}$ disappears. The number of exact arrays on the $j$-torus is $2^{3j^4-3}$, since the closed links consist of $j^4-1$ vertex bits and four periods. Counting as in (8) gives
\[
 Q_{M,j}(1)=2^{3j^4-3}(S_*+\epsilon_j),\qquad
 0\le\epsilon_j\le64[(1+w)^{4j^4}-1].                                 \tag{16}
\]
Thus
\[
 \log R_n(1)-\log R_n(0)=15\log\frac{S_*}{8a_M}+o(1)
                             \ \ge\ 15\log(9/8)+o(1).                  \tag{17}
\]
Indeed the eight magnetic-$M$ terms omit $Z_0$, and each is at most $Z_0$. This uses $M\ne0$. It does not replace the eight-sector mean by a sum.

Suppose (15) after cancellation has no zero or pole in the $\delta=A/\log n$ neighborhood of $[0,1]$. As in Lemma 2 the derivative of its log is at most $C n^4/\delta$ on the segment. Since $1\le S_*\le64$, (16) bounds $\log R_n(1)$ by a constant. Consequently $-\log a_M\le C n^4\log n$. This bound was deduced **under the contrary hypothesis**, including if the individual polynomials have common zeros. It does not use the slab bound of the record.

Let $D_j(x)=\sum_{du=0}x^{|u|}$ on the coarse torus. On $|x|\le r_n=1/(1000 n^4)$ the total absolute monomial sum of unrestricted arrays is at most $\exp(96/1000)$ for either grid. Nonclosed arrays in (14), divided by $a_M$, therefore contribute at most $2w/a_M$. For closed arrays with nonzero periods one needs an estimate independent of $a_M$. Here is the detail that prevents an illicit division by a small sector.

Any nonzero period requires at least $j^2$ faces, one per parallel plane. Consequently the Taylor polynomial of $Q_{M,2n}/a_M$ below degree $4n^2$ consists only of exact arrays with unit coefficients per array, up to the nonclosed terms just bounded. Its magnitude is at most 2 on $|x|\le r_n$. The normalized ratio $R_n(x)/R_n(0)$ has modulus at most $n^{C'}$ there by integrating its log derivative from zero. In
\[
 (Q_{M,n}/a_M)^{16}=(R_n/R_n(0))\, Q_{M,2n}/a_M
\]
take the coefficient of degree $l=|M|n^2\le3n^2$. On the right one can use the truncated polynomial, then Cauchy's estimate gives at most $2n^{C'}r_n^{-l}$. On the left all coefficients are nonnegative. One factor can insert the union of the $|M|$ standard stacks with periods $(M,0)$ (distinct orientations), and the $e=0$ summand then has mass $Z_0$. The other factors have constant term one. Thus $1/(8a_M)\le 2n^{C'} r_n^{-3n^2}$. This step uses the strict inequality $3<4$.

Now shrink to $|x|\le r_n^5$. The total monomial sum from degree $j^2$ on this disk is at most $2r_n^{4j^2}$ by comparison at $r_n$. Even after division by $a_M$ it is exponentially small. Together with the nonclosed bound this gives
\[
             Q_{M,j}(x)/a_M=D_j(x)+O(e^{-c_1 n})                      \tag{18}
\]
on the smaller disk. If $a_M$ is bounded below one can directly use the tail bound and $2w/a_M$ with the weaker thickness assumption.

For use in (18), the Taylor coefficients of $\log D_j$ of degree $k< n/4$, divided by $j^4$, are identical for $j=n,2n$. To prove this put separate indeterminates on the faces before taking a formal log. If the support of a monomial splits into two sets with no common incident three-cube, setting all other variables to zero makes the closed-array polynomial factor. Mixed log coefficients vanish. Each surviving support is connected by steps across one cube, so from a marked face it lifts uniquely to the infinite lattice at these orders. Indeed adjacent centers differ by at most one in every coordinate, and two paths along a tree plus one additional edge have length at most $2k+1<n$ for large $n$. Closure with the remaining variables zero is then the same on the lift. To count without any periodicity assumption on a shape, apportion the coefficient equally to the distinct faces of its support. At each possible root face the apportioned sum is independent of the period. There are $j^4$ roots per orientation. This proves the coefficient assertion. On $|x|\le2r_n$, $|D_j-1|\le e^{192/1000}-1<1/2$, so the logs are bounded. The vanishing to order at least $\lfloor n/4\rfloor$ gives
\[
          16\log D_n(x)-\log D_{2n}(x)=O(2^{-\lfloor n/4\rfloor})
                 \quad (|x|\le r_n).
\]
Together with (18) on the smaller disk this proves the small-disk hypothesis of Lemma 2 for $R_n/R_n(0)$, contradicting (17) for large $A$. $\square$



### 3.4 Physical quantifiers and the remaining escape

**PROVED.** No tuning of the physical scale is used. Fix a physical side $R$ and any sufficiently large integer $n$. Keep the two packet meshes $R/n,R/(2n)$ fixed as the cutoff tends to zero. For any bare $\beta$ bounded below by a positive constant, (1) makes the thickness requirement in Theorem 4 hold eventually. The conclusion is uniform in all finer cutoffs. If necessary put cuts at the rounded positions of the $2n$-grid, keeping every other one for the coarser grid. Replace $B$ by the minimum length of the fine intervals. Each negative cube still costs at least $B$ fine cubes. Period counts, polynomials, and log coefficients of the closed arrays are unchanged. Thus even divisibility of the fine torus is dispensable. One can first remove the cutoff at **each** fixed physical box and then grow $R$ at fixed physical packet mesh. These statements about zeros are bounds on the finite regularizations. They do not assert convergence to a particular analytic continuum partition function.

If a neutral mass is bounded below in units of $Z_0$ on refinement at fixed $R$, the normalized polynomials at a fixed packet mesh have subsequential coefficient limits by (7). In each such limit all nonclosed terms disappear. The argument of §3.3 applies directly to the resulting polynomials with zero error, with the same $A$ for the zero test and without a lower bound uniform in $R$. It only needs the two meshes to use the same limiting period masses on each box and $a_M>0$ there. For example (223) of `drafts/push/2688.md` §65 would give the fixed-$R$ positivity relative to that section's inputs. It is **not** used in the finite results.

**FAILED as a proof of coldness.** Theorems 2–4 pinpoint different pitfalls. Theorem 2 is at the original weights and requires freedom to mark components carrying the local Fourier data. Theorem 3 tests arbitrary choices of the packets to be varied. Theorem 4 needs only one scalar for all packets and the actual neutral twisted cube, but varies it all the way between omission and full strength. It applies even if the common zeros in the two resolutions are first removed. It says nothing against an estimate on a small disk at the Wilson end.

The strongest escape is precisely the restriction in the last part of §12.7. Sum local boundaries or other densely occupied terms first. Allow **only** components that actually see a *closed* twist to vary. There is a simple reason the above tests cannot refute that route. If all closed masses agree and all open masses vanish, the response to a closed twist is exactly trivial. Yet the entire array function is then proportional to $\mathbf1_{du=0}$. It has (9) with zero error, the two-grid obstruction (17), and all the two-bridge effects. The projection to closed sources in this example leaves just a constant. In fact the local factor $\mathbf1_{du=0}$ is the product of $(1+(-1)^{(du)_c})/2$ over cubes. Its Fourier bits can be generated by independent fair cube boundaries that overlap. Calling them an ordinary background bypasses the ownership assumption in Theorem 2. This is why a claim against *all* flux expansions would be false.

## 4. Trying the screening step directly in four dimensions

The previous results are for pure Wilson theory. The next theorem concerns a proposed **intermediate Abelian description**, not a representation of SU(2) that I know how to construct. The purpose is to test what the one-step argument of §10 would actually prove if both electric and magnetic loops were under control. In particular the magnetic defects below are dynamical and can destroy exact closedness of the observed two-form.

### 4.1 A precise two-species test

Take a periodic four-dimensional cubic lattice, with real oriented plaquette space $V$ (one positive orientation per plaquette), standard Euclidean inner product, and $E=\operatorname{im}(d:C^1\to V)$. Constants and all other orthogonal modes belong to $E^\perp$. Use electric sheets $v$ and magnetic sheets $u$ in $V$ satisfying
\[
                            u\cdot v\in 2\pi\mathbb Z                     \tag{19}
\]
on the support of an array $a_{uv}$. For example take $u\in2\pi\mathbb Z^{\mathcal P}$ and $v\in\mathbb Z^{\mathcal P}$. The electric current is $\partial v$ and the magnetic current is dual to $du$. Both are closed lines by the square-zero identity. This includes joint systems of lines, not only single loops.

Allow signed or complex coefficients with $\sum |a_{uv}|(1+|u|^2+|v|^2)<\infty$ on each finite lattice. For each row and column require separately that
\[
       L_u(f)=\sum_v a_{uv}e^{iv\cdot f},\qquad
       K_v(g)=\sum_u a_{uv}e^{-iu\cdot g}                               \tag{20}
\]
be strictly positive real functions (unused rows and columns omitted). With $\kappa>0$, the two positive laws are the normalizations of
\[
\begin{array}{ll}
 \displaystyle \sum_u e^{-\kappa |f|^2/2} L_u(f)\,d_E f,
                                  &f\in u+E,\\[2mm]
 \displaystyle \sum_v e^{-|g|^2/(2\kappa)} K_v(g)\,d_{E^\perp}g,
                                  &g\in v+E^\perp .
\end{array}                                                             \tag{21}
\]
Keep the label in each law. Integrals are Euclidean Lebesgue on the indicated translates. Observe the real field $F=\sqrt\kappa f$. The other field is $G=g/\sqrt\kappa$. Require the following **upper** bounds on second derivatives in unit directions, for all labels and all points in the respective planes,
\[
 D_h^2(-\log L_u)(f)\le b_e \ (h\in E),\qquad
 D_k^2(-\log K_v)(g)\le b_m \ (k\in E^\perp),                            \tag{22}
\]
with finite nonnegative constants. These hypotheses can be checked on the two partial sums, before doing either Maxwell integral. They impose no correlation length. The bounds on the curvature of the log, the two positivities, and visibility of the real flux are substantial assumptions.

**Theorem 5 (PROVED).** Put $C=\operatorname{Cov}(F)$, $D=\operatorname{Cov}(G)$. Then
\[
 C+D=I,\quad
 \langle h,Ch\rangle\ge l=\frac{1}{1+b_e/\kappa}\quad(h\in E),\qquad
 \langle k,Ck\rangle\le u_*=\frac{\kappa b_m}{1+\kappa b_m}
                         \quad(k\in E^\perp)                            \tag{23}
\]
for unit vectors. If $b_e b_m<1$ then $l>u_*$. If the difference is bounded below by $\Delta>0$, on **every** sufficiently large scale there are unit-norm smearings of $F_{12}$ in two boxes separated by a fixed fraction of that scale whose connected correlation is bounded below in modulus by a positive number depending only on $\Delta$. The constants do not depend on the torus or cutoff. A precise continuum reading follows in §4.3.

*Proof of (23).* Couple $f$ to the real Fourier source $y$ by $e^{iy\cdot f}$. For fixed $u,v$ the integral of the Gaussian times $e^{i(v+y)\cdot f}$ over $u+E$ is a common constant times
\[
              \int_{E^\perp} e^{-|v+y+z|^2/(2\kappa)}
                                   e^{-iz\cdot u}\,dz .
\]
Indeed integrate the parallel Gaussian first. Integrating the displayed orthogonal Gaussian reproduces $e^{-\kappa|P_{E^\perp}u|^2/2}$, the phase $e^{iP_{E^\perp}(v+y)\cdot u}$ and the same parallel exponential. The two Gaussian constants are independent of the sheets and the source. Change variables to $g=v+z$. By (19), $e^{-iz\cdot u}=e^{-ig\cdot u}$. Absolute summability justifies the sums and integrals. After normalization and $y=\sqrt\kappa\,s$ one gets the exact identity
\[
             \mathbb E e^{is\cdot F}
                   =e^{-|s|^2/2}\mathbb E e^{-s\cdot G}.                 \tag{24}
\]
Differentiating the logarithm twice at zero proves $C+D=I$ including the contact term. Both covariances are positive, hence each is a contraction. The Gaussian bounds and absolute summability justify derivatives in a neighborhood of zero.

For fixed $u$ use integration by parts along $h$ on its full plane, with $S=\kappa |f|^2/2-\log L_u(f)$. Then
\[
 1=\mathbb E_u[(h\cdot(f-\mathbb E_u f))D_h S],\qquad
 \mathbb E_u (D_h S)^2=\mathbb E_u D_h^2 S\le\kappa+b_e .
\]
For clarity about a possibly tiny positive $L_u$, the second equality follows by integrating $\partial_h[(D_hS)e^{-S}]$ over lines. The end term vanishes by Gaussian decay and boundedness of $L_u,D_hL_u$. The upper bound on $D_h^2S$ bounds the integral of the nonnegative square on growing intervals and also the negative part of $D_h^2S$. Integrate the other coordinates by the same bound (or use compact cutoffs tending to one with bounded derivatives). Cauchy–Schwarz and then the law of total variance give the first inequality in (23), with the factor $\kappa$ from $F$. On the dual plane apply exactly the same integration to $k$, with Gaussian curvature $1/\kappa$. It gives $\langle k,Dk\rangle\ge1/(1+\kappa b_m)$. Equation (24) gives the second inequality. The difference is $(1-b_e b_m)/[(1+b_e/\kappa)(1+\kappa b_m)]$. $\square$


### 4.2 From the two bounds to two separated boxes

**PROVED.** Here is a local version of the transverse test. It needs neither translation invariance nor a Fourier limit of a zero mode. Work inside a cube of side $r$ lattice units with all periods at least $2r+4$. Put $d_0=r+1$ and take the unit product taper
\[
 b(x)=\prod_{j=1}^4 \sqrt{2/d_0}\,\sin(\pi x_j/d_0),
                 \qquad 1\le x_j\le r ,
\]
zero outside. Its normalization follows by summing $\sin^2$. Each forward or backward difference has norm $2\sin(\pi/(2d_0))\le\pi/d_0$ by the one-dimensional Dirichlet difference equation. Complexify the tests (the real symmetric form bounds apply to real and imaginary parts). Set
\[
        v_i(x)=b(x)e^{i\theta x_i/d_0}\,e_{12},\qquad i=1,3 ,
\]
where $e_{12}$ is the unit plaquette polarization. Assume $d_0\ge\theta$.

* For $i=1$, differentiate the one-form $b e^{i\theta x_1/d_0}e_2$. Its exterior derivative is $(e^{i\theta/d_0}-1)v_1$ plus three taper differences of total norm at most $\sqrt3\pi/d_0$ in quadrature.
* For $i=3$, apply the adjoint exterior derivative to the three-form $b e^{i\theta x_3/d_0}e_{123}$. Its image is in $E^\perp$ by $d^2=0$. The term in polarization 12 has multiplier $e^{-i\theta/d_0}-1$ and the remainder has the same bound.

Thus $v_1,v_3$ have distances at most $\eta=\sqrt3\pi^2/(2\theta)$ from $E,E^\perp$, respectively. Normalizing the approximants costs at most another $\eta$. For a contraction the change in a unit quadratic form is at most twice the distance. Choose $\theta$ so $8\eta\le\Delta/4$. By (23),
\[
                   v_1^* C v_1-v_3^* C v_3\ge3\Delta/4 .              \tag{25}
\]
This is one field polarization in both measurements. A large local contact term cannot make the difference.

Partition each coordinate interval into $q$ consecutive intervals as equal as possible, $q\ge 6000\theta/\Delta$ an integer, and take $r\ge 2q$. Call two subboxes near if their four indices differ by at most one each. On a near pair $B,D$ replace each phase in one of the two bilinear forms by the same constant phase evaluated at one point in $B$. The index range in any coordinate is at most $2\lceil r/q\rceil$. The cost for both forms together is at most
$16\theta\|b_B\|_2\|b_D\|_2/q$ by $|e^{it}-1|\le |t|$ and $\|C\|\le1$. The two replacements agree. Summing over near ordered pairs costs at most $16\cdot81\theta/q\le\Delta/4$ since no box has more than 81 neighbors including itself and $\sum\|b_B\|^2=1$. There are at most $q^8$ remaining pairs. Some one of the two modulations has
\[
        |(v_i|_B)^* C(v_i|_D)|\ge\Delta/(4 q^8)                          \tag{26}
\]
on boxes separated along one coordinate by at least $\lfloor r/q\rfloor$ lattice steps. Take a real or imaginary part of each vector, losing at most a factor four, then normalize. This proves the last assertion of Theorem 5. $\square$

### 4.3 Physical units and observability

**PROVED under the stated identification.** Suppose the hypotheses hold along refinements with $\Delta>0$ fixed. Suppose the connected two-point functions of the canonically normalized fluxes
\[
                F_a(\varphi)=a^2\sum_x F_{12}(x)\varphi(ax)
\]
converge on smooth compactly supported tests to those of a physical local field, in arbitrarily large boxes with the infinite-volume limit taken so the support fits. The exponent 2 is half the dimension. The same reasoning works directly on a fixed physical coarse mesh when the field is measured on that mesh. Take $r=\lfloor R/a\rfloor$ at **fixed physical** $R$. With cellwise constant embedding a lattice unit vector of weights is an $L^2$ unit test, with values $a^{-2}v(x)$ on the cells. The finitely many cut tapers above converge in $L^2$ to the corresponding modulated cut sine products. Smooth approximation suffices because of $\|C\|\le1$ and convergence of the discrete $L^2$ norms for smooth tests. Explicitly, comparison with a fixed smooth approximation costs at most the two norm errors times the other test norms, and these errors converge by Riemann sums. Hence the maximum of the finite list in (26) passes to the limit. One may smooth the cuts with a smaller fixed separation, keeping half the bound. The separation grows like $R/q$ with no loss in the correlation.

For a reflection-positive Euclidean theory with a simple vacuum and a gap $m$, two such centered smooth tests separated by $s$ along a time axis have connected expectation bounded by $e^{-ms}$ times the two reflected norms, by the spectral theorem on the vacuum complement. Cut at the nearest boundaries of their supports. The reflected norms are at most the respective $L^2$ test norms by covariance contraction and isometry of reflection (a possible sign of a two-form is harmless). Use any of the four axes by Euclidean symmetry, or explicitly require these four time estimates. This contradicts (26) as $R\to\infty$. This inference requires the identified field or the extension below. It is invalid for a merely formal dual variable with no physical observable interpretation.

**Even observables (PROVED under an extra hypothesis).** A *global* sign projection need not save this mechanism. Suppose a larger positive Euclidean law has a sign symmetry reversing $F$, commuting with translations and reflections, and clusters for bounded local tests under transverse spatial translations. Suppose products of any two bounded odd readings at disjoint translates are admitted even observables, with the same reflections, and the even sector has the gap estimate. For bounded odd real readings $A,B$ in separated time regions take $A\,A_L$ and $B\,B_L$ with the same transverse translate by $L$. As $L\to\infty$ the connected expectation tends to $\mathbb E(AB)^2$ by clustering and oddness. The squared reflected norms tend to the squares of the corresponding reflected pair expectations by the same argument. Each absolute pair expectation is at most the ordinary second moment by Cauchy–Schwarz and reflection invariance. Taking square roots yields the odd correlation bound with rate $m/2$ and ordinary root mean squares. Truncate the linear readings by odd truncations and pass in $L^2$. This again contradicts (26). This proof does not cover local gauging of a sign when a connecting line is required.

### 4.4 A gas that satisfies the hypotheses, and a test for other gases

**PROVED.** Give each electric sheet shape $s$ an independent pair of Poisson counts of means $z_s/2$ each, adding $\pm s$ to $v$. Give magnetic shapes $t$ analogous independent counts of means $y_t/2$ adding $\pm t$ to $u$. Use finitely many shapes per torus, including translates as distinct entries, with the integrality in (19) for every pair. Take $a$ to be the joint distribution. For fixed magnetic label the electric characteristic function apart from the row mass is
$\exp[\sum_s z_s(\cos(s\cdot f)-1)]$. The magnetic version has $t,g,y_t$ in its place. Therefore sufficient constants in (22) are
\[
 b_e=\sup_p\sum_s z_s |s_p|\|s\|_1,\qquad
 b_m=\sup_p\sum_t y_t |t_p|\|t\|_1.                                    \tag{27}
\]
Use $(s\cdot h)^2\le\|s\|_1\sum_p |s_p|h_p^2$. The same absolute coefficient bounds work for **logarithms** of general positive partial transforms with absolutely twice differentiable Fourier series, uniformly in the other label. Constants or linear terms do not contribute. No expansion of the two-species partition function is needed. If both species consist of individual faces with intensities $z,y$ and sheet sizes $1,2\pi$, respectively, (27) reads $z,4\pi^2 y$. Thus one can have both kinds of dynamical charges with nonzero intensity. One can include arbitrary extended shapes as long as the displayed weighted sums stay small enough. The argument does not bound (27) merely from the expected number of lines. In particular line length, filling area, choice of harmonic sector, and the effect of conditioning the other species all matter.

There is also a version without any Poisson interpretation. One can use just the **expected** directional curvatures in (22), with integrable derivatives and justified integration by parts. Use the joint score identity before conditioning out the labels, centering $h\cdot f$ by its full expectation. On each plane the score has mean zero. The same Cauchy–Schwarz proof gives (23). Thus rare large values in a positive conditional comparison are permissible. This version still needs (20) in both directions.

**Dimensional distinction (PROVED).** The obstruction uses that the 12 component can be approached both by exact and by coexact waves of the *same field* with different directions of the modulation. More specifically the dual test differentiates a three-form. To apply the two positive comparisons one also needs controllable **fillings**. In three dimensions a magnetic charge is a point. A single positive and a single negative charge distance $r$ apart require an integer flow of $\ell^1$ norm at least $r$ in units of one charge. Pair its divergence with distance from one endpoint, a function of gradient at most one. For a weight carried by a pair of independent point insertions, no uniformly bounded local filling per insertion exists. Neutrality on the torus supplies no bound on that distance. In four dimensions a closed line in a contractible cube can instead be filled there. For a loop of length $l$ one can sort its $l$ coordinate steps by direction using at most $l^2$ adjacent interchanges, each nonparallel interchange costing one square. Opposite steps then cancel. This works on a closed lift, with zero net displacement. A gas with a convergent, strongly length-suppressed sum over these shapes can satisfy (27). Noncontractible loops need separate treatment.

Crucially (21) is a hypothesis, not a consequence of a small marginal loop density. Losing joint summability, either positivity, the Hessian bound, a nonvanishing $\Delta$, or the observable identification takes a system outside this proof. These are hypotheses of a single implication, not a count of independent obstacles to the Yang–Mills gap.


### 4.5 Length suppression suffices for an interacting gas

Here is a nonperturbative way to establish both positive comparisons. It includes arbitrary hard exclusions between the two species. It pays for fillings of quadratic area with a **length** exponential. This is the connection to the order of integrations in §10 and to the positive mixtures in §9.

**Theorem 6 (PROVED).** Use a finite inventory of objects on each torus, each either electric with a sheet $s_i$ or magnetic with a sheet $s_i$, satisfying (19) across types. A reflexive symmetric incompatibility relation forbids joint occupation. Give a compatible set weight $\prod z_i$, $z_i>0$, and each member a fair independent sign. Sum the signed sheets of the two species to make $v,u$. Use this finite positive measure for $a_{uv}$. No restriction on the cross-species exclusions is needed. For each species separately suppose there are $\ell_i,\lambda_i>0$ and $K<\infty$ such that, with the neighbors below of that species only,
\[
 \|s_i\|_1\le K\ell_i^2,\qquad
 z_i\exp\!\left(\ell_i+\sum_{j\sim i,\ j\ne i}\lambda_j\right)
                         \le 1-e^{-\lambda_i}.                          \tag{28}
\]
Then (20) is positive and a sufficient value of the corresponding $b$ in (22) is
\[
                      K\sup_p \sum_i |s_i(p)|(e^{\lambda_i}-1).           \tag{29}
\]
Consequently if the two values have product strictly below one, with a uniform difference in (23), this gas cannot give a gapped visible flux. The constants $K$ can differ between species.

*Proof.* For one species write $Z_D(w)=\sum_{I\subset D\,{\rm compatible}}\prod_{i\in I}w_i$. Put $r_i=z_i e^{\ell_i}$. We give the needed log estimate, including the sign issue. With variables $x_i$ and $i\in D$ write
\[
  \frac{Z_D(-x)}{Z_{D\setminus i}(-x)}=1-U_{D,i},\qquad
  U_{D,i}=x_i\,\frac{Z_{D\setminus N[i]}(-x)}{Z_{D\setminus i}(-x)} .
\]
Here $N[i]$ includes $i$. Delete its other neighbors successively in the fraction. Each deletion contributes an inverse $(1-U_{D',j})^{-1}$ on a smaller set. Induction shows the power series of $U_{D,i}$ has nonnegative coefficients and at $x=r$ sums to at most $r_i\exp(\sum_{j\sim i,j\ne i}\lambda_j)\le1-e^{-\lambda_i}$. Indeed the geometric series of each inverse sums to at most $e^{\lambda_j}$. This proves nonvanishing on $|w_i|\le r_i$ and positivity on its real part connected to zero along real segments. Telescoping the deletions shows $-\log Z_D(-x)=\sum_m c_m x^m$ has nonnegative coefficients. Since $U_{D,i}$ is linear in its own $x_i$, the series of $x_i\partial_i(-\log Z_D(-x))$ equals $U_{D,i}/(1-U_{D,i})$. Consequently
\[
                  \sum_m m_i c_m r^m\le e^{\lambda_i}-1 .                \tag{30}
\]

Fix all objects and signs of the other species. This just deletes some objects and leaves the characteristic function $Z_D(w)$ at $w_i=z_i\cos(s_i\cdot f)$, times a positive scalar. A product of cosines in a monomial is an average of phases, so its second directional derivative has modulus at most
\[
 \left(\sum_i m_i |s_i\cdot h|\right)^2
 \le\left(\sum_i m_i\|s_i\|_1\right)
       \sum_{i,p}m_i |s_i(p)| h_p^2
 \le K e^{\sum m_i\ell_i}\sum_{i,p}m_i |s_i(p)|h_p^2 .
\]
We used $\sum m_i\ell_i^2\le(\sum m_i\ell_i)^2$ and $y^2\le e^y$ for $y\ge0$. Substituting into the log series and using (30) gives (29), justifying differentiation by absolute convergence (or work first strictly inside the polydisk). At a fixed **sum** of sheets of the other species there may be many choices. A positive mixture of functions with the same upper bound on the second derivative of minus their log still has that bound. Indeed for $L=\sum L_j$ the new curvature is the weighted mean of the old curvatures minus the variance of $D_h\log L_j$, with probabilities $L_j/L$. This proves (20)–(22) in both directions. $\square$

**Concrete length regime (PROVED).** To see that the constants can be uniform with arbitrarily long loops, on either lattice take one object per rooted nearest-neighbor closed walk of length $m\ge1$ with zero displacement on the lift, up to any cutoff, one shape per walk. Choose a filling by sorting as in §4.4. It lies within distance $m$ of the root in the max norm (all intermediate paths have length $m$). Use a factor $2\pi$ for the dual magnetic filling. In each species exclude walks sharing a vertex. Set $z_i=\epsilon e^{-6m_i}$, $\ell_i=m_i,\ \lambda_i=2\epsilon e^{-4m_i}$, $K=2\pi$. At most $m_i j\,8^j$ rooted walks of length $j$ touch the vertices of walk $i$ (choose the meeting vertex and the time index on the other closed walk). Thus the neighbor sum is at most $2\epsilon m_i\sum_{j\ge1} j(8e^{-4})^j\le m_i$ for sufficiently small $\epsilon$. This proves (28), using $1-e^{-\lambda_i}\ge\lambda_i/2$ for $\lambda_i\le1$. The number of possible roots of a filling of length $j$ containing a given face is at most $(2j+5)^4$, allowing for dual offsets. Hence (29) is at most a fixed multiple of $\epsilon\sum_j (2j+5)^4 j^2(8e^{-4})^j$. The series converge since $e^4>8$. Both bounds are $O(\epsilon)$, with no dependence on the torus or length cutoff. For fixed $\kappa>0$ the separation is uniform. This is a genuine interacting gas with both kinds of defects. Its dilute regime has the opposite implication to the point-charge regime in the supplied paper.

### 4.6 What can wind around a small circle

**PROVED, for the potential step only.** A line wrapping a compact direction need not admit the local filling used above. Use a fixed physical coarse mesh as length unit and let the circumference be $H$ such units. Write $V_4=H V_3$. Consider an absolutely convergent connected log expansion on a flat dual background $A_4=\chi/H$ with terms $a_X e^{i w_X\chi}$. Here $w_X$ is total integer winding and $L_X$ counts line length with multiplicity, so $H|w_X|\le L_X$. This follows by summing the fourth-coordinate increments along the oriented lines on the cover. Contractible terms give no pinning at all. Suppose the second derivative series is absolutely summable. If $U$ is the minus log per three-volume and the four-dimensional quadratic stiffness is $k\ge k_0>0$, its flat-mode gradient coefficient is $k/H$ (sum the $H$ squared differences of $\chi/H$). Thus
\[
       \frac{H}{k}|U''(\chi)|
       \le \frac1{k_0 V_4}\sum_{L_X\ge H}|a_X| L_X^2 .                  \tag{31}
\]
At a minimum the left side is the squared mass parameter from the quadratic potential mechanism. A uniform integrable second-moment tail makes it vanish as $H\to\infty$. Even a bounded fourth moment per four-volume bounds $H^2$ times this parameter. Exponential length suppression gives exponential decay by taking out part of the exponential. These statements also allow cancellations between arbitrarily many species within each $a_X$. The absolute moment is a condition on the resulting expansion.

**FAILED as a continuation argument.** A winding population can give genuine point insertions on a fixed small circle. The three-dimensional scalar model does not by itself produce the charged holonomy measure, the winding weights or the heavy-mode estimates for compactified pure Yang–Mills with a deformation. Even granting that reduction, no continuation preserving the uniform moment just described can keep the quadratic pinning scale positive in physical units. Equation (31) is not an upper bound on the full Hamiltonian gap. Kinetic degeneration, collective long lines, a change of degrees of freedom, or a different phase could invalidate this estimate or its interpretation. Also $H m(H)$ unbounded alone would not suffice for a uniform physical gap, e.g. $m(H)=H^{-1/2}$. A finite-size theorem consuming that growth would need its own hypotheses and proof.


## 5. Can one avoid the Wilson obstruction just by spreading out the signs?

**Theorem 7 (PROVED).** The straight packets in §§2–3 may be replaced by a broad family of *nonlinear or randomized* prescriptions. It is enough for the fine signs to respond locally to the input and to implement the periods on closed inputs. No chain-map identity or locality of the randomness itself is necessary.

Here is a precise version. Put a regular coarse cubical lattice of step $B$ on the fine torus, its vertices at the block centers. For coarse face $P$ let $P^\vee$ be its closed geometric dual square of side $B$ centered at the face center, orthogonal to the face. A lift assigns fine plaquette bits $T(u)$ to every coarse plaquette bit array $u$. Assume the following, almost surely for a shared random seed if one is used.

* Each fine output bit at the center $p$ of a fine plaquette depends on $u$ only through those $P$ with $\mathrm{dist}_\infty(p,P^\vee)\le h$, where $2h+4<B$. There is no constraint on how it depends on those bits, on position or on the shared seed.
* $T(0)$ is closed and has trivial periods. For each orientation $ij$ and each elementary stack in that orientation (one fixed pair of coarse $i,j$ intervals and all transverse coordinates), the output is closed and has period one on the $ij$ plane. To use the full closed-sector formulas, additionally require every closed input to go to a closed output of the same periods.

Then, for every input, with $D$ the fine count of §1,
\[
                D(T(u))\ \ge\ (B-2h-2)|du| .                          \tag{32}
\]
If coarse and fine origins differ by a fractional translation the same estimate applies. Here $h$ is a distance in fine units.

*Proof.* Subtract $T(0)$ modulo two. This leaves the fine defect count unchanged. Round each coarse vertex coordinate to a nearest fine vertex coordinate, consistently on each axis. Consider a coarse $ij$ face and the parallel fine rectangle between the rounded endpoints of its two intervals, at transverse coordinates with distance strictly less than $B/2-h$ from the two transverse coordinates of the coarse face. For these tests use transverse coordinates in the **open** central intervals. The only input that can be seen on that rectangle is the single coarse face. Indeed every other orientation fixes at least one of those transverse coordinates at a half step in the dual square. Dual squares of orientation $ij$ at different transverse cells are outside the collar. Other pairs of $i,j$ intervals have their centers at least $B/2-1$ away in one direction. Thus the output parity on this rectangle is zero if the face bit is zero. If it is one, compare with the isolated full stack through the same face. On that whole fine plane the stack's changed output is supported in this rectangle, since only the collar of the specified pair of cuts can respond. Its parity is one by the period hypothesis. This argument only compares two inputs agreeing wherever the output is allowed to look.

For a coarse $ijk$ cube use the fine box between its rounded endpoints on the three axes. Fix the remaining coordinate at any fine vertex in the open central interval of its cell. All six boundary rectangles have the stated parities. Summing $dT$ over its fine cubes cancels every interior face twice. A negative coarse cube therefore forces at least one negative fine cube for **every** such transverse coordinate. There are at least $B-2h-2$ choices. The sets of fine cubes being counted are disjoint for distinct coarse cubes of that orientation, by the interval partition in the three directions and the disjoint central intervals in the fourth. Different orientations count different cubes. This proves (32). $\square$

**PROVED consequences.** In $\widetilde Z(u)=\mathbb E Z(T(u))$ take the expectation of the unnormalized mass, with signs independent of the Wilson integration variables. Inequality (7) for the masses holds with $w=\exp[-c(\beta)(B-2h-2)]$. In fact the law may be chosen anew for each $u$ provided each sampled map satisfies the hypotheses for all inputs. For a signed mixture the same upper bound on the absolute value holds times its total variation. Any multiplier or total variation $\le e^{\lambda |du|}$ just subtracts $\lambda$ from the exponent per bad cube. Thus a prescription that keeps even one selected open mass bounded below in vacuum units must pay the corresponding exponential factor or violate one of these conditions. This gives a quantitative requirement on an attempted subtraction of the line cost.

For positive mixtures with the full closed-sector property, (9), Theorems 2 and 3 and the polynomial test of Theorem 4 still hold with this $w$. Their proofs use just the source bounds, closed inputs and, in §3.3, positivity of coefficients. If $T$ does not respect coarse gauge changes on *open* inputs, Fourier inversion is over **all** face sets and no cycle constraint may be inferred. Read the interpolation as (10) or (14) on the input bits. The special factorization into individual $\cosh X+t\sinh X$ is only asserted for the straight packets. A rule with range many original grid spacings can also be tested by first inserting a sparse array of stacks on a coarser grid. If a coarse bit is copied to the smaller dual squares subdividing its dual square, their union is the larger dual square. The collar width of the composite is unchanged. This proves the coarsening assertion when the larger grid is aligned and the period property holds on the subdivision.

**Scope of the obstruction.** The exact Ward identity here is just mod-two Stokes. There is no sum over the history of how the signs were chosen. The comparison includes attempts to evade a singular thin source by local rerouting inside almost a half-block in each transverse direction. It excludes neither a change of the angular measure in the core nor a field-dependent choice of signs inside the Wilson integral. For the latter, the field-dependent selection can remove cancellations in the integral and (1) cannot be applied after the choice without further control. Nor does the result forbid an approach preserving only the closed sectors with a new, nonlocal prescription off them.


### 5.1 Field dependence on the adjoint links

One can go further for the most natural field-dependent variant. The fact that the **location of a sheet** need not cost anything in an entropy count is useful here.

**Theorem 8 (PROVED).** Suppose $B\ge8$, $h\le B/8$. Allow $T=T_U$ in Theorem 7 to be chosen measurably using **all adjoint links**, even nonlocally in those data. It must still be local as a function of the source $u$ at fixed $U$, must be unchanged by arbitrary link center flips of $U$, and must send every closed input to a closed output of the same periods. Randomness independent of $U$ may also be used. In place of the mixture take the actual integral with these signs inside the exponent,
\[
       Z_{\rm ad}(u)=\int dU\,\exp\{\beta\sum_p(-1)^{T_U(u)_p}q(U_p)\}.
\]
For closed $u$ it equals the prescribed $Z_{[u]}$ exactly. For $k=|du|>0$, $c=c(\beta)$ of (1),
\[
 \frac{Z_{\rm ad}(u)}{Z_0}
 \le 64\exp\!\left[-\tfrac c2 (B-2h-2)k+
                    12 B(2h+5)^3 k e^{-c/2}\right].                   \tag{33}
\]
In particular at large $\beta$ one may allow $h$ to grow, e.g. $h\le \min(B/8,e^{c/8})$. The right side is then at most $\exp(-c B k/16)$ for sufficiently large $\beta$. All the preceding polynomial obstructions apply to these input masses with the corresponding rate. The deformations are on the **source table** in this assertion.

*Proof.* First locate the possible fine defects. A fine cube sees only inputs whose dual squares intersect the sup norm box of radius $h+1$ about its center. In each coordinate the box meets at most one cut midway between coarse vertices. In coordinates meeting a cut take the coarse interval spanning it, and in the remaining coordinates take the unique nearest coarse vertex. All visible faces belong to this one coarse cell. Indeed an orientation direction must have a cut, and a transverse coordinate can select only vertices whose dual intervals meet the box. If all three-faces there are closed, the input restriction is exact on the cell. One elementary proof is to extend a link potential from one base face of codimension one by putting vertical links zero and determining top links by the vertical squares. The three-cube identities give the other top squares, inducting from dimension one. Extend this potential arbitrarily to the torus. Locality compares the output on the fine cube to a closed input, so it cannot be bad. Otherwise the fine center lies within $h+1$ of a dual segment of a bad coarse cube. Thus all possible bad fine cubes belong to a fixed set of at most
\[
            V=4(2h+5)^3(B+2h+5)k\ \le\ 12 B(2h+5)^3 k
\]
positions, counting orientations. By (32) at least $(B-2h-2)k$ of them must be present for each field.

Next group the sets of fields producing a particular fine array by the **coset** of that array modulo exact arrays. For a fixed coset take a representative $t$. On the event giving $t+d\sigma$, change the links by $\sigma$. The event is invariant because it reads only adjoint data. Its integral is therefore the integral with fixed signs $t$ on the *same* event. Summing within the coset keeps disjoint events. The entire coset contributes at most $Z(t)$, with equality if it is the only coset. This proves the closed assertion and removes the number of possible sheet deformations, however large. For each fine defect set there are at most 64 cosets. Sum (1) over them, retaining half the exponent for the minimum number of defects. The other half gives the factor $(1+e^{-c/2})^V$. This is (33). Finally $B-2h-2\ge B/2$ and $(2h+5)^3 e^{-c/2}=O(e^{-c/8})$ in the indicated regime. Absorb the common 64. $\square$

**Consequence.** For this class, adaptive selection using the entire adjoint configuration, with a widening microscopic collar, cannot turn the thin-source response into a dilute Fourier expansion stable under §§2–3. Arbitrary dependence on the fundamental sign data, changes of the magnitudes in the action, or a collar as wide as a physical cell at an uncontrolled cost remain outside (33).


### 5.2 The adjoint restriction has content

**Theorem 9 (PROVED, counterexample).** If the rule may also read fundamental signs, (33) can fail even with the correct fine coboundary on *every* input, correct closed-sector masses, local dependence on the field and collar $h=o(B)$. At fixed $n\ge3$, $B\to\infty$, $\beta$ above an absolute constant and $\beta=o(\sqrt B)$, there is one such rule for which **every nonclosed input** has mass divided by $Z_0$ tending to infinity. This is not a new Wilson action. It is a test of which sign prescriptions the comparison can include.

*Proof.* Start with the straight packet array $t(u)$ at even $B$, with block centers placed so the fine cutting plaquettes are centered within one fine step of their dual squares. For each bad coarse cube use a tube of radius $r=\lfloor\sqrt B\rfloor$ about the middle half of its dual segment. These tubes for distinct cubes are separated by more than ten fine steps for large $B$, since the central halves of distinct coarse edges on the dual lattice are separated by at least $B/4$ in sup norm. In every tube select at least $c_0 B r^3$ disjoint pairs of links. Take two consecutive differently oriented edges of one fine plaquette per pair, placing base points on a grid of spacing ten in a concentric tube of half width and half length. For large $B$ the count follows by taking the product of the four interval counts, each at least its length divided by 20. No plaquette meets two pairs. For a given source and field, independently on each pair choose the two center signs maximizing the sum of signed plaquette traces incident to the pair, with a fixed tie rule. Add the coboundary of all the chosen link bits to $t(u)$.

No operation is done on closed inputs. The operation preserves $dt(u)$. It is gauge invariant as a function of the field, since it reads only signed traces. Every possible changed output reads the bad-cube indicator, hence the six incident face bits, and the straight signs in a fixed fine neighborhood. The dual segment is contained in each of the six dual squares. Thus $h=2r+10$ suffices. In particular the prescription satisfies the locality requirement of §5 at each fixed field, and can be defined simultaneously for all sources.

Here is the gain from the selection. Freeze every link except the pairs and use the original signed integrand. Each pair has one common plaquette. By orienting links and rotating them by fixed quaternions, its conditional exponent divided by $\beta$ has the form
\[
 H(X,Y)=a\cdot X+b\cdot Y+ X\cdot Y,\qquad |a|,|b|\le5.
\]
The sign on the common plaquette is absorbed in a rotation or inversion of a variable. These are Haar-preserving and commute with central negation. The maximum of $H$ is at least one by setting $X=Y$ with the favorable simultaneous sign. Since each Lipschitz constant is at most six in chord distance, a product cap of fixed positive Haar mass $m_0$ has $H\ge3/4$. Under the conditional law the probability of $H\le1/2$ is at most $m_0^{-1}e^{-\beta/4}$. On each orbit of the two independent signs the four values of $H$ sum to zero. Replacing all four exponentials by the largest increases their sum by a factor at least one, and at least $4/(3+e^{-\beta/2})$ when the orbit maximum exceeds $1/2$. Averaging the orbit sums, the conditional integral gains a factor $\ge1+\delta$ for some absolute $\delta>0$ at all sufficiently large $\beta$, uniformly in the frozen links. The gain multiplies because the pairs have disjoint incident plaquettes.

On $k\ge1$ bad cubes the logarithm of the mass ratio is therefore at least
\[
         c_0 B r^3 k\log(1+\delta)-12\beta n^4 B^2 .
\]
The last term just bounds the cost of reversing at most $6n^4 B^2$ straight plaquettes pointwise. This tends to $+\infty$ under the stated scaling. $\square$

In fact adding an exact sign selected by a **measure-preserving** rearrangement of the fundamental link signs would have no such effect. The maximizing map here folds four sign choices onto the preferred ones. The discarded multiplicity is exactly what the coset argument in §5.1 prevents. A successful angular change of variables must keep its Jacobian or conditional probabilities.


### 5.3 A collar of physical width and the price in small loops

**Theorem 10 (PROVED).** Keep the adjoint hypothesis of Theorem 8. The following alternative handles collars up to any fixed fraction below one half of a block. Write $N=nB$, $P=4N^4$, $L=(B-2h-2)|du|>0$. Partition the integral by the connected components of the fine dual defect graph, with connectivity at common vertices. Denote their number by $m$ and the total edge count by $l$. If $c=c(\beta)$ is sufficiently large, the **part** on which
\[
                             m\log P\le cl/4                            \tag{34}
\]
is at most $128e^{-cL/2}Z_0$. In particular adaptive rerouting with a bounded number of components per bad coarse cube cannot escape when $h\le(1/2-\epsilon)B$, $B\to\infty$, and $c(\beta)\ge b\log N$ for any fixed $b>0$. At these rates, a response bounded below in vacuum units must come almost entirely from selections that produce order $L$ microscopic components.

*Proof.* For each fixed defect set the coset argument of §5.1 still applies with the event (34). A connected dual edge set of $j$ edges is described by a starting vertex and a walk of length $2j$ traversing its doubled edges (follow unused edges to return, splicing closed tours until all are used). At most $P 8^{2j}$ possibilities suffice. The ordered lists of component lengths summing to $l$ are at most $2^{l-1}$ over all $m$. Thus under (34) the count at length $l$ is at most $128^l e^{cl/4}$. Multiply by $64e^{-cl}$ and sum from $L$, using $c\ge4\log128$ and $e^{-c/2}\le1/2$. On the complement, for $N\ge4$ one has $m>bl/20$, since $\log P\le5\log N$. At least half the components have length $\le 40/b$, otherwise they already use more than $l$ edges. This proves the microscopic assertion for the contribution to the integral. If $b$ is so large that the count is impossible, the contribution is zero. $\square$

This is a necessary production of small loops, not merely one long current. For example at any logarithmic cutoff sequence as above, a prescription with no components below a sufficiently large *fixed number of fine steps* obeys exponential suppression. No bound on the entropy of its possible sheet locations is required. The signs may follow all the adjoint fields of a physically thick region.

### 5.4 Why unrestricted microscopic components cannot just be ignored

**Theorem 11 (PROVED, different scaling).** At fixed $n$, for $\beta$ sufficiently large with $\beta=o(\log B)$, even a purely adjoint rule of range $O(\sqrt B)$ can give divergent mass ratios for all open inputs while keeping the closed responses exactly. This does not settle the logarithmic trajectory of Theorem 10. Here the extra signs create many small closed defect loops.

*Proof.* We first construct one local choice with a strictly positive, possibly very small, fractional gain. Use a fine block of $s^4$ sites, with $s$ a large **fixed** integer, in a region of positive input signs. Integrate its internal links (both endpoints in the block) at fixed exterior. Call a plaquette internal if all its edges are internal. The number $b_s$ of other plaquettes touching an internal link is $O(s^3)$ since each crosses the boundary, and the number $d_s$ of internal links is at most $4s^4$.

Inside this block put at least $t_s\ge c_1 s^4$ well separated gadgets. For example use every sixth site in each coordinate staying three steps from the boundary. At each such site choose the 12 plaquette and put opposite angles $\pi/3,-\pi/3$ in the same quaternion circle on the two parallel positively directed 1-links of that plaquette. Set other links to one. Exactly the chosen plaquettes have negative trace, $q=-1/2$. Every other internal plaquette has $q\ge1/2$ because it sees at most one changed link. Each chosen plaquette has a witness three-cube containing it and no other chosen face, with these cubes face-disjoint.

Test the event that every internal link lies within chord distance $1/32$ of its prescribed quaternion **up to sign**. This is measurable on the adjoint links. One may apply an arbitrary set of site gauge rotations to the template first and average these rotations independently by Haar to make a gauge-invariant randomized rule. All estimates are uniform in the rotations. On the event the canonical lifts near the template have the same internal trace signs and $|q|\ge1/4$ by the product chord bound. For *any* of the $2^{d_s}$ lifts there must be at least one negative sign in each witness cube, since link signs cancel on its boundary. Denote the sum of absolute internal traces in the $q$ convention by $A$. Before the edit the lift sum is at most
\[
                   2^{d_s} e^{\beta(A-t_s/2+b_s)}.
\]
On the event reverse the chosen plaquette signs in the action. For the canonical lift all internal signed traces are now positive. This one term gives at least $e^{\beta(A-b_s)}$. First choose $s$ so $t_s/2>2b_s$, then $\beta_0$ so the ratio is at least two for $\beta\ge\beta_0$. These lift sums are the actual Haar averages up to a common factor because independent central sign changes preserve Haar. Outside the event do nothing. Its original conditional probability is at least $e^{-C\beta}$ for a fixed $C$, since its product Haar mass is fixed and positive and the number of incident plaquettes is fixed. The gain in the conditional integral is at least $1+e^{-C\beta}$.

Now use the tubes of §5.2 with $r=\lfloor\sqrt B\rfloor$. In each of the three constrained transverse coordinates of each segment take offsets between $r/3$ and $2r/3$ on the positive side of its cut. Along the segment use its middle half. All these subregions avoid the straight packets by more than $s+2$ for large $B$, since no pair of coordinates is near two cuts. One can pack at least $c_s B r^3$ blocks with at least three fine steps between them in each subregion, by a grid of spacing $s+4$. Use the local rule there only if that coarse cube is bad. Its source radius is at most $2r+10$, its field input is adjoint, and no closed source is changed. For a fixed field it is a local map as in Theorem 7. Conditional gains multiply because no plaquette joins different blocks. The logarithm of the mass ratio is at least
\[
         \tfrac12 c_s B r^3 |du|e^{-C\beta}-12\beta n^4 B^2 ,
\]
which tends to infinity as asserted. $\square$

This example exploits a different freedom from §5.2. It averages over all lifts exactly. It inserts independent local violations of closure at favorable places. It makes no claim about a mass-preserving blocking map for observables.


## 6. A sharper construction at the logarithmic cutoff

The large fixed patch in §5.4 wastes nearly all the exponent. The following smaller change of variables removes that loss. It also separates two possible readings of the Wilson field itself. Throughout this section $N$ is the fine side. Ties of zero trace are null by Haar conditioning.

### 6.1 A local insertion with cost strictly less than $13\beta/5$

**Lemma 3 (PROVED).** At any chosen plaquette $p$ in the ordinary Wilson theory on a sufficiently large torus, there is an injective Haar-preserving change of four links and a good event $G_p$ in a fixed-size box with the following properties. On $G_p$ all traces in that box are positive. The image has $q_p\le-\gamma$ for some absolute $\gamma>0$, **no other trace sign changes**, and all other faces in all three-cubes incident to $p$ have $q>4/5$. The ratio of image to old Boltzmann weight lies between $e^{-13\beta/5}$ and one. The good event has ordinary probability at least $1/2$ for all sufficiently large $\beta$, uniformly in $N$.

*Proof.* Take a small full hypercubic box about $p$ containing every face meeting one of its four edges and the incident cubes. Choose a spanning tree avoiding the four edges. The remaining graph is connected since each deleted edge has a detour in direction 3 after naming the face 12. Gauge the tree to one, using a fixed root and vertex frames determined only by tree links. If all face traces $q$ there exceed $1-\epsilon$, every tree-gauged link is close to one uniformly as $\epsilon\to0$. Indeed the box is fixed and compact, and at exact flatness a loop there reduces by square moves and backtracking, so every tree-gauged link is one. Equivalently commute steps in distinct coordinates inside the box, then cancel along each axis. Take that plaquette event as $G_p$.

In the tree frame left multiply the four links, **oriented along the boundary**, by the same unit quaternion of angle $\alpha$ in a fixed circle. Undo the frame. This is a bijection preserving product Haar since the frame data do not change. At identity the target trace becomes $\cos(4\alpha)$, the other twenty affected traces become $\cos\alpha$ (no other square meets two edges), and the action increase divided by $\beta$ is
\[
                      1-\cos(4\alpha)+20(1-\cos\alpha).
\]
At $\alpha=\pi/8$ this is strictly less than $13/5$ since $\cos(\pi/8)=\sqrt{2+\sqrt2}/2>23/25$ by squaring. Take $\alpha$ slightly larger, then $\epsilon>0$ sufficiently small by continuity, giving all the strict conclusions. Finally (6) gives $\Pr(q_p\le1-\epsilon)\le e^{(1-\epsilon)\beta}/A(\beta)$, exponentially small by the fixed cap $q>1-\epsilon/2$. A finite union bound proves the assertion. $\square$

### 6.2 An adjoint test cheap enough to win

**Lemma 4 (PROVED).** In the ordinary law there is an event $E_p$ depending only on the adjoint links of the four three-cubes containing $p$, gauge invariant, with
\[
                  \mathbb E_0[-q_p\,\mathbf1_{E_p}]
                            \ge c_2 e^{-13\beta/5}                       \tag{35}
\]
for sufficiently large $\beta$, uniformly in $N$.

*Proof.* Require that all four products of the six trace signs are negative and all their faces other than $p$ have $|q|>4/5$. This is independent of the lift of every link, since each edge occurs twice on a cube. It can be tested by lifting any representatives of the adjoint links. Lemma 3 gives at least $(\gamma/2)e^{-13\beta/5}$ in the positive part of (35). For a false positive, $q_p>0$, every cube needs a different face with $q<-4/5$. The four cubes meet pairwise in $p$ as far as common plaquettes are concerned. Each candidate face contains at least one of directions 1,2. Among four chosen faces two therefore have a common direction. For each of at most $5^4$ choices the probability is at most $e^{-8\beta/5}A(\beta)^{-2}$ by (6). The cap $q>9/10$ makes this at most a constant times $e^{-17\beta/5}$. The false positives cost less than half the positive part for all sufficiently large $\beta$. $\square$

**Theorem 12 (PROVED).** Fix $n$ and take large block width $B$ with $\beta$ sufficiently large and $\beta\le(3/8)\log B$. There is a **deterministic local adjoint** lift, correct on every closed input, of collar $o(B)$, whose mass ratio tends to infinity for every nonclosed input. One may take $h=2\lfloor B^{3/4}\rfloor+10$.

*Proof.* Use the separated subregions of §5.4, now with $r=\lfloor B^{3/4}\rfloor$. In them at each of at least $c_3 B r^3$ spaced sites per bad cube designate one fine face. Reverse its sign precisely on $E_p$ of Lemma 4. These faces are away from every straight packet. As before the lift only activates sites when the corresponding coarse cube is bad. For any fixed field it satisfies the source-locality and closed-sector rules. Apply Jensen to the **entire** exponential change under the *ordinary* Wilson measure. Pay at most $12\beta n^4 B^2$ for all the straight signs. By linearity of the expected exponent, (35) gives
\[
 \log\frac{Z_{\rm ad}(u)}{Z_0}\ge
     2\beta c_2c_3 B r^3 |du|\, e^{-13\beta/5}-12\beta n^4 B^2 .          \tag{36}
\]
No conditional independence estimate is being made. The first term for $|du|\ge1$ grows at least as a positive constant times $\beta B^{13/4-39/40}$, and $13/4-39/40>2$. This proves the claim. The real threshold of this construction is the comparison $r^3 e^{-13\beta/5}\gg B$ for fixed $n$. $\square$

**CITED scale only.** With the units in row 2615, `record/ym4d-opus56-free/snapshots/unwind-20261224.md` lines 443, 708–713, one has $\log a_0(\beta)=\beta/g+o(\beta)$ with $g=11/(3\pi^2)<3/8$ (already $\pi>3.14$ suffices). Thus at any fixed physical side and fixed $n$ the logarithmic inequality used here holds eventually on that scaling input. The theorem itself assumes only the displayed bare inequality. Unequal rounded blocks as in §3.4 change $B$ by at most one and preserve the proof. These extra reversals are elementary loops in the dual defect graph. They are precisely the escape allowed by (34). In particular one cannot extrapolate (33) to a sublinear collar just by invoking gauge invariance.

### 6.3 What an uncorrected parity loses

**Theorem 13 (PROVED).** On the $N^4$ Wilson torus let $t$ be any closed prescribed sign field. Put $b_p=\operatorname{sgn}q(U_p)$, **without** the prescribed sign. For any set $S$ of $k$ plaquettes and any function $Y$ of all the other trace signs with $|Y|\le1$,
\[
 \left|\mathbb E_t Y\prod_{p\in S} b_p\right|
  \le \exp(-c_4 k e^{-13\beta/5})
      + C e^{-c_5\beta k}\,Z_0/Z(t).                                   \tag{37}
\]
Here $c_4,c_5,C>0$ are absolute, $\beta$ sufficiently large, and the bound for $k=0$ is trivial. It also holds with a further dependence of $Y$ on links outside the selected boxes in the proof. There is an unconditional version replacing the second term for $k>0$ by $C(\beta^{-1/2}+N^{-2})$. In particular the product loses even predictability from **all** signs off $S$ when $k\ge N$, $\beta\to\infty$ and $\beta\le(3/8)\log N$.

*Proof.* Select $m\ge c_6 k$ faces with disjoint fixed boxes as in Lemma 3 and at least one layer between boxes by greedy selection. The exclusion neighborhood has bounded cardinality. On each box gauge the external signs to positive by a deterministic change of link signs, possible by closedness there. Define the good and image sets in these coordinates. In the original coordinates the paired change still reverses just one trace sign. On the two disjoint sets it gives an involution by using the inverse on the image. Set the map to the identity elsewhere. It changes only internal links and the local exponent, preserving Haar. These involutions commute.

Partition the integration by their orbits, or average numerator and denominator over every subset of the involutions before integrating. A box is active on the good set or its image. On active pairs the two Boltzmann weights have ratio $z\in[e^{-13\beta/5},1]$ in the decreasing direction. The parity changes sign while $Y$ is constant. Because the weight ratios in distinct boxes do not depend on the other operations, the orbit-wise absolute normalized signed average is bounded by the product of $(1-z)/(1+z)\le e^{-z}$ over active boxes. Hence $m/2$ active boxes suffice for the first term.

With fewer active boxes, at least $m/2$ boxes fail the original good test. Each failure exhibits a distinct face of signed $q\le1-\epsilon$. Choose these boxes and one such face in each in at most $C_0^m$ ways for a fixed $C_0$. At least half of the faces share a direction. Apply (6) with the signs $t$ and the same cap as in Lemma 3. This gives the second term after enlarging the fixed lower threshold for $\beta$.

For the unconditional error bound consider the energy $\mathcal E=\sum_p(1-(-1)^{t_p}q_p)$, writing $t$ now in bits. A representative of $t$ uses at most $6N^2$ reversed faces. On the event that all links have chord distance at most $\beta^{-1/4}$ from one, every ordinary face costs at most $8\beta^{-1/2}$, by the chord triangle inequality. The Haar mass per link of this cap is at least $c\beta^{-3/4}$ by the three-dimensional sphere chart at one. Consequently
\[
       -\log\int e^{-\beta\mathcal E}dU\le
             C N^4(\sqrt\beta+\log\beta)+12\beta N^2 .
\]
Nonnegativity of relative entropy to product Haar bounds $\beta\mathbb E_t\mathcal E$ by the left side. Translations change a closed array only by an exact array, so the signed trace law is stationary for each orientation. The probability of a specified bad face is at most $C_\epsilon(\beta^{-1/2}+N^{-2})$ by Markov. Use a union bound within each fixed box and Markov on the fraction of failed boxes. This proves the second version independently of a twisted mass lower bound. $\square$

**PROVED corollary, with an explicit extra assumption for the whole list.** Read all $6N^2$ coordinate two-torus parities of $b$. In the logarithmic regime of (37), if $Z_0/Z(t)=\exp(o(\beta N^2))$ then their joint law tends in total variation to independent fair bits. This holds unconditionally for the ordinary torus. For one temporal bit the fixed-size slab Corollary S3 of row 2615 suffices on its inputs. Indeed the flat closing flip $g$ commutes with the transfer, and the cross ratio at $x,gx$ bounds $T^N(x,gx)\ge e^{-K/2}T^N(x,x)$ by symmetry and equality of diagonals. Integrate. For other bits together one could use (223) of 2688 on its stated hypotheses.

For the proof, face sets of different planes in the list are disjoint, even when their vertices intersect. An order-$j$ character therefore uses $jN^2$ faces. The sum of absolute nonconstant character means is at most
\[
  (1+e^{-c_4N^2e^{-13\beta/5}})^{6N^2}-1
 + C\frac{Z_0}{Z(t)}
       \left[(1+e^{-c_5\beta N^2})^{6N^2}-1\right].
\]
It vanishes since $N^2e^{-13\beta/5}\ge N^{41/40}$. Fourier inversion bounds twice the total variation by that sum. Thus even collective postprocessing of the raw plane parities loses this information. This is different from the repaired adjoint report of `drafts/push/2684.md` §54.2 (195)–(196). That procedure uses the neighboring cube data *involving the tested faces*, information excluded from $Y$. Likewise (35) itself needs the tested face in each cube product. Neither the repair nor this erasure gives a ratio of the sector masses.


### 6.4 Removing the extra assumption by spreading a twist

**Theorem 14 (PROVED).** For the $N^4$ Wilson torus, all closed signs $t$ and all sufficiently large $\beta,N$, put
\[
             d=\frac{1+\log\beta}{\beta}+N^{-2}.
\]
Then
\[
                0\le\log(Z_0/Z(t))\le C\beta N^2 d^{1/4}.             \tag{38}
\]
This is much weaker than a cutoff-independent bound on the cost, but it suffices to remove **all** twist-ratio inputs from the full-list corollary to Theorem 13. In fact the total variation estimate for all $6N^2$ parities then follows whenever $\beta\to\infty$ and $N^2 e^{-13\beta/5}/\log N\to\infty$.

*Proof.* For **any** closed $t$, taking chord radius $\beta^{-1/2}$ instead in the cap argument in §6.3 gives
\[
              \mathbb E_t(1-(-1)^{t_p}q_p)\le C d                       \tag{39}
\]
for every face, by the same entropy and translation argument. This estimate is deliberately in the signed law, so we can change one period at a time.

We construct a random field of unit color axes $n_x$ on a three-dimensional coordinate slice, using only its tangential links. For neighboring $x,y$ on this slice, with $U_{xy}$ transporting from $y$ to $x$, we need
\[
              \mathbb E|n_x-\operatorname{Ad}(U_{xy})n_y|^2
                           \le C (b^{-2}+b^2 d),                         \tag{40}
\]
where $1\ll b<N/10$. The expectation includes the auxiliary randomness and the old Wilson measure. Give each vertex $z$ an independent standard three-dimensional Gaussian $g_z$. Transport it to $x$ along the coordinate path in a fixed order on the short lift. With $O_{xz}$ the resulting adjoint rotation set
\[
  X_x=\sum_z h_b(x-z) O_{xz}g_z,\qquad n_x=X_x/|X_x|.
\]
Here $h_b$ is the $\ell^2$ normalized product of three tents $(1-|s|/b)_+$, of integer radius $b$. The squared norm of each first difference is $O(b^{-2})$ since the unnormalized one-dimensional tent has squared norm at least $b/4$ and squared difference sum $2/b$. The value on a zero vector may be chosen arbitrarily.

Conditionally on the links, each $X_x$ is standard normal. For a common summand at neighboring vertices the two transports differ by a loop tiled by at most $C b$ plaquettes. To see this append the one extra step to the path to $y$ and commute it past later coordinate runs to its proper place, cancelling an opposite step if needed. Each interchange inserts one conjugated square. For any face the squared Frobenius distance of its adjoint rotation to identity is at most $C(1-(-1)^{t_p}q_p)$ since the central sign disappears and conjugation by a unit quaternion is Lipschitz on the unit sphere. The triangle inequality and Cauchy–Schwarz thus bound the mean squared transport difference by $Cb^2d$. Independence of the Gaussian seeds gives the stated bound first for $X_x-\operatorname{Ad}(U_{xy})X_y$ by taking the squared sum of the coefficient differences. For noncommon summands only the tent difference occurs.

To normalize, conditionally write $Y=\operatorname{Ad}(U_{xy})X_y=A X_x+\xi$ with independent centered Gaussian residual (orthogonal projection on the linear coordinates of $X_x$). The squared difference of the unit directions is at most $4|X_x-Y|^2/|X_x|^2$. In the conditional expectation the linear part contributes $\|I-A\|_F^2/3$ before the factor four, and the residual contributes $\mathbb E|\xi|^2$ because a standard three-dimensional Gaussian has $\mathbb E|X|^{-2}=1$ by radial integration. This proves (40). Using overlapping tents avoids paying for a jump at each color-frame boundary.

Now change the 12 period by using the stack on 12 faces based at $x_1=x_2=0$. At the 1-links crossing from $x_1=0$ to $1$ right multiply by
\[
       R_x=\cos\theta_s+n_x\sin\theta_s,\qquad s=x_2 ,
\]
with imaginary unit quaternion $n_x$ from the slice $x_1=1$. Set $\theta_0=0$, $\theta_s=\pi(1-(s-1)/b)$ for $1\le s\le b+1$, zero elsewhere. For each fixed auxiliary seed this preserves product Haar exactly, since no edited link is used in the frames. A plaquette containing edited links compares two such rotations transported by the far tangential edge. For a transverse edge $xy$ with stack sign $\epsilon_{xy}$, the chord change of the *signed* plaquette is
\[
                   |R_x-\epsilon_{xy}U_{xy}R_yU_{xy}^{-1}|.
\]
This follows by cancelling the other edge factors using bi-invariance. At the jump it is zero since the rotations are $1,-1$ and the sign changes. Elsewhere its square is at most $C(b^{-2}+|n_x-\operatorname{Ad}(U_{xy})n_y|^2)$. Only $O(bN^2)$ faces are affected. The new cost $1-q_{\rm signed}$ is half the squared chord to one, hence at most twice the old cost plus the squared change. By (39)–(40) the expected total increase in action is at most
\[
                  C\beta b N^2(d+b^{-2}+b^2d).
\]
Use the transformed integral for the new signs, average over seeds, and apply Jensen to the exponential of minus the action change. With $b=\lfloor d^{-1/4}\rfloor$ this costs at most $C\beta N^2 d^{1/4}$. It is admissible for large $N$ since $b\le\sqrt N$. The starting array was an arbitrary closed one, so six steps suffice. The other inequality is (1). $\square$

**What improved.** For the list of all planes the discarded bad-box error was $\exp[-c_5\beta N^2]$ times a possible normalization loss. Equation (38) makes this loss negligible. Thus the joint erasure in the logarithmic regime holds for every one of the 64 normalized laws without any construction input. At fixed physical size the *conclusion about signs* survives refinement. The bound (38) itself diverges in physical units. It does not give the desired $o(R)$ cost on the other topologies in the parallel notes.

### 6.5 A reading on the other side of the comparison

**PROVED.** In contrast, using the **full** raw face-sign array to recover the imposed class on the same torus has error at most $\exp(-c_7\beta N^2)$ uniformly over the 64 classes for all sufficiently large $\beta,N$. This is the global minimum-repair argument of 2684 §§52,54 specialized to a periodic box, with the area threshold and the normalization supplied here.

Represent raw signs by bits $b$, minimize $|R|$ among arrays with $dR=db$, use a fixed tie rule, and report $[b+R]$. The true error set $E=b+t$ is feasible. On failure $R+E$ is closed and has a component with nonzero period under adjacency by common three-cube. Indeed each component is separately closed. One then has at least $N^2$ faces in that component by testing on parallel planes. At least half of them lie in $E$, since toggling the component preserves feasibility and cannot improve the minimum. For any specified $s$ such bad faces, (6) on at least $s/2$ in a common direction gives probability at most $A(\beta)^{-s/2}Z_0/Z(t)$ because each signed factor there is at most one. The graph has bounded degree, so the connected sets of size $l$ are at most $6N^4 C_1^l$ by a doubled spanning-tree walk. Allow $2^l$ choices of the bad subset. Since $A(\beta)\ge c e^{\beta/2}$ by a fixed cap, summing from $l=N^2$ and using (38) proves the bound. A change of lifts adds an exact cochain to $b$, leaving both the optimization input and the answer unchanged.

This gives an explicit pair of conclusions in the **same pure four-dimensional model**. The list of all unrepaired coordinate periods approaches independent noise while the class recovered from the face signs has exponentially small error. The latter reads cube failures before measuring a period. A mechanism that depends only on the former list, even through an arbitrary bounded nonlinear function, cannot implement that recovery. The experiment identifies an external twist. It does not determine the probability cost of that twist.


### 6.6 Many elementary defects on every physical line, all components microscopic

**Theorem 15 (PROVED).** In the **ordinary** Wilson ensemble, take
\[
             b_0\log N\le\beta\le(3/8)\log N,\qquad b_0>0
\]
on the four-torus. The dual links of $db$ are the dynamical mod-two defects of the trace signs. With probability tending to one, **simultaneously**,

* every straight coordinate line of dual links meets at least $c N^{1/40}$ different isolated elementary four-link defect loops, each sharing a link with the line,
* every vertex-connected defect component has at most $C(b_0)$ links.

These are statements about the original field without changing its weights. They also hold for any closed source with $Z_0/Z(t)$ bounded in the refinement (a fixed physical-size bound suffices).

*Proof.* For each link on a given line choose a dual unit square having it as an edge, using a fixed transverse direction. Use its primal face as $p$ and retain at least $c N$ disjoint separated boxes. Enlarge the fixed boxes of Lemma 3 to contain all cubes whose dual edges touch the four vertices of this square. A good box has zero local defects. Its image has precisely the isolated four-edge boundary of that square there. A local change of lift for a closed source leaves $db$ unchanged.

In the orbit proof of (37), conditional on the orbit, the choices of image versus good in all active boxes are independent, with image probability at least $\tfrac12 e^{-13\beta/5}$. Fewer than half active has probability $\le C e^{-c\beta N} Z_0/Z(t)$ by the failed-box argument. Otherwise the mean number of images is at least $u=c' N e^{-13\beta/5}\ge c'N^{1/40}$. For a sum $X$ of these independent bits, $\Pr(X\le u/2)\le e^{u/2}\mathbb E e^{-X}\le\exp[-(1/2-e^{-1})u]$. Sum the two errors over $4N^3$ lines.

For the other assertion, $l$ specified defect links force at least $l/4$ different wrong signed faces because a face is on four cubes. Allow at most $6^l$ choices, and use (6) on at least $l/8$ faces. The mass in ordinary units is at most $6^l A(\beta)^{-l/8}$. There are at most $N^4 8^{2l}$ connected sets of $l$ dual edges, using the same doubled walk as in §5.3. A larger component contains one of size $l$. With $A(\beta)\ge c e^{\beta/2}$, any fixed integer $l>80/b_0$ makes the failure bound vanish. $\square$

**Interpretation.** This makes the distinction behind (G3) concrete in four-dimensional pure SU(2). There is ample opportunity to place elementary defects, even on a one-dimensional sample in a box of fixed physical side. Yet the entire defect graph in this prescription breaks into components of vanishing physical diameter. An isolated loop has no winding. A lower estimate on its local intensity, even amplified to the simultaneous line statement, is not a lower estimate on a unit winding weight. This says nothing about currents defined *after* blocking the angular fields.


### 6.7 Localizing the free energy loss for a single twist

**Theorem 16 (PROVED).** Theorem 15 holds also with any one nonzero coordinate period, with no extra partition ratio hypothesis. More generally let $t$ have just the 12 period. For any $k$ specified distinct faces, any fixed $0<\epsilon\le1$, and sufficiently large $N,\beta$ depending only on $\epsilon$,
\[
 \Pr_t\{(-1)^{t_p}q_p\le1-\epsilon\text{ at all the specified faces}\}
             \le e^{-\epsilon\beta k/6}.
\]

*Proof.* Choose the stack of 12 signs at $x_1=x_2=0$. A different representative is absorbed by a change of link signs. Split the specified faces into three groups, those involving direction 3, those still left involving 4, and the 12 faces. Keep a largest group of size $s\ge k/3$. In either of the first two groups take its indicated direction as time in §1.4. The spatial weight is identical on all slices and the electric signs are positive. The common trace in the Hölder bound is therefore precisely $Z(t)$ after restoring the scalar. Deleting the $s$ factors costs at most $A^{-s}$ in units of $Z(t)$.

For the last group, use the two transverse directions successively. Write $D(F)$ for the integral with factors on a set $F$ of 12 faces replaced by one, divided by $Z(t)$. Write $F_{uv}$ for the two-dimensional set of positions of those faces at $x_3=u,x_4=v$. Then
\[
 D(F)\le \prod_{u,v}D(F_{uv}\times\mathbb Z_N^2)^{1/N^2}.
\]
Indeed treat 3 as time. Each deletion changes only the spatial multiplication operator on that slice. Trace Hölder as in (6) bounds the integral by the geometric mean of integrals with each slice pattern repeated in 3. Apply the same argument with 4 as time to each factor. The normalization is unchanged in both applications. Empty patterns give exactly one. On each nonempty pattern use (6) in direction 1 and pay the full $Z_0/Z(t)$ **once**. The total number of deleted faces in that factor is $N^2|F_{uv}|$. There are at most $s$ nonempty patterns, so
\[
        D(F)\le A^{-s} (Z_0/Z(t))^{s/N^2}
             \le A^{-s}\exp(C\beta s d^{1/4})
\]
by (38). In all three groups multiply back at most $e^{(1-\epsilon)\beta s}$ on the event and use $A\ge c_\epsilon e^{(1-\epsilon/4)\beta}$. Eventually $Cd^{1/4}\le\epsilon/4$, proving the bound.

In the orbit proof a failed box exhibits one of a bounded number of such faces, with fixed $\epsilon$. A union bound now gives $Ce^{-c\beta N}$ for fewer than half active along a line. For the component count take $\epsilon=1$ on the $\ge l/4$ wrong signed faces. The resulting bound is $N^4 8^{2l}6^l e^{-\beta l/24}$, which tends to zero for fixed integer $l>96/b_0$. The local gauge changes and independent orbit choices are unchanged. This proves both assertions. $\square$

The gain is the fraction of transverse positions with nonempty data. Taking (6) on the original faces first would spend the entire twist cost even for one wrong face. With several nonzero periods there may be fewer than two unused directions. This proof does not provide the same local bound in those sectors.

### 6.8 A common cost for genuine insertions

**PROVED, the exact sum over signs.** Keep the adjoint angular field and sum link lifts exactly. For any fixed representatives with plaquette signs $b$ and magnitudes $r_p=|q_p|$, the remaining sum for a twist $t$ is proportional to
\[
       \sum_{E:\ dE=db,\ [E+b]=[t]}
                 \exp\!\left(-2\beta\sum_{p\in E} r_p\right).           \tag{41}
\]
*Proof.* $E=b+t+d\sigma$ for the link bits $\sigma$, each allowed value has the same number of preimages, and the common factor $e^{\beta\sum r_p}$ is outside the sum. Formula (41) alone still leaves the angular integral. In particular the conditional class can be highly predictable while its unconditional free energy is unknown.

**Theorem 17 (PROVED).** There is a number $I$ independent of the sector. On the infinite lattice it is the infimum of
\[
                 \sum_p(1-q_p)
\]
over fields equal to one off a finite box with $q_{p_0}\le0$ at a specified face. It satisfies
\[
  1+20(1-\cos(\pi/10))\ \le I\le\ 1+\pi^2/8<9/4 .
\]
Let $R=\lfloor\beta^{1/32}\rfloor$, $N>20R$. On the torus impose zero or one nonzero coordinate twist. Choose **any** $m\ge1$ faces with base points pairwise more than $5R$ apart in periodic sup distance. Write $A$ for the event of wrong signed trace at each face, i.e. $(-1)^{t_p}q_p<0$. There are absolute $\eta,C>0$ such that for all sufficiently large $\beta$,
\[
          \left|\log\Pr_t(A)+m\beta I\right|\le Cm\beta^{1-\eta}.        \tag{42}
\]
The same holds if at each face we additionally require correct signs at every other face in a fixed neighborhood large enough to isolate the elementary loop as in §6.6. The threshold on $\beta$ may depend on that fixed neighborhood. The lower bound holds for **all** closed twists.

Thus two genuinely different normalized laws give the same leading log cost even for an extensive set of separated insertions. Neither the prescribed disorder ratio nor a chosen subset of images in the orbit proof substitutes for the probability here. A factor $\exp(O(\beta^{1-\eta}))$ per site still need not be bounded. I give the geometric estimates and probability argument in detail.

**Elementary estimates.** For the lower bound use geodesic distance on the unit three-sphere. The five other faces in each incident cube have angles summing to at least $\pi/2$ by the cube identity. If any angle exceeds $\pi/2$ their cost is at least one. Otherwise convexity gives $5(1-\cos(\pi/10))$. The four lists are disjoint. Moreover if **any** other face has angle at least $\pi/2$ the total cost is at least $2+15(1-\cos(\pi/10))>13/5$, using three unaffected lists. The strict inequality follows from $\cos(\pi/10)=\sqrt{10+2\sqrt5}/4<24/25$. There is a uniform positive margin on all the other traces for trials sufficiently close to $I$, since a second trace $\le h$ still costs at least $1-h$. A target trace close to zero can be moved to $\le-h$ for small $h>0$ by changing one link by chord at most $C h$ along the target holonomy's great circle. The cost increases by at most $C h$ and a fixed positive margin remains at all other faces. No stationarity of the minimizer is required.

For the upper bound Lemma 3 already gives $I<13/5$. Improve it by spreading the trial. In real square-summable two-cochains on $\mathbb Z^4$ let $P$ project onto the closure of curls of finitely supported real edge fields. Then $P_{pp}=1/2$. Indeed in Fourier variables curl is exterior multiplication by $(e^{ik_j}-1)_j$. Off the measure-zero origin its range has dimension three out of six. This is the fiberwise range for the closed subspace, since its orthogonal complement is the kernel of the adjoint at almost every frequency by density of trigonometric polynomials. The sum of the six diagonal entries at one site is the integral of the rank, three, and lattice symmetries make them equal. Approximate $\pi P\mathbf1_p$ by finitely supported curls and rescale to have angle exactly $\pi/2$ at $p$. Their squared norms tend to $\pi^2/2$. Exponentiate their edge potentials in a fixed circle. The face $p$ costs one and the others together cost at most half the remaining squared norm. This proves the upper bound using $\pi^2<10$. The Abelian trial asserts no Abelian reduction of the minimization.

#### A two-sided cut in an annulus

**Lemma 5 (PROVED).** Use $Q_l=[-l,l]^4$ in lattice units, $S_l=\partial Q_l$. Suppose the action $a$ on plaquettes of the closed annulus $l\le|x|_\infty\le 2l$ is below an absolute $a_*>0$, $l$ large. There is an integer $5l/4\le r\le7l/4$ such that the tangential links on $S_r$ admit both an inward and an outward extension with action $\le C_f a$ on the respective side. The inward extension is identity in $Q_{\lfloor r/2\rfloor-2}$, the outward extension is identity beyond $Q_{2r+2}$. Matching at $S_r$ is exact. The original field need only be given on the annulus.

Credit for the local box estimate and the three-dimensional oscillation argument goes to Lemmas U and M of `record/library/lattice-uhlenbeck.md`. The patch order in that note's fill argument is not used. Here is a proof including a path for the box estimate and a simultaneous choice of frames on a single slice.

**Box estimate.** On any four-dimensional rectangular box of comparable sides $L$ with total action $a$ small enough, some gauge has $\sum_e |1-U_e|^4\le C a^2$. Here and below the allowed aspect ratio is bounded by an absolute constant. Write $A_e=\log U_e$ in a neighborhood of one, using the imaginary quaternions. On real or vector-valued edge arrays put $X^2=\|dA\|_2^2+\|\delta A\|_2^2$, where $d$ is the ordinary square curl and $\delta$ is outgoing minus incoming, with absent links zero. Then
\[
 \|A\|_4\le C X,\quad
 \|\nabla w\|_4\le C\|\delta\nabla w\|_2 .
\]
Indeed reflect across the planes a half step past the end vertices, reflecting one-forms oddly in the normal component with crossing edges zero, evenly in tangential components. The extended component has zero mean and on the doubled torus the squared difference norm is exactly $2^4 X^2$. This follows by expanding the squares of curl and divergence, with cross terms cancelling by summation by parts. Crossing plaquettes have zero curl. For the gradient use $d\nabla=0$.

For clarity, on that torus $\|v\|_4\le C(\|\nabla v\|_2+L^{-1}\|v\|_2)$. Multiply a periodic copy by a cutoff one on a period and zero beyond a fixed number of periods with slope $C/L$. For a finitely supported $f$ on $\mathbb Z^4$ one has $\|f\|_{4/3}\le C\sum_i\|\nabla_i f\|_1$. Bound $|f|$ along each axis by its line variation $g_i(\widehat x_i)$, then sum $\prod_i g_i^{1/3}$. The bound is $\prod_i(\sum g_i)^{1/3}$ by successive Hölder. In dimension $d$ first sum the last coordinate by Hölder over the other $d-1$ functions, then separate the last function with exponents $d-1,(d-1)/(d-2)$ and use induction from $d=2$. Apply to the cube of the absolute cutoff field and use Cauchy–Schwarz on the difference of cubes. The mean-zero case absorbs $L^{-1}\|v\|_2$ by the Fourier eigenvalues $4\sum_i\sin^2(\pi k_i/L_i)$ for periods $L_i$.

In a gauge with $\delta A=0$ and $X$ small, multiplication of four exponentials gives $X\le C\sqrt a+C X^2$ by Taylor's formula with error $C\sum_{e\subset p}|A_e|^2$ at each face. Such small gauges persist under small perturbations. Indeed the derivative of $\delta A$ in a vertex gauge $w$ is
\[
   -\delta\nabla w+\delta[w(x),A_{xy}]+\delta(B_e\nabla_e w),
                   \qquad |B_e|\le C|A_e|.
\]
For $e=xy$ the common rotation gives the bracket exactly by conjugation. Differentiating the remaining right translation in the log chart gives the stated smooth error. In the divergence of the bracket, $[w,\delta A]$ vanishes, leaving products of edge differences of $w$ with $A$. The last two terms thus have combined 2-norm $\le C\|A\|_4\|\nabla w\|_4$, using bounded degree for $\delta$. The first term is invertible between mean-zero spaces, so the derivative is invertible there for small $X$. The implicit function theorem applies.

To justify continuation, there is a continuous path to a flat field with action at most $C a$ throughout. In dimension $d$ gauge links in the last direction to one. Denote tangential link arrays by $V_j$. The action is the sum of slice actions and $\tfrac12\sum_j\|V_{j+1}-V_j\|_2^2$ in chords. Choose a slice $j_0$ of least action. At integer step $k$ replace $V_j$ by $V_{j_0+\operatorname{sgn}(j-j_0)(|j-j_0|-k)_+}$. The selected slice is repeated, all others are used at most once, so total action stays $\le2a$. Between steps move each link along a shortest arc. The sum of squared chord changes from the earlier step is at most $C a$, since each adjacent slice difference is used at most once. The triangle inequality at plaquettes and bounded degree control the intervening action by $C a$. At the end contract the repeated slice by induction, keeping it repeated. Its action times the number of slices is at most $a$. The one-dimensional case is already flat. Fixed gauge changes in this description can be undone along the whole path. Now the existence of a gauge with $X$ below a small fixed threshold and all logs in the small chart is open along the reversed path by the derivative argument, and closed by compactness of vertex gauges and the improved bound $X\le 2C\sqrt{C a}$ there. Choose the threshold so the Sobolev bound keeps every link strictly inside the chart. The flat start has a trivial gauge by square moves. This proves the box estimate.

**One surface, one frame.** Use the eight boxes $P_i^\pm$ with $\pm x_i\in[l,2l]$ and the other coordinates in $[-2l,2l]$. Take the box gauges $g_j$ with transformed links $g_j(x)U_{xy}g_j(y)^{-1}$. Sum tangential plaquette costs and fourth powers of gauged edge chords over $S_r$ for the indicated radii. Each face or edge is used at most once per chart. By averaging the two quantities divided by $a$ and $a^2$ respectively, some $r$ has total surface action $\le Ca/l$ and total fourth powers over the charts $\le Ca^2/l$. If $a=0$ the bounds hold on every such surface.

On overlaps of the charts on $S_r$ the transition $g_i g_j^{-1}$ has differences bounded by the sum of the two gauged edge chords. Its oscillation is $\le C\sqrt a$. Indeed each nonempty pairwise overlap is a connected union of a bounded number of three-dimensional boxes of sides comparable to $l$. In the two prescribed signed directions their outer facets meet, and all remaining portions on the other facets meet these. On a three-box one has $\operatorname{osc} f\le C l^{1/4}\|\nabla f\|_4$ in chord coordinates. Compare averages on nested boxes growing dyadically from a vertex to the whole box. The mean absolute deviation at side $h$ is bounded by $Ch^{-2}\sum|\nabla f|$ by averaging axis-ordered paths between all pairs, each edge used at most $Ch^4$ times. Thus successive averages differ by at most $Ch^{1/4}\|\nabla f\|_4$ by Hölder. Sum the geometric series, then chain through common vertices of the boxes.

Multiply the gauges on the left by constants to make the transitions within $C\sqrt a$ of one. Keep $+1$ as root (the positive chart for coordinate 1), align all charts except $-1$ to it at one point each, then align $-1$ to $+2$. For two nonopposite neighbors of the root use their common triple overlap with it. For neighbors of $-1$ other than $-2$ use the triple with $+2$, and finally use the triple with $+3$ to handle $-2$. Every triple used has distinct coordinate indices and is nonempty. Normalize the weighted sum of these quaternion frames at each vertex, with weights $(\pm x_i-l)_+$ divided by their sum. The denominator is at least $l/4$. All positive-weight frames there are close, so unit normalization has bounded Lipschitz constant on the sums in question. Across an edge the union of the positive-weight charts is available at both endpoints by integrality. Transport the first sum to the second endpoint by right multiplication by the link. The difference from the second sum is bounded by the sum of the local gauged edge chords plus $C\sqrt a/l$, since the weight differences sum to zero. The resulting surface gauge therefore satisfies
\[
       \sum_{S_r}|1-U_e^{g}|^4\le C a^2/l,\qquad
       \sum_{S_r}(1-q_p)\le C a/l.
\]

**Extension.** Project the vertices in $r/2\le |x|_\infty\le 2r$ radially onto $S_r$ by rounding $rx/|x|_\infty$ coordinatewise to nearest integers with fixed ties. For an edge join the images by a bounded-length surface path, using the edge itself on $S_r$ and reversing paths on reversal. Such paths exist since images are a bounded distance apart. More explicitly, in a bounded coordinate box about one image, enlarged by a fixed margin, the part of the surface present is a union of outer facets meeting in a common face. One can move to a common corner by first setting successive coordinates to their outer values, keeping an existing extreme coordinate fixed, then moving the remaining coordinates. Small projected loops fill by a bounded number of surface squares. To see this, move each coordinate having an outer facet to that value one unit at a time, clamping the whole loop toward that facet. Every moving edge sweeps squares on the surface because it already lies on an unchanged facet unless it is fixed on the chosen one. Parallel edges give only backtracking. The remaining loop is in a box and contracts by the same moves. All path and filling diameters are bounded absolutely. At each integer radial level a fixed surface edge or face can be used by only a bounded number of paths or fillings, since the inverse scaling on that level lies between $1/2$ and $2$ and the rounding displacement is bounded.

Pull back the gauged links along these paths. For the resulting small edge logs $B$ we get $\sum|B|^4\le C a^2$ by the multiplicity $O(r)$ and bounded lengths. For the new plaquettes the sum of squared chords is $\le C a$ by the fillings, using the chord triangle inequality for products and invariance under conjugation. Multiply $B$ by a scalar cutoff equal to one on the surface and zero near the remote boundary on the desired side, with adjacent values differing by $O(1/r)$. Taylor expansion on each square, taking out one common cutoff value, bounds the resulting action by
\[
          C\big(a+r^{-2}\sum |B|^2+\sum |B|^4\big)\le C_f a .
\]
The second term uses Cauchy–Schwarz on $O(r^4)$ links. Extend by identity and undo the surface gauge by a site transformation equal to the inverse on the surface and identity at all other vertices. This last change preserves every action term and matches the actual boundary links. This proves Lemma 5. $\square$

#### Using the cut twice

**Lemma 6 (PROVED).** Fix $K=100$. Inside $Q_R$ use disjoint closed annuli $[l,2l]$ in sup radius with $l$ successive powers of four between $\sqrt R$ and $R/8$. Split the list into two consecutive halves. There exist $C,\nu>0$ with the following properties for all large $R$.

1. There is a trial supported in $Q_{\lfloor R/2\rfloor}$ of cost $\le I+CR^{-\nu}$, target trace $\le-R^{-\nu}$ and all other traces above a fixed positive constant.
2. For any field of action at most $K$ in $Q_R$ with target trace $\le0$, at one of the outer-half cuts, leaving the tangential links on $S_r$ and the exterior fixed, the action on faces in $Q_r$ **except** the tangential boundary faces can be lowered by at least $I-CR^{-\nu}$. The target is at the center, up to a bounded displacement.

*Proof.* Write $a_j$ for the annular actions. Choose $D>C_f$ also large enough that $(K+1)/D<a_*$. In the first half choose $j$ with
\[
        D a_j\le \sum_{j<i\le\mathrm{mid}} a_i+\delta,
                 \qquad \delta=R^{-\nu}.
\]
If no such index exists, accumulating the sum backwards starting at $\delta$ multiplies it by more than $1+1/D$ each step. For small fixed $\nu>0$ this exceeds $K+1$ since both halves have at least $c\log R$ members. Likewise choose $k$ in the second half with $D a_k\le\sum_{\mathrm{mid}<i<k}a_i+\delta$. Both are eligible for Lemma 5.

For part 1 take a finitely supported trial within $\delta$ of $I$. Cut it outward at $j$, keeping the entire inside through the selected surface. Adding the extension costs at most $C_f a_j$, while all first-half annuli after $j$ have been dropped. The net increase is at most $\delta$. The support bound follows from the radii, and the elementary margin adjustment before Lemma 5 gives the stated trial.

For part 2 the same outward extension at $j$ proves that the action through its surface, including its tangential faces, is at least $I-C_f a_j$. All the annuli strictly between $j,k$ are additional and interior to the cut at $k$. The inward extension there costs at most $C_f a_k$. Subtracting its cost from the old interior cost gives at least
\[
        I-C_f(a_j+a_k)+\sum_{j<i<k} a_i\ \ge I-2\delta .
\]
The boundary plaquettes do not enter the difference. This is where one saves a power instead of averaging to an inverse logarithm. $\square$

#### Probability and normalization

*Proof of (42).* Work inside the smaller boxes of radius $T=\lfloor\beta^{1/320}\rfloor$, applying Lemma 6 at scale $T$. This leaves room even at the smallest allowed $N$. On each disjoint box absorb $t$ by deterministic signs on its links. This is possible on a box by closedness. All costs and traces in that box are now the ordinary ones. The conditional integral with tangential links on $S_r$ and exterior fixed uses precisely the faces of $Q_r$ other than the surface faces, when the variables are the links having at least one endpoint strictly inside. No other face uses them. Use $e^{-\beta\sum(1-q_p)}$ in these integrals.

A trial for this conditional integral gives a lower bound by integrating within chord $\beta^{-2}$ of every trial link. The log volume loss is at most $C T^4\log\beta$ by the Haar cap, and the action increases by at most $C T^4\beta^{-2}$ by the chord triangle inequality. Decrease $\nu$ if necessary to have $0<\nu<1$. The target margins in Lemma 6 survive this whole neighborhood.

**Upper bound.** The probability that $s$ specified disjoint boxes each have action greater than $K$ is at most $e^{-K\beta s/4}$ in the sectors of (42). Indeed group all their faces as in Theorem 16. One of the three groups has action at least $Ks/3$. On this event remove the entire group of $h\le C s T^4$ factors by bounding their product by $e^{\beta h-\beta Ks/3}$. The normalized deletion bound of §6.7 costs at most $A^{-h}\exp(C\beta h d^{1/4})$ including the transverse replication. The same bound for zero twist follows directly from (6). Here $\log A\ge\beta-C\log\beta$ by a radius $\beta^{-1/2}$ cap, and
\[
               T^4\big((\log\beta)/\beta+d^{1/4}\big)=o(1)
\]
since $d=O(\beta^{-1/16})$ and $T^4=O(\beta^{1/80})$. A union bound over three groups proves the claim for $s\ge1$.

For each remaining box of action at most $K$ on the target event there exists a radius from Lemma 6, part 2. For a **fixed** radius the event that the interior cost is at least $I-2T^{-\nu}$ above the minimum for those boundary links has conditional probability at most
\[
      \exp\{-\beta I+C\beta T^{-\nu}+C T^4\log\beta\}.
\]
Indeed use the minimum in the lower comparison of the denominator and probability Haar for the numerator. This is a uniform bound with no assumption on those boundary links. Sum over at most $T$ radii. To combine the estimates, specify which boxes have action above $K$ and fix the selected radii in the others. Condition on everything outside those selected interiors. Their integrals factor, and the high-action events in the specified boxes are unchanged. Thus the bound for the high-action boxes multiplies the conditional bounds. Summing over the choices costs at most $(2T)^m$. Since $K/4>I$, this proves the upper bound with a power saving.

**Lower bound.** Condition on the exteriors of all $Q_T$ including the tangential boundary links. Call the boundary cheap if some extension into the box, identity in $Q_{\lfloor T/4\rfloor}$, has interior action at most $C_2 T^{-\nu}$. This is a measurable test by compactness. If the actual annulus from $\lfloor T/2\rfloor$ to $T$ has cost at most $T^{-\nu}$, Lemma 5 supplies such an extension by retaining the field outside its chosen surface. Fix $C_2$ accordingly. By (39) the chance of a noncheap boundary is at most $C T^{4+\nu} d$ in any sector. This is $O(\beta^{-1/25})$ for the chosen $T$.

On a cheap boundary insert the trial of Lemma 6 at scale $\lfloor T/4\rfloor$ in the flat center. No plaquette sees both changes. The conditional probability of the target including all the requested correct neighboring signs is at least
\[
         \exp\{-\beta I-C\beta T^{-\nu}-C T^4\log\beta\}.
\]
Use the small Haar neighborhood for the numerator and the upper bound one for the denominator. Even on every other boundary there is a lower bound $e^{-C_3\beta}$, since we may condition further and resample a fixed box containing the neighborhood with a buffer. Use a fixed open neighborhood of the four-link trial of Lemma 3 on identity. All affected action terms are bounded by two, independently of the links beyond the buffer.

The interiors are conditionally independent. Take the expectation of the product of the conditional probabilities and apply Jensen to the exponential of the sum of their logs. The average extra cost for noncheap boundaries is at most $C m\beta^{1-1/25}$, without a union bound or independence of those boundaries. The stated inequalities follow, for instance with $\eta=\nu/640$ after increasing the threshold. $\square$

### 6.9 Which part of the relative comparison is now uniform

**Corollary 18 (PROVED).** In the notation of the probability proof, fix **any** cheap boundary at radius $T$. Under the conditional law the chance of one wrong signed trace at the center lies between
\[
              \exp\{-\beta I\pm C\beta^{1-\eta}\}
\]
(where the two signs denote the two endpoints). Given that trace is wrong, the conditional probability of **any other** wrong trace with base in $Q_{\lfloor T^{1/3}\rfloor}$ is at most $e^{-c\beta}$. Both estimates are uniform over arbitrary positive mixtures of these conditional laws, in any locally trivialized sector. The last estimate also holds without restricting the boundary in the ordinary and single-twist ensembles.

*Proof.* The conditional lower estimate is already proved. Conditional on the boundary the chance of interior action above $K$ is at most $\exp(-\beta K+C\beta T^{-\nu}+CT^4\log\beta)$ by the cheap trial. For the bounded-action case Lemma 6 uses only annuli far inside the given surface. Its proof applies if the cost **excluding** the outer surface is at most $K$. The probability bound for each selected radius inside follows by conditioning once more. Thus the upper estimate holds as well. If a second wrong trace is present within the smaller cube, the outward extension at the first cut retains it. In part 2 of Lemma 6 replace $I$ by $J=2+15(1-\cos(\pi/10))$ using the elementary estimate, throughout the event that such a face exists. This costs no counting factor. Since $J>I$, division proves the exponential error. Integrate the inequality for the two joint probabilities before division to pass to mixtures. Without a boundary restriction, use the high-action bound and radius argument of (42) for $m=1$ with the same replacement of $I$ by $J$ in the numerator. $\square$

This addresses a real change of exterior. In units of $\beta$ the difference of two conditional log insertion costs tends to zero **uniformly** on this class. For probabilities normalized instead by the complementary event one gets the same estimate, since the probabilities are exponentially small. There is no proof here that the unscaled log difference tends to zero.

**Corollary 19 (PROVED).** Suppose $\beta/\log N\to g$ with $0<g\le3/8$. In the ordinary and single-twist ensembles, simultaneously on every straight coordinate line of dual links,
\[
     \#\{\text{isolated elementary defect loops sharing a link with the line}\}
                 = N^{\,1-gI+o(1)}
                 \quad\text{in probability}.                           \tag{43}
\]
Precisely, for every fixed $\varepsilon>0$ all the counts lie between $N^{1-gI-\varepsilon}$ and $N^{1-gI+\varepsilon}$ with probability tending to one. The component cap of §§6.6–6.7 only needs the lower bound on $\beta/\log N$.

*Proof.* The exponent $a=1-gI$ is positive by the four-link trial. Take $0<\varepsilon<\min(a,1-a)$. For the lower bound use $M\ge cN/R$ separated target faces per line as in Theorem 15. Except with probability at most $\exp(-c M\beta T^{-\nu})$, at least half the boundaries of radius $T$ are cheap. Indeed if $s\ge M/2$ specified boundaries are noncheap the total action of their boxes exceeds $sT^{-\nu}$ by Lemma 5. Use the three-group deletion bound in the proof of (42) with $T^{-\nu}$ in place of $K$. This works because $T^4((\log\beta)/\beta+d^{1/4})=o(T^{-\nu})$, since $\nu<1$. Sum over the at most $2^M$ choices. Conditional on the exteriors, the cheap boxes give independent chances at least $\exp(-\beta I-C\beta^{1-\eta})$ of the target and correct neighboring signs. They give distinct isolated loops. The sum has mean at least $N^{a+o(1)}$ on this good set. The exponential lower-tail argument of Theorem 15 beats a union bound over all lines.

For the upper bound, every defective dual link requires a wrong face among the six on its primal cube. Thus there are $O(N)$ candidate faces along one line, and each accounts for at most four such links. Distinct isolated loops have disjoint links. If the count exceeds $N^{a+\varepsilon}$, greedy selection supplies at least $h=\lfloor N^{a+\varepsilon/2}\rfloor$ wrong faces at separations $>5R$ since a ball of radius $5R$ contains at most $C R^4=N^{o(1)}$ faces. The chance is at most
\[
             (C eN/h)^h \exp[-h\beta I+Ch\beta^{1-\eta}]
                    \le \exp[-(\varepsilon/3)h\log N]
\]
for large $N$, by (42) and the binomial bound (expand $(1+h/(CN))^{CN}$). Sum over lines. $\square$

At fixed physical side this measures how many elementary loops are met, even in a box with one unit of imposed mod-two flux. It also measures a limitation of the §9 transfer. The leading classical price cancels, and the possibility that a second nearby defect changes that price has an exponentially small conditional weight. The remaining error in the first price is still far too large to sum over the sites in (43).


### 6.10 The leading insertion cost on the neutral magnetic cube

**Theorem 20 (PROVED).** Suppose $\beta/\log N\to g$, $0<g\le3/8$. For **every** closed twist, (42) holds for $m=1,2$ including the version with isolation. The constants can depend on $g$. Conditional on one wrong signed trace, the probability of another wrong trace within sup radius $\lfloor T^{1/3}\rfloor$ is $\le e^{-c\beta}$, where $T=\lfloor\beta^{1/320}\rfloor$. These conclusions hold also in the neutral average for every magnetic pattern in (14), including $(1,1,1)$. For that average read the signed trace in the sampled sector. The defect graph itself is the same prescription in all the sectors since $dt=0$.

For counts the following statements hold in each of these laws.

* Equation (43) holds on a specified straight line, uniformly in its location and direction. For each fixed exponent tolerance, with probability tending to one at most $N^{2+o(1)}$ of the $4N^3$ lines are exceptions.
* In **every** coordinate three-dimensional slice simultaneously the number of isolated elementary loops sharing a link tangent to the slice is $N^{3-gI+o(1)}$ in probability.

Neither claim about exceptions controls winding in the exceptional set.

*Proof.* We do not compare a local rare numerator to a denominator by paying $Z_0/Z(t)$ at one site. Spend this ratio **once** to count all boxes with unusually high action, then use translations.

Fix $b_0>0$ with $\beta\ge b_0\log N$ eventually. Increase $K$ in Lemma 6 to a fixed $K\ge100$ with $Kb_0/4>10$, decreasing $\nu$ if necessary. Call a center high if the signed action of its $Q_T$ exceeds $K$. For $s$ specified disjoint boxes to be high, some group of plaquettes containing a common direction must have action at least $Ks/3$ in their union. Use the same three groups as in §6.7. Use (6) directly for that group. As $T^4\log\beta=o(\beta)$, the probability is at most
\[
              e^{-K\beta s/4}\, Z_0/Z(t).
\]
With $s=N^2$, (38) and at most $N^{4s}$ choices give a failure probability $\le e^{-c\beta N^2}$. Thus with this exception there are fewer than $N^2$ disjoint high boxes. A maximal disjoint subcollection covers the high centers after doubling the radius, so the total number of high centers is at most $C T^4 N^2$. The signed action law is translation invariant. It follows that
\[
             \Pr_t\{\text{specified center high}\}
                     \le C T^4 N^{-2}+e^{-c\beta N^2}.                  \tag{44}
\]
All bounds used to this point are uniform over the period bits.

For $m=1,2$ take the union bound (44) at the target centers. Off this event the radius and conditional-minimum argument for (42) works verbatim, since it uses no sector comparison at all. The extra probability $N^{-2+o(1)}$ is negligible compared with $\exp(-m\beta I)$ since $2g I<2$. The lower bound in (42) was already unconditional. For a second nearby trace use $J$ as in Corollary 18 for the low-action contribution. Divide the sum of that contribution and (44) by the lower bound at one site. Both errors are exponentially small in $\beta$. A neutral average normalizes by $\sum_e Z_{(M,e)}$, so it is a positive mixture with weights proportional to the eight masses. Integrate the joint inequalities, including the one before conditioning. No lower bound on any individual mass enters.

For the upper count note that for **any** separated $h$ targets, the probability that all are wrong and none high is at most $\exp(-h\beta I+Ch\beta^{1-\eta})$. Just retain the selected interior cost excess events in the proof of (42). Thus the upper-tail proof of (43) applies simultaneously to all lines for wrong faces at centers that are not high. Each high center can be a candidate for only a bounded number of lines, so at most $C T^4 N^2$ lines have to be excepted. On a specified line the chance of any such center is $O(T^4/N)$ by (44). For three-slices the candidate count is $O(N^3)$, and use $h=\lfloor N^{3-gI+\varepsilon/2}\rfloor$ in the binomial estimate of (43), for any sufficiently small fixed $\varepsilon>0$. The total contribution from high centers is negligible even if all are in one slice, since $3-gI>2$.

For the lower count we need cheap boundaries. **FAILED shortcut.** Replacing $K$ by $T^{-\nu}$ in (44) would leave an entropy $4s\log N$ larger than the available exponent. We will only count failures at a positive fraction of a preselected list. For any fixed family of $m'$ mutually disjoint boxes the chance that at least half have noncheap boundaries is at most
\[
       2^{m'}\exp(-c\beta T^{-\nu} m')\,Z_0/Z(t).
\]
Indeed their boxes must cost at least $T^{-\nu}$ each, and (6) applies as above since $T^4(\log\beta)/\beta=o(T^{-\nu})$. For each three-slice take $m'\ge cN^3/R^3$ separated target faces, one for each selected parallel tangent link. The exponent dominates (38), uniformly over the $4N$ slices. On at least half cheap boundaries the conditional lower-tail argument for (43) gives the required $N^{3-gI-\varepsilon}$ distinct isolated loops, with an error beating the union bound.

On each line preselect exactly $M=\lfloor cN/R\rfloor$ separated targets, by translates in each direction. If at least $N^2$ lines have more than half noncheap boundaries, one direction gives at least $N^2/4$ such lines. By greedy transverse spacing select $F=\lfloor c' N^2/R^3\rfloor$ of them with all their targets mutually separated. For their joint list $m'=FM$ the preceding estimate applies. The entropy of choosing the lines is at most $\log 4+3F\log N$, negligible compared with $\beta T^{-\nu} FM$, and $FM\ge c'' N^3/R^4$ also beats the full twist loss in (38). Thus except with probability tending to zero there are fewer than $N^2$ exceptional lines for this boundary test. For every other line the probability of the good-boundary test **and** too few loops is bounded by the conditional lower tail as before. Sum over all lines. Translation invariance within each direction shows the chance of being an exception on any specified line tends to zero (bound by the probability of the exceptional-count failure plus $N^2/N^3$). This proves the two count assertions. $\square$

### 6.11 Cost of deleting the entire microscopic gas

**Theorem 21 (PROVED).** On the scaling of Theorem 20, for **all** closed twists and also for their neutral mixtures,
\[
 \begin{split}
       -\log\Pr_t\{b=t\}&=N^{4-gI+o(1)},\\
       -\log\Pr_t\{db=0\}&=N^{4-gI+o(1)}.                            \tag{45}
 \end{split}
\]
The notation means a limit of logarithms divided by $\log N$ for the positive quantities on the left. The second condition tests the adjoint field and allows all closed sign arrays.

*Proof, cost from below.* Use $m'\ge cN^4/R^4$ disjoint targets as at the end of Theorem 20. The chance that fewer than half have cheap boundaries is at most $\exp(-c\beta T^{-\nu}m'+C\beta N^2d^{1/4})$ by that same estimate and (38). Otherwise the conditional probability of no isolated elementary loop is at most
\[
       \exp\big(-\tfrac12 m'\exp[-\beta I-C\beta^{1-\eta}]\big)
\]
by the independent conditional interiors. Each successful test forces $db\ne0$. This gives the claimed direction.

*Cost from above, ordinary law with an additional constraint.* It suffices to make all the signs correct. First work entirely in the ordinary ensemble. Fix an arbitrary set $H$ of $O(N^2)$ faces and a small constant $0<\rho<1$. We require $q>1-\rho$ there in addition to positive trace everywhere. Increase $K$ as in §6.10. With probability tending to one **every** $Q_T$ has action at most $K$ by the high-action estimate before (42) and a union bound over the $N^4$ centers. By (42) at one face and Markov, for every small fixed $\varepsilon>0$ the number of wrong signs plus $|H|$ is at most $M=\lceil N^{4-gI+\varepsilon}\rceil$ with probability tending to one. Call violations of either requirement faults. Each costs at least $\rho$. I give a repair by resampling that works on this typical set. It uses boxes whose largest possible size depends on $K,\rho$ alone.

Choose $a'<a_*$ with $C_f a'<\rho/4$. Use a list of $L$ scales $l_j=l_0\, 256^j$ for $1\le j\le L$, $l_0$ a large fixed integer. Put $K'=\lceil K/\rho\rceil$ and take $L>(K')^2+K'K/a'+10$. Connect the base points of faulty faces at sup distance $\le 10l_L$. Every component has at most $K'$ points for large $N$. Indeed a larger one has a connected subset of $K'+1$ points within distance $10K' l_L$ of a point and thus in one $Q_T$, costing more than $K$. Multiple faults at a base point can only help this estimate.

In each component choose one scale $l$ at which no pair distance lies in $[l/10,10l]$ and every annulus $[l,2l]$ about its points costs at most $a'$. Each pair eliminates at most one scale and for each point at most $K/a'$ annuli fail by disjointness inside $Q_T$. Hence such a scale exists. Distance less than $l/10$ is now transitive by the triangle inequality and the gap in distances. For each resulting class take a representative, and use Lemma 5 there to choose a cube with boundary at radius in $[5l/4,7l/4]$. The cubes are mutually separated, including between distinct original components. All the faulty faces are strictly inside, and on each boundary there is an inward extension of cost at most $\rho/4$. Thus all its interior traces meet the stronger test with a fixed margin. The number of cubes is at most $M$.

Make the probability comparison without assuming independence from the chosen list. For **each fixed list**, consider the exterior event that every unchanged face meets its requirements and each boundary admits such a low-cost extension. This is a measurable event of the exterior links alone. The union of these events contains the typical set. There are at most $(M+1)(C N^4)^M$ lists including the empty list. On each exterior event the conditional probability of no faults is at least $\exp(-C'\beta M)$ by the uniform margin, bounded cube size, a small product Haar neighborhood and conditional independence. Consequently
\[
     \Pr_0\{\text{no faults}\}\ \ge\
       \frac{(1-o(1))\exp(-C'\beta M)}{(M+1)(C N^4)^M}.
\]
*Inserting all periods.* Choose the usual flat stack of $ij$ faces with two fixed coordinates for each requested bit. In each coordinate use widely separated offsets for the at most three stacks using it. Thus stacks sharing a coordinate are far apart. Complementary pairs of stacks have a single crossing neighborhood each. Other representatives are obtained by link sign changes. Take $H$ to contain all faces within sup distance 20 of these stacks, so $|H|\le C N^2$. Pick a fixed $\alpha$ strictly between $\pi/8$ and $\pi/4$, for instance $\pi/6$.

Starting on the no-fault event, edit the four boundary links of each stack face. These link sets are disjoint. In a local frame where they are near identity, left multiply the four links oriented around the face by $\exp(\mathbf i\alpha)$ and return to the original frame. Use the same orientation convention on all parallel faces. For every complementary crossing, choose a **single** tree frame in the cube of radius 8 about its four specified coordinates for the target faces with bases within distance 4 of that crossing. Other target faces can use their own small tree frames. All the required links in these frames are uniformly close to one by compactness as in Lemma 3 when $\rho$ is small. These are prescriptions of desired link values at a fixed starting field. No invertibility of a field-dependent frame choice is being assumed.

Every target face gets negative trace with a fixed margin, since the limiting trace is $\cos(4\alpha)$. Every other face touched by just one stack sees at most two edited links. A parallel neighbor has at most one, and a transverse face has at most the two parallel edges. Its holonomy therefore has angle at most $2\alpha+\arccos(1-\rho)<\pi/2$ by bi-invariance, regardless of frames. A face touched by two stacks must lie at a complementary crossing and be mixed, with one direction in each pair. Both edges in each direction are then edited, since the stack repeats at all transverse positions. Opposite edges in positive coordinate orientation get identical rotations in the common frame in the identity limit. The two rotations commute, so the limiting mixed plaquette is one. This proves the signs with uniform margins for small fixed $\rho$, including at every crossing.

Let $D$ denote this fixed set of edited links. Conditionally on the unedited links for which some no-fault completion exists, the desired twisted event therefore contains a product of Haar balls of fixed positive radius on $D$. The test of existence is measurable, for example by openness of the strict inequalities. The unnormalized twisted integral over $D$ is at least $e^{-C\beta N^2}$ times the ordinary integral restricted to no faults, since $|D|=O(N^2)$, only $O(N^2)$ terms can differ and each exponent per face lies in $[-\beta,\beta]$. Integrate and use $Z(t)\le Z_0$ to get
\[
            \Pr_t\{b=t\}\ge e^{-C\beta N^2}\Pr_0\{\text{no faults}\}.
\]
Take the exponent tolerance to zero, using $\beta=O(\log N)$ and $4-gI>2$. Since $b=t$ implies $db=0$, this proves (45). Uniformity over the finite list permits arbitrary positive mixtures. $\square$

**Consequence.** In a box of fixed physical side, restricting to closed dynamical trace signs already loses a factor $\exp[-N^{4-gI+o(1)}]$ in every sector. This is much larger in minus-log units than the entire upper bound (38) on the twist cost. Even matching the exponent in (45) between sectors says nothing about cancellation to order one. A useful restriction to a defect-free background would need its normalization restored with substantially better precision.


## 7. Controls, limits and next step

**PROVED, fixed-coupling contrast.** In compact U(1) with Wilson weight at any fixed finite $\beta$, the uniform bound on the largest component in Theorem 15 is false for the analogous signs of $\cos F_p$. To check it, repeat the opposite parallel 1-link assignment of §5.4, with circle angles $\pm\pi/3$, at $m$ consecutive positions along direction 3 for one 12 square. The negative plaquettes are just this stack. Intervening 13 plaquettes see equal angles, end ones see one angle, and all other affected plaquettes apart from the stack also see only one. The dual squares form a rectangle of size $m$ by one. Its boundary gives $2m+2$ connected defect links. Include a collar of identity links in the prescription. All sign inequalities persist on a product open set. For each fixed $m$ its conditional probability given the exterior is bounded below uniformly in the volume by its Haar mass times $e^{-2\beta J_m}$ where $J_m$ counts incident faces. Revealing disjoint boxes in turn gives absence probability at most $(1-p_m)^{\#\rm boxes}$ for this $p_m>0$. Take the volume limit for each $m$. The same construction works at fixed coupling in SU(2). This contrast detects the bare scaling and cannot by itself exclude an emergent photon.

**ARGUED, control theories.** The phase descriptions are the tests stipulated in the brief, not inputs to the proofs.

| Control | What the argument actually tests |
|---|---|
| Weak four-dimensional compact U(1) | The four-link harmonic argument works on a circle too. The sign cost (1) vanishes on closed twists. A fixed bare coupling fails the cap on component size just proved. At logarithmically increasing bare coupling a circle can pass the elementary-loop test as well. Contractible lines give no flat-mode potential. A surviving visible flux in the dilute class is consistent with (26). |
| Soft scalar breaking of supersymmetric SU(2), in the proposed Coulomb regime | After matter is integrated out there is no supplied single-plaquette Gaussian splitting with the bounded one-link exterior of (2). Even if its Abelian sector passed the two positive comparisons, they would predict a slow flux. Strong coupling and the center symmetry are insufficient. |
| Three-dimensional Abelian Higgs without monopoles, uncondensed side | The unit-charge term of (G3) is absent. A curvature perturbation and the gradient estimate cannot give the missing cosine. |
| Three-dimensional compact U(1) on the massless continuum trajectory | A positive bare charge activity can screen at a fixed lattice spacing. The required lower bound is on the rate **in physical units**, the role of (2.14) in the supplied paper. A point-defect activity decaying exponentially in inverse spacing loses against any power from changing units. The four-dimensional closed-line filling argument does not apply to individual points. |

For the counterexamples in `drafts/push/2668.md` §2.12(iv), the four-link separation uses the exact homogeneous Wilson action in every plane and the fact that **each other plaquette touches at most one of the four links**. A cell interaction or a hypercube term is not covered by that proof. Nor did I deduce a mass gap from these properties. In the terms of 2688, the multiple cuts use actual conditional factorization after fixing the remaining links **and** the same field read in all four directions. The non-Wilson gases in §4 make their own assumptions and assert no such Wilson identification.

**CITED and checked scope.** I read the supplied text at the relevant sections and inspected the equations in the PDFs, including (6.8), (9.7), (10.8)–(10.17) and the component polynomial on p. 101. The paper's Theorem C is a consumer for its three-dimensional gas class. The source README, “What is not claimed”, explicitly leaves uniqueness, rotation invariance and identification with the formal action outside the claim. I made no inference about the four-dimensional releases from the existence of that result. The source's kernel checks are author reports. No rebuild or outside submission was made.

**New work and predecessors.** For (1) the large-coupling deletion method is from row 1345, the open all-coupling question from 1358, the Gaussian bridge already in the local record (e.g. `record/library/gap-seed2-astra62.md` (1) and the preceding source list). The additional steps are separation after arbitrary positive mixing by a diagonal slice and harmonic growth, and accumulation by maximizing a penalized log mass. Equation (8) and the sheet transform have direct predecessors. For (42)–(45), Lemma 5 credits the gauge inputs. The two-sided extension, paired cuts, transfer to rare normalized probabilities and sector comparisons are the main arguments to check. I do not claim a literature priority search. A rerun of the source proof was skipped as requested. All PROVED labels here mean written arguments, not kernel certification. `work/WilsonComparison.lean` contains eight auxiliary implications only, unrun. No numerical estimate or simulation is used in a proof. The seven tool cards in `tools/` passed the supplied reader without changing its index.

## No-Go Discipline Gate

This is a scope check of the negative conclusions. There is no repository PR, campaign runner or formal gate claim in this job.

* **N1.** ATTEMPTED. For arbitrary signed expansions resolving the indicated sheet marginal with disjoint ownership at common test links, full independent component marking fails by Theorem 2. For activation of odd packet factors on arbitrary subsets, even after cancellation, Theorem 3 gives a contractible example. For one common activation of all packets on both resolutions in a nonzero magnetic sector, Theorem 4 forces an uncancelled singularity. For alternative literal sign lifts, §§5–6 state exactly the locality, variation or component assumptions that retain the estimate and give counterexamples to deleting them. For the dual law (19)–(22) the separated test (26) is a direct contradiction to a gap of a visible flux under §4.3. These are distinct quantified implications. None is an exhaustion of all representations.
* **N2.** There is no asserted number of independent physical conditions. For clarity the candidate routes can overlap.

| Pair of proposed inputs | Does the first imply the second? | Does the second imply the first? |
|---|---|---|
| Arbitrary-subset uniform zero-freeness on a family including the same sector and both tilings, and its homogeneous restriction | Yes, take the full set and cancel | Unresolved |
| Component marking at the original weights and a packet interpolation | Unresolved | Unresolved |
| A closed-period-only comparison and either full-source interpolation | Unresolved as a construction | Unresolved as a construction |
| Dual-law representation and a Wilson packet expansion | Unresolved | Unresolved |

* **N3.** The terms “background” and “canonically normalized” refer respectively to an explicitly specified unmarked factor or flat source, and $F=\sqrt\kappa f$. Identification and positivity were made hypotheses, including the physical test space and the optional global-sign argument. No identification with a continuum gauge field is implicit.
* **N4.** No prior negative result is used as a witness of impossibility. Row 1358 lines 121–137 control only the large-$\beta$ normalized sheet coefficients. Its check at line 146 names precisely the missing bound (1) but does not prove it. The marker failure, the real-path failure and the flux correlation are proved separately here. The failure of a local thin sign is not evidence of failure of a closed twist.
* **N5.** At a face the result is a local harmonic and an insertion estimate. At a cube it is the strict reflection loss. For a momentum test it is the two polarizations of §4.2. At a block it is the collar and the Fourier marginal. The lattice-wide tests use actual partition sums, separated boxes, or the simultaneous component count. There is no spectral claim based on a single face or one lattice spacing.
* **N6.** Reassigning a contact term equally to the two flux tests cannot change (25). Reassigning local boundaries to the unmarked sum **can** change the component test. Section 3.4 explicitly exhibits this escape. No new axiom is needed or proposed.
* **N7.** Strongest objection. The useful part of the Goldstein–Guevara proof might start *after* summing neutral clusters. In particular their §12.7 subtracts the local surfaces of wires before assigning a sign. Our bad raw sheet could then contribute nothing to the marked support. A field-dependent construction could also gain very large factors from the microscopic loops, as (36) proves. To defeat this objection one would need an estimate on the residual homology weights or on the cost of the normalized change of angular measure. I have neither. This prevents a broader negative conclusion.
* **N8.** Searched `record/FINISH.md` and the targeted notes for thin monopoles, pressure deficits, signed packets, winding sheets, Fourier sectors, zero-free tests, magnetic loops, local decoding and small circles. The older rare-sheet failure (1358, 1360) left genuinely different block links open. The repaired-probe result (2684 §54) overcomes raw sign errors by reading the local syndrome, as the comparison in §§6.3–6.5 also shows. Theorem 12 here retires the assumption that adjoint rerouting alone always costs a length. Neither repair supplies the closed-sector partition ratio.

## 8. Beyond the common logarithm

**Target after (45).** Compare the **unscaled log odds** of one wrong signed trace under the ordinary and neutral $(1,1,1)$ laws, at fixed physical side. The first target is an $o(1)$ difference. Eventually the errors must be summable over possible sites. Even success would still leave longer currents, the closed period weights and the neutral spectrum.

**ARGUED, route.** A wrong trace cannot occur in the small-field region. This makes a discontinuous indicator particularly simple to insert in the November construction. Keep the exact normalized conditional expectation after blocking. On the large-probability set, differentiate a local gas factor before dividing. A bound on its inverse in the actual law is needed. Use the paper's §9 principle of paying for the numerator and its partner together. A constant bound on the ratio of two shell kernels used alone would give only $O(1)$ in the target.

