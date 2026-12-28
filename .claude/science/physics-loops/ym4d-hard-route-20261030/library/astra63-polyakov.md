Row 2691, gpt-6.3-astra max, four sessions, 2026-12-28. Written by its author, NOT CHECKED by another model; four Lean files named in the text were never run. The tool cards it names are in github.com/jonathonreilly/math-tools. The paper it reads is Goldstein and Guevara, github.com/marikgoldstein/qed3-mass-gap, folder polyakov, revision 9157b41.

---

**Imagined prompt from David Brydges** (my formulation)

“Start with an exact comparison of the two measures at the scale where screening is supposed to begin. Find the inequality that pays for the volume of that scale. A monopole analogy leaves its coefficient undetermined, a flux ratio can miss neutral states, and reflection positivity can only sharpen decay already obtained. Prove the strongest part of the comparison that survives removal of the cutoff, or give a counterexample to the proposed inference. Test it against a massless theory with the same input bounds.”

## Aim and current status

**ARGUED.** I would keep Jaffe and Witten's question, including identification and nontriviality for each compact simple group. I would change the first test. How much can **any** local measurement, even a very rare one, tell us about distant fields or low states? And what can a defect gas still explain if its microscopic currents can be removed without changing the spectrum at fixed physical size? No money, account or owner action is needed.

**The four-dimensional gap remains open.** PROVED means a written proof, with dependencies stated. There are three levels of evidence. The finite flux estimates below need no continuum construction. The ordinary SU(2) comparison uses the matched one-step inputs in §8.6 from the November 4 release and the local mathematical work in `unwind-20261224.md`. The comparisons of modified measures need the further hypothesis of §19. These applications are hand arguments. No new Lean proof has been run.

* **The most direct SU(2) result is in §§25–26 and 28.** Let $a$ be the number of lattice steps per physical unit on the selected Wilson sequence. For any prescribed links inside a box of radius $o((\log\log a)^2)$ in lattice steps, their **density relative to the common reference** differs from one by at most $a^{-4+o(1)}$ for all pins a fixed physical distance away. This includes arbitrarily unlikely prescriptions. Two separated boxes have joint density relative to the product of their actual marginals within $a^{-8+o(1)}$ of one. The corresponding trace norm bounds hold for joint quantum measurements in the low-energy band, including the electric representation. Even a sum of $O(a^3)$ bounded single-patch operators has compression within $a^{-1+o(1)}$ of its vacuum scalar. This excludes a Maxwell two-point function obtained by local additive reports with the dimension-two normalization. A massless state visible through a dimension-four operator survives the test.
* **How the comparison works.** Use the idea of Goldstein–Guevara §9 twice. Exchange two fields between cheap collars while keeping the exact interior prescriptions. The costs of both cores cancel before estimating a rare density. Carry this normalized density through the ordinary chain as one insertion. For the signed gas divide only after restoring a positive integral with one component filled, (56). For a quantum test remove the incident plaquettes and pay the partition ratio, (133). Site reflection positivity of a square-root convolution is unnecessary.
* **The flux result in §§18, 21 and 23 is finite.** In a single unconstrained SO(3) plaquette law, read a spatial period after a minimum length repair. Two readings on an even torus of comparable sides $L$ disagree with probability between $e^{-C\beta L}$ and $CV e^{-c\beta L}$ for large $\beta$, with $V$ the volume. A narrow strip around a plane suffices for a power-accurate reading. This works also for the analytic weight $\cosh(\beta q)/\cosh\beta$, with $q$ the fundamental half-trace of a lift, and for the noisy auxiliary signs.
* **With the additional inputs in §19**, the six corrected bits have the weights of the 64 closed Wilson twists up to vanishing absolute errors at fixed physical sizes. The eight magnetic blocks reproduce the neutral Wilson spectra in the respective classes, (117)–(120), (139). The proof reflects with all sectors present **after** testing every cell, then selects a class. The log cross ratio on complete SO(3) pins diverges at least as $c\beta a$. There are at least 63 exponentially slow nonconstant stochastic modes in the four-dimensional equilibrium law. These are obstructions to using uniform mixing across all bundles. They imply no splitting bound between magnetic vacua and no gap result on $\mathbb R^4$.
* **Other results.** §§11–14 remove wrong signs or impose a shrinking curvature cap in the original Wilson sectors at the cost of a common bulk term plus $o(1)$ in the full log integral. §§15–16 give a bounded-action SU(2) refinement and loss of information on a straight coarse grid. §§1–10 separate local sign frustration from a period and show why the microscopic current lacks the constant-mode potential of §10 of the paper.

**FAILED.** No improved cold-box entrance, area law, uniform physical gap or large-circle estimate. In the weakened-wall test the bounds (132), (138) apply at the intact endpoint. Changing adjacent plaquettes removes the Wilson buffer. See §29 for the controls, first source dependency and next test on a growing patch.

Checkpoint. Goldstein–Guevara 9157b41, `OpenAI-YM-20261104`, `unwind-20261224.md`. Thirteen tool cards and four unrun finite Lean files. No independent audit or claim of literature priority.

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


## 7. Controls and limits of §§1–6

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

**New work and predecessors.** For (1) the large-coupling deletion method is from row 1345, the open all-coupling question from 1358, the Gaussian bridge already in the local record (e.g. `record/library/gap-seed2-astra62.md` (1) and the preceding source list). The additional steps are separation after arbitrary positive mixing by a diagonal slice and harmonic growth, and accumulation by maximizing a penalized log mass. Equation (8) and the sheet transform have direct predecessors. For (42)–(45), Lemma 5 credits the gauge inputs. The two-sided extension, paired cuts, transfer to rare normalized probabilities and sector comparisons are the main arguments to check. I do not claim a literature priority search. A rerun of the source proof was skipped as requested. All PROVED labels here mean written arguments, not kernel certification. `work/WilsonComparison.lean` contains eight auxiliary implications only, unrun. No numerical estimate or simulation is used in a proof. The cards for the original paper are supplemented by the adaptation in §8.4.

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
* **N7.** Strongest objection. The useful part of the Goldstein–Guevara proof might start *after* summing neutral clusters. In particular their §12.7 subtracts the local surfaces of wires before assigning a sign. Our bad raw sheet could then contribute nothing to the marked support. A field-dependent construction could also gain very large factors from the microscopic loops, as (36) proves. To defeat this objection one would need an estimate on the residual homology weights or on the cost of the normalized change of angular measure. At this point neither is available. Section 11 subsequently estimates the cost of one particular change, leaving residual homology weights open.
* **N8.** Searched `record/FINISH.md` and the targeted notes for thin monopoles, pressure deficits, signed packets, winding sheets, Fourier sectors, zero-free tests, magnetic loops, local decoding and small circles. The older rare-sheet failure (1358, 1360) left genuinely different block links open. The repaired-probe result (2684 §54) overcomes raw sign errors by reading the local syndrome, as the comparison in §§6.3–6.5 also shows. Theorem 12 here retires the assumption that adjoint rerouting alone always costs a length. Neither repair supplies the closed-sector partition ratio.

## 8. Beyond the common logarithm

**Target after (45).** Compare the **unscaled log odds** of one wrong signed trace under the ordinary and neutral $(1,1,1)$ laws, at fixed physical side. The first target is an $o(1)$ difference. Eventually the errors must be summable over possible sites. Even success would still leave longer currents, the closed period weights and the neutral spectrum.

**ARGUED, route.** A wrong trace cannot occur in the small-field region. This makes a discontinuous indicator particularly simple to insert in the November construction. Keep the exact normalized conditional expectation after blocking. On the large-probability set, differentiate a local gas factor before dividing. A bound on its inverse in the actual law is needed. Use the paper's §9 principle of paying for the numerator and its partner together. A constant bound on the ratio of two shell kernels used alone would give only $O(1)$ in the target.


### 8.1 Result and scope

**Theorem 22 (PROVED from the inputs below, conditional on using them together).** Write $a=d_n$ for the lattice steps per physical unit and $\beta$ for the Wilson coefficient at the top of the **ordinary** reference chain below. Take any fixed $0<r_0<r_1<\infty$, $r_0a\le N\le r_1a$. Put $D_p=1_{\{(-1)^{t_p}q_p<0\}}$. Use any bounded Borel gauge invariant real test $f_p$ of the links in a fixed neighborhood of $p$, in a local trivialization of $t$, with $|f_p|\le D_p$. The bound is uniform in the test, even if chosen anew for each cutoff. Write $m_f$ for its mean in the untwisted reference torus at the same $\beta$. With $\alpha=4-1/48$, for every $0<s\le1$,
\[
 \mathbb E_t\left|\mathbb E_t(f_p\mid\mathcal E_p)-m_f\right|
 \le \exp[-\beta I+o(\beta)]\,a^{-s\alpha+o(1)}.                         \tag{46}
\]
Here $\mathcal E_p$ reads everything outside $Q_{\lfloor c a^s\rfloor}$ about $p$, including its surface links. Take $0<c<\min(1/32,r_0/16)$. One may reveal the sector in an arbitrary positive mixture. For $s=1$ the mean itself satisfies this estimate even with **arbitrary** Wilson boundary pins outside a slightly larger fixed physical box. This last assertion concerns the pinwise mean, not a supremum over configurations of a microscopic collar. Neither statement assumes a lower bound on any twisted partition ratio.

In particular, for a single error, or that error isolated by prescribed correct signs in a fixed neighborhood, the **difference of log odds** for any two sectors or neutral laws is
\[
                         \le a^{-\alpha+o(1)}                              \tag{47}
\]
in absolute value. For arbitrary $|f_p|\le D_p$ as above, sum the **absolute** differences of means over the entire physical torus, allowing different tests at different sites. The bound is
\[
                 a^{1/48+o(1)}e^{-\beta I+o(\beta)}=o(1).               \tag{48}
\]
These are estimates for a tuned sequence. Theorem 20 alone on an arbitrary sequence with the same limiting slope does not give (46).

**CITED inputs and matching condition.** $U$ denotes `record/ym4d-opus56-free/snapshots/unwind-20261224.md` and $R$ denotes `_releases/OpenAI-YM-20261104/lean/YM/`. The following list specifies the hypotheses of Theorem 22. All source paths in §§8.1–8.3 without a prefix are relative to $R$. This is a finite-volume implication at sufficiently late levels. No estimates at strong coupling, infinite-volume limit or continuum identification are inputs.

1. Use one positive Markov blocking chain on a fixed admissible torus of period $P$, a sufficiently large multiple of four, lattice side $P d_i$ on level $i$. Its top law is ordinary Wilson. Use $U$ Appendix D (R1)–(R5) with the slow prices there, Appendix C (W1)–(W5), §4.4 (I2) and §4.5 Theorem S′. The last two are deductions in $U$. Specifically $d_0=1$, $d_{i+1}=L_i d_i$, $L_i\to\infty$, $b_i=\bar b+g\log d_i$, $g=11/(3\pi^2)$, $b_n/2\le\beta\le 2b_n$. With $b=b_i$, write $u=\log\log b$, $H=e^{u^2}$, $B=\lceil(\log b)^2\rceil$, $\tau=H/\sqrt b$, $\lambda_i=\exp(-H^{1/5})$. The bound $Q$ on local stage parameters including block sides is $O(\log u)$. We need the support exponent $\kappa_i\ge\kappa_*>0$ of the source norm with $\kappa_i\le O(\log u)$, as allowed by including it in the stage prices. See $U$ (E1) and $R$ `RG/History.lean` 62–104, 132–174. In fact $\kappa_i B^4=o(H)$ suffices for the upper bound. No equality $\beta=b_n+O(1)$ is required.
2. Use the literal Wilson launch of `Extra/WILSON_STARTUP/Cake.lean` 22–85, or an injection preserving supports, inventories and values, with eligibility carried forward and unused slots zero. The launch uses the decomposition with a gas, even though the unmarked product is just Wilson. At every subsequent level use the actual unmarked gas of that chain and its true normalized density.
3. Use the one-insertion estimates of §8.2 for $d=4$ on **these same steps**. These are bounds on unnormalized densities with the reference vacuum normalization. They are specified below so this condition is testable independently of a claim about the final theorem of $R$.

**Status.** Section 8.6 below matches the marked history, top address convention and slow prices by hand from the source statements and improves $\alpha$ to four. I have not kernel-checked the instantiation. A chain supplied only with (I0)–(I6) is insufficient as a citation for item 3. There is no use of a corresponding construction on a twisted torus.


### 8.2 Following one insertion

**CITED, notation and one-step inequalities.** At level $i$ write the vacuum density before normalization as $e^{-F}G$. For the gas, sum products of $K_j$ over families with disjoint supports $S_j$. The nonempty inventories $I_j\subset S_j$ partition the flags, which are all vertices of faces of chord $>\tau$. A nonzero activity must be eligible, including $S_j\cap\mathrm{flags}=I_j$. If $\nu(S)$ is the connected cover number by $B$-balls, then
\[
 \sup_x\sum_{j:x\in S_j}e^{\kappa_*\nu(S_j)}\|K_j\|_\infty\le\lambda_i.
\]
The entries of an insertion, divided by the vacuum density, have the form
\[
 c_i+P_i+\sum_l 1_{\mathrm{healthy}(S_l)}h_l+
        \frac{\partial_zG(K+z\omega)|_{0}}{G(K)} .                       \tag{49}
\]
Here healthy means no flag on the set. $P_i$ is the masked nonconstant part of the fixed local section, with coefficient norm $X_i$ (sum of absolute coordinates). $c_i$ is a scalar. For $h_l$ use the regularity, vanishing jet and derivative budgets of `Source/Insertion.lean` 32–68, `RG/Masks.lean` 142–170. In particular the absolute values on healthy fields are bounded by the derivative budget of order zero. The $\omega_j$ are Borel, gauge invariant, read the final links and flags on $S_j$, and vanish off eligibility. **All** regular and nonzero marked supports contain the origin. Write $t_i$ for a remainder budget. With $e_l$ the full regular bounds, it pays
\[
 \sum_l e^{\kappa_i\nu(S_l)} e_l+
 \lambda_i^{-1/2}\sum_j e^{\kappa_i\nu(S_j)}\|\omega_j\|_\infty\le t_i .
                                                                         \tag{50}
\]
The primary satisfies $\|P_i\|_\infty\le C b_i^C X_i$. Indeed for fixed degree the section is a fixed finite list of local smooth representatives on a compact product, with inverse powers of $\tau$ of bounded order. See the scaled core in `Coefficient.exponentialEntry`. One can take real parts throughout when evaluating a real test.

Here is the one-step input in detail. For a step $i+1\to i$, put $L=L_i$, $w=L^{-2/5}$. Multiply the pushed density by $L^4$. A nonconstant primary coordinate vector $v$ on a single axis has leading coordinates $T(\mathrm{vowel}(v))$, error in coordinate norm $\le w\|v\|_1$ and remainder budget $\le C_i\|\mathrm{vowel}(v)\|_1$. $\|T\|_1\le C_i$. For a single regular or forced entry with cost $y$ in (50), the lead is zero and each of the two budgets is at most $wy$. The scalar pushes exactly with factor $L^4$. Use $1\le C_i\le L^{1/48}$.

Source locations for these inputs, all in $R$:

* `MergeProof/Escarp.lean` 27–43 gives the hypotheses and the call to `clocksHere` in `MergeProof/Crowding.lean` 67 ff. Use that call at stage $J(i)\ge7$, with the predicate true on every wing, so **all** gas indices are allowed. The log-key condition is automatic. The three bounds are `MergeProof/Wallet.lean` 23–34, `Stampede`. The input predicates are `Extra/SOURCE_HISTORIES/LocalDebt.lean` 50–70 and `Stock.lean` 15–22. For a forced slot there is no Taylor expansion of the test.
* `MergeProof/Chalet.lean` 30–34 and `Sonata.lean` 24–48 give the exact density identity, the remainder bound and linear combination. The orbit and turn costs dropped here are at least one. See also `Extra/SOURCE_HISTORIES/Play.lean` 44–58 for the multiplier and the vacuum, `Reserve.lean` for the rate, `Replay.lean` 47–52 for the bound by the stage worth. With the bank inequality of `Bid/Loan.lean` 18–38 the sixth power of that worth is at most $L^{1/8}$ by monotonicity. This deliberately retains a loss $1/48$.

**PROVED, consequence.** In the SU(2) frame of degree four every nonconstant coordinate has grade four. Indeed the jet variables have degrees $j+2$ and each color vector transforms in the adjoint representation (see `Labels/Jet.lean` 20–25, 62 ff., `Labels/Polynomial.lean` 48–58, 100 ff.). Below degree four only a linear invariant could occur besides constants. Conjugation by $1,i,j,k$ in the unit quaternions averages each imaginary quaternion to zero. This kills every invariant linear functional also on the jet subspace. Hence the engineering multiplier $L^{4-\mathrm{grade}}$ of `Bid/Loan.lean` 55 is one on the nonconstant core. If $A_i=X_i+t_i$, then
\[
         A_i\le L_i^{-4}(2 C_i+2w) A_{i+1}
               \le 4 L_i^{-\alpha} A_{i+1}.                              \tag{51}
\]
In fact sum the axis bounds and the bounds of (50), remove the new scalar and divide by $L^4$. The series of densities can be pushed term by term. At fixed volume the absolute sum over unmarked label families is at most $\exp(\sum_j\|K_j\|_\infty)$, and one marked slot costs at most $\sum_j\|\omega_j\|_\infty$ times this. Both sums are finite. Regular entries have summable masked bounds. The vacuum factor outside the gas is bounded at fixed level. The summed outputs have (50) by the triangle inequality and concatenating the lists of regular terms. Equivalently one can use the summation lemma in `Sonata.lean`. Starting with the exact insertion $f_p$ times the vacuum, (49) now represents
\[
                       g_i=\mathbb E(f_p(U_n)\mid U_i)
\]
in the true reference chain. This follows from the Markov property and the identical push for the unmarked density. In particular $|g_i|\le1$ almost everywhere. No bound on the reciprocal of $G$ was used to get (51). $\square$


### 8.3 The full defect price at launch

**Lemma 7 (PROVED).** The test in Theorem 22 starts with $c_n=X_n=0$ and
\[
                         t_n\le e^{-\beta I+o(\beta)} .                   \tag{52}
\]

*Proof.* Translate the base of the face to zero. In every forced slot whose inventory contains zero and whose support contains the test links, take $\omega_j=f_p K_j$, with zero in other slots. All four vertices of a negative face are flags for late $n$, because the squared chord is $2(1-q_p)>2$. In every nonzero unmarked product the inventory covering zero is unique. Its support contains the $2B$ neighborhood of zero, hence the test. A product that vanishes stays zero in the derivative. Thus the derivative equals $f_pG$ termwise after summing the possible distinguished slots. Eligibility, support, invariance and measurability are preserved. This is the forced part of the identity in `Extra/WILSON_STARTUP/Cylinder.lean`, `mark_product`, with no regular part.

Here are the details of the weight bound. In `Extra/WILSON_STARTUP/Labels.lean` 59–85 and `Packets.lean` 20–21, 48–110, a nonzero raw label has inventory $D$, support the union of the $2B$-balls about $D$, and weight $e^{-\beta\,\mathrm{charge}(D)}$. The balls are connected by overlaps, with only one live address per $D$ (the fixed code for this pair). This remains true of the fused startup in `Bid/Kitchen.lean` 29–34 and `Ovens/Coffee.lean` 40–79. A right attachment contains $e^0-1=0$. Without right attachments the left supports are disjoint and connected by overlaps, forcing a singleton. The pellet enumeration is bijective.

Write $M$ for the order of the signed permutation group. There are two simultaneous lower bounds on the charge in a nonzero marked slot:
\[
 \mathrm{charge}(D)\ \ge\ |D|\tau^2/(16M),\qquad
 \mathrm{charge}(D)\ \ge\ I-o(1).                                        \tag{53}
\]
The first is `charge_price`. For the second, by `Ownership.lean` 38–69, 110–143 and `Channels.lean` 31–66 the charge counts dues of rooted faces with native vertex within $B$ of $D$, averaged over frames with weight $1/M$. All dues are nonnegative. In each frame each geometric face has one rooted copy, since signed permutations biject unoriented squares and the native point is one of its vertices. For chord $r>\tau$ the due is $r^2/2-c_{\rm lin}\tau r$ with $0<c_{\rm lin}\le1/4$, and for $r\le\tau$ the price missed is at most $\tau^2/2$. See also `Gauge/MatrixGroup.lean` 116–124. Consequently in **any fixed** cube $Q_m$ about zero, when $B$ is sufficiently large the charge dominates the total Wilson cost there minus $O_m(\tau)$, regardless of the exterior. Only $0\in D$ is needed.

The free-boundary minimum in $Q_m$ with the wrong face tends to $I$. To see the lower bound, a field of cost $\le100$ has an annulus among the powers of four from $\sqrt m$ to $m/8$ of cost $O(1/\log m)$. Cut outward by Lemma 5, retaining the face. The resulting finite trial costs at most the original plus $O(1/\log m)$. Higher costs are harmless and the reverse bound follows by restricting finite trials, with the margin adjustment of §6.8 if needed. Taking $n\to\infty$ before $m\to\infty$ proves the second bound of (53) uniformly, also when taking the suprema in (50).

Use fraction $H^{-1}$ of the first bound and $1-H^{-1}$ of the second. Since $\beta\ge b/2$, the first pays at least $H|D|/(32M)$ in the exponent. For $|D|=k$, the choices rooted at zero number at most $(C B)^{8k}$ by a doubled spanning-tree walk of steps $\le4B$. Covering by single-site centers throughout the support, adding paths if needed, costs $\nu\le C B^4 k$. Thus the weighted sum over $k$ after paying the cover cost is bounded by a convergent geometric series uniformly at late levels. The factor $\lambda_n^{-1/2}=\exp(H^{1/5}/2)$ has logarithm $o(\beta)$. This proves (52). $\square$

### 8.4 Dividing by a signed sum

**Lemma 8 (PROVED from the gas and filling inputs).** At a late level below the top in the reference torus, let (49) equal a real $g_i$ with $|g_i|\le1$, $A_i\le1$. There is a real $v_i$ bounded by one, reading links within $b^{46}$ of zero in level units, such that
\[
 \mathbb E|g_i-v_i|\le e^{-b^2},\qquad
 \mathbb E|g_i-c_i|\le C b^C A_i+e^{-b^2}.                              \tag{54}
\]
In the second estimate a coarse bound $e^{b^{30}}$ in place of $Cb^C$ would destroy (46).

*Proof, truncating the derivative.* Use $D_0=\lceil b^{40}\rceil$, $k_*=\lceil b^4\rceil$. Join the vertices of faces of chord $>H^{1/2}/\sqrt b$ by steps $\le D_0$, as in $U$ Appendix C. Let $\mathcal T$ be the event that all components have size $\le k_*$. By (W5) its complement has probability at most $e^{-b^3}$. Indeed a larger component contains a connected set of $k_*$ vertices. Choose the first anywhere, then a doubled tree walk and for each vertex a witnessing incident face. There are at most $\exp(C b+Ck_*\log b)$ choices. At least $k_*/4$ distinct faces have $E_p=b\min(r_p^2,\tau r_p)\ge H$ where here $r_p$ denotes chord. The cost is at least $c Q^{-9}Hk_*/4$ in minus log probability.

For a component $C$ in $\mathcal T$ use $a_C$ for the exact sum covering its flags using only short labels ($\operatorname{diam} S_j<D_0/10$), with disjoint supports. It is one for no flags. By $U$ Appendix D, Lemma D6 and Appendix C (W3),
$e^{-b^{30}}\le a_C\le 2$. These are actual sums, without a floor inserted in the denominator. Put $\xi=\omega/t_i$ if $t_i>0$ and zero otherwise. Replace $K$ by $K+z\xi$. Every family contains at most one changed slot, since all changed supports contain zero. In a short sum the unmarked absolute family sum is bounded by $e^{k_*\lambda_i}$, by summing labels at their inventory points. Its derivative is at most $e^{k_*\lambda_i}\sum_j\|\xi_j\|_\infty\le 2$. Thus for $|z|\le e^{-3b^{30}}$ each $a_C(z)$ has modulus at least $\frac12e^{-b^{30}}$.

On this disk and on $\mathcal T$,
\[
           G(K+z\xi)=\prod_C a_C(z)\ (1+E(z)),\qquad |E(z)|\le e^{-b^{35}} .
                                                                         \tag{55}
\]
For clarity, fix a nonempty family of long labels, as in $U$ D6(b). Mark all components whose flags are within $D_0/5$ of a long support. The untouched short sums factor exactly. On the others, bound the remaining short terms absolutely by $e^{k_*\lambda_i+|z|}$ per component, even if some flags have already been covered. Dividing by the corresponding short sums thus costs at most $e^{2b^{30}}$ each. A long support of cover number $\nu$ can touch at most $C(2B+1)\nu/D_0$ components. Indeed the doubled walk among covering centers has length at most $2(2B+1)\nu$, visits points within $D_0/5+B$ of their flags and these selected centers have separation $\ge D_0/2$. Absorb an additive one using $(2B+1)\nu\ge D_0/10$. The division cost is therefore absorbed by half the exponent $\kappa_*\nu$. The sum of the remaining long bounds is $\le C(Pd_i)^4\exp(-cD_0/(2B+1))$ by (50) and the vacuum bound. Exponentiating this sum and subtracting one proves (55). Absolute convergence justifies all groupings.

Taking logarithmic derivatives at zero, by the Cauchy estimate on $E$ the ratio in (49) differs from $t_i\sum_C a'_C(0)/a_C$ by at most $t_i e^{-b^{34}}$. A contributing component must have a flag within $D_0/10$ of zero. There is at most one. Such a component can be discovered up to the size cap, with its full $D_0/4$ reading neighborhood, in radius $b^{46}$, by following at most $k_*+1$ steps and checking incident faces. Define the expression to be zero for a failed search or an invalid denominator. Keep regular terms of diameter below $D_0/10$, with error at most $t_i e^{-cD_0/(2B+1)}$. This gives a local approximation to the entire (49) on $\mathcal T$. Take real part and project to $[-1,1]$. Projection only improves the error there and bounds it by two on the complement. This proves the first estimate.


*Proof, averaging the reciprocal.* Write $\rho(U)=Z^{-1}e^{-F(U)}G(U)$ for the true level density. We prove
\[
 \mathbb E\left[1_{\mathcal T}
       \sum_{C:\ \mathrm{dist}(0,C)\le D_0/5} a_C^{-1}\right]\le 1         \tag{56}
\]
at late levels. The right side in fact tends to zero. We must estimate a positive integral in which the local short sum has been **removed**. Bounding its reciprocal pointwise using D6(a) would give no useful result.

For a selected component $C$ of $k$ vertices, $1\le k\le k_*$, run the repair of $U$ Appendix C.2–C.3 with the erased set $O=C$. Here and below $U$ as the argument of a density denotes a field. We detail the change in scope of that repair. Let $P_*$ be the faces of chord $>H^{1/2}/\sqrt b$ incident to $C$. All their vertices belong to $C$, and $k/4\le |P_*|\le24k$. Choose a threshold $\ell$ among $2^j H^{5/8}/\sqrt b\le H^{7/8}/\sqrt b$, $j\ge0$. The filling (W4) supplies a field of chords $\le C_G\ell$ agreeing on links with two good ends. A point failing its good-point test has a face of chord $>c\ell$ within $L_\ell=\lceil10^4\ell^{-1/2}\rceil<b/100$. Call the point near if that witness belongs to $C$ through its vertices. Any other choice gives the same component. All other failing points are more than $D_0-2L_\ell$ from the near ones. Let $S$ consist of links with a near end. Change them to within chord $1/b$ of the filling, obtaining $V$. Every hit face and all faces within $2b$ of a near end now have chord $\le C_4\ell$. Indeed a hit face has only good or near vertices, and an unhit face nearby has a good vertex or would consist of other failing points. All old flags in $C$ are removed, since every vertex of a face of chord $>\tau$ there is near. All other flags remain unchanged.

Put $E_*=\sum_{p\in P_*}E_p$, $B_*(\ell)=\sum_{p\in P_*:r_p>c\ell}r_p$. By (W4), $|S|\le C B_*(\ell)/\ell$. Use the deterministic inequality (C3) of $U$ Lemma C2,
\[
 F(V)-F(U)\le -(2Q)^{-1}\sum_{\rm hit}E_p+C Q^3 b\ell B_*(\ell).
\]
Its proof uses of $O$ only the separation of near and other failing points, the repaired chord bound, and that faces of chord $>c\ell$ within $3b$ of a near point belong to $P_*$. These hold for the one selected component by the same distances above. In particular it does not require $k>k_*$. There are $\ge u^2/3$ dyadic choices. Their $b\ell B_*(\ell)$ sum is at most $C E_*$ by summing the geometric series separately at each face. Choose a minimizer with a fixed tie rule. Since $b\ell^2\ge H^{5/4}$, this gives
\[
 F(V)-F(U)+14|S|\log b
   \le -(2Q)^{-1}\sum_{p\in P_*,\,\rm hit} E_p+\epsilon E_*,
 \qquad \epsilon=C Q^3/u^2.
\]
The surviving flag groups, taken from the **original** other components, still have their identical short factors. All changed links are too far away to matter for them. Use (W2) for these groups in $V$, without making any assertion about the smaller-threshold components of $V$. Apply (55) at zero or (W2) in $U$. The normalizer cancels and
\[
                  \rho(U)/a_C(U)\le e^2 \rho(V)e^{F(V)-F(U)} .           \tag{57}
\]

Record $C,P_*,S$ and dyadic lower endpoints $v_p\in H\,2^{\mathbb N}$ with $v_p\le E_p<2v_p$. Average (57) over the allowed balls in the changed links. The Haar density costs at most $e^{4|S|\log b}$ in SU(2). Enlarge that integral to the whole changed-link space after using this cost. Hence no measurable choice of filling centers is required. For fixed record discard all constraints on $U$ except $E_p\ge v_p$ on unhit recorded faces, which read only unchanged links. Integrating out the old changed links gives the bound
\[
 \exp\left(2-10|S|\log b-\frac{1}{2Q}\sum_{\rm hit}v_p+
                   2\epsilon\sum_{P_*}v_p\right)
 \Pr_\rho(E_p\ge v_p\text{ on the unhit list}).
\]
Both sums over hit or unhit faces here are restricted to $P_*$. By (W5) the last probability is at most $\exp(-g_0\sum_{\rm unhit}v_p)$, $cQ^{-9}\le g_0\le1/(2Q)$. As $Q^{12}/u^2\to0$, $4\epsilon\le g_0$. The cost remaining is at least $c Q^{-9} H k$ in minus log apart from the constant and the link term.

Crucially the first vertex can be chosen within $D_0/5$ of zero. There is **no volume factor**. The first vertex, walk, incident face list and dyadic choices number at most $\exp(C k\log b)$. The sum over $S$ with its factor $b^{-10|S|}$ is at most $(1+b^{-10})^{C b^4 k}\le e^k$. Summing $k\ge1$ proves (56).

Now (50), (55), (56) and the primary bound give $\mathbb E(1_{\mathcal T}|g_i-c_i|)\le C b^C A_i$. Since $|g_i|\le1$ and $\Pr(\mathcal T)\ge1/2$, $|c_i|\le 1+2Cb^C A_i$. The exceptional contribution is at most $(2+2Cb^C)e^{-b^3}$. This proves (54). $\square$

This is where the method of Goldstein–Guevara §9, especially (9.7), mattered. The denominator used here is different. Instead of a second monopole I used the law with one component filled. Positivity is used for that law and the surviving short sums. Absolute values are not passed through an extensive signed partition function.


### 8.5 From the ordinary chain to every twist

**PROVED, end of Theorem 22.** Translate the test to the origin. Fix $0<\delta<s$ and let $j$ be the first level with $d_j\ge a^{1-s+\delta}$. Then $d_j=a^{1-s+\delta+o(1)}$ and for $i\ge j$ we have $b_i\asymp\log a$. The number of steps is $o(\log a)$ because $L_i\to\infty$. Equations (51) and (52) give $A_i\le1$ throughout and
\[
        A_j\le e^{-\beta I+o(\beta)} a^{-(s-\delta)\alpha+o(1)} .
\]
We will only use large $b_i$. In particular the stopping scale is smaller than a fixed physical length.

Let $h_n$ be any real function of the exterior links of norm at most one in the ordinary reference torus. At a step from $i$ take the set $\mathcal D$ of blocks containing the bases read by $h_i$, $w=\lceil b_i^{90}\rceil$, $Y=U_{i-1}[\mathcal D^{+w}]$ in the notation of (I2). Define $h_{i-1}=\mathbb E(h_i\mid Y)$. Its norm and mean are controlled exactly. The total inward loss to this list, in fine units, is at most
\[
     C\sum_{i=j+1}^n (1+b_i^{90})a/d_{i-1}
                  \le a^{s-\delta+o(1)}=o(a^s).
\]
This also leaves room for $2w$ blocks and the radius $b_i^{46}$ of Lemma 8 at every step. Thus (I2) applies with the **exterior** as its list $x$ and the local $v_i$ as a function of the distant list $z$. At $i=n$ take $v_n=f_p$. It gives
\[
 \left|\mathbb E(v_i h_i)-\mathbb E(v_i h_{i-1})\right|
      \le 6|\mathcal D|\exp(-w/b_i^{81}).
\]
Indeed the product law given $Y$ gives the second expectation. Replace $v_i$ by $g_i$ on both sides at total cost $\le 2e^{-b_i^2}$. By the chain property $\mathbb E(g_i h_{i-1})=\mathbb E(g_{i-1}h_{i-1})$. The list can be huge, yet $|\mathcal D|\le(Pa)^4$ and the sum of errors is smaller than every inverse power of $a$. At level $j$ subtract $c_j$ in the covariance and use (54). This bounds $|\operatorname{Cov}(f_p,h_n)|$ by $2 C b_j^C A_j$ plus an error smaller than every power. The supremum over $h_n$ is exactly the left side of (46) for the ordinary torus, by taking the sign of the conditional discrepancy. Since $\delta$ is arbitrarily small this gives the asserted exponent, in the sense of a limsup after division by $\log a$.

Write $R_0=\lfloor c a^s\rfloor$. By the Wilson spatial Markov property the conditional expectation used in this supremum is a fixed function $\psi(x)$ of the tangential surface links $x$ at $R_0$. Choose $t_*=\lfloor\tau_* a\rfloor$ with a fixed $\tau_*>0$ small enough that $Q_{R_0+t_*}$ embeds in the target, $\bar b+g\log(1/\tau_*)$ exceeds the threshold of $U$ Theorem S′ for $\epsilon=1$ and its square exceeds $\log P$. Take $\varrho=\max(2t_*,R_0+t_*)\le Pa/8$. That theorem bounds the density of the inner surface law for **each** pin on the outer surface relative to the unconditioned reference by
\[
 \exp\{b(t_*)^{D}(\varrho/t_*)^4\}\le C(c,P,\tau_*),
 \qquad b(t_*)=\bar b+g\log(a/t_*).
\]
The constant is independent of $a$.

In the target trivialize the closed sign field on this enlarged cube by link signs. Any two trivializations differ by a site gauge since the cube is contractible. Given the outer tangential links the law inside the cube is exactly the same Wilson kernel as on the reference torus at those transformed pins. Given the inner surface the conditional mean remains $\psi(x)$. Thus the expectation of the nonnegative function $|\psi(x)-m_f|$ under every such outer pin costs only the constant above times its mean under the reference. This proves (46), including the assertions concerning mixtures and arbitrary pins. In particular there is no factor inverse in the probability of a chosen period.

For the events of (47), (42) for the ordinary reference gives $m_f=e^{-\beta I+o(\beta)}$. Divide (46) with $s=1$ by this positive number **before** taking logarithms. Both probabilities are eventually below $1/2$ and their ratios to $m_f$ are within $a^{-\alpha+o(1)}$ of one. Apply the mean value bound for $\log x$ on $[1/2,3/2]$ also to the ratios of complements. This proves (47). Finally there are $6N^4=O(a^4)$ sites and orientations. Since $\beta\ge b_n/2$, $gI/2>1/48$ already from $I\ge1$ and $\pi^2<10$. This proves (48). $\square$

**Corollary 23 (PROVED under the same inputs).** Let $Z_t(z)$ use the extra factor $\exp(z\sum_p f_p)$ in the Wilson integral. Allow arbitrary inhomogeneous real tests as in Theorem 22 and any two sectors or fixed positive sums of sectors. Then
\[
             \left.\frac{d}{dz}\log\frac{Z_t(z)}{Z_{t'}(z)}
                   \right|_{z=0}=o(1).                                   \tag{58}
\]
The estimate is uniform over these tests. The same holds for the product $\prod_p(1+zf_p)$. Indeed both derivatives are sums of the mean differences in (48). For $f_p=D_p$, the second product at $z=-1$ would delete all errors. Equation (58) only concerns $z=0$. In particular it does **not** give a bound on the ratio at $z=-1$.

**A consequence for the actual outside law (PROVED).** Let $A$ be either event of (47), and $\pi$ any of the laws above. For the exterior at radius $c a^s$,
\[
 \|\pi(\mathcal E_p\in\cdot\mid A)-\pi(\mathcal E_p\in\cdot)\|_{\rm TV}
       \le a^{-s\alpha+o(1)}.                                            \tag{59}
\]
Here the notation means the distributions of the exterior data. Their density ratio is $\pi(A\mid\mathcal E_p)/\pi(A)$. Integrate its absolute difference from one using (46) and (47). The same division works with the extra conditions on neighbors in (47). This is a statement about normalized exterior laws for a discontinuous event whose probability vanishes. Even a test chosen after seeing all distant links is allowed.


### 8.6 Matching the inputs and removing the exponent loss

**PROVED from CITED construction statements.** The list in §8.1 can be requested on **one** family, with $\alpha=4$ in (46)–(48) and (59), retaining the $o(1)$ in the power. This is a selection in an existence theorem. I make no assertion that it is the default family of the published continuum theorem. The following is a hand deduction from the cited statements of $R$ and $U$, without a Lean run. It resolves the matching condition at that level.

1. Let $Y$ be `_releases/OpenAI-YM-20261104/lean/YangMills/WilsonProof/NativeSupport/PhysicalMatching/`. Use $Y$ `H7JointVisionWeakBookElection.lean` 52–59, `atCosts`, exactly the selection in $U$ (R1). Take the auxiliary axis, positive parameter and order data as in that construction. It returns a `Run` $R_*$, a `Campaign` $T$ for it, and the pillars, with the original `PaidP` and the extra prediction on $R_*.\mathrm{kit}$. Use $Y$ `H7JointWeakBookPrices.lean` 19–37 and `H7OriginalWeakBookBudget.lean` 24–33. As post-cost take $\exp(j+L(j)+\text{sum of needed nonnegative stage constants})$ as in $U$ (R1), including the support exponent. As pre-cost take $|\mathrm{columns}(j)|$ of the profile. This is unchanged under raising the floor, since `PhysicalNext/UNMASKED_THROUGH_LAUNCH/Merchant.lean` 36 changes only `floorL`. The post-cost can depend on the resulting rolls. These choices are simultaneous. The bounds on the entry threshold and `Price/Intent.lean` 148–155 give the slow calendar as in $U$. In fact the support exponent is 100 by `Integration/WilsonOriginalAllOrderCourse.lean` 86. Use the unmarked inputs of $U$ (R1)–(R5), including (R4′), and its deductions on this run.
2. By `FullVolume/Cross.lean` 30–53 the history of this family is `Issue.trail R_*.T`. It is selected, and $R_*.b$ and $R_*.\mathrm{tuning.receipts}$ are the `Bandage` and `Nest` for precisely this factor and bolt (see `FullVolume/Rods.lean` 53–59 and `Org/Input.lean` 47–52). This supplies the arguments in `chorus` up to its call of `clocksHere` in §8.2. The latter quantifies over the allowed predicate after the heading is chosen. No need to prove that the smaller set of wings used later in `chorus` contains our slots. The budget is the field `clock` in `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Stage/Iris.lean` 21–37. The primary bound in (49) uses `Source/Local.lean` 85–109, a fixed polynomial in entries and their conjugates on a finite stencil, and `Labels/Reference.lean` 58–65, 128.
3. Crucially $T$ has `gains` and `goes`, not just the abstract bare evaluation (see `FullVolume/Stage/Crests.lean` 20–35). Apply `Integration/ActualRunStartupCarrier.lean` 65–89, `top` and `top_activities_eq` with the level's own budget. The **whole** representative starts at `Tent.launch`, with activities the `finish` of the literal Wilson dictionary and payload. See `FullVolume/Gain/Motion.lean` 49–58, 82 and `FullVolume/Rise/Lemon.lean` 19–33. In the latter, use $T.\mathrm{gains.Clever}$ and $T.\mathrm{gains.Lead}$ in `plenty` and `Planned/RECIPE_STARTUP_PORT/Layout.lean` 27–28, 50 ff., `card`, to obtain the startup ingredients at the top coefficient in its band. Now `Progress/DIRECTED_RECIPE/Batch.lean` 41–58, `Ingredients.address`, applied to the original pellet enumeration, gives the required reindexing. Precisely, `Padding.lean` 131–155 there preserves supports, inventories and values and fills the complement with zeros. It preserves eligibility **in the forward direction**, which suffices since only a nonzero original $K_j$ is marked. Neither a surjection on the reserved slots nor equality of all extra tests is needed.
4. For the improvement, put $h=J(i+1)$. In `Extra/SOURCE_HISTORIES/Reserve.lean` 65–73, `fits` bounds $C_i$ by $W.K(h)$ using `Buys.funds`. The field `room` at $i+1$ bounds $64(W.K(h+1))^2$ by the columns of that stage. The pre-cost, `Price/Intent.lean` 39–42 and `Fits.sameFactor` give $L_i\ge (2+|\mathrm{columns}(h)|)^{h^2}$. Therefore $C_i\le L_i^{1/(2h^2)}$. The product of $4 C_i$ from the stopping level to the top is $a^{o(1)}$ since the smallest $h$ tends to infinity and the sum of $\log L_i$ is at most $\log a$. Apply (51) before its last inequality. This proves the improvement. $\square$

There are two useful distinctions here. A law with only an abstract Wilson top and a black-box continuum existence result would not justify the calculation. Conversely, at this stage the slow prices are compatible with the marked estimates without any estimates on the twisted flow. The nontrivial analytic inputs I cite include the unmarked shell and one-step work of the local record. They have not been independently certified here.


### 8.7 A whole winding wire and all its distant data

**Theorem 24 (PROVED from the cited inputs in §8.6).** There is a nontrivial range where the **entire error list** is a gas of independent points up to vanishing total variation. Fix the physical side in the range of Theorem 22. Choose any deterministic set $S$ of at most $C a^{201/200}$ distinct faces with arbitrary orientations (each geometric face counted once), including a whole winding wire or several. Put $r=\lfloor a^{1/12}\rfloor$. Let $Y$ be **all** link data exterior to the union of the $Q_r$ about these faces. One may include the sector label in $Y$. Write $p_*=\Pr_{\rm ref}(D_p=1)$ for the common reference probability. For every closed twist and every positive mixture,
\[
 \left\|{\cal L}\big((D_p)_{p\in S},Y\big)
    -\mathrm{Bern}(p_*)^{\otimes S}\otimes{\cal L}(Y)\right\|_{\rm TV}
                   \ \le\ a^{-1/400+o(1)} .                             \tag{60}
\]
The exterior factor retains its **own** law. The Bernoulli parameter is the same across sectors. The conclusion applies with the true probability, without calculating its prefactor. Replacing $p_*$ by $e^{-\beta I}$ in the product would not follow from our bounds.

*Proof.* On this family $\beta/\log a\to g$. This is `RG/History.lean` 214–231, `Selected.running`, or sum the drift errors $\le J(i+1)^{-2}\log L_i$ from `Fits.driftSmall` there, line 105. Split at any fixed large stage and divide by $\log a$. Incidentally `Fits.logCost` 106–109 already bounds the column growth needed in §8.6(4), so that extra pre-cost is optional. Write
\[
 \gamma=gI,\qquad J_2=2+15(1-\cos(\pi/10)),\qquad \gamma_2=gJ_2 .
\]
By (42), $p_*=a^{-\gamma+o(1)}$. Uniformly in the target sector, for two distinct faces based within $r+2$,
\[
 \Pr(D_pD_q=1)\ \le\
 \begin{cases}
 a^{-\gamma_2+o(1)} & \mathrm{dist}(p,q)\le 6R,\\
 a^{-2\gamma+o(1)} & \mathrm{dist}(p,q)>6R,
 \end{cases}                                                             \tag{61}
\]
where distances here are of base points and $R=\lfloor\beta^{1/32}\rfloor$. Indeed compare the encompassing cube to the ordinary reference with S′ exactly as in §8.5, at constant cost. For the second case use (42). In the first case take $M=\lfloor\beta^{1/8}\rfloor$ and the ordinary field in $Q_M$ about $p$. Both faces and their incident cubes are strictly inside $Q_{\lfloor\sqrt M\rfloor}$ at late levels. They force cost at least $J_2$ there. Indeed among the four disjoint five-face lists for $p$, at least three omit $q$. Keep those three and the unit costs of $p,q$.

To keep the full exponent, first discard the case of cost above 100 in $Q_M$. Some group in the three-direction partition used in §6.8 then has cost above $100/3$. Apply (6) to that group alone. Using $\log A\ge\beta-C\log\beta$ gives probability $\le 3\exp(-100\beta/3+CM^4\log\beta)$. At cost at most 100 use Lemma 6, part 2, at scale $M$. Its first cut retains both faces and the three lists, so the lower bound through that surface is already $J_2$. The second cut allows a decrease of at least $J_2-2M^{-\nu}$ with boundary fixed. Condition at each possible radius as in the proof of (42), with a $\beta^{-2}$ link neighborhood of a minimum for the denominator. This costs at most $M\exp(-\beta J_2+2\beta M^{-\nu}+CM^4\log\beta)$. Both errors in the exponent are $o(\beta)$. This proves (61).

Order the sites of $S$ arbitrarily. At site $p$ let $F$ record $Y$ and all preceding bits with base distance $>r+2$, and $B'$ the remaining preceding bits. Write $H$ for the event that $B'$ has a one. The total variation cost of replacing the conditional law of the next bit by $\mathrm{Bern}(p_*)$, averaged over the actual past, is
\[
 \mathbb E|\mathbb E(D_p-p_*\mid F,B')|
 \le \mathbb E|\mathbb E(D_p-p_*\mid F)|
             +2\Pr(D_p=1,H)+2p_*\Pr(H).                                \tag{62}
\]
Indeed, for any test $h(F,B')$ of absolute value at most one, subtract $h(F,0)$ in its pairing with $D_p-p_*$. The difference is supported on $H$ with norm at most two. Take the supremum. The first term costs at most $a^{-\gamma-1/3+o(1)}$ by (46) with $s=1/12$ (shrink the radius by a fixed factor for the allowed $c$). For the second term use the union bound and (61), with $O(R^4)$ very close and $O(r^4)$ other sites. The last term costs $a^{1/3-2\gamma+o(1)}$ by (46). Replace bits from **last to first**, keeping the preceding bits under their actual law while later ones are already independent. The triangle inequality thus gives a total error at most
\[
 C a^{201/200+o(1)}
     \big(a^{-\gamma-1/3}+a^{-\gamma_2}+a^{1/3-2\gamma}\big).
\]
For exact margins, $\cos^2(\pi/10)=(5+\sqrt5)/8<29/32<400/441$ and $\pi<22/7$ (the difference is the integral of $x^4(1-x)^4/(1+x^2)$ on $[0,1]$, by division). Hence $g>49/132$, $\gamma>287/396$, $\gamma_2>133/132$. The worst of the three exponents is below $-1/400$. This proves (60). $\square$

**Consequence (PROVED).** In a tube of bounded cross section along a winding line there are order $a$ potential sites, and $a p_*\to\infty$ since $I\le1+\pi^2/8$ and $g\le3/8$. Nevertheless the error list on the tube becomes independent of the distant field in total variation. The same holds for tubes of radius $O(a^{1/600})$ in lattice units along lines of length $O(a)$ by counting faces, with a fixed extra collar if needed. Taking the coboundary of the list gives all dual current bits whose incident faces are included, because $dt=0$. Any bounded statistic computed on these currents, including nonlinear selection or parity, thus has a common distribution up to $o(1)$ in all sectors. Any covariance of a bounded such statistic with a bounded distant test tends to zero by (60). In this statement tests have norm at most one and use the same rule across sectors. Raw uncorrected fundamental signs can still carry a prescribed shift. A sector-dependent test or the exterior by itself can of course distinguish sectors.

This rules out recovering a nonvanishing difference of closed-sector expectations by **any bounded readout of the microscopic currents on such a prescribed wire**, even when the number of errors along the wire diverges. It leaves the angular data, a full spanning surface, optimization over many possible wires in the field and the weights of exponentially unlikely events open. In particular (60) gives no relative estimate of the probability of an empty tube.


## 9. Independent Poisson counts across the four-dimensional box

**Theorem 25 (PROVED from the same cited inputs as §8.6).** Take the sequence of §8.6 and the twists and mixtures of Theorem 22. Choose **any** disjoint nonempty sets $S_1,\ldots,S_m$ of geometric faces, $m\le C a^{1/6}$. They can partition the whole lattice. Put $S=\bigcup_i S_i$,
\[
 W_i=\sum_{p\in S_i}D_p,\qquad \Lambda_i=|S_i|p_* .
\]
Let $Y$ be arbitrary data from links at distance at least $a^{1/2}$ from $S$, possibly including the sector. With no geometric or lower size requirement on the individual sets,
\[
 \left\|{\cal L}(W_1,\ldots,W_m,Y)-
       \bigotimes_{i=1}^m {\rm Pois}(\Lambda_i)\otimes{\cal L}(Y)
       \right\|_{\rm TV}\le a^{-1/200+o(1)} .                            \tag{63}
\]
In particular one may count all wrong signs at a spatial resolution tending to zero in physical units, in every orientation separately, with independent Poisson laws in total variation. There are order $a^{4-\gamma+o(1)}$ expected errors in the full box. This is a statement about their **fluctuations and joint law**. Theorem 24 instead retains every individual site in a thinner set.

The point of this result is to separate two mechanisms. One can get many independent counts over a diverging range in this model. They come from fluctuations with a local Wilson action cost. They are errors on **faces**, and a face creates a small boundary, with zero net charge. Independent Poisson counts of these sources do not give the nonderivative periodic potential of Goldstein–Guevara.

### 9.1 A second rare event pays even in a weighted expectation

**Lemma 9 (PROVED).** Fix any $A>0$. If $0\le F\le1$ reads no interior link of $Q_M$ about $q$, $M=\lfloor\beta^{1/8}\rfloor$, and can also read the sector, then
\[
           \mathbb E(F D_q)\le a^{-\gamma+o(1)}\mathbb E F+a^{-A}.        \tag{64}
\]
Here and below the constants for fixed physical sizes can depend on $A$.

*Proof.* Take a large fixed cost threshold $K$ with $gK/3>A+1$. The large-cost event in that cube has probability $\le a^{-A}$ by comparing to the ordinary reference with S′, partitioning into three directional groups and applying (6) to the expensive group, as in (61). For costs $\le K$ apply Lemma 6 with $K$ enlarged, reducing $\nu>0$ if needed. At some inner radius the gain is at least $I-2M^{-\nu}$. In the estimate conditional at **each** fixed radius $F$ is still measurable on the exterior. Multiply the conditional bound by $F$ and integrate before summing over the radii. The cost factor is at most $M\exp(-\beta I+C\beta M^{-\nu}+CM^4\log\beta)=a^{-\gamma+o(1)}$. This proves (64), also when $F$ is selected separately in each sector. $\square$

**Lemma 10 (PROVED).** For each $p$, order the other faces in $S$ by nonincreasing base distance $d(p,q)$, breaking ties deterministically. For $q$ with $d(p,q)<a^{1/2}/2$, let $H_{pq}$ be any test of absolute value at most one of $Y$, $D_q$, and the bits preceding $q$ in this order. There are nonnegative bounds $b_{pq}$, independent of the tests, with
\[
 |\mathbb E[(D_p-p_*)D_q H_{pq}]|\le b_{pq},\qquad
 \max\left(\sup_p\sum_q b_{pq},\ \sup_q\sum_p b_{pq}\right)
 \le a^{-\gamma_2+o(1)}+a^{-2\gamma+1/6+o(1)} .                         \tag{65}
\]
The sums omit $p=q$ and pairs beyond the specified range.

*Proof.* Within $6R$ use (61) plus $p_*\mathbb E D_q$. There are $a^{o(1)}$ such neighbors. From $6R$ up to $a^{1/24}$ use the second line of (61) plus the same product, hence a row or column sum $\le a^{-2\gamma+1/6+o(1)}$. In the remaining range use finitely many bins $a^s\le d(p,q)<a^{s+1/24}$, $s=1/24,2/24,\ldots,11/24$. Condition at radius $\lfloor c a^s\rfloor$ about $p$ as in (46), including the sector. Everything multiplying $D_p-p_*$ is exterior. The conditional discrepancy in absolute value is a function $F$ of just that surface and the sector by the spatial Markov property. It is bounded by one, has mean $\le a^{-\gamma-4s+o(1)}$ by (46), and reads no interior link of $Q_M$ about $q$. Therefore
\[
             |\mathbb E[(D_p-p_*)D_q H_{pq}]|
                \le\mathbb E(FD_q)
                \le a^{-2\gamma-4s+o(1)}+a^{-20}
\]
by (64). In each bin either endpoint has $O(a^{4s+1/6})$ possible partners. This proves both sums with the same bounds. The second factor $a^{-\gamma+o(1)}$ here is essential. Estimating by $\mathbb E F$ alone loses it. $\square$


### 9.2 Summing the effects of all the other faces

*Proof of Theorem 25.* We give the probability argument to keep track of the dependence on the number and sizes of the sets. Let $Z_i$ be independent Poisson variables of means $\Lambda_i$. For any measurable $0\le h(w,y)\le1$ define, at fixed $y$, $P_t h(w,y)$ by keeping each of the $w_i$ points independently with probability $e^{-t}$ and adding independent Poisson counts of means $(1-e^{-t})\Lambda_i$. Put
\[
 u(w,y)=-\int_0^\infty\left(P_t h(w,y)-\mathbb E h(Z,y)\right)dt,\qquad
 v_i(w,y)=u(w+e_i,y)-u(w,y).
\]
A coupling to the stationary law bounds the integrand by $e^{-t}\sum_i(w_i+\Lambda_i)$, so the integral exists. Binomial thinning and addition of Poisson variables give the semigroup property directly from the generating functions. In time $dt$ a birth in coordinate $i$ has probability $\Lambda_i\,dt+O(dt^2)$, a death $w_i\,dt+O(dt^2)$, with multiple changes $O(dt^2)$ at fixed $w,\Lambda$. Differentiate by the semigroup property and integrate in $t$ to get
\[
 h(w,y)-\mathbb E h(Z,y)
    =\sum_i \big(\Lambda_i v_i(w,y)-w_i v_i(w-e_i,y)\big).              \tag{66}
\]
A zero count omits the death term. This differentiation can also be done termwise on compact time intervals in the binomial and exponential series, whose differentiated absolute sums there are finite.

Write $\Delta_j$ for a forward difference. The following estimates do not involve the number of coordinates:
\[
 \|v_i\|_\infty\le C/\sqrt{\Lambda_i},\qquad
 \|\Delta_jv_i\|_\infty
       \le C(1+\log a)/\sqrt{\Lambda_i\Lambda_j}.                          \tag{67}
\]
In the first difference the extra initial point must survive, giving $e^{-t}$. For two differences both must survive, giving $e^{-2t}$. The $\ell^1$ norm of a one-unit translate of a Poisson law of mean $z$ minus the law is $\mathbb E|X/z-1|\le1/\sqrt z$ by the variance identity, and at most two. Convolution with a probability preserves the bound. Two such differences cost the product, splitting the Poisson variable into two equal independent means when $i=j$. Hence the first bound follows by integrating $e^{-t}/\sqrt{1-e^{-t}}$. For the second integrate
\[
 C e^{-2t}\min\{1,((1-e^{-t})\sqrt{\Lambda_i\Lambda_j})^{-1}\}.
\]
Split the integral at $1-e^{-t}=\min(1,1/\sqrt{\Lambda_i\Lambda_j})$ and use $\Lambda_i\le 6N^4$. This proves (67).

For $p\in S_i$ write $W^{(p)}=W-D_pe_i$. Taking expectations in (66), the contribution of $p$ is
\[
 p_*\mathbb E[v_i(W,Y)-v_i(W^{(p)},Y)]
     -\mathbb E[(D_p-p_*)v_i(W^{(p)},Y)] .
\]
The absolute first terms sum to at most $C(1+\log a) m p_*$ by (67), $\mathbb E D_p\le2p_*$ and $|S_i|p_*=\Lambda_i$.

In the second term start with counts of only the other faces at distance $\ge a^{1/2}/2$. At this starting vector the test uses only the exterior in (46) for $s=1/2$. Thus the total starting error is bounded by
\[
   C a^{-\gamma-2+o(1)}\sum_i |S_i|/\sqrt{\Lambda_i}
       \le a^{-\gamma/2+1/12+o(1)}
\]
by Cauchy–Schwarz and $|S|\le6N^4$. Add the remaining faces in the order of Lemma 10. The increment at $q\in S_j$ is $D_q\Delta_jv_i$ at the vector so far. Its expectation paired with $D_p-p_*$ is bounded by $C(1+\log a)b_{pq}/\sqrt{\Lambda_i\Lambda_j}$. Use
\[
       2/\sqrt{\Lambda_i\Lambda_j}\le 1/\Lambda_i+1/\Lambda_j
\]
and **both** sums in (65). The total is at most
\[
 C(1+\log a)\frac{m}{p_*}
       \left(a^{-\gamma_2+o(1)}+a^{-2\gamma+1/6+o(1)}\right).
\]
Here $\gamma_2-\gamma=g(J_2-I)>(49/132)(19/7-9/4)=91/528$, so $\gamma_2-\gamma-1/6>1/176>1/200$. Also $\gamma>287/396$. All three errors are at most $a^{-1/200+o(1)}$. The estimate is uniform in $h$, proving (63). $\square$

**Two checks (PROVED).** For two different sectors the law of the count vector **alone** has total variation difference $o(1)$ by comparison to the very same product. Applying any common random decision rule to that vector cannot increase total variation, by integrating its conditional acceptance probability. Conversely the all-zero cell event under that product has probability $\exp(-6N^4p_*)$ for a partition of all faces. An error of size $a^{-1/200}$ can exceed that probability by an arbitrarily large factor. Thus (63) is fully consistent with (45) and leaves open the order-one part of the difference of the two deletion free energies.


### 9.3 Counting physical components of the microscopic current

**Corollary 26 (PROVED from the same inputs).** Replace $D_p$ everywhere in Theorem 25 by $B_p$, the indicator that the four edges bounding the dual square $p^*$ are an entire isolated component of the dual current $db$. Use $p_\circ=\Pr_{\rm ref}(B_p=1)$ in place of $p_*$. The theorem and rate hold. This test is gauge invariant and reads no imposed signs. One can also make this replacement in (60).

*Proof.* In a fixed neighborhood, $db=d(b+t)$ and $B_p$ is a Boolean function of the $D_q$ there, since only the cubes dual to edges touching the four vertices need to be read. It vanishes unless at least one of the four incident cubes has a wrong face. Partition by the **first** such face in a fixed ordering of the local list. Each summand is an admissible test in (46) at a bounded displacement of the origin. Shrink the exterior radius by a fixed factor for these finitely many applications. This proves the comparison with the common reference parameter. A single isolated wrong sign as in (42) suffices for $B_p=1$, so $p_\circ=a^{-\gamma+o(1)}$ by (42) and a union bound. More precisely if $D_p=1$ and $B_p=0$, some other nearby face is wrong. If $D_p=0$ and $B_p=1$, **each** of the other five-face lists in its four incident cubes contains an error, forcing at least four distinct errors. Hence $|p_\circ-p_*|\le a^{-\gamma_2+o(1)}$. We do not substitute one parameter for the other in (63).

For distinct $p,q$ both indicators can be one only if at least two distinct faces are wrong in the two fixed neighborhoods. Otherwise a single wrong face would have to be central to both by the preceding four-list argument. Use (61) on the finite list of pairs. Increase the very close range to $7R$ and use (42) for the separated pairs. The bound in (64) follows by the same finite union, taking the conditioning surface at least $2M$ away. The discrepancy in (65) is still a surface function by the Markov property, now centered at $p$ with room for its whole neighborhood. All comparisons for earlier bits in the ordering have a spare constant fraction of their radius, so the bounded enlargement does not affect them. In (62) one may include a fixed additional collar among the nearby sites. This establishes every bound used for (60) and (63). $\square$

### 9.4 What survives as a continuum field

**Theorem 27 (PROVED from the same inputs).** For either list $X_p=D_p$ or $X_p=B_p$, write $p_0=p_*$ or $p_\circ$ respectively. Uniformly in the Wilson sectors and their mixtures,
\[
 \left\|p_0^{-1}\operatorname{Cov}(X)-{\bf1}\right\|_{\ell^2\to\ell^2}=o(1),\qquad
 \left\|p_0^{-1/2}(\mathbb EX-p_0{\bf 1}_{\rm vec})\right\|_2=o(1).       \tag{68}
\]
Here the first identity matrix acts on all $6N^4$ faces. For $N/a\to L>0$, put $h=L/N$ and let $\phi$ be a continuous real two-form on the flat torus of side $L$. Identify dual faces with one positive coordinate orientation each. Define
\[
 \mathcal W_a(\phi)=\frac{h^2}{\sqrt{p_0}}\sum_{p}
          (X_p-p_0)\,\phi_{\mathrm{type}(p^*)}(x_{p^*}),
\]
where $x_{p^*}$ is the center in physical coordinates. These variables converge in finite-dimensional law and second moments to six-component real white noise with covariance $\int\sum_{\mu<\nu}\phi_{\mu\nu}\psi_{\mu\nu}$. The same statement holds for $B_p$, where this is a field of elementary component positions extracted from the actual mod-two current. No independence between the two constructions is claimed.

*Proof.* For distinct pairs nearer than $a^{1/2}/2$, (65) with test one controls $\mathbb E[(X_p-p_0)X_q]$. For greater distances, run its proof with the same bins up to the macroscopic scale. To be explicit, start at $s=11/24$ if needed, use $s=k/24$ through $23/24$, and use $s=1$ for distances $\ge a$, with the radius constant reduced if necessary. There is no $Y$ test in this application. The same row bound holds. Centering at the true means instead costs at most $a^{4}a^{-\gamma-4+o(1)}a^{-\gamma+o(1)}$ in each row by (46). The resulting off-diagonal absolute row sum is $o(p_0)$ since $\gamma_2>\gamma>1/6$. The diagonal entries are $p_0(1+o(1))$ by (46) and the bit identity. Symmetry and $2|x_px_q|\le x_p^2+x_q^2$ prove the operator bound. The mean vector bound follows at once from (46) and the square root of the number of faces.

For step functions on a fixed rectangular grid and each orientation, (63) applies to the whole finite list of cells. The comparison product has independent Poisson entries. For any fixed linear combination with cell values $c_i$, its centered log characteristic function at argument one equals
\[
 \sum_i |S_i|p_0\big(e^{\,{\rm i} h^2 c_i/\sqrt{p_0}}
                    -1-{\rm i} h^2 c_i/\sqrt{p_0}\big).
\]
Its quadratic term tends to $-\tfrac12\int|\phi|^2$. The absolute remainder is $O_\phi(h^2/\sqrt{p_0})=o(1)$ by $\gamma<1$. Total variation controls the characteristic functions. Approximate continuous coefficients uniformly by step functions. Equation (68) controls the squared error by $C_L$ times the squared uniform approximation error, uniformly for large $a$. This proves the joint Gaussian limit by arbitrary linear combinations, and (68) gives convergence of second moments directly by Riemann sums. $\square$

**A derivative instead of a mass term (PROVED for the specified readout).** Give each isolated elementary loop the orientation of the boundary of its positive dual coordinate face. This is a deterministic lift for testing the mod-two data. It is not a canonical magnetic charge of SU(2). For a smooth real one-form $A$ consider
\[
     J_a(A)=p_\circ^{-1/2}\sum_p (B_p-p_\circ)\oint_{\partial p^*} A .
\]
By Stokes the coefficient divided by $h^2$ is the face average of $dA$, uniformly within $O_A(h)$ of its central value. Thus (68) and Theorem 27 give the limiting characteristic functional
\[
           \lim \mathbb E e^{\,{\rm i}J_a(A)}
                      =\exp\!\left(-\tfrac12\int|dA|^2\right).            \tag{69}
\]
The centering term itself sums to zero on a periodic torus by cancellation of translated edges. Every closed $A$, including every constant holonomy, is annihilated **already at finite cutoff**. Arbitrary deterministic bounded orientation signs on the elementary squares also preserve that annihilation. Equation (69) concerns a particular normalized linear coupling and does not identify the full Wilson effective action.

This locates a failure of the direct §10 transplant in a gas with actual independent count asymptotics on a fixed physical volume. At the stage where the paper uses the charged activity to lift the constant mode, each of these elementary closed currents has identically zero pairing. Their quadratic limit has the momentum factor $|k|^2$ on transverse tests. It changes the stiffness. No estimate on the number of these loops can turn this characteristic functional into a mass term for a one-form. Other composite degrees of freedom, a singular change of the coupling to the test, and the summation of local boundaries into an angular measure remain outside the statement.


### 9.5 Passing to the entire microscopic current

**Theorem 28 (PROVED from the same inputs).** Equation (69) holds with $p_\circ^{-1/2}\sum_e j_e\int_e A$ in the exponent in place of $J_a(A)$, where $j$ is an oriented integral cycle lifting **the full current** $db$. Give elementary components the orientation above. On each other bounded component use any translation-equivariant rule depending only on its shape to give an Euler orientation (one traversal per present edge). On exceptionally large components take any Euler orientation. More precisely the rule must be of this form up to a sufficiently large fixed size, independent of cutoff. The joint convergence and convergence of second moments hold as well. The result is unchanged for a fixed reversal convention on any of the six elementary types.

*Proof, tail.* For any **fixed** integer $k$, the probability of a component of at least $k$ edges is at most
\[
                         C_k a^{4-gk/8+o(1)}.                             \tag{70}
\]
In fact take a connected subset of $k$ edges. It lies in a fixed box. Each edge witnesses a wrong signed face among six, and one face can witness at most four edges. Choose witnesses in $\le6^k$ ways. At least $k/8$ distinct witnesses share a direction, by counting both directions of every face. Compare to the ordinary reference by S′ for the box. Use (6) there on this directional subset, each factor on the event at most one, $\log A(\beta)\ge\beta-O(\log\beta)$. This costs $a^{-gk/8+o(1)}$ for the specified set. The number of connected choices is at most $C_k a^4$ by a doubled walk, or by counting all subsets of its fixed containing box. This proves (70) for **every** twist and mixture, extending the component cap beyond the classes in §6.6 on the selected sequence. For example take $k=600$, so the probability is $O(a^{-20})$ for late cutoffs. With any single traversal of each edge the modulus of the whole normalized line integral is at most $C_A a^3/\sqrt{p_\circ}$. Even its squared bound times the exceptional probability tends to zero.

*Proof, local filling.* The mod-two graph has even degree by $d^2=0$. On every component of size below $k$ lift the vertices to the ordinary lattice in a cube of diameter $\le 2k$ around a vertex. This is consistent since no walk around a simple cycle of this length can wind. Pick the lexicographically first vertex of the resulting set as origin. Changing the starting lift adds a common period translation and gives the same choice on the torus. One example of the orientation rule is the lexicographically first Euler circuit from that origin in a fixed ordering of the eight directions, with the prescribed convention for squares. An Euler circuit exists by following unused edges until returning and splicing in further closed circuits at visited vertices while any remain.

Fill a nonelementary circuit locally by an integral two-chain. Commute steps of different axes by adjacent swaps until the axes are sorted. Each swap adds the signed boundary of one square. Within each axis the forward and backward steps cancel by successive adjacent backtracks, because the lifted displacement is zero. This fills the circuit with at most $k^2$ signed squares in a cube of radius $O(k)$. Fix the order of swaps deterministically. For a chosen orientation independent of starting vertex choose a deterministic representative circuit in that orientation by the same ordering. Sum the fillings of all nonelementary components below $k$, omitting larger ones. Write $R_p$ for the signed coefficient of $p^*$. Then $|R_p|\le C_k$ and $R_p$ is a function of the error bits within a fixed radius $C'_k$. To determine it one only has to search from edges close enough to contribute and stop each exploration at $k$ edges. This defines the same local function even on the exceptional event. It is translation equivariant.

Nonzero $R_p$ requires **two** distinct wrong faces nearby. With just one error in a box containing the whole candidate component and adjacent cubes, that component would be the boundary of its dual square. Thus $\mathbb E|R_p|\le a^{-\gamma_2+o(1)}$ by (61), and the same bound holds in the reference. For a signed test $R_p/C_k$, split according to the first error in its list as in Corollary 26. Equations (46) and (64) apply with a fixed radius enlargement, the latter to $|R_p|/C_k$. For pairs at base distance $\le 7R$ bound the covariance by $C_k\mathbb E|R_p|$ up to a constant. From $7R$ to $a^{1/24}$ use the two separated wrong faces, one in each neighborhood, and (42) with S′. For the other bins repeat the surface argument of (65) through $s=1$, using the signed conditional discrepancy in absolute value and the local union bound in (64). Centering at the true means costs at most $a^{-2\gamma+o(1)}$ per row as in (68). Hence the absolute row sums of $\operatorname{Cov}(R)$ are bounded by
\[
             a^{-\gamma_2+o(1)}+a^{-2\gamma+1/6+o(1)}=o(p_\circ).
\]

Within a sector the distribution of $db$ is translation invariant. Translating the twist on the torus preserves its periods, so the translate differs by an exact cochain, absorbed by changing link signs. This does not change $db$. Consequently $\mathbb E R_p$ is constant in position for each type, also in mixtures, and its pairing with the discrete curl of the edge integrals vanishes by telescoping. The squared norm of the array $(\oint_{\partial p^*} A)_p$ is bounded by $C_A h^4 N^4=O(1)$ by Stokes. The row estimate proves
\[
                 p_\circ^{-1/2}\sum_p R_p\oint_{\partial p^*} A
                       \longrightarrow 0\quad\text{in }L^2.
\]
Adding elementary components and using the exceptional-event estimate for the omitted edges proves the theorem. Reversing one elementary type multiplies the corresponding component of white noise by $-1$, preserving its law. $\square$

**Scope of this obstruction.** No limiting model for the angular links was used. For the unnormalized current a fixed smooth test even has variance tending to zero. For closed one-forms the characteristic function is within twice (70) of one, uniformly in the real multiplier of the current, because all the nonexceptional components bound. These statements concern this mod-two prescription and its specified lifts. They do not control the order of a macroscopic volume limit taken before cutoff removal, a separately imposed half-flux two-form, or singular line tests on the rough quantum field itself.


### 9.6 A uniform quadratic bound at every lattice wavelength

**Corollary 29 (PROVED from the same inputs).** There are numbers $\epsilon_a\to0$ independent of the sector, with the following property. For any real dual lattice one-cochain $A$, allowing dependence on the cutoff but not on the random field, put $V(A)=\langle j,A\rangle$ with each positive link counted once. Then
\[
 \left|p_\circ^{-1/2}\sqrt{\operatorname{Var} V(A)}
                        -\|dA\|_2\right|
        \le \epsilon_a\|dA\|_2+C a^{-7}\|A\|_2 .                          \tag{71}
\]
The norms are unweighted counting norms. One can replace the $a^{-7}$ by any fixed inverse power if the orientation rule is local by shape on all bounded components, by raising the fixed size cap.

*Proof.* For the components below the cap, $V(A)=\sum_p(B_p+R_p)(dA)_{p^*}$, with the corresponding reversal signs on $B_p$ if chosen. By (68) the standard deviation for the $B_p$ part divided by $\sqrt{p_\circ}$ is $(1+o(1))\|dA\|_2$ uniformly for every vector. The $R_p$ part contributes at most $o(1)\|dA\|_2$ by the covariance bound of Theorem 28, with no independence needed. The omitted part has absolute value at most $C a^2\|A\|_2$ by Cauchy–Schwarz and is zero except on the event of (70). Its normalized standard deviation is at most $C a^2 a^{-10}p_\circ^{-1/2}\|A\|_2\le C a^{-7}\|A\|_2$. Apply the reverse triangle inequality to the centered variables. The exponent in (70) can be made arbitrarily negative at fixed cap chosen sufficiently large. $\square$

**PROVED, consequence for a proposed mechanism.** Couple a deterministic background linearly by $\exp({\rm i}z V(A))$ and take minus the logarithm of the normalized expectation in the branch at zero. Its second derivative at zero is $\operatorname{Var} V(A)$ by finite differentiation. For a unit-norm transverse plane wave of momentum $k$ the squared curl norm is $\sum_\ell4\sin^2(k_\ell/2)$, by expanding the Fourier symbol $v\mapsto(e^{{\rm i}k}-1)\wedge v$ and taking the orthogonal complement of the difference vector. Use a real sine or cosine with its corresponding phase, or sum the real and imaginary estimates. The smallest nonzero frequency has norm of curl of order $a^{-1}$. Even on it the relative standard-deviation error in (71) goes to zero. A flat test has only the exceptional term. Thus boosting the linear coupling by a common scalar to make a positive uniform transverse curvature while **keeping a bounded coefficient for the curl energy** cannot work. Indeed the latter requirement at any fixed nonzero lattice frequency forces the squared scalar times $p_\circ$ to stay bounded by the lower estimate, and the upper estimate then tends to zero at the first frequency. This defeats the quadratic step needed for a direct one-block screening proof at all intermediate scales too. It says nothing about a different dual field obtained after integrating out angular variables.


### 9.7 Local angular and nonlinear weights

**Theorem 30 (PROVED from the cited inputs).** The upper obstruction persists for local gauge-invariant dressings that depend on the angular links. Here is one precise class. Fix a lattice radius $K$, and at each dual face $p^*$ take a real or complex function $l_p(U,v)$, Borel and gauge invariant in the links in that neighborhood in a local trivialization. It is twice continuously differentiable in the real vector $v$ near zero, whose entries are indexed by dual faces in that neighborhood. Assume $l_p(U,0)=0$ and that the first two derivatives have norm at most $C$ there and vanish unless a wrong face is present in the neighborhood. The same local prescription is used across twists. It can depend on the site and cutoff. Define for a deterministic one-cochain $A$
\[
       L(z)=\log\mathbb E_t\exp\!\left(\sum_p
                l_p(U,z(dA)|_{\mathcal N_p})\right)
\]
near zero. Then, with constants depending only on the local bounds and the fixed physical size range,
\[
                        |L''(0)|\le C_K p_*\|dA\|_2^2 .                  \tag{72}
\]
No independence of the angular variables is assumed. The same holds if each log term reads finitely many local loop circulations obtained by bounded paths within the fixed box.

*Proof.* First take any $|f_p|\le1$ of that neighborhood, gauge invariant and zero when the list of errors is empty. Its mean in modulus and its mean absolute value are at most $C_Kp_*$ by a union bound. Uniformly over the tests,
\[
                 \sup_p\sum_q|\operatorname{Cov}(f_p,f_q)|\le C_K p_* .
\]
Use real and imaginary parts. Overlapping neighborhoods and distances $\le 4K+10$ involve at most $C_K$ sites and use the mean absolute bound. At larger distances up to $7R$, both tests require distinct errors. Apply (61) and the fixed union bound. Use (42) with S′ from there to $a^{1/24}$. In the remaining bins through $s=1$, split $f_p$ by the first error. Condition on a surface a fixed small fraction of $a^s$ from $p$ as in (65). The mean absolute discrepancy against its reference mean is at most $a^{-\gamma-4s+o(1)}$ by (46). Apply (64) at every possible witness for $f_q$, then pay for changing the reference mean to its sector mean as in (68). The distant sum is $o(p_*)$. The same reasoning works with conjugation of either test.

Write $u_p=\|(dA)|_{\mathcal N_p}\|_2$. The first derivative of each summand at zero is $C u_p$ times such an $f_p$ (zero when $u_p=0$), and the second derivative has mean absolute value at most $C_K p_*u_p^2$. At fixed cutoff the derivatives can be taken inside by the uniform bounds, and the expectation equals one at zero. The log derivative of order two is the sum of the means of the second derivatives plus the covariance of the sum of first derivatives with itself, without complex conjugation. Use $2u_pu_q\le u_p^2+u_q^2$ with the absolute row bound and $\sum_p u_p^2\le C_K\|dA\|_2^2$. This gives (72). Bounded local paths forming loops can be filled by the swap argument in §9.5. Substitution is a bounded linear map of the local curl with a possible fixed enlargement of the radius. $\square$

The content of (72) beyond exact annihilation at zero momentum is uniformity at **small nonzero** momenta, after all microscopic insertions and angular correlations are summed. Merely knowing that each local loop vanishes on a flat connection would not control this sum. An effective nonlocal kernel behaving like $1/|k|^2$ acting between curls, for example, would evade the flat-mode test. Equation (72) precludes this enhancement for the specified insertions at their natural quadratic scale $1/p_*$. It does not establish estimates for a background law already changed by a finite fugacity or for weights growing inversely with the rare activity inside each local term.


## 10. The obstruction before the finite interpolation

The open obligations stated in this section describe the situation after §9. Sections 11–14 address them under the additional one-step inputs there.

**PROVED from the cited inputs.** At fixed physical size, an actual microscopic current of four-dimensional pure SU(2) has a large population of elementary components. Their counts on a growing number of sets approach independent Poisson variables and their normalized line response has curl covariance. The full Euler lift has the same limit. Even bounded local angular modifications as in (72) have a uniform upper bound proportional to the squared curl. Thus this gas can pass a stringent test for independent rare excitations and still fail the mass-producing step of the paper. The comparison controls the first response of the sector weights too, not just normalized correlations in one sector. All these conclusions concern the specified Wilson prescription and the matched existence family.

**FAILED.** This does not calculate an electric-flux splitting, a positive tension or a neutral gap. In particular the test field in (69) is external. A white-noise limit for a rescaled ultraviolet observable gives no lower bound on the spectral support of other observables. It is possible for a slow mode to be invisible to this one. Reflection positivity can remove an observable-dependent prefactor only after a common decay rate on a dense class has been obtained.

**ARGUED, controls specific to §§8–9.** The control theories in §7 diagnose distinct steps.

* In compact four-dimensional U(1), the group has an invariant degree-two curvature, unlike the frame argument in (51). Also the filling (W4) fails on a sphere carrying a nontrivial Abelian monopole flux, as described after $U$ Appendix C.5. Changing a field only inside cannot extend that flux through a ball with sufficiently small plaquette angles everywhere, since the real sum on each internal cube would then be zero. Even if a derivative current estimate holds by another argument it is consistent with a photon.
* In the proposed softly broken supersymmetric example, the input vacuum, conditional surface kernel and operator list would have to include matter. A color-singlet quadratic scalar operator is allowed below dimension four. The source estimate for a pure Wilson chain gives no right to discard this channel.
* In the uncondensed three-dimensional model without monopoles there is no charge insertion lifting a constant dual scalar. The failure diagnosed in §9 is precisely a gas that cannot play that role under the stated couplings.
* The compact three-dimensional example has point charges. Neither (70) for closed lines nor the four-dimensional jet power applies to them. Their nonzero activity at each cutoff does not supply the physical lower bound on the mass required in the paper. A gap tending to zero in physical units would pass that weaker test.

**Next question (GUESS).** Can one first absorb the microscopic boundaries into a common angular law, keeping relative errors small on closed periods? The first concrete missing estimate for one way of doing this is the following. Put $Z_t(u)=\int u^{\sum_p D_p}\,dM_t$ for the unnormalized Wilson measure $M_t$, $0\le u\le1$. For a face $p$ write $A_{t,p}(u)$ for the integral with the power of $u$ at $p$ omitted and $D_p$ inserted. Then
\[
 \log\frac{Z_t(1)Z_{t'}(0)}{Z_{t'}(1)Z_t(0)}
   =\int_0^1\sum_p
         \left(\frac{A_{t,p}(u)}{Z_t(u)}-\frac{A_{t',p}(u)}{Z_{t'}(u)}\right)du .           \tag{73}
\]
**PROVED identity.** The partition sums are polynomials with nonnegative coefficients, positive at zero by §6.11, and the derivative of each is the sum of the indicated insertions. Integrate the derivative of the log. Equation (48) controls the sum of absolute differences at $u=1$. An integrable bound going to zero over the interval would justify deletion in this ratio. Neither (48) nor the Poisson comparison in total variation supplies that bound.

There is a specific entry point. In the trivialized ordinary launch, multiply a live packet by $u$ for each wrong face based at a vertex of its inventory. Each such face is counted exactly once by the flag rule. All four vertices are in that same packet by the padding and eligibility, so this preserves orientation symmetries, even when the choice of base changes. The multiplier is at most one and a single derivative with its distinguished factor omitted still admits the startup estimate of Lemma 7. This part follows from the exact product and requires no analyticity assumption. **Unproved** is continuation of the true pinned comparison and the marked estimates at a common bare coupling for the altered, normalized laws, with enough control as $u\downarrow0$. At zero even strict positivity of the top density fails. Reusing the undeformed history would be unjustified. Even a successful (73) would leave the weights of residual closed sheets and the neutral infrared spectrum to be controlled.

**Checks through §10.** The first proof obligation I would audit is the one-history use of the marked estimates in §§8.2 and 8.6, followed by (56) and the weighted use of the surface discrepancy in (65). The cited reconstruction $U$ is itself a mathematical input from the local record. I have not independently certified it. The supplied Goldstein–Guevara proof was not rebuilt. No simulation, fit or numerical threshold is used. `work/DefectResponse.lean` contains five additional finite implications, with the analytic estimates treated separately. It and `work/WilsonComparison.lean` are **unrun**. The eight cards in `tools/` parsed with the supplied reader. The marked-division card describes the adaptation, not a theorem attributed to the authors. No independent review or global priority claim.


### 10.1 Why even many derivatives and exact local agreement do not close (73)

**Theorem 31 (PROVED, limit on an inference).** The information loss at the zero-count event can occur even if all orders of the response up to a diverging power of the cutoff agree **exactly**, every observation leaving any one of a prescribed partition of small boxes unread has the same joint law, and the full lists are exponentially close in total variation. These statements together do not imply an $o(1)$ bound in (73). The counterexample is a test of these data alone. It is not a Wilson law.

*Proof.* Fix $0<\gamma<1$, take the four-torus of side $a$ in lattice units, and let $P$ be independent error bits on the faces of parameter $p=a^{-\gamma}$. Partition the bases into cubes or comparable rectangles of sides between $m$ and $2m$ with $m=\lceil a^{\gamma/4}\rceil$ by partitioning each coordinate as equally as possible. Assign all faces by base point. The number $b$ of boxes is of order $a^{4-\gamma}$. Write $E_j$ for emptiness of box $j$, $q_j=P(E_j)$. Then $q_j\le e^{-6}<1/2$ since each box has at least $6m^4$ bits. Define
\[
 H_j=\frac{1_{E_j}-q_j}{1-q_j},\qquad
 \frac{dP_\theta}{dP}=1+\theta\prod_{j=1}^b H_j,\qquad 0<\theta<1.
\]
The factors have mean zero, absolute value at most one and mean absolute value $2q_j$. Thus $P_\theta$ is normalized and strictly positive. Its total variation distance from $P$ is $(\theta/2)\prod_j 2q_j\le e^{-c b}$ for large $b$. Integrating out any one whole box kills the perturbation exactly, giving the asserted agreement of arbitrary remaining data. In particular local and distant observations together agree whenever they leave a box out. The conditional agreement for the local observation holds for each pin of the distant data in that case.

Let $W$ be the total count. Every moment of degree $<b$ in the individual bits or in $W$ agrees, by expansion into monomials. In fact the difference of the two generating functions $\mathbb E u^W$ is exactly
\[
                  \theta\prod_{j=1}^b
                 \frac{q_j(1-(1-p+pu)^{n_j})}{1-q_j},
\]
where $n_j$ is the number of bits in box $j$. It has a zero of order $b$ at one. Since both generating functions equal one there, all derivatives of their log ratio of order $<b$ vanish. Yet on the all-empty event every $H_j=1$, so the log ratio at zero is $\log(1+\theta)$. Both void costs have leading order $a^{4-\gamma}$. This proves the claim. $\square$

**What escapes this example.** The change of density contains a single global interaction. In particular a single bit conditional on *all* other bits can depend on a remote box even after the local boundary is fixed. This contradicts the strictly local Wilson conditional mechanism on the underlying links. Any application of that mechanism in the tilted law, or any relative estimate directly in the void ensemble, uses additional information. The example shows why improving the exponent of a total variation approximation, or differentiating an arbitrarily large fixed number of times at one, cannot replace that work.

**Obligation taken up in §11.** For one fixed $0<u_0<1$, establish the analogue of the summed bound (48) for the derivative with the marked factor omitted, uniformly on $[u_0,1]$ at the **same** Wilson coefficient. The startup payment survives as above. The first missing estimate is control of the change in the blocked density and its stage budgets after iterating the finite tilt. The next issue is an integrable estimate on $(0,u_0)$, where the positive density bounds used for the unaltered law can degenerate.

## 11. A finite penalty at the same Wilson coefficient

**Aim.** Use the exact positive comparison with a mark in a penalized vacuum. Besides (73), target the difference between two box shapes after subtracting the extensive term. This includes the actual neutral trace combination in the brief. Take the matched family of §8.6. As before $a=d_n$ tends to infinity. The signs are closed and every box side divided by $a$ stays in a fixed compact subinterval of $(0,\infty)$. All volume comparisons use the **same** $a,\beta$ and local prescription. No claim of uniformity as the physical size tends to infinity.

**FAILED shortcut.** In the November source, `Progress/DIRECTED_RECIPE/Recipe.lean` 84–127, the initial constructor of `PeriodFuture` requires the literal bare evaluation. This fails at any field with a wrong trace for $u<1$. The contraction estimate (E4) of $U$ on two Wilson histories cannot simply be invoked. In particular its top distance bound by a multiple of the difference of the two couplings would give zero at our two different starts.

**Plan (ARGUED).** Use the fixed step on the larger space of activities, where the prehistory is absent. Recover the exact integration and the mark on this step. For the pin comparison stop at $u=a^{-K}$ with fixed $K$, so that the cost of changing one link remains $O(b_n)$. Use the price of an actual wrong face to cross the remaining interval. This avoids taking a logarithm of a zero microscopic density.


### 11.1 A common cost for a finite change, including exclusion

Write $r_p=\sqrt{2(1-(-1)^{t_p}q_p)}$, so the action without $\beta$ is $\sum r_p^2/2$. Use the same Borel function $h:[0,2]\to[0,1]$ on every face, with $h=1$ on $[0,\delta)$ for a fixed $0<\delta<2$. It may otherwise depend on $a$. Replace the Wilson integrand by its product with
\[
                 \prod_p h_u(r_p),\qquad h_u=h+u(1-h),\quad 0\le u\le 1.
\]
Write $Z_B(u)$ for the result integrated on a rectangular torus $B$ of volume $V_B$ in lattice units, in a closed sector or a nonzero fixed positive sum of such sectors. Write $*$ for the ordinary reference torus of volume $(Pa)^4$. In (73) take $h=1_{[0,\sqrt 2]}$. In general put $c_h=\delta^2/2$, improved to $\max(\delta^2/2,I)$ if $1-h$ vanishes on $[0,\sqrt 2]$.

**Theorem 32 (PROVED as a written implication from the cited inputs of §8.6 and the one-step estimates specified below).** For all sufficiently late cutoffs $Z_B(0)>0$. Uniformly including both endpoints,
\[
 \left|\log\frac{Z_B(u)}{Z_B(1)}
    -\frac{V_B}{V_*}\log\frac{Z_*(u)}{Z_*(1)}\right|
                  \le a^{-g c_h+o(1)} .                                 \tag{74}
\]
The same estimate bounds the integral of the absolute difference of the two log derivatives. For two sectors on the same box, one can take absolute values **face by face** before summing and integrating. There is no rescaling of the log on the left. In particular the absolute integral in (73) tends to zero with exponent at least $gI$. This uses $g=11/(3\pi^2)$ and the running of the original coefficient in §8.7.

**Scope of the proof.** The one-step applications below are hand deductions. The nontrivial analytic inequalities of $R$ and the local reconstruction $U$ remain inputs. There is no Lean assertion here about a tilted Wilson history or an independent certification of $U$. In particular an application with only a continuum limit theorem as hypothesis is **unproved**. The critical interfaces are the common coordinates for the vacuum, the density represented by the outgoing insertion and the use of site reflections at the initial level. I spell these out because replacing any one by the corresponding conclusion just for the original Wilson law would leave a gap.

### 11.2 Stability down to the stopping scale

Here and below $F$ in source paths means `FullVolume/` in $R$, and $D$ means `PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/`. File extensions `.lean` are suppressed. Fix the run, campaign, stages, slot types and block kernels in §8.6. For the moment let $u\ge a^{-K}$ with any **fixed** $K>0$.

**Launch (PROVED).** In the ordinary reference multiply each forced slot $K_j$ by
\[
              \prod_{\{p:\ \mathrm{vertices}(p)\subset I_j\}} h_u(r_p).
\]
This rule applies even to zero slots. It preserves the same permutations of labels, because all four vertices are used and the chord is invariant under reversal (`RG/Activities`, `Moves.forced_inventory`). It is local on the old support, gauge invariant and measurable. Keep the regular part, scalar, coefficient and eligibility unchanged. Wherever $h_u\ne1$ the four vertices are flags at sufficiently late $n$. The unique live slot covering one of them in a nonzero gas product contains all of them by the $2B$ padding and eligibility. The product therefore acquires precisely the desired factor. Zero products stay zero.

For a chosen $p$ based at zero also mark the observable
\[
             f_p=u(1-h(r_p))/h_u(r_p),\qquad 0\le f_p\le 1.              \tag{75}
\]
Mark as in Lemma 7. In the distinguished slot the denominator cancels, leaving a factor at most $u$. More generally this applies to a numerator $u\phi_p$ with $|\phi_p|\le1$ supported on $r_p\ge\delta$, using $|u\phi_p/h_u|\le1$. Use the improved price only when the numerator also requires a wrong sign.

In the common activity norm of the two vacua and in the remainder norm (50), respectively, the bounds at launch are
\[
        \|\Delta\mathcal K_n\|\le a^{-g c_h+o(1)},\qquad
        t_n\le u a^{-g c_h+o(1)},\qquad X_n=0 .                          \tag{76}
\]
Indeed for a nonzero difference there is an affected face with its vertices in the inventory. Its charge bound in (53) is at least $c_h-o(1)$, by the single due in each frame or by the fixed cube there. Keep also the cardinality price of (53). In the sum rooted at any support point the first inventory vertex is within $2B$, costing $O(B^4)$ choices. The doubled walk and the cover estimate there pay for all the rest, even allowing a further factor $24|I_j|$ for a witness. The full vacuum norm costs $\lambda_n^{-1}$ here in place of $\lambda_n^{-1/2}$, still $\exp(o(\beta))$. No derivative of $h$ occurs. This proves (76).

**Iteration (PROVED from CITED estimates).** Here are the particular estimates being used and the domains that matter.

* Use the `Plato` and `Contest` of `F/Gain/Motion` 42–104 at the campaign center (`F/Stage/Crests` 20–35), including the `Circle` chosen by `opal`. The fixed spaces, permutations and maps between successive spaces are in `F/Table/Whiz` 24–55, `Vars` 22–43, `Vola` 28–63. The norm test `Show.budget` in `Tabs` 78–80 is the regular and forced budget multiplied by the norm bound. It applies to differences. At launch the same indices and permutations work by the preceding paragraph. The reference observations have norm $\le\mathrm{glint}=1/128$ (`F/Gain/Dance` 40–60, `F/Amp/Shelf` 18).
* Take at each step the given `Chord` of the run. The point, clip and lawful representative with the band are sufficient for a `Flight` on it. Compare `Shoot/Criteria` 63–90, `F/C/Paint` 26–33 and `F/C/Ribbon` 29–63. The spatial part drops the requirement of a retained past. At launch the point and clip data are unchanged and the actions have the old budgets, since only forced absolute values decreased. At a step use that flight's own `moment` and `Return.result`. `Apse.gloss` and `Apse.savory` in `F/Orbit/Stardust` 32–61 give the local budgets and outgoing spatial data. The scalar is retained in the representative. The identification of the observed output with the common step map, including the coefficient increment, uses `F/Table/Aces` 29–48, `espy`. Its input is a director with those observations. A nonzero constant in its action does not change the observations. Thus these comparisons make sense before proving that the representatives integrate to the desired laws.
* In `F/Table/Atlas` 19–51 the scalar coordinate is $x=b^{1/32}\sqrt{\beta_i/b}$, $b=b_i$. The admissible mild root interval $[17/20,23/20]$ contains the reference interval $[\sqrt{3/4},\sqrt{5/4}]$ strictly inside it. For two mild inputs of activity norm at most $1/8$, `F/Gain/Rate` 78–104, `ticket`, bounds the distance of output activities by $8\,\mathrm{glint}$ times the maximum input distance. The difference of **increments** of the Wilson coefficient is bounded by $8 f_i^{\rm step}$ times that maximum, where $f_i^{\rm step}$ is the nonnegative `fn` for this step. The deterministic subtraction in the increment is the same on both sides. Use `Search.radiusB` and `Plato.largeG` in `F/Gain/Motion` for $\sum_{i<n}2 f_i^{\rm step}\le\mathrm{glint}\, b_n^{31/32}$.

For clarity take $D_i=\max(|\Delta\beta_i|,\|\Delta\mathcal K_i\|)$ with the *unscaled* coefficient. On the mild interval $|\Delta x|\le|\Delta\beta_i|$ by factoring a difference of squares, since $b_i\ge1$. Hence
\[
 D_i\le(1+8f_i^{\rm step})D_{i+1},\qquad
 D_i\le \exp(4\,\mathrm{glint}\, b_n^{31/32})D_n
       \le a^{-g c_h+o(1)} .                                           \tag{77}
\]
The bootstrap is from above. At each newly obtained level the second bound keeps the norm strictly below $1/8$ and the root in the mild interval by the two fixed margins. It keeps the coefficient inside the wider allowed band as well. This proves the induction to any late stopping level. The common bare coefficient is unchanged. The sublinear power of $b_n$ in (77) is important. Paying a fixed fraction of $\log a$ could already lose (74) for a narrow cap.


### 11.3 Identifying the two actual pushed densities

**PROVED from the indicated one-step identities.** The following detail matters because a bound on a coefficient map alone would apply just as well to an algorithm that forgot a term in the density. Write $\mathcal P$ for the integral kernel from this fine level to the next coarser one. It includes the averaging and noise of this step. In pushing an insertion we always keep the kernel of the chosen vacuum fixed.

**Vacuum.** For input $x$ take the guide of this very flight, its price and its identity matching (`sight`, `capacity`, `termF` in `F/C/Ribbon`). All curve data needed at one value can be taken on a singleton, constant at $x$, with this same price and identity matching. The conditions of `D/Roof/Moment` 28–47 are then pointwise ones. Use the city's `Retired.emits` of `F/C/Dawn` 48–69. Use the actual order on the actual input list, the pitch in `F/C/Ribbon`, with `sight_graph` and `at_turn` there. This last choice identifies the ordering used in forming the outgoing activities.
 
For explicitness, here is the sequence of substitutions giving the density identity.

1. Apply `D/Song/Embassy` 76–106, `Song.forward`, on this guide. The renewal hypothesis is its capacity. The captain is supplied by the bandage's `Arrives` applied with `Opera.protocol` to this guide and the stage `Rain.jersey`, with the support cap, as in `F/Glitz/Sachet` 65–69. This gives $\mathcal P\rho$ as `earlyValue` with the posted list, the extra regular part `plusone`, the output coupling, `weighty` and the chosen order. Here $\rho$ includes the input scalar.
2. Use `F/C/Brawn` 46–85 (`lavish`) and `F/C/Dart` 45–54 (`masts`) for the local uncut data. Split the local additive term into its flat constant, the masked terms and the residual by `D/Trio/Panel` 38–50 (`levy`). The reassembly equality `D/Marlin/Foam` (`carries`) changes the previous `earlyValue` to the one with `listing`, `source` and scalar `weighty − barony`, leaving the order and output coupling as in step 1. This is the calculation of `D/Rain/Glazing` 85–93 with the guide matched to itself. The transports of the posted list along an identification and back there reduce to identity by `Song.motion` and `Beam.moves`.
3. With the prices of `F/C/Paint` and the budgets of `Apse.gloss`, apply `AnalyticBridge/VERIFIED_RESET_STEP/Payment` 56, 78–85 (`Return.settled`). It identifies that last expression with $E'G'$, the exponential part times the gas of the very `Return.result` used in (77). Thus $\mathcal P\rho=E'G'$ at every output field. Positivity as needed here follows by induction from the strictly positive launch and the positive noise kernel. Normalizing this equality gives the genuine Markov law. There is no invocation of a constructor requiring the altered launch to be the original Wilson evaluation.

**Insertion.** Write $m$ for a real input leaf as an unnormalized density. The source estimates are linearized at the representative just used. We give the density argument separately since some packaged conclusions are stated on histories. The notation below lists the factors of the one-step product, to specify also which terms get differentiated.

At a fixed output field let $C_\theta$ be the guide's `homesteadMill` with that leaf colored by $\theta$ and let $B_\theta$ be the gas with its `veranda` list and unchanged dummy regular part before the two reattachments. The constant $C_0$ is the positive `homesteadPool` (`threshold_logPool`). By `D/Mallow/Fresh`, `Charity.fresh`, with the captain above, the guide's herd and bikes and identity matching,
\[
                 \mathcal P\rho+\theta\mathcal Pm
                         = Y C_\theta B_\theta .
\]
Here $Y$ is the common overhead. This holds in the neighborhood $|\theta|$ times the leaf debt at most one, which suffices for differentiation. The first reattachment gives $B_\theta e^{L_0}$, where $L_0$ is the sum of `offerT.logarithm`. The second gives $G_\theta=B_\theta e^{L_0+L_1}$, where $L_1$ is the sum of the branch logarithm. Both logarithms concern the fixed reattachments and are independent of $\theta$. These are `Passage.gathered` with the hearth as in `D/Mallow/Brisk` 79–150 and `final.slant` in `D/Mallow/Reseve` 23 ff. The summability and smallness hypotheses at both reattachments, including the rate for the hearth, are precisely the seasons and attachment bounds in `F/Glitz/Stem` 63–138 (`snows`, `stemsY`, `doorsY`, `plantsY`, `footprints`), on this flight. The final list is the one in `Cryst.tree`, with the zero padding, so $G_0=G'$.

Evaluate the last two equalities at zero and use the already proved vacuum identity. Since $G_0>0$, one has $Y e^{-L_0-L_1}=E'/C_0$. Consequently
\[
 \mathcal P\rho+\theta\mathcal Pm=E'\,(C_\theta/C_0)G_\theta,\qquad
 \mathcal Pm=E'\big[(\dot C_0/C_0)G'+\dot G_0\big].                     \tag{78}
\]
In particular the vacuum scalar is identical on both sides. The differentiation of `logOffer` with `raindance` as in `D/Mallow/Drip` (`gust`) gives $\dot C_0/C_0$ as the sum of the masked `matin` terms. `D/Mallow/Tonic` (`gaze`) gives $\dot G_0$ as the single-slot derivative with the outgoing petals. These two facts give the real-leaf entries of (49). For two real leaves take the first plus $i$ times the second. Distributing the two terms of (78) gives the `account` identity of `D/Blush/Ribbon` 37 ff., using `dimes` with `footprints` for the common final list. The linear recombination and split into the local section and remainders use `Blush.rose`, `Blush.balm` and `larkS` as in `MergeProof/Beacon`, `Elder` and `Rosin` 95 ff. These are identities in the outgoing list. Thus the source to which the estimates below apply is $L^4\mathcal Pm$, with no derivative of the vacuum coupling or of the kernel.

**Prices for (78).** Use `F/Luna/Doves` 92 ff. (`plot`) on this guide, with `Blush.screen` and the two leaves of `Cryst.tree`. The estimates `heavyX`, `RegX` of `F/Luna/Gaps` 100–116 on a flight with slots give zero lead and the two $L^{-2/5}$ bounds of §8.2 for the remainders, including the forced square-root allowance. For the axes use `F/Luna/Hos` 108 ff. (`occupy`). The original nest fixes the leading map **before** the quantifier over the flight, its input, slots and nonconstant axis. No equality of its input to the original one is needed. The slots are those of the startup padding and then `F/Glitz/Stem` (`sols`), with definition in `Progress/DIRECTED_RECIPE/Pellets` 216–226. Compare `Effort` in `F/Glitz/PriceG` 18 ff. with `Fancy` in `MergeProof/Chalet` 22–48. Supply the berths by `Guard.Keeper.sufficient.supply` as in `MergeProof/Cloudlet` 79 and the exact arrival by (78). In `Chalet`, `grow` only uses the outgoing point, clip, lawfulness and band for the history condition (`RG/History` 204–209). The other levels of that array can be filled from the reference. This obtains the prices and exact push of §8.2 on every step used here. The triangle and absolute-summation argument after (51) now applies verbatim. In particular the factor $u$ in (76) propagates through the entire nonscalar estimate. $\square$


### 11.4 Positive surface comparison along the interpolation

**PROVED from $U$, Appendices C and D and §4.5, with the following changes.** For $a^{-K}\le u\le1$ we need (I0)–(I6) on the ordinary reference down to any sufficiently late level, with thresholds allowed to depend on fixed $K,\delta$. Here is why the proof still applies.

1. Below the initial level the hypotheses (R1)–(R5), (R4′) used there are the calendar, spatial budgets and band, the density formula, and the transition kernels. We have kept the same calendar, geometry, and block and noise prescription, with each step's actual parameters in their bands. The hypotheses on the local representatives and the identity of their densities are supplied by §§11.2–11.3. In particular the one-link ratio at a coarse level which uses the last transition follows by integrating the kernel comparison against a positive fine density, regardless of the fine normalization. At the initial level add $\sum_p -\log h_u$ to the Wilson energy when using $U$'s direct top convention $G=1$, $F_{\rm tr}=F$. This is a different, exact representation of the same density as the launch. Each term lies in $[0,K\log a]$ and is zero for $r_p<\delta$. The log change on one link is at most $6(2\beta+K\log a)$, which is $O_K(b_n)$, as required in D.1. This also gives the crude shell bound $C_K b_n\,(\mathrm{side})^3$ at one lattice spacing. The density is strictly positive, bounded and Borel.
2. In D.5 the integral upper estimates for large energies at the top continue to hold since the extra terms are nonnegative, and the lower estimate by a small identity neighborhood is unchanged. For example with normalized link Haar and the nonnegative Wilson action the top integral is at least $\exp(-C V_*\log b_n)$ by restricting each link to a ball of radius $1/b_n$. Reflection in a plane of **sites** preserves the full product. Condition on the tangential links of the two separating planes. The open halves are then independent and reflected copies, since a plaquette cannot use links in both open halves. Boundary factors are common to both conditional integrals. This proves the Cauchy–Schwarz inequality for such cuts, also for tests on closed cells with boundary links shared. The chessboard proof of (DA5) in D.5 and hence sparsity work unchanged. No assertion about nonnegative character coefficients of $h_u$ or about reflection through links is used.
3. At the top $\Phi=\mu$ gives (I3) and (I6) directly by Cauchy–Schwarz and the nonnegative erasure exponent. At lower levels use the gas and filling argument of Appendix C with the same prices. In D.6–D.7, including the local variations in Lemmas D9–D10, the plaquettes varied inside the clean charts have chord at most $5\rho_0<\eta<\delta$ at late levels. There the added action and all its variations vanish. Elsewhere the coarse log comparison needed for unrestricted changes is the one in item 1, and unchanged factors cancel. Thus the clean chart estimates (V1)–(V3) and the exchange in (I4) have the same proof. For D.8 the added factor is of range one and belongs to the interior or exterior factors off the separating cells. The top has no long gas terms. On the clean separating cells the new factor is identically one. In particular the expansion with only the top local terms and the (M2) marks there (D.8, lines 1610 and 1660–66 of $U$) has the same bounds. This gives (I2). No differentiability at the cap is needed.
4. The interlaced-slice argument of $U$ §4.4 and the passage to S′ at 676–692 use these inputs, the shell bound and the nearest-neighbor spatial Markov property at the top. The latter holds for the product here. The comparison at fixed pins uses integrals against the positive density, defined for every pin. In particular a pin fixing an unfavorable face wholly in the boundary does not require bounding its reciprocal. That factor cancels from the conditional kernel. We may choose the small fixed physical collar in §8.5 after choosing the enlarged threshold, uniformly in $u,h$. Only one ordinary torus is needed. The changes do not require the different-period tuning statements (I7)–(I8).

Apply Lemma 8 on lower levels, (51), (76) and §8.6(4) to the insertion (75). The identity (78) yields the bound by one for its true conditional mean. The decoupling errors through the stopping time of §8.5 are smaller than every inverse power even after division by $u$. Consequently for any fixed $0<s\le1$, with $m_{*,u}$ the mean of (75) on the ordinary penalized torus,
\[
  \mathbb E_{B,u}\left|
      \mathbb E_{B,u}(f_p\mid\mathcal E_p)-m_{*,u}\right|
                 \le u\, a^{-g c_h-4s+o(1)} .                             \tag{79}
\]
Indeed at $d_j=a^{1-s+\epsilon+o(1)}$ the nonlinear remainder and coordinate bound is at most $u a^{-g c_h-4(s-\epsilon)+o(1)}$ for every fixed $0<\epsilon<s$. The proof of (46) gives (79) on letting $\epsilon$ decrease to zero in the limsup. The surface comparison just established transfers this nonnegative discrepancy with a constant loss. In the contractible enlarged cube the same link-sign change trivializes **both** local weights. The exterior may include the sector, with whatever positive mixing weights the tilt now gives. The statement at $s=1$ for the mean holds for arbitrary more distant pins as in §8.5. The same estimates hold for the alternative numerators after (75).

### 11.5 Crossing to the hard constraint

**PROVED.** For $u>0$ let $A_{B,p}$ denote the integral with $1-h$ at $p$ and $h_u$ at all other faces. The identities are
\[
       A_{B,p}/Z_B=\mathbb E_{B,u} f_p/u,\qquad
       (\log Z_B)'=\sum_p A_{B,p}/Z_B.
\]
By (79) with $s=1$, the first ratio differs from $m_{*,u}/u$ by at most $a^{-4-g c_h+o(1)}$ on $[a^{-K},1]$. Since the reference is invariant under translations and permutations of the axes, the common term sums to $(V_B/V_*)(\log Z_*)'$. This proves the desired absolute estimate on this interval.

Here is a bound for the omitted interval which does not even require finding a field in a prescribed twisted cap. Tile the reference by closed cells of side two, with disjoint interiors and an even number per direction. Put (75) in one cell and reflect it to all the others. Site reflection as in §11.4 gives
\[
 m_{*,u}^{\,M}\le\mathbb E_{*,u}\prod_{j=1}^M f_{p_j},\qquad M=V_*/16 .
\]
For a short proof take, over subsets of cells, the maximum of the product expectation raised to the reciprocal subset size. If positive take a maximizer of largest size. Reflect either half about any cell wall and the opposite wall. Cauchy–Schwarz and maximality force both reflected sets to attain the bound when nonempty. A half with more occupied cells would give a larger maximizer. If the halves have equal counts the reflected copies are again maximizers. Among largest maximizers maximize also the number of occupied nearest-neighbor bonds. Across a separating cut an occupied-empty bond would strictly increase the **average** bond count of the two copies (on the cut $x+y\ge2xy$ for bits). Thus every cell is occupied. This proves the inequality, including the trivial zero case. The reflected pattern is well defined by parity of the cell coordinates.

A geometric face occurs at most 16 times. For each distinct face use $h_u f_p=u(1-h)\le u$ once and bound the remaining tests by one. The undivided Wilson factor is at most one. The lower integral in §11.4 gives
\[
                     m_{*,u}\le b_n^C u^{1/16}.
\]
Take $K=128$ and $v=a^{-K}$. The expectation of $f_p$ at $v$ under every target law is $\le a^{-8+o(1)}$ by (79). Since $h/h_v=1-f_p$,
\[
  0\le1-\frac{Z_B(0)}{Z_B(v)}
    =1-\mathbb E_{B,v}\prod_p(1-f_p)\le \sum_p\mathbb E_{B,v}f_p
                           \le a^{-4+o(1)} .                             \tag{80}
\]
This proves positivity at zero even separately for each sector. Each $A_{B,p}$ is nonnegative. Thus the integral of their normalized sum up to $v$ is exactly $\log(Z_B(v)/Z_B(0))\le a^{-4+o(1)}$, which pays even for the sum of absolute differences by the triangle inequality. The estimate for $*$ is the same. Since $g c_h<4$ this completes (74) and Theorem 32. Taking any larger fixed $K$ in the argument makes this last tail smaller than any prescribed fixed power. $\square$


## 12. Consequences for the neutral cube and the other sectors

### 12.1 A reduction to one adjoint integral with small plaquettes

**Corollary 33 (PROVED under Theorem 32).** Fix $0<d<2\sin(\pi/12)$. Integrate independent Haar SO(3) links and use any measurable SU(2) lifts. Put $b_p=1_{\{q_p<0\}}$, $s_p=\sqrt{2(1-|q_p|)}$ for those lifts. Define
\[
 {\cal J}_t(B,d)=\int 1_{\{\max_p s_p\le d,\ [b]=[t]\}}\,
        e^{-\beta\sum_p(1-|q_p|)}\,d\bar U .                             \tag{81}
\]
The condition on $[b]$ is used only inside the cap. There it is well defined. For the SU(2) Wilson integral with nonnegative action and normalized Haar, up to a term independent of $B,t$ **per site**, the answer in **log** is
\[
      \log Z_{B,t}(1)=\log{\cal J}_t(B,d)+3\log 2+
                      V_B\,c(a,d)+O(a^{-g d^2/2+o(1)}) .                \tag{82}
\]
The constant $3\log 2$ is for a connected periodic four-torus. In particular, keep it in an absolute trace comparison that cancels volume but does not cancel the number of tori.

*Proof.* The six plaquette words of a cube, ordered, transported and inverted as in the cube identity, multiply to one. After removing their signs their angles are at most $2\arcsin(d/2)<\pi/6$. Their product cannot be $-1$ by the strict triangle bound. Thus $db=0$ on the cap. Changing lifts adds a coboundary. In the signed SU(2) cap $r_p\le d$ every sign must be correct. Of $2^{4V_B}$ link lifts, precisely $|\ker d_1|=2^{V_B-1+4}$ solve the required equation if $[b]=[t]$, and none otherwise. Indeed a closed link bit is fixed by its four periods and a site potential modulo constants, by path integration after removing the four cuts. All contributing lifts have the same energy. Therefore $Z_{B,t}(0)=2^{-3V_B+3}{\cal J}_t(B,d)$ for $h=1_{[0,d]}$. Use (74) with $c(a,d)=-3\log2-V_*^{-1}\log[Z_*(0)/Z_*(1)]$. This proves (82). $\square$

Take a spatial magnetic class $m$ and average over the eight temporal seams $e$, retaining the factor $1/8$. Denote the mean by $Z^0_m(n)$ at time length $n$ and use $\mathcal J^0_m(n)$ for the corresponding average. In particular for all three magnetic bits nonzero and $n=N$ on the spatial cube of side $N$, the quantity of `drafts/push/2690.md`, §1, is
\[
 p_m(n)=2\log Z^0_m(n)-\log Z^0_m(2n)
       =2\log {\cal J}^0_m(n)-\log{\cal J}^0_m(2n)+3\log2+o(1).         \tag{83}
\]
Equivalently use the **sum** of the eight $\mathcal J$'s at each length and drop the $3\log2$. For the restricted SU(2) transfer itself there is no $3\log2$ adjustment. Its $p_m$ differs from the Wilson $p_m$ by $o(1)$. The same volume cancellation works for $16\log Z(N^4)-\log Z((2N)^4)$, with the constant in (82) counted fifteen times if using (81). These formulas are uniform at fixed physical lengths. By choosing successive thresholds of $a$ for $d_j\downarrow0$, on boxes with physical sides in $[1/j,j]$ and errors at most $1/j$, one may in (82)–(83) even let $d$ tend sufficiently slowly to zero, with an $o(1)$ error. There is no asserted rate for that diagonal choice.

**What has disappeared.** There is no $db$ gas at all in (81). There is also no choice of energetic wrong-sign surfaces in the fiber of (41). The period is an observable of the adjoint connection itself. The restriction on every plaquette does not put that connection in a single global gauge chart. The measure in (81) still weights a global obstruction, and the link angles in a fixed gauge need not be small. In particular an expansion around one flat connection would require new estimates.


### 12.2 The fixed-box Wilson estimate in a magnetic class

For the spectral conclusion I use one more input, explicitly separated from Theorem 32. Write $S=L_1L_2L_3$ for the number of sites of the spatial torus. The three ratios $L_j/a$ stay in a compact subset of $(0,\infty)$. Put a closed magnetic sign on spatial faces, the same on every time slice. Use the symmetric transfer $T_m$, with half the spatial weights on each end and the gauge average of the temporal product. A spatial central cut $J_e$ multiplies links crossing the corresponding spatial sections by $-1$. The eight such operators commute with $T_m$ since these multipliers are closed spatial link bits and preserve temporal differences. In particular
\[
                 Z_{m,e}(n)=\operatorname{Tr}(T_m^n J_e)
\]
for $n\ge2$. This follows by writing out the convolution of kernels and changing variables at the last seam. Integrating temporal links is the independent site gauge average. These representatives realize every closed class, by the six coordinate periods. Here and below $n$ in a transfer power denotes time in lattice steps, independent of the index used to select $a$.

**Lemma 11 (PROVED from the ordinary reference estimates in $U$, including Proposition F.2).** At every $\tau>0$, the log cross ratio of the **Wilson** kernel $T_m^n$ is bounded by $C_\tau$ for all $n\ge\tau a$, uniformly in the cutoff and $m$. Consequently for its top eigenvalue $\lambda_m$,
\[
 \begin{split}
   e^{-C_\tau}\le Z_{m,e}(n)/\lambda_m^n &\le e^{C_\tau},\\
   \operatorname{Tr}(T_m/\lambda_m)^n &\le e^{C_\tau},\qquad
   a\log(\lambda_m/\lambda_{m,1})\ge c>0 .                             \tag{84}
 \end{split}
\]
The constants may depend badly on the spatial sizes. Here $\lambda_{m,1}$ is the largest eigenvalue off the vacuum. This is a finite-volume assertion.

*Proof of the extension in $m$.* The statement of S″ in $U$ concerns periodic spatial links without a magnetic sign in the action. Here is the change to its proof. The ordinary temporal kernel is unaltered. It is positive semidefinite by expanding the exponential of the quaternion inner product in tensor powers, then averaging on the gauge-invariant space. The positive multiplication on the two ends is changed in the same way on each slice. Thus the kernel is still continuous, strictly positive, symmetric and positive semidefinite. The one-step log cross ratio bound $C\beta S$ is unchanged since the end factors cancel. The Perron eigenfunction is strictly positive and unique up to scale, by positivity of the kernel and compactness. It is invariant under the cuts. The exact facts (F1)–(F4) of $U$ §4.1 and Lemma S1, which use this transfer on a time circle of length $L_+=\max L_j$, hold with this $T_m$. In particular the density on the interlaced slices is the same cyclic product (20) with this normalized kernel, including the same last factor depending only on the even slices. The cross-ratio identity (21) therefore holds as written.

In $U$ Appendix F.3 take the target law $P'$ with this spatial sign, and the **ordinary** matched law of period $P$ of §8.6 for comparison. Use $\ell=\lfloor L_-/C_*\rfloor$, $L_-=\min L_j$, with a fixed $C_*\ge40$ large enough that $40\ell\le Pa$. This permits using one reference even for spatial boxes larger than that reference in physical units. In each enlarged cube of half side $5\ell$ change signs of links by a deterministic primitive of the twist there. This transports the conditional law on the smaller cube to the ordinary kernel at the transported pin. F.3's two inequalities for **every** nonnegative local test follow by S′ applied in this coordinate system. In the step for a cell, conjugate its replacement kernel by the same deterministic change of links, on both its input and output. The conditional outside law given the cube still reads only its boundary. The replacement changes no boundary link and reads the old common list only in the prescribed neighborhood. Thus conditioning the test on the cube commutes with replacement exactly as in Lemma F.4. Proposition F.2 is invoked **only in the ordinary coordinates on the reference**. Returning to the original coordinates after each cell avoids any compatibility requirement between primitives of different cubes. In particular the kernels are independent of the test and the last replaced list is independent of the remote list in the precise sense used to derive (F.7). Lemmas F.4–F.5 now give the same moment inequalities on the twisted target.

For clarity about the scales in this use of the cited induction, the number of cells is at most $N_1=\lceil8(2C_*L_+/L_-)^3\rceil$ for late cutoffs, or use a fixed upper bound for that integer. Work at $t\le\min(\ell,a)$ with $b(t)$ above the threshold of F.4 raised for this $N_1$ and $\log P$. One can take $\epsilon=1$. Use the same $M=2\lceil b^{10N_1+2}(L_+/t)^{1/100}\rceil$, $s=\lfloor t/3\rfloor$, $h=\lfloor s/M\rfloor$ there. All the cells and common lists fit as before since $Mh\le\ell$. If $h<100N_1$ use the one-step estimate. Otherwise the induction for the cap $MK_h$, the exponent bound $1/\theta_2\le M/(8q)$ and the list-size cost of F.4(i)–(iv) depend only on the reference, cell count and scales. For (v) use S′ on the reference, with shell width $t$, giving $\varkappa\le b^{16035}(5\ell/t)^4$. Thus the very same recursion (vi) gives $K_t\le b^{4(10N_1+2)+16030}(L_+/t)^4$. No tuning on a magnetic torus is involved. Choosing $t$ a sufficiently small fixed positive fraction of $a$, at most $\tau a$, and using monotonicity proves the claimed bound.

To see (84) directly, divide the kernel by $\lambda_m^n\Omega(x)\Omega(y)$ with normalized vacuum $\Omega$ and integrate against $\Omega^2dx$. Both marginals of the resulting density are one, so the cross-ratio bound integrated in the other two arguments puts each value between $e^{-C_\tau}$ and $e^{C_\tau}$. Take $y=J_ex$ and integrate. For the gap, at $n=\lceil a\rceil$ subtract $e^{-C_1}$ times projection to the constants. The remainder has norm at most $1-e^{-C_1}$ by its nonnegative kernel and constant row and column sums. Enlarge $C_1$ to be positive if necessary. Taking the logarithm gives (84). $\square$

**Consequence (PROVED).** All 64 twisted partition sums at fixed physical sides have ratios bounded above and below by positive cutoff-independent constants. In a chosen time direction (84) compares any temporal seam to none at fixed magnetic sign. Choose successively the other directions as time to erase every remaining bit, with the residual time-independent spatial representative obtained by link signs. Multiply the finite list of bounds. Theorem 32 gives the same assertion for the penalized or hard laws and hence (81). This is a bound of order one with no useful small constant.


### 12.3 The low spectrum survives a hard cap

**Theorem 34 (PROVED under Theorem 32 and Lemma 11).** At fixed physical spatial sizes, replace the Wilson face weight on **every** spacetime face by its product with $h$ as in §11.1, including a hard constraint. Use the same $\beta$. Write $\widetilde T_m,\widetilde\lambda_m$ for this transfer and its spectral radius. Put $\eta=g c_h$ and $d_a=V_*^{-1}\log[Z_*(0)/Z_*(1)]$. Uniformly in magnetic class,
\[
 \left|a\log(\widetilde\lambda_m/\lambda_m)-a S d_a\right|
                         \le a^{-\eta+o(1)} .                             \tag{85}
\]
Thus differences of vacuum energies between sectors agree up to $o(1)$. At times $n/a$ in a compact subinterval of $(0,\infty)$ the **vacuum-normalized** heat traces in each electric character agree up to absolute error $a^{-\eta+o(1)}$. The statement includes odd times, without assuming the new operator positive semidefinite.

More precisely, in a fixed electric character list the positive eigenvalues of each transfer in decreasing order with multiplicities, padding with zeros. Form the two lists of $x_j=(\lambda_j/\lambda_m)^a$ and $\widetilde x_j=(\widetilde\lambda_j/\widetilde\lambda_m)^a$, normalizing by the respective **full** vacuum. For every physical time $z>0$,
\[
          \sum_j |\widetilde x_j^z-x_j^z|\longrightarrow0 .
                                                                         \tag{86}
\]
For every fixed $R$, all ordered energies $\le R$ on either list differ from their counterparts by $o(1)$, with energies understood as minus logs of the lists before raising to $z$. The absolute energy $-a\log(|\widetilde\lambda|/\widetilde\lambda_m)$ of any negative eigenvalue divided by $\log a$ tends uniformly to infinity. In particular there is a unique vacuum for late cutoffs, with an absolute spectral gap in physical units bounded below by a positive constant depending on the spatial sizes. The assertion about $\log a$ is for fixed $\delta$.

*Proof.* The symmetric kernel with $\sqrt h$ included in the spatial end factors is bounded, nonnegative, measurable and Hilbert–Schmidt. Its temporal factor is invariant under inversion. Site averaging gives the same trace identities as in §12.2 for $n\ge2$, by Hilbert–Schmidt composition, including for Borel weights. The integral is positive by (80) at a fixed positive physical time. The norm is an eigenvalue with a nonnegative eigenfunction, by taking absolute values in the extremal Rayleigh quotient for a compact self-adjoint operator with nonnegative kernel. Averaging the eigenfunction over the cuts gives a nonzero neutral one. We do not assume simplicity yet.

We need a longer time than used in (74). In (79) at $s=1$ the bound for one face uses only an embedded cube and the fixed reference. It is independent of the upper sizes of the target. For $c a\le n\le 2a^2$ one has $Sn=O(a^5)$, so (80) costs at most $O(Sn)a^{-8+o(1)}=o(1)$ before taking logs. Accordingly
\[
 \left|\log\frac{\widetilde Z_{m,e}(n)}{Z_{m,e}(n)}-n S d_a\right|
                   \le (n/a)a^{-\eta+o(1)}.                            \tag{87}
\]
This use of (80) would not be justified at an arbitrarily large time for a fixed cutoff.

Use zero temporal seam and even times $n_0\in[a,a+2]$, $n_1\in[a^2,a^2+2]$. For either transfer with spectral radius $\Lambda$ and even-power traces $B_n$,
\[
     n_1^{-1}\log(B_{n_1})\ \ge\ \log\Lambda
                 \ \ge\ \frac{\log B_{n_1}-\log B_{n_0}}{n_1-n_0}.
\]
Indeed $B_{n_1}\ge\Lambda^{n_1}$ and $B_{n_1}\le\Lambda^{n_1-n_0} B_{n_0}$. Insert (87) and $0\le\log[Z_{m,0}(n)/\lambda_m^n]\le C_1$ from (84) for both times. Multiplying by $a$, the residual Wilson term costs $O(a^{-1})$ and the two errors cost $a^{-\eta+o(1)}$. Since $\eta<1$ this proves (85).

Now subtract $n$ times the eigenvalue shift from (87) at fixed positive physical times. The result and (84) give the claimed absolute error for each normalized seam trace. Projecting to any character is a signed sum with coefficients of absolute value $1/8$, so gives the same absolute estimate. A relative error in a tiny charged trace is not asserted.

Write $\widetilde M_n$ for the full normalized trace. For even $n$ at a fixed positive physical time,
\[
 \sum_{\widetilde\lambda<0}|\widetilde\lambda/\widetilde\lambda_m|^n
                 \le \widetilde M_n-\widetilde M_{n+1}
                 \le a^{-\eta+o(1)} .
\]
Indeed every summand of the difference is nonnegative. In the Wilson difference use $0\le y\le1$ and $y^n(1-y)\le (C/n)y^{\lfloor n/2\rfloor}$ with (84). Thus each negative eigenvalue costs energy at least $(\eta+o(1))(a/n)\log a$. Take $n/a$ arbitrarily small but fixed. This excludes a finite-energy negative branch even though positivity of the transfer as a quadratic form was lost as a hypothesis.

To prove (86), in any character use even powers with $n/a\to z$. For either list, uniformly for large $a$, $\sum_j x_j^{z/2}\le C_z$ by taking a smaller even power and using the full trace. The same holds for the tilde list. Thus $x_j^{z/2}\le C_z/j$, and the tails of $\sum x_j^{z'}$ for $z'\ge3z/4$ are uniformly summable, also for the other list. Along any subsequence extract both lists coordinatewise in $[0,1]$. Taking all positive integer physical times shows equality of all positive integer power sums of the two limits. They determine an ordered summable nonnegative list. Its first entry is the limit of the $k$th root of its $k$th power sum by the bounds $x_1^k\le\sum x_j^k\le x_1^{k-1}\sum x_j$. Remove one occurrence and iterate, with all zeros forced if the sum vanishes. Hence the two limits coincide. The tail estimate gives (86) and the uniform ordered energy assertion by continuity on $[e^{-R}/2,1]$. In the neutral list the vacuum is present. By (84) every other entry in all eight Wilson lists is bounded away from one. Apply (86) and the negative-eigenvalue estimate to finish. $\square$

A diagonal choice as in §12.1 preserves (86), bounded-window energy agreement and absence of finite-energy negative modes as $d\downarrow0$, by including finitely many energy windows and times in each threshold, or by monotone tail bounds from the integer moments and times $1/k$. This conclusion concerns spectra. There is no construction of an identification of local observables or eigenvectors.


### 12.4 A massless control with an exact finite obstruction

**PROVED.** In compact U(1) the analog of the hard-cap spectral conclusion of Theorem 34 is false, even for the neutral trace with one nonzero magnetic bit. This test does not use an assumption about the U(1) continuum limit.

Use one half flux in the 12-plane and a cap on the absolute principal angle of the signed plaquette strictly below $\pi/3$, with fixed positive width. On every allowed slice the sum of the signed angles on a whole 12-plane, divided by $2\pi$, is in $\mathbb Z+1/2$, since the link contributions telescope in the product and the twist contributes $-1$. The oriented sum on the boundary of any spacetime cube is an integer multiple of $2\pi$ of modulus strictly less than $2\pi$. It vanishes. Summing over a layer makes the half-integer independent of the transverse position and conserved across any allowed transition. This conservation holds also after gauge averaging. The hard transfer is a direct sum on these half-integer labels. Complex conjugation preserves every weight and interchanges the labels $j$ and $-j$, which never coincide. Central cuts preserve the label and commute with conjugation.

There are allowed open sets for large sizes. On a two-torus take the signed angle $\pi/(L_1L_2)$ on every face. The desired unsigned plaquette products then multiply to one. They can be realized by pushing the prescribed factors along a spanning tree of the dual graph, assigning the common link of each leaf and its parent to fix the leaf, until the last face is fixed by the product constraint. Repeat those links in the other directions, using identity transverse links. All inequalities are strict. Thus the compact nonnegative transfer has positive norm. In any label attaining its norm, take an extremal eigenfunction, replace by its modulus in the Rayleigh quotient and average over central cuts. This gives a nonzero nonnegative neutral eigenfunction at the top. Its conjugate copy in the opposite label is independent. In particular for even times $p_m(n)\ge\log2$ by the two equal largest weights. With three nonzero bits the vector of fluxes has the same obstruction, using the product of three plane constructions.

For SU(2) the only exact sign period in (81) in a fixed plane is already prescribed, and transport and multiplication of the small rotations are noncommutative. There is no real additive conservation argument as above. The SU(2) proof of (84) uses the ordinary filling estimates through F.2 and S′. The obstruction to (W4) for U(1) described in §10 is at precisely that stage. The existence of the degree-two invariant in U(1) is a further obstacle to the insertion argument for general tests. The degeneracy just proved contradicts **simplicity in the capped theory**. It does not on its own disprove a statement of equality between two U(1) regulators. The pure-gauge input and the two three-dimensional controls in §10 are unchanged. A massless theory with a unique finite-volume vacuum and level spacing of order inverse side could still pass (84)–(86).


## 13. What the common deletion actually costs

The preceding comparison cancels the bulk term, without evaluating it. The relative-weight idea also gives its leading coefficient for wrong signs. In this section only take $h=1_{[0,\sqrt2]}$, so $f_p=D_p$ in (75). Write $p_*$ for the **untilted** ordinary one-face probability from §8.7. Use $\gamma,\gamma_2$ there. In particular $\gamma<\gamma_2<2\gamma$, using the bounds of Theorem 17.

**Theorem 35 (PROVED under the same inputs as Theorem 32).** Uniformly for fixed physical sizes, twists and their positive sums,
\[
 \begin{split}
   \sup_{0\le u\le1}\left|A_{B,p}(u)/Z_B(u)-p_*\right|
        &\le a^{-\gamma_2+o(1)},\\
 -\log\Pr_B(W=0)&=6V_B\left(p_*+O(a^{-\gamma_2+o(1)})\right).
 \end{split}                                                           \tag{88}
\]
The error in the second line is small **relative to the cost**, and can diverge in absolute value. Equation (74) controls differences on a much smaller scale. In addition, even at $u=0$ the first ratio differs from its ordinary counterpart at zero by at most $a^{-4-\gamma+o(1)}$. At zero its numerator is the weight of configurations with exactly the one specified error. One can further retain the entire exterior in this last comparison of the one-error ensemble with the no-error ensemble, as specified below.

**Local price with a second mark (PROVED).** Put $v=a^{-128}$. Given any fixed $A$ and any $\epsilon>0$, there is a fixed radius $M$ such that for $v\le u\le1$ and $0\le F\le1$ reading only exterior links of $Q_M$ about $q$ and possibly the sector,
\[
       \mathbb E_{B,u} F D_q
         \le u a^{-\gamma+\epsilon}\mathbb E_{B,u} F+a^{-A}.            \tag{89}
\]
For any fixed bound on the distance of two distinct faces we also have $\mathbb E_{B,u}D_pD_q\le u^2 a^{-\gamma_2+\epsilon}+a^{-A}$. Thresholds can depend on both fixed parameters and that distance bound.

To see this, choose a constant $K_0$ with $gK_0>A+2$. In **any fixed** cube the probability of Wilson cost exceeding $K_0$ is at most $a^{-A}$ for late cutoffs. Indeed use S′ from §11.4 on a larger cube to reduce to the ordinary penalized reference, with constant loss. Choose a fixed cell side $2d_j$ large enough to contain the first cube strictly inside the cell. It divides $Pa$ with even quotient for all later cutoffs. Reflect the cost test into every cell as in §11.5. The copies use disjoint faces. With all tests present the numerator is at most $\exp(-\beta K_0\,\#\mathrm{cells})$ and the denominator is at least $\exp(-C V_*\log b_n)$. Taking the root gives the assertion since the cell volume is fixed.

Now fix $\xi>0$ small. For a single marked face take a fixed inner cube with free-boundary cost at least $I-\xi$ on the event, using the cut in (53). For a pair in the stated range take an inner cube containing the pair and all incident cubes, with cost at least $J_2$ on the event by (61). Outside this cube choose enough disjoint annuli of Lemma 5 that, on total cost $\le K_0$, one of them admits an inward extension through its selected surface of cost at most $\xi$. This takes only a fixed larger $M$. Work in the local trivialization. At any candidate radius, the existence of such an extension is a measurable condition on the tangential links by compactness. On those pins the conditional denominator for the interior is at least
\[
                   \exp(-\beta\xi-O_M(\log\beta)).
\]
In fact every modified face in the extension has strictly positive trace with a uniform margin if $\xi<1/4$. Product link balls of radius $\beta^{-2}$ about it still carry weight one from the tilt. The action change is $O_M(\beta^{-2})$, and the Haar volume costs a power of $\beta$. The numerator is at most $u e^{-\beta(I-\xi)}$ or $u^2 e^{-\beta J_2}$, respectively. The counted inner faces are strictly inside the conditioning surface. Multiply by $F$ in the single-face case, integrate and sum over candidate radii, dropping the annulus-selection event once the good pin has been imposed. Take $\xi$ small in terms of $\epsilon$. This gives (89) and the pair assertion. In particular the smallness of the tilt never costs a reciprocal in a repaired denominator.

**Integrating the connected response (PROVED).** For $p\ne q$ write $\pi_p=\mathbb E_{B,u}D_p$. We claim
\[
       \sup_p \sum_{q\ne p}
             |\operatorname{Cov}_{B,u}(D_p,D_q)|/u^2
                                       \le a^{-\gamma_2+o(1)}.          \tag{90}
\]
Take $A=400$ in (89). At distances $\le 3M+10$ use the pair assertion with this now fixed range and the product of (89) at $F=1$. Beyond that range and up to $a^\omega$ use (89) with $F=D_p$ and then with $F=1$. This costs at most $a^{-2\gamma+2\epsilon+4\omega}$ times a fixed constant after division by $u^2$, apart from the negligible tails. Use $\omega=1/k$ with $k$ a large fixed integer. Bin the remaining distances by $a^s\le\mathrm{dist}<a^{s+\omega}$, $s=\omega,2\omega,\ldots,1-\omega$, adding the distances $\ge a$ to a last bin with $s=1$.

In such a bin condition on the exterior at $p$ as in (79), including the sector. The absolute difference of this conditional mean from $\pi_p$ is a function of the surface and the sector, bounded by one, of mean at most $2u a^{-\gamma-4s+o(1)}$. The extra factor two comes from replacing the reference mean by $\pi_p$. This function reads no interior link of $Q_M$ about $q$. Take it as $F$ in (89), as in (65). Thus the bin sum divided by $u^2$ is at most $O(a^{-2\gamma+\epsilon+4\omega+o(1)})+O(a^{4+256-400})$. Choose $\omega$ small using $\gamma_2<2\gamma$ and let $\epsilon$ tend to zero in the limsup. This proves (90).

Differentiate the finite integrals for $u>0$. Since $D_p^2=D_p$,
\[
       \frac{d}{du}\frac{\pi_p}{u}
        =-(\pi_p/u)^2+\sum_{q\ne p}\frac{\operatorname{Cov}_{B,u}(D_p,D_q)}{u^2}.
\]
The $p$-diagonal cancels the singular first-order term exactly. Use (89)–(90) and integrate from one. At one use (79) with $s=1$. This proves the first line of (88) for $u\ge v$.

For the endpoint it is useful to keep the actual one-mark measure. With the original Wilson weight $M_B$ define $d\nu_{p,u}=D_p u^{W-1}dM_B/Z_B(u)$ on $\{D_p=1\}$ and zero elsewhere, interpreting $0^0=1$. Its mass is $A_{B,p}/Z_B$. At $v$ its mass on $W\ge2$ is at most
\[
       v^{-1}\sum_{q\ne p}\mathbb E_{B,v}D_pD_q
              \le v\big(a^{-\gamma_2+o(1)}+O(V_B)a^{-2\gamma+o(1)}\big)
              \le a^{-124+o(1)}
\]
by (89)–(90). Likewise $1-Z_B(0)/Z_B(v)\le\mathbb E_{B,v} W\le a^{-124+o(1)}$ by (89). On $[0,v]$ the unnormalized measures increase and the normalizations lie between these two endpoint values. Therefore both the probability measures and the one-mark measures differ from their values at $v$ by at most $O(a^{-124+o(1)})$ in total variation. This completes the first line and the comparison to the ordinary one-mark ratio at zero. Integrating the first line and summing proves (88).

Finally (79) divided by $v$ tests $\nu_{p,v}$ on **all** exterior functions of absolute value at most one against the unmarked law times $m_{*,v}/v$. Transfer to zero by the total variation bounds just proved. The masses at zero are $p_*(1+o(1))$ by (88). Normalizing and using the constant function for the discrepancy of masses gives
\[
 \left\|{\cal L}_B(\mathcal E_p\mid D_p=1,W=1)
        -{\cal L}_B(\mathcal E_p\mid W=0)\right\|_{\rm TV}
                              \le a^{-4s+o(1)},\qquad 0<s\le1.           \tag{91}
\]
Both conditioning events are exponentially rare. In particular absolute accuracy for the original joint law, even of the quality in (63), could not justify (91). $\square$


## 14. A shrinking cap with a specified price

The diagonal choice after (83) can be replaced by a rule on the actual stage data. This also covers a range of increasing physical sizes without estimating a spectral gap on them. Return to $n$ for the cutoff index, $b=b_n$ and $a=d_n$. Put
\[
 j=\min\{i:\log d_i\ge b^{2/3}\},\qquad
 B_n^\circ=b^{31/32}+\sum_{i=j}^{n-1}\log(4C_i),\qquad
 d_{\rm cap}=\sqrt{256 B_n^\circ/b}.
                                                                         \tag{92}
\]
Here $C_i$ is the primary bound before the relaxation in (51) on our chosen run, using the stage upper bound in §8.6(4). Write $B^\circ=B_n^\circ$. This is a rule in terms of those prices, not a numerical claim about an accessible cutoff.

**Theorem 36 (PROVED from the same estimates as Theorem 32).** We have $B^\circ=o(b)$ and $d_{\rm cap}\to0$. Use any $h$ equal to one below $d_{\rm cap}$ and in $[0,1]$ elsewhere, common to all faces. On every target with sides at least $r_0a$ and volume $V_B\le a^5$, uniformly for $0\le u\le1$,
\[
 \left|\log\frac{Z_B(u)}{Z_B(1)}
   -\frac{V_B}{V_*}\log\frac{Z_*(u)}{Z_*(1)}\right|
                       \le \frac{V_B}{a^4}\, e^{-B^\circ}.              \tag{93}
\]
In particular the neutral cube comparison holds with absolute error tending to zero even for physical sides up to $\exp(B^\circ/8)$. All plaquettes in (81) can be required to have chord at most $d_{\rm cap}$. At bounded physical sizes (85) and the heat trace comparison hold with an $O(e^{-B^\circ})$ error. Equations (86) and the bounded-energy conclusion follow. The negative-eigenvalue conclusion uses $B^\circ$ in place of $\log a$.

*Proof.* The calendar gives $\log d_j=b^{2/3}+o(b^{2/3})$ and §8.6(4) gives the asserted sublinear price. In particular $d_{\rm cap}/\tau_n\to\infty$. At any affected face the single due in each frame is $\ge d_{\rm cap}^2/3$ eventually, by $r^2/2-c_{\rm lin}\tau r$ with $r\ge d_{\rm cap}$. The cardinality payment uses $H^{-1}$ of this price budget as in (53). At $\beta\ge b/2$ the remaining payment is at least $(1-H^{-1})(256/6)B^\circ$. The logarithm of the cost of the vacuum allowance, the rooted count and all the overhead in the geometric sum of §11.2 is $o(B^\circ)$, since $H=b^{o(1)}$. Thus (76) holds with $e^{-30B^\circ}$ in place of $a^{-g c_h+o(1)}$. The entire stability loss in (77) is at most $\exp(4\,\mathrm{glint}\,B^\circ)$. This also permits stopping at an earlier level than $j$ for the separate proof of S′. The top changes in §11.4 are uniform since the added action still vanishes throughout the clean charts, on the identity balls and below $\tau_n$, and is at most $128\log a$ per face for $u\ge v$.

In §8.5 for $s=1$ stop at precisely $j$ in (92). The local radius and inward loss there are at most $a\,\mathrm{poly}(b)/d_j=o(a)$. Even after all volume and $1/u$ factors the additive errors at these steps are at most $\exp(-c b^{4/3})$ since $b_j\ge g b^{2/3}$. The accumulated multiplier on the nonscalar part is bounded by
\[
            (d_j/a)^4\prod_{i=j}^{n-1}4C_i
                    \le a^{-4}\exp(B^\circ+o(B^\circ)).
\]
After the polynomial loss of Lemma 8 and the fixed comparison constant for the embedded cube, the right side of (79) is therefore at most $u a^{-4}\exp(-20 B^\circ)$. On the omitted interval the endpoint cost is $O(V_B)b^C a^{-8}$ by the argument of (80), small uniformly at the stated volumes. Since $B^\circ=o(\log a)$ this is negligible on the scale of (93). The derivative integration gives (93). On a physical cube of side $\le\exp(B^\circ/8)$ and at twice its time length the volume bound holds eventually, and the right side is $O(e^{-B^\circ/2})$. In §12.3 the longer even time of order $a^2$ may make the volume a fixed constant times $a^5$. The same proof allows any such constant, since $O(a^5)b^C a^{-8}\to0$. The proof of (85)–(86) now goes through, using $a^{-1}=o(e^{-B^\circ})$. $\square$

**Why this still leaves a strong-field problem.** At the top $b d_{\rm cap}^2=256B^\circ\to\infty$. A block filling a fixed physical region contains far too many small plaquettes for an estimate by summing their absolute angles. For example, even a single square loop can have order-one holonomy in fields with all chords $O(a^{-2})$. Take a periodic circle-valued connection with links in direction 2 equal to $\exp(i a^{-1}\sin(2\pi x_1/a))$ and all other links identity, spatial side $a$ and the circle embedded in SU(2). A rectangle from $x_1=0$ to $\lfloor a/4\rfloor$ of height $\lfloor a/2\rfloor$ has angle tending to $1/2$ by telescoping. Every plaquette chord is $\le2\pi/a^2$. The cap allows even this coherent accumulation. Control of typical blocked holonomies and their joint law is still needed.


## 15. Which coarse fields survive the cap?

Here is a separate classical transfer of the collar idea of §6.2 of the paper. It uses no result of $R$ or $U$. It gives a local converse to the observation at the end of §14 and an obstruction for U(1).

**Theorem 37 (PROVED).** Subdivide every link of a four-dimensional periodic cubical lattice of sides at least three into $l$ links, $l\ge l_0$ absolute. Prescribe **arbitrary** coarse SU(2) links $V$, closed signs $t$, and any closed fine signs $t'$ whose sum mod two across each subdivided coarse square $P$ is $t_P$. Such $t'$ exist. One can choose fine links $U$ with exactly the prescribed ordered products along every coarse link and, on **each** coarse $k$-cell $Q$, $2\le k\le4$,
\[
 \max_{p\subset Q} |1-(-1)^{t'_p}U_p|
      \le C l^{-2}\max_{P\subset Q}|1-(-1)^{t_P}V_P| .                  \tag{94}
\]
Here $p$ denotes a fine face, $P$ a coarse face. The constants do not depend on the lattice, the twist or the data. The signed fine action without $\beta$ is at most $C'$ times the signed coarse action. The construction on each closed cell can use just the data there, with common choices on shared cells. In particular all prescribed coarse holonomies are possible under the cap once $2C/l^2<d_{\rm cap}$. They need not be typical.

*Proof.* A coordinate map from the fine to the coarse circle collapses all but the last edge of each group of $l$ edges and maps that last edge to the coarse edge. Pull back the coarse sign by the product of these maps, giving zero on degenerate faces. Each coarse face receives its bit once, and the cube coboundary is zero by cancellation on degenerate cubes. For the assertion about arbitrary $t'$ work successively up the cell dimensions. Assign the coarse product to the last link of each subdivided coarse edge and set the others to one. On any single higher cell use a primitive of $t'$ there to absorb its signs in the links. This is possible by integrating the closed cochain on a contractible cube, or by sweeping the cube one coordinate at a time onto a face and continuing by induction. Do this change on the already assigned boundary as well, and undo it throughout the cell after filling. Adjacent fillings therefore agree **exactly** on all assigned links.

On a square the ordinary boundary holonomy after this change is the signed coarse holonomy $W$ at the starting corner. Take a shortest log $A$ with $e^A=W$, $|A|\le(\pi/2)|1-W|$. A trial has horizontal links one and upward links $\exp(i A/l^2)$ in column $i=0,\ldots,l$ (here $i$ is an integer). Every face has holonomy $\exp(A/l^2)$ in the chosen orientation. The boundary word is $W$. Two systems of links on a cycle with the same based product differ by a vertex gauge equal to identity at the starting vertex, by solving for the gauges in order. Apply this gauge on the boundary, extending it arbitrarily to interior vertices. This proves (94) in dimension two.

Here is the extension used on a $k$-cube for $k=3,4$. Suppose the ordinary fine boundary faces have chord $\le M/l^2$, where $M$ is bounded by an absolute constant. We produce an extension with all chords $\le C M/l^2$. Constants may depend on the fixed upper bound for $M$, including when $M$ is arbitrarily close to zero.

1. On the bottom $(k-1)$-box use the gauge given by ordered coordinate paths from a corner. Every edge in it now has chord $\le (k-1)M/l$. Indeed comparing the two paths ending at its endpoints costs at most $(k-1)l$ swaps of adjacent steps, each a conjugate of a face word. Continue the gauge up all vertical boundary columns by making vertical links identity. On the sides every horizontal link at height $h$ differs from its bottom copy by at most $hM/l^2$ by the vertical strip. Independently give the top face its ordered-path gauge. Thus on the rim of the top face the transition between the gauges changes by at most $C M/l$ per edge.
2. This transition extends to the top face with the same estimate up to a constant. Here are details to ensure uniformity. Rim graph distance is bounded by a constant times ambient lattice distance. For points on distinct nonopposite facets go via their intersection by changing the two normal coordinates while holding the other facet fixed in turn. Opposite facets are separated by $l$ and admit paths of length $O(l)$. A net of mesh $\rho l$ on the rim has at most $C\rho^{-(k-2)}$ vertices for $0<\rho<1$, using every vertex if the mesh is below one. For an absolute small $s>0$ take $\rho$ a small fixed multiple of $s/(1+\sup M)$. The transition image is covered by this many chord balls of radius $s$ in the unit three-sphere. Even the balls of radius $2s$ cannot cover the whole three-sphere, since their total Haar measure is at most $C' s^{3-(k-2)}<1$ for $s$ small. Choose a pole outside those balls. Stereographic coordinates are Lipschitz with a fixed constant on the image, and inverse stereographic projection is globally Lipschitz. Extend each real coordinate $f$ to a vertex $x$ of the top box by $\min_y(f(y)+C M\,|x-y|_1/l)$ over rim vertices, with $C$ large enough. This has the required edge differences and agrees on the rim. Invert the coordinates and multiply the top gauge by this extension of the transition, using the order that agrees with the side gauge. We now have a single boundary gauge in which every link is within $C M/l$ of one. For $M=0$ the transition is constant.
3. Fill inward in this gauge. On the outer half of the cube in sup radius about its center project radially to the boundary, rounding to nearest lattice vertices within each face, with fixed ties. The center may be half-integral. Endpoints of each edge project to vertices within a bounded distance. Join them by short boundary paths, keeping boundary edges themselves and reversing paths under reversal. The projected word of a square fills with a bounded number of boundary faces. Indeed in a bounded neighborhood of the four images the boundary facets encountered are never opposite for large $l$. Move the loop by successive unit clamps to their common intersection and then to a point, as in Lemma 5. Each moved edge sweeps a boundary square or backtracks. This proves that the pulled-back links have logs $B_e$ of norm $\le C M/l$ and face chords $\le C M/l^2$.
4. Multiply the logs by an edge cutoff equal to one at the outer boundary, zero on a neighborhood of the inner edge of the collar, changing by at most $C/l$ between incident edges. Set the remaining links to one. In an oriented square, the ordinary signed sum of the four old logs has norm $\le C(M+M^2)/l^2$ by the product expansion with quadratic error. Extract a common cutoff value from that sum. Variation costs at most $CM/l^2$ and the new product expansion costs $CM^2/l^2$. Since $M$ is bounded, the required $CM/l^2$ follows. Undo the gauge on the boundary by a site transformation extended by identity in the interior. This finishes the extension.

For each successive dimension take $M$ to be the preceding absolute constant times the maximum on the right of (94) before division by $l^2$. It is bounded because chords are at most two and there are just two extensions. A four-cell has $O(l^4)$ fine faces, so squaring (94) and summing over four-cells proves the action estimate by bounded incidence of the coarse faces. Choices can be Borel, for instance take a fixed axis at $-1$ and the first acceptable pole from a countable dense list with separation $s$ in step 2. $\square$

**Counterexample for compact U(1) (PROVED).** No such constant works, even in the trivial sign class. Take a large coarse three-box of side $R$ in the four-torus. On its oriented boundary prescribe all outward face phases $2\pi/(6R^2)$. Their product is one, so boundary links exist by the dual spanning-tree argument of §12.4. Extend the coarse links arbitrarily elsewhere. If (94) held, every fine face would have principal angle strictly below $\pi/3$ in absolute value for $l$ large. Hence the real flux sum out of the subdivided three-box would be zero by cube cancellation. But on each coarse boundary square the corresponding sum of fine angles is of absolute value at most $C'/R^2$ by the **two-cell** bound in (94). It equals the prescribed phase modulo $2\pi$ by the edge products and thus equals it exactly for $R$ large. Summing gives $2\pi$, a contradiction. The failure in the extension is the circle-valued transition on a one-dimensional rim, which can wind. This gives a second test, independent of the spectral argument.

**Caution.** This is a cost upper bound for a classical competitor. The same lemma does not bound a conditional partition integral from below on the needed relative scale. That step in the three-dimensional argument required the separate positive comparison.


## 16. A tempting way to use (94) fails even in the constrained law

The loss of information on thin Wilson paths is known in the record. See `drafts/new-tools.md` §2 and `drafts/push/2677.md` §21. A hard cap makes the conditional density vanish on an open set and surrounding links can squeeze the allowed set to arbitrarily small volume. A bound uniform over individual conditional laws by the Wilson argument would be unjustified. Here is a bound for the **whole grid with the rest of the lattice exposed**, on average over those surroundings.

**Theorem 38 (PROVED).** On the reference periodic cube of side $Pa$ with trivial twist, take $\beta\asymp\log a$, $0<d\le1$ with $\beta d^2/\log\beta\to\infty$. Use the Wilson weight times any common Borel $0\le h\le1$ equal to one for $r<d$, even at the hard endpoint. No input of $R$ or $U$ is needed for this assertion. Form a rectangular grid by partitioning each coordinate circle into integer intervals of lengths at least $l$, with at least three intervals per axis. Record the ordered SU(2) products on **all** $M$ straight grid edges. In each reserve a deterministic middle segment of length $k=\lfloor c_0 l\rfloor$ with $c_0$ a sufficiently small fixed constant. Let $Y$ contain all links except those segments. For sufficiently large $l$,
\[
 \left\|{\cal L}(\text{grid},Y)-{\rm Haar}^{\otimes M}
                               \otimes {\cal L}(Y)\right\|_{\rm TV}
 \ \le\ C M\left(\beta^{3/4} e^{-c k/\beta}
                        + e^{-c k\beta d^2}\right).                       \tag{95}
\]
The bound tends to zero for $l/(\beta\log a)\to\infty$. With the inputs of Theorem 36, (95) holds on all target tori of bounded physical sides bounded away from zero in all closed twists and positive mixtures on that sequence, for $d_{\rm cap}\le d\le1$. Include the twist in $Y$ and take $c_0$ sufficiently small in terms of the size range. The exterior in (95) keeps its own law. In particular a test of the grid alone, however nonlinear, cannot distinguish two periods with nonvanishing advantage in this range. The grid may consist of a diverging number of resolved cells even per physical unit.

*Proof, ample room on most of a segment.* No plaquette uses two reserved links. Along one straight segment collinear links cannot occur on one square. Different parallel lines are separated by grid intervals, and the ends near intersections are unreserved. The conditional law on the reserved links given $Y$ therefore factors into one-link laws. After reorienting a link, write its six signed face chords as $|x-s_j|$ for fixed unit quaternions $s_j$ determined by $Y$, using two-sided translation and inversion. Call it good if some $x$ satisfies $|x-s_j|\le d/4$ for all six. This is an event in $Y$ by compactness. A bad link has an actual incident face of chord $>d/4$.

Here is the probability bound on the reference. Tile by closed side-two cells and use the test that some fine face in the cell has chord $>d/4$. In the product of the test on **every** cell, at least a sixteenth of the number of cells in distinct faces must pay cost $d^2/32$ per face. The denominator lower bound from identity balls is $\exp(-C V_*\log\beta)$. Taking the root as in §11.5 shows that the probability for any list of $j$ distinct cells to pass the test is at most $\exp(-c j\beta d^2)$. Here the proof by maximizing the root over subsets applies directly, and $\log\beta=o(\beta d^2)$. Each square fits in at least one cell. At most a fixed number of links can be charged to one such cell. If half a segment is bad, there is therefore a list of at least $c k$ occupied cells among $O(k)$ cells around that segment. Summing over subsets costs $2^{O(k)}$. This gives the second exponential in (95).

For another target compare this event first at $u=v=a^{-128}$ to the ordinary reference by the local surface bound of §11.4. The segment with its incident faces fits inside a contractible cube with a fixed physical collar by the choice of $c_0$. Transfer the nonnegative local test in the trivialization of the signs. The reference chessboard estimate holds for $h_v$ as well. Finally for **any** event the hard probability is at most $Z_B(v)/Z_B(0)$ times its probability at $v$, since the unnormalized integrand only decreased. This costs at most two by (80) and §14. There is no additive error competing with the second exponential.

*The conditional smoothing calculation.* Given a good link, let $s=\sum s_j/|\sum s_j|$. The mean of the $s_j$ is within $d/4$ of the witness $x$, so $|s-x|\le d/2$ and $|\sum s_j|\ge 6(1-d/4)$. Up to a constant the Wilson density is
\[
                      \exp[-\beta |\sum s_j|\,|y-s|^2/2].
\]
The penalty is one on the ball $|y-s|\le r=\beta^{-1/2}$ for sufficiently late cutoffs since $r<d/4$. Haar ball volumes at radius $r$ are comparable to $r^3$ by the three-sphere chart. Integration on this ball and an upper estimate on consecutive dyadic annuli give bounds $c r^3,C r^3$ on the normalizer. Thus the conditional density dominates $c r^{-3}$ on the ball, is bounded by $C r^{-3}$ everywhere, and has $L^2$ norm at most $C r^{-3/2}$. This does not use smoothness of $h$.

For completeness let $P_\mu f=\int R_g f\,d\mu(g)$ on Haar $L^2$, $R_g f(x)=f(xg)$. For a good law and mean-zero $f$, put $D(y)=\|R_y f-f\|_2$. Then
\[
 \|f\|_2^2-\|P_\mu f\|_2^2
    =\tfrac12\iint D(g^{-1}h)^2\,d\mu(g)d\mu(h)
    \ge c\,\mathop{\rm avg}_{|1-y|\le r/2} D(y)^2 .
\]
Indeed restrict $g$ to the half-radius ball about $s$ and take $h=gy$. For $|1-z|\le r/4$, average $D(z)^2\le 2D(w)^2+2D(w^{-1}z)^2$ over $|1-w|\le r/4$. The comparable volumes bound it by a constant times the last average. Every unit quaternion is a product of at most $C/r$ copies of such a $z$ by a shortest great-circle path. Subadditivity and integration over the whole group, where the mean of $D^2$ is $2\|f\|_2^2$, show that the displayed average is at least $c r^2\|f\|_2^2$. Thus each good law contracts the mean-zero norm by a factor at most $e^{-c/\beta}$. The same proof works on the left and under inversion. All other probability laws contract weakly by Jensen's inequality.

For a segment with at least $k/2$ good links one good density supplies the initial $L^2$ norm. Convolve the others on its left and right, using the fixed endpoint transports as translations. The $L^1$ distance to Haar is bounded by the $L^2$ error, at most $C\beta^{3/4}e^{-ck/\beta}$. Conditional on $Y$ these products are independent. Sum the total variation errors by telescoping products and pay one on each exceptional segment. Averaging over $Y$ gives (95). $\square$

**Limit of this obstruction.** For (92) and $l\gg(\log a)^2$, every coarse field is admissible by (94), and the whole grid is nearly Haar by (95). The partition functions in (83) can still differ by factors of order one. A proposal to measure those factors by the law of this grid would need relative accuracy on rarer events or growing observables. In particular neither the positive-partner method nor refinement licenses replacing a normalized angular partition sum by one computed from the limiting raw transports. This argument leaves averaged or smoothed block variables open.


## 17. Scope and open steps after §§1–16

**PROVED restriction on the method.** By contraction of total variation, any common randomized rule using the straight grid alone has output laws at distance at most twice the right side of (95) in two fixed periods. This includes taking all coarse Wilson loops, solving a minimization on that grid and then choosing further loops adaptively from the same links. A separate reading of the twist or of data off the grid is outside this assertion. A different obstruction concerns the *microscopic sign gas*. Its independent counts and current response in §§8–9 do not entail screening. By (82)–(86) the low spectral question survives its complete removal, under the specified inputs. This is why I would keep the relative comparison of §9 of the paper and set aside the identification of the microscopic loops with the charges of its §10. It does not preclude a new defect of an averaged field.

**FAILED as a gap argument.** The scalar in the three-dimensional paper leaves a particular light field and an unsuppressed coupling of a point charge to its constant dual mode. No argument here produces either in pure four dimensions. Positivity cannot turn a lower bound depending on a spatial box into a positive infimum over spatial boxes. Neither controlling the small plaquette angles nor recovering the period answers the question about the spectrum in that period. The ordinary fixed-size Wilson input in (84) is proved using weak scales and can deteriorate without limit as the size grows. In particular (86) is a comparison between regulators even in a world with an eventual massless tower. The tests against matter, the two three-dimensional theories and an antiperiodic circle remain as in §§7 and 10.

**Next physical step (GUESS).** Use (81) with the twist fixed and average over a transverse region of fixed physical width before measuring transport. The first question I would ask is local. On the two parallel time slabs that give the squared trace, can the joint weight of the two **averaged** boundary fields be compared with its value after exchanging one interior patch, keeping exactly the same exterior fields and the same obstruction class? A useful estimate would bound the loss by terms meeting the patch boundary and give a summable dependence on the distance from that boundary. Equations (77) and (79) pay for changing the ultraviolet rule, not for this exchange. In particular the field in (94) provides no entropy estimate. I have no such bound and no numerical improvement to the cold-cube entrance. A proof for an antiperiodic free mode with costs independent of the slab separation would be a warning that the proposed input is too weak.

**First source check before relying on the comparison.** Verify the identities of §11.3 for a general spatial representative, including both real leaves and the common scalar in (78), on the same step for which the output distance is estimated by `ticket`. Then check the initial-level changes to D.6–D.8 of $U$ in §11.4. These are hand applications of source statements, beyond the packaged Wilson history theorem. If either fails, retain §§15–16 on the ordinary periodic cube, the abelian obstructions and the conditional statements with the exact density, mark and surface inputs explicit. The new estimates are not kernel-certified theorems of the supplied release.

**Files and checks through §16.** The first ten cards in `tools/` were accepted by the supplied library reader with the template keys in order. `hard-deletion.md` and `small-curvature-extension.md` are adaptations, as is `marked-gas-division.md`. None of these three claims a result about pure four-dimensional theory on behalf of Goldstein and Guevara. `work/CapComparison.lean` gives six finite implications for §§11–13 alongside `work/DefectResponse.lean` and `work/WilsonComparison.lean`. All are **unrun**. The supplied proof and the November release were not rebuilt. No numerical sampling or claim of an independent proof audit.


## 18. Removing the cap on the other side of (81)

**Aim (ARGUED).** In (81) the adjoint field determines a period, since the cap prevents magnetic defects. Can one remove the cap **in that integral**, even though the six periods will cease to be defined on the nose? This also tests the SO(3) warning at $U$ §4.6, line 753. The experiment in `drafts/push/2684.md` §52.3, (193), sums externally imposed closed twists. I want a single ordinary plaquette action with fluctuating defects and no externally imposed sum. The distinction matters to a possible gap argument based on mixing every boundary field. Global form of the gauge group is part of the question.

**Choice of regulator.** Use independent SO(3) links with the **absolute fundamental trace** weight, not the trace in the three-dimensional representation. Choose measurable lifts to SU(2), reversing links by inversion, and put
\[
 b_p=1_{\{q_p<0\}},\quad D=db,\quad
 d\nu_x=\exp\{-\beta\sum_p(1-|q_p|)-x|D|\}\,d\bar U,\qquad x\ge0.          \tag{96}
\]
Here $d$ is cubical coboundary mod two, $|D|$ counts odd three-cubes, and $\nu_x$ is **unnormalized**. The main target is $x=0$. Zero traces are Haar null, also in the integrals of all products below. We disregard them for identities about lifts. When specifying a positive density for every pin we give a direct prescription below. $D$ is independent of the lifts and is an even graph of dual edges. This is a different graph from the external one in (1).

**The method.** The local subtraction before marking in Goldstein–Guevara §12.7 suggests measuring the class only after filling small *observed* currents. The law after selecting a correction need not admit the site reflections in $U$ Lemma D5. We will do these reflections in (96) with a test at every cell, prove that the selected class has a positive fraction **under that modified law**, and only then use the bound on the coarse density of that class. This order is important. Even an inverse power bound on the exceptional probability under the original law would be useless against a product of an extensive number of tests.

### 18.1 Reading a slice without an assumption on magnetic weights

In this section take even rectangular sides at least four. Let $L$ be the smallest spatial side, $n$ the time period, $V$ the number of sites. On a spatial slice $y$ choose a face set $R_y$ of minimum cardinality with $d_s R_y=d_s b_y$, using only the right hand side for tie breaking. Put
\[
             M(y)=[b_y+R_y]\in H^2(\mathbb T^3;\mathbb F_2).
\]
We identify this space with three bits by coordinate planes. This is measurable on the adjoint slice alone and gauge invariant. Changing lifts adds an exact cochain. Define it arbitrarily on null configurations. The minimum is a minimum length filling of endpoints in the dual three-dimensional lattice.

**Theorem 39 (PROVED, no construction input).** For all $\beta\ge\beta_0$, $x\ge0$, and two different slices $0,h$ with $0<h<n$,
\[
 \Pr_{\nu_x}\{M(0)\ne M(h)\}
       \le C V \exp[-c\beta\min(h,n-h,L)] .                             \tag{97}
\]
In fact each of the two slabs gives its own bound with its thickness in place of the smaller time. No hypothesis that the slices are free of elementary defects is made.

*Proof of the probability input.* Call a face rough when $1-|q|\ge1/18$. Every odd cube has a rough face, by the product of its six signed shortest lifts and the triangle inequality as in §1.4. Uniformly in $x$,
\[
 \Pr_{\nu_x}\{\text{all faces in }F\text{ rough}\}\le e^{-c_0\beta |F|},
 \qquad
 \Pr_{\nu_x}\{D\supset A\}\le e^{-c_1\beta |A|} .                         \tag{98}
\]
Here and below probabilities use the normalized measure. We give details of the reflections since we will need them again. Every term of (96) belongs to a closed unit four-cell. Two opposite planes of sites split the measure given their tangential links into conditionally independent reflected halves. This remains true with a reflected common positive factor in the interiors of larger cells in an even tiling, for cuts on those walls.

The general chessboard inequality used here is as follows. Assign bounded nonnegative tests to closed cells, in coordinates reversed in each odd cell index. The expectation of their product is bounded by the product of their disseminated expectations to power $1/m$, where $m$ is the number of cells and dissemination puts that test on every cell. To see this, add a positive constant to each test and divide each by its disseminated expectation to power $1/m$. Maximize product expectation over assignments from this finite alphabet. By conditional Cauchy–Schwarz both reflected doubles of a maximizer attain the maximum. Among maximizers choose one with most equal neighboring pairs. Across a cut an unequal pair becomes equal in both doubles, and the interior counts average to their original sum. Thus all neighbors agree. The maximum is one. Pass to the limit in the added constant. The argument allows common boundary variables.

For (98) assign each prescribed face to one incident unit cell. In a disseminated test with $j$ specified faces per cell at least $mj/16$ distinct faces are rough. The mass in (96) is at least $\exp(-C V\log\beta)$ by putting every lift in a ball of radius $1/\beta$ at identity, so $D=0$ there. Since $m=V$ and the penalty is nonnegative, the cost after taking the root, for $j\ge1$, is at most $\exp(-\beta j/288+C\log\beta)$. An empty test costs nothing. This proves the first bound. Each face meets four cubes. Choose one witness per cube, allowing $6^{|A|}$ choices, and reduce the exponent to obtain the second. The very same proof gives
\[
       \Pr_{\nu_x}\{D\supset A\}\le \exp[-(c_2\beta+c_2 x)|A|]           \tag{99}
\]
by testing cubes in unit cells, using both their own cost $x$ and one rough face per four distinct odd cubes. For these bounds one may take smaller absolute constants throughout.

*Proof of the topological step.* In the slab $[0,h]$, draw one dual edge across each odd three-cell. A spatial three-cell on an end gives a half-edge ending at its center. Include the spatial dual edges of $R_0$ and $R_h$ on the ends. The graph is even at every vertex, by $dD=0$ in each four-cell and the two equations defining the repairs. For each spatial two-plane direction, sum $db$ on the prism from the plane on one end to its translate on the other. The two boundary repairs add exactly the missing intersections. Thus the difference of the two readings is the spatial winding mod two of this graph. More explicitly for a 12 plane at a fixed integer third coordinate the counted edges are the 3-directed dual edges through that coordinate, including those of the two repairs. No temporal half-edge is counted.

On failure some connected component has nonzero spatial winding, so contains at least $L$ edges. If it reaches both ends, it uses at least $h$ edges from $D$ counting each half-edge once. If it reaches only one end, project its edges from $D$ onto that end, dropping vertical edges and counting mod two. Their boundary equals the boundary of the component's part of the repair. That part can be replaced by this projection without changing the prescribed boundary, even if it overlaps other parts. Minimality implies that the number of repair edges in the component is at most the number from $D$. The same inequality is automatic for a component missing both ends. Thus the component has at least $\min(h,L/2)$ edges from $D$. In the case touching both ends, the same counting of the total size by twice the number from $D$ needs a modification. When it touches both ends we count only a path in $D$ between them. Such a path exists by following a walk between the ends after its last visit to the first and until its first visit to the second. The open slab contains no repair edges.

There are at most $CV C_3^j$ connected edge sets of size $j$ on this bounded degree graph, by a doubled spanning tree walk on its edge adjacency graph. The ends distinguish the repair edges. Sum (98) over the paths just described and over sets with at least half their edges in $D$, starting at the indicated sizes. This gives (97), using either slab. $\square$

**Why this does not yet test a product law.** A measure concentrated on one value of $M$ satisfies (97) just as well. A lower bound on the weights in the unconstrained law at a fixed physical size is a separate question. The rest of this calculation addresses it.


### 18.2 A positive lift with finite range

Fix an exponent $A>10$, for example 20. In §§18–21 use $a\to\infty$, $\beta/\log a\to g>0$, sides at least $r_0a$ and $V\le C a^5$. We use the value of $g$ in §8 when using that construction. Constants in the following choices are fixed before the cutoff varies.

**Construction and elementary estimates (PROVED).** Choose a large integer $k$ and set $D_*=1000(k+1)$. Distances between dual edges or faces for the following rules can be taken between centers in the maximum norm. Group dual edges of $D$ by jumps of at most $D_*$. For a group with at most $k$ edges choose a random two-chain of dual squares bounding it, supported within $10(k+1)$ of the group, uniformly over all such fillings. Different groups use independent choices. On larger groups do nothing. Use $r$ for the primal face cochain of this sum of fillings. The rule also defines $r$ for large groups near small ones. The following facts will be used.

1. Every small group is an even cycle. Split it into components for ordinary vertex adjacency. Each of these lifts into a dual box of side at most $2k+2$ about one edge, for all sufficiently large sides. Collapsing coordinate layers onto one side of this box one at a time sweeps the cycle into squares and eventually a point. This constructs an allowed filling. The sets of available squares of distinct small groups are disjoint. All decisions near one face have fixed finite range, since a search for $k+1$ edges suffices to decide rejection. This includes the joint sampling law on every region, which uses only the groups close enough to affect it. Regions separated by more than twice a sufficiently large fixed range use disjoint random choices conditional on the links. The rules commute in law with translations and signed permutations.
2. Fix $R_k=100(k+1)D_*$ and $J_k=100 R_k+(100(k+1))^{10}$. Call the field good if each group for jumps of at most $J_k$ has at most $k$ edges. Then $c=b+r$ is closed, and its class, denoted $P$, is independent of choices. Two choices differ by closed cochains supported in small boxes, one for each group, so all coordinate periods of their difference vanish by moving the planes away. On each spatial slice the restriction of $r$ has $d_s r=d_s b$. Its periods after addition to $b$ are the corresponding entries of $P$. Below we compare this reading with $M$.
3. Under (98) the failure probability is $\le C V C_k^{k+1}e^{-c_1\beta(k+1)}$ by counting connected sets of $k+1$ edges. Here $C_k$ depends on the jumping distance, not on $a$. Take $k$ large enough that this is $O(a^{-A})$. We enlarge it once below for a smaller **absolute** exponent independent of $k$. Constants in front may depend on $k$.

Set $\epsilon=e^{-B\beta}$ for a large fixed $B$, chosen so that $(1+\epsilon)^{6V}-1=O(a^{-A})$. For an SU(2) field in a closed external class $t$ let $b'_p$ indicate a negative **signed** trace, using zero bit for a zero trace, and use $D=db'$ for the rule above. Define the integral $L_t(x)$ with density in probability Haar
\[
    \exp[-\beta\sum_p(1-|q_p|)-x|D|]\,
                 {\mathbb E}_r\epsilon^{|b'+r|}.                         \tag{100}
\]
The expectation is a product of factors for the disjoint small-group neighborhoods and single-face factors elsewhere. In particular (100) is strictly positive on every field. For fixed $T$, $0\le x\le T\beta$, its negative logarithm is a sum of local terms of fixed range with change $O_{k,B,T}(\beta)$ on changing one link. Indeed a changed bit alters only the bounded number of groups detectable in that range, and each factor for $m$ faces lies in $[\epsilon^m,1]$. On a region with all signed chords small it has just the ordinary Wilson terms away from the boundary. These statements apply also at zeros, using the prescription directly on the signed field. A change of link signs transporting the prescribed signs preserves the signed traces exactly.

For a fixed adjoint field use initially any lifts, with trace bits $b$. Changing lifts by a link bit adds its coboundary almost everywhere. Write $c_V=2^{-3V+3}$ as in (82). Counting lifts gives
\[
 L_t(x)/c_V=\int d\nu_x\,{\mathbb E}_r
 \sum_{e:\ b+r+e\ \mathrm{closed},\ [b+r+e]=[t]}\epsilon^{|e|}.          \tag{101}
\]
There is **one** lift multiplicity $c_V$ per eligible face pattern, already outside the sum. Denote total mass by $Z_x=\nu_x(1)$. For even sides this proves
\[
  L_t(x)/c_V=\nu_x(\mathrm{good},P=[t])+O(a^{-A}) Z_x,\qquad
  \sum_{[t]}L_t(x)/c_V=(1+O(a^{-A}))Z_x .                               \tag{102}
\]
Indeed on good fields the term $e=0$ has exactly that class. All remaining terms together have the indicated bound. At this stage the errors are **absolute in total-mass units**. No lower bound on the weight of an individual nonzero sector is being used.

### 18.3 A constant share for the trivial class after testing every cell

Here is the reflection argument needed for (100). It is independent of any blocking theorem. Partition the even torus into congruent rectangular cells with even counts on each axis, and put a reflected copy of one test $W$ in each cell, in the sense of the chessboard proof above. Allow any cell sizes including sizes growing with $a$. Suppose
\[
                       1\le W\le\exp(o(\beta))                           \tag{103}
\]
uniformly, and $W$ uses only adjoint links strictly inside the cell. Use the normalized law $\widehat\nu$ obtained by multiplying (96) by their product. Write $\widehat\nu= \nu_x/Z_x$ when $W=1$.

**Lemma 12 (PROVED).** The two estimates (98) still hold with smaller absolute positive constants under $\widehat\nu$. Moreover
\[
                      \widehat\nu(\mathrm{good},P=0)\ge c_*>0            \tag{104}
\]
for all late cutoffs, uniformly in $x\ge0$ and the tests with the specified bound. The conclusion also holds with zero replaced by any request to set just a subset of the six bits to zero.

*Proof of sparsity.* Use the chessboard inequality now on the **large cells**, with the product already part of the measure. Conditional independence and reflection at their walls hold exactly. Assign each specified rough face to a cell. On disseminating a specification of $j>0$ faces, at least $mj/16$ distinct faces are tested. By the first bound of (98) in the original law the unmodified probability is at most $\exp(-c_0\beta mj/16)$. The entire density change costs only $\exp(m\,o(\beta))$, including normalization since $W\ge1$. Take the $m$th root. This gives the first estimate with $c_0/32$ and hence the second by the witness argument. Enlarge $k$ to make the failure probability $O(a^{-A})$ also for this exponent. This is the only enlargement required by (103). It precedes the choice of any cell sizes used for the lift.

*Proof of the class bound.* We spell out gluing at one pair of opposite cell walls normal to axis $i$. Conditional on the tangential links on the two walls, the halves, with one reflected to the coordinates of the other, are independent copies. Each half includes its two boundary walls. In each half form the trace cochain $b$ using the same lifts on shared links. We describe three bits $l$ of a half, one for each normal plane $ij$. On the good event the three normal bits of the whole torus will be the sum mod two of the two labels $l$. Also the tangential bits will be readable on the wall itself.

On a wall fill the three-dimensional coboundary of $b$ there by a wall face array $r_w$ determined by this coboundary alone. Here is the rule and why it is possible on the good event. The odd tangential cubes are the intersections of $D$ with the wall. Each ordinary connected dual loop component crossing the wall crosses an even number of times, since it is confined to a proper short coordinate interval. Its crossing points are within $2k+2$ of each other. Group wall points by jumps of size $D_*$. Each group is even. Pair points within each ordinary short cluster if possible, or more precisely choose the first solution by a fixed order with support within $10(k+1)$ of the points. Such a solution exists by pairing points belonging to each short loop component and using coordinate paths in the wall. These dual paths give the required wall faces. This choice is made identically for the two halves. The resulting $b_w+r_w$ is closed.

In a half seek a face array $r_H$ with coboundary the half's odd cubes, equal to $r_w$ on each wall and supported near its **own** odd cubes. For precision allow distance $R_k=100(k+1)D_*$ from those cubes. Use any fixed selection and fallback label on failure. On a good full configuration it exists. Reflect the half to double it. The odd dual edges in this double fold to edges of the half, with the crossing edges at the boundary counted once. An ordinary connected component in the double folds into an ordinary connected set of the original graph, so has at most $2k$ edges. Fill the ordinary components in boxes within $5(k+1)$ of their edges by the sweep above. Restrict the resulting array to the half. Its wall discrepancies from $r_w$ are closed on the wall. Each discrepancy splits into pieces with disjoint, nonadjacent supports by grouping the nearby edges of the original half by jumps $D_*$. Each piece is in a wall box of radius at most $5(k+1)D_*$ near a half edge, and is closed separately.

We use here the following elementary supported primitive fact. A closed face cochain in a three-dimensional box supported away from its boundary admits a link primitive in the box, extended by zero outside. In dual coordinates the cochain is a union of closed paths, and the coordinate sweep fills them in the dual box. Enlarge by two layers if needed. Thus the discrepancies have wall primitives in the enlarged boxes. Extend those primitives by zero on all other links of the half and add their coboundary. This gives the desired $r_H$. All boxes fit the claimed radius. The same wall choices show that the tangential classes are the true ones, since a discrepancy between $r_w$ and the restriction of the full $r$ is also closed and confined to such boxes.

Define $l_j$ by summing $b+r_H$ on a fixed half strip normal to the walls times a full $j$-circle. Use matching strips on both halves. To see that this yields the claimed addition, first modify the **full** $r$ on both walls by the same primitive procedure to agree with $r_w$. This changes no period. On either half, the difference from $r_H$ is closed and zero on the walls. It is supported within distance $2R_k$ of the full defect graph. This is the reason for the extra range $J_k$ in the definition of goodness. Now each difference splits into separately closed pieces, zero on the walls, in proper transverse boxes (diameter at most $(k+2)J_k$). Each piece has zero sum on a normal strip. Indeed the sum is unchanged on moving the strip in a transverse direction by closedness and the zero wall values, and one can move it off the box. This proves the addition formula and handles also a correction touching a wall because of a defect in the *other* half.

Finally suppose a subset of bits has already been set to zero with probability $p$ including goodness. Keep just its tangential requirements, a wall event of probability at least $p$ by the preceding argument. Conditional on the walls the probability that the two three-bit labels match is $\sum_l p_l^2\ge1/8$ by Cauchy–Schwarz. Discard all nongood configurations at unconditional cost $O(a^{-A})$. With probability at least $p/8-O(a^{-A})$ the old bits are zero and so are all the normal ones. Start with the empty subset and run through the four axes. This gives (104), for instance with $c_*=8^{-4}/2$. $\square$

**Point of (104).** Conditional independence was used on the *unlifted* theory. No reflection of a chosen filling or of a measure conditioned on a class is assumed. A lower bound under the original unweighted law alone would give the wrong direction for controlling a product of positive tests.


### 18.4 Transfer of a full product bound to sparse tests

Let $\mu$ be the normalized lift (100) on the reference torus $*$ with trivial class. Use cells as in Lemma 12. In each, in reflected coordinates, let $G_z\ge1$ be the copy of one gauge-invariant test of SU(2) links in an interior **contractible box**, with $\log\sup G_z=o(\beta)$. Suppose the boxes have a margin to the walls larger than twice the fixed range of the rule in §18.2. This is enough to sample the repair data on them independently conditional on the adjoint field. The number of cells is $m$.

**Theorem 40 (PROVED).** With a constant independent of $m$ and any nonempty selection $S$ of cells,
\[
        {\mathbb E}_\mu \prod_{z\in S}G_z
           \le C\left(C\,{\mathbb E}_\mu\prod_{z}G_z\right)^{|S|/m}.     \tag{105}
\]
The constants are bounded once (98), (103) and the volume and range conditions hold at sufficiently late cutoffs. The lift itself need not have reflection positivity.

*Proof.* Given the adjoint links and $r$, ask on one interior box for lifts with prescribed trace bits $r$ there. If impossible use the value 1. Otherwise evaluate $G_z$ on any such lift. This is unambiguous since two choices differ by closed link signs on the box and thus by a site gauge. It is measurable by finite selection. Call the conditional mean over $r$ of this local test $W_z$. It satisfies (103) and is a reflected copy by covariance. On a good field with $P=0$, lifts exist on the whole torus for $e=0$ in (101) and give these very tests simultaneously. Hence
\[
 {\mathbb E}_{\nu_x/Z_x}\prod_z W_z
 \le c_*^{-1}{\mathbb E}_{\nu_x/Z_x}\left[1_{\mathrm{good},P=0}\prod_z W_z\right]
 \le c_*^{-1}\frac{L_0(x)}{c_V Z_x}\,{\mathbb E}_\mu\prod_z G_z .        \tag{106}
\]
The first inequality is Lemma 12 with the entire product, and the second retains just a positive subset of (101). The independence used here is conditional independence of the local random choices. Goodness and $P$ on the good event are functions of the adjoint field.

For a selection $S$, in (101) use the same local tests with prescribed bits $r+e$. Dropping the global solvability test can only increase the sum. For $e$ touching a test box pay at most $e^{o(\beta)}$ per changed face, since the original test is at least one. The boxes are disjoint, so summing over all $e$ costs at most $(1+\epsilon e^{o(\beta)})^{6V}=1+o(1)$. Thus
\[
 {\mathbb E}_\mu\prod_{z\in S}G_z
 \le (1+o(1))\frac{c_V Z_x}{L_0(x)}
                    {\mathbb E}_{\nu_x/Z_x}\prod_{z\in S} W_z .
\]
The ratio is bounded by (104) with no tests and (101). Apply the ordinary chessboard inequality on the right and then (106), using also $L_0(x)/(c_V Z_x)\le (1+\epsilon)^{6V}$. This proves (105). $\square$

**Application to the exact probability input (PROVED).** Suppose a positive Markov chain from this lifted law has the calendar, kernels and symmetries (R1), (R4), (R5) of $U$, and at every lower level (R2), (R3). The *conclusion* (W5) of $U$ D.4 holds on this chain. This implication does not require the assertion that the chain comes from the release.

We give the details. Write $b_i,H_i,Q_i,\tau_i$ as there, $E_p=b_i\min(a_p^2,\tau_i a_p)$ with $a_p$ the SU(2) chord, $V_i=(P d_i)^4$. For this paragraph $P$ in the volume is the reference period. At a lower level (DA3) of Lemma D5 gives a normalized density bound
\[
        \rho_i\le\exp\{C V_i\log b_i-(2Q_i)^{-1}\sum_p E_p\}.             \tag{107}
\]
This part uses just the local budgets and identity balls. The same bound holds at the top with $Q_i$ enlarged by a fixed factor if necessary. Indeed, let $N_-$ count the negative faces in the given lift. For each filling $r$,
\[
 N_-\le |b'+r|+C_k |D|,\qquad
 |D|\le 72\sum_p(1-|q_p|).
\]
The second inequality counts four cubes per rough face. The witness argument also applies when a trace is zero. On positive faces the absolute action is half the squared chord. On a negative face the squared chord is at most four. Thus the exponent paid in (100), before averaging, dominates $c_k\beta\sum a_p^2$ for $B\ge1$. This proves (107) by identity balls, using $Q_i\to\infty$ or increasing its lower bound. In particular this estimate does not assert that the **adjoint** law controls the fundamental chords of an arbitrary lift.

Use D.4's cell side $s$, the shortest backwards product of block sides at least $100Q_i$, so $s\le100Q_i^2$. For a cell $z$ let $M_z$ be the maximum of $E_p$ on its middle (corners at least $s/4$ from its boundary). Take the coarse test
\[
                            1+\exp(M_z/(4Q_i)).
\]
Including the one avoids a zero denominator in the lifted comparison. Pull back by conditional expectation given the top field. By the finite dependence calculation of D.4 step 3, the pullbacks $G_z$ read only links within $4Q_i$ coarse spacings of the middle, have disjoint noise inputs and are gauge invariant by (R5). The margin in fine units eventually exceeds any of our fixed ranges, uniformly at sufficiently late levels. The grid and offsets of D.4 are allowed, and $\log\sup G_z\le\log2+2b_i\tau_i/(4Q_i)=o(\beta)$ uniformly (use $b_i\le b_n$, $H_n=b_n^{o(1)}$). Here and below $n$ as a level denotes the top of the chain. The pulled-back product expectation equals the coarse one. At the top use the same tests with identity pullback.

The middle faces are disjoint, so (107) bounds the full expectation by $2^m\exp(C V_i\log b_i)$ with $m=V_i/s^4$. For thresholds $v_p\ge H_i^{1/4}$ in any prescribed list choose an offset capturing at least a twentieth of their sum in the middles, by averaging the offsets. Keep the largest threshold per occupied middle. Their sum $J$ is at least the original sum divided by $20s^4$ (a middle contains at most $s^4$ faces). Markov's inequality and (105) on the selected cells give an exponent
\[
                    -J/(4Q_i)+C|S|s^4\log b_i\le -J/(8Q_i)
\]
at late levels since $H_i^{1/4}$ dominates $Q_i s^4\log b_i$. Thus (W5) holds with $g_0\ge c Q_i^{-9}$. Where numerical lower constants in $U$ are used, one can enlarge the fixed envelope $Q_i$ in the **conclusion** by an absolute factor. The slow growth condition is unchanged. This proves the needed replacement of (DA5). It loses a fixed constant and uses no unproved comparison between different physical volumes.


## 19. A comparison for the unconstrained local SO(3) action

**Status and inputs.** This section is a written implication. I specify the one-step assumption separately so one can also use the finite results (97), (104) and (105) without accepting the application to the release. Use the matched calendar and original Wilson input of §8.6. Use the spatial one-step facts in §§11.2–11.3 on that calendar, including **both** density identities and the budgets, for a lawful representative with the same listing, permutations, slots and clip in the indicated norm ball and band. More explicitly:

* Its vacuum step is a positive kernel of (R4), (R4′), (R5) of $U$, giving the actual integral of the representative. The output has the local form and budgets (R2)–(R3) when in band. The map and coefficient increment obey the two difference bounds before (77).
* At that very representative a single regular, forced or primary entry has the pushed-density identity (78), with the factor $L^4$ in the budget convention of §8.2 and the estimates there before relaxing the exponent. Use the stated absolute sums also for the two real parts.
* Use $U$'s filling and unmarked deductions, with the replacements below, and the original Wilson conclusions (74), (84) when finally passing from positive traces to Wilson.

These are the analytic inputs, not an assumption about sectors, about reflection positivity of (100), or about large-distance decay. The hand matching in §11 is outside the packaged history theorem. To make the dependency precise I checked the following parts of the source at this point. In $R$ `FullVolume/C/Ribbon` the concrete output `moment` uses `Return.result` on the constant input with this guide's own list. `FullVolume/Orbit/Stardust` gives `gloss`, `writtenN` and `savory` on that input. The latter returns spatial legality, **not** the band. `FullVolume/Table/Aces` `espy` and `Gain/Rate` `ticket` address the observed activities and increment. The missing equality of the scalar cannot be read off from them. It is the second conjunct of `Return.settled` in `AnalyticBridge/VERIFIED_RESET_STEP/Payment` given the early-value identity. `Song/Embassy` `forward` has the actual scalar $R.v$ in its prefactor. The first reattachment in `Mallow/Brisk` `curd` uses `Passage.gathered`, the second `final.slant`. Their multipliers have no leaf parameter. The general-flight data for the two operations are `FullVolume/Glitz/Stem` `stemsY`, `doorsY`, `plantsY` and `footprints`. In `Mallow/Drip` `gust` the derivative of the pool multiplies the **whole** output and the gas derivative multiplies its exponential part. These are exactly the two real identities required as arguments `h1`, `h2` by `Blush/Ribbon` `account`. In particular the two leaves do not have independently adjustable normalizations. `FullVolume/Luna/Gaps` and `Hos` price these expressions on spatial flights. The substitutions in §11.3 are needed, since `gust` itself uses a more specialized input. This is a source-level check of the interfaces, not a Lean instantiation or an independent audit. In the results below the spatial one-step facts just listed remain explicit hypotheses.

### 19.1 Starting (100) in the same space

**Lemma 13 (PROVED).** For fixed $k,B,T$ above and $0\le x\le T\beta$, the change to the starting vacuum on the reference torus in the common activity norm and the cost of marking $1_{\{D_C=1\}}$ at any one specified cube $C$ in the remainder norm are both at most $e^{-c_k\beta}$ for some $c_k>0$. The primary part of the mark is zero.

*Proof.* Relative to the original Wilson weight in the trivial class the new factor is
\[
 \exp(2\beta\sum_{p:b'_p=1}|q_p|-x|D|)\ {\mathbb E}_r\epsilon^{|b'+r|}.
                                                                         \tag{108}
\]
At a negative face all its vertices are flags, and every odd cube touches such a face. All nontrivial terms in (108) can be assigned to the forced packets of §8.3. More precisely, use the one-face terms outside small-group neighborhoods, and inside one such neighborhood take **all** its one-face gains and its averaged mismatch penalty together. Take the odd-cube penalties individually. Assign a term to the packet containing the vertices of the witnessing negative faces (for a group include those of every incident odd cube and all negative faces in the neighborhood). All these vertices belong to one inventory in a contributing product. They lie within a fixed range of each other, while the padding of a flag tends to infinity. If a packet covers one flag and has nonzero weight, every flag in this range belongs to the packet by eligibility. The term and whether to assign it can be decided there. On a raw packet use only terms witnessed there, setting the modified value to zero if the old one is zero. On reserved unused slots keep zero. The supports, eligibility, gauge action and permutations of the slots are preserved, since the uniform choice over fillings is symmetric. The resulting product is (108) exactly, including on products that vanish. The derivative marking the cube uses the unique witnessing packet and multiplies that packet by its indicator. All packets so marked contain the chosen base of the cube for late cutoffs. This gives the same density identity as the force mark of §8.3.

Here the multiplier can be exponentially **large**. One must bound the product, not the multiplier. In each contributing packet let $\mathcal N$ be its negative faces. The due of each is $1+|q_p|-c_{\rm lin}\tau_n a_p$ in the notation of §8.3. After the gain its remaining price is at least $1-|q_p|-2\tau_n$. Also retain the dues of the rough faces witnessing the odd cubes of this packet. They are in this same packet, as each such face is flagged and adjacent for late cutoffs. A rough positive face pays at least $1/18-2\tau_n$. Write $J$ for the union of these rough witnesses with $\mathcal N$, and $m$ for the mismatch count of a particular filling on the packet. The sum of remaining prices on $J$ plus $B m$ is at least
\[
       \sum_{p\in J}(1-|q_p|)+B m-2\tau_n|J|.
\]
If there are $d$ odd cubes assigned here, at most $C_k d$ squares of the filling occur and $d\le4\,\#\{\text{rough witnesses}\}$. Hence $|J|\le m+(C_k+1)d$. The last display is at least $c'_k|J|$ for late cutoffs. This is uniform in the filling, so averaging preserves it. Other dues are nonnegative. Every flag of the inventory not covered by a face of $J$ has a flagged face of chord $>\tau_n$ charged in that inventory, at least $\tau_n^2/4$ by `Extra/WILSON_STARTUP/Ownership` `due_large` in each frame. A face covers at most four vertices. The full price therefore pays $c''_k\tau_n^2$ per vertex and, after halving both payments, a fixed positive amount whenever an alteration or mark is possible. For the old value the same two payments follow from a negative face alone. At a zero trace the rough-face bound still holds. These bounds apply to nonzero individual launch slots since their flag tests include the halo, and all the mentioned distances are fixed.

Sum the two bounds for the difference, using the rooted walk and norm overheads in (53), (76). The per-vertex payment in the exponent is of order $H_n^2$, more than the $O((\log b_n)^8)$ cover cost and the logarithmic counting cost. Its sum absorbs the location of an affected term, the fixed range and the factor $\exp(H_n^{1/5})$ for the vacuum allowance. The unmodified regular part and the startup norm margin `sparkCost` in `FullVolume/Gain/Dance` put the altered data strictly inside the norm ball. The same argument with the forced square-root allowance proves the mark estimate. $\square$

### 19.2 From one lifted reference to arbitrary closed classes

**Lemma 14 (PROVED under the stated one-step inputs).** Write $V_B$ for the target volume, $V_*$ for the reference volume, and $L_{B,t}$ for (100) with this volume explicit. At the same bare coefficient there is an $\eta>0$ (it may be very small) such that
\[
 \left|\log\frac{L_{B,t}(0)}{L_{B,t}(T\beta)}
 -\frac{V_B}{V_*}\log\frac{L_{*,0}(0)}{L_{*,0}(T\beta)}\right|
                         \le (V_B/a^4)a^{-\eta}.                        \tag{109}
\]
The sides need only be $\ge r_0a$. In particular the **lifted** comparison allows odd lengths.

*Proof.* Lemma 13 and (77) give the same bootstrap to the mild band and activity bounds at all needed levels, since $b_n^{31/32}=o(\beta)$. The exact push and the prices for the mark have the inputs of §19. The sparsity needed to divide the gas on this chain follows from (105)–(107), with no prior use of (109). At all lower levels of the ordinary reference the proofs of $U$ Appendices C and D use just the resulting estimates, (R1)–(R5), (R4′) and the filling as in §11.4.

Here are the modifications for the larger range of the top law.

* Use (100) itself as positive density and majorant at the top, with gas 1 for $U$. The bounded log changes established after (100) give (I1), and trivial erasure gives (I6). In D.6 (V1), (V3) there are additional fixed range positive factors, within the $b_n^{53}$ blocks allowed there, and their log changes fit $b_n^{100}$ per changed block. In D9 the input is the tail just proved. In D10 and D12 all factors varying with the clean variables are on their Wilson branch throughout the product of balls. Indeed all faces in the fixed extra neighborhood have chord $\le5\rho_0<\eta_{\rm clean}$ there, with $\rho_0,\eta_{\rm clean}$ as in D.6. No far group can change the local correction there by its finite range. Thus the gradient and Hessian are unchanged. In D.8, Lemma D18, the additional paired factors are short, symmetric under exchange of the copies and constant relative to the Wilson factors on the clean neighborhoods in part (5). The top uses just marks (M2) and the independent exceptional cells, as in §11.4. Consequently D19 and the exchange (I4) have the same proofs. We are using the fixed-$x$ positive factors, never differentiating a discontinuity in the field.
* In $U$ §4.5 use walls of fixed width $w_0$, greater than twice the diameter of any top interaction plus ten. For instance use all links with midpoints in $[R,R+w_0)$ in maximum radius, recording the whole closed list with the indicated endpoint convention. Disjoint such walls in radial order form a Markov chain by factorization of the positive density. The ratio and moment formulas in the proof of S′ are unchanged for arbitrary wall variables. The initial bound for any spacing $t\ge w_0$ follows by comparing two settings of one wall link by link, giving $C b_n w_0(\varrho+w_0)^3$ for outer radius bounded by $\varrho+w_0$. Monotonicity under moving either endpoint outwards uses nonoverlap with the former wall. For overlapping possible radii use **a supremum over all spacings at least $t$** and base radii at least 1 with last starting radius at most $\varrho$. For clarity, when an actual spacing $t'\ge t$ is used in the induction of §4.4 step 6, keep $M,s,h$ computed at $t$. Use first gap $s$, then $M$ gaps $h$, then last gap $t'-s-Mh\ge s$. The two outer factors are bounded by the supremum for $s$ and the middle factors by that for $h$. This avoids comparing overlapping walls. If $h<10w_0$ use the initial estimate only for spacings $\le 100 w_0 M$ or, for a larger spacing, directly with the same bound on **one wall**. In this case $t\le C w_0 M$, so step 6's initial power bound holds with a fixed extra constant. Otherwise the separation of the lists of alternating walls is at least $h/2$ in lattice units. In steps 2–5 take collar spacings using $\lfloor h/2\rfloor$ instead of $h$; the enlarged lists have the same size bound up to a fixed constant since the width is $\le h/10$. In step 6 this only replaces $8M$ by at most $32M$ in the upper estimates and adds fixed constants to the logarithmic bounds. The order bound (iv) has a factor $b$ to spare, (v) has $1/b$, and (vi) uses the unchanged $s$. Raising the late threshold absorbs these constants. This proves the finite comparison at fixed physical wall separations with $\varrho$ chosen as in §8.5, leaving the fixed extra width inside the embedding. Positivity and boundedness give finite suprema even for discontinuous weights. One needs no global transfer matrix for (100).

Now at fixed $x$ put $f=1_{\{D_C=1\}}$ and translate a base to zero. Apply (51), (54) and the exterior procedure of §8.5 to this insertion. With $s=1$ there and $\beta/\log a\to g$, its deviation in the mean conditional on a surface at fixed positive physical distance is at most $a^{-4-c_k g+o(1)}$ in reference $L^1$. Increasing the surface to a list of the fixed width does not affect that estimate. Given the outer wall, trivialize the sign on its enlarged cube. The inner kernel is precisely the one in the lifted reference, since the interaction range fits the wall and the signed traces agree under this transformation. The wall comparison therefore transfers the nonnegative absolute deviation to every target with only a constant loss. This gives a common mean $m(x)$ up to that error on each cube, with equality of the reference means over orientations by symmetry. There are four cubes per site. Since $\partial_x\log L_{B,t}(x)=-\sum_C{\mathbb E}_{B,t,x}1_{\{D_C=1\}}$, integration over $[0,T\beta]$ proves (109), for instance with any sufficiently small $\eta<c_kg$. All losses depend on fixed $k,B,T$. There is no step taking the interval of $x$ to infinity in a fixed comparison. $\square$


## 20. What the six bits weigh

Use even spatial sides in a fixed compact physical range, and first take even $n$, $c a\le n\le 2a^2$. Let $Z^W_{m,e}(n)$ be the **unmodified** SU(2) Wilson integral at the same $\beta$, with action $\beta(1-q_{\rm signed})$, and set
\[
       Z^0_m(n)=\tfrac18\sum_e Z^W_{m,e}(n),\qquad
       \mathcal T_n=\sum_m Z^0_m(n).
\]
Here $m,e$ denote the three spatial and three temporal bits. Put $Z^{\rm abs}(n)=Z_{x=0}$ in (96), so there are no auxiliary variables, penalties or constraints in this partition function.

**Theorem 41 (PROVED as an implication with the inputs of §19).** There are $\eta>0$ and a number $p_a$ independent of the target volume and shape such that
\[
 \left|\log Z^{\rm abs}(n)-V p_a-\log\mathcal T_n\right|
                          \le C(n/a)a^{-\eta}.                           \tag{110}
\]
At bounded physical time, even or odd, the estimate holds and
\[
 \Pr_{\nu_0}\{\mathrm{good},\ P=(m,e)\}
        =\frac{Z^W_{m,e}(n)}{\sum_{m',e'} Z^W_{m',e'}(n)}+O(a^{-\eta}),
 \qquad
 \Pr_{\nu_0}\{M(y)=m\}=\frac{Z^0_m(n)}{\mathcal T_n}+O(a^{-\eta}).         \tag{111}
\]
All these probabilities have strictly positive lower bounds at fixed physical sides. On these boxes one can simultaneously read all six corrected periods on three-dimensional slices, using the corresponding coordinate directions as time. In particular (111) recovers the neutral thermal reading of the original twisted cube from a single **unconstrained** local law at each time. The claim concerns this particular SO(3) plaquette action. There is no equivalence assertion here for the adjoint character action $\exp(\beta'\operatorname{tr}_{\bf3})$.

*Proof, recovery on good fields.* A small group contributes no more than $F_k=10^3 k(30(k+1))^4$ dual faces to $r$, even with the uniform choices. On the good event of §18.2, all contributions from a single $J_k$ group satisfy this same total bound by summing over its edges. Their neighborhoods for different $J_k$ groups are separated by more than $10F_k$ lattice steps for late cutoffs. On a slice, $R_y+r|_y$ is closed. Each ordinary connected component in dual slice edges is closed separately. At least half its edges must belong to $r|_y$, since otherwise toggling it decreases the minimum. If it meets the support belonging to $j\ge2$ groups, a walk of twice its length visiting the groups has at least $10 F_k(j-1)$ steps. Its length is at most $2jF_k$, impossible. For one group it has length at most $2F_k$, too small for a nonzero winding. Thus $M(y)$ is exactly the spatial part of $P$ on good fields. The argument holds in all directions at once. In particular $M$ itself requires none of the auxiliary choices.

*Proof, normalization.* Write $H_t$ for the Wilson integral with all signed traces positive. By counting lifts,
\[
             H_t=c_V\nu_x(D=0,[b]=[t]),\qquad
             H_\Sigma:=\sum_t H_t=c_V\nu_x(D=0).
\]
At $x=T\beta$, choose $T$ large enough that (99) gives probability $O(a^{-A})$ for any defect anywhere, by summing the one-cube bounds. Thus by (101)
\[
 H_t\le L_t(T\beta)\le H_t+O(a^{-A})H_\Sigma .
\]
Write $d_a=V_*^{-1}\log(H_{*,0}/Z^W_{*,0})$ and
\[
              q_a=V_*^{-1}\log[L_{*,0}(0)/L_{*,0}(T\beta)],
            \qquad p_a=3\log 2+d_a+q_a .
\]
By (87) $H_t=e^{Vd_a+O((n/a)a^{-\eta})} Z^W_t$ after decreasing $\eta$ if needed. By (109) the same formula with $q_a$ compares $L_t(0)$ with $L_t(T\beta)$. Sum before using any sector lower bound. Equation (102) gives
\[
 c_V Z^{\rm abs}(n)
    =e^{V(q_a+d_a)+O((n/a)a^{-\eta})}\sum_t Z^W_t(n).
\]
As $c_V=2^{-3V+3}$ and $\sum_t Z^W_t=8\mathcal T_n$, this is (110), including its constant per torus. The two factors of eight cancel. At bounded physical time, divide (102) and its sector version by the total. This gives (111) in view of the slice result. Lemma 11 and the successive changes of the time axis after (84) give the positive lower bounds. No smallness in (84) is required.

*Odd times (PROVED).* Here we only require $n/a$ in a fixed compact subinterval of $(0,\infty)$. We detail the step since an odd torus need not admit the disseminations of (98). For $x=0,T\beta$ a specified connected pattern of $k+1$ defect cubes for jumps $J_k$ has bounded diameter. Center a cut into two time cylinders of lengths $(n-1)/2,(n+1)/2$ so the test lies strictly inside the first one. For a one-cube test use the same construction. Split tangential weights equally on the ends. By conditional integration and Cauchy–Schwarz,
\[
 \nu_x^{(n)}(\text{test})
 \le [Z_x(n-1)Z_x(n+1)]^{1/2}
           \Pr_{\nu_x^{(n-1)}}(\text{test})^{1/2}.                      \tag{112}
\]
The first reflected double has two tests, of which one was dropped. Take $k,B,T$ at the outset for twice the exponent $A+10$ when needed, so that the union bounds still cost $O(a^{-A})$ after the square root. This applies to nongood fields at $0$ and the occurrence of any defect at $T\beta$.

For clarity the even geometric means in (112) are controlled without knowing the odd partition sum. Put $S=V/n$, $\lambda=\max_m\lambda_m$ in (84). Then
\[
                 \lambda^l\le\mathcal T_l\le C\lambda^l                 \tag{113}
\]
at bounded positive physical times for **every** parity, by the neutral vacuum and the full trace bound. For the even neighbors, (110) and the high-penalty comparison give $Z_0(l)\le C e^{lSp_a}\lambda^l$ and $Z_{T\beta}(l)\le C e^{lS(3\log2+d_a)}\lambda^l$. By (87) the latter scale at $n$ is comparable to $H_\Sigma(n)/c_V$. Hence the odd high-penalty exception is $O(a^{-A})H_\Sigma(n)/c_V$ and the high-penalty comparison follows again. At zero the odd exception is at most $O(a^{-A})e^{nSp_a}\lambda^n$. In (101) the nonzero $e$ terms on the odd torus are at most $O(a^{-A}) Z_0(n)$ in total. Thus the difference between $\sum_t L_t(0)/c_V$ and $Z_0(n)$ is bounded by this last error plus the odd exception. The lifted comparison (109), the high-penalty comparison and (87) already place the former sum at $e^{nSp_a}\mathcal T_n(1+O(a^{-\eta}))$. Absorb the $O(a^{-A})Z_0(n)$ term and use (113). This proves both odd assertions. $\square$

**Corollary 42 (PROVED under the same inputs).** At fixed positive physical spatial sizes, let $K_h^{\rm abs}$ be the supremum log cross ratio of the $h$-step transfer of (96) at $x=0$, on its complete SO(3) spatial slices. For $h/a$ in a fixed compact subinterval of $(0,\infty)$,
\[
                      K_h^{\rm abs}\ge c\beta a-O(\log a).               \tag{114}
\]
This contrasts with (84) on the simply connected cover at those sizes. It establishes a version of the SO(3) failure suggested in $U$ §4.6 for a local plaquette theory without any closedness constraint.

*Proof.* Use a torus of length $2h$. Its two-slice density relative to product Haar is proportional to $K(y,z)^2$ with $K$ the positive symmetric kernel at time $h$. For its density relative to the product of its marginals the log cross ratio is bounded by $2K_h^{\rm abs}$. Integrating the four-point inequality in the other two arguments gives a lower bound $e^{-2K_h^{\rm abs}}$ on that density. Two distinct magnetic readings have product probability bounded below by (111) and joint probability at most (97). This proves (114). In fact even a lower bound holding just after the three-bit readings would have to lose this much. $\square$

**Interpretation.** A mechanism trying to establish uniform mixing of all complete pins simultaneously for both global forms from the local Lie algebra or a short-range monopole gas has a counterexample here, subject to the specified SU(2) inputs. This is compatible with a mass gap on $\mathbb R^4$ for both. Rapid loss of the information on a torus about *which bundle* is not a necessary condition for that gap. In particular the exponential in (97) cannot be read as an exponentially small splitting of the eight lowest energies. The energies of the different magnetic vacua need not agree.


## 21. The magnetic blocks of the transfer

**Theorem 43 (PROVED, finite part independent of the construction).** Let $A$ be the symmetric one-step transfer of the unconstrained action (96) at $x=0$ on SO(3) spatial fields. Let $P_m$ multiply by $1_{\{M=m\}}$, and $A_m=P_m A P_m$ on its range. There is no multiplicity inserted in $A$. At even spatial sides and even time $n\ge4$, $\beta\ge\beta_0$, one has
\[
 \begin{split}
 0\le \operatorname{Tr}(P_m A^n)-\operatorname{Tr}A_m^n
 &\le C n V e^{-c\beta\min(L,n-1)}\operatorname{Tr} A^n,\\
 \left\|A^h-\sum_m P_m A^h P_m\right\|_{\rm HS}^2
 &\le C V' e^{-c\beta\min(L,h)}\operatorname{Tr} A^{2h},
       \qquad V'=2hS,\quad h\ge2.                                      \tag{115}
 \end{split}
\]
The second bound holds also with $\sum_m A_m^h$ in place of the diagonal part, at cost of a factor $2h$ and a change of the absolute constant. All three estimates hold for **any** choice of half-trace lifts and require no one-step positivity as a quadratic form.

*Proof.* Take the same gauge-averaged temporal convolution and square-root spatial end weights as in §12.2, now with (96). The kernel is real, symmetric, strictly positive and bounded. Trace products of length at least two are the integrated densities by Fubini and Hilbert–Schmidt composition. The trace with a single projection tests the initial slice, the compressed trace tests *every* slice. A lost configuration must have two consecutive readings different. For each such pair use the **complementary** slab of $n-1$ steps in the proof of (97), then sum over the $n$ pairs. This proves the first bound even when an elementary one-step change could have been cheap taken by itself. Squaring the off-diagonal kernels and integrating gives the unnormalized mass with different opposite readings. For the variant, $0\le\sum_m A_m^h(y,z)\le A^h(y,z)$ pointwise. The squared difference is bounded by the difference times $A^h(y,z)$, so the same loop argument with a possible change in the first half applies. $\square$

**Spectral consequence (PROVED under §19).** At any fixed physical spatial sides along the even refinement, the ordered positive finite-energy spectrum of $A_m$, with its vacuum energy measured from the top of $A$, agrees to $o(1)$ with the neutral Wilson spectrum in magnetic class $m$ measured from $\lambda=\max_j\lambda_j$. The full ordered spectrum of $A$ agrees in this sense with the union of those eight lists. These assertions include multiplicities in the sense of (86). Negative eigenvalues of either $A$ or $A_m$ have absolute energies growing faster than $\log a$. For every $m$, at least one level has bounded energy and within that block the second is a fixed positive physical energy above the first, uniformly in cutoff at fixed sizes. No gap **between** the eight vacuum energies is asserted.

*Proof.* Let $\Lambda=\|A\|$. Use (110) at even $n_0\in[a,a+2]$, $n_1\in[a^2,a^2+2]$ and (113), which also holds for all $l\ge a$ by (84). The two-power bound in §12.3 gives
\[
          |a\log(\Lambda/\lambda)-aSp_a|\le C a^{-\eta}                 \tag{116}
\]
taking $\eta<1$. The kernel's pointwise positivity ensures that $\Lambda$ is an eigenvalue. Now (110), (111), (113) and (115) give at bounded positive physical times
\[
 \begin{split}
 \operatorname{Tr}(A/\Lambda)^n&=\mathcal T_n/\lambda^n+O(a^{-\eta}),\\
 \operatorname{Tr}(A_m/\Lambda)^n&= Z_m^0(n)/\lambda^n+O(a^{-\eta}).
 \end{split}                                                            \tag{117}
\]
For the second identity one must justify the use of (115) at odd times. In the odd loop a lost configuration has at least two different readings. On good fields these all agree by the first part of Theorem 41. Thus the odd loss divided by the total is $O(a^{-A})$ by (112), which suffices. Equivalently one can use the same good-event estimate also for even times in (117).

All normalized absolute eigenvalues are at most one. Subtract the next odd trace from an even one for either operator in (117). Each negative eigenvalue with normalized modulus $u$ contributes at least $u^n$ to this nonnegative difference. On the Wilson side the sum changes by $O(1/n)$ using the half-time trace and $y^n(1-y)\le (C/n)y^{\lfloor n/2\rfloor}$ for $0\le y\le1$. Taking $n/a$ successively arbitrarily small but fixed gives the negative-energy assertion as in §12.3. For the lists $x_j$ of positive normalized eigenvalues raised to $a$, their sums of powers $z/2$ are uniformly bounded at each $z>0$ by smaller even powers and (117). Apply the power-sum argument of (86) to each pair of lists in (117). It gives $\sum_j|x_j^z-\widetilde x_j^z|\to0$ and agreement on every bounded energy window in the ordered sense there. Finally $(\lambda_m/\lambda)^a$ is bounded below since $Z_m^0(n)/\mathcal T_n$ is bounded below at $n\sim a$ and $Z_m^0(n)\le C\lambda_m^n$. The second level bound follows from (84) since the unique Wilson vacuum is neutral. This proves the result.

There is an additional conclusion about the states, beyond convergence of eigenvalue lists. On every fixed positive physical time interval away from zero, the norm of the difference between $(A/\Lambda)^h$ and the direct sum of $(A_m/\Lambda)^h$ is $O(e^{-c'\beta a})$ by (115), (117). Therefore if a unit eigenvector of the former has eigenvalue $y$ separated by $s>0$ from the spectrum of one of the latter blocks then $\|P_m v\|\le O(e^{-c'\beta a})/s$. Apply the lower bound $s$ for the norm of the shifted block on this vector's projection. There is no assertion that eigenvectors of nearly coincident levels choose a single class. An independent check on the direction of this comparison is that $A^h$ has all the paths of the compressed kernel plus the paths visiting another class. The small error comes from the periodic cost of these extra paths, without a small bound on the supremum over endpoints.

**A distinction for the original cube.** For $m=(1,1,1)$, (117) gives
\[
 p_m(n)=2\log\operatorname{Tr}A_m^n-\log\operatorname{Tr}A_m^{2n}
                         +O(a^{-\eta}) .                                \tag{118}
\]
Taking the full adjoint trace in its place would retain the other magnetic vacua. This does not show $p_m(n)<0.89$ or even that it stays small. It shows what survives in a specific local positive theory with all the microscopic currents allowed, and how small the communication between its magnetic readings is. A proof of rapid communication across those readings would have predicted the wrong answer.


## 22. An analytic action with positive transfer

**Reason for the change.** A positive integral kernel need not be a positive operator. The absolute value in (96) also gives a corner. Both issues can be removed. There is a useful normalization detail if the regular mark is to start with zero degree-four projection.

Write $t_\beta$ for the unique positive solution of $t_\beta\tanh t_\beta=\beta$. In this section $t$ in a plaquette formula denotes $t_\beta$, and $\alpha$ denotes a closed twist. Use the single SO(3) weight
\[
 w_\beta(q)=\frac{\cosh(tq)}{\cosh t},\qquad
 F(s)=\log w_\beta(s)+\beta(1-s),\quad 0\le s\le1.                      \tag{119}
\]
This is the independently sign-averaged Wilson weight, with the value at the identity divided out. For lifts of the adjoint links, summing the unconstrained face bits $\sigma_p$ with weights $\exp(t(-1)^{\sigma_p}q_p)/(2\cosh t)$ gives exactly (119). In particular $d\sigma$ can fluctuate. No choice of lifts enters the resulting action.

**Theorem 44.** The following assertions have different inputs.

* **PROVED.** The model (119) is analytic, with a positive semidefinite symmetric transfer, also after compression by the projections of §21. Theorems 39, 40, Lemma 12 and (115) hold with this replacement under their respective finite hypotheses. This includes the error for replacing transfer powers by powers of the compressions.
* **PROVED as an implication under §19.** On the common selection of §8.6 with the slow calendar as specified below, (110)–(118) hold for (119), with its own constant per site in (110) and (116), and possibly a smaller $\eta>0$. The Wilson quantities on the right still use $\beta$. Thus the failure of uniform comparison of all complete pins in (114) occurs even with analytic weights and positive transfer. It is exhibited by a test with eight possible answers on a single time slice.

*Proof of the finite assertions.* Monotonicity and the endpoint limits give existence and uniqueness of $t$. We have $\beta\le t\le 2\beta$ for large $\beta$ and $t-\beta=2t/(e^{2t}+1)$. Analyticity on the quotient follows by evenness. On the cover $q^{2j}$ is the normalized character of the $2j$-fold tensor power of the defining representation, which descends to the quotient. Its kernel on differences of links is a Gram kernel of matrices. The absolutely convergent expansion of the cosh has nonnegative coefficients. Hence the product convolution on temporal plaquettes is positive semidefinite. Averaging over temporal links gives the orthogonal site gauge projection commuting with this convolution by centrality. Multiplication on both sides by the square root of the spatial weight preserves positivity, as does compression.

The identity
\[
 F(s)=\log(1+e^{-2ts})-\log(1+e^{-2t})-(t-\beta)(1-s)
\]
gives $F(1)=F'(1)=0$, $0\le F\le\log 2$ by convexity and this formula. Interpolate from (96) by the extra factor $\exp(z\sum_p F(|q_p|))$, $0\le z\le1$, using the same factor in (100). In (98), (99), the full dissemination costs at most $6V\log2$ in the exponent, absorbed after the unit cell root. All wall factorizations are preserved. The lift counting, class comparison and sparse selection in (101)–(106) use just these facts. In (107) there is the same additive loss $6V\log 2$ and no decrease of the mass of the identity balls. Thus the finite results hold uniformly throughout this interpolation, apart from operator positivity, asserted here only at $z=1,x=0$. $\square$

### 22.1 Cost of the smooth change

**Local estimate (PROVED).** Take $x=0$ in the interpolated lift. With the prices of §19 and the explicit address choice below, the additional starting vacuum cost and the full cost (50) of marking $F(|q_p|)$ at one face are at most $\exp(-c\beta)$ for a fixed $c>0$. This mark starts with zero primary and zero scalar.

On $1/2\le s\le1$, $F$ and its derivatives through any order $j$ have bounds
\[
              C^{j+1}(j+1)!(1+\beta)^{j+1}e^{-\beta}.
\]
For example, expand the logarithm in powers of $e^{-2ts}$ and bound the differentiated series using $\sum_{l\ge1}l^j e^{-(l-1)}\le C^{j+1}j!$. Include the affine term using the bound on $t-\beta$. Use the freedom in §8.6(1) to include the differentiation order and direction power of the current stage, with their fixed stage constants, in the sum inside the exponential post-cost. In the notation of $U$ (R1) these can then be bounded by the same slow envelope $Q$ as the stage data. In particular if $j$ is that order and $l$ the power, $(1+j)(1+l+\log(1+\beta)+\log(1+j))=o(\beta)$. Only this latter rate is needed here. This is a simultaneous choice of calendar with the unmodified construction.

For the vacuum give each of the four vertices of a square a regular entry $-zF(|q_p|)/4$ with support its four vertices. The additive entries enter with a minus sign by $R$ `RG/History.lean` 167–170. They contribute just when the four vertices are healthy. On a healthy square $q_p\ge1-\tau_n^2/2>1/2$ throughout the allowed configurations, with an open neighborhood for smoothness. Each left direction at these links has norm at most $\tau_n C^l$. Differentiating a four-link trace $j$ times costs at most $C^{j+1}$ times the product of the direction bounds, by successively inserting matrices at the factors or their inverses. The partitions in the chain rule cost at most $(j+1)^{j+1}$. Thus the full regular derivative budget is $e^{-\beta+o(\beta)}$, including the order-zero term. A bounded number of supports per site, the cover and the reciprocal regular allowance $b_n^{11/10}$ preserve this exponent. Locality, gauge invariance and global Borel measurability hold even at the corner of $F(|q|)$. Only its healthy germ is differentiated.

There are two vanishing tests. Since $1-q$ is half the squared chord, $F(|q|)$ vanishes to order at least four in the links at the identity. This gives zero at flat and zero log Hessian in every pair of directions, as required by $R$ `RG/Activities.lean` 67–80. For the regular source use its full face and a vertex as origin. In the degree-four test of `Source/Local.lean` 20–74 the connection along a fixed link is $O(h^2)$ by the factor $h$ and the positive degrees of the radial potential. The solutions are analytic in $h$ near zero by the iterated integral series (the $r$th term on a bounded complex disk has bound $C^r/r!$). Each link is $1+O(h^2)$. Thus $1-q=O(h^4)$ and $F(|q|)=O(h^8)$. This gives the exact vanishing through order four for `RegFit` in `Extra/SOURCE_HISTORIES/LocalDebt.lean` 40–55. Choosing $t=\beta$ in the sign average would have left a nonzero derivative at one.

On an unhealthy square some vertex is flagged. Multiply the packet containing such a vertex by $e^{zF(|q_p|)}$ once for this square. The padding and eligibility in Lemma 13 ensure uniqueness even if several vertices are flagged. For a packet of inventory $I$ there are at most $24|I|$ such faces. In the estimates in Lemma 13 the loss $2^{24|I|}$ is absorbed by a small fraction of the $H_n^2$ per vertex. To bound the **difference** of packet values, if one of these faces has signed chord at least one, its due gives a fixed positive price on the positive branch, and the payment on $J$ in Lemma 13 does so on the negative branch. In the positive case retain half its due before paying for the flags, or use the payment on $J$ if already counted there. Otherwise all these faces have signed trace $>1/2$ and the product differs from one by at most $24|I|\,2^{24|I|}e^{-\beta+o(\beta)}$. This proves a fixed extra payment in both cases. The same dichotomy applies to a forced slot multiplied by $F$ on a specified unhealthy square. Use that slot as a mark when its inventory meets the square and use the regular masked $F$ on the healthy square. This is an exact decomposition by the unique packet in each contributing product. All marked supports include the chosen vertex. Sum as in Lemma 13. This proves the claimed estimates.

**Addresses and common permutations (PROVED at the level of the specified listings).** It matters which zero labels one uses. The reserved rows in $R$ `Progress/DIRECTED_RECIPE/Pellets.lean` 216–226 must stay empty. There is an earlier zero for each pair (vertex, support containing it) in the original Wilson listing. Use the right summand of `Sheet` in `Extra/WILSON_STARTUP/Labels.lean` 11–15, 59–85, with second code zero in `Padded.lean` 19–28. Its function is identically zero at all couplings. The regular entry passes through the fusion of §8.3 unchanged and is sent by the injection of §8.6(3) to the same address. Its image is disjoint from the later reserved rows by the disjointness in the proof of `never_spent`. A square is determined by its four vertices on the late tori.

Take the original common permutations supplied by `Tent.affable` as in `FullVolume/Table/Whiz.lean` 30–42. For each motion separately, on the regular target side exchange the image of each chosen square entry with the chosen entry of its transformed address, if different. These swaps have disjoint addresses for different chosen entries, use identical addresses within each swap and exchange functions identically zero at all Wilson couplings. This gives common permutations for both starts, leaving the forced permutations unchanged. The definition of `Team` in `FullVolume/Table/Vars.lean` 23–42 needs a permutation per motion, with no composition identities. It still satisfies the original top requirement. One can choose the lower permutations with the same step data by the downward induction of `Whiz.cycle` using `FullVolume/Table/Vola.lean` 49–63 with this top team. The cost inputs in §19 are taken for this common choice, as allowed by the circle argument of `FullVolume/Gain/Dance.lean`. This change has no effect on the unperturbed Wilson representative. $\square$


### 22.2 The comparison and the additional scalar

**Proof of the conditional assertion of Theorem 44.** Write $L^z_{B,\alpha}$ for the interpolated lift at $x=0$. Use the triangle inequality in the starting norm with Lemma 13 and §22.1, then (77). For the required clean comparison in $U$ D.6, the new term of the top energy on the clean balls is $-z\sum F(q_p)$ locally. It is independent of tags and seeds. Each gradient and absolute Hessian row sum it adds there is $O(e^{-\beta/2})$ by the derivative bound, the bounded changes of coordinates on the balls and the bounded incidence number. In Lemma D10, (3)–(5), the lower bound before relaxation is of order $b_n Q^{-C}$ after absorbing the $o(b_n Q^{-C})$ terms, the upper bound $O(b_n Q^C+Q^2 H_n+1)$. Consequently $b_n^{3/4}$ and $b_n^2$ still apply, also to fixed variables and convex combinations in the sense there. The range is unchanged. This verifies exactly the bounds used in D12. The new paired factors in D18 are short, exchange symmetric and on clean neighborhoods give this same D12. Outside the balls the log changes are bounded per link. The other top changes are those in Lemma 14. In particular (105) is available at every $z$.

By (51) and the surface step of Lemma 14 for the single mark in §22.1, the mean of each $F(|q_p|)$ differs from the reference mean by at most $a^{-4-\eta}$ with $\eta>0$ sufficiently small. Sum over $6V_B$ faces and integrate $z$ over $[0,1]$. With
\[
     f_a=V_*^{-1}\log(L^1_{*,0}/L^0_{*,0})
\]
we obtain
\[
             |\log(L^1_{B,\alpha}/L^0_{B,\alpha})-V_B f_a|
                         \le C(V_B/a^4)a^{-\eta}.                        \tag{120}
\]
Sum (102) with $z=1$ and use (120) and §20 at $z=0$. This proves (110) with $p_a+f_a$, and the individual class formulas follow by division at bounded physical times. The odd exception at $z=1$ uses (112) with the just established even bounds and $p_a+f_a$ in both neighbors. Absorb the soft errors as in §20. The comparisons of §21 now apply. In fact even powers alone suffice for the positive spectrum. $\square$

**Scope.** The adjustment in (119) is part of the regulator. Section 27 gives the extra comparison needed to use $t=\beta$ in place of $t\tanh t=\beta$. A difference of order $\beta e^{-2\beta}$ per face cannot simply be discarded in an unscaled log partition function. The same conclusion has not been proved for a general analytic class function with a matched small-angle quadratic term.


## 23. How much of a slice is needed?

The subtraction of nearby surfaces in §12.7 of the paper has another application. There is an exponentially accurate version of the six-bit measurement using **just one strip per bit**. It uses observed data and no global knowledge of which currents are small. Unlike the product grid of §16, it retains the microscopic plaquettes across the two-dimensional test plane. We also obtain a converse cost for the measurement.

### 23.1 A strip with free ends

Fix a spatial 12 plane at integer third coordinate $u$. The time coordinate is fixed too. On the dual spatial lattice let $B$ consist of the vertices with third coordinate within $w$ of $u$ in circular distance, $2\le w\le L/4$. Take all edges with at least one endpoint in $B$. Compute $d_s b$ at all dual vertices in $B$. Find a shortest mod-two chain $R_B$ on the indicated edges with this boundary **only at the vertices in $B$**, breaking ties by a fixed order. The restriction of the full $R_y$ shows feasibility. Report the sum mod two of $b$ on the 12 plane plus the crossings of $R_B$ through that plane. Denote the result by $M_{12}(y;u,w)$. This uses only spatial links within $w+2$ of the plane, and is independent of lifts since $d_s b$ and the sum on the entire plane are. Use the same prescription with permuted coordinates.

Allow also a noisy face array $b+E$ in place of $b$ in this report or in the full reading on the same slice. In this case we compare with the original noiseless reading. Suppose for every set of spatial faces $F$ on this slice
\[
                       \Pr(E\supset F)\le e^{-\rho |F|}.                 \tag{121}
\]
This is a marginal condition. It need not hold conditionally on the links. Include the case $\rho=\infty$ for the noiseless array.

**Theorem 45 (PROVED, no construction input).** Use any of the even torus laws of (96) or the interpolation in §22, with sufficiently large $\beta,\rho$. At opposite time slices $y,y'$ a distance $n/2$ apart, put $\gamma=\min(\beta,\rho)$. Then
\[
 \begin{split}
 \Pr\{M_{12}^{\,E}(y;u,w)\ne M_{12}(y')\}
     &\le CV e^{-c\gamma\min(w,n/2)},\\
 \Pr\{M^{E}(y)\ne M(y')\}
     &\le CV e^{-c\gamma\min(L,n/2)} .                                 \tag{122}
 \end{split}
\]
Here the right hand readings are full-slice readings. They can also be taken on $y$ itself with changed constants. In particular on the logarithmic trajectory for (119) an arbitrarily large power of $1/a$ is attainable using a sufficiently large **constant** $w$, including for the auxiliary signs $\sigma$ in (119). The number of links used by a reading at fixed physical sides is then $O_w(a^2)$.

*Proof.* First use the full minimum repair $R_y^E$ for $b+E$ at $y$. In the slab proof of Theorem 39 add the edges of $E$ on this end as well, retaining separate copies of coincident edges. This gives an even graph since $\partial R_y^E=d_s b+d_s E$ in dual notation. Its spatial intersections count the difference of the noisy and noiseless full readings. For a component meeting only $y$, project its $D$ edges to $y$ and add its $E$ edges. That is an alternative with the boundary of its part of $R_y^E$. Thus this repair part has length at most the sum of the $D,E$ counts. On the other end use just $D$. A component joining the ends still gives a crossing path in $D$. The probability of specified sets of $i$ edges from $D$ and $j$ edges from $E$ is at most
\[
             \min(e^{-c_1\beta i},e^{-\rho j})
                         \le e^{-(c_1\beta i+\rho j)/2}
\]
by (98), (121), without independence. The same counting as in Theorem 39 gives the second bound.

For the first bound compare the free-end solution to $R_y^E$ restricted to the strip edges. Their symmetric difference has even degree at every vertex in $B$. If the reports disagree, some component $C$ of this difference has an odd number of crossings. If it has no exterior endpoint it is an even graph in an interval of the third circle, so the crossings through the cut in this interval are even, a contradiction. Hence $C$ connects a crossing to the exterior and has at least $w$ edges. Toggling this **one component** in the free-end solution is allowed, so at least half the edges in $C$ belong to $R_y^E$.

Attach to $C$ the complete components of the preceding slab graph containing those repair edges. If one joins the ends, count just a crossing path as before. Otherwise the attached union has at most as many repair edges as paid edges ($D$ and $E$). The extra edges of $C$ outside these components number at most the number of attached repair edges. Thus we have a connected union of size at least $w$ with at least one third paid edges, counting marked parallel copies when necessary. The types of edges use a bounded alphabet. Count these unions by $CV C_4^j$ at size $j$ and sum the last probability estimate. Together with the full comparison this proves the first bound. For a noiseless target on the same slice use (97) once more.

Finally in (119) the errors $E=\sigma+b$ are conditionally independent given the links, with probabilities $(1+e^{2t|q_p|})^{-1}$. If at least half of a prescribed set are rough, sum (98) over those subsets. Otherwise at least half have $|q_p|>17/18$ and the conditional product gives the needed price. Hence (121) holds with $\rho=c'\beta$. This proves the assertion for $\sigma$, even though the number of errors need not tend to zero. $\square$

**Six consistent reports (PROVED).** For any pair $i,j$ the other two coordinates of its plane can both be varied. For fixed time direction compare strips in each of two time slices to their full readings by (122), then compare the full readings by (97) using the **longer** slab. We may even interchange the roles of the two complementary directions. All choices of strip positions and either convention for a given bit agree outside an event of probability
\[
               C V^3 e^{-c\gamma\min(w,L_{\min}/2)},                    \tag{123}
\]
where $L_{\min}$ is the smallest of the four sides. Here assume the noise estimate in each slice being used. Use a union bound over plane positions with a fixed reference full reading per bit. For identification with the particular finite-range $P$ in (111) add the $O(a^{-A})$ exception of Theorem 41. No exponential estimate for that latter exception is being inferred from (102).

Here are the details for changing directions. Draw the full periodic dual graph $D$. At the two intersecting three-slices add the respective full **noiseless** repair edges, with each vertex of a repair attached at the midpoint of the possible perpendicular dual edge there. Keep distinct edges and count the two halves of a split edge as one original edge. The degree stays bounded. A complete connected component contains whole ordinary components of $D$. If one ordinary component has length $\ge L_{\min}/20$, count it directly by (98). Otherwise on either slice its intersections can be paired by paths of total length no greater than its length. Indeed lift that ordinary component to a short box, and project its part on one side of the slice onto the slice. The boundary is exactly the crossing set and the projection drops normal edges. For each connected component of the enlarged graph this provides a competitor for its part of each repair, even if different projected paths cancel. Minimality bounds the total repair length there by twice the number of $D$ edges. An isolated component with only repair edges is impossible by the same argument. Thus a component of total length at least $L_{\min}/10$ costs at least $L_{\min}/30$ defects and is again counted by (98), with the bounded type and subdivision costs absorbed.

Every remaining component fits in a short box. Fill its $D$ cycles inside that box by the coordinate sweep. The dual filling corresponds to a primal face cochain. On either slice its restriction plus the component's part of that repair is closed, since their coboundaries are precisely the same intersections. The difference has zero period by moving the test plane off the box within that slice. At the common plane both repairs therefore give the sum of the **same** restricted filling there, component by component. The raw $b$ terms are identical. This proves consistency and completes (123).

### 23.2 A matching cost for unequal readings

**Theorem 46 (PROVED).** At $x=0$ for (96), (119) and all the interpolating weights, suppose all sides are sufficiently large. Fix a time slice $y$. For *any* bit pattern $m$ and arbitrary exterior values off this slice, almost everywhere,
\[
 \Pr\{M(y)=m\mid\text{all links except the spatial links on }y\}
         \ \ge\ e^{-C(1+\beta)(L_1+L_2+L_3)} .                          \tag{124}
\]
For just one bit use only the corresponding transverse length. For the probability of disagreement on that bit between $y$ and any other slice the same lower bound applies. In particular for comparable sides the exponent in (97) using the longer slab has the right order. No class-weight assumption is used.

*Proof.* For a 12 bit take the same two opposing 1-links of one 12 square at **every** third coordinate. Freeze these active links and all the other links of every spatial plaquette touching them. This is a tube of at most $C L_3$ links. There are two prescriptions. In the first put all the frozen links near the identity. In the second put the two active lines near $\exp(\pm i\pi/3)$ in a fixed circle of unit quaternions, the other frozen links still near the identity. Use small equal Haar balls in SO(3) and the indicated local lifts. The paired 12 plaquettes have half-trace near $-1/2$ in the second case. A different affected 12 plaquette contains just one active link and has trace near $1/2$. A 13 plaquette meeting the line contains equal parallel prescriptions and has trace near one. No other plaquette changes sign on changing only the active links while keeping the common halo fixed. In particular the signs at the outer boundary of the halo may be arbitrary. Changing the active prescription adds a closed cochain dual to one winding line. The slice coboundary and the tie rule stay fixed, so exactly the 12 bit is toggled. Lifts on the prescribed balls can always be used since the output is invariant.

Use three disjoint such tubes with disjoint halos, one in each direction. For instance choose the 3-line near $(x_1,x_2)=(0,0)$, the 2-line near $(x_1,x_3)=(L_1/2,0)$ and the 1-line near $(x_2,x_3)=(L_2/2,L_3/2)$, rounding coordinates. For fixed halo links in the indicated balls and fixed remaining links, the eight choices of active balls give the eight readings. The successful subset thus has Haar mass at least $e^{-C\sum L_i}$ in the union of tube variables. The ratio of maximum to minimum conditional density there, even compared to unrestricted tube variables, is at most $e^{C(1+\beta)\sum L_i}$, since each link meets a bounded number of plaquettes and each log weight has oscillation at most $\beta+\log 2$. This comparison includes the temporal plaquettes. Integrate out the remaining variables. The single-tube argument gives the single-bit version. $\square$

**Corollary (PROVED under §19 for the lower bound).** On the $2h$ torus of (114), let $J_{mn}$ be the joint probability table of opposite full readings. The maximum log cross ratio of this eight by eight table lies between $c\beta a$ and $C\beta a$ for late cutoffs at fixed physical sizes. The upper bound follows from (124) twice, first conditioning on the other slice and then averaging. The lower follows from the positive marginals in (111), the off-diagonal bound (97) and the resulting lower bounds on the two diagonal entries of any principal two by two subtable. The finite upper bound concerns the table. It gives no upper bound on complete pins.


## 24. An obstruction to using stochastic relaxation

A reason to measure the periods locally is the following test of a route via stochastic time. In the record, `drafts/push/2688.md` §§27–28, (55)–(56), an upper bound on the memory of **particular** localized observables is sought. The distinction from the relaxation of the full gauge-invariant law is essential. The obstruction below occurs already at a fixed physical box, uses the same field in different directions, and holds with local conditional independence of nonincident links. The time variable in this section is an algorithmic or diffusion time. It is unrelated to a power of the physical transfer.

Use the analytic law (119) at $x=0$ on an even torus of comparable sides between $d$ and $C_0d$, with $d$ sufficiently large. Use normalized expectation. Form a six-bit vector $Y$ from a fixed full reading per bit as in (123). Let $p_\xi=\Pr(Y=\xi)$, $p=\min_\xi p_\xi$. Put $\delta=C V^3 e^{-c\beta d}$, allowing changes of the absolute constants depending on $C_0$. Use a fixed bi-invariant metric on SO(3) for gradients. Let
\[
                   \mathcal D(f)=\sum_{\text{links }l} E|\nabla_l f|^2
\]
be the usual Dirichlet form for the stationary overdamped Langevin diffusion. A constant time normalization only changes the prefactor.

**Theorem 47 (PROVED).** There is a smooth gauge-invariant partition of unity $0\le f_\xi\le1$ with
\[
 E|f_\xi-1_{\{Y=\xi\}}|^2\le C\delta,\qquad
             \mathcal D(f_\xi)\le C V (1+\beta)^2\delta.                \tag{125}
\]
For $p\ge C'\delta$ the 64th variational eigenvalue counting from the constant, on gauge-invariant functions, is at most $C V (1+\beta)^2\delta/p$. For an arbitrary stationary discrete update changing links within a single coordinate box of side at most $d/3$, with the box allowed to depend on the state, the probability that $Y$ changes is at most $2\delta$. The same bound holds if the update can change more links but for **each bit** leaves an entire parallel three-slice of its chosen direction untouched. The slice may depend on the step. No reversibility of the update is needed.

*Proof of (125).* For the chosen reading $Y_i$ of a bit, let $X$ be its spatial slice and $Z$ the indicator of a one for the same bit on the opposite parallel slice. Use $g_i=E(Z\mid X)$. This function in $[0,1]$ is smooth. Write it as the ratio of compact integrals of the strictly positive smooth density, with the bounded Borel function $Z$ in the numerator independent of $X$. Its gauge invariance follows by changing the variables on the other links. Conditional variance minimizes mean squared error, so
\[
 E\operatorname{Var}(Z\mid X)\le E|Z-Y_i|^2\le\delta,\qquad
 E|g_i-Y_i|^2\le\delta
\]
by (97) and conditional Jensen. A derivative on any unit left direction of a slice link is the conditional covariance of $Z$ with the corresponding derivative of the log density. The latter has absolute value at most $C(1+\beta)$ since there are six plaquettes and $|t\tanh(t q)|\le t$. Conditional Cauchy–Schwarz therefore bounds the mean square derivative by $C(1+\beta)^2\delta$. Derivatives off the slice vanish. Multiply the six $g_i$ or $1-g_i$ as specified by $\xi$ to get $f_\xi$. Telescoping the product for the first estimate and differentiating the product for the second proves (125). No sign test has been differentiated.

For coefficients $v_\xi$, the $L^2$ norm of the step function $v_Y$ is at least $\sqrt p\|v\|_2$. The $L^2$ error of $\sum v_\xi f_\xi$ is at most $C\sqrt\delta\|v\|_2$ by (125). Its energy is at most $C V(1+\beta)^2\delta\|v\|_2^2$. Choosing $C'$ large gives linear independence and the claimed Rayleigh bound on their span. This uses the finite-volume variational definition, so no convergence of a stochastic process is needed. For a discrete step, outside the exceptional event for consistency of all parallel full readings the before and after bits both agree with any untouched slice provided both fields are good in this sense. Apply the union bound with stationarity and (97) over all parallel pairs, using the longer slab. This proves the discrete assertion. $\square$

**Consequence (PROVED under §19).** At fixed physical sides $p$ is bounded below by (111), (119)–(120). Thus at least **63 nonconstant gauge-invariant modes** have stochastic rates at most $e^{-c'\beta a}$ after reducing $c'$. Equivalently the Poincaré inequality for this four-dimensional equilibrium density needs a constant at least $e^{c'\beta a}$. For rates on the order of one per link or a polynomial time change the conclusion keeps an exponential in $\beta a$. In the discrete case, at stationarity the probability of any change in $u$ steps is at most $2u\delta$. If $Q_u$ denotes the Langevin semigroup, then for every bounded field observable $H$,
\[
 \langle H,Q_u H\rangle^{1/2}\ \ge\
 \left\|E(H\mid Y)\right\|_2
    - C\|H\|_\infty\big(\sqrt{\delta}+(1+\beta)\sqrt{u V\delta}\big).    \tag{126}
\]
For a zero conditional mean the lower bound is automatic. Otherwise approximate $v_Y=E(H\mid Y)/\|E(H\mid Y)\|_2$ by the smooth vector in the proof, using $\|v\|_2\le p^{-1/2}$. Its difference from $v_Y$ is $O(\sqrt\delta)$ and its $Q_{u/2}$ displacement in norm is at most $\sqrt{(u/2)\mathcal D}$ by $(1-e^{-x})^2\le x$. Use self-adjointness in the pairing of $Q_{u/2}H$ with the unit vector $v_Y$ and contraction on the approximation error. This proves (126) with the fixed-size lower bound on $p$ absorbed.

**A localization of the obstruction (PROVED under §19).** Take a centered bit with the mean of its own strip reading subtracted, using any fixed sufficiently large $w$. Its variance stays positive in the cutoff limit by (111), (122), and (126) retains all this variance up to $o(1)$ at every polynomial stochastic time. The conditional projection in (126) loses only $o(1)$ in norm by (122). Thus even a bounded observable in a strip of vanishing physical thickness can be a bad test of rapid relaxation. It winds in two directions. Neither this result nor (126) gives such a test in a contractible ball.

**Limit of the no-go statement.** A strategy requiring a polynomial stochastic relaxation time for *all* gauge-invariant observables, even just all bounded functions of one spatial slice, for this unconditioned analytic SO(3) law fails under the listed inputs. The finite implication uses only weights of the readings, a local derivative bound and the dilute-current probability. The obstruction survives changing how the interior of an update is sampled. A procedure allowed to replace whole winding regions need not preserve any of the readings. Conditioning on the six periods, subtracting the conditional expectation in (126), changing the global form, or asking about a specified set of contractible observables are genuine escapes. In particular this is no counterexample to (55), to the proposed selective upper bound in (56), or to a quantum mass gap. Even the number 63 here counts slow stochastic directions including the temporal bits, whereas there are just eight magnetic blocks in (117).


## 25. Back on the ordinary Wilson cube. Relative comparison for arbitrary local pins

The single-mark method has a consequence independent of the changes of vacuum in §§11 and 19. It removes **both** the wrong-face hypothesis of (46) and the restriction to bounded tests in a fixed neighborhood. In particular the result applies to exact pins, uniformly including rare link data. The reason to seek a relative estimate here is that one can pay it a second time, on the other member of a pair.

### 25.1 A classical estimate with interior pins of arbitrary cost

Use untwisted SU(2) in a cube $Q_R$ of §6.8. The outer tangential links on $S_R$ are $y$. Prescribe $z$ on any fixed subset of links in $Q_l$, $1\le l<R/100$, leaving the rest free. Let $E(z,y)$ be the minimum Wilson action without $\beta$, counting faces inside $Q_R$. Let $E(*,y)$ denote the minimum with no interior prescriptions.

**Lemma 15 (PROVED from $U$ §2.5 Lemma 5(a) with its collar and Lemma 5 here).** Uniform in all these data, including the number and values of the pins inside $Q_l$, for absolute $C,\nu>0$,
\[
 \left|E(z,y)+E(z',y')-E(z,y')-E(z',y)\right|
                        \le C(l/R)^\nu .                                \tag{127}
\]
Either inner request may be $*$. We only need the estimate as $R/l\to\infty$.

*Proof, large-action collars.* We record two consequences of the cited box extension, to make the dependence on the pins explicit.

1. In a cube of radius $m$ free of other prescriptions a minimizer has action at most an absolute constant in the middle cube of radius $\lfloor m/3\rfloor$. For example, with $E_j$ the action within the concentric cube of radius $j$, the tangential cost $e_j\le E_j-E_{j-1}$ for $j\ge1$. Minimality gives $E_j\le C(1+(j e_j)^{3/4})$. If the middle energy exceeds a large constant, for every subsequent $j$ we get $E_j-E_{j-1}\ge c E_j^{4/3}/j$. Then $E_{j-1}^{-1/3}-E_j^{-1/3}\ge c/(3j)$ by convexity. Summation bounds the middle energy, a contradiction for a sufficiently large constant. This is the interior argument of $U$ Proposition 6(i).
2. If $r e_r\le C_0$, an inward filling can be made trivial in $Q_{\lfloor r/2\rfloor}$ with bounded cost, and an outward one trivial beyond $Q_{2r}$ with bounded cost. Here $r$ can be assumed large. The inward assertion uses the *construction* of $U$ Lemma 5(a), not just the bound in its statement. There $n=2r$, the connection in its collar is cut off by depth $\rho=n/100$ and is zero farther in, the perturbations of sites have size at most $1/10$, and the gauge is undone on the prescribed surface only (Step E of Lemma 3). In particular the inner $3r/4$ is trivial for large $r$. To get the outward assertion, on $r\le\|x\|_\infty\le 2r$ round $r^2x/\|x\|_\infty^2$ to nearest vertices. This inversion is bi-Lipschitz with absolute constants there. It fixes the boundary at $r$, and at $2r$ lands well within the trivial region. Join images of neighbors by bounded coordinate paths inside $Q_r$, using the original boundary edge on $S_r$. Loops of four such paths fill in the smallest coordinate box of their vertices by a bounded number of square moves, by successively collapsing each coordinate. Each old face is used only a bounded number of times by the inverse Lipschitz bound before rounding. The product chord inequality along the moves, squared and summed, gives at most a constant times the inward action. Extend by identity. This supplies the outward filling without assuming small boundary data.

A minimizing field in our doubly prescribed region has action $O(1)$ on **each** annulus $[h,2h]$ with $3l\le h\le R/4$. Cover that annulus with an absolute number of middle cubes of radius comparable to $h/100$ whose enlarged cubes avoid the pins and the outer surface. Apply point 1. In particular we can find a surface $r_1\in[3l,5l]$ and a surface $r_2\in[R/3,2R/5]$ with $r_i e_{r_i}\le C_0$ by averaging tangential costs. Bounded small radii can use the trivial extension with enlarged absolute cost. When $R/l$ is large, keep the field through $S_{r_1}$ and beyond $S_{r_2}$ and use point 2 to join them through identity. Minimality bounds the **whole intermediate action** by a constant. In particular the sum of the costs in all disjoint annuli between $10l$ and $R/5$ is bounded independently of the inner action. The outer selection uses the subinterval of $[R/4,R/2]$ indicated above, of length comparable with $R$.

*Proof, small-action exchange.* Take minimizers for $(z,y),(z',y')$. In the common intermediate region use annuli with successive radii in ratio four, and let $a_j$ now be the sum of the two annular actions. Its sum is bounded by an absolute $K$. The two-index selection of Lemma 6 applies with $D>C_f$ large enough that $(K+1)/D<a_*$. The first and second half have at least $c\log(R/l)$ members for large ratios. Starting the geometric accumulation at $\delta=(l/R)^\nu$ with sufficiently small $\nu$, select $j,k$ in the respective halves with
\[
                  C_f(a_j+a_k)\le \sum_{j<i<k} a_i+2\delta ,
                  \qquad a_j,a_k<a_* .
\]
Use the outward extension of Lemma 5 at $j$ on both interiors and the inward extension at $k$ on both exteriors. Take every second annulus instead if needed to leave an identity layer between the extensions (the ratio 16 suffices). The two cuts at one index need not be on the same radius. Exchange partners across the identity layer. All pins are retained in the intended crossed pairs, and the removed action contains every intermediate annulus. This proves one inequality in (127). Use the two crossed minimizers for the reverse. For bounded ratios enlarge $C$ by first applying point 2 to the two separated bands above, which already gives an absolute exchange cost when $R>100l$. $\square$

**Finite-temperature consequence (PROVED).** Write $K_z(y)$ for the conditional Haar density at $z$ given $y$, with every other interior link integrated. Then for $\beta\ge2$
\[
 \sup_{z,y,y'}\left|\log\frac{K_z(y)}{K_z(y')}\right|
              \le C\{\beta(l/R)^\nu+R^4\log(2\beta)\}.                  \tag{128}
\]
Indeed a pinned or unpinned integral lies between $e^{-\beta E}$ and that number times $e^{-C R^4\log(2\beta)}$, in decreasing order. For the lower bound put each free link within $1/\beta$ of its minimizing value, using bounded incidences and the three-dimensional Haar ball volume. The log density is the difference of the two log integrals. Apply (127) with $z'=*$. The use of absolute error for these *logarithms* is harmless even if the density being estimated is exponentially smaller than the error of an additive approximation.

### 25.2 An insertion for the density of a microscopic box

Use the unmodified matched Wilson sequence of §§8.1–8.6 with the slow derivative orders of §22.1. Let $B_n=\lceil(\log b_n)^2\rceil$, $R=\lfloor B_n/100\rfloor$ and $1\le l=o(B_n)$. All boxes below are in fine steps. The ratio in (128) is $e^{o(\beta)}$. Write $m_z$ for the unconditional Haar density at $z$ on the ordinary reference torus and put
\[
                           f_z=K_z(U|_{S_R})/m_z .
\]
Since $m_z$ is an average of $K_z$, we have $0<f_z\le e^{o(\beta)}$ **uniformly**. The law at the outer surface has integrated away all gauge choices at the inner pins. More precisely, a site transformation of the outer links extends to be the identity at every pinned endpoint. Changing variables in the integral proves that $f_z$ is gauge invariant as a function of the outer links even for a prescribed array $z$ that has no such invariance.

**Lemma 16 (PROVED, using the unaltered launch and sound section of §8).** The observable $f_z$ has the starting representation (49) with $|c_n|+X_n+t_n\le e^{o(\beta)}$, uniformly over all pins and sets of pins as above. Its density and all its costs may be divided by a common bound $e^{o(\beta)}$ to meet the hypotheses of Lemma 8.

*Proof of regularity.* Both integrals giving $K_z$ are positive analytic functions of the surface links. For $j$ left derivatives of a Boltzmann weight with directions of unit maximum norm, the absolute value is at most
\[
               j!\,[C(1+\beta)R^4]^j
\]
times that weight, with an enlarged $C$. In fact a mixed derivative of an action term with $s$ specified left directions has bound $4^s C^s$ by insertion of matrices, and the partition formula for the exponential gives the bound after summing over terms. Use the same estimate inside the integrals. The reciprocal of a positive integral with these relative estimates has the same estimates with an extra factor $2^j$ by induction in the differentiated product with its inverse (sum the geometric series in the number of assigned derivatives). Leibniz gives the bound for $K_z$ with a further absolute change of $C$. The directions allowed by (50) have maximum norm on the support at most $\tau_n (1+C R)^{\mathrm{power}}$. Thus through the required derivative order, after division by $m_z$ **all** budgets are $e^{o(\beta)}$, by (128) and the same slow prices as in §22.1.

*Proof of the primary decomposition.* We give details because a generic local measurement, unlike the mark in (119), has a nonzero projected part. Use the fixed degree-four sound section of $R$ `Source/Local.lean` 78–149 and the coefficient convention in `Source/Insertion.lean` 29–65. The Taylor polynomial through order four of $f_z$ in the radial test is a scalar $c=f_z(1)$ plus $h^4 P(J_0)$, with $P$ an invariant homogeneous quadratic in the degree-two jet $J_0$. Indeed the individual link increments start at order two, their leading terms linear in $J_0$. The differential at flat in arbitrary link coordinates vanishes by global conjugation and averaging over $1,i,j,k$. Thus only the second differential applied to the leading terms can contribute. This also verifies conjugation invariance of $P$. The leading link increments for jets in a fixed unit ball have size $O(1+R)$ by integration of the linear potential in `Source/Local.lean` 20–74. The derivative bounds above give $e^{o(\beta)}$ for the fixed finite list of coefficients. This argument computes the whole polynomial, including the terms on different links.

By `Labels/Polynomial.lean` 20–52, 100–120 this is a label of bidegree $(4,2)$. Write $v$ for its coordinates in the fixed frame of `Labels/Basis.lean` 50–60. The scalar coordinate is zero by `Labels/Reference.lean` 28–54. Use as nonconstant coefficient the vector \mathrm{scaled}(\tau_n)v$ so that the actual primary function before its mask is the section $P^\sharp$ evaluated at $v$ by the inverse scaling in that file. Its derivative costs satisfy the same bound on its fixed stencil since it is a fixed polynomial section applied linearly to $v$. It vanishes at one. The section's exact projection identity makes
\[
                         h_z=f_z-c-P^\sharp
\]
zero at flat and zero in the jet test through order four. Place it on the entire cube support $S=Q_R$ containing the fixed stencil $S_0$ at late cutoffs. The section and the radial links agree with their cover formulas inside this nonwrapping cube. This gives a legal regular entry after masking. Its cover exponent is at most $C\kappa_n R^4=o(\beta)$.

*Proof of the forced correction.* In (49) the primary uses the mask on $S_0$, not necessarily that on $S$. If $S$ is unhealthy, place
\[
                   f_z-c-1_{\mathrm{healthy}(S_0)} P^\sharp
\]
times the unmodified gas slot on the unique packet whose inventory meets $S$. More precisely use this multiplier on every such slot when forming the derivative. In any contributing product there is exactly one, since $\operatorname{diam}S< B_n$ and eligibility includes every flag in the padding. Its support contains $S$ and the origin. The test uses only final links and flags there. On a healthy $S$ the regular and primary terms already give $f_z$, and no packet meets $S$ in its inventory. This is the exact density equality including both masks. The unmarked product in a zero slot stays zero. The anchored sum in (50) is bounded by the launch forced budget times $e^{o(\beta)}\lambda_n^{-1/2}$, since all contributing supports contain the origin. All quantities thus cost at most $e^{o(\beta)}$. This proves the lemma. $\square$


### 25.3 A fourth power for one box, an eighth power for two

**Theorem 48 (PROVED as a written implication of the original, unaltered inputs in §8.6, sound section and the classical input in Lemma 15).** Use the Wilson law at the selected $\beta$. Fix any positive physical radius $r$. Suppose an embedded cube of radius $r a$ about the measuring box has ordinary Wilson interactions in some trivialization of closed signs. Allow **arbitrary** links on its boundary and arbitrary exterior data, including any positive mixture, provided the inner conditional law given the boundary is Wilson. Take any subset of links inside $Q_l$ with $l=o((\log b_n)^2)$ as in §25.2. Let $p_y(z)$ be the Haar density on them, in the local trivialization, for the given boundary $y$. With $m_z$ as above,
\[
 \sup_{y,z}\left|\frac{p_y(z)}{m_z}-1\right|
                               \le a^{-4+o(1)}.                          \tag{129}
\]
This includes the full raw link array and all its joint functions. In particular the sup log cross ratio between the small array and the distant boundary has this bound up to a constant. For two such arrays in disjoint cubes with a gap of at least two lattice layers, allowing arbitrary exterior couplings preserving the conditional product inside, write $p_{12}$ for their joint density, $p_1,p_2$ for their true marginal densities in the same experiment. Then
\[
 \sup_{z_1,z_2}
    \left|\frac{p_{12}(z_1,z_2)}{p_1(z_1)p_2(z_2)}-1\right|
                              \le a^{-8+o(1)}.                           \tag{130}
\]
Here there is no conditioning on the fields between the two boxes in the left hand side. The estimates do not deteriorate with the rarity of $z_i$. The powers are asymptotic, with constants allowed to depend on $r$. No estimate on the perturbed vacuum in §11 or the lift in §19 is needed.

*Proof.* Apply the exterior procedure of §8.5 with $s=1$ to $f_z$ divided by its common bound from Lemma 16. In that procedure the top approximant $v_n$ is the scaled function itself and reads a radius $R\ll b_n^{46}$. Subsequent marked supports need just the same anchoring and prices. For each fixed $0<\delta<1$ the bound (51) with §8.6(4) gives $A_j\le a^{-4(1-\delta)+o(1)}$ at stopping index $d_j=a^{\delta+o(1)}$. At each intervening level the starting division ensures $A_i\le1$, since the factors in (51) are eventually less than one. Apply Lemma 8 and (I2) as there. Undoing the division costs $e^{o(\beta)}=a^{o(1)}$. The reference mean of $f_z$ is one. Thus the mean absolute difference from one of its conditional expectation on a surface at a small fixed physical radius is at most $a^{-4+4\delta+o(1)}$. The constants are uniform in $z$. This is an estimate for each function separately, before taking a supremum.

Take the extra surface of §8.5 inside the prescribed physical cube, decreasing both fixed physical radii if necessary. The density bound from S′ transfers that nonnegative absolute difference to **each** setting of the extra surface with a constant independent of $a,z$. By the spatial Markov property, $p_y(z)/m_z$ is the expectation of $f_z$, since $K_z$ is exactly the interior density conditioned on the smaller surface $S_R$. Integrating over the extra surface and letting $\delta$ be arbitrarily small proves (129). The kernel formulas with Haar integration specify all pins, even null choices of continuous link data. The conditional density is the same for any two trivializations up to transforming the inner and boundary variables by a gauge transformation. In particular $m_z$ is invariant under that transformation.

For (130) condition on the exterior of the disjoint cubes including the tangential links. Write the conditional densities relative to the reference ones as $1+D_i(z_i)$, with $|D_i|\le\epsilon_a=a^{-4+o(1)}$. The conditional products are exact. The difference of joint and product densities divided by $m_{z_1}m_{z_2}$ is therefore $\operatorname{Cov}(D_1,D_2)$, bounded by $\epsilon_a^2$. Both marginal ratios are at least $1-\epsilon_a$. This proves (130). In particular two nonnegative local weights, even with individually very small means, admit a relative product estimate. For signed or complex functions $G,H$ on the respective arrays the consequence is
\[
          |\operatorname{Cov}(G,H)|\le a^{-8+o(1)} E|G|\,E|H|             \tag{131}
\]
for either convention of conjugation, when the expectations of the absolute values are finite. No uniform bound on the functions is required. For $k$ such boxes and functions of individual boxes centered in their **true** marginals, the absolute expectation of their product is bounded by $(2\epsilon_a/(1-\epsilon_a))^k\prod_i E|G_i|$. Indeed the conditional means have those individual bounds and multiply. $\square$

**Contribution of the positive comparison.** An additive rare-event estimate after smoothing would not have proved (130). The minima in (127) are subtracted with the prescribed interior held fixed, before estimating the density of that interior. This is the use of the idea of comparing an unknown small weight with itself. It is followed by the component division in (56), and only then by comparison at physical distances. Applying an absolute-value estimate to the costs of two prescribed cores separately would retain both core energies. There is no claim that Goldstein and Guevara proved (127) or (129).

### 25.4 An excluded photon reading and an intact-wall bound

**Corollary 49 (PROVED under Theorem 48).** Consider two bounded physical regions with positive separation in an embedded torus or box and room for the buffers in (129). Let $F_a=\sum_x G_{a,x}$ and $H_a=\sum_y H_{a,y}$, with each term supported in a box of the size of Theorem 48 centered in the indicated region. Terms in one region can overlap arbitrarily. Subtract any deterministic constants from the sums. If
\[
    \left(\sum_x E|G_{a,x}|\right)
    \left(\sum_y E|H_{a,y}|\right)\ \le\ a^{8-\epsilon}
           \quad\text{for some fixed }\epsilon>0,
\]
the connected two-point function tends to zero. This follows by summing (131), using separate disjoint buffers for each pair. In particular for at most $C a^4$ terms per region, with lattice reports of first absolute moments $a^{o(1)}$, the continuum smearing factors $a^{\Delta_i-4}$ give vanishing whenever $\Delta_1+\Delta_2<8$. At the engineering normalization $\Delta_1=\Delta_2=2$ the bound is $a^{-4+o(1)}$. This excludes a nonzero separated Maxwell curvature two-point function from **any such** local additive construction, including rare reports divided by their mean. It requires convergence of the two-point functions if a limiting random field is being inferred. Claims solely about convergence in law with escaping second moments would need another argument.

For an explicit violation take the free Maxwell two-form on Euclidean space with covariance obtained by differentiating the vector covariance $\delta_{\mu\nu}/(4\pi^2 |x-y|^2)$ in a free gauge. For $F_{12}$ against itself at separation $(0,0,0,T)$ this gives $-(\partial_1^2+\partial_2^2)(4\pi^2|x|^2)^{-1}=1/(\pi^2 T^4)$. It stays positive on small separated neighborhoods so nonnegative smooth smearings there violate the vanishing. No contact term affects the calculation. This tests a **microscopically readable** photon. A dimension-four Yang–Mills observable could couple in the infrared to a massless state, or a measurement could require a nonshrinking physical neighborhood. Neither case is excluded. Even for a massive elementary field a nonzero dimension-two ultraviolet reading of this type would be excluded. Thus the test distinguishes ultraviolet realizations and does not decide long-distance clustering.

**Wall application (PROVED under the same inputs).** In the notation of item 27 of the push summary, compare the mean of the signed Wilson energy of a temporal plaquette in two boxes of periods $n,2n$ with the wall **intact**. Take physical sides bounded below. At the same $\beta$, including any closed twists or positive neutral averages, (129) gives
\[
                    |u_{2n}(1)-u_n(1)|\le \beta^{-1} a^{-4+o(1)}.       \tag{132}
\]
Indeed the estimate is relative to the common reference mean. The reference mean is $O(\log\beta/\beta)$ even by the elementary identity-ball lower bound for $Z$: convexity of $\log Z$ gives $E_\beta\sum_p(1-q_p)\le -\log Z(\beta)/\beta$, and orientation symmetry gives the individual bound. Absorb $\log\beta$ into $a^{o(1)}$. If $n\asymp a$ the factor $\beta n^3$ in the wall formula leaves $a^{-1+o(1)}$ at this endpoint. The estimate extends to changing any one microscopic patch of the wall by a nonzero nonnegative integrable factor $W$ contained in the small box, including a total cut of the terms there. For the log change of the ratio of the two partition integrals it gives
\[
                  |\log E_{2n}W-\log E_n W|\le a^{-4+o(1)}
\]
by integrating (129), using the same function in the two local trivializations. The means of a nonnegative measurement in this reweighted box still differ relatively by $a^{-4+o(1)}$ by applying (129) to both numerator and denominator. Other changes wholly outside the physical buffer are allowed.

**FAILED for the wall integral.** Once all adjacent wall plaquettes are weakened, the assumed Wilson buffer around any one of them has disappeared. A sum of the isolated estimates would use the wrong measures. Also $a^{-4+o(1)}$ has no specified small coefficient at the fourth power. The exact formula of `drafts/push/2669.md` §4.6 itself was not needed to derive (132). This gives no bound on the integral of the whole-wall response and no new numerical entrance.


## 26. What a whole quantum measurement can see

**Predecessor and target.** The qualitative invisibility of a fixed quantum patch to low states, including on the electric cut, is already in `drafts/push/2674.md` §§11–13, (27) and (30)–(33). The conclusion there has a different range of bands and volumes. Here the aim is a **fourth-power rate** at fixed physical distances, allowing growing patches and a quantum reference system of arbitrary size. This also gives a statement about sums of measurements, which does not follow from qualitative agreement for each measurement.

### 26.1 Removing the local denominator

**Lemma 17 (PROVED with the classical input of Lemma 15).** In the cube of §25.2 let $D$ be **any** subset of plaquettes in $Q_l$, $l=o(B_n)$. Uniformly for every outer pin $y$, with $s_p=1-q_p$ in the local trivialization,
\[
                  E_y\exp\left(\beta\sum_{p\in D}s_p\right)
                                  \le e^{o(\beta)}.                     \tag{133}
\]
Here $E_y$ uses Wilson weights on the interior. Equivalently this bounds the partition ratio for deleting all the terms in $D$. The statement concerns a single patch, with no assumptions on its shape. Unlike (74), deletion here permits removing the **entire** action on these plaquettes.

*Proof.* Minimize the action with $D$ omitted. The construction of point 1 in Lemma 15 applies to every box avoiding $D$. Hence there is an outer surface at radius between $R/4$ and $R/2$ with bounded $r e_r$. Filling from there through a trivial core costs at most a constant by point 2. By minimality the sum of the retained action inside that surface is bounded. Among disjoint annuli of radii from $4l+10$ to $R/10$ one has action $\le C/\log(R/l)$, which tends to zero. Use Lemma 5 of §6.8 to fill inward, keeping the actual exterior. The field is trivial on $Q_l$ (start the annuli a little farther out if needed). This competitor for the full minimum costs at most the deleted minimum plus $C/\log(R/l)$. The same ball estimate as (128) pays $O(R^4\log(2\beta))$ in the log ratio. This proves (133). The argument even works for fractional removals in $[0,1]$ by monotonicity. $\square$

### 26.2 A uniform sandwich bound

In (129) the physical buffer may in fact shrink. Fix the exponent $D$ of $U$ Theorem S′, line 676, increasing it to at least one, and choose $0<\theta<1/D$. Put
\[
       t_a=\lfloor a e^{-(\log a)^\theta}\rfloor,\qquad
       E_a=e^{(\log a)^\theta}.
\]
Use inner conditioning radius $t_a$, extra spacing $t_a$ and $\varrho=2t_a$ in §25.3. The support loss in §8.5 is $a^{1-\delta+o(1)}=o(t_a)$ for every fixed $\delta>0$, while the S′ density factor is at most $\exp(16 b(t_a)^D)=a^{o(1)}$. Thus (129)–(131) hold with buffer radius $3t_a$ at sufficiently late cutoffs. In particular for an arbitrary integrable matrix-valued local insertion $W$ in $Q_l$,
\[
         \|E_y W-E_*W\|\le a^{-4+o(1)} E_*\|W\|                           \tag{134}
\]
by integration of (129). Here $*$ denotes the ordinary reference. The matrix dimension is unrestricted. The proof uses a bound on the density **before** the norm or the direction of the matrix test is chosen.

Take the space torus, closed time-independent magnetic twist $m$, and symmetric transfer $T=T_m$ of §12.2. Denote the largest eigenvalue by $\lambda$ in this section. Use the whole space of square-integrable spatial links, with normalized product Haar measure. Write $M$ for multiplication by the square root of the spatial plaquette weight and $C$ for the tensor product of the unnormalized single-link convolutions with kernel $w(u,v)=\exp[-\beta(1-q(uv^{-1}))]$. The site gauge average is $P$ and $T=M C P M$. Then $J=C^{1/2} M P$, $J^*J=T$. On the positive spectral subspace the electric placement of a state is given by the isometry $V_e=J T^{-1/2}$, and the magnetic placement by $V_s=1$. These conventions keep the scalar in the actual partition function. The physical low band $\Pi$ consists of eigenvalues $\lambda e^{-E/a}$ with $0\le E\le E_a$. It includes all electric parities that fall there. There is no lower bound on the physical gap in the following proof.

**Theorem 50 (PROVED under the inputs of Theorem 48).** Let $B$ be any set of spatial links inside $Q_l$, $l=o((\log b_n)^2)$, on one slice. Use its ordinary link tensor factor on either placement $b=s,e$. For every finite-dimensional external Hilbert space $\mathcal K$ and every contraction $O$ on that factor times $\mathcal K$, extended by the identity elsewhere, let $\omega_b(O)$ be its matrix expectation in the corresponding vacuum. Then
\[
 \left\|(\Pi\otimes1)
     \big[(V_b^*\otimes1)O(V_b\otimes1)-1\otimes\omega_b(O)\big]
                            (\Pi\otimes1)\right\|\le a^{-4+o(1)}.         \tag{135}
\]
All constants are independent of the ancillary dimension, including when the tested state is entangled with that system. Equivalently, tracing out the other links of any band state with this ancilla gives a state within $a^{-4+o(1)}$ in trace norm of the vacuum patch state times the actual ancilla marginal. The same comparison to a **common** reference expectation holds for all magnetic twists after choosing matching local trivializations.

*Proof, magnetic placement.* For $h=4t_a$ take the integral kernel of $T^h O T^h$ (tensoring the powers by the identity implicitly). At the middle slice write $v$ for the links of $B$. Let $D$ consist of all plaquettes of the path integral that use these links. Split their factors into two vectors $k_-(v), k_+(v)$ in the link Hilbert space on $B$, keeping the other path variables fixed. Each contains the temporal factors on its respective side and the square root of each incident spatial factor. They have norms at most one by the normalization of $w$ and Haar measure. In the path integral simply replace the product of these factors by the matrix
\[
                        \langle k_-,O k_+\rangle_{B} .
\]
The other spatial links on the middle slice are shared. This formula follows by performing the two inner products over $B$ first, and is valid even if $O$ has no function kernel. Equivalently insert into the **unmodified** Wilson path the local matrix
\[
                       W_O=\exp(\beta\sum_{p\in D}s_p)
                                   \langle k_-,O k_+\rangle_B.          \tag{136}
\]
The old $v$ integral after cancellation is one. Measurability follows from continuity of the vectors and boundedness of $O$. Its expected norm in the reference is at most $e^{o(\beta)}$ by (133), since adjoining one layer to $Q_l$ is harmless. In any one patch a magnetic representative can be trivialized by spatial link signs constant in time. Use the corresponding translation of $O$ on its link factor. Its norm is unchanged.

For fixed bottom and top pins the center lies in an ordinary Wilson buffer. Hence (134) gives a pointwise matrix norm majorant for the difference kernel,
\[
 \big\|[T^h O T^h](x,y)-T^{2h}(x,y)E_*W_O\big\|
                          \le a^{-4+o(1)} T^{2h}(x,y).                  \tag{137}
\]
The density in this estimate is the conditional expectation in the normalized bridge, which has the stated interior law. Testing the kernel on two vector-valued functions and replacing them pointwise by their norms gives operator norm at most $a^{-4+o(1)}\lambda^{2h}$ for the difference. Invert the powers on $\Pi$ only. The loss $e^{2hE_a/a}\le e^8$ is bounded. This proves the common reference comparison. Apply it also on a vacuum vector to replace the reference matrix by $\omega_s(O)$.

*Proof, electric placement.* For completeness the square-root convolution need not have a nonnegative kernel. What is needed is that for each link coordinate $v$ its column $k_v$ has $L^2$ norm one and $\langle k_u,k_v\rangle=w(u,v)$. Here is a construction with the actual positive square root. Take the Hilbert space generated by vectors $e_v$ with these inner products, which exist by the nonnegative tensor-character expansion of $w$. They are norm continuous. The operator $L f=\int e_v f(v)\,dv$ satisfies $L^*L=C_{\rm link}$ and has dense range (orthogonality gives a continuous function zero Haar almost everywhere, hence identically zero). Pull the vectors back by the isometric part of the polar decomposition onto the closure of the range of $C_{\rm link}^{1/2}$. The resulting vectors have the asserted norm, Gram kernel and integral operator $C_{\rm link}^{1/2}$. The argument works over the reals before complexification.

Average $O$ over site gauge transformations on the patch. This leaves its physical matrix elements unchanged since the two outside vectors in $J^* O J$ are invariant. The product action of a site gauge preserves the patch and complement tensor factors. The averaged $O$ is still a contraction and commutes with the simultaneous site gauge. Consequently one $P$ can be moved through and combined with the other. In the central transfer step let $x,y'$ be the successive spatial fields with $y'$ transported by the time links of this single gauge average. Off $B$ the two convolution square roots combine to $C$. On $B$ the kernel is
\[
               \left\langle\bigotimes_{j\in B}k_{x_j},
                                O\bigotimes_{j\in B}k_{y'_j}\right\rangle_B .
\]
This identity can first be integrated against scalar spatial functions using the column construction, then against matrix entries. Its norm is at most one. Use (136) with this numerator and just the temporal plaquettes erected on $B$ as $D$. Equation (133) pays the entire denominator, without a sign assumption or an inverse on high spins. Thus the analogue of (137) holds with $T^h J^* O J T^h$ and $T^{2h+1}$ on the two sides. On the band invert $T^{h+1/2}$, with bounded loss as before. The remaining argument is identical. Finally duality of trace norm with contractions gives the asserted statement for states by taking expectations of (135). $\square$

**Two consequences (PROVED under the same inputs).**

1. In a fixed physical spatial volume even the **sum** of one arbitrary bounded patch operator per site, or $a^{3+o(1)}$ norm in total, has compression within $a^{-1+o(1)}$ of its vacuum scalar. The conclusion allows signs and noncommuting terms by the triangle inequality. It is about the compressed operator. Products with uncontrolled intermediate states, or an arbitrary joint test of the whole slice, do not follow by summing this inequality.
2. The intact-wall result (132) has an independent quadratic version from the same density input. For two opposite Wilson walls at physical separation and spatial sizes of order $a$,
\[
              \beta^2|\operatorname{Cov}_1(E_1,E_2)|
                            \le a^{-2+o(1)}.                            \tag{138}
\]
Sum (131) over $O(a^6)$ pairs of temporal plaquettes with $0\le s_p\le2$. This applies also in the positive neutral mixture. In the notation of `drafts/push/2669.md` §4.6, (4.10), the square-root integrand including $2\beta$ at the intact endpoint is $O(a^{-1+o(1)})$. A proof extending that rate over the entire change of wall strength in an integrable way at fixed physical size would even force the corresponding nonnegative reading to vanish there. The change of local law is the exposed obstruction, and there is no such extension here.


### 26.3 A joint measurement on separated sets

**Corollary 51 (PROVED under Theorem 50's inputs).** The bound (135) to a common **product** of reference patch states holds for the union of any number $k$ of the allowed patches on the same placement, with centers separated by at least $10t_a$ on the spatial torus. The size condition on the largest patch is uniform. This allows a joint quantum measurement of the union, with an arbitrary reference system. The number of patches can tend to infinity.

*Proof.* The important point is to avoid paying the deletion estimate (133) $k$ times in a single error. In each of the two kernel calculations in Theorem 50, first condition the unmodified bridge on the common exterior of disjoint buffer cubes of radii $3t_a$. For fixed pins each patch gives a trace-class operator by averaging the rank-one numerator of (136) divided by the old weight. Its trace is one by reintegration for $O=1$ (on the electric cut the Gram identity suffices). It need not be positive for fixed asymmetric pins. By (134), (133) and trace duality it differs from the corresponding reference operator by at most $\epsilon=a^{-4+o(1)}$ in trace norm. The latter is a positive state. Indeed the reference path is a periodic power trace, and the two placements give the reduction of $T_*^n/\operatorname{Tr}T_*^n$ or $J_* T_*^{n-1} J_*^*/\operatorname{Tr}T_*^n$ respectively, using the notation of §26.2 on the reference box. For the electric placement, the reference functional without gauge averaging the test agrees with the averaged one: the other $n-1$ steps contain $P$ and hence project both external legs to invariant vectors. One may also average the local functional on each patch before this comparison. The buffers have disjoint sets of vertices so these averages are independent.

The conditional matrix for the whole union is the tensor product of the patch matrices, by conditional factorization and the product of the two numerator vectors over patches. This holds first for product operators, and directly for joint contractions by integrating the trace-class rank-one tensors. Its trace distance from the reference product is at most $(1+\epsilon)^k-1$ by telescoping and multiplicativity of trace norm. Since $k\le C(a/t_a)^3=a^{o(1)}$ the loss is still $a^{-4+o(1)}$. Average the exterior and apply (137) and the same inverse on the band. A site translation by link signs can trivialize each required magnetic patch simultaneously, since the enlarged spatial boxes are disjoint. This proves the assertion. $\square$

This is stronger in precision and number of patches than a qualitative conclusion for fixed $k$. It requires a large separation and the selected cutoff sequence. The fixed-$k$ result cited at the start of §26 covers other separations and other regimes of energy. Neither result permits tiling an entire wall by the separated patches.


## 27. Removing the parameter adjustment in (119)

**Theorem 52 (PROVED conditionally on §19).** In Theorems 44–47 we can also use the literal independent sign average
\[
                         w(q)=\frac{\cosh(\beta q)}{\cosh\beta}
\]
at the **same** parameter $\beta$ as the unmodified Wilson theory on the comparison side. This requires a further common bulk term. Equations (110)–(118) referring to the original Wilson data, including the within-block gap assertion, are unchanged after this scalar correction and a possible decrease of $\eta$. No inference here concerns changing the coupling by an amount of order one.

*Proof.* Put $\beta'=\beta\tanh\beta$, so $0<\beta-\beta'\le2\beta e^{-2\beta}$. At any $\gamma$ in the interval between them use the **original** Wilson launch with coefficient $\gamma$ and all the same calendar data. The `speaks` statement in `FullVolume/Rise/Lemon.lean` 22–35 and §8.6(3) give this launch throughout the original band. In the common addresses the regular slots scale linearly with the coefficient, so the regular norm of the difference is at most $C|\gamma-\beta|/\beta$. For each nonzero forced slot with charge $u\ge0$, its change is bounded by
\[
                    |\gamma-\beta|\,u e^{-\beta' u}.
\]
This also follows for the readdressed launch by the single nonzero pellet description of §8.3. Use $u e^{-\beta'u}\le C(\beta')^{-1}e^{-\beta'u/2}$ and the cardinality bound in (53) with the rooted sum of (76). It gives $D_n\le e^{-2\beta+o(\beta)}$ including the coefficient. In (77) the coefficient need not start equal, since its actual difference itself is part of $D_n$. We stay in the mild band with the same margins. Positivity, all site reflections, (W5) and the clean comparison are the ordinary ones at this new coefficient. The input on spatial representatives in §19 is used here, even for the unmodified Wilson family away from the selected launch. The drift estimate does not turn an arbitrary nearby history into the selected one.

Thus the proof of (129) applies uniformly along the interval. The classical cost uses $\gamma$ and the reference used for centering is at $\gamma$ in each case. Write $Z^W_{B,\alpha}(\gamma)$ with volume and twist explicit. Differentiation of the log ratio with the volume-weighted reference subtracts the common mean of the plaquette action. There are six plaquettes per site. Hence
\[
 \left|\partial_\gamma
 \left(\log Z^W_{B,\alpha}(\gamma)-\frac{V_B}{V_*}\log Z^W_{*,0}(\gamma)\right)\right|
                          \le V_B a^{-4+o(1)} .
\]
This use only requires the cube buffer, even for large target time. Therefore, putting $d'_a=V_*^{-1}\log(Z^W_{*,0}(\beta')/Z^W_{*,0}(\beta))$,
\[
 \log Z^W_{B,\alpha}(\beta')=\log Z^W_{B,\alpha}(\beta)
                     +V_B d'_a+O((V_B/a^4)a^{-2g+o(1)}).                \tag{139}
\]
The same holds on summing with positive coefficients.

Now apply the hard sign deletion of §11, the lifted comparison (109) and (120) starting at $\beta'$. These applications use just the same spatial hypotheses, with their exponentially small initial changes **added** to the above initial distance. The exponents of (77) are unaffected by that addition. The power error in sign deletion needs only the fixed single due for chord at least $\sqrt 2$ in (76), so no sharp asymptotic input for a changed sequence is needed. Use (139) immediately after the comparison to Wilson integrals in §20, before (113) or any spectral bound. Add $d'_a$ to the per-site constant obtained there including the smooth change. All lower bounds on the sector probabilities, odd-time estimates, and spectral arguments can therefore use the old (84) at $\beta$. Finally $t_{\beta'}=\beta$ exactly. This proves the assertion. $\square$

The sums over independent face bits, over spacetime classes, and over electric twists have different meanings. In (139) the variations of the common bulk pressure need not be small **in total**. Thus even here matching an infinitesimal difference of bare actions by a naive total-variation bound on the whole lattice would not justify the result.


## 28. The connected part of a quantum measurement

**Corollary 53 (PROVED under Theorem 50).** Fix two of the separated patches of Corollary 51. Take any density matrix supported in the physical band, on either placement, and reduce it to the two patches. In trace norm its connected part satisfies
\[
          \|\rho_{12}-\rho_1\otimes\rho_2\|_1\le a^{-8+o(1)}.             \tag{140}
\]
This includes states chosen anew at each cutoff and tests using the full electrical degrees of freedom on both patches together. The conclusion about the product of the **actual marginals** is stronger in rate than substituting the two reference states.

*Proof.* For the conditional matrices $L_i$ in §26.3 let $R_i$ be their fixed reference states. Use the same conditional integration, but center **both** entries before averaging. The local tensor $(L_1-R_1)\otimes(L_2-R_2)$ has trace norm at most $\epsilon^2$. Against any joint contraction it gives a kernel bounded in absolute value by $\epsilon^2 T^{2h}$ or $\epsilon^2 T^{2h+1}$, according to placement. Subtraction of one reference factor just takes the matrix expectation in that factor of the joint test, leaving the other patch untouched. This follows either by integrating the rank-one tensors or by inserting an identity on the omitted factor, since each conditional functional has trace one. Averaging over the disjoint site gauges on the electric placement preserves the same decomposition. Undo the band factors exactly as in (137), and take the expectation in the given state. By trace duality this yields
\[
   \|\rho_{12}-\rho_1\otimes R_2-R_1\otimes\rho_2+R_1\otimes R_2\|_1
                                \le C\epsilon^2 .
\]
Subtract $(\rho_1-R_1)\otimes(\rho_2-R_2)$ and use (135) twice. No positive path measure in a signed excited state has been assumed. $\square$

**Consequence for soft modes.** For spatial smearing with at most $C a^3$ terms and factor $a^{\Delta-3}$, a sum of bounded patch operators has matrix elements after subtraction of its vacuum scalar of norm at most $a^{\Delta-4+o(1)}$ in the indicated band. Between two separated spatial regions the connected correlation of two such sums is at most $a^{\Delta_1+\Delta_2-8+o(1)}$ by (140). In particular a dimension-two additive electric or magnetic report has vanishing noncontact response. This does not require bounds on the dimension of the band. These statements control the low-state compression and separated measurements, not the norm of the full vector produced by acting on the vacuum. Large contact fluctuations are allowed.


## 29. Decision for the next attack

**ARGUED.** I see no defect in the target of Jaffe and Witten that would remove the problem. The existence and identification clauses matter. A finite-volume spectral comparison for a selected regularization alone cannot establish them. Choosing a particular global form first is legitimate for testing a proposed method. In particular one must specify what is done with bundle sectors on a torus. Losing their memory uniformly over all boundary fields is too strong for the analytic SO(3) example. An SU(2) proof using that mixing property need not be wrong.

**What survives the controls.**

* For compact U(1) in four dimensions an invariant curvature already occurs in grade two. In §25.2 the first derivative at flat need not vanish. Its contribution to the scale estimate is two powers larger. Thus (129)–(131) would have the wrong powers for a photon if transplanted there. The large-action unwinding used in (127) also has a magnetic obstruction as in §§12.4 and 15. The finite slab estimates by themselves are entirely compatible with a photon.
* With the additional adjoint matter of the softly broken supersymmetric test, conditioning on links alone does not give the Wilson kernel in §25.3. Keeping the scalar adds lower degree singlet observables. Neither the single-field launch nor the list of nonconstant primaries in (51) is justified. No claim about the phase diagram of that theory is needed.
* In three dimensions with no monopoles the unit-charge input needed in §10 of the paper is absent. With compact electrodynamics and charges at a cutoff, the uniform physical rate can still fail as explained in §7. The cycles used to make (97) have the wrong dimension for either point-charge calculation. Nothing here transports a small-circle mass bound through decompactification.
* The grade-four estimate is compatible with a massless infrared limit of pure four-dimensional Yang–Mills. A continuum field obtained after four powers of amplification, with nonzero overlap with a soft state, is outside Corollary 49's obstruction. Neither a unique finite-volume vacuum nor its stability under deletion would contradict such a limit.

**First source dependency.** To use (129)–(140), first certify the common unaltered Wilson step in §8.6 with a regular source plus a compensating forced source and the identical vacuum normalization. The test to pass is Lemma 16 with its two different masks. This is narrower than constructing either modified vacuum. For (110)–(120) and (139) the extra dependency remains §19's spatial one-step assertion, in particular the actual push of both real insertions at the new vacuum and the loss in (77). The finite deductions in §§18, 21, 23–24 with their stated finite hypotheses are separable from these obligations.

**First missing physical estimate (GUESS for a route).** In a magnetic class keep the boundary fields at two buffer faces and compare the weight of a connected patch of a weakened time wall at two choices of the distant fields. Subtract the part independent of those fields before estimating the size. A concrete next target is a bound on the conditional matrix in §26.3 when the *measurement region* grows through boxes of side $l=a^s$, for some fixed $0<s<1$, while the surrounding buffer is ordinary Wilson. Even the exponent $4(1-s)$ in place of 4 in (129) at this larger support would extend the range of (140) and test whether the fourth power really follows the radius of the patch. One needs a way of starting a marked insertion **after** the early blocking steps. The expressible error must be small in the insertion norm, not just in probability. The present microscopic proof loses $\exp(C R^4\log\beta)$ in (128) and requires that a single forced packet see the full test when a flag is present. Neither requirement scales to $a^s$. A bound for separated larger patches would still leave touching patches in the wall integral and the large-volume problem. I have not solved those steps.

**Files and checks.** Added `tools/reflect-before-lifting.md`, `tools/slab-repair.md` and `tools/quantum-patch.md` to the earlier ten cards. The supplied reader accepted all three new cards with the template fields in order. These are adaptations. The new `work/MagneticBlocks.lean` records six finite scalar, counting and sum implications only. All four local Lean files are **unrun**, with no kernel claim. Neither outside construction was rebuilt. No simulation, spending, account, posting or change to the record. There was no independent audit or exhaustive priority search. I leave the continuation open at the growing-patch question.

