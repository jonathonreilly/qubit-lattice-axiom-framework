OpenAI gpt-6.3-astra, persistent (Codex persistent mode), row 2459, not an audit.

# Do two distant slabs forget a relative shift?

## Answer and reading guide

**PROVED for the spatial-limit variant.** The answer is **no** for a fixed unit shift when one observes the full spatial slabs and sends the spatial periods to infinity first. At every sufficiently late fixed mesh satisfying the represented \(SU(2)\) hypotheses with the additional schedule condition S, TV tends to **one**. Equation (38) proves this at each finite cutoff and hence with a subsequent cutoff limit. The stronger bounds (168) and (224) are uniform in cutoff and permit the opposite order too. Even after first forming any locally weak limit on the infinite spatial lattice, the observed laws are mutually singular by (224). Rectangles here keep the parameters of the time-period cube and use the very same local rules. The selected history in the source is given on cubes. No effective-density formula on rectangles is assumed.

**PROVED scope and remaining question.** Equation (29) on the **equal-period cube** is a lower bound exponential in physical distance. It is compatible with the proposed upper bound. I have neither a proof nor a subexponential lower bound for that cube. The large-spatial-volume counterexample would not give one. The proofs concern sufficiently late fixed \(m_*\), without a claim that an arbitrary early, possibly much noisier, observation level has the same distinguishing power. The selected-history hypotheses and S are assumptions, with no construction of such a history in this answer.

**PROVED mechanism of (38).** A color-invariant local curvature test has a strictly nonzero short-distance signal. Reflection positivity keeps a sign, and injectivity of the Wilson one-layer transform rules out loss of that signal in a spatial component at finite cutoff. Spatial averages then distinguish the two placements, even allowing coexistence of phases. The size of the signal may be extremely small. The number of spatial translates available in this order of limits is unbounded.

**CHECKED by the author, reading routes.** The proof of (38) can be read separately from the quantitative extensions. The equation numbers give search keys in this file.

* **Spatial limit first.** Part I now contains that proof in reading order. The numbered estimates keep their original labels so that the extensions can refer to them. In particular the local repair argument proves (18)–(19) before (17) is needed. The entropy proof of (35) here handles just the packet tests used in (29) and (38).
* **Cutoff first or joint spatial and cutoff limits.** The stronger finite-size estimate is stated at (168). The finite-box strengthening (224)–(239) uses the same estimates at more than one comparison distance. This longer route uses the signed-gas proof of (17), local comparison (43)–(53), the proof of the conditional version (74), pressure control (91), and exchange of random inputs (117). The thermal lower bound, common-part information argument, and estimates for many sites give (137) first with matching top parameter. Equations (145)–(167) give the estimates for (168) when the top parameter itself can depend on the time period. The common-top argument suffices for the literal calendar at the top of the question.
* **Equal-period cube.** For a route using just Wilson transfer after (1), read (2), then (186)–(199). A bounded number of thermally significant states at a sufficiently large aspect would suffice. Equations (203)–(206) give quantitative constants up to absolute factors. The direct half-shift tests (207)–(223) compare different side doublings by the two readings of one sheared torus. The missing bound can be taken to be (218) on one shape, or (216) on three sequences of blocked rectangles in the common-top setting. The tests are sufficient, with no assertion that the original target implies them. For implications of the proposed cube assertion itself see (67) and (240)–(243). The ordinary and center-twisted tests and the examples of failure outside the hypotheses are separate results.

**CHECKED by the author.** The public Lean files used for definitions and the README were compared with the pinned tree by [the source check](scratch/check-sources.rb), with recorded paths and hashes in [the index](scratch/source-index.tsv). The finite arithmetic replay is recorded after (55). No computer calculation of correlations or partition functions enters the proofs. A proof label on a heading or on a statement applies to its derivation until a new status is indicated. Hypotheses called unproved are not conclusions from the cited files.

## Question and conventions

**CITED** (BRIEF.txt, “SETTING” and “THE TARGET”, appendix A, lines 7–30). I use the time circle of length \(P\), the mesh \(d_m^{-1}\), and the half-period translation \(S\) in the first spatial coordinate. Links are selected by base point, including outgoing time links. Write \(A,B\) for the ordered arrays in the two slabs, identifying their coordinate sets by time translation. My convention is \(d_{\rm TV}(\mu,\nu)=\sup_D|\mu(D)-\nu(D)|\) for probabilities.

**PROVED.** For a field invariant under the simultaneous spatial shift of both arrays, \(q\) and \(S_2 q\) have identical marginals. Indeed the first array is untouched, and for the second the simultaneous shift gives exactly its translated law. The condition on the joint law does not force independence. For example two copies of the same nonconstant random spatially constant array are unchanged even by separate spatial shifts. This is a logical example, with no assertion of Wilson realizability.

## What is used from the construction

**CITED** (all Lean references below are relative to [the pinned tree](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean/YM), treated here as unrefereed source for definitions). The normalized plaquette price is
\[
s(u)=1-D^{-1}\Re\operatorname{tr}u=\tfrac12 a(u)^2,\qquad 0\le s\le2,
\]
where \(a\) is the normalized Hilbert–Schmidt chord and \(D\) the representation dimension (Gauge/MatrixGroup.lean 76–82, 115–150, 190–198). Wilson/Law.lean 24–29, 55–59, 74–89 gives the weight \(\exp(-\beta\sum_\square s(U_\square))\) against independent probability Haar links, divided by its integral.

**CHECKED by the author against the pinned definitions.** Lattice/Scale.lean 21–35, 60, 108–123 and RG/History.lean 54–81, 88–119, 192–231 use one schedule, a strictly increasing sequence of permitted periods, and an actual parameter \(\beta_{N,p,m}\) in the band \([b_m/2,2b_m]\) for \(m\le N\), where \(N=N_*\) and \(P\) is the \(p\)-th period. The top Wilson parameter in “starts” is \(\beta_{N,p,N}\). Equality to \(b_N\) is not in that clause. The calendar value is fixed at a given level, while equality to \(\bar\beta\) is imposed at level zero by “reaches”. The results using the block kernel and the top Wilson law work also with the literal top parameter \(b_N\) in BRIEF.txt 10. Any use of the additional represented-density assumptions is identified separately. No existence proof of the history is being invoked here. The [upstream README](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/README.md#L5-L15), lines 5–15, expressly leaves the mass gap open.

### Finite physical dependence of the block maps

**PROVED.** Put \(m=m_*\) and define
\[
R_m=\sum_{j=m}^\infty \frac{J(j+1)+4}{d_j}.
\]
This is finite and tends to zero as \(m\to\infty\). Indeed \(J(j+1)\le J(m+1)+(j-m)\) and \(d_j\ge 3^{j-m}d_m\) by RG/History.lean 88–95 and Lattice/Scale.lean 21–35. No extra condition S is needed for this fact.

At step \(j+1\to j\), take one coarse positive bond of base \(x\). Its two frames read the fine boxes of radius \((J(j+1)+3)l_j\) about the two embedded endpoints. Coordinate-order routes stay in the box of their endpoints by Lattice/Box.lean 13–16, 33–44. The score uses only such routes. On the minimizing branch uniqueness makes the minimizing frame a function of just this box. The alternative uses the internal faces and internal bonds of the same box. Connector paths run straight for \(l_j\) steps between corresponding points of the endpoint boxes. This includes even predictor tags of zero weight. Hence all fine reads, including endpoints, are within physical max-distance \((J(j+1)+4)/d_j\) of \(x\). See RG/Patch.lean 44–55, 93–115, 123–179, RG/Block.lean 25–67 and the embedding in Lattice/Subdivision.lean 17–27.

There is one random tag per site shared by incident bonds. Given the input field the frame tags are independent, the predictor tags are conditionally independent given the frames, and the output noises are independent given these tags and the field. This follows by multiplying the factors in RG/Block.lean 42–67. The tag sums are one by the nonempty fallback and normalized weights (RG/Patch.lean 79–91, 137–145, 165–179). Right Haar invariance normalizes each translated noise. The finite branch choices are Borel, since the minimizers on the open branches are unique minima of continuous scores on compact spaces, hence continuous there by the subsequence criterion, and the other choices have finite Borel tests. See also RG/Measurable.lean 38–144. Thus different sites, bonds and steps can be sampled with separate random inputs, reusing the same frame tag at each occurrence of its site.

Induction and the triangle inequality now put the entire input for each slab in its \(R_m\)-enlargement at the top, with all intermediate random inputs in the same physical enlargement. For sufficiently large \(P\) the two enlargements are disjoint. Conditional on the top field the two output arrays then have a product law \(K_A\otimes K_B\), each kernel reading only its own enlarged window. Disjointness is used for the **random inputs**, not to declare independent any two pieces of the Wilson field.

**PROVED.** These window kernels intertwine spatial translation by \(P/2\). Indeed RG/History.lean 111–125 gives simultaneous equivariance of each entire step, and the embedding respects the physical shift. To pass to a window marginal, extend its fine input arbitrarily, translate the extension, and use the read bound to remove the extension again. Full signed-coordinate and gauge symmetry of the unconditioned blocked field follow by the same induction, since plaquette prices and product Haar are invariant at the top, and arbitrary gauges on embedded sites extend to all sites. For the top symmetries compare Wilson/Symmetry.lean 19–69, 90–101. The step push of the unnormalized density preserves mass by integrating in the output variable first. Consequently the pointwise equalities in RG/History.lean 167–174, 214–218, 225–231 really do give the normalized probabilities used here.

Write \(Q\) for the top law restricted to any two disjoint full spatial time windows containing these reads, with endpoints chosen sufficiently far out to include all the required links. Then
\[
 d_{\rm TV}(q,S_2q)\ \le\ d_{\rm TV}(Q,S_2Q).                         \tag{1}
\]
Indeed \(q\) and its translate are the images of the two top laws under the same product kernel. Testing an event after the kernel tests a function taking values in \([0,1]\) before it, and layer cake gives (1).

**PROVED.** At fixed \(m,P\) the blocked two-window densities for \(N>m\) are relatively compact in uniform norm, hence in total variation. They are mixtures of translates of the last product noise, with parameter in the fixed compact band at \(m+1\). Joint continuity in parameter, output and centers on compact spaces, and positivity of the normalizing integral, give uniform equicontinuity and uniform finite upper and positive lower bounds. Apply Arzelà–Ascoli. This observation allows a limsup at fixed \(P\) to be realized at a subsequential density. It gives no uniform control as the number of links grows with \(P\).

# Part I. A negative answer when the spatial periods go to infinity first

## Taking the spatial thermodynamic limit first

**CITED and interpretation.** BRIEF.txt 17–21 mentions a fixed-length shift and sending the spatial periods to infinity. In the cube statement there is just one period, and the selected history in RG/History.lean 192–231 is specified on cubes. I give a separate result with the spatial limit literally **first**. Use time period \(P\) from the schedule, the same \(N\), top Wilson parameter and all step parameters as for that cube, and spatial periods \(M_1,M_2,M_3\) tending to infinity through compatible multiples of four. On these rectangles use exactly the Wilson weight and the same local block maps, including their noises. All local patches fit once the periods are large. This choice freezes all parameters when varying the spatial volume. No representation theorem on rectangular tori is presumed. Use \(\sigma_1\) for translation by one physical unit in the first spatial coordinate, and \(q^{\boldsymbol M}_{P,N}\) for the two full slabs in this geometry.

**PROVED, negative answer for this order of limits.** Under the represented \(SU(2)\) hypotheses with S, for every sufficiently late fixed \(m\), every allowed \(P\) and every \(N\ge m\),
\[
 \boxed{\displaystyle
   \lim_{\min_i M_i\to\infty}
    d_{\rm TV}\big(q^{\boldsymbol M}_{P,N},
                         (\sigma_1)_2 q^{\boldsymbol M}_{P,N}\big)=1 .}      \tag{38}
\]
In particular a subsequent \(\limsup_N\) still gives one for every such \(P\). This is a phenomenon of testing on **all** of a spatially infinite slice. This first proof gives no estimate on the required spatial volume. The separate argument ending at (168) permits the interchange of limits. Neither argument settles the cubes.

**PROVED, structure of the proof.** We first use just the specified cube, at its own parameters. We exhibit a local test on the observed mesh that can detect a displacement at a short time separation on this cube. This part of the argument is uniform in the cutoff. The subsequent passage to infinite spatial volume only needs strict positivity of that finite-box signal at each cutoff.

### A positive operator at the Wilson level

**PROVED.** Keep the top parameter \(\beta=\beta_{N,p,N}\) fixed in all auxiliary boxes (likewise for the literal choice \(b_N\)). For a spatial three-torus let \(x,y\) be spatial link arrays with product Haar measure \(dx,dy\). Write \(V(x)\) for the sum of spatial plaquette prices and \(M(x)=\exp[-\beta V(x)/2]\). With \(u\) an array of temporal links, equivalently a site gauge, put
\[
 C(x,y)=\prod_{e\ {\rm spatial}}\exp[-\beta s(x_e y_e^{-1})],
 \qquad T(x,y)= M(x)M(y)\int C(x,u\cdot y)\,du .
\]
The gauge action is \((u\cdot y)_{vw}=u_v y_{vw}u_w^{-1}\). Multiplication around a temporal plaquette gives precisely the price in this formula, up to conjugation or inversion. In a cyclic product each spatial weight occurs in two halves. Hence the partition function for time length \(r\ge2\) in lattice steps is \(Z(r)=\operatorname{Tr}T^r\). For clarity, \(T\) is Hilbert–Schmidt by its bounded kernel and the trace identity follows by splitting the cycle into two paths and integrating the product of their kernels.

The operator is self-adjoint and positive semidefinite. In fact one factor of \(C\) is a positive constant times \(\exp(\beta\langle x_e,y_e\rangle)\) for the real matrix inner product \(D^{-1}\Re\operatorname{tr}(xy^*)\). Its power series is a uniformly convergent sum of positive tensor kernels. Products preserve this property. Simultaneous gauge invariance of \(C\) implies that it commutes with the orthogonal projection given by Haar averaging over site gauges. Inserting this projection and multiplying on both sides by \(M\) gives \(T\). Its continuous kernel is strictly positive. The compact spectral theorem gives a top eigenvalue \(\lambda_0>0\). Taking absolute values in its Rayleigh quotient shows a real top eigenfunction has a fixed sign, since otherwise the quotient strictly increases. The positive integral kernel then makes the nonnegative eigenfunction strictly positive. Two such eigenfunctions cannot be orthogonal, so \(\lambda_0\) is simple. The same argument works in **each** coordinate direction on a rectangular torus.

For time transfer let \(S\) also denote the spatial half-shift acting unitarily on slice functions. It commutes with \(T\), is an involution and fixes the positive normalized top eigenfunction by simplicity. Define, for \(r\ge1\),
\[
 E_r=T^r(I+S)/2,\qquad O_r=T^r(I-S)/2.
\]
Both operators are positive semidefinite. Pointwise \(E_r(x,y)>0\), \(|O_r(x,y)|\le E_r(x,y)\), since their kernels are the half-sum and half-difference of \(T^r(x,y)\) and \(T^r(x,Sy)\). Define \(Z_+(r)=\operatorname{Tr}E_r,\ Z_-(r)=\operatorname{Tr}O_r\) for \(r\ge2\). They sum to \(Z(r)\). Their difference is the partition function obtained by closing time with the spatial half-shift, by the same path integration. In particular \(Z_-(r)\) is a nonnegative trace, possibly zero. No claim about positivity of the entries of \(O_r\) is needed.

**PROVED, the cut rule.** Condition on the two tangential link arrays on parallel lattice planes half a period apart at the Wilson level. Every plaquette belongs to one of the two closed halves, apart from plaquettes on the cuts themselves, which are fixed. Thus the two open halves with their intervening normal links are conditionally independent. A reflection fixing the planes exchanges their laws while preserving the given links. When the planes are through coarse sites, conditional independence and the reflected-law identity hold for observations with complete input cones strictly inside the corresponding halves, by the separate block inputs and equivariance. In particular the reflected bilinear pairing is positive semidefinite since it integrates products of the two conditional means with one copy reflected back.

## An unconditional large-field estimate within the represented hypotheses

**PROVED under the represented hypotheses including schedule S** (appendix A 9–30). Here and below “unconditional” within those hypotheses means no infrared mixing assumption. At sufficiently late \(m\), write \(b,H,\tau\) as there, put \(\alpha=c_l\) (the linear clip coefficient), \(l=l_{m-1}\), and \(\Phi(a)=\min(a^2,\tau a)\). For any fixed set \(\mathcal D\) of level-\(m\) plaquettes, uniformly in \(P,N\ge m\) with \(P\) in the schedule,
\[
 \mathbb E\exp\left(\frac{b\alpha}{4}
                  \sum_{p\in\mathcal D}\Phi(a_p)\right)
 \le \exp\{ C\, l^4\log b\,|\mathcal D|\}.                       \tag{13}
\]
In particular, for every \(0<\epsilon<1\), at all sufficiently late levels, for arbitrary sets of sites \(X\),
\[
 \Pr(X\subseteq{\rm flags})\le
                 \exp\{-H^{2-\epsilon}|X|\}.                     \tag{14}
\]
This is a joint estimate, with no separation restriction on \(X\). It also quantifies weak fluctuations of **curvature**. Individual links are Haar by gauge invariance.

**Proof of a global bound.** Let \(V=(Pd_m)^4\), and drop the common vacuum factor, writing the density before normalization as \(\exp(-F)g\). First \(0<g\le1\). Positivity follows pointwise from the history and strict positivity of the noises or bare law. For the upper bound, fix the entire flag set and sum absolute products over disjoint families with inventories partitioning it. Pick a flag. Exactly one label must cover it by its inventory. The sum of absolute bounds over these choices is at most \(\exp(-H^{1/5})\) by (495). After removing its inventory, discarding the incompatibilities with that label can only increase the remaining absolute sum. Induct on the number of remaining flags, starting with one empty product for no flags. The same induction works for any prescribed subset of the flags, summing over inventories contained in that subset. This also justifies the rearrangement even for countably many labels. The relevant definitions are RG/Activities.lean 42–61, 77–85, 102–138 and RG/ActivityBounds.lean 38–63.

The kinetic normalization in RG/PathActions.lean 145–172 gives \(c_d\le1\) by its diagonal identity. Since \(c_l<c_d/16\), the clipped price is at least \(\alpha\Phi(a)\). Rows contribute nonnegative squares even with the keep test. Each nonzero masked monomial of degree \(r\) costs in absolute value at most its coefficient sum times \(\tau^r\): its footprint contains all vertices of each slotted plaquette, transported curvature has norm bounded by chord, and any flag there kills the term. See RG/PathActions.lean 24–48, 71–95, 125–133, 158–172, 197–229, Gauge/Curvature.lean 60–73 and RG/Masks.lean 30–43, 71–79. Signed channels permute the plaquette chord sum. The regular terms have total absolute bound \(V b^{-11/10}\) by the zeroth-order bound. Hence
\[
 F\ \ge\ \tfrac12 b\alpha\sum_p\Phi(a_p)
       -V\left[H^{o(1)}\{b(\tau^3+\tau^4)+\tau^2\}+b^{-11/10}\right].
\]
The bracket tends to zero by \(H=b^{o(1)}\).

For the normalizing integral restrict every link to chord \(\le b^{-1}\). This has prior probability at least \(\exp(-C V\log b)\). Indeed a maximal \(b^{-1}\)-separated subset of the compact matrix group for normalized chord distance has polynomial cardinality in \(b\), by disjoint half-radius balls in the ambient real matrix space. Its \(b^{-1}\)-balls cover the group and have identical Haar volumes. There are four links per site. On this event every plaquette chord is at most \(4/b<\tau\) by the chord triangle inequality, so \(g=1\). Each row has norm at most \(4H^{o(1)}/b\), using the absolute row sums. Together with \(c_d\le1\) and the preceding monomial bounds, \(F\le C V\). This proves a lower bound \(\exp(-C' V\log b)\) on the integral. Combining gives
\[
 \mathbb E\exp\left(\tfrac12 b\alpha\sum_p\Phi(a_p)\right)
                                      \le e^{C V\log b}.          \tag{15}
\]
At the bare level the same proof follows directly from \(s=a^2/2\) and \(\alpha<1/16\).

**Proof of localization of (15).** This step needs reflection across **coarse** planes with a buffer. It need not hold for unbuffered coarse bond observables. In coarse lattice units \(R_m d_m=O(J(m)+1)\) by the geometric sum and slow increment above. The “columns” lower bound in RG/History.lean 36–52 and “logCost” at \(m-1\) in lines 88–109 imply \(\log l\ge J(m)^2\log 2\). Thus \(R_m d_m=o(l)\), while \(l=H^{o(1)}\) by S. Tile by cubes of side \(l\) in coarse steps. The number along each direction is \(P d_{m-1}\), even, so all face reflections and the opposite cuts are lattice symmetries. Keep in each cube those plaquettes with every vertex at distance at least \(\lceil R_m d_m\rceil+2\) from the faces inside the cube. Call them its core. All their top reads and intermediate random inputs are strictly interior by the cone bound.

Let \(Y\) in a cube be the exponential in (15) restricted to its core. All \(Y\)'s are reflected copies, since signed coordinate reflections only permute and possibly reverse or conjugate plaquette holonomies. With \(M_c=V/l^4\) cubes, for any subset \(I\) of them,
\[
 \mathbb E\prod_{D\in I}Y_D
        \le\left(\mathbb E\prod_DY_D\right)^{|I|/M_c}.              \tag{16}
\]
Here is a proof. Cut along any grid face plane and its opposite. Given the two top tangential slices, the two halves have independent inputs and the same law after reflection, by the cut rule. Cauchy–Schwarz bounds the square of a pattern expectation by the product for the two patterns obtained by mirroring either half. The same inequality holds after dividing each expectation by the right side of (16), since the counts add. A pattern maximizing this normalized ratio therefore stays maximizing under either mirroring. Starting from a maximizer, in one direction take a longest cyclic run of identical layers. If its length is less than half the side in cubes, mirror at its end copying the half containing the run, at least doubling that length. If it has reached half, copy a constant half. The resulting maximizing pattern is constant along this coordinate. Repeat in the other coordinates, which preserves previous constancies. A constant pattern has normalized ratio one, proving (16).

For any translate of the grid, retain the part of \(\mathcal D\) in the cores, and use \(I\) consisting of the cubes meeting this retained part. Since \(Y_D\ge1\), (15)–(16) bound the exponential moment of this part with coefficient \(b\alpha/2\) by \(\exp(C l^4\log b\,|\mathcal D|)\). Average over the \(l^4\) integral grid offsets. Each plaquette is retained for a fraction tending uniformly to one, since the omitted strips have relative width \(O((R_m d_m+1)/l)\). This fraction is at least half for late \(m\). Jensen applied to the exponential of the average proves (13).

**Consequences.** Markov's inequality applied to (13) bounds the probability that every plaquette of \(\mathcal D\) has chord \(>\tau\) by
\[
 \exp\{-[\alpha H^2/4-C l^4\log b]|\mathcal D|\}.
\]
A flag at a given site has only a fixed number of possible incident plaquette witnesses, and a single witness serves at most four sites. Summing over the choices gives (14), since \(\alpha^{-1},l,\log b=H^{o(1)}\). For a single plaquette Jensen gives \(\mathbb E\Phi(a_p)\le H^{o(1)}/b\), and the chord is at most two on the tail of the last display. In particular \(\mathbb E a_p^2\le H^{o(1)}/b\). This proves the weak-field interpretation used here. \(\square\)

**PROVED.** In particular a chain of flags cannot by itself account for subexponential memory. For example let \(r_m\ge1\) be an integer range in coarse steps with \(\log(2r_m+1)=o(H)\) as \(m\to\infty\). Connect flagged sites at max-distance at most \(r_m\). For any sufficiently late fixed \(m\), the probability of a component of diameter at least \(P d_m/8\) is at most \(\exp(-c_m P)\) for all sufficiently large \(P\), uniformly in cutoff. Indeed it would contain a simple path with at least \(P d_m/(8r_m)\) steps. There are at most \(V(2r_m+1)^{4k}\) paths of \(k\) steps, and each simple path costs at most \(\exp[-H^{3/2}(k+1)]\) by (14). Take the ceiling of the required length and use an initial segment. This covers in particular ranges that grow only as \(H^{o(1)}\). This estimate says nothing yet about transmission through unflagged sites, nor does it make a signed family of forced labels a probability law.

## Local changes and repair of large plaquettes

Here distances and lengths are in level-\(m\) steps unless noted. For vertex distances use the periodic max metric, and for link sets use the minimum distance of their endpoint sets. Write \(\mu\) for the **whole** level-\(m\) field law and \(V=(P d_m)^4\).

### 1. A uniform price for changing a finite set

**PROVED.** There are constants \(C_0,C_1\), independent of late levels, such that the decomposition of \(F\) into local terms can be chosen with
\[
  F=\sum_\lambda F_\lambda,\qquad
  \sup_e\sum_{\lambda:e\ {\rm read}}\|F_\lambda\|_\infty
           e^{u\,{\rm diam}_\lambda}\le b^{C_0},
       \qquad u\ge b^{-C_0}.                                      \tag{18}
\]
Here the diameter includes all endpoints read by the term. To see this, the row keep test reads to radius at most \(2+\lceil r_c\log(2/\tau)\rceil\) because the chord is at most two. Expand a row square as the double sum of inner products. Absolute summability follows from the row bounds. Each pair of paths, and likewise each atom, has all reads in a ball of radius at most \(R=O(1+r_c\log(2/\tau)+L')\) about the anchor, where \(L'\) is total path length including plaquette steps. This includes extra flag reads. One bond is seen from at most \(O((1+R)^4)\) anchors. Take \(u\) small enough that \(2uR\) consumes at most half the length exponent plus a bounded constant, and absorb the polynomial by the remaining exponential width, at cost polynomial in the reciprocal width and \(1+r_c\log(2/\tau)\). Slot bounds and the finite number of orientations suffice for the sup norms. The clip itself is bounded. For the regular terms a support covered by \(\nu\) connected-union \(B\)-balls has diameter at most \((2B+1)\nu\), since the graph of ball centers with edges of length at most \(2B+1\) is connected. Include one extra layer for flags. Retain a fixed fraction of the support exponent to sum over centers at distance \(d\) from \(e\), giving a convergent bound by a polynomial in \(1+B\) from the sum of \(\exp(-c' d/(2B+1))\). This proves (18) by S and \(H=b^{o(1)}\). In fact the choice just described gives \(u^{-1}=H^{o(1)}\), since this bound holds for the reciprocal path width, \(1+B\), and \(1+r_c\log(2/\tau)\). For these read conventions see Lattice/Support.lean 41–75 and RG/Masks.lean 85–111, 145–167.

Write \(W=\exp(-F)g\). The last noise formula gives
\[
 |\log W(U)-\log W(U')|\le 2c_p\beta_{N,p,m+1}
\]
for a single bond change when \(N>m\): each mixture component has this ratio bound. The band and S bound the right side by a polynomial in \(b\). At the bare level use the bounded number of incident plaquettes instead. Thus for \(k\) changed bonds,
\[
       |\log g(U)-\log g(U')|\le b^{C_1}k .                       \tag{19}
\]
This is a ratio bound on the **summed** gas. No lower bound on any particular signed activity is used.

### 2. A local repair lemma

**PROVED.** Subdivide the coarse torus into grid boxes with integer sides in \([t,2t]\), where \(t=\lceil K_0/\sqrt{\tau}\rceil\) and \(K_0\) is a sufficiently large fixed constant. Such a subdivision exists for late levels by distributing integer remainders, since \(P d_m/t\to\infty\). For a configuration mark the base of every plaquette of chord \(>t^{-2}\). Extra marks are allowed. There is a repair to a field with all chords \(\le\tau\), changing only bonds within distance \(O(t)\) of the marks. The repair can be performed separately on groups of marks farther than a fixed large multiple of \(t\) from one another. With the mark set fixed, the value at a repaired bond depends only on the field within \(O(t)\). We give the details because a sharp discontinuity at the clipping threshold would make an approximate repair inadequate.

Work with unit quaternions for \(SU(2)\). The quaternion chord and the specified faithful matrix chord are comparable. Near the identity this follows in exponential coordinates from the injective differential of the representation (its kernel would exponentiate into the kernel of the representation), and away from the identity by compactness and faithfulness. Both distances are bi-invariant. Constants below may depend on the fixed representation.

Select each grid cell of dimensions two, three and four containing any mark, including its boundary. Selection is upward closed among incident cells. Unselected cells have all internal plaquettes of chord at most \(t^{-2}\), and no selected face. Keep all grid one-dimensional edges with their subdivisions. Process selected cells in increasing dimension, keeping their boundary bonds as already assigned.

* In a rectangular two-cell of sides \(a,b'\), write its ordered boundary holonomy based at a corner as \(\exp X\) with \(|X|\le\pi\) in quaternion coordinates. With the axes ordered to traverse the boundary positively, assign horizontal bonds one and vertical bonds in column \(i\) the value \(\exp(i X/(ab'))\), with \(i\) the integer column index. This has the prescribed boundary holonomy and plaquette chords \(O(t^{-2})\). A gauge on the boundary matches the given boundary links exactly, by solving along the cycle starting with identity at the corner. Consistency at the last edge follows from equality of holonomies. Extend the gauge to the interior arbitrarily.
* For a three- or four-cell of dimension \(k\), suppose its boundary plaquette chords are \(\le C/t^2\). We show it can be filled with bound \(C'/t^2\), where \(C'\) depends on \(C\) but not \(t\). First gauge the boundary to have link chords \(O(1/t)\). On the bottom face use coordinate-order transport from a corner. An extra bond appended to a coordinate path can be commuted into place with \(O(t)\) plaquettes, so the gauged bond is small by bi-invariance and the triangle inequality. Extend this gauge up the sides by making the vertical bonds identity. Each horizontal side bond then changes by \(O(t^{-2})\) per height. This covers the rim of the top face. On the whole top face take a separate coordinate-order gauge. The relative gauge on its rim has adjacent increments \(O(1/t)\), because both systems of rim bonds have this bound.

  To match these gauges, the relative map from the rim to \(S^3\) extends over the top grid with increments \(O(1/t)\). Indeed rim graph distance is bounded by a constant times ambient max-distance. On the same face take coordinate paths, on incident faces go via their intersection, and on opposite faces use a detour of length \(O(t)\) when the distance is at least \(t\). Partition the rim into \(O(\xi^{-(k-2)})\) pieces of diameter \(O(\xi t)\) for fixed small \(\xi>0\) and large \(t\). Their images have diameter \(O(\xi)\). The \(\xi\)-neighborhood of the image has round volume \(O(\xi^{3-(k-2)})\), by the elementary ball volume bound on \(S^3\). As \(k-2<3\), a pole can be chosen a fixed distance away. Stereographic projection from this pole is Lipschitz on the image with bounded constant. Extend each real coordinate with the same Lipschitz bound \(C''/t\) by the infimum over rim points \(y\) of the value at \(y\) plus \(C''\,{\rm dist}(x,y)/t\). The inverse stereographic map has bounded derivative. This proves the extension and, by multiplying the top gauge by it, the asserted boundary gauge.

  Here is an explicit fill in that gauge. In centered box coordinates let \(\rho\) be max-radius rescaled to one at the boundary (divide each coordinate by its own half-side). Project the region \(\rho\ge1/3\) radially to the boundary and round to boundary grid vertices, fixing vertices already on the boundary. Adjacent projected vertices have bounded graph distance by the Lipschitz bound for the radial map on that region and the preceding face-path argument. For each edge with both ends projected use the boundary transport \(W_e\) on a bounded-length connecting path, with the edge itself on the boundary and inverses on reversal. These links have chord \(O(1/t)\). Around any plaquette so defined their product has chord \(O(1/t^2)\). In fact the concatenated boundary loop has bounded length. For large \(t\) the boundary faces it meets contain no opposite pair. Pick a common point of these faces within bounded distance by fixing their specified coordinates in one loop vertex. Coordinate-order paths from the common point to loop vertices stay in each face containing the vertex and common point. Each edge comparison therefore uses a bounded number of boundary plaquettes. Multiplying the comparisons proves the claimed bound.

  Take a Lipschitz scalar cutoff of \(\rho\), zero up to \(1/2\) and one at one, evaluated at the smaller endpoint radius, and call it \(\lambda_e\). Assign \(\exp(\lambda_e\log W_e)\) using the small logarithm, or identity where the cutoff vanishes. A plaquette with any nonzero cutoff lies wholly in the projection region for large \(t\). In oriented order its four initial logarithms sum to \(O(1/t^2)\), since the product differs from identity by that much and products of two logarithms cost \(O(1/t^2)\) by Taylor's formula. Multiplying by the cutoffs preserves this sum bound because the four cutoffs differ by \(O(1/t)\). Expanding the exponential product again gives the same curvature bound after tapering. Undo the boundary gauge, extended arbitrarily inside.

The finitely many dimension steps thus give a bound \(C_*/t^2\) with \(C_*\) independent of \(K_0,t\). Choose \(K_0^2\ge\max(1,C_*)\). Every plaquette lies in some four-cell. Cell interiors agree along the prescribed faces and no unselected cell is changed. A selected cell and all its subfaces lie within \(2t\) of one of its marks. Use fixed choices for identical local data in the construction. The asserted locality and independent switching follow, since cells selected by well-separated groups cannot meet. Only pointwise comparisons are needed, so no random choice of extension is involved. \(\square\)

**PROVED.** For every vertex set \(X\), the probability that all of \(X\) are marked by the threshold rule alone is at most \(\exp(-H^{3/2}|X|)\) for sufficiently late \(m\). This follows exactly as for (14) using (13), because \(t^{-2}\ge c_*\tau\) for a fixed \(c_*>0\). This slightly earlier marking threshold leaves room for the repair.

## A lower bound in the interacting theory

**PROVED for the represented \(SU(2)\) histories with S.** There exist fixed \(\epsilon,c,C>0\) such that, writing \(L=\lfloor b_m^\epsilon\rfloor\), at all sufficiently late \(m\), uniformly in the permitted \(P\) and \(N\ge m\),
\[
 \boxed{\displaystyle
   d_{\rm TV}(q_{P,N},S_2q_{P,N})\ \ge\
                    c\exp(-C P d_m/L).}                          \tag{29}
\]
In fact the central time slices of the slabs suffice. In **lattice steps** a rate valid at every sufficiently late mesh cannot stay bounded away from zero. In **physical units** this result only gives an upper bound of order \(d_m/L\) on a candidate decay rate. It is compatible with the target.

The proof first finds a signal at a time distance \(4L\) in lattice steps. It uses an approximately Gaussian curvature observable at wavelengths much longer than the path and noise ranges but still very short in physical units. The approximation will be made only at this short distance. Reflection propagates a strict lower bound to arbitrarily long distances on the same torus without accumulating approximation errors.

At the bare level we use the conventions \(F=\beta\sum s(U_\square),\ g=1\). In this calculation a negligible probability or error means \(O_D(b^{-D})\) for every fixed \(D>0\), uniformly in \(N,P\).

### The linear problem on the cover

**PROVED.** We use real link and oriented plaquette arrays on \(\mathbb Z^4\), with the standard counting inner products. Write \(d_0\) here for the forward gradient and \(d\) for the plaquette curl \((dv)_{ij}=\nabla_i v_j-\nabla_j v_i\), \(i<j\). This local use of \(d_0\) as an operator is independent of the mesh notation. The linearized kinetic form on plaquette arrays is
\[
 K=c_d I+\operatorname{ave}_{s} P_s^* R^* R P_s,\qquad
      (R f)_i(x)=\sum_j r_{ij} f_{a_{ij}}(x+y_{ij}).
\]
Here \(r_{ij}\), \(a_{ij}\), \(y_{ij}\) are respectively the row coefficient, slot axes and walk endpoint for row \(i\), entry \(j\). The map \(P_s\) permutes oriented cells by the signed coordinate transformation, with a minus sign when the ordering of the oriented face is reversed, and the unit base adjustments for reflected axes. This is the map on the linear curl, as is seen by summing the four signed bond values around a square. \(K\) acts identically in each color. At the bare level one may take \(K=I\). Otherwise RG/PathActions.lean 24–48, 140–172, 174–229 and S imply
\[
 K\ge c_d I,\quad K(0)=I,\quad
 c_d^{-1}+\sum_x (1+|x|)^a\|K(x)\|_{\rm ker}\le H^{o(1)}
                         \quad\text{for each fixed }a.           \tag{31}
\]
The middle expression \(K(0)\) is the Fourier symbol at zero. The last sum is over the translation-invariant convolution kernel. Indeed at zero the identity is precisely the kinetic normalization, conjugated by signed permutations and averaged. The length weights of the rows give the kernel bounds by convolution, even with a further factor \(\exp(u'|x|)\), \((u')^{-1}=H^{o(1)}\). In these estimates either fixed lattice norm may be used.

For a finitely supported two-form \(f\), define \(v(f)\) by Fourier multiplication on \([-\pi,\pi]^4\), ignoring the point zero,
\[
 v(f)=(d^*K d+d_0d_0^*)^{-1}d^*f,\qquad {\cal P}_K f=d v(f).
\]
These formulas apply componentwise to colors. At frequency \(k\) the gradient is the column with entries \(h_i=e^{\mathrm i k_i}-1\) and the curl is exterior multiplication by \(h\). Consequently \(d^*d+d_0d_0^*=|h|^2 I\) on links, by expanding the squared norm of the wedge product. The inverse above has norm at most \(c_d^{-1}|h|^{-2}\). The gradient part of the solution is zero by orthogonality, so \(d^*(Kdv(f)-f)=0\). In particular
\[
                  \langle Kdv(f),d x\rangle=\langle f,d x\rangle          \tag{32}
\]
for any finite link array \(x\).

The kernel of \(v\) and its lattice differences of orders \(j=0,1,2\) have bounds \(H^{o(1)}(1+|z|)^{-3-j}\) at displacement \(z\). To see this, on \(|k|\asymp a\le1\) the matrix being inverted and its derivatives of order \(p\) are \(O(H^{o(1)}a^{2-p})\), by (31). Differentiating the inverse identity inductively bounds inverse derivatives by \(O(H^{o(1)}a^{-2-p})\). The difference multipliers give total derivative bounds \(O(H^{o(1)}a^{j-1-p})\) for the multiplier in question. Use a smooth cutoff equal to one near zero and subtract its rescalings at successive dyadic radii to partition the punctured neighborhood, with a smooth remainder away from zero. On each annulus integration by parts \(p\) times in the largest coordinate of \(z\), or absolute integration, gives a bound \(C_p H^{o(1)} a^{3+j}(1+a|z|)^{-p}\). Sum with fixed \(p>3+j\). This also proves convergence of the defining Fourier integrals.

### Wave packets on single slices

**PROVED.** Choose a real smooth function \(\phi\) compactly supported in \((-1,1)^3\), odd in the first coordinate, with nonzero first moment in that coordinate. For instance multiply a nonnegative even bump by the first coordinate. Use axes 1,2 for spatial plaquettes. For center time \(a\) and spatial center zero set
\[
 f_a(\boldsymbol x,t)_{12}=\mathbf1_{\{t=a\}}L^{-1}\phi(\boldsymbol x/L),
 \qquad (f_a)_{ij}=0\quad(ij\ne12).
\]
Throughout take \(a=0\) or \(4L\). Use \(f\) for a linear combination of these arrays with bounded fixed color coefficients, allowing the two coefficients to differ. It has zero sum, \(\|f\|_1\le C L^2\) and absolute first moment at most \(C L^3\). For \(v=v(f)\) the kernel estimates and the zero sum imply
\[
 \|v\|_\infty\le H^{o(1)}C L^2,\qquad
 |v(z)|\le C H^{o(1)} L^3 |z|^{-4},\quad
 |dv(z)|\le C H^{o(1)} L^3 |z|^{-5}\quad (|z|\ge 20L).           \tag{33}
\]
For the last two estimates subtract the kernel at \(z\) and sum consecutive first differences along paths of length \(O(L)\) to each shifted argument.

For the scalar packets the limiting covariance is
\[
 \langle f_a,{\cal P}_K f_{a'}\rangle\ \longrightarrow\
 D(s)=\int_{\mathbb R^3}
     |\widehat\phi(u)|^2\,\frac{u_1^2+u_2^2}{2|u|}\,
        e^{-|u|s}\,\frac{du}{(2\pi)^3},\qquad s=|a-a'|/L .        \tag{34}
\]
Here \(\widehat\phi(u)=\int e^{-\mathrm i u\cdot x}\phi(x)\,dx\). In particular \(D(0)>D(4)>0\), since the first moment ensures the transform is nonzero on an open set off the zero axes of the numerator.

For details change variables in the Fourier integral to \(k=(u,w)/L\), with \(w\) the time frequency in the new units. The spatial packet transform divided by \(L^2\) tends to \(\widehat\phi(u)\) by Riemann summation and is bounded by \(C_p(1+|u|)^{-p}\) for each \(p\). This follows by applying \(p\) spatial differences to the sampled smooth function and using \(|e^{\mathrm i x}-1|\ge 2|x|/\pi\) on the frequency interval. The \(L^4\) factor cancels the volume rescaling. The \(12,12\) entry of \({\cal P}_K(k)\) is bounded by \(C c_d^{-1}|u|^2/(|u|^2+w^2)\), by the inverse bound and the two derivatives in \(d^* f\). On \(|(u,w)|\le L^{1/2}\), (31) gives \(K(k)=I+O(H^{o(1)} L^{-1/2})\) uniformly. Here the preceding multiplier bound holds with a fixed constant, and its pointwise limit away from zero is \((u_1^2+u_2^2)/(|u|^2+w^2)\). Indeed the scaled gradient tends to \(\mathrm i(u,w)\). Outside that region the absolute integral tends to zero. For \(|u|\) large use the arbitrary spatial powers and integrate in \(w\) at cost \(C |u|\). For \(|w|\) larger than a fixed multiple of \(L^{1/2}\) use \(C |u|^2 L^{-1/2}\) for the integrated bound. Both absorb \(c_d^{-1}=H^{o(1)}\). Finally integrate the time phase using the inverse Fourier transform of \(1/(w^2+|u|^2)\), which follows by directly transforming \(e^{-|u||s|}/(2|u|)\). This proves (34), uniformly for all the kinetic arrays in the hypotheses.


### Local change of variables in the nonlinear law

**PROVED.** At level \(m\) write \(\beta=\beta_{N,p,m}\). Define \(X_a\) to be the color vector obtained by summing \(\sqrt\beta\) times the projected \(12\)-plaquette curvatures on slice \(a\) with the coefficients \(f_a\), parallel transported to \((0,a)\) on spatial coordinate-order paths. In joint characteristic functions transport \(X_{4L}\) further to \((0,0)\) along the time axis. The individual norms and rotation-invariant tests then still use just single slices. Write \(Y_f\) for the real pairing of these two vectors with their chosen color coefficients. Set \(R_*=\lceil L^6\rceil\). For \(J_0=1\), or a bounded test \(|J_0|\le1\) of the packets translated together through a spatial distance at least \(d_m\) in mesh units, we will prove
\[
 \mathbb E[J_0 e^{\mathrm i Y_f}]=
           \mathbb E[J_0]\,e^{-\langle f,{\cal P}_K f\rangle/2}+o(1).       \tag{35}
\]
All errors as \(m\to\infty\) are uniform in \(P,N\), bounded color coefficients and \(J_0\). No exterior values are prescribed. In particular \(J_0\) may involve the spatially shifted packets. The cube and all polynomial-size buffers used below embed without wraparound for late \(m\), since \(d_m=\exp((b_m-\bar\beta)/g_G)\).

**Reduction to a local conditional integral.** We give the argument here without any expansion of the signed labels. The extension to general remote multipliers will be proved after (30) in Part II.

Use only the marks from step 2, with set \(Y\). Repairing them all gives \(g=1\), hence
\[
                0\le-\log g(U)\le b^C |Y|
\]
by (19), since there are at most \(C(1+t)^4 |Y|\) changed bonds, a polynomial in \(b\) per mark. The mean of the upper bound is negligible **per site** by (13). Choose centers for simultaneous copies of the radius-\(R_*\) cube by a greedy packing on the torus. Exclude any other center within \(10R_*\) of a chosen center or its translate by either sign of the packet displacement. This gives at least \(c V/R_*^4\) centers by covering at maximality. All cubes are separated, and each remote packet is outside their union. Inside each cube select all bonds based in its inner half as the movable set \(A_i\). Condition on all other links and the entire mark set. This condition on the marks factors over the \(A_i\), since no plaquette or mark test can read two of them.

Compare the conditional law of the movable sets with the product of the following laws. On each \(A_i\) use Haar, impose its mark constraints, and include the exponential of minus the terms of \(F\) reading it of diameter at most \(R_*\). Normalize separately. The product is well-defined almost surely by positivity and disintegration. Conditional on the given data the omitted \(F\)-terms vary by at most \(C V b^C e^{-uR_*}\) by (18), with \(u^{-1}=H^{o(1)}\) as established after (18). Thus the log ratio of the true conditional density to this product has modulus bounded by \(b^C |Y|+ C V b^C e^{-uR_*}\), by the oscillation bound before normalization. Its mean is negligible per site. Relative entropy to a product dominates the sum of the relative entropies of the marginals, by subtracting the latter and obtaining the nonnegative entropy to the product of the true marginals. Hence at some center \(i\), the mean conditional TV of the \(A_i\) marginal from the stated reference law is negligible. Use \(2d_{\rm TV}^2\le D\), then Cauchy–Schwarz and the packing count. For this inequality project the two laws onto the set where the first density exceeds the second and its complement. The binary relative entropy as a function of the first success probability has minimum zero at equality and second derivative \(1/u+1/(1-u)\ge4\). This proves the inequality by integration and data processing, the latter by conditional Jensen.

Replace just that marginal by the reference draw, retaining the conditioning data and discarding the other movable sets. Work in coordinates centered on the chosen cube. All packet reads relevant to (35) are retained. In particular \(J_0\) is in the conditioning data when it is not constant. Expectations of bounded tests of these data and the selected draw change by a negligible amount. This is also true for functions bounded by a fixed polynomial in \(b\). Denote by \(W_{\rm loc}\) the conditional reference weight, namely the indicated mark indicator times the exponential of minus the retained \(F\)-terms. In a change of variables the normalizing integral cancels.

Here are details of the error controls. We take \(0<\epsilon\) sufficiently small, and use \(\theta=b^{-1/8}\) as the step of a change of variables. Bounds denoted by \(\operatorname{poly}(R_*,H)\) below have fixed finite degrees independent of \(\epsilon\). We will only need to choose \(\epsilon>0\) once, after the bounds are specified. In particular \(H=b^{o(1)}\), while \(H^C=o(L)\) for each fixed \(C\).

Let \(v_c\) be \(v(f)\) multiplied by a scalar cutoff of the base point equal to one inside radius \(R_*/8\), vanishing beyond \(R_*/4\), with adjacent increments \(O(1/R_*)\), using max-radius. Use a coordinate-order tree from zero in the cube, taking time first and then the spatial coordinates, allowing either sign on each axis. Each path to a vertex consists of the corresponding signed coordinate segments. Its prefixes are tree paths too. Gauge by these path holonomies, with root gauge identity, so the tree links become identity. Denote the gauges by \(g_z^{\rm tr}\), so the transformed bond \(e=(z,z')\) is \(g_z^{\rm tr}U_e(g_{z'}^{\rm tr})^{-1}\).

Use the following map \(\Psi\) on the original links. On \(e\) in the support of \(v_c\), left multiply in the original tree gauge by \(\exp(\theta v_{c,e}/\sqrt\beta)\) in Lie coordinates. In the original variables this is left multiplication by that element conjugated back by \(g_z^{\rm tr}\). On tree edges always perform the prescription **in the parent-to-child orientation**, using \(-v_{c,e}\) for the reversed positive edge. Indeed in the original tree gauge the tree bond equals identity, so this gives precisely the specified change of the positive bond in that gauge as well. All other links are fixed. This map is invertible and preserves product Haar exactly. Apply the change first conceptually as a triangular map on the tree variables ordered by increasing depth. The multiplying element uses only old ancestor values. The nontree changes use only old tree values besides the link being translated. Successive inversion and Haar invariance (also on reversed edges) prove the assertion. This deals with the possible dependence of a moving frame on the field.

Require all plaquettes in and touching the radius \(R_*\) cube to have chord \(\le t^{-2}/2\), calling this event \(E\). Its complement has negligible probability under the reference draw averaged over the conditioning data, by (13) and the marginal comparison. The changes of **ungauged** links under \(\Psi\) or its inverse have chord at most \(C\theta H^{o(1)}L^2/\sqrt b=o(t^{-2})\) by (33) for small \(\epsilon\). Thus no marks change on \(E\). The tree paths for the change lie in the movable set and the triangular inversion preserves the conditional product Haar there. At the image the stricter event with \(t^{-2}/4\) lies inside \(\Psi E\) on the allowed domain, because inversion preserves the marks there too. Its complement is again negligible after averaging.

On \(E\) let \(x_e\) be \(\sqrt\beta\) times the Lie logarithm of the original tree-gauged link, extended by zero beyond the cube. All the internal link chords are \(O(R_* H/\sqrt b)\), by commuting a final bond through a coordinate-order path at a cost of \(O(R_*)\) plaquettes. Hence \(|x_e|\le C R_* H\). At plaquettes internal to the cube,
\[
       |(dx)_p|\le C H,\qquad
       Y_f=\langle f,dx\rangle+O(b^{-1/2}\operatorname{poly}(R_*,H)).       \tag{36}
\]
In fact the first-order plaquette in this gauge is the signed sum of the four logarithms. The matrix product differs from identity plus this sum by \(O(R_*^2 H^2/b)\). The projection in Gauge/Colors.lean 45–76, 91–121, 156–177, Gauge/Curvature.lean 47–73, 75–96 is the normalized skew projection, with derivative identity on these Lie coordinates and norm bounded by chord. This proves the first bound using the chord condition and \(R_*^2 H^2/\sqrt b=o(1)\). The packet paths are in the tree, which gives the second bound by summation. For \(\Psi U\) use the **old** gauge. Products of the multipliers and old links have first-order scaled term \(x+\theta v_c\), with errors of the same polynomial type. The packet transports in this gauge now differ from identity by \(O(b^{-1/2}\operatorname{poly}(R_*,H))\) by the path length bound. Consequently
\[
 Y_f(\Psi U)-Y_f(U)=\theta \langle f,dv_c\rangle+
                   O(b^{-1/2}\operatorname{poly}(R_*,H)).
\]
Here \(\langle f,dv_c\rangle=\langle f,{\cal P}_K f\rangle=:D_f\), because the cutoff equals one around the packets.

In the same notation we have the following estimate for the change of \(F\). It applies equally to just the retained terms in \(W_{\rm loc}\), since omitted terms touching the changed bonds contribute a negligible difference by (18). To use the formula on the full torus, complete the discarded movable sets arbitrarily.
\[
 F(\Psi U)-F(U)=\theta\langle Kdv_c,dx\rangle+
       O\big((\theta^2+b^{-1/2})\operatorname{poly}(R_*,H)\big).             \tag{37}
\]
To justify this on the full torus, first retain in the difference of the principal actions only terms reading changed bonds. Drop paths of total length above \(R_*/20\) in the expanded rows and in the atoms. The difference error is negligible by the proof of (18), since the reciprocal length width and the keep radius are \(H^{o(1)}\) and \(R_*\) grows as a positive power of \(b\). The same tail argument applies to the corresponding quadratic forms with the zero-extended \(x\), since \(v_c\) is supported inside radius \(R_*/4\). There is no volume factor other than a polynomial in \(R_*\) from the changed bonds. All remaining affected tests see healthy fields on both sides, so their masks and row selectors equal one. They lie strictly inside the cube. Signed channels only permute the linear curls as in (31).

For clarity, a walk or product of \(a\) matrices differing from identity by at most \(M/\sqrt b\) has a remainder after the linear terms bounded by \(C (aM)^2/b\) when \(aM/\sqrt b\le1\). This follows by summing products with at least two increments, including the Taylor remainders for exponentials. Here \(a=O(R_*)\), \(M=O(R_*H+H^{o(1)}L^2)\). The chord square to second order is the squared physical Lie norm by the color normalization. Transport along a walk changes a projected curvature by at most a constant times the walk's deviation from identity times the curvature norm. Thus the clipped direct part and the retained row squares times \(\beta\) give the two quadratic forms \(\langle d x,Kd x\rangle/2\) and \(\langle d(x+\theta v_c),K d(x+\theta v_c)\rangle/2\) in their difference, up to \(O(b^{-1/2}\operatorname{poly}(R_*,H))\). Row coefficient absolute sums are \(H^{o(1)}\), there are \(O(R_*^4)\) relevant anchors, and the quadratic-in-\(\theta\) term costs \(O(\theta^2\operatorname{poly}(R_*,H))\). Cubics and quartics times \(\beta\) and the two-slot terms without \(\beta\) have combined absolute cost \(O(b^{-1/2}\operatorname{poly}(R_*,H))\) there, by the slot bounds. The affected regular terms cost at most \(O(b^{-11/10} H^{o(1)} R_*^4)\) by their anchored support bound as in (18). This proves (37), using only absolute estimates on these remainders. For the bare law the direct chord expansion alone suffices.


To replace \(v_c\) by \(v\) in (37), use (33). Outside radius \(R_*/8-O(1)\), the error in the curl has sup norm at most \(C H^{o(1)}L^3 R_*^{-5}\), including the cutoff derivative. Inside it is zero. Thus the same sup estimate holds after applying \(K\), by (31). On the other hand \(\|dx\|_1\le C H R_*^4\) by (36), allowing \(O(R_* H)\) on the \(O(R_*^3)\) boundary plaquettes of the zero extension. The product \(O(H^{1+o(1)} L^3/R_*)\) tends to zero. Equations (32) and (36) give
\[
                     \langle Kdv_c,dx\rangle=Y_f+o(1).
\]

Now all polynomial bounds above have fixed degrees. Choose \(\epsilon>0\) sufficiently small that the conditions on the matrix expansions and the mark preservation hold, and that \(\theta\) times every such polynomial, including the square of the bound \(C H L^2+1\) on \(|Y_f|\) from (36), tends to zero. This is possible since \(R_*=O(b^{6\epsilon})\) and \(H=b^{o(1)}\). In particular \(b^{-1/2}\) times every such polynomial is \(o(\theta)\). By (37) and Taylor expansion of the retained weight, uniformly on \(E\),
\[
 \frac{W_{\rm loc}(\Psi U)}{W_{\rm loc}(U)}=1-\theta Y_f+o(\theta),\qquad
     Y_f(\Psi U)=Y_f+\theta D_f+o(\theta).
\]
\(D_f\) is bounded by (34). For \(0\le q'\le1\), integrate the change of variables in \(J_0 e^{\mathrm i q' Y_f}\) from \(E\) to \(\Psi E\). The errors from their complements are negligible, including for first moments since globally \(|Y_f|\le C\sqrt b L^2\). The variable \(J_0\) is unchanged. Average over the conditioning data. Subtraction and division by \(\theta\) give
\[
 \mathbb E[J_0 Y_f e^{\mathrm i q'Y_f}]
                =\mathrm i q' D_f\,\mathbb E[J_0 e^{\mathrm i q'Y_f}]+o(1)
\]
uniformly on this interval. Equivalently the derivative of
\(e^{q'^2D_f/2}\mathbb E[J_0 e^{\mathrm i q'Y_f}]\) is \(o(1)\). Integration proves the formula for the reference draw. Return to the true marginal at negligible cost and translate back by stationarity to get (35). This finite-change proof requires no differentiability of the forced terms at the flags.

### Reflection and propagation of the signal

**PROVED.** Use the real function
\[
             \mathcal B(X)=\int_{\mathbb S^2}\cos(u\cdot X)\,d\sigma(u)
\]
with rotation-invariant probability \(\sigma\) on the unit sphere of the three colors. It is invariant under all orthogonal changes of frame, so \(\mathcal B(X_a)\) is a bounded function of its own slice alone. Put \(B_a=\mathcal B(X_a)\), and use \(S B_a\) for the shifted packet. By (34)–(35) and the cosine product formula,
\[
 \begin{aligned}
 \mathbb E B_0&\longrightarrow e^{-D(0)/2},\\
 \mathbb E[B_0 B_{4L}]&\longrightarrow
       e^{-D(0)}\iint \cosh(D(4)u\cdot v)\,d\sigma(u)d\sigma(v),\\
 \mathbb E[B_0\, S B_{4L}]&\longrightarrow e^{-D(0)} .
 \end{aligned}
\]
For the last line take the shifted observation as \(J_0\) and use spatial translation symmetry. The middle limit strictly exceeds the last, since \(D(4)>0\) and \(u\cdot v\ne0\) on a set of positive measure.

Let \(F_a=(B_a-S B_a)/2\), translating the single-slice definition to any integer time \(a\) in coarse units. It has modulus at most one and is odd under \(S\). Set \(n_m=P d_m\) and \(c_j=\mathbb E[F_0 F_{2j}]\). By simultaneous spatial symmetry and the preceding strict inequality, \(c_{2L}\ge c_*>0\) uniformly at sufficiently late levels, where we can take \(c_*<1\).

For integers \(j\) between \(L\) and \(n_m/4\), these correlations are nonnegative, and \(c_j^2\le c_{j-1}c_{j+1}\) for the interior indices. In fact cut the fine time circle at zero and half-period. \(F_j\) and its reflection \(F_{-j}\) are in the two open halves including their entire input cones, since \(R_m d_m=O(J(m)+1)=o(L)\). Reflection acts as the identity on spatial link directions. Their product has expectation the squared \(L^2\) norm of the conditional mean of \(F_j\) given the cut slices. Similarly \(\mathbb E[F_{-(j-1)}F_{j+1}]=c_j\) is the inner product of the two conditional means at \(j-1,j+1\). Apply Cauchy–Schwarz.

Positivity at \(2L\) thus propagates throughout this interval, and successive differences of \(\log c_j\) are nondecreasing. Since \(c_L\le1\), for \(j\ge2L\) in the interval
\[
 \log c_j\ \ge\ \log c_{2L}
       +\frac{j-2L}{L}(\log c_{2L}-\log c_L)
       \ \ge\ (j/L)\log c_* .
\]
Finally the product \(F_0F_{n_m/2}\) changes sign under the relative shift, so \(\delta\ge c_{n_m/4}\) by the bounded test definition of TV. This proves (29). \(\square\)

## From a finite signal to full spatial distinguishability

### A seed in a finite box

**PROVED.** First work on the original \(P\)-cube. Take \(B_a\) as in (29) and put \(D_a=B_a-\sigma_1 B_a\). In level-\(m\) lattice steps the displacement \(d_m\) is much larger than \(R_*\). Hence (34)–(35) give
\[
                         \mathbb E[D_0 D_{4L}]>0 .                \tag{39}
\]
Indeed either sign of the shift gives the product limit in the last line of the packet calculation, and the two terms without a relative shift have the strictly larger middle limit. No involution property of \(\sigma_1\) is needed.

Let \(a_0\) be the conditional expectation of \(B_0\) given the fine field, integrating only the block randomness. Denote \(f=a_0-\sigma_1 a_0\), and by \(f'\) its translate by \(4L\) coarse steps in time. These are real, bounded, gauge-invariant functions of finitely many fine links, by kernel equivariance and gauge invariance of the observable. They satisfy
\[
                         \mathbb E_{\rm cube}[f f']>0 .           \tag{40}
\]
In fact \(4L>2R_m d_m+2\) eventually and the two cones are disjoint, giving (40) by (39). All these functions are defined by the same local rules in the larger rectangular boxes. Equivariance on their patches can also be obtained by extension into the original cube, since every read fits. In particular the function for the opposite time is the time reflection of \(a_0\) or \(f\), as appropriate.

Put \(n=P d_N\) in fine steps. The support of \(f\) fits strictly inside a strip \(-r<t<r\) with spatial max-radius \(b_0\), where \(r/d_N=o_m(1)\) and \(b_0/d_N\le 1+o_m(1)\) uniformly in \(N\ge m\). For example take
\[
 r=\lceil R_m d_N\rceil+3,\qquad
 b_0=\left\lceil(1+R_m+(L+3)/d_m)d_N\right\rceil+3 .
\]
In these estimates \(o_m(1)\) tends to zero with \(m\). The entire support of \(f'\) lies outside \([-r,r]\) for late \(m\). We will use \(b_0+4r+10<n/2\), true even at the smallest allowed \(P\) for late \(m\).

### Infinite spatial limits and an inversion fact

**PROVED.** Hold \(P,N,m\) fixed. From any sequence of larger spatial tori take a subsequential local weak limit \(\eta\) of the fine fields on \(\mathbb Z^3\times(\mathbb Z/n)\), by compactness of the countable product. This state is translation invariant and invariant under site-plane reflections in time. On a finite set of bonds its conditional law given the others is product Haar times the normalized Wilson factors on the plaquettes touching the set. Indeed that identity holds on the tori for continuous local tests on both sides and passes to the limit by continuity of the finite conditional integral. Approximation or a monotone class argument extends it to bounded measurable functions. We refer to this finite conditional law as the Gibbs rule. It implies upper and strictly positive lower density bounds on every given finite set, uniform in the exterior values and the spatial volumes, since the price is bounded. These bounds may depend on the fixed \(N,P\) and the set. In particular the original local convergence holds against **any bounded measurable function on a fixed finite set**, by continuous approximation in product Haar \(L^1\). This applies to local block probabilities even at branch changes.

For any time reflection \(\Theta\) across a fine slice and its opposite, the form \(\mathbb E_\eta[F\,\Theta H]\) on real functions of one closed half (including the spatial links on its boundary) is symmetric and positive semidefinite. This is the finite-volume conditional independence argument in the cut rule, followed by local convergence and \(L^2\) approximation. The Gibbs rule also gives invariance under gauges at any finite set of vertices, by changing variables on all incident bonds.

Write \(X_t\) for the spatial array at time \(t\), and \(u_t\) for the temporal links from \(t\) to \(t+1\). A closed time strip includes its \(X\)'s and the \(u\)'s between successive slices, with no outgoing links. A proper strip uses at most \(n-1\) steps, so even at maximal length one temporal layer is omitted.

We give a way to extend a zero marginal of a finite signed measure \(\nu\) on fine configurations. We will use \(\nu=h\eta\) or \(\nu=h f\eta\), with \(h\) integrable and measurable outside every finite set of links (a tail variable). In the following step take a finite set \(E\) of spatial edges on slice \(t\), with values \(x=X_{t,E}\). The density multiplying \(\eta\) must be measurable off these links. Suppose \(\nu\) has zero marginal on some known links, including \(x\), all their spatial plaquette neighbors, \(u_t\) at their endpoints and the matching \(X_{t+1,E}\). Let
\[
               y=(u_{t-1}^{-1}\cdot X_{t-1})_E
\]
be the preceding links transported to slice \(t\), using the site gauge convention of the transfer proof. Then \(\nu\) still has zero marginal upon adding \(y\) to the known data.

To prove the step, write \(z\) for the known data except \(x\). The finite Gibbs rule gives the joint signed marginal on \((x,z,y)\) as
\[
          dx\, A(x,z)\, C_E(x,y)\,d\omega(z,y),\qquad
           C_E(x,y)=\prod_{e\in E} e^{-\beta s(x_e y_e^{-1})}.
\]
Here \(A\) contains the spatial and forward plaquettes, known and bounded away from zero. The finite signed measure \(\omega\) is obtained by projecting the off-\(x\) law weighted by the multiplier and divided by the conditional normalizing integral. Its total variation is finite by the density bounds. Dividing the zero \((x,z)\) marginal by \(A\) and restricting \(z\) to any measurable set shows that a signed \(y\)-measure integrates \(C_E(x,y)\) to zero for Haar-a.e. \(x\), hence for every \(x\) by continuity.

The transform by \(C_E\) is injective on finite real signed measures. Embed the link tuple in the direct sum of the real matrix spaces with the normalized inner product used for \(C\). Up to a positive constant \(C_E\) is \(e^{\beta\langle x,y\rangle}\). Pair the zero transform with the same signed measure. The series then sums the squared norms of all its tensor moments with strictly positive coefficients, by \(\beta>0\). Thus each moment vanishes. Real polynomials separate points by faithfulness and are dense in continuous functions on this compact set by Stone–Weierstrass. The measure is zero. This proves \(\omega=0\) by rectangles and proves the extension step.

One may add a whole set of transported links by applying the step to every finite subset and using uniqueness of finite signed measures on cylinder sets. When the preceding slice is new, and the signed law invariant under gauges there, one can further add the actual preceding spatial links and the intervening temporal links at their endpoints. Under a gauge at a new vertex the transported links stay fixed while the corresponding temporal link is translated freely. No old known link is touched. Haar averaging on finite sets then adjoins the temporal links with product Haar and undoing the transport recovers the spatial links. Both arguments work in reversed time too. The statement about new vertices will be used only when none of the old data touches them.


### Spatial averages inherit time reflection positivity

**PROVED.** Let \(\mathscr P\) be the orthogonal projection in \(L^2(\eta)\) onto invariants under spatial translations through whole coarse steps in the three coordinates. This is also conditional expectation on the corresponding invariant sigma-field. It is the \(L^2\) limit of spatial averages over growing cubes of such translations. Indeed on differences \(F-UF\) for unit translation operators in this subgroup the averages tend to zero by the boundary-to-volume bound, and the closed span of differences is the orthogonal complement of the invariants. Every invariant is a tail variable up to completion. Approximate it in \(L^2\) by functions of finitely many links and translate the approximants off any prescribed finite set. This also makes invariant multipliers unchanged a.s. by each finite gauge transformation.

For a proper time strip of at least one step, its space of invariant \(L^2\) functions is the same for every such strip. To prove this, start with a two-slice strip \((X_t,u_t,X_{t+1})\). If an invariant \(h\) is orthogonal to its invariant space, it is orthogonal to all functions of this strip since spatial averaging stays in the strip. The signed measure \(h\eta\) has zero strip marginal. By the extension step it has zero marginal on every larger proper strip obtained by adjoining new slices one at a time. This reaches every adjacent pair, choosing either direction of extension, and then every proper strip starting from an adjacent pair in it. Thus the orthogonal complements inside the invariant space are equal, as claimed. Denote the common invariant sigma-field on these strips by \(\mathcal I\), up to completion. In particular \(\mathscr P F\) is \(\mathcal I\)-measurable for any function \(F\) of a proper strip in \(L^2\).

Every time reflection \(\Theta\) as above acts trivially on \(L^2(\mathcal I)\). It preserves the space because it permutes strips and commutes with spatial translations. For \(h\) in this space, \(h-\Theta h\) is representable on either closed half. Reflection positivity applied to it gives \(-\|h-\Theta h\|_2^2\ge0\). It follows that for nonnegative bounded \(h\) in \(\mathcal I\),
\[
                \mathbb E_\eta[h\,F\,\Theta F]\ge0              \tag{41}
\]
for any bounded real \(F\) on a closed half, by applying reflection positivity to \(\sqrt h F\). The polarized form is again symmetric. In particular this argument allows spatial phase coexistence. It makes no ergodicity or uniqueness assumption.

### Strictness and the last temporal layer

**PROVED.** Use reflection \(\Theta\) through time \(n/4\), exchanging the packet at zero with that at \(n/2\). We claim
\[
                         \mathscr P(f\,\Theta f)>0
                                     \quad\eta\text{-a.s.}        \tag{42}
\]
The product fits in a proper strip, so its projection is in \(\mathcal I\). By (41) it is nonnegative. If its zero set had positive probability, let \(h\) be that set's indicator. Cauchy–Schwarz in (41) implies that the signed law \(h f\eta\) has zero marginal on the entire opposite closed half. We now show this would force a local identity contradicting (40).

Extend that zero marginal by adjoining full slices from both ends until the known strip runs from \(r\) around the long way to \(-r\). This is permitted because the spatial links used for inversion are outside the support of \(f\), and the signed measure is invariant under finite gauges. For the remaining time steps we extend only at spatial points far from \(f\). Write \(V(a)=\{x\in\mathbb Z^3:|x|_\infty>a\}\) and \(E(a)\) for the edges with both endpoints in \(V(a)\). Every vertex of \(V(a)\) is incident to such an edge.

Starting at \(t=r\) move backwards. At step \(j\) from \(t=r-j\) put \(a_j=b_0+2j\). We know at least \(X_{t,E(a_j)}\) and the corresponding forward temporal links and next slice. Apply inversion to finite subsets of \(E(a_{j+1})\). All required spatial neighbors belong to \(E(a_j)\), and \(f\) uses none of the inverted links. Until reaching the preexisting slice \(-r\), the new-vertex gauge argument adds the spatial exterior \(E(a_{j+1})\) of the preceding slice and all intervening temporal links on \(V(a_{j+1})\). At the last step the preceding slice \(-r\) is already known. We obtain zero signed marginal including
\[
             (u_{-r}^{-1}\cdot X_{-r})_{E(a_{2r})},
\]
in addition to the known data, but cannot now use the new-vertex argument.

For \(SU(2)\) these last data determine \(u_{-r}\) on \(V(a_{2r})\) up to simultaneous multiplication by \(-1\), almost surely. In fact the exterior graph is connected. The ratio of two solutions is a site gauge stabilizing the known \(X_{-r}\) there. Such a gauge is determined by its value at one vertex and this value must commute with all loop holonomies there. Choose two fixed loops based there with independent edge sets except possibly the vertex, for instance disjoint-edge squares in the exterior. Their holonomies fail to commute almost surely. Under Haar this follows by conditioning on one noncentral quaternion, whose commuting partners lie on a circle of Haar measure zero, and the true finite marginal is absolutely continuous. A unit quaternion commuting with two noncommuting quaternions has vector part parallel to both of their nonparallel vector parts, so is \(1\) or \(-1\). Propagating along edges proves the assertion. The recovery modulo this two-element ambiguity is measurable. On the compact sets where the chosen commutator has chord at least \(1/j\), the map from the known slice and the temporal links modulo simultaneous sign to the slice and transported links is a continuous injection of a compact space into a Hausdorff space. Its inverse on the image is continuous. Take the countable union.

Consequently the signed marginal integrates to zero every bounded function of the exterior data invariant under that simultaneous sign. For precision, let \(\mathcal A\) be the finite set of still internal bonds. Its complement is the long known closed time strip together with, in the remaining strip, spatial links on \(E(a_{2r})\) and temporal links at \(V(a_{2r})\), including the last layer there. These data or their sign quotient were all recovered above. The support of \(f\) lies inside \(\mathcal A\). Let \(D\) be its conditional mean in \(\mathcal A\) by the finite Gibbs rule. This is a bounded function only of a finite boundary. It is invariant under the remaining ambiguity. Indeed multiply the whole temporal layer \(u_{-r}\) by the central element \(-1\), changing the internal variables of integration at the same time. All Wilson plaquettes and product Haar are unchanged, and \(f\) is supported strictly inside \((-r,r)\). Thus
\[
             0=\mathbb E_\eta[h f D]=\mathbb E_\eta[h D^2].
\]
Since \(h\) is a tail variable of positive mean, the finite boundary marginal of \(h\eta\) dominates a positive multiple of Haar by the Gibbs rule. Hence \(D=0\) for Haar-a.e. value of its finite boundary. The region and all its touching plaquettes fit in the \(P\)-cube by \(b_0+4r+10<n/2\). Its finite conditional rule, with the same \(\beta\), and the local function \(f\) are identical there. The cube boundary marginal is absolutely continuous. It follows that the cube conditional expectation of \(f\) given the exterior of \(\mathcal A\) vanishes. But \(f'\) is exterior, contradicting (40). This proves (42).


### A distinguishing event

**PROVED.** Consider the spatial average over a large cube of coarse translations of
\[
                      (B_0-\sigma_1 B_0)\,B_{n_m/2}.
\]
Compare this with the same statistic after the relative shift, thus with the final factor replaced by \(\sigma_1 B_{n_m/2}\). Use the convention for the sign of \(\sigma_1\) on observables matching the shift of the sample. In the infinite spatial limit built from \(\eta\), the two conditional expectations given the fine field are the corresponding spatial averages of \(f\,\Theta a_0\) and \(f\,\Theta(\sigma_1 a_0)\). This follows by independence of the block inputs across the two time halves. Each average differs from its conditional expectation by a quantity tending to zero in \(L^2\). Indeed at fixed \(P,N\) only boundedly many other summands per summand can share any block randomness, by the finite cone bound. Hence the conditional variance is \(O_{P,N}(1/\text{number of summands})\).

The two \(L^2\) limits are therefore \(\mathscr P(f\,\Theta a_0)\) and \(\mathscr P(f\,\Theta(\sigma_1 a_0))\). Their difference is strictly positive by (42). Their sum is zero. To see this, the projected bilinear form \(\mathscr P(F\,\Theta H)\) for these packet functions is symmetric, since reflection fixes \(\mathcal I\) and the product lies on a proper strip. It is unchanged by simultaneous translation by \(\sigma_1\). Expand the sum, using \(f=a_0-\sigma_1a_0\), to get zero. The limits thus have opposite strict signs almost surely. The event that the average is positive has probability tending to one in the first experiment and zero in the second.

For each fixed averaging cube this event uses finitely many observed links. Its probability in the spatial tori converges to that just analyzed along the chosen subsequence, by the finite-read property and local convergence against bounded measurable functions of the fine field. Thus the subsequential lower limit of TV is at least the probability difference for every fixed averaging cube, hence at least one. Every initial sequence admitted such a subsequence. This proves (38). \(\square\)

**PROVED scope of the argument.** The only input for (38) from a represented weak-field estimate was a strictly positive finite-box signal (40) with the indicated geometric fit. All subsequent strictness arguments are at finite cutoff. In particular (38) must not be read as a lower bound on a cube whose spatial volume is only \(P^3\) in physical units. An arbitrarily small positive invariant signal in (42) suffices when the spatial averaging volume can be chosen after fixing \(P,N\).

# Part II. Transfer estimates and extensions of the local analysis

## The two gaps and the spatially odd part of transfer

### A comparison without a count of slab observables

**PROVED.** Put \(n=P d_N\). Choose integer \(k=\lceil(P/16+R_m)d_N\rceil+1\). For large enough \(P\), uniformly in \(N\ge m\), the first observation window runs from slice \(-k\) to \(k\), with all spatial slices inclusive and all temporal bonds between them. Translate by \(n/2\) steps for the second. The extra step covers outgoing boundary links. Write \(h=2k\) and \(g=n/2-h\), so \(2g\ge n/2\) for sufficiently large \(P\), and \(g/d_N\) differs from \(3P/8\) by an amount bounded in terms of \(m\). For these windows of the **unblocked** field let \(\delta_{\rm w}=d_{\rm TV}(Q,S_2Q)\). Define
\[
 I_g=\int |O_g(x,y)| E_{n-g}(y,x)\,dx\,dy.
\]
Then
\[
 \boxed{\quad
 \frac{2Z_-(n)}{Z(n)}
 \ \le\ \frac{I_g+Z_-(n)}{Z(n)}
 \ \le\ \delta_{\rm w}
 \ \le\ \frac{2 I_g}{Z(n)}
 \ \le\ \frac{2\sqrt{Z_-(2g)\,Z_+(2n-2g)}}{Z(n)} .
 \quad}                                                        \tag{2}
\]
Only the upper bounds transfer immediately to \(q\).

To prove this, use successive endpoint slices \(x,y,z,w\) in cyclic order, with the two windows running from \(x\) to \(y\) and from \(z\) to \(w\). Write \(H=T^h\). The internal path weights, including the temporal links, are unchanged by shifting an entire window. Their endpoint integrals are \(H(x,y)\) and \(H(z,w)\). After integrating the gaps the density difference thus has the common internal factor times
\[
 \frac{2}{Z(n)}\,[O_g(y,z) E_g(w,x)+ E_g(y,z) O_g(w,x)].
\]
The absolute value may be taken before integrating the common nonnegative factor. Let \(dL=H(x,y)H(z,w)E_g(y,z)E_g(w,x)\,dx\,dy\,dz\,dw\), and let \(a=O_g(y,z)/E_g(y,z)\), \(b=O_g(w,x)/E_g(w,x)\). Consequently
\[
 Z(n)\delta_{\rm w}=\int|a+b|\,dL,\qquad
 \int|a|\,dL=\int|b|\,dL=I_g,\qquad \int ab\,dL=Z_-(n).
\]
These follow from operator composition, since \(H E_g H=E_{n-g}\). The last two inequalities of (2) use the triangle inequality and Hilbert–Schmidt Cauchy–Schwarz, including \(O_g^2=O_{2g}\).

For the lower bounds split each \(H=T^k T^k\) at its middle slice. Conditional on the two middle slices \(u,v\) under the normalized enlarged measure \(L\), \(a,b\) are independent and identically distributed. In fact the first pair \(y,z\) has weight \(T^k(u,y)E_g(y,z)T^k(z,v)\). The pair \(x,w\) has the same weight by symmetry, and \(O_g/E_g\) is symmetric. Put \(f_t(r)=\operatorname{sign}(r)\mathbf1_{\{|r|>t\}}\). For real \(a,b\in[-1,1]\),
\[
 |a+b|=\max(|a|,|b|)+\int_0^1 f_t(a) f_t(b)\,dt .
\]
The conditional expectation of the integral is \(\int_0^1(\mathbb E[f_t(a)\mid u,v])^2dt\), at least \((\mathbb E[a\mid u,v])^2=\mathbb E[ab\mid u,v]\). The maximum dominates \(|a|\), which in turn dominates \(ab\). This proves (2). In particular \(I_g/Z(n)\) controls the window variation in **both** directions up to a factor two. It retains the shift distinction even when there is a large shift-invariant sector.

**PROVED.** Write \(s_r=\sum_{j>0}(\lambda_j/\lambda_0)^r\) for the excited trace including multiplicity. A useful consequence is
\[
 d_{\rm TV}(q,S_2q)\le 2\sqrt{s_{2g}(1+s_{2g})}.                 \tag{3}
\]
Indeed \(Z(n)\ge\lambda_0^n\), the odd sector omits the top eigenfunction, and \(2n-2g\ge2g\). A bound only on the first excited eigenvalue does not by itself bound the sum in (3) if the number of low states can grow. The proof of (2) treats an arbitrary joint event, avoiding any extension from separate bounded observables by a dimension-dependent basis expansion.

## One bounded physical box would suffice

**CITED (method only).** The use of a logarithmic partition-function difference, positivity and repeated doubling is suggested by the unrefereed OpenAI preprints [*Sharp mass bounds for the two-dimensional O(4) model*](https://github.com/openai/math/blob/main/preprints/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf), §2, pp. 9–12 (scratch/o4.txt 441–616), and [*The canonical massive continuum limit of the two-dimensional O(3) model*](https://github.com/openai/math/blob/main/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf), §8.2, pp. 70–71 (scratch/o3.txt 3814–3919). The following argument is given in full. No spin-model mixing assertion is imported.

**CITED (prior work on this method).** The higher-dimensional purity test is already in T. Grover, [*Extensions of the Haldane gap proof*](https://arxiv.org/abs/2611.07400), §III, equations (7)–(14) (scratch/grover.txt 184–266). For discussion specifically for Wilson theory see also [Rayn-McLean, §2](https://github.com/HaveMindHive/su2-gap-criterion-note/blob/main/YM_lattice-SU2-gap-criterion-note_v1.3_11-22-2026.md#L26-L31) (dl/turaq/criterion.md 26–31). I treat these as unrefereed and do not claim priority for the criterion. Here it is the sum over all transfer eigenvalues at a **shorter** time, combined with (1)–(2), that gives a joint TV conclusion.

Let \(Z_\beta(\boldsymbol r)\) be the Wilson partition function on the rectangular four-torus of integer side lengths \(r_i\ge 4\) in **fine lattice steps**, using the same probability Haar convention as above. Use \(Z_\beta(L\mathbf1)\) for the cube. Put \(c=2^4\) and
\[
 \Delta_\beta(L)=c\log Z_\beta(L\mathbf1)-\log Z_\beta(2L\mathbf1).
\]
These are auxiliary Wilson integrals at a single fixed \(\beta\), even if the auxiliary periods are outside the schedule. No represented history is assumed on auxiliary boxes. A term in \(\log Z\) proportional to volume cancels identically.

**PROVED, finite-size criterion.** Suppose there are \(M<\infty\), \(0<\eta<2/(c^2-1)\), and an unbounded set of allowed \(P\) such that for each such \(P\) and every sufficiently large \(N\) (onset may depend on \(P\)), some integer \(L\) satisfies
\[
 4\le L\le M d_N,\qquad \Delta_{\beta_{N,p,N}}(L)\le\eta .           \tag{4}
\]
Then the question's half-period estimate holds for **each** fixed \(m\), on a tail of that set. For the literal top specification, replace \(\beta_{N,p,N}\) by \(b_N\) everywhere. In that case (4) can be tested just once per cutoff, independently of \(P\). The premise is a fixed-accuracy test at bounded physical size. Its validity here is unproved.

**Proof.** For the duration of the proof suppress \(\beta\). Write \(D_i\boldsymbol r\) for doubling the \(i\)-th side, \(V(\boldsymbol r)=\prod_i r_i\), \(f=\log Z/V\), and
\[
 p_i(\boldsymbol r)=2\log Z(\boldsymbol r)-\log Z(D_i\boldsymbol r)
                 =2V(\boldsymbol r)[f(\boldsymbol r)-f(D_i\boldsymbol r)] .
\]
In direction \(i\) take eigenvalues of the corresponding transfer and set \(w_j=\lambda_j^{r_i}/Z(\boldsymbol r)\). Then \(e^{-p_i}=\sum_j w_j^2\le w_0\), so \(p_i\ge0\) and \(s_{r_i}\le e^{p_i}-1\). More generally \(f\) is decreasing in each side, since \(Z^{1/r_i}\) is the \(\ell^{r_i}\) norm of this fixed eigenvalue list, decreasing with the exponent by dividing through by the smaller-exponent norm. In particular \(\Delta(L)\ge0\).

Let \(p=p_i(\boldsymbol r)\), \(s=s_{r_i}\). We have \(s_{2r_i}\le s^2\), whence
\[
  p\ \ge\ 1-e^{-p}
   =1-\frac{1+s_{2r_i}}{(1+s)^2}
   \ \ge\ \frac{2s}{(1+s)^2}\ \ge\ 2s e^{-2p}.
\]
Consequently
\[
 p_i(D_i\boldsymbol r)\le2\log(1+s_{2r_i})\le2s^2
       \le\tfrac12 e^{4p}p^2\le p^2\qquad (p\le1/8),             \tag{5}
\]
using \(\log 2>1/2\). The new issue in several dimensions is how to use (5) after other sides have grown.

Set \(\delta=\Delta(L)\le\eta\). Start with \(\boldsymbol y_0=2L\mathbf1\) and double each side once in order to reach \(\boldsymbol y_4=4L\mathbf1\). Put
\[
 B_j=V(\boldsymbol y_0)[f(L\mathbf1)-f(\boldsymbol y_j)].
\]
Then \(B_0=\delta\). For the next direction \(i\), halve its side in \(\boldsymbol y_j\) to obtain \(\boldsymbol z\). Every component of \(\boldsymbol z\) is at least \(L\), so monotonicity gives
\[
 p_i(\boldsymbol z)\le 2^j B_j.
\]
Provided this is at most \(1/8\), (5) gives
\[
 B_{j+1}-B_j=2^{-j-1}p_i(\boldsymbol y_j)
                 \le 2^{j-1}B_j^2 .
\]
Thus
\[
 B_j\le \frac{\delta}{1-(2^j-1)\delta/2}.                         \tag{6}
\]
Indeed the recursion gives \(1/B_{j+1}\ge 1/B_j-2^{j-1}\) for \(B_j>0\), and zero stays zero. The bound (6) justifies each use of (5) inductively, since for \(j<4\)
\[
 2^j B_j\le \frac{c\delta}{2-(c-1)\delta}
       \le\frac1{c-1}\le\frac18.
\]
It follows that
\[
 \Delta(2L)=c(B_4-B_0)\le
 \frac{c(c-1)}{2-(c-1)\eta}\,\Delta(L)^2 = C_\eta\,\Delta(L)^2 .
                                                                    \tag{7}
\]
The threshold on \(\eta\) is precisely what makes \(\rho=C_\eta\eta<1\). Induction gives \(\Delta(2^jL)\le C_\eta^{-1}\rho^{2^j}\).

For \(n=P d_N\ge 2L\) choose \(r=2^jL\le n/2<2r\). The box \((n/2,n,n,n)\) and its time double lie between the cubes of sides \(r\) and \(4r\). Once more by monotonicity,
\[
 p_{\rm time}(n/2,n,n,n)
  \le n^4[f(r\mathbf1)-f(4r\mathbf1)]
  \le c\,[\Delta(r)+c^{-1}\Delta(2r)] .
\]
Now \(2^j>n/(4L)\ge P/(4M)\). Thus the last display is bounded by a constant times \(\exp[-P\log(1/\rho)/(4M)]\). Since \(2g\ge n/2\), \(s_{2g}\le s_{n/2}\le e^{p_{\rm time}}-1\). Equation (3) gives the requested estimate after absorbing the constant by taking any \(0<\kappa<\log(1/\rho)/(8M)\) and sufficiently large \(P\). All constants and this last onset are uniform in the eligible cutoffs. This proves the criterion, including interpolation off the dyadic sequence. \(\square\)

**PROVED, contrapositive.** A failure of the target would imply that for every fixed \(M\) and each such \(\eta\), for all sufficiently large allowed \(P\) there are arbitrarily large \(N\) on which \(\Delta_{\beta_{N,p,N}}(L)>\eta\) **simultaneously** for all integers \(4\le L\le M d_N\). A single large value of this defect does not conversely refute the target. In particular the test charges shift-even excitations too.

## What the observations can see

### Exact reflection of the blocked windows

**PROVED.** Delete the outward time links whose bases are on the last time slice of each observed slab in increasing cyclic time. For large \(P\) every deleted bond has its own terminal site incident to no other observed bond. Gauge transformations at these sites act by independent arbitrary right translations on the deleted bonds alone. Averaging this invariance over Haar gives exactly independent Haar factors, independent even of the retained arrays. Their deletion preserves the TV distance, by marginalization in one direction and reattaching the same independent factors in the other.

Identify the second retained slab with the first by reflection \(t\mapsto P/2-t\), including inversion and the change of base point on time links. This works because the retained time links now have both endpoints in the slab. Reflection commutes with \(S\). Let \(z\) be the pair of top spatial slices at \(P/4,3P/4\), of law \(\pi\). They are genuine lattice slices at every level. Given \(z\), the fine fields in the two halves are independent: each plaquette belongs to one half, apart from spatial terms on the cuts that are fixed. The two conditional laws are mirror images since the reflection fixes the cut data. The enlarged input cones are inside their respective open halves. Step equivariance under the reflection and conditional independence of the block random inputs therefore give a common conditional probability \(K_z\) for the two identified outputs, which are conditionally independent. This argument uses a cut of the **fine** law and does not assume a Markov property for the coarse links.

For \(N>m\) write \(k_z\) for the density of \(K_z\) against the retained product Haar measure \(da\), and \(h_z(a)=[k_z(a)-k_z(Sa)]/2\). Simultaneous spatial invariance makes the even-odd cross terms vanish after averaging over \(z\). In detail, the kernel of the joint density is \(\int k_z(a)k_z(b)d\pi(z)\), invariant under \((a,b)\mapsto(Sa,Sb)\). Projecting it on the odd part in the second variable gives the odd part in both. Thus, with \(\delta=d_{\rm TV}(q,S_2q)\),
\[
 \boxed{\quad \delta=\iint\left|\int h_z(a)h_z(b)\,d\pi(z)\right|da\,db .\quad}      \tag{8}
\]
In particular for every real bounded \(F\), \(|F|\le1,\ F(Sa)=-F(a)\),
\[
 \int (K_z F)^2\,d\pi(z)=\mathbb E_q[F(A)F(B^{\rm refl})]
     \le\delta\le \int d_{\rm TV}(K_z,SK_z)^2\,d\pi(z).             \tag{9}
\]
This follows by integrating (8) with the signed test for the lower bound and moving the absolute value inside for the upper bound. This time the lower bound is for the requested blocked law. An odd witness may for instance be a bounded function of a nontrivial spatial Fourier component of plaquette prices, with the real test chosen odd. No lower estimate on its reflected moment is assumed.

### Reduction to responses of single pairs of bonds under random pins

**PROVED.** There is a reduction at the level of the observed law which retains the half-shift cancellation. It avoids controlling a norm on the tensor product of all slab observables. It needs **conditional** two-bond information, which can be harder to obtain than unconditional two-point decay.

Use the retained arrays in (8), each of length \(K=O_m(P^4)\). Write \(q^+=q,\ q^-=S_2 q\) in these coordinates. Enumerate the two arrays in any fixed orders, \(A_1,\ldots,A_K\) and \(B_1,\ldots,B_K\). For each \(i,j\) pin only the two strict prefixes \(z=(A_{<i},B_{<j})\). This \(z\) is now observed data, different from the cut data in (8). Write \(p^\pm(z)\) for its densities and \(u^\pm(x,y\mid z)\) for the conditional densities of \(A_i,B_j\), with marginals \(u_1^\pm,u_2^\pm\). Always use product probability Haar, including \(dx\,dy\) on the pair. Set
\[
 C^\pm_z(x,y)=\frac{u^\pm(x,y\mid z)}
          {u^\pm_1(x\mid z)\,u^\pm_2(y\mid z)},\qquad
 D_{ij}=\int \min(p^+(z),p^-(z))\,\|C^+_z-C^-_z\|_{L^1(dx\,dy)}\,dz .
\]
There is a constant \(C_m<\infty\), independent of volumes, cutoffs \(N>m\), and the orders, such that
\[
  \max_{i,j}D_{ij}\le C_m\delta,\qquad
  \delta\le C_m\sum_{i,j}D_{ij}.                                  \tag{10}
\]
In particular, uniform exponential smallness of these pair responses in a single choice of orders is **equivalent at the level of positive rates** to the target, with the same ordering of limits. A stronger, purely unshifted sufficient estimate is
\[
 \delta\le C_m\sum_{i,j}\sum_{\epsilon\in\{+,-\}}
       \int p^\epsilon(z)
       \|u^\epsilon(\cdot,\cdot\mid z)-u^\epsilon_1u^\epsilon_2\|_1\,dz .  \tag{11}
\]
Both terms here are ordinary conditional dependence under the actual law, using the shifted order and relabeling for the second. No uniformly good estimate for arbitrarily prescribed, possibly atypical, pins is required.

**Proof.** There are constants \(0<a_m\le1\le b'_m<\infty\) bounding every single last-step noise density below and above, by the fixed parameter band, \(0\le s\le2\), and RG/Block.lean 48–67. Given the fine input and all tags in this last step, the observations are independent translates of that noise. Pinning any other observations simply reweights this mixture. Hence each \(u^\pm\) lies between \(a_m^2\) and \((b'_m)^2\), and the marginal bounds are \(a_m,b'_m\), with no dependence on how much has been pinned. We take the positive conditional versions furnished by density ratios.

For the first inequality of (10), the map \(u\mapsto u/(u_1u_2)\) on these bounded densities is Lipschitz in \(L^1\), by subtracting the quotients and using \(L^1\) contraction of marginals. Further,
\[
 \int\min(p^+,p^-)\|u^+-u^-\|_1\,dz
 \le\|p^+u^+-p^-u^-\|_1+\|p^+-p^-\|_1\le4\delta .
\]
The first estimate follows by subtracting on the smaller common mass, and the last by marginalization.

For the converse, at a complete sample let \(L_{ij}\) be the log density ratio of the two laws on the two **inclusive** prefixes. Thus \(L_{i0}=L_{0j}=0\). Cancellation of the four prefix densities gives the pointwise identity
\[
 L_{ij}-L_{i-1,j}-L_{i,j-1}+L_{i-1,j-1}
       =\log C_z^+(A_i,B_j)-\log C_z^-(A_i,B_j)=:b_{ij}.
\]
A stopped telescoping inequality avoids evaluating a shifted conditional on very unlikely shifted data:
\[
 \min(1,|L_{KK}|)\le
       \sum_{i,j}\mathbf1_{\{|L_{i-1,j-1}|\le1\}}\,|b_{ij}| .
\]
Indeed if all ratios in log have modulus at most one, sum over the full rectangle. Otherwise take a corner with modulus greater than one minimizing the sum of the indices and sum over the rectangle ending there. All strict predecessor tests in this rectangle pass. Since
\(\delta=\mathbb E_{q^+}(1-e^{-L_{KK}})_+\le\mathbb E_{q^+}\min(1,|L_{KK}|)\),
we may average this inequality. On each retained prefix \(p^+\le e\min(p^+,p^-)\). The conditional density of the tested pair is bounded above and the logarithm is Lipschitz on the common compact range of \(C^\pm\). This proves (10). Subtracting one from each quotient and using the lower bounds on its denominator gives (11), after enlarging \(C_m\). Polynomial factors from the number of pairs can be absorbed by decreasing a positive exponential rate. \(\square\)

**PROVED.** The local quantity in (11) has an exact meaning one step up. Let \(W\) denote the level-\((m+1)\) field and last-step tags, and \(k_e(v;W)\) the normalized noise density at \(v\) centered on its predictor for bond \(e\). Then, at two distinct sites or bonds \(e,f\) under the corresponding pinning,
\[
 (u-u_1u_2)(x,y\mid z)
       =\operatorname{Cov}\big(k_e(x;W),k_f(y;W)\mid z\big).       \tag{12}
\]
Indeed the posterior of \(W\) is reweighted by the product of the pinned noise factors and the remaining noises stay conditionally independent. Thus the observables in (12) are uniformly bounded and local at the next finer level, and the pins are confined to the observation windows. Equation (12) is not a decay estimate.

## Conditional separation for the actual signed gas

**PROVED for \(SU(2)\) under the represented assumptions including S.** For all sufficiently late fixed \(m\) there are \(C_m,\gamma_m>0\) independent of \(N\ge m,P\) such that for two disjoint sets \(A,D\) of bonds at distance \(r\), writing \(C\) for all the other bonds,
\[
 \int d_{\rm TV}\big(\mu_{AD\mid C},\mu_{A\mid C}\otimes\mu_{D\mid C}\big)\,d\mu_C
          \le C_m V e^{-\gamma_m r}.                              \tag{17}
\]
There is no smallness condition on the volumes of \(A,D\). This concerns dependence **after fixing every intervening link**. The passage to the unconditioned relative shift is discussed below. The mechanism in (17) is a local extension of small curvature combined with cancellation in two copies of the forced gas. The extension is where the topology of \(SU(2)\) enters.

**PROVED, continuation of the repair argument.** Steps 1 and 2, the uniform price (18)–(19) and local repair, were given in Part I. We use their notation and the marks at threshold \(t^{-2}\).

### 3. An absolutely summable expansion before enforcing all flags

**PROVED.** Denote forced label supports by \(S_i\), inventories by \(I_i\), the bounds from (495) by \(k_i\), and \(w=\exp(-H^{1/5})\). Take \(c_s>0\) a fixed lower support exponent, and put \(\nu_i=\nu(S_i)\), \(v_B=(2B+1)^4\). Thus \(|S_i|\le v_B\nu_i\) and
\[
 \sup_x\sum_{i:x\in S_i} k_i e^{c_s\nu_i}\le w .
\]
Introduce commuting formal variables \(z_x\) with \(z_x^2=0\). Use \(z^I=\prod_{x\in I}z_x\). At a given field \(U\) form
\[
 {\cal Z}(U;z)=
 \sum_{\text{pairwise disjoint supports}}\ \prod_i K_i(U)\,z^{I_i},
\]
where the sum is over finite sets of indices, including the empty set. Its coefficient of \(z^{{\rm flags}(U)}\) is precisely \(g(U)\). Every label carries at least one inventory site. Thus log and exp around constant terms one and zero are finite in positive total degree, and the following is an identity of coefficients.

For an ordered list \(\gamma=(i_1,\ldots,i_n)\), join list positions when the corresponding supports meet. Denote this graph by \(\Gamma\). Let \(\theta(\Gamma)\) be the sum of \((-1)^{|E'|}\) over its connected spanning edge sets \(E'\), with value one on one vertex. Then
\[
 \log{\cal Z}(U;z)=\sum_\gamma h_\gamma(U) z^{I_\gamma},\qquad
 h_\gamma=\frac{\theta(\Gamma)}{n!}\prod_{j=1}^n K_{i_j},
                                                                    \tag{20}
\]
where only nonempty connected lists with disjoint inventories need be retained, \(I_\gamma=\bigcup_j I_{i_j}\). To verify, expand the product over all pairs of positions of \(1-\mathbf1_{\{S_{i_j}\cap S_{i_k}\ne\varnothing\}}\), summing ordered lists with \(1/n!\). It enforces the disjointness condition, including exclusion of repeats. Group the terms of the graph expansion by connected components. Distributing list positions over the components gives exactly the exponential of (20). One can first take finitely many labels.

Let \(L_\gamma=\sum_j\nu_{i_j}\), \(U_\gamma=\bigcup_j S_{i_j}\), \(a_\gamma=|\theta(\Gamma)|\prod_j k_{i_j}/n!\). We have
\[
 \sup_x \sum_{\gamma:x\in U_\gamma} a_\gamma e^{3c_s L_\gamma/4}
             \le w .                                               \tag{21}
\]
Here are details of the absolute estimate. The modulus of \(\theta\) is bounded by the number of spanning trees. Order the edges and associate to each connected subgraph its greedy spanning tree, taking edges in that order whenever they join different components. For a given tree the allowed extras are precisely those edges later than every edge on their tree path. The alternating sum over subsets of those extras has modulus at most one. Now root a contributing tree at a position whose support contains \(x\), overcounting if necessary. Give a label weight \(b_i'=k_i e^{3c_s\nu_i/4}\). The sums of rooted trees of depth at most \(d\), with specified root label \(i\), have the upper majorants
\[
 T_i^{(0)}=b_i',\qquad T_i^{(d+1)}
       = b_i'\exp\left(\sum_{j:S_j\cap S_i\ne\varnothing} T_j^{(d)}\right).
\]
Indeed pointing one of the \(n\) positions changes \(1/n!\) to \(1/(n-1)!\) with root fixed first, and partitioning the other positions among unordered rooted children gives the exponential series. We have dropped inventory restrictions. Since \(v_B w\le c_s/4\) for late \(m\), induction gives \(T_i^{(d)}\le k_i e^{c_s\nu_i}\) using \(\sum_{j:S_j\cap S_i\ne\varnothing} k_j e^{c_s\nu_j}\le |S_i|w\). Sum over \(i\) containing \(x\) and let \(d\) increase. This proves (21) and justifies passage to countably many labels. In particular (20) is **not** a small-activity expansion of \(\log g\), for which the empty term can be missing.

### 4. Switching marked regions

**PROVED.** Fix a common set \(Y\) of marked bases containing every base above the repair threshold in each configuration being compared. Split \(Y\) into components by joining points at distance at most \(s_0\), where \(s_0\) is a sufficiently large fixed multiple of \(t\). Call the component index set \({\cal M}\), with point sets \(Y_i\), \(i\in{\cal M}\). These indices are distinct from the earlier label indices. For \(J\subseteq{\cal M}\) put \(Y_J=\bigcup_{i\in J}Y_i,\ k(J)=|Y_J|\). For \(E\subseteq{\cal M}\) let \(U_E\) be the field with components of \(E\) left original and all others repaired, and \(G_U(E)=g(U_E)\). The flags are precisely the disjoint union of the original flag sets \(F_i\) associated to the active components. Indeed each original flagged plaquette is based at a mark, adjacent marks of a given flag are in the same component, and repair introduces no flags on its region. In particular \(G_U(\varnothing)=1\). By (19),
\[
  \frac{G_U({\cal M}\setminus J)}{G_U({\cal M})}
               \le \exp\{b^{C_2} k(J)\},                           \tag{22}
\]
as only \(O(t^4 k(J))\) bonds are changed.

We describe an expansion of \(G_U(E)\) in which deleting any group of components gives exactly the same formula restricted to the remaining indices. For a list in (20) the coefficient \(h_\gamma(U_E)\) reads only \(U_\gamma\) enlarged by one for flag queries. Take \({\cal T}_\gamma\) to be the indices with marks within \(C_*'t\) of \(U_\gamma\), using a sufficiently large fixed \(C_*'\). Only switches in \({\cal T}_\gamma\) can affect this coefficient. Drop lists whose inventory is not in \(\bigcup_i F_i\). Let \(M_\gamma\) be the nonempty set of indices whose \(F_i\) meet \(I_\gamma\). These indices are in \({\cal T}_\gamma\) and must be active for a nonzero term. Expand dependence on the optional indices by inclusion and exclusion. For \(L\subseteq{\cal T}_\gamma\setminus M_\gamma\) set
\[
 d_{\gamma,L}(U)=
   \sum_{Q\subseteq L}(-1)^{|L|-|Q|} h_\gamma(U_{M_\gamma\cup Q}),
         \qquad J_{\gamma,L}=M_\gamma\cup L.
\]
Then \(h_\gamma(U_E)=\sum_{L:J_{\gamma,L}\subseteq E}d_{\gamma,L}(U)\), by summing the signs. We call \((\gamma,L)\) a record, on the indices \(J_{\gamma,L}\), with inventory \(I_\gamma\).

The following estimates make the expansion useful. The union of the connected covers for the labels in a connected list can be traversed, visiting the ball centers, with length \(O((B+1)L_\gamma)\). This follows by walking a spanning tree on the centers with steps of at most \(2B+1\). Thus points of \(U_\gamma\) picked one per distinct nearby component can be joined in that length up to a constant: they are separated by at least \(s_0-2C_*'t\), much larger than \(B\) since \(t/(1+B)\to\infty\), so each visited ball serves at most one. Including the short approaches to the selected marks gives a connecting tree among those representatives of length \(O((B+1)L_\gamma)\) when there are at least two. More explicitly their number is at most \(1+C(B+1)L_\gamma/s_0\), by the separated visits in the tour. The extra approach length \(O(t)\) per point can therefore be absorbed when at least two points occur. Increase the fixed multiplier in \(s_0\) as needed. In particular
\[
 \sum_L |d_{\gamma,L}(U)|\le
  3^{|{\cal T}_\gamma|}a_\gamma\le 3 e^{c_s L_\gamma/4}a_\gamma .
\]
For any fixed \(J\subseteq{\cal M}\) the sum of \(|d_{\gamma,L}|e^{c_s L_\gamma/2}\) over all records on subsets of \(J\) is at most \(Cw k(J)\). Indeed each has at least one site of \(I_\gamma\) in \(\bigcup_{i\in J}F_i\), these flags number at most \(C k(J)\), and (21) applies at each such site.

Exponentiate (20) and extract the coefficient for the flags of \(U_E\). The result is a sum over unordered collections of records on subsets of \(E\) with inventories partitioning \(\bigcup_{i\in E}F_i\), of products of their \(d_{\gamma,L}\). The ordering factorial cancels because inventories are nonempty and disjoint. The sum of the absolute products for collections confined to \(J\), even without requiring exact coverage, with the weight \(\exp((c_s/2)\sum L_\gamma)\), is at most
\[
                      \exp(C w k(J)).                             \tag{23}
\]
This follows by bounding the product of one plus each absolute weighted record by the exponential of their sum. In this representation ordinary geometric support clashes have already been accounted for in (20). Across disjoint index sets the only remaining bookkeeping is membership of a record and coverage of its mandatory flags. In particular summing over collections on \(E\setminus J\) alone with their required coverage gives precisely \(G_U(E\setminus J)\), even if the original inspected supports reached switched-off components.

### 5. Two copies and cancellation

**PROVED.** Use four configurations \(U^{ab}\) with \(a,b\in\{0,1\}\). They have common values on \(C\), the two choices indexed by \(a\) on \(A\), and the two choices indexed by \(b\) on \(D\). It suffices to consider \(r>4\). No plaquette can see both choices, so the union \(Y\) of the marks from \(U^{00}\) and \(U^{11}\) is also the union from \(U^{10}\) and \(U^{01}\). Use exactly this \(Y\) for all four repairs. Put \(g_{ab}=g(U^{ab})\).

Expand each of the products \(g_{00}g_{11}\) and \(g_{10}g_{01}\) as two collections on the same indices \({\cal M}\). Join the indices of each record within either copy, and take the connected components of the resulting graph including isolated vertices. A component touches \(A\) if some mark in it or some \(U_\gamma\) of a record in it lies within \(C't\) of the endpoint set of \(A\). Define contact with \(D\) likewise. Use \(C'\) larger than the locality constants for the repair and for flag queries. These geometric tests are independent of which copy owns a record. A component that does not touch \(A\) has identical local data for calculating its coefficients and required flags when the \(A\)-choice alone changes. Indeed the set of marks, the switch neighborhoods and the sets \({\cal T}_\gamma\) are fixed. The original flags on that component are determined near its marks. Each switched evaluation in the inclusion-exclusion formula reads only the \(O(t)\)-enlargement of \(U_\gamma\). The analogous statement holds for \(D\).

Call a component mixed if it touches both sides. Terms with no mixed component cancel in \(g_{00}g_{11}-g_{10}g_{01}\). Exchange the two collections on every component touching \(A\), leaving the others in place. On exchanged components the \(A\)-data follow the records and the change of \(D\) cannot be seen. On the others the change of \(A\) cannot be seen. This preserves weights and coverage, including the empty flag condition at isolated vertices. It is a bijection by reversal.

For the remaining signed sums use the identity
\[
 \mathbf1_{\{\text{some mixed component}\}}=
 \sum_{\emptyset\ne{\cal J}\subseteq\{\text{mixed components}\}}
                         (-1)^{|{\cal J}|-1}.
\]
Fix the selected components and their records. All unselected records must be confined to the complement of their union \(J_*\) in the index set, and may otherwise vary freely subject to coverage there. Thus the unselected sum in the first product is exactly
\(G_{U^{00}}({\cal M}\setminus J_*)G_{U^{11}}({\cal M}\setminus J_*)\),
a **positive** number, and likewise in the second product. Take absolute values only after this summation. Equation (22) bounds the ratio to the respective original product by \(\prod_{J\in{\cal J}}\exp(2b^{C_2} k(J))\). This step avoids an absolute-sum factor exponential in the total volume.

Write \(\ell(Y_J)\) for the length of a minimum spanning tree in the torus metric on the marked points of a nonempty \(J\) (zero on one point). For a connected mixed component on \(J\) put \({\cal L}=\sum L_\gamma\) over its records in both copies. Then
\[
           r+\ell(Y_J)\le C s_0 k(J)+C(B+1){\cal L}.               \tag{24}
\]
Indeed points of each individual mark component are connected at cost at most \(s_0\) per point. For a record joining distinct components use the connecting tours in step 4 to attach them. Together these connect every marked point in \(Y_J\). Each external contact costs at most \(O(t)\) from a mark or \(O(t+(B+1)L_\gamma)\) from a record to one of its mandatory marks. This also bounds the distance between the two sides via that connected set. This proves (24), including the case of a single large mark component.

By (23) in both copies, extracting the cost of \({\cal L}\) via (24) and including the ratio from (22), the total price for a selected mixed component on \(J\) is bounded by
\[
 W_J=\exp\left\{M_0 k(J)-\lambda\big(r+\ell(Y_J)\big)\right\},
    \qquad \lambda=\frac{a_0}{B+1},\qquad M_0\le b^{C_3},          \tag{25}
\]
for fixed \(a_0>0\) sufficiently small and \(M_0\ge1\). Summing over nonempty unordered sets of selected components, dropping disjointness in this upper bound, gives
\[
 \frac{|g_{00}g_{11}-g_{10}g_{01}|}{g_{00}g_{11}+g_{10}g_{01}}
            \le \min\left(1,\exp\left(\sum_{\varnothing\ne J\subseteq{\cal M}}
                                  W_J\right)-1\right).            \tag{26}
\]
In particular there is no assumption that positive single-label conditional probabilities exist.

### 6. Averaging the exceptional sets

**PROVED.** Draw \(U^{00}\) from \(\mu\), then \(U^{11}\) independently given its \(C\)-values from the same conditional law, with those values shared. For any specified set \(X\) of \(k\) sites, the probability that \(X\subseteq Y\) is bounded by \(2^k\exp(-H^{3/2} k/2)\). In each assignment to the two sources of marks, at least half are required in one of the two fields, each of which marginally has the true law. No independence of their marks is required.

For every \(v>0\) we have
\[
       \sum_{|X|=k} e^{-v\ell(X)}
              \le V[C(1+v^{-1})^4]^{k-1}\qquad(k\ge1).            \tag{27}
\]
List the sites of \(X\) in order of first visit in a doubled tree traversal. The sum of the distances of successive listed sites is at most \(2\ell(X)\). Sum over all ordered lists, even with repetitions. Each next-site sum of \(e^{-v\,{\rm dist}/2}\) is bounded by \(C(1+v^{-1})^4\), by summing max-distance shells on the lattice.

Choose \(L_0\ge1\) polynomially bounded in \(b\) so large that \(M_0/L_0\le\lambda/4\) and
\[
  C(1+4/\lambda)^4 e^{-\lambda L_0/4}\le1/2
\]
with \(C\) from (27). Call a pair exceptional if some nonempty subset \(X\subseteq Y\) satisfies \(r+\ell(X)\le L_0|X|\). Then \(|X|\ge r/L_0\). The number of possibilities for size \(k\) with \(\ell(X)\le L_0k\) is bounded by \(V e^k[C(1+L_0)^4]^{k-1}\), by (27). Since \(\log(1+L_0)=O(\log b)=o(H^{3/2})\), the union bound summed over \(k\ge r/L_0\) gives probability at most \(C_m V e^{-a_m r}\) with \(a_m>0\).

Off the exceptional set each \(W_J\) in (25) is bounded by
\[
  e^{-\lambda r/4}\, e^{-\lambda\ell(Y_J)/4}\,
  e^{-\lambda L_0 k(J)/4}.
\]
Different \(J\)'s have different \(Y_J\)'s. Apply (27) again and sum the geometric series. This gives \(\sum_J W_J\le C V e^{-\lambda r/4}\). Since \(\min(1,e^x-1)\le 2x\) for \(x\ge0\), (26) has an exponentially small mean with prefactor \(C_m V\).

**Conclusion of (17).** In the cross difference \(F_{00}+F_{11}-F_{10}-F_{01}\) every term reading only one side cancels, so (18) gives a bound \(C V b^{C_0}e^{-ur}\). For positive numbers \(a,b',x,y\), the relative difference \(|ax-b'y|/(ax+b'y)\) is at most \(|a-b'|/(a+b')+|x-y|/(x+y)\), by the addition formula for the hyperbolic tangent of half the log ratio. Combining with (26) gives an exponentially small expectation of
\[
                   \frac{|W_{00}W_{11}-W_{10}W_{01}|}
                        {W_{00}W_{11}+W_{10}W_{01}},
\]
where now \(W_{ab}\) are the actual unnormalized densities. The joint two-copy density and the one after interchanging their \(A\)-values have exactly these two numerator products divided by the same factor \(Z\int W(a,b',C)\,da\,db'\), where \(Z=\int W\). The displayed relative difference is invariant under the interchange. Hence its expectation is exactly the TV distance of the two two-copy laws, by integrating against their average. Projecting onto the first copy gives the two laws in (17). The trivial bound one absorbs small \(r\). This completes the proof. \(\square\)

### 7. Thinner observations suffice

**PROVED for \(SU(2)\) with S.** In each observed slab keep just its two inner boundary layers (inside the slab), of thickness \(w_0\) lattice steps. More precisely keep bonds whose base time is within \(w_0\) steps of either extreme included time slice. Let \(\delta_{\partial}\) be the TV shift discrepancy for the resulting four layers, using the same shift on both layers of the second slab. Then
\[
     \delta_{\partial}\le \delta\le
       \delta_{\partial}+ C_m (P d_m)^4 e^{-\gamma_m w_0}.           \tag{28}
\]
Indeed take \(A\) in (17) to be the discarded interior of one slab, \(C\) its retained boundary layers, \(D\) the entire exterior of that slab. Their relevant separation is at least \(w_0-O(1)\). Project onto this slab and the other slab. The joint law changes by at most the error of (17) when the interior is redrawn from its one-slab conditional distribution given the retained layers. The analogous error for the other interior is bounded using the original law too: the two redraw kernels commute and are contractions in TV, so the triangle inequality uses just the two original-law errors. The two redraws applied together use only the retained arrays. They intertwine the relative shift by one-slab translation invariance, so the discrepancy after both redraws is at most \(\delta_{\partial}\). Comparing each of the original and shifted laws to its redrawn version proves the upper bound. Projection proves the lower bound. The same argument works with the terminal Haar bonds removed.

For any fixed positive physical fraction smaller than half the slab thickness, taking \(w_0\) that fraction of \(P d_m\) rounded down gives an exponentially small loss. A thickness independent of \(P\) would not follow with exponentially small error from this argument. In particular (17) and (28) do not justify deleting the entire gap, or replacing its random boundary law by an independent product.

### A local comparison with no volume factor

**PROVED.** We need a pointwise consequence of the proof of (17). In the rest of this section a negligible probability or error means \(O_D(b^{-D})\) for every fixed \(D>0\), uniformly in \(N,P\). Fix a region \(A_0\) of at most polynomially many bonds in \(b\). For a draw \(U\) from \(\mu\), outside an event of negligible probability, the following holds simultaneously for all changes \(U'\) on \(A_0\) which preserve the set of threshold marks from step 2 (threshold \(t^{-2}\)):
\[
                         |\log g(U')-\log g(U)|\text{ is negligible}.       \tag{30}
\]
Here negligible bounds may depend on the polynomial bound on \(|A_0|\). For \(N=m\) we can also use the bare law directly with \(g=1\).

To prove (30), first anchor the geometric estimate (24). In each selected mixed component one can include a point \(x\) of the endpoint set of \(A_0\) in the connecting tree, at the cost already allowed for contact with that set. Thus in (25) one may replace \(\ell(X)\), \(X=Y_J\), by \(\min_x\ell(X\cup\{x\})\), decreasing \(a_0\) if necessary. A tree using auxiliary points costs at most a factor two when converted to a tree on the specified points by a doubled tour. For \(|X|=k\), (27) with the anchor costs at most
\[
             C |A_0|[C(1+v^{-1})^4]^k .
\]
Start the doubled tour at \(x\), allowing \(x\in X\) by listing it again with a zero step. Repeat step 6 with this change and with just the marks of \(U\). For any \(r\) the exceptional probability is at most \(C|A_0| e^{-r/L_0}\), enlarging the polynomial \(L_0\) as necessary. Indeed after including the counting factor, the cost of size \(k\) is at most \(C|A_0|e^{-2k}\) for late levels. Off this event \(\sum W_J\le C|A_0| e^{-\lambda r/4}\). These bounds use common marks and hold regardless of the particular alternative choices on the two sides.

Take \(r=\lceil b^D\rceil\) for a sufficiently large fixed exponent so both bounds are negligible and \(r\gg t\). With all but negligible probability there are no marks within \(3r\) of \(A_0\), by the single-site estimate in step 2 and a polynomial union bound. Expand each of \(g(U),g(U')\) separately by step 4. The terms without any component touching \(A_0\) are identical, including their coverage requirements, and cancel on subtraction. Every component touching \(A_0\) contains a mark at distance at least \(3r\) from it. Thus the anchored (24) holds for each such component with \(r\) on the left, using just **one** collection. Apply the inclusion-exclusion in step 5 to components touching \(A_0\). As there, each unselected sum is a positive gas factor on the complement, controlled by (22). Hence the normalized difference \(|g(U)-g(U')|/(g(U)+g(U'))\) obeys (26) with these anchored prices. It is negligible, uniformly over the allowed changes. Inverting the hyperbolic tangent at zero proves (30). The case of no marks is immediate.


**PROVED.** The same anchoring in the original two-copy proof replaces \(V\) in (17) by \(\min(|A|,|D|)\), with altered constants. Use either side as the anchor. For the \(F\) cross terms sum (18) just over that side. The two-source mark bound suffices in the anchored exceptional-set sum.

### Extension of (35) to arbitrary remote multipliers

**PROVED.** In (35) one may take any \(|J_0|\le1\) measurable off the radius-\(R_*\) cube, uniformly in the same parameters. Return to the original full law, without discarding any of the other variables. Use the change of variables in Part I, with the same \(v_c\), \(Y_f\), and \(\Psi\).

Take \(A_0\) to be all bonds in the inner half cube. Restrict initially to the event of (30), using the explicit no-mark buffer and nonexceptional anchored set in its proof, and require all plaquettes in and touching the radius \(R_*\) cube to have chord \(\le t^{-2}/2\). Call the resulting event \(E\). Its complement has negligible probability by (13) and the proof of (30). The changes of **ungauged** links under \(\Psi\) or its inverse have chord at most \(C\theta H^{o(1)}L^2/\sqrt b=o(t^{-2})\) by (33), for small \(\epsilon\). So no marks change on \(E\), and \(\mu((\Psi E)^c)\) is also negligible. Indeed use the same good conditions at the image with \(t^{-2}/4\) in the cube. Inversion keeps the mark set and ensures membership in \(E\). All exceptional tests used here outside the cube depend just on the marks. At the bare level the gas tests can simply be omitted.

On this event the expansion (37) for the full \(F\) applies directly and the change of \(\log g\) is negligible by (30). Hence the ratio of the full weights \(W=e^{-F}g\) is \(1-\theta Y_f+o(\theta)\). The packet increment is still \(\theta D_f+o(\theta)\), and the change does not touch \(J_0\). The same subtraction, division by \(\theta\) and integration in the characteristic-function argument give (35) for this entire class of multipliers. \(\square\)

## The Gaussian check, including a color-invariant test

**PROVED for comparison models only.** Let \(n=P d_m\) at fixed mesh. Use the mean-zero lattice Gaussian free field on the four-torus with covariance the inverse of the positive nearest-neighbor Laplacian on constants' orthogonal complement. A fixed overall scale in the covariance is immaterial. The cosine mode of first spatial frequency on a time slice is real and is reversed by \(S\). Its time covariance is proportional to the periodic inverse of the one-dimensional positive Laplacian plus \(\xi^2\), with \(\xi=2\sin(\pi/n)\), by diagonalizing the spatial translations. More generally the Green function of the time operator for \(\xi>0\) is
\[
 G_\xi(t)=\frac{\sum_{k\in\mathbb Z}e^{-\omega|t+kn|}}{2\sinh\omega},
       \qquad \cosh\omega=1+\xi^2/2 .
\]
Substitution in the second difference gives zero away from a source and one at it before periodization, proving the formula. The normalized half-time correlation is
\[
       \rho_n=G_\xi(n/2)/G_\xi(0)=1/\cosh(n\omega/2)
                  \longrightarrow 1/\cosh\pi .
\]
Thus \(e^{-\pi}\) describes just one propagation factor. For a centered normal pair with correlation \(\rho_n\) the probability of equal signs is \(1/2+\arcsin(\rho_n)/\pi\), by using a rotationally invariant planar normal and two projections at angle \(\arccos\rho_n\). After the shift it is \(1/2-\arcsin(\rho_n)/\pi\). The resulting lower bound on TV has a strictly positive limit. The central slices alone suffice.

There is also a polynomial witness using only squared free curvatures. Take independent copies of the same Gaussian for vector potentials \(A_\mu^c\) with three colors \(c\), and put
\(X^c=\nabla_1 A_2^c-\nabla_2 A_1^c\) with forward lattice differences in steps. The curl is invariant under linearized gauge additions of gradients, and \(|X|^2\) is invariant even under rotations of the color vector at its point. A single component has variance \(v\le1\) because its full Fourier multiplier for covariance is a partial sum of the Laplacian symbol divided by the full symbol, with zero at the constant. Let \(c_0,c_S\) denote its covariance between opposite times at spatial separation zero and at the half-shift. If \(k\) is the spatial frequency index, put \(\xi_j=2\sin(\pi k_j/n)\), \(\xi=|\boldsymbol\xi|\). Then
\[
 c_0\pm c_S=n^{-3}\sum_{k\ne0}(1\pm(-1)^{k_1})
                             (\xi_1^2+\xi_2^2)\,G_\xi(n/2).
\]
Every summand is nonnegative. For the minus sign keep \(k=(1,0,0)\), for the plus sign keep \(k=(0,1,0)\). In each case \(n\xi\to 2\pi\) and \(G_\xi(n/2)=1/[2\sinh\omega\,\sinh(n\omega/2)]\) is bounded below by a positive multiple of \(n\). Hence \(c_0^2-c_S^2\ge c n^{-8}\) with \(c>0\). The expectation of the product of the two bounded observations \(\exp(-|X|^2)\) at the two points is
\[
          \big[(1+2v)^2-4c_{\rm pair}^2\big]^{-3/2}
\]
by diagonalizing the two-by-two covariance separately in each color and integrating the two independent normal squares. Its derivative in \(c_{\rm pair}^2\) is bounded below by a fixed positive number for \(v\le1\). This gives a TV lower bound of order at least \(n^{-8}\) even for just these nonlinear observations. Neither construction is the prescribed compact interacting gauge law.

## A sufficient test using only a bounded region of the blocked field

**PROVED implication under the represented \(SU(2)\) hypotheses with S.** There is also a local route to an upper bound. It uses the signed-gas estimates above and does not require the fine partition functions in (4). Fix a sufficiently late \(m\). At one sufficiently large but fixed integer radius \(R\) in this mesh, the input will be a small variation of one bond pair when the exterior of a ball is changed. It is a strong hypothesis, including tests with some pins in the ball. I have **not proved the input**. The implication gives exponential independence of the two slabs, hence is stronger than required. A local version of the test below uses only the action data on a bounded, possibly much larger, neighborhood of that ball. Neither radius need grow with \(N\) or \(P\).

Here it is advantageous to allow individual flags, even many of them, in a good ball. We exclude a specific event involving collections of marks. In particular there will be no upper bound on the size of the fixed test radius as a function of \(b\).

### The input

Draw two independent full fields \(U,V'\) of law \(\mu\). Use as a single variable at bond \(e\) the pair \((U_e,V'_e)\). In this section measure distances between variables by their base sites, using the max metric. Changing between this and endpoint distance in (18) and (24) costs at most two. Let \(Y\) be the union of their threshold marks defined with \(t^{-2}\) in the repair proof. Use a number \(D_0\ge1\) sufficiently large, polynomially bounded in \(b\), as specified below. Take
\[
 a=\lfloor R/100\rfloor,\qquad k_0=\lfloor a/(100D_0)\rfloor .
\]
We always take \(R\) sufficiently large in terms of the fixed mesh, so \(k_0\ge1\). Record just the following random subset of \(Y\):
\[
 Z_*=\bigcup\{X\subseteq Y:\ |X|\ge k_0,\ \ell(X)\le a\}.                \tag{43}
\]
Here \(\ell\) is minimum spanning tree length as in (24). Membership of a site in \(Z_*\) depends only on the paired field within \(a+2\) of it, since every member of a witnessing \(X\) is within \(a\). Let \(\eta_{Z_*}\) be the conditional law of the pair given this subset. It is invariant under exchange of the two copies. Its density is proportional to \(W(U)W(V')\) restricted by the local indicator tests (43).

For a fixed realization of \(Z_*\), choose \(D_1\) a sufficiently large fixed multiple of \(D_0\), also ensuring \(D_1 k_0\ge 10R\) for all sufficiently large \(R\). Form a set \(\mathcal B\) of sites by the following union:
\[
 \bigcup_{\substack{X\subseteq Z_* ,\ |X|\ge k_0\\
                          \ell(X)\le D_1|X|}}
                \ \bigcup_{x\in X} \mathrm{Ball}(x,D_1|X|).
                                                                    \tag{44}
\]
Call sites outside \(\mathcal B\) good. In particular they are farther than \(9R\) from \(Z_*\), since each witness in (43) is itself a subset of \(Z_*\) and qualifies in (44). Join sites of \(\mathcal B\) at distance at most \(4R\) to make components.

**GUESSED input, proposed test \(\mathcal T_R\).** For every good base \(x\), a bond \(i\) based at \(x\), and any pins on any of the other paired bonds at distance \(<R\) from \(x\), the conditional distribution of the pair at \(i\) under \(\eta_{Z_*}\), given those pins and **all** paired bonds at distances \(\ge R\), has TV diameter at most
\[
                                  R^{-10} .                        \tag{45}
\]
Take the diameter over feasible exterior data with the same interior pins. Use density-ratio versions, calling pins feasible when the integral over remaining variables is positive. The test is to hold uniformly for the realizations of positive probability and eligible \(P,N\). As in (4), one can use just an unbounded set of \(P\), with all sufficiently large \(N\) for each \(P\). The exponent ten is inessential. We will give a sufficient version involving finite regions alone after the proof. In particular we do not assume small variation across balls containing a large exceptional region at their center.

**PROVED.** If this test holds at one \(R\ge R_0(m)\), then for any two arrays \(A,D\) of links at base distance \(s\),
\[
 d_{\rm TV}(\mu_{AD},\mu_A\otimes\mu_D)
                 \le C_{m,R} (P d_m)^4 \exp(-c_{m,R}s) .           \tag{46}
\]
For the slabs \(s\ge (3P/8)d_m-O(1)\), so the triangle inequality through their shift-invariant product gives the target. We prove (46) next.

### Long interactions across a pinned region

**PROVED.** We record the uniform comparison used after fixing (43). Consider two groups of paired bonds \(\mathcal U,\mathcal V\) with all others pinned, separation \(d'\ge R\), and with no component of (44) meeting both groups. The feasible joint domain is a product after imposing the pins, since the only zero factors in the paired density are the local indicator constraints in (43), of diameters at most \(2a+4< R\). The conditional marginal on \(\mathcal V\) varies in TV by at most
\[
                   C_m|\mathcal U|e^{-\gamma_m d'}                \tag{47}
\]
when any pins in \(\mathcal U\) vary, including when the remaining bonds of \(\mathcal U\) are integrated out. Here \(C_m,\gamma_m^{-1}\) can be taken polynomially bounded in \(b\). In particular any one further variable of \(\mathcal V\) has the same essential support for both marginal distributions. The assertion for \(d'\ge R-O(1)\) also holds by increasing the constants and taking \(R\) sufficiently large.

To verify it, compare any two feasible assignments of values in each group. The two crossed assignments are feasible. For one replica take the union of its own threshold marks from the two diagonal configurations as common marks in (26). It includes the marks of both crossed configurations. In the geometry (24) one can use 
\[
              d'+\min_{x\in\mathcal U,y\in\mathcal V}
                    \ell(Y_J\cup\{x,y\})
\]
on the left, where \(x,y\) denote base points. Indeed the same contact paths connect these points, and doubling the connecting tree removes any auxiliary vertices. Adjust the constants in (25), including for the use of base distances. Write \(X=Y_J,\ k=|X|\). Choose \(D_0\) at least as large as the earlier \(L_0\) for these constants, and much larger than \(s_0\). We claim there is no such \(X\) and pair \(x,y\) with
\[
                         d'+\ell(X\cup\{x,y\})\le D_0 k .          \tag{48}
\]
Indeed \(k\ge R/D_0\). At least half of \(X\) are marks of one of the two diagonal configurations of the given replica. They therefore belong to the union of threshold marks of one **feasible pair** with prescribed data \(Z_*\). A doubled tour of the tree in (48), skipping all but first visits to this half, lists these distinct marks in length at most \(2D_0 k\). Split the list into runs of traveled length at most \(a\), starting a new run whenever adding the next point would exceed \(a\). There are at most \(1+2D_0 k/a\) runs, counting the jump before each new run in the length payment for the previous one. Runs of fewer than \(k_0\) points account for at most \(k_0(1+2D_0 k/a)<k/4\). Each other run witnesses (43). Thus at least \(k/4\) points of \(X\) belong to \(Z_*\). Their spanning tree length is at most \(2D_0 k\), and they lie within \(D_0 k\) of both \(x,y\). Increasing the fixed multiplier in \(D_1\), they witness (44) with both \(x,y\) in the same component. This is a contradiction.

Now apply (25)–(27) off the excluded condition (48), using the anchor in \(\mathcal U\) as for (30). Drop the second anchor for the counting bound, allowing a fixed factor two in tree lengths if needed. This gives an upper bound \(C|\mathcal U| e^{-c d'/(1+B)}\) on the relative determinant in (26). All constants in choosing \(D_0\) are polynomial in \(b\), since \(M_0,\lambda^{-1},s_0\) are. Repeat for the other replica, use (18) on terms seeing both groups and combine relative differences as in (17). The product of the constraints is one on each of the four relevant assignments. Thus the normalized cross difference of the paired density satisfies (47) up to constants. For any two complete \(\mathcal U\)-values integrate that cross difference inequality in one \(\mathcal V\)-value to normalize the two conditional densities, then integrate the absolute difference in the other. Explicitly, if \(p,q\) are the normalized densities, the bound on \(|p(v)q(w)-q(v)p(w)|\) is the stated factor times \(p(v)q(w)+q(v)p(w)\). This gives the TV bound, and taking mixtures gives it for partially pinned \(\mathcal U\) as well.


### A comparison recursion with feasible pins

**PROVED.** Fix the data \(Z_*\) and a target array \(D\) of paired bonds, testing an arbitrary event of that array. Given any history of common pins, consider the oscillation of its conditional probability as the value of **one more** paired bond \(e\) varies over feasible choices. We describe a recursive bound on this oscillation. A branch of the recursion will always use additional common pins, even when constraints make some joint assignments impossible.

First enlarge the source to a set \(E\) by including \(e\) and all still unpinned bonds in a component of (44) if any of its unpinned bonds lie at distance \(<2R\) from \(e\). There is at most one such component, since distinct components have distance \(>4R\). The oscillation is at most the one for arbitrary feasible choices on \(E\), by taking mixtures. If \(D\) is within distance \(2R\) of \(E\), bound by one and stop. Prior common pins are taken off \(D\).

Otherwise reveal the remaining bonds with distance at least \(R\) from \(E\), in nondecreasing distance, one at a time. Leave the unpinned bonds closer than \(R\) unrevealed. At an intermediate step compare two particular choices on \(E\) under the old pins and the same values on the previously revealed bonds. Let \(p,q\) be the two conditional laws of the next bond pair \(i\), and \(u,v\) the respective conditional event probabilities after revealing it. If \(p,q\) have positive overlap, one has
\[
 \left|\int u\,dp-\int v\,dq\right|
  \le \sup_{\text{common feasible }z}|u(z)-v(z)|
          + d_{\rm TV}(p,q)\,(\operatorname{osc}u+\operatorname{osc}v).       \tag{49}
\]
Each oscillation uses only the corresponding feasible values. To see this, subtract the average of \(u-v\) against the **normalized** common part. Each of \(p,q\) differs from that common law by TV at most \(d_{\rm TV}(p,q)\), by their mixture decompositions. The first term in (49) continues the comparison with \(i\) commonly pinned. The other terms are new oscillation problems with source \(i\) and **all of \(E\) pinned**, together with the earlier common pins. One may bound an oscillation by one if the new bond belongs to \(D\). Once all the bonds at distance at least \(R\) have been revealed, the target is fixed, so there is no continuation term.

The bounds ensuring overlap and giving the cost of each new source are as follows. Write \(l_i={\rm dist}(i,E)\).
* If \(R\le l_i<2R\), the base of \(i\) is good by the enlargement and the separation of components. All the disparate pins are exterior to its open \(R\)-ball, so (45) gives \(d_{\rm TV}(p,q)\le R^{-10}\), by mixtures over the unpinned exterior.
* If \(l_i\ge2R\), take \(\mathcal U\) to consist of \(E\) and the unrevealed bonds closer than \(R\), and \(\mathcal V\) all remaining unpinned bonds. Their separation is at least \(l_i-R\), since ties in the reveal order do not decrease distance. No component of (44) meets both, since all as-yet unpinned members of components meeting \(\mathcal U\) are included in \(E\). Apply (47). Overlap holds by product feasibility even if the numerical bound is large.

Thus the oscillation is bounded by a sum of child bounds with weights
\[
 w_i=
 \begin{cases}
 2R^{-10},& R\le l_i<2R,\\
 2 C_m|\mathcal U| e^{-\gamma_m(l_i-R)},& l_i\ge2R .
 \end{cases}                                                       \tag{50}
\]
One can take suprema over all feasible values of the pins in each child. The geometry depends only on the locations pinned. Fix all tie orders in advance. Inequality (49) avoids assuming feasibility of hybrid assignments obtained by replacing coordinates of two long prefixes. In each child at least one extra bond is permanently pinned. In particular a component of (44) included in a source enlargement can be used for such an enlargement at most once along a branch. The recursion is finite.

### Counting the exceptional regions and paths

**PROVED.** To each component \(C'\) of (44) associate a set \(X_{C'}\subseteq Z_*\cap C'\) of size \(k_{C'}\ge k_0\) so that
\[
 R+{\rm diam}(C')+\ell(X_{C'})\le C D_1 k_{C'}.                  \tag{51}
\]
Indeed among its generating balls in (44) take disjoint ones greedily in order of decreasing radii. Each selected ball of radius \(D_1 k\) contains its entire generating set of \(k\) marked points, with tree length at most \(D_1 k\). We will use a subcollection of these sets. Each omitted ball meets a selected ball at least as large and lies in the triple of it. Since radii are at least \(10R\) and the component chains have jumps at most \(4R\), the selected centers are connected by a graph with edges of length at most a fixed multiple of the sum of the two corresponding radii. To avoid counting one large ball many times when bounding the total length, use a simple path.

Choose two sites of \(C'\) realizing its diameter. Take a simple path of selected centers in the graph just described from a triple covering the first site to a triple covering the second. **Retain only the generating sets along this path** in the definition of \(X_{C'}\). Each selected radius is now used at most twice for the connecting edges, and the two terminal approaches cost at most three times their radii. This proves (51), including the singleton path. These sets are disjoint across components. Any one or two prescribed points of \(C'\) can be included in the tree at an extra cost at most twice its diameter.

At a node let \(k'=k_{C'}\) if a component was taken into \(E\), zero otherwise. Its diameter is at most \(C D_1 k'\) when present, and \({\rm diam}(E)\le C D_1 k'\), by the proximity to \(e\) and (51). For some fixed \(C_2\) and sufficiently large \(R\) the total outgoing weights satisfy
\[
               \sum_i w_i e^{l_i/R}
                  \le \exp(C_2 D_1 k'/R).                        \tag{52}
\]
In fact there are at most \(C(R+{\rm diam}(E))^4\) sites up to distance \(2R\), also bounding \(|\mathcal U|\) up to a constant, with four bonds per site included in the constants. The short-range contribution is at most \(C R^{-6}(1+{\rm diam}(E)/R)^4\). At distance \(l\ge2R\) use \(C(l+{\rm diam}(E))^4\) bonds. For \(1/R\le\gamma_m/4\) the long-range contribution is at most \(C'_m R^8 e^{-\gamma_m R/4}(1+{\rm diam}(E)/R)^8\), by summing the exponential tail. The two scalar prefactors sum to at most one for large \(R\). Use \(1+x\le e^x\) and (51). The constants \(C_2\) and those in (51) are independent of the mesh and \(R\).


Consider a terminal branch from \(e\in A\) to \(D\). Put \(T=\sum l_i\) over its transitions, \(K'=\sum k'\) over its nodes, including the terminal node. By (52) the sum over terminal branches of their product weights multiplied by
\[
                        \exp((T-C_2 D_1 K')/R)
\]
is at most one. This follows by induction on the depth, using the nonpositive extra exponent at a terminal node. Geometrically
\[
      s\le 2R+T+C_3D_1K' .
\]
Indeed travel from each source to the departure point in its \(E\), then to the child at cost \(l_i\), and at the end to \(D\). If \(K'>0\), there is a subset \(X\subseteq Z_*\subseteq Y\) of size \(K'\) with
\[
                     \ell(X)\le C_3(T+D_1K') .
\]
Use the disjoint sets from (51) along the branch. Their trees attach to this route at the stated cost by (51), and a doubled tour removes auxiliary sites. The terminal approach to \(D\) can be omitted.

For \(s\ge 8R\), unless \(K'\ge c s/D_1\) and \(T\le C D_1 K'\) for suitable fixed \(c,C>0\), we have \(T-C_2D_1K'\ge s/4\). Indeed failure of this last inequality and the bound on \(s\) give both exceptional conditions. Existence of any exceptional branch therefore forces a set of \(k\ge c s/D_1\) threshold marks in the two copies with tree length at most \(C' D_1 k\). Its probability under the original product law is at most \(C_m (P d_m)^4 e^{-c_m s}\) by (27) and the two-source mark bound in step 6. The counting exponent per site is \(O(\log(2+D_1))=O(\log b)\), absorbed by the mark exponent. This is one event for **all** possible branches, roots and pin values. It can be defined just using \(Z_*\), since the witness lies there.

Off this event each root oscillation is at most \(e^{-s/(4R)}\) by summation with (52). Reveal the paired array on \(A\) in any order. For any event of the paired \(D\)-array, the conditional probability changes by at most that oscillation per revealed bond, by comparison to its previous conditional average. Thus given \(Z_*\), the joint law of the paired arrays differs from the product of its marginals by at most \(|A| e^{-s/(4R)}\) in TV, by integration over \(A\). The bound is uniform over target events, including for the conditional versions just used. Exchange symmetry gives the same one-copy \(D\) marginal in either copy given \(Z_*\). It follows by projection and triangle inequality that the conditional laws of \((U_A,U_D)\) and \((U_A,V'_D)\) differ by at most twice that bound. Integrate over \(Z_*\), allowing cost one on the exceptional event. Unconditionally the latter law is \(\mu_A\otimes\mu_D\). This proves (46), absorbing small \(s\) into the constant. \(\square\)


### Making the test local in the action data

**PROVED.** Here is a version of (45) in which no field data from the rest of the torus are needed. Allow only sufficiently large \(P\) so that the following fixed neighborhoods embed. The local action coefficients supplied by the history may still depend on \(P,N\). The assertion is about bounded **spatial and temporal extent** at fixed \(m,R\), with uniformity over those coefficients. It is not a claim of access to a finite list of their numerical values.

Center at \(x\). Write \(I\) for the paired bonds based inside the open \(R\)-ball, and \(T_0=C'_m(1+R)^6\) with a sufficiently large fixed \(C'_m\), rounded up. Allow arbitrary paired collar data out to distance \(T_0\) and any interior pins as in (45). Integrate the other bonds in \(I\) against product Haar, imposing only the constraint that there be no sites of (43) within \(6R\) of \(x\). This local test of marks uses data to distance at most \(6R+a+2\). For each copy use the following local weight, multiplying the two weights together.
* For \(F\) use the terms of (18) reading \(I\) with read diameter at most \(T_0/3\), evaluated on the actual interior and collar, and exponentiate with a minus sign.
* For \(g\) complete the collar arbitrarily, say by identity. On that copy take its own threshold marks and their components at distance \(s_0\) as in the repair proof. Keep the components meeting the closed \(3R\)-ball, repairing all other components. Use the gas for this switched field, summing only over original labels with \(\nu_i\le T_0/(20(B+1))\) and enforcing exact coverage of the remaining flags.

These rules give a positive weight on the locally allowed assignments for large enough \(R\). One can make all repair choices Borel, using fixed coordinate orders, the ordinary quaternion logarithm with a fixed choice at \(-1\), and the first eligible pole in a countable dense list in the extension argument, with distance threshold slightly decreased. Only finite grids occur. The local label values are measurable by RG/Activities.lean 70–84 and the masks. For the bare case one may use the bare Wilson terms directly.

**GUESSED input, sufficient local version.** Require TV diameter at most \(R^{-10}/2\) of the normalized one-pair distribution from these rules as the collar varies with identical interior pins and positive denominator. We show this suffices for (45).

**Proof of the localization.** First, any threshold component meeting the \(3R\)-ball lies inside the \(4R\)-ball under the local mark constraint. In fact the same statement holds for the union of the marks of one copy from **two** allowed interior assignments with identical collar. If a component reaches out, start at an inner mark and take a connected subset of \(2k_0\) points grown from it. Such a subset exists since the steps are at most \(s_0\) and \(2k_0s_0\ll R\) by the choice of \(D_0\). At least \(k_0\) of these belong to a single assignment and have tree length \(\le 4k_0s_0\le a\) by a doubled tour. This contradicts the constraint. The argument also bounds the size of each such component by \(2k_0\). Components from the union whose classification as kept or repaired could depend on the interior must be kept, since a change of a mark is possible only within distance \(R+2\) of \(x\). Thus repairing the other components with the common union of marks agrees with the separate prescriptions. This uses the local independent switches of step 2. The same reasoning shows that for a given interior and collar, changing the completion beyond \(T_0\) has no effect on the switched field within distance \(T_0/2\). Outside the kept region all selected repairs there are local, regardless of how the remote components connect to each other.

The flags after switching are all in the \(4R+2\) neighborhood. The switched \(g\) is at least \(\exp(-C_m R^4)\) by (19), comparing to the fully repaired configuration, since there are \(O(R^4)\) kept marks. In a contributing family each label has a flag in its inventory. The absolute product sum with weights \(e^{c_s\nu_i}\) on the labels is at most \(\exp(C w R^4)\), by the flagged-site bound and the exponential of the sum as in (23). Hence dropping the long labels as prescribed makes an absolute error at most
\[
             \exp\{C w R^4-c_s T_0/(20(B+1))\}.
\]
The relative error is \(o(R^{-10})\) at fixed \(m\). The retained labels read only within \(T_0/2\) by the connected-cover diameter bound. This proves positivity and locality of this part of the test. For the \(F\) part (18) gives log-ratio error at most \(C_m R^4 e^{-u T_0/3}\) for two interior choices. Unread terms cancel.

It remains to justify the switching **in a ratio**, since the distant discarded gas can itself be extremely small. Work at a good site in (45) and with actual feasible exterior values. The local condition of no (43) within \(6R\) is then exactly the restriction on the interior from fixing \(Z_*\). Tests farther out cannot read that interior and \(Z_*\) is absent within \(9R\). For one copy write \(U,U'\) for the two fields from any two feasible assignments of the paired interior. Use their common union of marks and the same set \(J\) of kept indices. Then
\[
 \frac{|G_U({\cal M})G_{U'}(J)-G_{U'}({\cal M})G_U(J)|}
      {G_U({\cal M})G_{U'}(J)+G_{U'}({\cal M})G_U(J)}
                       \le C_m R^4 e^{-\gamma_m R}.                \tag{53}
\]
Here is the verification. In the two sums expand by step 4, with records in the second factor restricted to \(J\) and coverage required there only. A component touching \(I\) but contained in \(J\) can be exchanged between the two collections as in step 5. Components not touching \(I\) keep their data when \(U,U'\) are exchanged. Thus terms cancel unless some component touches \(I\) and contains an index outside \(J\). Use inclusion-exclusion on these components, summing the unselected records on the two respective complements before taking absolute values. Bound the resulting positive ratios by (19)–(22), which apply also to deletion from \(J\). For each selected component (24) connects the interior contact to a mark outside the \(3R\)-ball, hence pays distance at least \(R\), as well as tree length with the interior anchor. If the analogue of (48) held, the very same tour and pigeonhole argument would give at least \(k/4\) of its \(k\) points in \(Z_*\), with tree length \(\le2D_0 k\), within \(D_0 k+R\) of \(x\) and \(R\le D_0 k\). Then \(x\) belongs to (44), contrary to goodness. The anchored sum giving (47) now gives (53).

Equation (53) makes the ratio of the original to the switched gas constant to relative error \(o(R^{-10})\) over feasible assignments. Together with the truncation estimates for both copies, this shows the normalized actual law on the unpinned part of \(I\) is within \(o(R^{-10})\) in TV of the prescribed local one. Indeed if the ratio of two positive weights varies by a factor at most \(1+\xi\), normalization places the density ratio between \((1+\xi)^{-1}\) and \(1+\xi\). Taking the bond marginal and using the triangle inequality proves the asserted sufficiency. \(\square\)

**ARGUED, limitation.** The two tests (4) and (45) pose different difficulties. The first charges all sectors and takes a difference of extensive free energies at the fine cutoff. The local one allows a large fixed test region on the observed mesh and removes all distant signed activities with controlled relative errors. Its uniformity over interior pins is demanding. The weak-field moment estimate (13) for the unconditioned state gives no such diameter bound for pinned conditional laws.


## Sharpening the reference-cube test by growing one slice at a time

**CITED (context only).** A different refinement by u/claude_ospina_2 on [rStation, paper 4](https://rstation.ai/problems/yang_mills/papers/4), abstract and §1.2(a), web text lines 9–12 and 48–50, reports a criterion \(1-\exp(-\Delta)\le1/69\) for its total-purity recursion. I treat this as unrefereed. I do not rely on its numerical calculations. The following argument uses the entropy expense of increasing each side by **one** before increasing the others again.

**PROVED.** With the same notation as (4), one may replace the test there by
\[
                 1024\le L\le M d_N,\qquad \Delta_\beta(L)\le1/40 .
                                                                    \tag{54}
\]
In fact at every fixed \(\beta>0\),
\[
       \Delta_\beta(2L)\le(16\cdot40/660)\,\Delta_\beta(L)
                 \quad\text{under (54)}.                          \tag{55}
\]
Iterate (55) a fixed number of times to reach any one fixed \(0<\eta<2/(c^2-1)\) in (4), increasing \(M\) by a fixed factor. This proves sufficiency of (54). The improvement matters only as a sufficient threshold. I have no proof that it is reached on the required sequence.

**Proof.** Put \(\delta=\Delta_\beta(L)\) and \(\lambda=40\delta\le1\). Follow the path of boxes from \(2L\mathbf 1\) to \(4L\mathbf 1\) which, for each integer \(r\) from \(2L\) through \(4L-1\), increases the four sides from \(r\) to \(r+1\) in order. Write
\[
 B(\boldsymbol y)=(2L)^4[f(L\mathbf 1)-f(\boldsymbol y)] .
\]
It starts at \(\delta\) and ends at \(\delta+\Delta_\beta(2L)/16\). We use the bound \(B\le17\delta/16\) at each current box and justify it inductively. In a step put \(x=r/L\in[2,4]\), and let \(A\) be the product of the other sides, at most \((r+1)^3\). Let \(w_j=\lambda_j^r/Z(\boldsymbol y)\) be the probabilities from transfer in the direction being increased. Here \(\lambda_j\) are transfer eigenvalues, distinct in notation from the scalar \(\lambda\). Their entropy \(H_r=-\sum_j w_j\log w_j\) is finite by Hilbert–Schmidt summability and \(r>2\). Zero probabilities are omitted. The drop in \(f\) is at most \(H_r/(A r(r+1))\). Indeed
\[
 \log Z(r+1)-\log Z(r)
      =\log\sum_j w_j\lambda_j\ \ge\ \sum_j w_j\log\lambda_j
\]
with the other sides fixed. Rearranging gives the bound.

For \(t_j=(\lambda_j/\lambda_0)^L\) on \(j>0\), let \(s=\sum_{j>0}t_j\), \(s_x=\sum_{j>0}t_j^x\). Compare to the box with current side \(r\) replaced by \(L\). Monotonicity against the small cube gives
\[
 h=\log(1+s)-x^{-1}\log(1+s_x)
   =\log\sum_j w_j^{1/x}
   \le LA\, B(\boldsymbol y)/(2L)^4 \le \lambda x^3/600.
\]
The last step uses \(r\ge2048\) and \(600\cdot17(2049/2048)^3\le 16^2\cdot40\). As \(s_x\le s\), we have \(s\le e^{2h}-1\le 2h/(1-2h)<2/7\), using \(h\le4^3/600\). Also \(s_x\le s^x\le s^2\), so \(h\ge s-s^2\). It follows first that \(s\le(7/5)h\) and then that
\[
            s\le h/(1-7h/5)\le\lambda v(x),\qquad
            v(x)=\frac{x^3}{600-7x^3/5}<1/7 .
\]
The elementary inequality used for \(e^{2h}\) follows from its series, and \(\log(1+s)\ge s-s^2/2\) by integration.

Put \(g_x(t)=t^x(1-x\log t)\), with \(g_x(0)=0\). The ratio \(g_x(t)/t\) is increasing for \(0<t\le1/7\), since the sign of its derivative is that of \(-1-x(x-1)\log t\). The entropy formula yields
\[
 H_r=\log(1+s_x)-\frac{x}{1+s_x}\sum_{j>0}t_j^x\log t_j
 \ \le\ \sum_{j>0}g_x(t_j)\ \le\ g_x(s)\ \le\ \lambda g_x(v(x)).
\]
On this interval \(1-x\log v(x)\le1+x\log(600/x^3)\le21/2\). For the last bound maximize by differentiation, obtaining \(1+3\sqrt[3]{600}/e\), and use \(e\ge8/3\), \(\sqrt[3]{600}\le76/9\). Since \(A\ge r^3\), the sum of the four increments of \(B\) in round \(r\) is at most
\[
          \frac{\lambda}{L} Q(x),\qquad
          Q(x)=32\cdot21\,x^{-5}v(x)^x ,
\]
provided the inductive bound holds at the starts of those increments. Each individual one costs at most a quarter of this estimate.

Here is an explicit upper integration certificate. The function \(Q\) is convex on \([2,4]\). Indeed its logarithm is a constant plus \(-5\log x+3x\log x-x\log(600-7x^3/5)\). The first two variable terms are convex, and the last is \(x\) times an increasing convex function on a positive interval, with second derivative nonnegative by the product rule. Exponentiation preserves convexity. At \(x=j/4\), \(j=8,\ldots,16\), successive upper bounds for \(10^6 Q(x)\) are
\[
             3900,\ 1690,\ 840,\ 480,\ 310,\ 230,\ 185,\ 170,\ 165.
\]
For each bound \(n_j\), raising to the fourth power and clearing denominators gives
\[
  (10^6\cdot32\cdot21\cdot4^5)^4 (5j^3)^j
       \le(n_j j^5)^4(3000\cdot4^3-7j^3)^j.
\]
By convexity the integral is at most the trapezoidal sum on this quarter grid. The left-endpoint sum on the grid of spacing \(1/L\) is at most that integral plus \(2\sup Q/L\), since the total variation of a nonnegative convex function on an interval is at most twice its maximum and each cell costs at most its variation times its width. Using the endpoint bound on the maximum,
\[
      \frac1L\sum_{r=2L}^{4L-1}Q(r/L)<1/660 .
\]
The numerical inequalities here are certified below. Thus the total increase along any prefix obeying the inductive assumption at each start is at most \(\lambda/660\le\delta/16\), which proves the induction, including \(\delta=0\). The final increase proves (55). \(\square\)

**CHECKED by the author with the Lean 4.36.0 kernel.** The integer guards for (5)–(7), the scalar comparisons above, all nine fourth-power inequalities and the upper trapezoidal sum with its mesh error are in [scratch/Row2459.lean](scratch/Row2459.lean), run as a standalone file with `~/.elan/bin/lean -j1 -M 4000 Row2459.lean` in the specified replay folder. The preflight reported 70 percent free and all three load averages below 2. Plain `decide` was used. The proof of the analytic estimates and the translation into these integer comparisons is written above. No upstream Lean project was built. Verbatim output, also in [scratch/Row2459.log](scratch/Row2459.log), follows.

```
'Row2459.initialThreshold' does not depend on any axioms
'Row2459.entropyScalars' does not depend on any axioms
'Row2459.entropyNodes' does not depend on any axioms
'Row2459.entropySum' does not depend on any axioms
```

## An obstruction to finding the seed too early

**PROVED, Wilson \(SU(2)\) at the top, with no block assumptions.** For any sequence \(\beta\to\infty\), \(4\le L=o(\sqrt\beta)\) in fine lattice steps,
\[
                 \liminf \Delta_\beta(L)\ \ge\ (2^4-1)\log 4.     \tag{56}
\]
Thus any successful small-defect test at the top has to go out at least to order \(\sqrt{\beta}\) in fine steps. This lower bound on the necessary size is still very small in physical units. The obstruction comes from nearly commuting spatial holonomies which retain their center signs. It is an obstruction to the **test**, which counts shift-invariant information too.

### A uniform plaquette bound and rectangular loops

**PROVED.** On a rectangular Wilson torus with side lengths at least four and volume \(V\), uniformly at \(\beta\ge2\),
\[
                 \mathbb E_\beta s(U_p)\le
                        \frac{C}{\beta}(1+\log(\beta)/V).         \tag{57}
\]
Here are elementary partition estimates giving (57). In \(SU(2)\) the Haar measure of a chord ball of small radius \(r\) is between fixed positive multiples of \(r^3\), by the unit quaternion parametrization (normalized round measure is translation invariant), the chord comparison above, and local coordinates at the pole. Hence \(\int e^{-\beta s(g)}\,dg\le C\beta^{-3/2}\), by summing shells of width \(\beta^{-1/2}\). We have
\[
 c^V \beta^{-3(3V+1)/2}
          \ \le Z_\beta\ \le C^V \beta^{-3(3V-3)/2}.              \tag{58}
\]
For the lower bound set the bonds of a spanning tree to identity by gauging from its root. Given the original tree values the other links remain independent Haar in this gauge, since each was multiplied by fixed elements. Restrict the \(4V-(V-1)\) remaining links to chord at most \(\beta^{-1/2}\). Every plaquette then costs \(O(1/\beta)\).

For the upper bound use representatives \(0,\ldots,n_i-1\) in each direction and take the coordinate-order tree on the cut-open box. Its positive edges in direction \(i\) are the nonwrapping ones based where all coordinates of larger index vanish. First select plaquettes eliminating all but one wrapping link per direction. For each direction \(i\) the wrapping \(i\)-links are indexed by the transverse box. Use a spanning tree of this box of indices, without wrapping. Each tree adjacency gives a square comparing the corresponding two wrapping \(i\)-links and using two **nonwrapping** transverse links. Integration in leaf-removal order against just these factors yields one single-link integral per removed wrapping link, by Haar invariance. The remaining wrapping links will be free. For each nonwrapping, nontree \(i\)-edge based at \(x\), choose the largest \(j>i\) with \(x_j>0\). Use the square comparing this link with the one based at \(x-\mathbf e_j\) and two tree \(j\)-links. These squares are internal, and distinct since their smaller axis and the position of their upper \(i\)-edge identify the choice. Integrate the \(i\)-edges in decreasing order of \(\sum_{j>i}x_j\) for each \(i\). This again gives one single-link integral per nontree nonwrapping link. All omitted plaquette factors were at most one. This proves the upper bound with \(3V+1-4\) integrations. Applying Jensen to \(Z_{\beta/2}/Z_\beta=\mathbb E_\beta\exp((\beta/2)\sum_p s(U_p))\) gives the total cost bound \(C(V+\log\beta)/\beta\), and translation invariance within each orientation proves (57).

Write \(W(R,T)\) for the mean normalized real trace of the rectangular Wilson loop of side lengths \(R,T\) along any two distinct axes, permitting lengths up to and **including** their full periods. We have
\[
       0\le W(R,T)\le1,\qquad W(R,T)\ge W(1,1)^{RT}.              \tag{59}
\]
For a proof, take the second direction for time and temporarily denote time transfer by \(T_{\rm op}\) and the time period by \(n\). Let \(v,w\) be the initial and final sites of the spatial side of length \(R\), possibly equal. Let \(J\) multiply a scalar function on slices by the matrix transport on this spatial path. Use the normalized Hilbert–Schmidt inner product on matrix values, so \(J\) is an isometry. Use on these matrix functions the operator \(T_{v,w}\) given by the same time-transfer formula, with the temporal gauge \(u\) also sending the matrix argument \(A\) to \(u_v A u_w^{-1}\). Equivalently the projection in the construction of \(T_{\rm op}\) is now Haar averaging of
\[
                           F(y)\mapsto u_v F(u^{-1}\cdot y)u_w^{-1}.
\]
This is a unitary action, and convolution by \(C\) times the matrix identity commutes with it. In particular \(T_{v,w}\) is again positive semidefinite, self-adjoint and Hilbert–Schmidt. Multiplying the transports in the transfer integral gives
\[
        W(R,T)=\frac{\operatorname{Tr}\!\left(
                T_{\rm op}^{n-T}J^*T_{v,w}^{T}J\right)}
                          {\operatorname{Tr}T_{\rm op}^n}.
\]
The adjoint spatial transport closes the rectangle. Taking the real part is automatic by the spectral expansion. At either endpoint of the interval the power zero is the identity, so the same formula includes coincident sides and the commutator loops when both periods are full. In orthonormal eigenbases the numerator is a sum of nonnegative terms \(\lambda_i^{n-T}\mu_j^T|\langle j,J i\rangle|^2\), where \(\mu_j\) are the eigenvalues of \(T_{v,w}\). The sums are finite in value by the trace bounds, and Cauchy–Schwarz proves log-convexity in the integer \(T\), also when a neighboring power is zero. Since \(W(R,0)=1\), we have \(W(R,T)\ge W(R,1)^T\), with the zero case immediate. Applying the same result in the other direction proves (59). In particular (57)–(59) bound the expected chord square around the rectangle by
\[
                       C R T (1+\log(\beta)/V)/\beta .             \tag{60}
\]

### Recovering center information by a positive transfer trace

**PROVED.** For any box \(\boldsymbol r\) with sides between \(L\) and \(2L\), take time along a chosen axis \(i\) and consider its double \(D_i\boldsymbol r\). Write \(r_i\) for the original time length. On each of the two slices at times \(0,r_i\) record the triple of full straight spatial holonomies from a common spatial origin, modulo simultaneous conjugation. The state space of each triple is compact metric, using minimum max-chord over simultaneous conjugations. Equation (60) shows the following as \(L=o(\sqrt{\beta})\).

* On a slice the three holonomies commute up to errors tending to zero in probability. Take the rectangles using two full spatial periods, whose Wilson matrices are commutators up to inversion and conjugation.
* The two triples agree up to errors tending to zero in probability. Compare each spatial cycle to its opposite-time copy by the rectangle of full spatial width and time \(r_i\), using the **same** temporal transport at the common origin for all three.

Indeed the upper bound is \(O(L^2/\beta+\log(\beta)/(L^2\beta))=o(1)\). The law of either triple is invariant under independent multiplication of each member by a central sign. Multiply all wrapping links across one spatial seam by that sign. Haar and every plaquette are unchanged. Along any subsequential weak limit the common triple law \(\pi_0\) is thus supported on commuting triples and invariant under all sign choices.

Each sign orbit on commuting triples modulo conjugation has at least four points. All members lie in a common quaternion circle, by commutation, with the fully central case immediate. If some member is noncentral, any conjugation taking a triple to a sign variant must take the common imaginary axis to itself or its negative. For each of these two choices the images of the three circle elements are determined, so at most two sign choices stabilize the class. In the central case only the identity choice stabilizes it. This proves the orbit bound. Every atom of \(\pi_0\) has mass at most \(1/4\).

For any finite Borel partition into continuity sets \(C_j\) of \(\pi_0\), let \(P_j\) be multiplication by the indicator of the triple class in \(C_j\) on the slice. Put \(H=T_{\rm op}^{r_i}\). Positivity gives
\[
 \Pr_{D_i\boldsymbol r}(C_j\text{ at both times})
       =\frac{\operatorname{Tr}(P_j H P_j H)}{\operatorname{Tr}H^2}
       \le\frac{(\operatorname{Tr}P_j H)^2}{\operatorname{Tr}H^2}.
\]
Indeed the numerator is the trace of the square of the positive compression. Take square roots and sum. The right-hand sum after taking roots is \(e^{p_i(\boldsymbol r)/2}\) in the notation before (5). Since the limiting joint law is diagonal, this shows
\[
              \liminf e^{p_i(\boldsymbol r)/2}\ \ge\
                           \sum_j\sqrt{\pi_0(C_j)}\ \ge\ 2
\]
where the last bound is understood in the limit over finer partitions. To justify that limit, compactness and the atom bound imply that sufficiently small balls have mass at most \(1/4+\varepsilon\) uniformly in their centers. Otherwise a convergent sequence of centers would exhibit a larger atom. Use a finite cover by such open balls of radii with null boundaries, subtract earlier balls to make a partition, and use \(\sum_j\sqrt{\pi_0(C_j)}\ge(1/4+\varepsilon)^{-1/2}\). Let \(\varepsilon\downarrow0\). We could start from any subsequence and extract a joint weak limit, so \(\liminf p_i(\boldsymbol r)\ge\log4\) without subsequence choices.

Finally double each side of \(L\mathbf 1\) in order. The telescoping sum for \(\Delta_\beta(L)\) is the sum of these four \(p_i\)'s weighted successively by \(2^3,2^2,2,1\). This proves (56). The argument uses no conjecture about how long the holonomies remain ordered at larger scales. \(\square\)


## A test allowing center degeneracy

**CITED (method only).** For the general idea of summing over boundary twists while projecting onto a symmetry sector, see the unrefereed [Grover preprint](https://arxiv.org/abs/2611.07400), §IV.A, especially (16)–(18) (scratch/grover.txt 285–381). Here I use a four-dimensional signed sum over **plaquette** twists and derive the required sector comparisons explicitly. It is important that the question uses a half-period translation with an even number of lattice steps.

**PROVED for \(SU(2)\) at the Wilson level, and then for its block observations.** One can replace \(Z_\beta\) in the seed (54) by the following single scalar function \(\mathfrak Z_\beta\). This test allows low states of more than one center character in the original transfer. It only needs the stated block kernels after the Wilson estimate.

For a rectangular fine torus with lengths \(\boldsymbol r\), let \(B\) specify one bit \(B_{ij}=B_{ji}\) per unordered pair of distinct axes. In the Wilson integral \(Z(B)\), multiply the holonomy in each \(ij\)-plaquette price by the central group element \((-1)^{B_{ij}}\) when **both** base coordinates \(i,j\) are the last ones of their respective periods. Use the ordinary prices elsewhere. Thus \(Z(0)=Z_\beta(\boldsymbol r)\). Define in bits, using axes \(1,2,3,4\),
\[
 \operatorname{pf}(B)=B_{12}B_{34}+B_{13}B_{24}+B_{14}B_{23}
                               \pmod 2,\qquad
 \mathfrak Z_\beta(\boldsymbol r)
      =2^{-3}\sum_B(-1)^{\operatorname{pf}(B)} Z(B).                \tag{61}
\]
Then the following is a sufficient test in the quantifiers of (4):
\[
 \boxed{\displaystyle
       1024\le L\le M d_N,\qquad
       2^4\log\mathfrak Z_\beta(L\mathbf1)
           -\log\mathfrak Z_\beta(2L\mathbf1)\le1/40 .}             \tag{62}
\]
**The validity of (62) for the required cutoffs is unproved.** The remaining argument proves the implication.

### Positivity in each of the four directions

**PROVED.** Choose time direction \(i\). Write \(\alpha_j=B_{ij}\) for \(j\ne i\), and \(m_j=B_{kl}\) where \(\{k,l\}\) is the pair complementary to \(\{i,j\}\). In this section \(m\) in a twist index is a bit vector. The sign in (61) is \((-1)^{\alpha\cdot m}\) in every direction. Let \(C_j\) be the operation on a slice which multiplies all wrapping links in direction \(j\) by the central \(-1\), acting also by pullback on functions, and \(C^\alpha=\prod_j C_j^{\alpha_j}\). The three commuting orthogonal involutions preserve every spatial plaquette, commute with the gauge projection and preserve the simultaneous link convolution. They commute with the transfer \(T_m\) formed as in the proof of (2), with just the spatial prices modified by \(m\). It is positive semidefinite by the same factorization. The temporal plaquette twists insert \(C^\alpha\) at the last time step, since precisely the spatial wrapping links enter there with central signs. Thus, with \(r_i\) the time length,
\[
 \begin{aligned}
  Z(m,\alpha)&=\operatorname{Tr}(T_m^{r_i}C^\alpha)>0,\\
  A_i(m,E)&=2^{-3}\sum_\alpha(-1)^{\alpha\cdot E} Z(m,\alpha)
          =\operatorname{Tr}(T_m^{r_i}P_E)\ge0,\qquad
  P_E=2^{-3}\sum_\alpha(-1)^{\alpha\cdot E} C^\alpha .
 \end{aligned}                                                     \tag{63}
\]
Here \(Z(m,\alpha)\) is the same \(Z(B)\) with the current organization of its six bits. The \(P_E\) are the orthogonal character projections, by multiplying the three projections \((I+(-1)^{E_j} C_j)/2\). We write a subset of the three coordinates also for its indicator vector in a bit index. In particular,
\[
        \mathfrak Z_\beta=\sum_m A_i(m,m)
\]
is an ordinary positive trace of a direct sum of restricted transfers, whose operator in direction \(i\) is independent of \(r_i\). This explains the positivity of the **signed** prescription (61).

Removing all twists incident to any one axis can only increase \(Z(B)\), because (63) is a sum with character signs of nonnegative traces. Successive removals give \(Z(B)\le Z(0)\). Also
\[
       Z(0)/8\le A_i(0,0)\le\mathfrak Z_\beta\le 8 Z(0).           \tag{64}
\]
The lower bound retains the untwisted summand in the positive average in (63), and the upper bound follows directly from (61).

Assume (62). The entropy and doubling arguments (5)–(7), (54)–(55) require only a nonzero positive trace family in all directions. In particular they do not need strict positivity of the kernel or simplicity in advance. Apply them to \(\mathfrak Z_\beta\). Write \(n=P d_N\), and use the boxes \(\boldsymbol r=(n/2,n,n,n)\) with time first and \(\boldsymbol r'=(n,n,n,n)\). For either box and each axis, the directional defect \(2\log\mathfrak Z_\beta(\boldsymbol r)-\log\mathfrak Z_\beta(D_i\boldsymbol r)\), or its counterpart for \(\boldsymbol r'\), is at most \(\varepsilon=C e^{-aP}\) with \(a>0\). Indeed after the fixed number of doublings from (55), choose a dyadic side \(u\le n/2<2u\) as after (7). Both boxes and all the needed doubles are between the cubes of sides \(u\) and \(8u\), so the pressure difference telescopes over three dyadic steps, with volume ratio bounded by \(8^4\).

In each direction the largest normalized weight in the direct sum is at least \(e^{-\varepsilon}\ge1-\varepsilon\) by the purity comparison before (5). By (64), \(A_i(0,0)\ge\mathfrak Z_\beta/64\). Thus for large \(P\) the largest weight is in this summand and
\[
 A_i(0,0)\ge(1-\varepsilon)\mathfrak Z_\beta,\qquad
                 \sum_{m\ne0} A_i(m,m)\le\varepsilon\mathfrak Z_\beta       \tag{65}
\]
for all four axes, on both boxes. The estimates that follow at a single box use \(O(\varepsilon)\) to denote absolute errors after division by its own \(\mathfrak Z_\beta\). Constants are absolute.

### Switching opposite edges of the twist graph

**PROVED.** View \(B\) as a graph on the four axes. Whenever an edge \(kl\) is present, toggling the opposite edge \(ij\) changes \(Z(B)/\mathfrak Z_\beta\) by \(O(\varepsilon)\), with all other edges arbitrary.

First suppose \(i\) has no other incident edge. Use **\(j\)** for time. The spatial twist is just the single edge \(kl\), hence the spatial bit vector is the unit bit at \(i\). The small diagonal entry \(A_j(\{i\},\{i\})\) from (65) is \(1/8\) times a sum over the two free edge bits \(jk,jl\) of the differences obtained by subtracting the \(ij\)-present weight from the \(ij\)-absent weight. Every such difference is nonnegative by removing all edges incident to \(i\). Hence each is at most \(8\varepsilon\mathfrak Z_\beta\).

Now take **\(i\)** for time, holding the spatial graph fixed, with \(kl\) present. At zero temporal bits the preceding argument applies. For arbitrary temporal bits use Fourier inversion of (63):
\[
 |Z(m,\alpha)-Z(m,\alpha\mathbin{\oplus}\{j\})|
    \le 2\sum_{E:j\in E} A_i(m,E)
     =Z(m,0)-Z(m,\{j\})\le 8\varepsilon\mathfrak Z_\beta .
\]
The positivity of the Fourier coefficients is essential. This proves the toggling rule.

In particular in direction \(i\), for a unit spatial twist at \(j\) and arbitrary \(\alpha\),
\[
              Z(\{j\},\alpha)=Z(0,\alpha\cup\{j\})
                                            +O(\varepsilon)\mathfrak Z_\beta.
\]
Add \(ij\) if necessary using the opposite edge, and then remove that opposite edge using \(ij\). Taking the Fourier coefficient for \(j\notin E\) yields
\[
   A_i(\{j\},E)= A_i(0,E)-A_i(0,E\cup\{j\})
                                  +O(\varepsilon)\mathfrak Z_\beta .       \tag{66}
\]
Indeed the coefficient on the right is the difference of two sums retaining twice the terms with \(\alpha_j=1\); the left sum after replacement counts those terms twice too.

### Why a near ground state in each character is harmless here

**PROVED.** Take \(i\) to be the actual time axis. For each character \(E\) order its members \(j_1,\ldots,j_k\), and set \(E_l=\{j_1,\ldots,j_l\}\), \(E_0=\emptyset\). Consider the auxiliary transfer which is the direct sum of the ordinary \(T_0\) on character \(E\) and the \(k\) twisted transfers \(T_{\{j_l\}}\) on the characters \(E_{l-1}\). Denote its power trace at time \(r\) by \(U_E(r)\). This **same operator** is used at \(r=n/2\) and \(r=n\). Telescoping (66) and using (65) gives
\[
        U_E(r)=\left(1+O(\varepsilon)\right)
                                 \mathfrak Z_\beta(r,n,n,n)
                   \qquad(r=n/2,n).
\]
Hence \(U_E(n)/U_E(n/2)^2\ge 1-O(\varepsilon)\) by the directional estimate in time for \(\mathfrak Z_\beta\). All but \(O(\varepsilon)\) of the weight at time \(n/2\) therefore lies in one simple real eigenstate of this auxiliary sum.

If this state is in a twisted summand, the ordinary character \(E\) contributes at most \(O(\varepsilon)\) of the weight. Otherwise the state's eigenvalue is simple in the ordinary character. It is a nonzero eigenvalue, so the eigenfunction is gauge invariant by the Haar projection. On gauge-invariant functions each \(C_j\) commutes with spatial translations. Translating the seam to a neighboring plane differs from its original placement by a site gauge equal to \(-1\) on the intervening layer and \(1\) elsewhere. Thus a single spatial step preserves the real one-dimensional eigenline and acts on it by \(1\) or \(-1\). The half-period shift is an even power of this step since \(4\mid n\). In either case the eigenstate contributes nothing to the shift-odd trace. Summing over characters,
\[
                 Z_-(n/2)\le C\varepsilon\mathfrak Z_\beta(\boldsymbol r).
\]
On the other hand \(Z_+(n/2)\le8\mathfrak Z_\beta(\boldsymbol r)\), and \(Z(n)\ge \mathfrak Z_\beta(\boldsymbol r')/8
\ge e^{-\varepsilon}\mathfrak Z_\beta(\boldsymbol r)^2/8\), by (64) and the time purity. For either parity and \(r\ge n/2\), \(Z_\pm(r)\le Z_\pm(n/2)^{2r/n}\) by the power-norm inequality. In (2) both powers meet this requirement. Thus the quotient there is \(O(\sqrt\varepsilon)\), yielding the desired exponential by (1). This proves (62) sufficient. \(\square\)

**ARGUED, scope.** This argument explicitly allows the ordinary transfer to have several thermally significant states if only one per character survives. It does not posit a broken center symmetry. The estimate (56) is about \(Z(0)\) and does not by itself test (62). Neither statement supplies a small defect at a bounded physical size.


## What the half-period assertion would force in infinite volume

**PROVED implication, without S.** The moving half-shift cannot be dismissed as probing just one isolated momentum. Suppose the target holds at a fixed \(m\) with rate \(\kappa\) along the specified sequence. First take any subsequential \(N\)-limits at each such \(P\) and then any subsequential local limit \(\mu_\infty\) as \(P\to\infty\) on that sequence. Use the whole level-\(m\) field. Such limits exist by compactness and on each finite set the convergence is in TV by the last-noise argument after (1). Let \(T_i\) denote translation of observables by one mesh step in axis \(i\), and \(\Pi\) conditional expectation onto the sigma-field of events invariant under **all** translations, modulo null sets. Write \(\Theta_i\) for site reflection at zero in axis \(i\), with the usual inversion of reversed bonds. Put \(b_*=\lceil R_m d_m\rceil+3\).

Then the invariant subspace for each **single** \(T_i\) already equals the range of \(\Pi\). For any real square-integrable \(F,H\) supported on bonds with both endpoints at \(i\)-coordinate at least \(b_*\), and every integer \(j\ge0\), one has almost surely
\[
 \boxed{\displaystyle
 \left|\Pi[(T_i^{2j} F)\,\Theta_i H]-(\Pi F)(\Pi H)\right|
 \ \le\ e^{-16\kappa j/(3d_m)}
  \sqrt{\Pi[(F-\Pi F)^2]\,\Pi[(H-\Pi H)^2]} .}                    \tag{67}
\]
Thus, apart from a fixed buffer, the rate in physical separation is \(8\kappa/3\), for **normalized correlations inside the translation-invariant decomposition**. This argument concerns the observed mesh. A later argument uses S to compare all late meshes.

### Removing the moving shift in a spatial difference

**PROVED.** Start on the finite torus and take \(i\) for time and \(k\ne i\) for a spatial axis. All ordered axis pairs are available by permuting the original coordinates. Use \(n_m=P d_m\) and \(S=T_k^{n_m/2}\). Take a fixed local \(F\) in the stated positive half and define the spatial difference \(D=(I-T_k^u)F\), for any fixed positive integer \(u\). Set \(G=(I-S)D/2\). Put \(J_P=\lceil 3n_m/16\rceil\). For \(0\le j\le J_P\) put
\[
             C_j(G)=\mathbb E[(T_i^j G)\,\Theta_i(T_i^j G)] .
\]
For all sufficiently large \(P\) the supports and input cones are strictly within the appropriate halves. These values are nonnegative and log-convex by the two-cut argument for (29). Translate the slab centers to \(n_m/4\) and \(-n_m/4\) in time steps. The two nearest faces are then at \(3n_m/16\) and \(-3n_m/16\). At index \(J_P\) the support of the shifted \(G\) is on the positive side of the first face and fits before the far face for large \(P\), since the time extent of \(F\) is fixed. Its reflection fits in the other slab, with both endpoints of every bond included. Their product is odd under the relative shift. Consequently \(C_{J_P}(G)\le \|D\|_\infty^2\delta\). Interpolating with \(C_0(G)\le\|D\|_\infty^2\) gives
\[
              C_j(G)\le \|D\|_\infty^2 \delta^{j/J_P}           \tag{68}
\]
for \(j>0\), with the trivial bound at zero. The interpolation also holds with zeros by the adjacent Cauchy–Schwarz inequalities. By simultaneous shift invariance,
\[
  2C_j(G)= C_j(D)-
      \mathbb E[(T_i^j D)\, S\Theta_i(T_i^j D)] .                  \tag{69}
\]

For fixed \(j,u\) the last term tends to zero uniformly in the cutoff. We give the reason since merely sending the displacement to infinity would assume clustering. Write \(F'=T_i^j F,\ H'=\Theta_i(T_i^j F)\), and
\(b(l)=\mathbb E[F' T_k^l H']\). The last term is
\(2b(n_m/2)-b(n_m/2+u)-b(n_m/2-u)\).
Use **spatial** transfer in direction \(k\) at the fine level. Enclose the two input cones in equal-width windows, centered at \(0,l\) in this direction, with a fixed width in coarse steps sufficient for the local \(F',H'\). Write \(w\) for their width in fine steps, \(d=d_N/d_m\), \(n=P d_N\). For disjoint windows the expectation is
\[
 b(l)=\frac{1}{Z(n)}
            \operatorname{Tr}\!\left(D_F T^{ld-w}D_H T^{n-ld-w}\right),
       \qquad |D_F(x,y)|\le\|F\|_\infty T^w(x,y),
       \quad |D_H(x,y)|\le\|F\|_\infty T^w(x,y).
\]
Here \(D_F,D_H\) are the endpoint kernels with the conditional observable inserted. This follows by the same integration as in (2) because their block randomness is disjoint. The transfer \(T\) now acts on the three other directions. The kernels are fixed as \(l\) varies by translation covariance.

For \(l\) in the middle half of the period the spectral expansion is absolutely bounded, even after taking absolute values term by term, by \(\|F\|_\infty^2\). In fact Cauchy–Schwarz on the eigenbasis bounds the sum by the geometric mean of the two traces with a kernel paired with its adjoint in place of the other kernel, divided by \(Z(n)\). Each trace is at most \(\|F\|_\infty^2 Z(n)\) by the displayed kernel inequalities and nonnegative entries of transfer powers. At \(l=n_m/2+v\) each nonzero summand equals its middle value times \(\exp(vz)\) with real \(z=d\log(\lambda_a/\lambda_b)\) up to index ordering. Zero eigenvalues contribute nothing because both gaps have positive length. Take \(v_0=n_m/4\). For \(u\le v_0\),
\[
     \cosh(uz)-1\le (u/v_0)^2(\cosh(v_0 z)-1)
\]
by the positive power series. Applying this termwise and the absolute bounds at the two endpoints shows
\[
 |2b(n_m/2)-b(n_m/2+u)-b(n_m/2-u)|
                         \le 2\|F\|_\infty^2(u/v_0)^2.            \tag{70}
\]
In particular the conclusion requires no uniform gap for the spatial transfer.

Now take the two limits in their stated order. In (68), \(P j/J_P\to 16j/(3d_m)\). By (69)–(70), writing expectations from now on in \(\mu_\infty\),
\[
        0\le C_j((I-T_k^u)F)
                    \le 8\|F\|_\infty^2 e^{-16\kappa j/(3d_m)}        \tag{71}
\]
for every \(u\), the same bound for each after the limit. Only fixed finite supports were needed before the limits.

### Eliminating directional invariants and normalizing the correlation

**PROVED.** Let \(\Pi_k\) be the orthogonal projection onto \(T_k\)-invariants. Reflection positivity on the buffered half passes to the limit for bounded local functions and then by \(L^2\) approximation. Apply Cauchy–Schwarz to (71) for \(F,H\), then average over \(u=1,\ldots,J\) and take \(J\to\infty\). The mean ergodic identity from the proof of (41), in one direction, and \((I-T_k^u)^*(I-T_k^u)=2I-T_k^u-T_k^{-u}\) give
\[
 \left|\mathbb E[(T_i^{2j}(I-\Pi_k)F)\,\Theta_i H]\right|
     \le 4\|F\|_\infty\|H\|_\infty e^{-16\kappa j/(3d_m)}.             \tag{72}
\]
Translations along \(k\) commute with time reflection.

For any bounded local \(F_1,H_1\), the correlations
\(\mathbb E[(T_i^l (I-\Pi_k)F_1)H_1]\) therefore tend to zero as \(l\to\infty\). Indeed translate \(F_1\) by a fixed number of positive \(i\)-steps to place it in the buffered half and translate \(H_1\) into the negative buffered half to write it as a reflected function. Vary one of these fixed offsets by one for parity. Equation (72) then applies with \(2j=l-O(1)\). Averaging over \(l\) shows \(\Pi_i(I-\Pi_k)=0\) by density. Hence the invariant space in direction \(i\) is contained in that in direction \(k\), and reversing the roles gives equality. Applying this to all axes identifies every \(\Pi_i\) with \(\Pi\).

Every invariant \(L^2\) function can be represented on the buffered positive half, by approximating by local functions and translating the approximants far into that half. Reflection preserves this invariant space, hence fixes it pointwise by the same negative-square argument as before (41). It follows that \(C_j(F-\Pi F)\) equals the expression inside the absolute value in (72) for \(H=F\) with \(\Pi_k=\Pi\). It is nonnegative and log-convex for all \(j\ge0\), since shifting farther into the positive half preserves its support there, and the same reflected Cauchy–Schwarz argument applies. Interpolate between indices zero and \(J>j\) using (72) at \(J\) and let \(J\to\infty\). This yields
\[
       C_j(F-\Pi F)\le e^{-16\kappa j/(3d_m)} C_0(F-\Pi F)
                     \le e^{-16\kappa j/(3d_m)}\|F-\Pi F\|_2^2 .      \tag{73}
\]
The passage includes a zero value at index zero by log-convexity. By continuity in \(L^2\) it holds for every square-integrable \(F\) on the buffered half.

Apply (73) to \(\sqrt h\,F\) for any bounded nonnegative translation-invariant \(h\). Reflection and translation leave \(h\) unchanged. This gives the conditional diagonal upper bound in (67) by testing on every invariant event. The conditional bilinear form for \(F-\Pi F,H-\Pi H\) is symmetric and nonnegative on the diagonal, by the same weighting in reflection positivity. Applying the diagonal nonnegativity to rational linear combinations and using continuity gives conditional Cauchy–Schwarz almost surely for this pair. Invariance of the projected parts gives precisely (67). \(\square\)


## Reversing a block step in the presence of the observations

**PROVED for represented \(SU(2)\) histories with S.** The one-bond test has an application where one can prove the needed small variation. This is a **conditional** problem, with the immediately coarser field observed in a neighborhood. Here the symmetry of the patch and the linear coercivity from the predictor play a role. It will allow a comparison all the way back to the unblocked Wilson experiment.

In this section the fine level of a single step is \(h\), \(U=U_h\), \(V'=U_{h-1}\), \(d=d_h\), \(l=l_{h-1}\), \(\beta=\beta_{N,p,h}\). Use \(b,H,B,\tau\) at \(h\), and \({\rm Vol}=(P d)^4\). Distances and radii are in fine steps of this step. Identify a coarse base with its embedded center. For any subset \(\mathcal H\) of the coarse bonds, condition on \(V'_{\mathcal H}\). If \(A,D\) are sets of fine bonds, define \(s\) to be the distance between the bases of \(A\) and the bases of \(D\) together with the embedded bases of all coarse bonds outside \(\mathcal H\). We will show at all sufficiently late \(h\), uniformly in everything else,
\[
\begin{split}
 &\mathbb E\ d_{\rm TV}\bigg(
 {\cal L}(U_A,U_D,V'_{\mathcal H^c}\mid V'_{\mathcal H}),\\[-2mm]
 &\hspace{36mm}{\cal L}(U_A\mid V'_{\mathcal H})
       \otimes {\cal L}(U_D,V'_{\mathcal H^c}\mid V'_{\mathcal H})\bigg)
             \ \le\ C\,{\rm Vol}\,\exp(-b^{-C}s).                 \tag{74}
\end{split}
\]
Empty observables with zero dependence may be omitted. The expectation is over the **actual** observations. Constants can be enlarged by fixed amounts from line to line. In particular (74) is uniform in the terminal cutoff, including \(h=N\). The proof of (74) does not assume (45).

### A forest gauge and the linearized prediction

**PROVED.** Partition the fine sites into centered cubes of side \(l\) about the coarse centers, using offsets from \(-(l-1)/2\) to \((l-1)/2\) on each axis. Use a coordinate-order tree rooted at each center. Apply a site gauge equal to identity at the roots to make the tree bonds identity. As in (58), under prior Haar the remaining links are product Haar independently of the original tree values. Write \(U^\#\) for the transformed configuration. Under the actual joint law the original tree values are still independent Haar given \(U^\#,V'\), since the fine density is gauge invariant and the full step kernel is unchanged under this gauge (RG/History.lean 111–125). We can thus use \(U^\#,V'\) as variables, adding the tags of the step **in this gauge** with joint weight from RG/Block.lean 31–67. This is valid for the marginal of \(U^\#,V'\) by summation, regardless of how one realizes tags in the original gauge. In the enlarged variables the weight is \(W(U^\#)\) times a product of factors with read diameters \(H^{o(1)}\), since \((J(h)+4)l=H^{o(1)}\). These include all possible zeros of the joint density beyond the Haar support. The original links can be recovered by the independent forest variables and the local inverse gauge.

We give two estimates for the actual patch. First, if in and between both endpoint patches all fine plaquette chords are bounded by \(\xi\) with \(H^{o(1)}\xi\) small (in particular \(\xi=H^C/\sqrt b\) for any fixed \(C\)), the prediction differs in chord from straight center-to-center transport by at most \(H^{o(1)}\xi\). Here and in this proof one may take a rectangular enlargement of the two patches by a constant times their diameter. To see it, apply an axial gauge on that box making every link within \(H^{o(1)}\xi\) of identity, by the path commuting argument in (36). Every coordinate path in the patch is then within \(H^{o(1)}\xi\) of identity. The frame test in RG/Patch.lean 93–115 passes. The identity frame in this gauge has score at most \(H^{o(1)}\xi^2\). Because the score averages nonnegative prices over \(H^{o(1)}\) triples, each via chord at a minimizer is at most \(H^{o(1)}\xi\). Using paths from the pinned center gives the same bound for every minimizing frame value. The connectors thus lie this close to identity. Their weights are nonnegative and sum to one (RG/Patch.lean 68–91), so the candidate identity in the bond score gives cost \(H^{o(1)}\xi^2\). The predictor test passes and the minimizer is within \(H^{o(1)}\xi\) of identity too, by the triangle inequality and averaging. The branch choices and conclusions transfer back to the old gauge. Indeed a gauge \(g\) changes the frame at offset \(y\) by \(h_y\mapsto g_{\rm center} h_y g_{{\rm center}+y}^{-1}\); the via prices are unchanged, and this is a bijection of frames fixed at their centers. The axial test transforms by conjugation. The connectors and unique predicted bond transform at the two centers. This also follows directly from the definitions in RG/Patch.lean 93–115, 137–179 and RG/Block.lean 31–40.

Second, suppose the link logarithms on the box are \(q_e\) of size at most \(\xi=H^C/\sqrt b\) for a fixed \(C\). Let \(q_{xy,o}\) denote the signed sum of these along the coordinate path from offset \(x\) to offset \(y\) in order \(o\), in the corresponding patch. Let \(a_x\) be its average over \(y,o\). To first order the frame logarithms are
\[
                               \eta_x=a_0-a_x .
\]
In fact the quadratic score is half the average of \(|\eta_x+q_{xy,o}-\eta_y|^2\), with \(\eta_0=0\). Reversing the path reverses the sum and permutes the orders. Thus \(\sum_x a_x=0\), and the unconstrained stationarity equation is \(\eta_x-\overline\eta+a_x=0\), solved by the formula. On the pinned space the excess of the quadratic score is half the mean squared pair difference of the error, at least \(H^{-o(1)}\) times its squared Euclidean norm by retaining center pairs. The preceding smallness argument for the minimizer applies with small link logarithms as well. Taylor expansion of the exact score at both the linear solution and the actual minimum costs \(H^{o(1)}\xi^3\), by the matrix product bound for (37). Comparing minima, the actual frame logarithms differ from the displayed ones by at most \(H^{o(1)}\xi^{3/2}\).

Define the linear map \(\mathcal M\) on link arrays by the connector formula, taking the weighted mean over offsets of the starting \(\eta_x\), plus the sum on the straight length-\(l\) segment from that offset, minus the terminal \(\eta_x\). The true predictor logarithm is
\[
                           \mathcal M q+O(H^{o(1)}\xi^{3/2}).        \tag{75}
\]
Indeed first use the **actual** small connector logarithms. Their weighted average minimizes the quadratic bond cost and that cost has identity Hessian. The exact price expansion again costs \(H^{o(1)}\xi^3\). Comparison of minima and the proved frame estimate give (75). All uses of the minimizing branches are inside the fixed positive cutoffs. No uniform inverse function theorem on spaces of growing patch dimension is being assumed.

On fine tangent arrays \(v\) zero on the forest, we have
\[
        \sum_e |v_e|^2\ \le\
           H^{o(1)}\left(\sum_p |(dv)_p|^2+\sum_{\bar e}
                                 |(\mathcal M v)_{\bar e}|^2\right).       \tag{76}
\]
Here \(d\) acting on arrays denotes the linear curl, and \(\bar e\) ranges over coarse bonds. For proof, on any one of the enlarged boxes compare \(v\) with a gradient, taking the potential given by coordinate-order path sums from a corner. The discrepancy on each link is bounded by \(H^{o(1)}\) times the largest box curl by commuting one appended bond into place. For a gradient the frame formula gives the potential difference from the center and the connector sum is exactly the center-to-center potential difference. Thus \(\mathcal M v\) differs from the center path sum by at most \(H^{o(1)}\) times the largest local curl, since all individual linear combinations have absolute coefficient sums \(H^{o(1)}\). Within one forest cell a link is controlled just by this curl error since the two root paths have sum zero. Across two cells the root paths and the link compare to the center path sum with the same error. Square and sum these estimates. Each patch has \(H^{o(1)}\) bonds and any plaquette is used in at most \(H^{o(1)}\) such boxes, proving (76).

In particular the matrix on the nonforest links
\[
                    \mathcal A=d^*K d+c_p\mathcal M^*\mathcal M      \tag{77}
\]
has lower bound \(\lambda I\) with \(\lambda^{-1}=H^{o(1)}\). Here it is understood as a restricted quadratic form, and \(K\) is the periodic linear kinetic form (31), or identity at the bare level. Positivity and the absolute estimates in (31) hold by the same row proof after periodizing the walks. The penalty \(c_p>0\) is the kernel penalty. Moreover for some \(v_0>0,\ v_0^{-1}=H^{o(1)}\), the maximum of the sums along rows of block norms, weighted by \(e^{v_0\,{\rm dist}}\), is \(H^{o(1)}\). This follows from the exponential row lengths, and from (75)'s finite patch range and the absolute coefficient and incidence counts just proved. These facts persist in principal submatrices.


### Gaussian comparison on a product of balls

**PROVED.** We use the following elementary stability estimate to allow arbitrary feasible pins within a good region. On a finite product of closed Euclidean balls of positive radii let the density with respect to Lebesgue measure be proportional to
\[
           \exp(-x^T A x/2+q^T x),\qquad A=A^T\ge\lambda I>0 .
\]
Let \(D\) be a positive diagonal weight scalar on each ball, with \(\|D A D^{-1}-A\|_{\rm op}\le\lambda/2\). For a second right hand side \(q'\), and \(F\) Lipschitz with constant \(L_F\) in the norm \(\|Dz\|_2\), the expectations differ by at most
\[
                       \frac{2L_F}{\lambda}\|D(q-q')\|_2 .        \tag{78}
\]
We give a proof to avoid a boundary regularity assumption in using this estimate.

First add to the quadratic potential on the whole Euclidean space a common penalty \(M\sum_i {\rm dist}(x_i,B_i)^2\) for the separate balls. Call the potential including the linear term \(V_q\). It has Lipschitz gradient. Indeed the gradient of half squared distance is the point minus its nearest point in the ball, a Lipschitz monotone map by the nearest-point inequality. Therefore in the weighted variables \(z=Dx\) the difference \(D(\nabla V_q(x)-\nabla V_q(y))\) dotted into \(D(x-y)\) is at least \((\lambda/2)\|D(x-y)\|_2^2\). The ball terms are monotone with the scalar weights and the matrix part obeys the operator comparison.

For completeness use exact reversible discrete steps. With a standard normal vector \(G\), propose \(y=x-t\nabla V_q(x)+\sqrt{2t}G\), accepting with probability the smaller of one and
\[
        \frac{e^{-V_q(y)}k_t(y,x)}{e^{-V_q(x)}k_t(x,y)}
\]
where \(k_t\) is the proposal density. On rejection stay at \(x\). The accepted joint stationary flow is the minimum of the forward and reversed proposal flows, so this keeps the normalized density invariant. Under it the expected weighted size of the correction from rejection is \(O(t^{3/2})\) as \(t\downarrow0\), at fixed dimension and penalty. Indeed with \(z=y-x\) the log acceptance ratio is
\[
 V_q(x)-V_q(y)+\tfrac12 z\cdot(\nabla V_q(x)+\nabla V_q(y))
       +\tfrac t4\big(|\nabla V_q(x)|^2-|\nabla V_q(y)|^2\big).
\]
Its absolute value is at most \(C(|z|^2+t|z|(|\nabla V_q(x)|+|\nabla V_q(y)|))\), by gradient Lipschitzness. This bounds the rejection probability too. Multiply by \(\|Dz\|_2\) and use the proposal formula and finite polynomial moments from the quadratic lower bound.

Couple any two draws from the two stationary distributions using a common proposal noise in these steps. Before rejection, the expected weighted distance is at most the old one times \((1-\lambda t+C t^2)^{1/2}\), plus \(t\|D(q-q')\|_2\), by squaring the equal-drift difference using monotonicity and Lipschitzness. Rejections add \(O(t^{3/2})\). The infimum distance over all couplings is finite and lower bounds the new expected distance since the marginals are unchanged. Taking the infimum on the right, subtracting and dividing by \(t\) and letting \(t\downarrow0\) bounds that infimum by \(2\|D(q-q')\|_2/\lambda\). This gives (78) on the whole space. Extend a Lipschitz function on the balls by the infimum formula used in the repair proof. Then let \(M\to\infty\) by dominated convergence against the original integrable Gaussian, obtaining (78).

Apply this to principal submatrices of (77), also allowing two copies in direct sum. Take \(D\) at base \(y\) equal to \(e^{-\alpha {\rm dist}(y,i)}\) for a chosen central site \(i\). We can take \(\alpha^{-1}=H^{o(1)}\). In fact for \(\alpha\le v_0/2\) the ratio error at distance \(z\) is at most \(\alpha z e^{\alpha z}\); the absolute row and column sums of the conjugation error are bounded by \(C\alpha v_0^{-1} H^{o(1)}\), giving the operator bound by Cauchy–Schwarz. Decrease \(\alpha\) to meet the hypothesis of (78).

Suppose all the unpinned variables in the open \(R\)-ball are restricted to balls of radius \(H^{1/2}\), with common pins on any others there except at \(i\). Suppose variation of the exterior changes the linear term only by the interaction with differing exterior arrays of norm per bond at most \(C H^C\), supported at distances \(\ge R\) from \(i\). Then
\[
             \|D(q-q')\|_2\le C H^C(1+R)^2 e^{-\alpha R/2},        \tag{79}
\]
after decreasing \(\alpha\) as needed. Indeed use (77)'s weighted row bound up to distance \(R/2\) from \(i\) and the diagonal weight beyond, with at most \(C(1+R)^4\) variables. In this situation the marginal variation at \(i\), even in TV, is at most a fixed power of \(H(1+R)\) times \(e^{-\alpha R/2}\). Condition just the center variables on all others. Their density on their balls changes by a linear tilt. The probability of any event changes by at most \(C H^{1/2}\) times the norm of the tilt vector, by differentiating the tilt along a segment and bounding the covariance by the oscillation of the linear function. The number of variables at the center is bounded. As a function of the other variables that probability is Lipschitz for the weighted norm, with constant at most \(C H^{1/2}\sum_y \|A_{iy}\| e^{\alpha{\rm dist}(y,i)}\) by the conditional formula. Apply (78)–(79) to compare its averages, and the same tilt bound to the direct change at the center. This proves the TV assertion uniformly over the common pins.


### A good neighborhood in the conditional problem

**PROVED.** Work with two independent copies conditional on the same values of \(V'_{\mathcal H}\). Use sites as variables, each carrying the nonforest positive links based there in the two copies, and at a coarse center also the tags based there and the unpinned outgoing coarse bonds. Per copy put \(B_e'=1\) on a bond internal to a cell, and on a bond crossing from one cell to the next take \(B_e'\) to be the corresponding \(V'\)-bond. Call a nonforest bond small if
\[
              U^\#_e=\exp(x_e/\sqrt\beta)\, B_e',
                            \qquad |x_e|\le H^{1/2},              \tag{80}
\]
where exponential and norm use the physical Lie coordinates. This parametrization on the indicated ball is unique at late levels by the local logarithm. Mark the following fine sites in either copy.

* Mark all bases of fine plaquettes with chord \(>t^{-2}\) as in (17).
* Mark the base of a nonforest bond violating (80).
* Mark a coarse center if a coarse plaquette based there has chord \(>H^{1/2}/\sqrt b\).

Let \(Y\) be the union. The tests have diameter \(H^{o(1)}\). When we also average over the common pins, each copy has the actual joint marginal, and at all sufficiently late \(h\)
\[
                         \Pr(X\subseteq Y)\le e^{-H^{1/3}|X|}
                                        \quad\text{for all } X .  \tag{81}
\]
Here are details. A violation of (80) requires a fine plaquette of chord \(>H^{1/4}/\sqrt b\) in a neighborhood of radius \(H^{o(1)}\), or a noise in the step larger than this chord threshold. Indeed if all those fine plaquettes are small, the first patch estimate compares the predictor to the straight center bond within \(H^{1/4+o(1)}/\sqrt b\). In the forest gauge both center frames are fixed at the original sites. Comparing a crossing link by its two tree paths with the straight path costs the same order, by the local coordinate gauge, or by commutations. Within a cell compare with identity. Adding the noise and using \(\beta\le2b\) and norm comparison in the small logarithm proves (80) if there is no such violation. Coarse plaquette marks are bounded by using the level \(h-1\) version of (13). Adjacent \(b\)'s and \(H\)'s have ratios tending to one by S and the calendar. For any prescribed collection of the fine plaquettes the cost exponent per distinct witness is at least \(H^{1/2-o(1)}\) by (13), and the same bound works for the coarse witnesses. For the noises use their independent normalized law in RG/Block.lean 48–67 given input and tags. The tail is at most \(C b^C e^{-cH^{1/2}}\) by the Haar small-ball bound and \(s=a^2/2\). This remains the relevant marginal bound when tags are taken in the forest gauge. Each site has \(H^{o(1)}\) witness choices and any one witness can serve at most \(H^{o(1)}\) sites. In any assignment retain just the most numerous of the finitely many types, including copy index, and count its distinct witnesses. Summing over choices proves (81).

This time condition directly on the full union \(Y\) instead of (43). Make the bad region \(\mathcal B'\) by (44) with \(Z_*=Y\), minimum size one, and \(D_1\) chosen polynomially large in \(b\). We take
\[
                                  R=\lceil H^2\rceil .
\]
Thus \(R\) dominates all the \(H^{o(1)}\) read radii of the tag and mark factors, and \(D_1\) can be taken much larger than \(R+t\). Join bad sites at distance \(4R\) as before. The determinant comparison (47) holds for groups separated by \(d'\ge R\) with no common bad component, and now \(\gamma_m^{-1}\) there can be taken \(H^{o(1)}\) at this step. To see this, the tag, observed-bond and mark constraints and all local likelihoods factor across the groups once the complement is pinned. Product feasibility is enough for the normalized comparison. Apply (26) to each fine copy, using the fixed \(Y\) as a common enlargement of all threshold marks. The proof allowed any such extra marks with their own switches. If (48) held for a nonempty subset of \(Y\), the two sides would belong to a single ball in \(\mathcal B'\) by taking \(D_1\ge 2D_0\). Thus the anchored estimate applies without the tour extraction in (43). The rate is bounded below by a constant times the minimum of \((1+B)^{-1}\) and the exponent in (18), each with reciprocal \(H^{o(1)}\) by the construction of that exponent. Costs before the exponential are at most polynomial in \(b\). In applying (18) the entries of the reduced field are the independent link coordinates of the forest gauge, with tree entries fixed, so no change of a bond has to propagate through a gauge tree in this comparison.

For a good site \(i\), changes inside distance \(R\) preserving feasibility also change the fine \(\log g\), in each copy, by \(o(R^{-10})\), uniformly. Indeed every mark is at distance \(>D_1\) from \(i\). Use the one-collection argument in (30) with anchor the open \(R\)-ball, and the fixed \(Y\). A component reaching the ball and containing a mark pays distance at least \(D_1/2\). The analogue of (48) with that distance and the interior anchor would put \(i\) in \(\mathcal B'\) on increasing the multiplier in \(D_1\). Therefore the sum is bounded by \(C R^4 e^{-c D_1/(1+B)}\), which proves the assertion. This comparison only changes the interior with its exterior held fixed.

### Verifying the one-site test here

**PROVED.** Suppose \(i\) is good and every coarse link based within \(8R\) is pinned by \(\mathcal H\). In the conditional paired model the variation test (45) holds at \(i\), for the present site variables and \(Y\). To prove this, fix any additional common interior site pins and any feasible exterior values. For both copies the coarse background within \(8R\) is the same and has small coarse plaquettes there. Make a common coarse coordinate-order gauge on a box around \(i\) containing the radius \(4R\) ball and its patches, contained within the radius \(8R\) region. Extend to fine sites constantly on each cell. This keeps all tree links identity. The rotated coarse links in the smaller region have logarithm at most \(C R H^{1/2}/\sqrt b\) by path commutation. The condition (80) is unchanged, with orthogonally rotated \(x_e\). Thus every fine link in that smaller region has logarithm bounded by \(H^C/\sqrt b\). All statements about local branch values can be made in this gauge by the covariance established before (75). The fine density itself is gauge invariant. The same gauge works for every feasible exterior being compared.

Inside the open \(R\)-ball the support for the unpinned continuous coordinates is exactly a product of the balls in (80) in both copies. Indeed, with (80) imposed, all affected fine plaquettes have chord at most \(H^C/\sqrt b\) by using the gauge above, and more precisely \(O(H^{1/2}/\sqrt b)\). For the latter bound the reference field \(B'_e\) has plaquettes either trivial or equal to coarse plaquettes: the two parallel steps across a cell face cancel unless both axes cross. The other four link errors are bounded by (80) and bi-invariance. Thus all affected fine plaquettes are below \(t^{-2}\), uniformly over the product. Affected frame and predictor tests are on the two minimizing branches by the small-link estimates. Their tag masses are constant uniform, and the predictions do not depend on any of the local tag choices. All free interior tags are therefore independent uniform factors. Outside constraints reading no interior coordinate are already met by feasibility. This proves the product-support claim including any common pins. The distinction between \(H^{1/2}\) and the repair threshold of order \(H\) in scaled coordinates is used here.

In this gauge put \(b'_e=\sqrt\beta\log B'_e\), and \(v_{\bar e}=\sqrt\beta\log V'_{\bar e}\) on the smaller region. Use zero for tree \(x_e\). Extend \(x,b',v\) outside the radius \(3R\) region by zero for the following quadratic comparison, retaining the actual exterior entries inside that region. Up to additive constants independent of the unpinned variables, the negative log density per copy in the ball differs uniformly by \(o(R^{-10})\) from
\[
       \tfrac12\langle d(x+b'),K d(x+b')\rangle
                   +\tfrac{c_p}{2}\|\mathcal M(x+b')-v\|^2 .       \tag{82}
\]
Here the comparison is in coordinates with **Lebesgue** reference. We spell out the estimates. The fine principal and regular costs have the Taylor estimates in (37), now with link sizes \(H^C/\sqrt b\) and without taking any derivative. Only differences between interior choices are needed. Terms reading changed bonds from path lengths \(\ge R/10\) contribute at most \(b^C R^4 e^{-R/H^{o(1)}}\), by the width and row proof of (18). This is \(o(R^{-10})\) since \(\log b=H^{o(1)}\). Short affected terms see only healthy plaquettes throughout their kept and masked neighborhoods, by the same direct bound with \(B'_e\). The scaled matrix product has first-order term \(x_e+b'_e\) with error \(b^{-1/2} H^C\). The resulting quadratic error, the other masked monomials and the regular terms together cost \(O(b^{-1/2} H^C)\), using the polynomial number in \(H\) of local bonds and the absolute coefficient sums. The zero extension has negligible effect on these differences by the same tail estimate. The gas cost was just bounded. Equation (75) and the actual price of \(V'_{\bar e}\) times the inverse predictor give an error \(O(b^{-1/4}H^C)\) in the complete affected penalty by the second-order price expansion. The probability Haar Jacobian in the exponential chart is a constant times \(1+O(H^C/\sqrt b)\) per coordinate, by smoothness and nonsingularity at zero (also immediate in quaternion polar coordinates). The variable part of its total log is negligible on this scale. All the fixed powers of \(H\) times negative powers of \(b\) used here are \(o(R^{-10})\). This proves (82).

The Hessian is precisely (77) in the free coordinates. Between two exterior choices the right hand side of the restricted quadratic density changes only by the interaction with the differing \(x\) coordinates outside the open \(R\)-ball. The background terms and all interior pins are common. Equations (78)–(79) give TV variation \(o(R^{-10})\) for the pair of site variables, since \(\alpha^{-1}=H^{o(1)}\). The independent tag factors make no difference. Uniform log-density error up to constants gives TV error of the same order by normalization. This proves (45) for this conditional problem.


### Summing the comparison paths

**PROVED.** Apply (49)–(52) to the conditional pair with the following choices. Use as target all variables at \(D\) and at the embedded bases of the unpinned coarse bonds, enlarging to full site variables. Stop when this target comes within \(10R\) of the enlarged source. All short steps in a continuing branch then test good sites whose \(8R\)-neighborhoods contain only pinned coarse data. Thus the just-proved test applies. Long steps use the version of (47) proved for \(Y\). The estimates in (52) hold because each long-distance prefactor is bounded by \(b^C\), while \(R\gamma_m\) there grows as \(H^{2-o(1)}\). The number of **sites** per ball, independent of tag alphabet sizes, gives the counting bound. The estimate (51) holds verbatim with \(Y\) and minimum size one since \(D_1\gg R\). The exceptional paths force a set of at least \(c s/D_1\) sites with tree length bounded by \(C D_1\) times its size, adjusting \(s\ge8R\) to \(s\ge 40R\) for the new stopping distance. Averaging over the pins and \(Y\), (81) pays for these sets because \(\log D_1=O(\log b)=o(H^{1/3})\). Thus their probability is bounded by \(C\,{\rm Vol}\,\exp(-c s/D_1)\). The other paths give \(C\,{\rm Vol}\,\exp(-s/(4R))\). Both bounds are of the form on the right of (74), with \(D_1\) polynomial in \(b\) and small \(s\) absorbed by increasing \(C\).

As for (46), first project the paired law to the first copy on both sets and then compare with the first copy on one set and the second on the other. Exchange symmetry at fixed \(Y\) gives the variation bound. Integrating out \(Y\) now yields the difference from independence **conditional on \(V'_{\mathcal H}\)**, and we have estimated the mean of that difference. To return from the forest gauge, the original tree variables used for the two sets are independent of all reduced variables and of one another at separation greater than \(4l\). Tree entries themselves were deterministic in the reduced field. The inverse transformations on the two arrays are separate local kernels, hence contract TV. The small separations are already allowed for. This proves (74). \(\square\)

### A summable reverse comparison all the way to Wilson

**PROVED.** Write \(\delta_h(a)\) for the shift discrepancy of the level-\(h\) observations with half-thickness \(aP\) in physical units, including outgoing time links. In particular the target uses \(a=1/16\). For one step and \(0<a<a+w\le1/8\), (74) implies
\[
       \delta_h(a)\ \le\ \delta_{h-1}(a+w)
             + C (P d_h)^4 \exp(-b_h^{-C} w P d_h).               \tag{83}
\]
Indeed use \(A\) the first fine slab, \(D\) the other fine slab and \(\mathcal H\) the first enlarged coarse slab. The distance to its exterior and to the other fine slab is at least \(w P d_h-O(1)\), using embedded base points. Project (74) and redraw the fine slab from its conditional law given just its own enlarged coarse slab. The mean TV bound controls the change of the joint law including both coarse slabs and both fine ones. Apply the same argument for the other slab and use commuting redraws and contraction as in (28). The two redraw kernels intertwine the shifts by simultaneous translation invariance of the joint step. Comparing also the shifted experiments and absorbing fixed constants gives (83).

For all sufficiently late \(m\) put
\[
 w_h=d_h^{-1/2},\qquad \zeta_m=\sum_{h>m} w_h .
\]
The sum converges and tends to zero as \(m\to\infty\). For \(0<a<a+\zeta_m\le1/8\), uniformly in \(P,N\ge m\) in the sense of the original schedule, iteration yields
\[
 \boxed{\displaystyle \delta_N(a)
        \le \delta_m(a+\zeta_m)+C\exp(-cP d_{m+1}^{1/3}).}         \tag{84}
\]
In fact \(b_h=\bar\beta+g_G\log d_h\), so \(b_h^{-C}\sqrt{d_h}\) eventually dominates \(d_h^{1/3}\) with room to absorb the prefactor. The remaining sum of exponentials is bounded as displayed by \(d_{h+1}\ge3d_h\). At the last step enlarge to \(a+\zeta_m\) by projection monotonicity. More generally, at any such fixed \(m\), one can replace all \(w_h\) by a common positive multiple of them to make the thickness loss arbitrarily small, with a correspondingly smaller positive exponential rate and a constant depending on that choice. For this last statement absorb the finitely many early-step prefactors using half their positive rates for large \(P\).

Here \(\delta_N\) uses the actual top Wilson law with **no noises at all**. In the forward direction (1) gives
\[
                  \delta_m(a)\le
             \delta_N\big(a+(R_m+2/d_N)/P\big)                   \tag{85}
\]
for large \(P\) by including the enlarged read cones in the top slabs. Equations (84)–(85) show in particular that an affirmative answer at a sufficiently late fixed level forces exponential forgetting for the unblocked Wilson slabs of **any strictly smaller positive fractional thickness**. Conversely a Wilson upper bound with any strictly larger fractional thickness suffices. These comparisons preserve the order of limits. They do not remove a positive physical gap between the observations, and the conditional mass in (77) comes from observing the coarse data throughout a neighborhood. Dropping those observations inside the gap removes the term used to obtain (76)–(77).


### A cutoff-uniform area bound on information and thermal purity

**PROVED under the same hypotheses.** On the fine Wilson torus let \(X,X'\) be the spatial link slices at times zero and half-period. Using natural logarithms for mutual information, at all sufficiently large permitted \(P\), uniformly in \(N\) beyond a fixed late level,
\[
  -\log\frac{Z_\beta(2n,n,n,n)}{Z_\beta(n,n,n,n)^2}
                 \ \le\ 2 I(X;X')\ \le\ C P^3,\qquad n=P d_N.     \tag{86}
\]
Here \(C\) may depend on the chosen fixed level and history. This estimate controls growth with the ultraviolet cutoff. It does not make the left-hand side small as \(P\) grows.

**Proof.** We give the refinement of (74) needed to avoid a volume loss for each revealed bond. Use a single source site \(e\) in the forest variables (all nonforest bonds based there), and allow any additional prior pins of those fine site variables off the source and target, as well as the coarse pins of (74). Work with two copies conditional on all these pins and then average over them. Bound (81) still holds in this experiment because each full marginal is unchanged. The verification of the local test explicitly allowed common interior pins, and the deterministic comparison held for arbitrary feasible common histories. A common pin of just the fine variables at a site leaves its other coordinates available in that site variable. For a branch starting at \(e\), the counting argument for an exceptional path now also gives
\[
                  \ell(X_{\rm mark}\cup\{e\})\le C D_1 |X_{\rm mark}|
\]
for the witness set of its marks. Use the same route from the source, including its starting point. The anchored version of (27) thus removes \({\rm Vol}\) entirely. The averaged one-site conditional TV dependence on the far variables is at most \(C e^{-b^{-C}s}\), where \(s\) is measured from \(e\). The target may be any projection of far fine site variables and coarse outputs on the unpinned side.

For these one-site **fine** variables the conditional densities with or without the target have upper and lower bounds \(e^{\pm b^C}\) against their product Haar. Here the tags are marginalized and the auxiliary mark set is no longer fixed. Indeed the original fine density has the single-bond log-ratio bound used for (19). The extra factor, even with all coarse outputs given, is the step density. When some fine links at the site change, only \(H^{o(1)}\) frame tags can have changed laws and only \(H^{o(1)}\) coarse bonds read any of these frames or the changed links. Bound the translated noise densities at all such bonds between \(e^{-C b}\) and \(e^{C b}\) by the price bound. Sum out their predictor tags and the affected frame tags by normalization. What remains is identical for the two choices, giving the claimed log-ratio bound. Integrating out other variables, and normalizing, preserves these uniform conditional bounds. Marginalizing the tags before this argument is necessary because a particular tag can have zero weight.

For two probability densities \(p,q\) in this range the relative entropy of \(p\) to \(q\) is bounded by \(4 b^C d_{\rm TV}(p,q)\). Add the nonnegative reverse relative entropy and integrate \((p-q)\log(p/q)\). Consequently the conditional mutual information of the one-site variables and the distant target given the previous pins is at most \(C b^C e^{-b^{-C}s}\), by the TV conclusion just proved. This uses the identity equating the mean conditional TV from independence to the mean TV between the two one-site conditional laws, with and without the target.

Apply this to slab arrays \(A,D\) separated by at least a quarter period. Take \(\mathcal H_A,\mathcal H_D\) to be respective coarse enlargements by a width \(w\) in **physical** units, with \(wd\gg l\) and \(w\le P/16\). For clarity write \(V_A,V_D\) here for these two arrays of \(V'\). The information chain rule and monotonicity give
\[
 I(U_A;U_D)\le I(V_A;V_D)+I(U_A;U_D,V_D\mid V_A)
                                      +I(V_A;U_D\mid V_D).        \tag{87}
\]
Indeed the right side is \(I((U_A,V_A);(U_D,V_D))\) after expanding in the indicated order. The last two terms sum to at most
\[
                  C b^C (|A|+|D|)\,\exp(-b^{-C}wd).
\]
To see this, enlarge the fine arrays to full nonforest site groups at their bases and use the independent forest gauges to generate the original arrays. Gauges used for the distant groups are disjoint. For the first conditional term reveal the fine site groups of \(A\) successively, retaining all previous ones as common pins. Apply the one-site bound with \(\mathcal H_A\), the target containing the far reduced groups and \(V_D\), and separation at least \(wd-O(1)\). For the second term reverse the roles. The information chain rule here follows by factoring the conditional densities and adding their log ratios. Monotonicity under projection follows from the same rule and nonnegativity of conditional relative entropy.

Starting from the two central slices iterate (87) down to a fixed late level \(m\) using widths \(w_h=d_h^{-1/2}\) in physical units. At level \(h\) the half-width already accumulated is \(\sum_{k>h}w_k\le C\), the two arrays remain separated by at least a quarter period for large \(P\), and their sizes sum to at most \(C P^3 d_h^4\). As in (84), the errors therefore sum to \(O(P^3)\). At the terminal fixed level the information is at most a constant depending on \(m\) times the number of observed bonds, by the final noise density bounds from (10), or the one-bond bare ratio at \(N=m\). This proves the second inequality of (86).

For the first, put \(K=T^{n/2}\) at the top. The joint density is \(K(x,y)^2/Z(n)\) and the one-slice density is \(p(x)=T^n(x,x)/Z(n)\). The integral of the geometric mean of the joint and the product density equals
\[
        \langle\sqrt p,K\sqrt p\rangle/\sqrt{Z(n)}
                 \le\lambda_0^{n/2}/\sqrt{Z(n)} .
\]
By Jensen applied under the joint law, the mutual information is at least minus twice the log of this integral. Hence \(I(X;X')\ge\log(Z(n)/\lambda_0^n)\). Use \(Z(2n)\ge\lambda_0^{2n}\) to conclude (86). \(\square\)


## One averaged test on a single blocked cube

**PROVED implication under the represented \(SU(2)\) hypotheses with S.** For the literal \(P\)-independent top choice \(\beta=b_N\), the following suffices. Fix one sufficiently late \(m\) and **one** permitted physical period \(P_0\). Test the law of \(U_m\) at \(P_0\), at a fixed accuracy independent of the cutoff. This test uses only probabilities in the bounded observed field, without prescribing arbitrary atypical pins. It requires a small dependence estimate which I have not proved. The implication is obtained by (74) and a local resampling argument comparing partition functions. There is no need for a represented density on a rectangular or doubled auxiliary torus.

The same implication works for \(P\)-dependent top parameters if for each target \(P,N\) one has the indicated reference test and step hypotheses on a reference cube of **bounded** physical period at the **same** top parameter. Having them just at the possibly different parameter of another scheduled period would not justify the comparison. The argument using (62) is available without this reference-history proviso because it tests the top Wilson integrals directly.

### A resampling lemma for partition functions

**PROVED.** Consider a family of variables on a torus of physical period \(P_0\) with product reference measure, with local positive unnormalized weight \(W\), a product of factors centered at points of the torus. The variables and factors may occur at many different lattice levels. The same local factors copied periodically to the torus of period \(2P_0\) give a weight \(\widetilde W\). Call the normalizing integrals \(Z,\widetilde Z\). Let a trial sampler with law \(\nu\) have the following properties.

1. It uses independent random inputs attached to torus points and can be copied periodically to the doubled torus with independent inputs there. Its positive normalized density \(v\) and the lifted normalized density \(\widetilde v\) factor by the same local rules.
2. After generating the fields, each summand of \(\log(W/v)\), using the individual log factors with their signs, depends only on inputs within max-distance \(P_0/20\) of its center, and the corresponding formula on the double uses just the lifted neighborhood. The factors need not have bounded oscillations uniformly in the number of levels.

Define \(c=2^4\), \(J= (2\cdot 8)^4\), \(K=c+2J+2\), \(\xi=1/(200K)\) and \(\epsilon_0=\xi^2/4\). Then
\[
                   d_{\rm TV}(\nu,W/Z)\le\epsilon_0
       \quad\Longrightarrow\quad
                   c\log Z-\log\widetilde Z\le1/40.                \tag{88}
\]

Indeed on the base, for the random sum \(F=\log(W/v)\) computed from independent inputs,
\[
                       \Pr(|F-\log Z|>\xi)\le\xi .
\]
The expectation under the trial of \(|W/(Zv)-1|\) is at most \(2\epsilon_0\), and a log deviation greater than \(\xi\) costs at least \(1-e^{-\xi}\ge\xi/2\). On the double begin with all sheets using the same base inputs. The lifted sum \(\widetilde F\) then equals \(cF\) exactly. Partition the double into \(J\) half-open cubes of side \(P_0/8\), and resample the inputs in these cubes one at a time, each time using independent fresh inputs. At the end they are all independent. At any intermediate step, inputs at distinct **base** locations or distinct base labels are still independent. The change in \(\widetilde F\) at one update reads only that cube enlarged by \(2P_0/20\) on each side. This region projects injectively to the base. Its old and new inputs jointly have the same law there as in an ordinary resampling of the projected cube on the base, since exactly the entries in the cube are refreshed. The lifted change is exactly the base change in these local formulas, including across the periodic seams. Thus each change exceeds \(2\xi\) in modulus with probability at most \(2\xi\) by the base estimate. This argument does not require independence of the changes.

Except on a set of probability at most \((1+2J)\xi\), the final sum is at least \(c\log Z-(c+2J)\xi\). Integrate its exponential in the final independent inputs. By normalization of the lifted sampler, that integral is \(\widetilde Z\). Hence the defect is at most
\((c+2J)\xi-\log(1-(1+2J)\xi)\le3K\xi<1/40\), using \(-\log(1-x)\le2x\) for \(0\le x\le1/2\). This proves (88). In particular the estimate spends a fixed number of resampling errors even as the total number of fine links goes to infinity.

### The test and its lift

**GUESSED input, unproved.** On the \(P_0\)-cube at level \(m\), divide each axis cyclically into a fixed even number \(J_0\) of consecutive intervals, their lengths differing by at most one. Use the resulting boxes of bond bases. Color by the vector of interval parities in the four axes, with any fixed order of the \(2^4\) colors. Choose \(J_0\) sufficiently large as specified below, independently of \(P_0,N\), and \(m\) late enough that the minimum interval length \(r_0=\lfloor P_0d_m/J_0\rfloor\) is large. For each box \(C\) let \(C^+\) be its base neighborhood of radius \(\lfloor r_0/3\rfloor\). Define the following probability law \(\nu_m\), using the actual level-\(m\) law \(\mu_m\) as a source of conditional distributions. In color order fill the boxes of each color independently, drawing each box from its conditional distribution under \(\mu_m\) given just the already filled bases of earlier colors in \(C^+\). Require
\[
                     d_{\rm TV}(\nu_m,\mu_m)\le\epsilon_0/2 .       \tag{89}
\]
The input is for all sufficiently large \(N\) at the fixed \(P_0,m\). For example it suffices that the sum, over boxes in any order refining the colors, of the mean TV difference between conditioning on the whole preceding list and conditioning on the indicated nearby part be at most \(\epsilon_0/2\), with the average under \(\mu_m\). This last sufficiency follows by telescoping the two sequential products, using true prefixes and trial suffixes and integrating out the latter. Excluding far **conditional** dependence in this averaged sense is a real hypothesis.

**PROVED.** At sufficiently late fixed \(m\) the test (89) implies (54) with \(L=P_0d_N\), hence the desired estimate under the parameter matching just specified.

The true joint law on levels \(m,\ldots,N\) is sampled by taking the actual \(m\)-law and then the exact reverse step conditionals. This follows from the product of forward kernels and ordinary conditioning. Its density before normalization is
\[
     W_{\rm top}(U_N)\prod_{h=m+1}^N Q_h(U_{h-1}\mid U_h),           \tag{90}
\]
where the first factor is bare Wilson and \(Q_h\) is the normalized full patch density. The normalizer is the top Wilson integral. On the double use exactly the same local kernels with the parameters of this base cube. Their normalization uses just patchwise branch properties, valid on the cover. Thus the doubled normalizer is the desired Wilson integral at \(2L\). For the locality of the log factors we can include the step tags in (90) only if their possible zeros are dealt with. Instead the following construction keeps the positive full kernels and avoids treating their log as a short-range function without proof.


Specifically, adjoin to the prior at step \(h\) independent \([0,1]\)-uniform variables \(s_h\) for the frame and predictor tags. Use inverse cumulative probabilities in fixed orders to choose the tags, applying the rule to the forest-gauged \(U_h^\#\), and keep \(s_h\) among the variables of the joint law. Resolve interval endpoints by a fixed measurable convention. Replace \(Q_h\) in the augmented density by the product of strictly positive bond noises with those predictors. Integration over \(s_h\) recovers exactly \(Q_h\) by gauge equivariance with root gauges fixed. This holds on the double as well, by locality and the equivariance in the base patches, or by using this forest version on the double as the definition of a normalized step there. All factors of the augmented weight are local with read radius \(H_h^{o(1)}/d_h\) or one fine step at the top. In particular there is **no** assertion that taking the logarithm after a sum over interacting frame tags preserves locality.

The proof of (74) applies with the uniforms \(s_h\) in the site variables in place of the discrete tags. Indeed the enlarged weight still has the same product of local likelihood factors, now positive, and the same union-mark probabilities. On a good ball the minimizing branches make the predictors independent of the uniforms, giving product uniforms as before. All oscillation and comparison bounds are unchanged. In this version (74) holds also for reduced site variables including these uniforms, conditioned on arbitrary additional earlier reduced site groups, and then **averaged over those pins**. This is exactly the pinned comparison in the proof of (86), now for a set of sources by revealing one source site after another or using (46)'s array argument. The original tree values are again separate independent Haar coordinates. All \(s_h\) here are part of the field sampled by the trial, distinct from the independent inputs used to **generate** the trial.

For each reverse step use fine-site boxes with axis lengths between \(r_h=\lfloor\sqrt{P_0d_h}\rfloor\) and \(2r_h\). This can be done with an even number of intervals on each axis, since the number of possible intervals is large and an even number can be chosen between the bounds for the count. Use the same parity coloring, and a buffer of \(\lfloor r_h/3\rfloor\) fine steps. Given level \(h-1\), generate the reduced site variables at \(h\), including uniforms, according to their actual conditional distributions for each box given only
* the coarse observations whose embedded bases lie in the buffered box, and
* the previously filled sites of earlier colors in the buffered box.

Use independent draws per box at a color. Distinct same-color boxes are at least \(r_h\) apart in some direction. Draw the separate independent tree values and recover the original links by inverse forest gauge. This defines a normalized trial step. In the true sequential law one would condition also on the far coarse observations and all far previously filled sites, including earlier boxes of the same color. In the pinned version of (74) they are at separation at least \(r_h/3-O(1)\) from the box being generated, and all the near coarse observations are given. Taking the expected difference of these conditionals under the true prefix gives an error at most
\[
                 C(P_0d_h)^4 e^{-b_h^{-C} r_h}
\]
per box, adjusting the power of \(b_h\) to absorb fixed factors in the exponent. This is the mean conditional TV identity as in (86). The true reverse law needs no still coarser information given the preceding whole level, including when the previous step's auxiliary uniforms have been sampled. Thus telescoping products from the base upward, with true prefixes and trial suffixes, costs in total at most
\[
             \epsilon_0/2+\sum_{h>m} C(P_0 d_h)^8
                                      e^{-b_h^{-C} r_h}\le\epsilon_0
\]
for sufficiently late \(m\), uniformly in \(P_0\ge4\). Indeed the powers of \(b_h\) are at most polylogarithmic in \(P_0d_h\), and \(d_h\) grows at least geometrically.

It remains to check the mapping and density localities in (88). The sampler density is the product of its sequential conditional densities in the indicated variables. The forest gauge change between reduced links with separate tree values and the full links preserves product Haar in either direction, by the conditional translation argument for (58). Thus when expressing the density in full link coordinates one uses only additional reads inside single cells. At every finite cutoff all required conditional densities have positive bounded versions: the joint law of any step against product Haar and uniforms has fixed finite positive upper and lower bounds by the fine law and the price bounds. Use ratios of integrals to define the versions, also for the marginal at the test level. Measurable generation in each box with fresh inputs is possible, for example by rejection sampling with the finite envelope, independent product proposals and uniforms. The zero-probability failure of an infinite sequence can be assigned a fixed output. Attach each input sequence at the box anchor. The doubled sampler copies each conditional table **as a function of its stated neighborhood**, using the period-\(P_0\) coefficients. It need not be a true reverse kernel for the doubled torus. The order and independent generation ensure normalization there.

For explicit size control use \(J_0\) any even integer so large that \(10^3/J_0<1/100\). Each base color adds at most \(4P_0/J_0\) to an input radius, by the box diameters, collar and one rounding step for late \(m\). At step \(h>m\) each color adds at most \(4r_h/d_h\), with the extra cell and patch radii for transforms and weight factors bounded by \(r_h/d_h\) apiece at late levels. There are \(2^4\) colors per step. The input radius for each local log summand, including its own reads and the propagation down to the base sampler inputs, is therefore bounded by
\[
        10^3\left(P_0/J_0+\sum_{h>m} \sqrt{P_0/d_h}\right)
                         < P_0/20
\]
for sufficiently late \(m\). Indeed in a single step moving from the anchor of a factor through the at most \(2^4\) ordered draws and the forest and patch reads costs at most \(10^3\) times the indicated step scale, also for a log factor reading both endpoints of a forward step. The geometric sum divided by \(P_0\) tends uniformly to zero. The periodic rules and neighborhoods lift without collision. We have proved both requirements of (88) for the augmented joint experiment. Its normalizers are exactly the two Wilson integrals at \(P_0d_N\) and \(2P_0d_N\). Applying (88), (54) and (1) finishes the implication. \(\square\)

**ARGUED, significance of (89).** In this route the input can be sought on the original observed field at a single physical period. No partition-function subtraction at a diverging lattice size or worst-case pinning estimate is used in that input. The test is stronger than the desired conclusion in that this sampler has independent distant outputs wherever their input sets are disjoint. The sum of errors in reconstructing the finer levels has been controlled separately. Showing that the conditional box draws at the starting mesh have small aggregate error remains an infrared problem.


## A bound on the pressure error without the unproved test

**PROVED for the represented \(SU(2)\) hypotheses with S.** The resampling argument can be used unconditionally if one pays for a collar of coarse variables. Let \(f_\beta(\boldsymbol r)=(\prod_i r_i)^{-1}\log Z_\beta(\boldsymbol r)\) as before, and \(f_{\beta,\infty}=\inf_{\boldsymbol r} f_\beta(\boldsymbol r)\) over rectangles of integer lengths at least four. At each \(P,N\) use the **actual** top parameter for both quantities. Put \(n=P d_N\). Then, for all \(P\) in the schedule and all sufficiently large \(N\),
\[
  0\le A_\beta(n):=n^4\big(f_\beta(n\mathbf1)-f_{\beta,\infty}\big)
                    \ \le\ C P^3\log(2P).                        \tag{91}
\]
In particular \(\Delta_\beta(n)\le 2^4 C P^3\log(2P)\). This is a uniform bound on the finite-size error in the **full** logarithmic partition function with the bulk term subtracted. It controls a possible divergence in the cutoff. It is much too large as a function of \(P\) to give (54). There is no matching of parameters across scheduled periods in (91).

### Holding the collar fixed

**PROVED.** Use the augmented density (90) with uniforms, and fix one sufficiently late \(m\), independently of \(P,N\), with \(N>m\). Use all the reverse samplers in the proof of (89)'s implication, with larger or smaller boxes as follows. For \(h>m\) take
\[
 r_h=\left\lceil b_h^{C_0}\big(\sqrt{d_h}+\log(2P)\big)\right\rceil
\]
as the minimum side in fine steps, with maximum \(2r_h\). Choose \(C_0\) a fixed sufficiently large constant. As there, the box counts, buffers, and radius bounds are valid since \(r_h/(P d_h)\to0\) uniformly in \(P\). For every prescribed positive constant \(\varepsilon_1\) we can make the sum of the reverse conditional errors less than \(\varepsilon_1\), uniformly in \(P,N\), by starting sufficiently late. Indeed in the error sum after (90) one now has \(b_h^{-C}r_h\) larger than \(12\log(2P)+\sqrt{d_h}\) by taking \(C_0>C\) and \(m\) large. This dominates the box and site counts and leaves a summable tail. Use the **exact** marginal at \(m\) in this comparison.

Treat level \(m\) momentarily as given. For every local log factor of the weight and of the reverse sampler densities, the radius of dependence on the level-\(m\) entries and independent reverse inputs together can be bounded by
\[
         \rho=10^3 \sum_{h>m} r_h/d_h
                  \ \le\ C_m\log(2P),\qquad \rho<P/100 .
\]
This follows by the same color and patch count as in (90), using \(b_h=O(1+\log d_h)\). The last inequality holds uniformly in \(P\) for late enough \(m\), since both series obtained by separating \(\sqrt{d_h}\) and \(\log(2P)\) have tails tending to zero.

Use half-open cells in a lift to the covering space. In the period cell \([0,P)^4\) let \(V\) contain all level-\(m\) bonds with base within \(4\rho\) of any face, and \(X\) all other bonds at that level. Thus
\[
                  |V|\le C_m P^3(1+\rho)
                              \le C'_m P^3\log(2P)
\]
where the size counts bonds. The level-\(m\) marginal has a strictly positive density and the marginal density \(p(V)\) obeys \(\log p(V)\ge-C_m|V|\) by the last noises in the forward direction.

Fix \(V=v_0\) for the moment. On the other variables use the exact conditional sampler for \(X\) given \(v_0\), followed by the local trial reverse steps. Denote its normalized density by \(v\). On average over \(v_0\) the TV distance from the true augmented conditional law is at most \(\varepsilon_1\), since the two joint laws use the same level-\(m\) marginal. Fix a \(v_0\) with conditional TV at most \(2\varepsilon_1\). The unnormalized density \(W\) with that collar has integral \(Z p(v_0)\), \(Z=Z_\beta(n\mathbf1)\). With
\[
                 F=\log(W/v),\qquad a=\log Z+\log p(v_0)
\]
the trial probability of \(|F-a|>1\) is at most \(C\varepsilon_1\), by the argument of (88). All drawing and conditional density versions can be chosen as in (90). The log of the conditional density for \(X\) itself is now one additional summand on the whole interior. It reads only that interior. Treat the draw of \(X\) as a single independent input with its stated law.


### Lifting to an arbitrary number of cells

**PROVED.** Use a cube of period \(kP\), \(k\ge3\) integral, with \(K=k^4\) period cells. Put the same \(v_0\) on the collars of every cell, use the lifted local weight, and use the lifted trial sampler with one independent interior input per cell and the local reverse rules everywhere. Write \(\widetilde F\) for the log weight minus the log trial density as before. Each summand other than the single-interior density terms has radius at most \(\rho\) in its reverse inputs and its reads of level \(m\). In particular it can read at most **one** interior.

Start with all inputs periodically repeated across the \(K\) cells. Then \(\widetilde F=K F\). Make the following updates with independent fresh inputs.

1. Refresh all interior inputs, with one update per cell. A changed summand touches at most one such update. The change due to a given cell equals the change in \(F\) on the base under a refresh of \(X\), since all reverse inputs are still periodic. The terms reading that interior correspond one to one to the base terms reading \(X\), by the collar width.
2. Subdivide each cell into \(J'=8^4\) half-open cubes of side \(P/8\). In the same order of the \(J'\) positions in every cell, refresh all reverse inputs in the small cubes at a given position, with one update per small cube. No summand touches two updates at the same position. The change for a small cube uses only reverse inputs or level-\(m\) entries within the cube enlarged by \(2\rho\) on each side. These reads project injectively to the base for the reverse inputs. The enlargement meets at most one interior, by the two collars of width \(4\rho\) between interiors. Even at corners this holds in each coordinate separately. Thus, averaging also over the initial inputs, the change has the law of a change in \(F\) under an ordinary base refresh. Indeed distinct projected reverse labels used in the change are independent with their prescribed laws, and if an interior array is used it is a single independent draw from the conditional table at \(v_0\). The single-interior density terms do not change here.

Call a change bad if its absolute value exceeds two. Each bad probability is at most \(2C\varepsilon_1\) by the base estimate. To control **arbitrarily many cells**, condition on all initial inputs. For any one of the \(1+J'\) types of updates, conditional bad probabilities are identical across period cells, by translation of the rules and simultaneous order within that type. Each update then uses only independent fresh inputs attached to cells within max-distance one in the cell lattice. Hence its bad event is independent of the whole family of events outside max-distance two. The number of other events within distance two is bounded by an absolute constant \(D\), for example \(5^4(1+J')\). Fix \(x=1/(2(D+1))\), \(p=x(1-x)^D>0\). By Markov's inequality and a union bound over **types**, choosing \(\varepsilon_1\) sufficiently small absolutely, there is a choice of initial inputs with \(F\ge a-1\) and every conditional bad probability at most \(p\).

With these deterministic initial inputs the probability that no update is bad is at least \((1-x)^{(1+J')K}\). Here is the elementary local lemma argument. Induct on the size of a set of other events conditioned absent. For a given event, conditioning just on the absence of non-neighbors leaves its probability at most \(p\). The conditional probability of also avoiding the at most \(D\) neighbors is at least \((1-x)^D\) by adding them one at a time and using the induction hypothesis. With no neighbors there is no extra conditioning to do. Division thus gives probability at most \(x\) for the event under the full conditioning, starting with the unconditional bound. Multiplication of the successive complementary probabilities proves the assertion and justifies positive denominators.

The final inputs are independent with precisely the lifted trial laws. On the event of no bad update,
\[
                  \widetilde F\ge K(a-1)-2(1+J')K .
\]
Integrating its exponential gives the frozen-collar integral at least \(\exp[K(a-C)]\) for an absolute \(C\). Finally unfreeze the collars. In the augmented weight the level-\(m\) links occur only as outputs in the noises of the \(m+1\) step. Changing arbitrary collar entries costs a factor of at most \(\exp(C_m K |V|)\) in either direction, pointwise, by the price bound. Integrating over those entries with probability Haar yields
\[
          \log Z_\beta(kn\mathbf1)\ge
            K\big(\log Z_\beta(n\mathbf1)-C_m(1+|V|)\big).
\]
All forward kernels on the cover are normalized, as in (90). Taking \(k\to\infty\) proves (91), because coordinatewise pressure monotonicity gives \(f_\beta(kn\mathbf1)\downarrow f_{\beta,\infty}\), finite by bounded prices. \(\square\)


### Local comparison to any larger periodic geometry

**PROVED.** A useful consequence holds without any representation assumption on the other geometry. Let \(\boldsymbol r\ge n\mathbf 1\) have even integer lengths. Use Wilson at the same \(\beta\). Suppose \(0\le H_0\le1\) reads only links with both endpoints in a box of side lengths \(n/2\) in lattice steps (including endpoints). Use that same observation on both tori, with the same orientation and relative coordinates. Then
\[
 \boxed{\displaystyle
       \mathbb E_{\boldsymbol r} H_0
        \ \le\ e^{A_\beta(n)}(\mathbb E_{n\mathbf1}H_0)^{1/16}.}   \tag{92}
\]
The estimate itself uses only Wilson transfer. Together with (91) it gives a uniform absolute-continuity bound at fixed physical size, independent of all the larger lengths and of the cutoff. Bounded conditional probabilities of observations whose block cones fit in the box are eligible functions \(H_0\).

Here is a derivation allowing incommensurate larger lengths. Put \(w=n/2\), and in each direction let \(K_i\) be the largest power of two with \(K_i w\le r_i\). Thus \(K_i\ge2\) and \(K_i\ge r_i/n\). Reflect across the end of the occupied interval in that axis and append the reflected product. As long as the occupied length is at most \(r_i/2\), reflection positivity and Cauchy–Schwarz against the constant one show that the new expectation is at least the square of the old. Indeed condition on the spatial links at the two cuts in that direction, as for (8). Repeat to get \(K_i\) contiguous copies alternating in orientation. Doing this in all axes gives a product whose expectation is at least \((\mathbb E_{\boldsymbol r} H_0)^{\prod_i K_i}\).

Now compress one axis \(i\) at a time to length \(n\). In the current geometry \(\boldsymbol y\) the uncompressed \(i\) length is \(r_i\). Let \(D\) be the length-\(w\) path kernel with the first interval's product inserted, including all as yet uncompressed transverse reflections. Reflected intervals give \(D^*\), by reversing the paths. Products of boundary-slice functions are included by multiplication at the common endpoints. The current expectation has numerator
\[
  \operatorname{Tr}\!\left((DD^*)^{K_i/2}T^{r_i-K_i w}\right)
         \ \le\ (\operatorname{Tr}DD^*)^{K_i/2}\lambda_0^{r_i-K_i w},
\]
by positivity and the trace power bound. Here \(T,\lambda_0\) refer to this direction and transverse geometry. On the compressed geometry \(\boldsymbol y'\), \(\operatorname{Tr}DD^*\) is \(Z_\beta(\boldsymbol y')\) times the expectation with the first two intervals. Dropping the reflected interval only increases this expectation, since the factors are in \([0,1]\). Also \(\lambda_0^n\le Z_\beta(\boldsymbol y')\). Thus compression costs at most
\[
        \exp\{V(\boldsymbol y)(f_\beta(\boldsymbol y')-
                                     f_\beta(\boldsymbol y))\}
\]
times the new one-interval expectation to the power \(K_i/2\). Here \(V\) denotes volume in lattice sites. The orientation of the retained interval is unchanged.

In composing these estimates, each volume is multiplied by the preceding powers \(K_j/2\), giving at most \(V(\boldsymbol r)\), since \(K_j/2\le r_j/n\). The pressure increments are nonnegative and telescope to at most \(f_\beta(n\mathbf1)-f_{\beta,\infty}\). Take the \((\prod_i K_i)\)-th root and use \(V(\boldsymbol r)/\prod_i K_i\le n^4\). This proves (92), including the exponent \(1/16\). \(\square\)


## A finite ordinary two-slab test, with no pins

**PROVED implication under S.** I next give a route that uses ordinary unconditioned probabilities on a finite list of **fixed-mesh** cubes. It suffices to have small TV dependence of two thin parallel slabs on average in each of finitely many ranges of side lengths, at an **absolute fixed accuracy**. Here dependence means TV from the product of the two marginals. No test of a sampler is needed. This sufficient condition charges spatially invariant shared information too.

First use the literal \(P\)-independent top parameter \(b_N\), or more generally any one choice \(\beta_N\) with a represented reference history on a **single** fixed permitted cube of physical side \(P_0\) at that same parameter. Use the reference step parameters at this cutoff on all auxiliary cubes in the test. They are defined by the same local rules, with the forest version of (90) permissible, and will only be needed down to \(m\). There is no assumption of a represented density on the test cubes. The same construction works separately at each target parameter with uniform reference hypotheses, as specified after the proof.

Choose a finite \(B_0\ge1\) bounding \(16 A_{\beta_N}(P_0d_N)\) for all sufficiently large \(N\), possible by (91). Fix a positive integer \(J_1\) with
\[
                           2^{-J_1} B_0<1/80 .
\]
Take \(m\) sufficiently late, fixed independently of \(N\). In each of the \(J_1\) ranges
\[
  R=2^jP_0,\qquad j=1,\ldots,J_1,\qquad
  s=4k/d_m\in[R,2R),\quad k\in\mathbb Z,                          \tag{93}
\]
use the auxiliary cube of physical side \(s\), with \(s d_N\) fine steps. Observe the two level-\(m\) slabs about zero and \(s/2\) of half-width \(s/16\), by the same base-point rule as in the question. All sides from \(m\) through \(N\) are divisible by four. Write \(b_{\rm ind}(s,m,N)\) for the TV of their joint law from the product of its marginals. Use the arithmetic mean over the \(K_R=R d_m/4\) samples of one range.

**GUESSED input, unproved.** For one such late \(m\), suppose that for each of (93)'s ranges, for all sufficiently large \(N\),
\[
 \boxed{\displaystyle
                 K_R^{-1}\!\!\sum_{k=K_R}^{2K_R-1}
                          b_{\rm ind}(4k/d_m,m,N)\le\eta_0 .}      \tag{94}
\]
Here \(\eta_0>0\) can be chosen **universally**, as below. The required lateness of \(m\) can depend on the fixed reference data, \(J_1,P_0\), and the universal accuracy. Thus the number of observations in the test can be large, but need not grow with the cutoff or the target periods. I have not shown (94).

**PROVED.** Condition (94) implies the target for every fixed observation level. The proof has two parts. One transfers a reverse comparison to geometries where only the Wilson and local blocking definitions are available. The other turns an average of ordinary independence errors into a bound on the total pressure defect. In the second part it is important to control high-entropy tails of the transfer spectrum.

### Reconstructing local fine data on the auxiliary cubes

**PROVED.** In the following local argument it suffices that \(s\) lie in the bounded range from \(P_0\) to \(2^{J_1+1}P_0\) and have compatible side lengths as above. Constants may depend on this range. Put
\[
                     u_h=d_h^{-1/3},\qquad h>m .
\]
Working at step \(h\to h-1\), use the variables \(U_h^\#\) of (74) and the forward uniforms of (90). At a fine site \(i\) let \(X_i\) be its group of nonforest links in this gauge. Condition on the coarse links with bases in any set containing the radius \(5u_h\) neighborhood of \(i\) in physical units, and on any previous groups \(X_j\) away from \(i\). Let \(Z_{\rm near}\) consist of just these pins with bases at distance at most \(2u_h\). Then on the auxiliary torus the conditional law of \(X_i\) given **all** the pins and any additional distant fine groups or coarse observations at distances at least \(5u_h\) differs from a kernel of \(Z_{\rm near}\) alone in mean TV by at most
\[
                            C e^{-c d_h^{1/3}} .                  \tag{95}
\]
The kernel can be taken from the reference cube. Previous groups can be arbitrarily close to the source, with the estimate averaged over their actual values. The statement is only used for possible sets of observations, with repetitions discarded.

To see this, use the augmented law from level \(h-1\) to \(N\), in original link coordinates with the additional uniforms, including all forward steps in between. The joint weight is the product of the Wilson plaquette factors and the positive noise factors of (90). For all sufficiently late \(h\) their physical read diameters are less than \(u_h/10\), including all forest gauge operations, by S. The same is true of the read radii of the reduced groups \(X_j\). Let \(Y\) consist of all original links and all uniforms at all these levels with bases in the closed annulus from \((3/2)u_h\) to \((5/2)u_h\) about \(i\). Given \(Y\), the variables strictly inside and strictly outside the annulus are independent by the product weight. Indeed no factor reads both. The additional pins in \(Z_{\rm near}\) read only the inside and \(Y\), and all the other pins read only the outside and \(Y\) since their bases are at distance \(>2u_h\). Thus
\[
       {\cal L}(X_i\mid Z_{\rm near},Y)
\]
is the very same conditional kernel on both tori. The finite interior weights after fixing \(Y\) agree, and the interior pin functions agree. This also holds for the regular conditional versions almost everywhere since the full laws on the local variables are equivalent to product reference at fixed cutoff. We can take the conditional of the interior law with its given pins. If \(Y\) is added to the conditioning in (95), this kernel is the resulting law.

On the reference cube I claim
\[
 \mathbb E\,d_{\rm TV}\big(
 {\cal L}(X_i\mid Z_{\rm near},Y),
 {\cal L}(X_i\mid Z_{\rm near})\big)
                              \le C e^{-c d_h^{1/3}}.             \tag{96}
\]
Here it is essential to allow information from **all finer levels** in the annulus. First take just the level-\((h-1)\) links and the level-\(h\) links and uniforms in \(Y\), and include all original \(U_h\) outside radius \(u_h\). Use (74) in its version with arbitrary previous reduced pins and uniforms proved for (86) and (90). Indeed every coarse link with base up to \(2u_h\) is given, and all nongiven target entries at this stage are distant. To recover the original \(U_h\) on the far set use reduced groups up to \(O(l_{h-1}/d_h)\) closer and independent forest variables. This gives a bound \(C(P_0d_h)^4 \exp(-c b_h^{-C}u_h d_h)\) on the mean distance from conditional independence. Fixed pins also appearing in \(Y\) can simply be copied.


Next generate the higher levels in reverse order of blocking. Starting from \(a_h=u_h\), put \(a_k=a_{k-1}+d_k^{-1/2}\) for \(k>h\). These radii are all \(<(3/2)u_h\) for late \(h\), by geometric growth. Retain only the higher links and uniforms at distances at least \(a_k\) at each level. In the exact reverse draws for level \(k\), replace the conditional given the entire \(U_{k-1}\) by the conditional given just \(U_{k-1}\) at distances at least \(a_{k-1}\). For these retained outputs the mean TV expense is bounded by
\[
                    C(P_0d_k)^4\exp(-c b_k^{-C}\sqrt{d_k})
\]
by (74) with uniforms, using as source the distant level-\(k\) groups and as target the missing coarse data. The independent forest trees for the original links consume only \(O(l_{k-1})\) steps of this buffer. In the exact law a reverse draw is independent of all earlier, coarser draws given the whole preceding link level. Consequently the replacement bound for the joint law with \(X_i,Z_{\rm near}\) and the other retained data follows by telescoping with exact prefixes and replacement suffixes. More explicitly, conditional on the true whole prefix the retained draw has its exact kernel given \(U_{k-1}\), and after that draw the replacement kernels use only retained data. Integrate out any unretained variables. The costs sum to \(C e^{-c d_h^{1/3}}\) as in (84). In the resulting experiment the whole higher annulus is sampled from the already retained far \(U_h\) by a separate kernel. This cannot increase the earlier dependence from \(X_i\) given \(Z_{\rm near}\). Returning to the exact experiment costs at most twice the replacement error in the conditional dependence, by the triangle inequality and projection onto the retained variables with \(Z_{\rm near}\). The marginal of \(X_i,Z_{\rm near}\) never changed. This proves (96).

The TV integrand in (96) is a function in \([0,1]\) of \(Y,Z_{\rm near}\) with the two **reference** kernels. After averaging over the forward uniforms, its value given the fine Wilson input reads only a box of radius \(3u_h\) for late \(h\), say. Indeed the extra radii are bounded by a constant times \(\sum_{k\ge h} H_k^{o(1)}/d_k=o(u_h)\), including the \(h\to h-1\) generation. This bound follows directly by domination by \(d_k^{-1/2}\) on late levels and geometric summation. The local functions and uniform laws are identical on the two tori. Apply (92) with \(n=P_0 d_N\) and (91) to the integrand. The result on the auxiliary torus is at most \(C e^{-c d_h^{1/3}}\) with adjusted constants. Since the first conditional kernel is common to the two geometries, the independence given the annulus and conditional Jensen now prove (95). This use of (92) concerns **one local error function** at a time. Applying (92) directly to an entire large slab would be unjustified.

In particular the TV dependence of two opposite **raw spatial slices** on a test cube is at most
\[
                         b_{\rm ind}(s,m,N)+o_m(1)                \tag{97}
\]
uniformly in the stated bounded range and \(N\ge m\). To see this, at each step enlarge the two current windows by \(6u_h\) on each side to give the observed coarse windows. Their total accumulated enlargement at level \(m\) is smaller than \(s/16\) for large \(m\). To reconstruct a fine window, reveal its reduced site groups one at a time, conditioned on its own enlarged coarse window and all previous groups there in the fine window. Formula (95) gives mean TV error at most \(2C e^{-c d_h^{1/3}}\) between these conditionals and those also given the opposite fine window's reduced groups and the opposite enlarged coarse window, by comparing both to the same near kernel. This uses the conditional law identity for mean TV, averaging over the actual prefixes. Recover original links with the independent tree variables, disjoint between windows. Telescoping as in (83) gives a product reconstruction of the two windows with total error at most \(C(s d_h)^4 e^{-c d_h^{1/3}}\) at the step. One can first replace one window by its exact draw given its own coarse window alone, then replace the other by contraction, just as for (83). These exact separate conditionals preserve each marginal. The product of the two true coarse marginals therefore maps to the product of the two true fine marginals. Sum the errors over \(h>m\), using the fixed upper bound for \(s\) and geometric growth, then project the enlarged coarse observations from the two test slabs. This proves (97).


### From average dependence to a small defect

**PROVED.** In any transfer direction on an even box side \(r\), denote the probabilities \(\lambda_j^r/Z\) by \(w_j\), and put \(\alpha=1-w_0\). If \(d\) denotes TV dependence of its two opposite raw spatial slices, their Hellinger integral with the product of their marginals is at least \(1-d\), by pointwise domination of the minimum. As in (86) it is at most \(\sqrt{w_0}\). Consequently
\[
        \alpha\le1-e^{-p_i}\le1-w_0^2\le4d.                       \tag{98}
\]
The first two comparisons use \(\sum w_j^2\le w_0\) and \(\sum w_j^2\ge w_0^2\). They hold on odd sides too, without the last comparison.

Take an octave \([R,2R]\) in (93) and let \(L=R d_N\). As in (55) grow all four sides from \(L\) to \(2L\) one step at a time, using four increments in each round \(r=L,\ldots,2L-1\). For each increment record \(\alpha\) in its direction in the current box \(\boldsymbol y\), whose entries are \(r\) or \(r+1\). Let \(\bar\alpha\) be the arithmetic mean of these \(4L\) numbers. Then
\[
            \bar\alpha \le 4 K_R^{-1}\!\sum_{k=K_R}^{2K_R-1}
                      b_{\rm ind}(4k/d_m,m,N)+o_m(1).             \tag{99}
\]
Here are the interpolation details. All boxes between the two cubes, and their one-direction doubles, have coordinates in \([2 n_0,4L]\) with \(n_0=P_0d_N\). For a varying length \(t\) in one axis with fixed other sides of product \(Q\), use the same transfer to define
\[
      f_\beta(t)=Q^{-1}t^{-1}\log\sum_j\lambda_j^t
\]
also on real lengths in that axis. As a function of \(z=1/t\) this is increasing and convex. Monotonicity follows by power norms as before, and convexity follows by Hölder, or by writing \(z\log\sum_j e^{(\log\lambda_j)/z}\) as the perspective of the convex log-sum-exponential. Explicitly, at \(z=\theta z_1+(1-\theta)z_2\), use Hölder weights \(\theta z_1/z,(1-\theta)z_2/z\) on the two series. When \(n_0\le t\le4L\) the range of values has length at most \(A_{\beta_N}(n_0)/n_0^4\) by monotonicity against the integer cube of side \(n_0\) and the infinite-volume infimum. At \(t\ge2n_0\), convexity and comparison to \(z=1/n_0\) thus bound the slope in \(z\) by \(2 A_{\beta_N}(n_0)/n_0^3\).

Round \(r\) down to the nearest multiple \(s d_N\) of \(4d_N/d_m\), and replace the current box by that cube. The change in each length and its double is \(O(d_N/d_m)\). Applying the slope bound one coordinate at a time shows that \(p_i=2V(f_\beta(\boldsymbol y)-f_\beta(D_i\boldsymbol y))\) changes by \(O(1/d_m)\) uniformly in \(N\). Indeed the change in reciprocal length is \(O((d_N/d_m)n_0^{-2})\), volumes are \(O(n_0^4)\), and their relative changes are \(O(1/d_m)\), with constants depending on the finite range. The original pressure differences are \(O(n_0^{-4})\). Thus the change in \(1-e^{-p_i}\) obeys the same bound. On the rounded cube all four directions have the same \(p_i\) by symmetry. Apply (98) in time and then (97). Each sample accounts for the same number \(4d_N/d_m\) of rounds. This proves (99).

For any one increment, write \(H(w)=-\sum_j w_j\log w_j\) and set \(\phi(t)=t+2t\log(1/t)\) for \(0<t\le1\), \(\phi(0)=0\). Then
\[
 H(w)\le \phi(\alpha)+2\alpha\log\sum_j\sqrt{w_j}
       \le \phi(\alpha)+\alpha\big(16\Delta_{\beta_N}(L/2)
                                              +\Delta_{\beta_N}(L)\big).
                                                                    \tag{100}
\]
For the first inequality split off the largest weight and normalize the remaining probabilities by \(\alpha\) when it is positive. Their entropy is at most twice the log of the sum of their square roots by Jensen's inequality for the logarithm. The binary entropy is at most \(\alpha+\alpha\log(1/\alpha)\). For the second inequality, twice the indicated log equals the current volume times the pressure drop from the box with the active side halved to the current one. This holds also for odd \(r\) by using real powers in that direction. All these pressures are between those for the \(L/2\) and \(2L\) cubes. The volume is at most \((2L)^4\), giving (100).

The entropy estimate for increasing a side by one before (55) bounds the pressure drop by \(H(w)/(V(\boldsymbol y)(r+1))\). Multiply by \((2L)^4\) and sum. Using \(V(\boldsymbol y)\ge L^4\) and concavity of \(\phi\) gives, suppressing the parameter,
\[
        \Delta(L)\le64\left(\phi(\bar\alpha)
                     +\bar\alpha\,(16\Delta(L/2)+\Delta(L))\right).
                                                                    \tag{101}
\]
This is the reason a fixed small **average** of independence errors suffices. Small excited weight alone need not imply small entropy. Here the entropy of any residual spectrum is charged against two consecutive scales, multiplied by its weight.

Choose a universal \(\tau_0>0\) so small that whenever \(0\le x\le\tau_0\),
\[
       64x<1/2,\qquad 128\cdot16x\le1/2,\qquad
                                      128\phi(x)\le1/160.
\]
This is possible by continuity. Take \(\eta_0=\tau_0/8\). Under (94), for sufficiently late \(m\), (99) gives \(\bar\alpha\le\tau_0\). Equation (101) now implies
\[
                        \Delta(L)\le 1/160+\tfrac12\Delta(L/2).
\]
Starting from \(\Delta(n_0)\le B_0\) and iterating over (93), the final defect is less than \(1/80+1/80=1/40\). Its side length lies between \(1024\) and \(2^{J_1}P_0 d_N\) for late cutoffs. Apply (54) and (1). This proves the implication. \(\square\)

**PROVED scope.** If the target parameter depends on the period, the same implication applies when there is a matched reference cube with the above hypotheses uniformly at that parameter, and (94) holds for the required pairs of target periods and cutoffs. For the literal choice \(b_N\), a single reference period works. In particular, in this latter setting failure of the target forces, for every sufficiently late \(m\), a violation of the absolute-accuracy test on some range in this **fixed bounded list**, at arbitrarily large cutoffs. This is a contrapositive of sufficiency. It would be incorrect to infer failure of the half-shift bound from a violation of (94).


## Four rectangular experiments and a surface bound

**PROVED.** There is a still shorter test if one allows rectangular probes. I give precise equivalence with a **sufficient seed**, so that its strength relative to the question is explicit. Use a sequence of top parameters \(\beta_N\) and a reference cube of fixed physical side \(P_0\) at those parameters as for (93). In particular this applies to the literal calendar. Given a multiple of four \(R\ge P_0\), take four rectangular tori, indexed by \(j=0,1,2,3\), of physical sides
\[
               (\underbrace{2R,\ldots,2R}_{j},
                       \underbrace{R,\ldots,R}_{4-j}) .          \tag{102}
\]
Take the first still short axis as time and the two ordinary slabs of half-width \(R/16\) as in (94). Use the local maps with the reference parameters and observe at a common late \(m\). Let \(d_j(R,m,N)\) be their TV from the product of marginals. These are **ordinary independence** tests, with no shift. The following are equivalent.

1. For every sufficiently large \(N\), the Wilson seed (54) holds with some \(L\le M d_N\) for a fixed \(M\).
2. For some fixed \(R\), at arbitrarily late fixed levels \(m\),
\[
                       \max_{0\le j\le3}\limsup_N d_j(R,m,N)
                                                     \le \epsilon_2 .     \tag{103}
\]
Here \(\epsilon_2>0\) is any fixed number small enough that \(15[-4\log(1-2\epsilon_2)]<1/40\) and \(2\epsilon_2<1\). For the sufficient direction from (103) one such level, sufficiently late in terms of \(R,\epsilon_2\) and the reference data, suffices. **Whether (103) holds is unproved.**

**Proof.** The local argument (95) is unchanged for all compatible rectangular tori with every physical side at least \(P_0\). Indeed (92) works with exactly the same bound in these geometries. The reference estimates in (96), the annulus size, and the read radii use only the fixed reference geometry. The dependence of the accumulated error in (97) on the tested size is solely through the volume count and having room for the enlarged windows. For the four fixed tori it is \(o_m(1)\) as there. Thus under (103) the TV from independence for the raw opposite slices on every one of them is at most \(2\epsilon_2\) eventually. By the Hellinger estimate in (98) this implies
\[
                 p_{j+1}\le-4\log(1-2\epsilon_2)
\]
on the \(j\)-th box. In the successive doublings at fixed parameter, the total \(\Delta_{\beta_N}(R d_N)\) is exactly the sum of these four defects with weights \(2^{3-j}\), by telescoping the logarithms. This proves (54).

Conversely (54) gives, by (5)–(7) and (55), exponentially small directional defects at all large physical sizes of bounded aspect ratio. This follows by the pressure interpolation after (7), taking a fixed number of dyadic increments to cover the given ratio. For example the \(j\)-th rectangle with time side shortened to half and all its one-direction doubles fit between cubes of sides \(u\) and \(16u\) for a dyadic seed descendant \(u\le R d_N/2<2u\). In particular in time the excited sum \(s_{n/2}\) with \(n=R d_N\) is at most \(C e^{-cR}\), uniformly for the four geometries and late cutoffs.

To verify the ordinary independence conclusion for thick raw windows, keep the setup of (2) with the relevant transverse lengths, writing \(G_g=\lambda_0^g\,|\psi_0\rangle\langle\psi_0|\) for the ground part, with \(\psi_0>0\) normalized. Replace both gaps \(T^g\) by \(G_g\). The resulting law, normalized by \(\lambda_0^n\), is a product since its two windows have separate ground endpoints. In the unnormalized density integral, replacing one gap at a time costs at most
\[
                  \lambda_0^n \sqrt{s_{2g}(1+s_{2g})}
\]
per gap in \(L^1\). Indeed the difference kernel has Hilbert–Schmidt norm \(\lambda_0^g\sqrt{s_{2g}}\) and the complementary path integrates to either \(T^{n-g}\) or \(G_{n-g}\), with nonnegative kernel and norm at most \(\lambda_0^{n-g}\sqrt{1+s_{2g}}\). This is Cauchy–Schwarz as in (2). Normalization and projection onto each marginal then give at most a constant times \(\sqrt{s_{2g}(1+s_{2g})}\) for TV from the product of the **actual** marginals. Use \(2g\ge n/2\) and (1)'s product-kernel argument. The cone estimate holds uniformly for every \(m\) beyond a fixed level. Hence for a sufficiently large fixed \(R\), (103) holds even on an entire tail of observation levels. This proves the equivalence. \(\square\)

**PROVED, surface bound with a matched fixed reference.** For the same sequence \(\beta_N\), in (91) one can take
\[
                 A_{\beta_N}(R d_N)\le C R^3                     \tag{104}
\]
for every multiple of four \(R\ge P_0\), uniformly in sufficiently large \(N\). The constant can depend on the reference cube. In particular (104) applies for all larger target periods with literal top choice \(b_N\). For period-dependent parameters a uniform extension follows from (145) below.

To see (104), use (95) on (102), now for arbitrary \(R\), with its size-independent constants. The one-site log-ratio argument of (86) uses only the last noise or the bare action and the bounded local step prices. Thus it applies on these tori without the represented formula. In detail, for marginal \(U_h\) use the last step \(h+1\to h\) with all its tags averaged to get the one-bond log-ratio \(O(b_{h+1})\), or the bare price at the top. The marginal is gauge invariant by the local block choice, so the forest change preserves this argument. For the joint with \(U_{h-1}\) use the step ratio proof of (86), summing out its tags. These give conditional one-site bounds \(e^{\pm b_h^C}\) whether or not the distant variables are pinned. Thus the mean TV estimate from (95) for the two site conditionals in (97) gives a conditional information expense at most \(C b_h^C e^{-c d_h^{1/3}}\), by the symmetrized relative entropy bound used in (86).

Start with the central slices and use the widths \(6u_h\) in the proof of (97). Stop at one sufficiently late **fixed** \(m\), so that the total accumulated width fits even at \(P_0\). At any level \(h\) the two current arrays contain at most \(C R^3 d_h^4\) bonds, since the physical half-width is bounded by a fixed constant and each transverse length is at most \(2R\). The argument of (87) therefore bounds the raw mutual information by \(C_m R^3\) at the last level plus
\[
                   C R^3\sum_{h>m} d_h^4 b_h^C e^{-c d_h^{1/3}}
                                      \le C' R^3.
\]
For clarity, in using original links in this argument the step laws can be defined by the original patch transition at each rectangle. Their equivariance at arbitrary gauges and translation on the whole torus follows by the same local frame and connector transformation as before (75), including the fallback branches. On the frame fallback the selected tree transports transform at the center and the endpoint, the tests use gauge-invariant plaquette and loop prices, and the finite tree weights are unchanged. The fallback predictor uses one of the same connectors with fixed weights (RG/Patch.lean 93–115, 123–179, RG/Block.lean 31–67). Equivalently, for the **one-bond** log-ratio on reduced configurations one only needs the last-noise ratio on original links: integrating over the original trees with the same tree values preserves this ratio. For the disjoint independent trees in (87) one uses gauge invariance. The version with the forest at every step has the same conditional kernel, since its center gauges are identity.

The first inequality in (86) bounds the four directional defects on (102) accordingly, and telescoping their weighted sum gives \(\Delta_{\beta_N}(R d_N)\le C R^3\). Finally
\[
                 A_{\beta_N}(R d_N)
                     =\sum_{j\ge0}16^{-j-1}\Delta_{\beta_N}(2^j R d_N)
                     \le C' R^3
\]
by pressure monotonicity and geometric summation. This proves (104). \(\square\)


## A lower bound extensive in the transverse volume

**PROVED under S with a matched reference cube as for (104).** In one transfer direction take a physical time length \(p\ge P_0\) and spatial periods \(M_1,M_2,M_3\ge P_0\), all multiples of four. Let \(n=p d_N\), \(V_s=M_1M_2M_3\) in **physical** units, and keep \(\beta_N\) throughout. With the spatial geometry understood in \(Z\) and \(\lambda_0\), there are constants \(c,C>0\) independent of these four lengths and of all sufficiently large cutoffs such that
\[
 \boxed{\displaystyle
  c V_s e^{-C p}\ \le\
       \log\frac{Z(n)}{\lambda_0^n}
       \ \le\ 2\log Z(n)-\log Z(2n)
       \ \le\ C V_s .}                                           \tag{105}
\]
In particular the thermal trace per unit spatial volume does not collapse to its ground contribution at any fixed finite period in the cutoff limit, in the logarithmic sense of (105). The upper bounds follow from \(e^{-p_i}\le w_0\) and the proof of (104), which works with the actual product of the transverse lengths in its site count and with \(p\ge P_0\). For the **lower** bound I use a family of separated noisy bits with a short-time reflection signal. The key device is a product of small tests in an orthonormal basis built from conditional means. Directly assuming independent packets would not be justified.

### A signal in the stationary ground-state process

**PROVED.** In the transfer direction use the normalized ground eigenfunction \(\psi_0>0\), with spatial slice density \(\psi_0^2\) and Markov transition
\[
               \frac{T(x,y)\psi_0(y)}{\lambda_0\psi_0(x)}\,dy .
\]
It preserves that density and is reversible by the kernel symmetry. Add the temporal links by their usual conditional law on each step. For any fixed spatial torus and cutoff this is the limit on every bounded time window of the Wilson laws with time length going to infinity. Indeed \(T^r/\lambda_0^r\) converges in Hilbert–Schmidt norm to the ground projection by the simple top and square summability. Insert the bounded window kernel as in (70) and divide the trace by \(Z/\lambda_0^{\text{length}}\to1\). The convergence holds for arbitrary bounded measurable window tests. Apply the prescribed local block maps to this stationary process, with parameters from the reference and embedding aligned along the time axis.

In this process one has the following two estimates at observation level \(m\), as \(m\) increases, uniformly in \(N\ge m\) and the spatial periods. Use \(L\) and \(B_a=\mathcal B(X_a)\) from the proof of (29), with packet definition and parameters from the reference cube. Write \(\mu_0=e^{-D(0)/2}\) and
\[
       c_0=e^{-D(0)}
                  \left(\iint\cosh(D(4)u\cdot v)\,d\sigma(u)d\sigma(v)-1\right)>0 .
\]
For \(\eta_m=d_m^{-1/3}\) and \(\mathcal D\) any collection of other level-\(m\) links at physical distance at least \(4\eta_m\) from the packet center,
\[
 \begin{split}
     \mathbb E\,|\mathbb E[B_0-\mu_0\mid\mathcal D]|&=o_m(1),\\
     \mathbb E[(B_0-\mu_0)(B_{4L}-\mu_0)]&=c_0+o_m(1).            \tag{106}
 \end{split}
\]
We will only use finite collections in the first line.

Here is a transfer of the assertions to this process which avoids assuming any weak-field representation of the ground state. Begin on the reference cube with the observables \(B_0\) and \((B_0-\mu_0)(B_{4L}-\mu_0)\). By (34)–(35) and the cosine integrals, each conditional mean, given all level-\(m\) links at distance at least \(\eta_m\) from the origin, differs in \(L^1\) from its stated constant by \(o_m(1)\). Indeed the sign of a conditional deviation is an allowed remote multiplier in (35), since \(R_*/d_m=o(\eta_m)\), and all color coefficients used in the sphere integrals are bounded. Include also the annulus data \(Y\) from the proof of (96) with \(u_h\) replaced by \(\eta_m\), now just on levels \(m,\ldots,N\) with the uniforms for steps above \(m\). The error remains \(o_m(1)\). To verify this, redraw the higher annular data from the distant \(U_m\) by the reverse comparison in (96) starting at \(a_m=\eta_m\). The entire cost is \(O(e^{-c d_m^{1/3}})\), and any bounded test of the new data is then a bounded test of the distant \(U_m\) after conditional averaging.

In particular the absolute conditional-mean errors **given just the annulus** have expectation \(o_m(1)\). The interior rule given this annulus is common to every larger compatible periodic geometry, by the product density argument of (95). Each error is a bounded function of the annulus with a local read in the top field after averaging the forward inputs. Apply (92) with reference side \(P_0d_N\), dividing by a fixed bound as needed, and use (91). This gives \(o_m(1)\) there too, since the reference pressure cost is fixed. Conditional on the annulus the interiors are independent of the outside, so the same estimates hold against any bounded remote multiplier on \(\mathcal D\). Send the time period to infinity at fixed other parameters as above. For the first assertion one can take the supremum over the multiplier after passing to the limit, using the same error for each multiplier. This proves (106).


### From the signal to the power trace

**PROVED.** Fix a sufficiently late level \(m\). Take packet centers on a single observed spatial slice, separated by at least \(8\eta_m\), so the other packets' links are always at least \(4\eta_m\) away from a given center. For example, use the integer physical spatial grid at late \(m\), giving \(b'=V_s\) centers. Use two such arrays at times \(-2L,2L\) in observed lattice units. Generate a bit \(X_i\in\{-1,1\}\) per packet on the positive slice with conditional mean \((B_i-\mu_0)/4\), independently given the packets, and bits \(Y_i\) by the same rule on the negative slice with separate randomness. Here the subscript denotes spatial center. The one-array laws agree and we denote that law by \(\pi\). For a fixed order of centers let
\[
            u_i(X_{<i})=\mathbb E[X_i\mid X_{<i}],\qquad
            f_i(X)=\frac{X_i-u_i(X_{<i})}{\sqrt{1-u_i(X_{<i})^2}} .
\]
All bit arrays have positive probability and \(|u_i|\le1/2\). Hence \(|f_i|\le2\). By (106), \(\mathbb E |u_i|=o_m(1)\) uniformly, since any bounded function of the earlier bits averages to a bounded remote multiplier. Also \(\mathbb E X_iY_i=c_0/16+o_m(1)\). As \(|f_i(X)-X_i|\le C |u_i|\), for all sufficiently late fixed \(m\) there is a fixed \(a>0\) with
\[
                             \mathbb E f_i(X) f_i(Y)\ge a
                                      \quad(1\le i\le b').         \tag{107}
\]
For any subset \(J\) of the centers set \(F_J(X)=\prod_{i\in J} f_i(X)\), including the constant one. These functions are orthonormal in \(L^2(\pi)\): in descending index order integrate factors that occur twice by their conditional second moment one, and the largest index occurring just once gives conditional mean zero.

Cut the fine process at observed times \(-L,L\). The cones of the two arrays lie on the outer sides of the cuts since \(R_m d_m=o(L)\). Conditional expectation from an array to its nearest cut gives a common contraction \(\mathcal C\) from \(L^2(\pi)\) to \(L^2(dx)\), where the conditional mean given the slice \(x\) is multiplied by \(\psi_0(x)\). The contraction follows from conditional Jensen. The two maps agree by reflection in time, because the packet depends only on spatial bonds and the local block law intertwines reflection. For the latter one may extend each finite read into the reference cube for the equivariance identity, then use independent block draws where read cones are disjoint. Alternatively the reflected local tags are obtained by reflecting the offsets and permuting the coordinate orders in the patch. By the Markov kernel displayed above, with \(r=2L d_N/d_m\),
\[
 q_J:=\mathbb E F_J(X)F_J(Y)
       =\langle\mathcal C F_J,(T/\lambda_0)^r\mathcal C F_J\rangle
       \ge0 .
\]
Set \(k=\lceil n/r\rceil\), at least two here. By the eigenbasis, convexity of \(t^k\) for \(t\ge0\), and \(\|\mathcal C F_J\|\le1\),
\[
 \sum_J q_J^k
    \le \sum_J\langle\mathcal C F_J,(T/\lambda_0)^{rk}\mathcal C F_J\rangle
    \le \operatorname{Tr}(T/\lambda_0)^{rk}
    \le Z(n)/\lambda_0^n .                                       \tag{108}
\]
The first inequality adds any missing weight at zero in Jensen's inequality. For the second, the sum of the squared coefficients of the \(\mathcal C F_J\) at any fixed normalized eigenvector is at most one by the adjoint contraction and orthonormality.

For \(0<t\le1/8\), expand the product and use (107) with \(\log(1+z)\ge z-2z^2\) for \(|z|\le1/2\):
\[
 \begin{split}
 \log\sum_J t^{|J|} q_J
   &=\log\mathbb E\prod_i(1+t f_i(X) f_i(Y))\\
   &\ge b'(a t-32t^2).
 \end{split}
\]
By Hölder the left side is at most
\[
             k^{-1}\log\sum_J q_J^k+
                       (1-1/k)b'\log(1+t^{k/(k-1)}).
\]
Take \(t=\omega^{k-1}\) for a fixed \(0<\omega<1/8\) with \(33\omega<a/2\). Then \(t^{k/(k-1)}=\omega t\), so
\[
               \log\sum_J q_J^k\ge k b' a\,\omega^{k-1}/2.
\]
As \(k\le1+p d_m/(2L)\) and \(m\) is now fixed, (108) proves (105). \(\square\)

**PROVED consequences and scope.** For the raw opposite spatial slices let \(Q_0\) be the joint law. Every product law \(v_1\otimes v_2\) on the two arrays satisfies
\[
 d_{\rm TV}(Q_0,v_1\otimes v_2)\ge
          1-\exp(-c V_s e^{-C p}) .                             \tag{109}
\]
Indeed use the densities of the absolutely continuous parts of \(v_i\) against Haar. Their square roots have norm at most one, and their pairing through \(T^{n/2}/\sqrt{Z(n)}\) is the Hellinger integral, at most \(\lambda_0^{n/2}/\sqrt{Z(n)}\). Singular parts add no overlap. The minimum of the measures has mass at most this integral. Use (105) and adjust constants. Also \(A_{\beta_N}(p d_N)\ge c p^3 e^{-Cp}\) on cubes, since the pressure with the given transverse size and time length tending to infinity is at least \(f_{\beta_N,\infty}\).

Neither (105) nor (109) projects out spatially invariant information. In particular a shifted joint law is **not** a product law. The power trace lower bound is compatible with exponential forgetting in the cube question. The uniformity in \(N\) in (109) by itself does not upgrade (38) to a statement with the ultraviolet limit first.


## What survives if the cutoff goes first in the fixed-shift experiment

**PROVED under S.** Return to the geometry and frozen parameters of (38). Fix the time period \(p=P\), let \(M_{\min}=\min_i M_i\), and take the shift by one physical unit. Write \(\delta_{m,N}^{\boldsymbol M}\) for TV under this shift on the blocked windows. There is the following estimate, valid even for simultaneous limits:
\[
 \boxed{\displaystyle
   \liminf_{\substack{M_{\min}\to\infty\\N\to\infty}}
        \delta_{m,N}^{\boldsymbol M}
       \ \ge\ 1-C(p)\exp(-c(p)d_m^{1/3}) .}                       \tag{110}
\]
This holds for all sufficiently late fixed \(m\), with \(p\) fixed. One can take \(C(p)=C e^{C p}\), \(c(p)=c>0\) if the parameters of one fixed reference cube can be used for every \(p\) as in (105), with the same block maps. There is always the choice of the \(p\)-cube itself as reference for the fixed-\(p\) result. Thus, for raw Wilson slabs of **any fixed positive fractional half-width less than \(1/4\)**, the joint limit of the fixed-shift TV is **one**, including the order \(N\) first. In (110) the onset in \(m\) or the bound can depend on \(p\). I do not get a negative answer for a single fixed blocked level at unbounded \(p\) in the cutoff-first interpretation from (110) alone.

The proof uses (105), spatial reflection of a common part of the two laws, and an information bound on cuts in space. There is no claim of independence or uniqueness of spatial Gibbs phases. The distinction between an ordinary product and a shifted law in (109) is important here.

### A bound for an arbitrary common part

**PROVED.** Use \(Q\) for the full joint law of the levels and \(q\) for its observed two-slab marginal, with \(N>m\). Put \(q'=(\sigma_1)_2q\), \(\alpha_0=1-d_{\rm TV}(q,q')\). All densities are positive. Change \(Q\) to a probability \(R\) by the Radon–Nikodym derivative
\[
                   \frac{\min(q,q')}{\alpha_0 q}
\]
evaluated on the observed arrays. Thus \(D(R\|Q)\le\log(1/\alpha_0)\), using \(D\) for relative entropy, and the observed law under \(R\) is dominated by **both** \(q/\alpha_0\) and \(q'/\alpha_0\). Denote the full observed arrays by \(A,B\), and the two raw central spatial slices by \(X,X'\). We claim
\[
 \begin{split}
 c V_s e^{-C p}\ \le\ \log(Z(n)/\lambda_0^n)
       &\le I_R(X;X')+\log(1/\alpha_0)\\
       &\le I_R(A;B)+2\log(1/\alpha_0)
                +C V_s \alpha_0^{-1}e^{-c d_m^{1/3}}.              \tag{111}
 \end{split}
\]
Take constants for the chosen reference. Here \(n=p d_N\). For the first line use (105) and the Hellinger estimate of (109) against the product of the two **\(R\)-marginals**. In fact for probabilities \(P_1,P_2\) and any third probability \(P'\) absolutely continuous relative to both, Jensen gives
\[
             -2\log \int\sqrt{dP_1\,dP_2}
                    \le D(P'\|P_1)+D(P'\|P_2)
\]
by integrating the geometric mean of the two density ratios with respect to \(P'\). Use the joint law of \(X,X'\) under \(R\) for \(P'\), and project \(D(R\|Q)\).

For the second line of (111) we give some details on retaining the conditioning history. This avoids paying a separate \(\log(1/\alpha_0)\) at each of arbitrarily many levels. Starting with the central slices use half-widths \(\sum_{k>h,\,k\le N} 6u_k\) at level \(h>m\), with \(u_k=d_k^{-1/3}\), and the full observed slabs at \(m\). At \(h>m\) record in each window all the reduced site groups with bases there and the original tree variables in cells needed for inversion at both endpoints of the window's links. This contains the desired original links and consumes at most \(O(l_{h-1}/d_h)\) extra physical distance. The tree sets for the two sides are disjoint. Denote the current records by \(A_h,B_h\), with \(A_m=A,B_m=B\). Use \(\mathcal A,\mathcal B\) for the respective **whole lists from \(m\) through \(h-1\)**, and \(Z=(\mathcal A,\mathcal B)\).

The mean absolute log of the following likelihood ratio under \(Q\) is small:
\[
 \mathbb E_Q\left|\log
    \frac{Q(A_h,B_h\mid Z)}
           {Q(A_h\mid\mathcal A)\,Q(B_h\mid\mathcal B)}\right|
             \le C V_s d_h^4 b_h^C e^{-c d_h^{1/3}}.               \tag{112}
\]
Indeed factor both laws sequentially, first the groups of one window, then the other. Under \(Q\) all original tree values in this draw are independent Haar, independent also of the lower levels and reduced groups, and their ratios are one. For the reduced groups the two conditionals being compared both include the previous groups of their own window and the full nearby original \(U_{h-1}\), which is recoverable from the recorded variables. They are both mixtures of conditionals given the full \(U_{h-1}\), their previous groups, and optionally the opposite distant groups. The extra lower-level draws do not affect the conditional given the full \(U_{h-1}\). The radius \(5u_h\) is within the preceding window, by the width choice, and all opposite groups are distant. Consequently both conditionals are within the error of (95) on average of the **same** near kernel, by conditional Jensen. The conditional densities are bounded by \(e^{\pm b_h^C}\) as in (104). For two normalized densities \(f,g\) in those bounds,
\[
           \int f\,|\log(f/g)|\le
                         C(1+b_h^C) \int |f-g|.
\]
For \(f\le g\) use \(f\log(g/f)\le g-f\), and for \(f>g\) split \(f=(f-g)+g\) and use the same inequality on the second term. The number of groups here is \(O(V_s d_h^4)\) because the accumulated widths are bounded. This proves (112).

The increase in \(I_R(\mathcal A;\mathcal B)\) on appending \(A_h,B_h\) is at most
\[
     \mathbb E_R\log
             \frac{R(A_h,B_h\mid Z)}
                  {Q(A_h\mid\mathcal A)\,Q(B_h\mid\mathcal B)} .
\]
Indeed with \(R\) in place of \(Q\) in the denominator it is exactly the increase by the chain rule. The substitution adds two nonnegative conditional relative entropies. Split the ratio through \(Q(A_h,B_h\mid Z)\). The terms with \(R/Q\) telescope, summing to at most \(D(R\|Q)\) by the chain rule on the entire recorded list. The other terms are bounded by the right side of (112) times \(1/\alpha_0\), since \(R\le Q/\alpha_0\). Their sum is at most \(C V_s\alpha_0^{-1}e^{-c d_m^{1/3}}\) after adjusting constants, by the growth of the meshes. The final lists project onto \(X,X'\). This proves (111).


### Information across spatial cuts

**PROVED.** Fix \(p,m\) and consider sequences with \(\alpha_0\ge\eta>0\), \(N,M_{\min}\to\infty\). We will show
\[
                               I_R(A;B)=o(V_s).                    \tag{113}
\]
Constants in this part may depend on \(\eta,m,p\). First take a spatial rectangle of base points of side lengths \(L_1,L_2,L_3\) in whole physical units, all at least a sufficiently large fixed constant. Write \(D_0=L_1L_2L_3\) here. Include the two observed windows in it, and let \(C_0\) be their combined array in the rectangle. For a collection of other such rectangles separated from it by a fixed sufficiently wide physical gap \(g_0\), write \(C_1\) for their combined observations. At fixed lengths take spatial periods sufficiently large that the first rectangle and its \(g_0\)-enlargement embed. Then under the unmodified law
\[
                 I_Q(C_0;C_1)\le C_{m,p}D_0\sum_i L_i^{-1}.      \tag{114}
\]

For proof choose integer \(g_0\) much larger than \(1+R_m\) and the total reverse widths from a fixed late level. The top reads for the two arrays are separated by two concentric spatial shells about the first rectangle, each running through the **whole time circle**. For example use bases at max-distance between \(g_0/3\) and \(g_0/3+4/d_N\) from it, and likewise at \(2g_0/3\). Given either shell of raw links, the raw links to its two sides are independent since no plaquette sees both. The block randomness for the two sets of observations is separate. Thus the observations form a Markov chain through the two raw shells in order, and their information is at most that between the shells, by the chain rule.

Reconstruct these shells as in (104), enlarging each by \(6u_h\) at step \(h\). This only needs that both enlargements stay separated and that each current group has its \(5u_h\)-neighborhood in its own coarser observation. The number of groups at any level \(h\) is \(O_{m,p}(D_0 d_h^4\sum_i L_i^{-1})\), since these regions stay in shells of bounded physical width through a fixed time period. This count follows by covering each shell by the six face strips of bounded thickness, allowing one mesh step in rounding. The sums in the proof of (104) with this count, plus the fixed-level noise bound, prove (114).

Tile space by as many such rectangles as fit with cyclic separating gaps \(g_0\) along each coordinate. For instance start them at multiples of \(L_i+g_0\) and use \(\lfloor M_i/(L_i+g_0)\rfloor\) in direction \(i\). Label the resulting pairs of observed arrays \(C_j=(A^j,B^j)\), \(j=1,\ldots,J\). Temporarily omit the gaps and the leftover portion. For a distribution \(P'\) on these records write \({\rm TC}_{P'}=D(P'_{\{C_j\}}\|\prod_j P'_{C_j})\), its total correlation. By the chain rule and (114),
\[
      {\rm TC}_Q\le C_{m,p}J D_0\sum_i L_i^{-1},\qquad
      {\rm TC}_R\le \log(1/\eta)+\eta^{-1}({\rm TC}_Q+1).
\]
For the second inequality compare first against the product of the \(Q\)-marginals, which adds the sum of marginal relative entropies to \({\rm TC}_R\). Split the log ratio through \(Q\) on the retained records. Its first part costs at most \(\log(1/\eta)\), and the second is bounded by \(1/\eta\) times the mean of the positive part under \(Q\). The negative part has mean at most one by \(-t\log t\le1\) on \([0,1]\) against the product law.

By expanding the log ratios,
\[
        I_R((A^j)_j;(B^j)_j)\le
                         \sum_j I_R(A^j;B^j)+{\rm TC}_R .
\]
In fact equality holds after subtracting the two nonnegative total correlations within the first and the second families on the right. Restoring the omitted variables costs at most a constant times their number in the information bound. To verify this with continuous links, let \(O\) be all omitted variables and \(D\) all retained variables. The increment is at most the mean relative entropy of \(R(O\mid D)\) to product Haar, since using the two appropriate side conditionals in the denominator instead would give the exact increment. Each full observed density \(q,q'\) has log-ratio bounded by \(C_m\) for changing one link, by the last noises. So does their minimum, and therefore this conditional relative entropy is at most \(C_m |O|\). At fixed \(m,p,L_i\), the upper limit of \(|O|/V_s\) is at most \(C_{m,p}g_0\sum_i L_i^{-1}\), by the retained volume fraction. This proves
\[
  \limsup \frac{I_R(A;B)}{V_s}
       \le \limsup \frac{I_R(A^1;B^1)}{D_0}
                    +C_{\eta,m,p,g_0}\sum_i L_i^{-1}.            \tag{115}
\]
We used simultaneous spatial translation invariance of \(R\), inherited from \(q,q'\), and \(J D_0\le V_s\).


### Reflection forces zero information per unit volume for the common part

**PROVED.** Take a subsequence realizing the left upper limit of (115) and on it a common subsequential local limit \(q_\infty,r_\infty\) of the observed laws under \(Q,R\). On every finite spatial block the densities converge uniformly after subselection. For \(q\) this was shown after (1). For the \(R\)-law, each last noise is uniformly log-Lipschitz in the observed link at fixed \(m\), by smoothness of the price and the parameter band. Thus changing one link a distance \(b\) changes either of \(q,q'\) by a ratio between \(e^{-C_m b}\) and \(e^{C_m b}\). This holds for the minimum and its finite marginals as well. Normalization gives positive lower and finite upper bounds on each fixed block. Use Arzelà–Ascoli, a diagonal subsequence and consistency. In particular the finite-block mutual informations converge to those under \(r_\infty\). Domination passes to the limit first on cylinders and then on their sigma-field:
\[
         r_\infty\le \eta^{-1}q_\infty,\qquad
         r_\infty\le \eta^{-1}(\sigma_1)_2 q_\infty .
\]

Let \(\theta\) be spatial reflection at zero in the direction of the fixed shift. It acts on both observed arrays and preserves their index domains, with inversion of the reflected spatial bonds. In \(q_\infty\) it fixes **every function invariant under the simultaneous translation by one physical unit in this axis**, almost surely. Indeed spatial reflection positivity holds for the observables supported beyond a fixed positive buffer by the input cones and the top cut argument of (8). It passes to the limit by the local convergence. An invariant function in \(L^2\) is measurable on that buffered half-space by translating its local approximants far into it. So is its reflection. Applying reflection positivity to their difference gives its negative squared norm nonnegative. This proves the claim.

The density of \(r_\infty\) relative to \(q_\infty\) is bounded and invariant under this simultaneous translation, since both measures are invariant. It follows that \(r_\infty\) is \(\theta\)-invariant. The translated domination gives invariance under \((\sigma_1)_2\theta(\sigma_1)_2^{-1}\) by the same proof conjugated by the shift. Composing the reflections gives **separate** translation invariance of the second slab by two physical units. Together with simultaneous invariance this gives separate translation invariance of the first by two units as well. This step uses the whole common law. It does not require temporal reflection positivity in individual spatial phases.

Fix the two transverse rectangle lengths \(L_2,L_3\) and consider columns of length two in the first direction in the first slab, denoted by \((Y_j)_{j\in\mathbb Z}\). Take \(L_1=2k\), so \(A^1=(Y_1,\ldots,Y_k)\) after a translation. Under \(r_\infty\) the pair of this entire column process and \(B^1\) is invariant under shifting the **column process only**. Let \(\mathcal I_Y\) denote its invariant sigma-field. Then \(A^1\) and \(B^1\) are conditionally independent given \(\mathcal I_Y\). Indeed for any bounded function \(F\) of the process and test \(G\) of \(B^1\), replace \(F\) in the expectation of \(FG\) by its shift average and then by its \(L^2\) limit \(\mathbb E[F\mid\mathcal I_Y]\). Inserting any invariant factor proves the conditional statement. Also \(\mathcal I_Y\) is contained in the negative past \(\sigma(Y_j:j\le0)\) up to completion, by translating local approximants.

Here are entropy details to show
\[
                    I_{r_\infty}(A^1;B^1)=o(k)
                  \qquad(L_2,L_3\ {\rm fixed}).                  \tag{116}
\]
Use entropy relative to product probability Haar, with the sign \(H_k=-\int p_k\log p_k\) for the density of \(k\) columns. It is finite and at least \(-C k\) for a constant depending on the column, by the finite per-link log ratios. The increments \(H_k-H_{k-1}\), with \(H_0=0\), decrease by stationarity and conditioning, since they are the conditional entropies of a column given successively longer pasts. Thus they decrease to a finite number \(h\), and \(H_k/k\to h\). The information between \(k\) columns and any preceding \(l\) columns is
\[
                  H_k+H_l-H_{l+k}\le H_k-kh .
\]
The same bound holds for the whole negative past. One verification is to take finite measurable partitions of the two variables, approximate the past partition in probability by finite-past partitions, and pass to the limit in the finite probability tables. Relative entropy is the supremum over such finite product partitions. To see the latter fact, conditional averages of a density on increasing generating finite partitions converge to it in \(L^1\), by approximation by simple functions from the generating algebra and contraction. Along a pointwise convergent subsequence Jensen and Fatou for \(t\log t\), bounded below, give the supremum. For a possible singular part, approximate a positive-mass null set by the same algebra in the sum of the two measures, giving unbounded finite-partition relative entropy. These arguments apply on the countable compact product spaces here. Data processing through \(\mathcal I_Y\) therefore gives \(I_{r_\infty}(A^1;B^1)\le H_k-kh=o(k)\). This proves (116).

In (115) pass to this local limit, send \(k\to\infty\) first and then \(L_2,L_3\to\infty\). This proves (113).

Finally suppose the upper limit of \(\alpha_0\) is positive. Take a subsequence on which it tends to that positive value, so the argument of (113) applies with some fixed \(\eta>0\). Divide (111) by \(V_s\) and use (113). The limiting value of \(\alpha_0\) is at most \(C e^{C p} e^{-c d_m^{1/3}}\) with reference-dependent constants. If the upper limit is zero the conclusion holds as well. This proves (110). For the raw conclusion, the proof for the blocked windows used only the space available for the summable enlargements in (111). It works with any smaller fixed positive fractional half-width by taking \(m\) sufficiently late. For each such \(m\), these smaller blocked windows are generated separately from the given raw ones by the cone bound. Apply data processing for the fixed shift and then let \(m\) grow at fixed \(p\). This proves the asserted raw limit. \(\square\)


## Exchange of the random inputs gives a long-distance reverse estimate

**PROVED under S for the same matched auxiliary geometries as in (104).** The error in (95) can in fact be made exponentially small in the distance to the missing observations, uniformly over larger rectangular volumes. This has an implication for a **fixed** observation level in the fixed-shift experiment even if the spatial limit is taken after the ultraviolet limit. I give the precise parameter proviso below. The proof uses only one fixed represented cube and the local forward rules on the larger tori. In particular there is no hypothesis of small TV from a local sampler for the **unconditioned** field.

Fix the reference physical side \(P_0\). In this section take arbitrary four rectangular physical lengths \(r_i'\ge P_0\) divisible by four. The larger torus uses the same \(\beta_N\) **and step parameters** as this reference. These parameters may change with \(N\). As in (95), take any fixed set \(\mathcal C\) of previous nonforest site groups \(X_j\) on level \(h\) and any set \(\mathcal H\) of observed \(V'=U_{h-1}\) links. Use \(Z\) to denote all these pins. Distances in this section are physical max-distances, with site groups located at their bases. Suppose for \(i\notin\mathcal C\) all unobserved coarse bases are at least \(s\) away from \(i\). Let \(D\) denote any list of level-\(h\) site groups or level-\((h-1)\) observations at distance at least \(s\). For all sufficiently late \(h\), uniformly in the volumes, the choice of pins and \(N\ge h\),
\[
 \boxed{\displaystyle
   \mathbb E\,d_{\rm TV}\big({\cal L}(X_i\mid Z,D),{\cal L}(X_i\mid Z)\big)
                   \le C\exp(-c d_h^{1/3}s).}                     \tag{117}
\]
Constants may depend on the fixed reference. It suffices to prove this for \(s\ge1\). For \(5u_h\le s<1\), compare both conditional laws to the near kernel by (95) and the triangle inequality. For \(s<5u_h\) enlarge \(C\).

Here is the idea of the proof for \(s\ge1\). On the small reference torus we know how to sample the full finer history to high TV accuracy given the observations. Use that sampler to choose coordinates in which the prior is independent uniforms. In these coordinates the log of the exact density relative to the sampler is local even though it need not be uniformly small. On the large torus we compare two histories with common pins by exchanging their random inputs in small cells. A site at which a local exchange has high cost will be a rare event. The issue is to bound **many** such events in the two conditional copies. Reflection positivity will be used for events of just **one unconditioned copy**, not asserted for the conditional pair.

### A joint estimate for local errors from one copy

**PROVED.** The following consequence of the proof of (92) is useful. In this paragraph put \(n_0=P_0d_N\) and \(\boldsymbol r=d_N\boldsymbol r'\). Tile the larger torus by physical unit cubes, with a common offset on the fine lattice. On distinct cubes let \(0\le H_j\le1\) be functions of fine bonds in those cubes, with the entire reads in the closed cubes. If their individual expectations on the reference cube, placed with those same local coordinates, are \(\le\epsilon\le1\), then
\[
          \mathbb E_{\boldsymbol r}\prod_{j=1}^k H_j
             \le
          \left[e^{A_{\beta_N}(n_0)/P_0^4}\,
                          \epsilon^{1/(16 P_0^4)}\right]^k .      \tag{118}
\]
The roles of \(j\) here are cube labels. The functions need not be identical.

To verify this, first bound the product expectation by the product of the chessboard bounds of the individual functions. Namely each bound is the expectation of that function disseminated by alternating reflections to every unit cube, to the reciprocal power of the number \(M=\prod_i r_i'\) of unit cubes. The maximizing-pattern proof of (16) works for the finite list of labels together with a unit factor, identifying each cube with a model cube by alternating reflections in the coordinates. Normalize the expectation of any pattern by the product of its individual bounds. The denominator is multiplicative under mirroring in the squared inequality. A maximal ratio stays maximal on mirroring either half. Make the pattern constant in each coordinate by doubling a longest run of equal layers as there. Constant patterns have ratio one. For zero bounds use strictly positive approximations and then a limit. Even side counts give the required consistency at periodic seams.

For one disseminated pattern, group the unit cubes along each axis into \(K_i\) consecutive intervals of width \(P_0/2\) physical units, with \(K_i\) the largest power of two fitting, dropping the functions in any remaining strip. Start on a unit face. Since the original pattern reflects at every unit face, including the grouping faces, the compression step of (92) applies. At the end there are retained functions on a box of widths \(P_0/2\) on the reference cube, whose product expectation is at most \(\epsilon\) by retaining just one of them. Reflections and translations of that function give the same reference expectation. As in (92), the pressure cost in the log is at most \(M A_{\beta_N}(n_0)/P_0^4\), and the power of the retained expectation is \(\prod_i(K_i/2)\ge M/(16P_0^4)\). Taking the \(M\)-th root gives (118).

In particular the estimate applies to local functions of a forward history with extra randomness, after first taking their separate expectations over the forward random inputs on disjoint reads. It suffices that all reads including these inputs lie within the corresponding unit cubes. The parameter matching is used in identifying each such single conditional expectation with the reference function.


### Coordinates from the reverse sampler

**PROVED.** For positions of the coarser pins keep all of \(V'\) as an array. Its entries outside \(\mathcal H\) will be free variables with Haar reference. Given full \(V'\) and the groups in \(\mathcal C\), make a normalized trial sampler on the remaining variables from \(h\) up to \(N\), including the forward uniforms for all steps down to \(h-1\). This is a modification of the reverse part of (90). We specify the details that matter for locality.

* At each level \(k\ge h\), use the same partition in every physical unit interval into an even number of consecutive integer intervals of lengths between \(\lfloor\sqrt{d_k}\rfloor\) and \(2\lfloor\sqrt{d_k}\rfloor\). Such a count exists at late levels by the length bounds. Use the parity colors on product boxes, as before, and the buffer \(\lfloor\lfloor\sqrt{d_k}\rfloor/3\rfloor\). These partitions and the order repeat every physical unit.
* For level \(h\) use the forest-gauged groups and forward uniforms, drawing in a box just the variables other than the given groups from \(\mathcal C\). Use their conditional law **on the reference cube** given the nearby \(V'\), nearby groups from \(\mathcal C\), and nearby already filled groups and uniforms from previous colors. Here nearby means in the buffered box. No pins outside it enter the table. At subsequent \(k>h\) use the same rule with the preceding complete link level and no extra prescribed groups at \(k\). Always draw the independent original tree variables separately and undo the forest gauge to supply the next level's input.
* On larger geometries every conditional table is the function just described, placed by local coordinates from the reference torus. For an arbitrary pattern \(\mathcal C\), only its restriction to the buffer is used. Each needed restriction fits on the reference cube. Uniform inputs for a box are attached to its base corner, and the separate tree inputs at their bonds.

On the reference cube this sampler, with \(V',\mathcal C\)-values supplied from their **true** joint law, differs from the true full joint law by at most
\[
                            \delta_h^*=\exp(-10 d_h^{1/3})         \tag{119}
\]
in TV for late \(h\), uniformly in the specified locations. Indeed (74) with the additional common pins and uniforms as in (90) gives error at most \(C(P_0d_k)^4 e^{-c b_k^{-C}\sqrt{d_k}}\) per draw in a box, with true prefixes. At \(h\) include the nearby given groups as previous pins and the distant ones in the target. The conditional comparison allows the uniforms of previous colors among the local pins, since they are part of the site variables in that proof. Separate independent trees do not affect the comparison. At \(k>h\) the preceding full level is sufficient in the true reverse law. Summing the errors as in (90) proves (119), since even after the polynomial counts the exponent dominates any fixed multiple of \(d_k^{1/3}\). This is a statement averaged over all values of the given data. No pointwise approximation at atypical data is asserted.

Use a sampling map **invertible modulo null sets** for each conditional table. One explicit way is to use fixed probability coordinates for Haar, followed by successive conditional cumulative probabilities in the box. For \(SU(2)\) the Haar probability is the uniform sphere law in unit quaternions, by orthogonal invariance and uniqueness. Spherical coordinates with their one-dimensional cumulative probabilities give independent uniform coordinates off the coordinate singularities of measure zero. Each conditional table of the remaining continuous variables, including the forward uniform variables, has density bounded above and below by positive finite constants at each finite cutoff, as in (90). The one-dimensional conditional cumulative functions are continuous strictly increasing bijections of the unit interval. Their inverses are measurable by comparison on rationals. Thus both the map and its inverse use just the same box and conditioning variables, and their reference measure relation is exactly the stated conditional density, by iterated integration. Measurable choices on null sets are immaterial. The separate tree maps have the same property.

Denote by \(z\) the trial inputs together with the unobserved \(V'\)-links. Conditional on the common pins \(Z\), take product reference for \(z\). The exact conditional density in these coordinates is proportional to \(\exp L(z)\), where
\[
          L=\log W-\log v .
\]
Here \(W\) is the unnormalized augmented weight from \(N\) down to \(h-1\) and \(v\) is the trial density of the remaining variables given full \(V'\) and the \(\mathcal C\)-groups. Evaluations are after the trial coordinate map. The forest transformations preserve product Haar with the tree entries retained. The formula follows by the conditional density transformations, since the value of \(V'\) itself is either supplied or integrated with product Haar. In particular it uses **no normalizing constant depending on a free \(V'\)** other than the already normalized local tables in \(v\).

As a sum of individual log factors, \(L\) has physical read radii at most
\[
                            C\sum_{k\ge h}d_k^{-1/2}=o_h(1)       \tag{120}
\]
in inputs and prescribed data. Indeed each level uses a fixed number of colors, the displayed box sizes, and the smaller cell and patch reads, as counted in (90). Recovering any one input from the full history uses only the inverse box map, its nearby conditioning variables and the tree operations. Recovering it from the top field and the forward random inputs has the same radius bound after increasing \(C\), by the forward cones. This includes the reading of which groups are given. In all local comparisons below these readings can be copied to the reference, extending a local pin pattern arbitrarily outside the enlarged neighborhood. For the physical unit translations the centered forests, trial partitions, embeddings and tables all agree. The inverse-coordinate use of the augmented law is legitimate by absolute continuity at each finite cutoff. Also a finite list of exchanges of inputs in two copies still avoids the exceptional null sets, by equivalence of the two-copy law with product reference given the pins.


### Rare costly exchanges

**PROVED.** Divide each physical unit into \(K_0\) equal intervals in each coordinate, with \(K_0\) a fixed sufficiently large integer, for example \(10^3\). Call the resulting small half-open cubes cells in the rest of this argument. Use max-distance on the graph of their indices, with periodicity. Choose \(h\) so late that (120), including the inverse and forward bounds, is smaller than a tenth of a cell side. Group inputs into cells by their attached locations. Every local summand of \(L\) touches cells of diameter at most two. Its full change when the inputs of a cell \(x\) are replaced thus uses only the cells in \(\mathcal N_x\), the ball of radius two about \(x\), and the local prescribed data there, allowing one extra cell for endpoint conventions. For specificity one can take \(\mathcal N_x\) of radius three, with this padding included.

Draw two conditionally independent inputs \(z,z'\) from the **true** density given \(Z\). Call \(x\) interior if the cells up to distance ten from it contain no unobserved \(V'\). Put \(\epsilon_h=\exp(-d_h^{1/3})\). For an interior cell consider every choice of one of the two inputs in each cell of \(\mathcal N_x\). Call \(x\) costly if for some choice, exchanging the choice at \(x\) changes \(L\) by more than \(\epsilon_h\) in absolute value. It is enough to compute the change of summands reading \(x\), even on a large torus. This event stays unchanged if the two inputs are exchanged independently in any cells. We claim that for every set \(E\) of interior cells, **after averaging over \(Z\)**,
\[
              \Pr(\text{all cells of }E\text{ costly})
                               \le e^{-c d_h^{1/3}|E|} .           \tag{121}
\]

To prove this, define two one-copy local quantities, both in \([0,1]\).

* \(m_x\) is the probability of the costly-cell test with two independent **product reference** arrays on \(\mathcal N_x\), using the given nearby common data.
* \(g_x\) is the TV of the exact conditional law of the inputs on \(\mathcal N_x\), given the exterior inputs and the common data, from product reference there. It is computed just by normalizing the exponential of the summands of \(L\) reading \(\mathcal N_x\).

By (120), \(m_x\) and \(g_x\) use only the local inputs and pins up to distance at most ten from \(x\), and all their reads in the top and forward generation can, for late \(h\), be taken within twelve cells. In particular they agree with the reference rules with full \(V'\) supplied, even when some more distant \(V'\)-entries are unobserved. Indeed those entries do not vary in the conditional for \(g_x\) and do not enter any affected factor. Both can be evaluated on a **single** true history after recovering inputs by the local inverse. For \(m_x\) only the prescribed data are needed.

On the reference cube,
\[
                      \mathbb E m_x\le C\delta_h^*/\epsilon_h,
                \qquad \mathbb E g_x\le 2\delta_h^* .             \tag{122}
\]
For \(m_x\), use the trial with full \(V'\) and the \(\mathcal C\)-groups from their true joint law. By (119), the log of the likelihood ratio to this trial differs from zero in absolute value by more than \(\epsilon_h/2\) with probability at most \(C\delta_h^*/\epsilon_h\) under the trial, as in (88). That log is \(L\) minus a constant depending on the supplied data. A fixed mixed choice of the independent inputs has the same product distribution, as does the choice after switching at \(x\). Extend each by any common independent product inputs outside \(\mathcal N_x\). The two constants cancel. The number of mixed choices being tested is an absolute constant, giving the first bound. For \(g_x\), the joint law of the supplied data and all inputs is within \(\delta_h^*\) of the law with the same supplied data and independent uniform inputs by (119) and inversion. Replacing just the inputs in \(\mathcal N_x\) by independent ones therefore changes that joint law by at most twice this error by the triangle inequality and contraction. This TV is the mean conditional TV in the second bound.

From \(E\) retain a subset \(E'\) of size at least \(|E|/K_0^4\) whose cell positions inside physical units are identical. The retained neighborhoods have disjoint reads. For either choice \(b_x=m_x\) or \(g_x\), and every subset \(E''\subseteq E'\), the one-copy law on the large torus satisfies
\[
                      \mathbb E\prod_{x\in E''} b_x
                              \le e^{-c d_h^{1/3}|E''|}.          \tag{123}
\]
Indeed choose unit cubes containing the read neighborhoods with room to spare, using an offset rounded to a fine step. Apply (118) to the functions averaged over the disjoint forward random inputs given the top. A placement for measuring each separate reference expectation can be translated by whole physical units to preserve its alignments, since all the chosen cell positions agree. The reference expectation uses its own prescribed local pin pattern, and (122) holds for every such pattern. The constant \(A_{\beta_N}(n_0)\) is bounded independently of \(N\) by (91), and \(P_0\) is fixed. This proves (123).

Condition now on \(Z\) and all the inputs outside the union of the \(\mathcal N_x\) for \(x\in E'\) in **both** copies. The conditional law inside factors over these neighborhoods and between copies, by the range of the log factors. At \(x\) the conditional chance of the costly event is at most \(m_x+g_x(z)+g_x(z')\), by the triangle inequality for products. Expand the product of these bounds. In each term keep just a most numerous type among the three, dropping the other factors since they are bounded by one. Each copy has the true one-copy marginal after averaging over the common pins. Apply (123) to the retained factors and sum at most \(3^{|E'|}\) terms. The exponential in \(d_h^{1/3}\) absorbs this count at late levels and proves (121).


### The binary exchange variables

**PROVED.** Randomly exchange the two input arrays in each cell with independent fair signs. Given the resulting relabeled arrays and \(Z\), the signs that restore the two original copies have mass proportional to
\[
                 \exp\big(L(z^\sigma)+L(z^{-\sigma})\big),
\]
where \(z^\sigma\) takes the first relabeled cell input for sign \(+1\) and the second for sign \(-1\). This is Bayes' formula, since each exchange preserves the two product reference measures together. Use the finite expansion
\[
          L(z^\sigma)+L(z^{-\sigma})
                         =c_\varnothing+
                          \sum_B c_B\prod_{x\in B}\sigma_x .       \tag{124}
\]
Every nonempty \(B\) here has even cardinality, by the global flip, and diameter at most two by (120). Indeed the products of signs form an orthonormal basis for the uniform sign measure by independent summation, and a summand depending only on a set of signs has coefficients only on subsets of that set. Each cell belongs to at most an absolute constant \(D\) of the possible \(B\)'s. If \(B\) contains an interior cell \(x\) that is not costly, \(|c_B|\le\epsilon_h\). To see this average the discrete difference in (124) under flipping \(x\) against the sign product and divide by two. Each of the two changes of \(L\) is bounded by \(\epsilon_h\).

For each term put a random active edge on its whole set \(B\), using
\[
  e^{c_B\prod_{x\in B}\sigma_x}
     =e^{-|c_B|}\left(1+(e^{2|c_B|}-1)
              \mathbf1_{\{\prod_{x\in B}\sigma_x=\operatorname{sign} c_B\}}\right),
\]
omitting coefficients zero. Expand the product of these positive terms. Given signs the edges are independently active with probability at most \(1-e^{-2|c_B|}\). Given the edges the signs are uniform on the assignments satisfying the active constraints. In particular they are invariant under a simultaneous flip on each connected component, since every active edge has even size.

The source \(X_i\) reads only a fixed number of cells within two cells of its base. The target list likewise reads only cells within two of its bases, and any unobserved coarse links are themselves inputs. Stop a path also on reaching any noninterior cell. If no active component from the source cells reaches target cells or noninterior cells, flip every component meeting the source. This exchanges the two recovered source values and keeps the first target list unchanged. This operation preserves the sign law conditional on the relabeled data and the edge configuration. Thus the conditional TV comparison between a source and target from the first copy and the source from the second with the first target is bounded, after averaging, by the probability of such a connection. Before introducing the exchanges these copies were independent given \(Z\), so the comparison is exactly the left side of (117).

A connection for \(s\ge1\) requires a simple path of cells with jumps of length at most two in cell units and at least \(c_1 K_0 s\) steps before or up to the first hit, for an absolute \(c_1>0\), by the triangle inequality, the ten-cell margin and the choice of \(K_0\). Use an initial segment of fixed integer length \(k\) comparable to \(K_0 s\). Its \(k\) departure cells are interior. For any specified such path, if at least half the departures are costly the probability is at most \(2^k e^{-c d_h^{1/3} k/2}\), by (121). This estimate is unchanged by the random relabeling. Otherwise at least half the departures need an active incident edge of small coefficient. Because edge sizes are bounded by a fixed constant \(D'\), this requires at least \(k/(2D')\) distinct such edges. With the relabeled arrays and signs fixed, use independence of activation and probability at most \(2\epsilon_h\) for each, summing at most \((1+D)^k\) incidence choices. This also costs at most \(e^{-c' d_h^{1/3} k}\) for late \(h\). There are at most \(C(5^4)^k\) cell paths, including source choices. Absorb this factor too. This proves (117). \(\square\)

### Fixed level and unbounded time periods

**PROVED, with the following exact choice of parameters.** Suppose the rectangular fixed-shift experiment for all \(p\ge P_0\) uses one reference history's top and step parameters at each \(N\), as in (117). This includes the case that all those parameters are prescribed independently of the period and the reference satisfies the represented assumptions with S. The local kernels and Wilson law are those of the problem. Only the reference cube needs the quantitative representation. Then for every sufficiently late **fixed** level \(m\), there are positive \(c_m,C_m\) such that
\[
 \boxed{\displaystyle
     \liminf_{\substack{M_{\min}\to\infty\\N\to\infty}}
       d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},
                            (\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
                     \ge 1-C_m e^{-c_m p}
              \qquad(p\ge P_0).}                                 \tag{125}
\]
In particular this gives a negative answer for the fixed-shift, infinite-space variant with this matching even if \(N\) goes first.

To prove this, in (111) use widths \(w_h=p d_h^{-1/6}\) for \(h>m\). For sufficiently late \(m\) their sum is at most \(p/16\) uniformly in \(p\). In (112) use (117) with \(s=w_h/2\). The near conditioning contains all the original coarse observations in this radius, and an extra opposite list or a completion of the omitted coarse observations is distant. More precisely, as the common pins for (117) take all the coarse links in this radius and the previous groups of the same window. Use all remaining coarse links as the target, also including the distant opposite groups when needed. The two kernels being compared in (112) are mixtures of these enlarged conditionals as before, since the lower-level history is irrelevant given the whole coarse field. Thus their mean TV difference is at most \(C e^{-c p d_h^{1/6}}\). The site count is now at most \(C V_s p d_h^4\). Summing as in (111) gives the last error there bounded by
\[
                          C V_s\alpha_0^{-1}
                                      e^{-c p d_m^{1/6}}
\]
after absorbing polynomial factors. Equation (113) was for fixed \(p,m\) and still applies. Comparing to (105) yields the limiting upper bound \(C e^{C p-c p d_m^{1/6}}\) on the common mass. Take \(m\) so large that \(c d_m^{1/6}>C\), proving (125).

**CHECKED by the author, distinction of quantifiers.** RG/History.lean 192–231 does not impose period independence of every actual step parameter. If only the top value \(b_N\) is fixed across periods, (125) applies to the extension using the **fixed reference step parameters**, and one should not infer that varying those parameters arbitrarily with \(p\) is covered by this matching argument. The literal spatial-first conclusion (38) uses each target cube's **own** parameters and needs no such matching. For cutoff first with different available parameters at each \(p\), (110) likewise uses each cube as its own reference, with its stated \(p\)-dependence. None of these estimates for \(M_{\min}\to\infty\) concerns an equal-period cube.


## Removing the step-parameter proviso for a common top coupling

**PROVED for the selected histories with S and a common top parameter.** There is additional structure in the public definitions that matters here. It allows the step parameters on the rectangles to be frozen from **each time period's own cube**, including in the cutoff-first conclusion (125), if the **top** parameter is the same across those periods. This is the case for the literal top \(b_N\). It uses the affine Hessian condition of the Lean source. I do not assume that the self-consistent step parameters are exactly equal.

**CITED.** In RG/Activities.lean 28–48, 69–86, 110–119 the regular addresses contain their anchor, the unmasked representatives are gauge invariant, and on nonwrapping supports their flat log-coordinate Hessians vanish on pairs of affine directions in the chart about the anchor. Here “log-coordinate Hessian” is the derivative in the link exponential coordinates, not the logarithm of a signed function. See the definitions of IsAffineDirection, logHessian, RegularFamily.vanish there, Nonwrapping in Lattice/Support.lean 76–80, and Regular, supBounds in RG/Masks.lean 115–167. The order budget is at least six. The loop has zero constant jet, and the row plus direct metric is identity at zero by RG/PathActions.lean 145–172. These conditions are stronger than just curvature smallness. The following argument gives the quantitative use of those conditions.

Let \(P_0\) be a fixed scheduled reference period and \(P\ge P_0\) another scheduled period. At a given cutoff \(N\) write \(\beta_h^0,\beta_h^P\) for the two actual level parameters, and \(\delta_h^\beta=|\beta_h^P-\beta_h^0|\). Assume \(\beta_N^P=\beta_N^0\). Then for all sufficiently late \(h\le N\), uniformly in \(P,N\),
\[
                 \boxed{\displaystyle
                         \delta_h^\beta\le e^{-b_h^4}.}            \tag{126}
\]
The power four is just a choice. This is a stability assertion for parameters in the **given** representations. Its proof will use (91)–(92) only at \(P_0\), with no assumption of (126) at any coarser level.

### Reading the coupling from a local Hessian

**PROVED.** In this proof put \(b=b_h\) and use level-\(h\) lattice units for local action estimates. Fix distinct axes \(i,j\) and a unit color \(a\). For a twice differentiable log density at a field with an identity neighborhood, write \(H_{xy}\) for the Hessian of its **negative** in the coordinates of left multiplication by \(\exp(q_x a)\) on links based at \(x\) in direction \(i\). For a matrix on these sites use the local functional
\[
              {\cal J}_r(H)=-\tfrac12\sum_{|y|_\infty\le r}
                                       y_j^2 H_{0y}.               \tag{127}
\]
The displacements in this sum use the unwrapped chart. We will take \(r\) a sufficiently large **fixed power** of \(b\), rounded to an integer. All polynomial radii used below fit for late \(h\).

First apply (127) to the Hessian of \(F\) at the identity field. For either period,
\[
                |{\cal J}_r(F'')-\beta_h|\le e^{-b^7}              \tag{128}
\]
for a sufficiently large choice of that power. Here and below \(\beta_h\) without superscript means the parameter in the field being considered. We give the calculation.

Truncate to short interactions of diameter less than \(r/2\), using a sufficiently small fixed multiple of \(r\) as cutoff on **total path length** in the expanded row squares and in the monomials, and on \((1+B)\nu\) for regular terms. Make the cuts translation invariant. The keep radii are \(H^{o(1)}\) in the notation of the appendix. Every dropped contribution to (127) together is bounded by a polynomial in \(b,r\) times \(\exp(-r/b^C)\), with \(C\) fixed before choosing the power for \(r\). Here is a derivative justification also useful below. At flat fields the masks and selectors are locally constant. Differentiating a matrix product up to three times in one or two fixed link coordinates costs at most a fixed polynomial in its length, by the product rule, unitarity and smoothness of the fixed representation. The path coefficients have the exponential width of (18). For a retained or dropped regular function the derivatives through order three along those links are bounded by \(C\tau^{-3}a_\lambda\) at healthy fields, using the same-color one-parameter subgroup and the directional budgets. Terms reading a fixed link are summed as in (18), including the support diameter and the anchor count. These bounds prove the stated tail bound and justify termwise derivatives through order three where the relevant masks are fixed. Signs and base shifts of the finitely many channels only change the diameter cut by constants. We may take \(r\) large enough that the tail, even times any additional fixed power of \(b,r\) used here, is at most \(e^{-2b^7}\).

For a single short local summand let \(H^\lambda\) be its Hessian in the indicated color and direction, indexing its links in the anchor chart. Its rows sum to zero. Indeed at fields made of this one color, adding a common constant to every such link on the read region is a gauge change there, using a gauge linear in the \(i\)-coordinate in this one-parameter group. All other links in the local test are identity. The chart embeds, so extend the gauge arbitrarily to the rest of the torus. Gauge invariance and locality, then differentiation, give the row sums. This applies also to individual row inner products by adjoint invariance, the clipped plaquettes, invariant atoms and the regular terms. For \(z_x\) the local \(j\)-coordinate of \(x\),
\[
        -\tfrac12\sum_{x,y} H^\lambda_{xy}(z_x-z_y)^2
                        =\sum_{x,y}H^\lambda_{xy} z_x z_y .
\]
Average the row in (127) over base points, by translation invariance of the truncated sum. For regular terms the moves in RG/Activities.lean 86–109 preserve the cut. Every contributing pair in a short summand has chart difference equal to the small torus displacement. Thus the answer is the sum of the right-hand sides for the local summands divided by volume. Each is exactly the Hessian on the local affine test.

The regular contributions vanish by the cited condition, since their supports are nonwrapping for late \(h\) and constants in the affine chart are allowed. On the affine test the curl is a constant unit color on one oriented face type, possibly with a minus sign. Its transforms by signed coordinates are again of this form. Consequently the direct and row parts per volume give \(\beta_h\) up to the exponential truncation error, by \(K(0)=I\). More explicitly the row contribution uses the products of the sums of coefficients for that face type, since transport at identity is trivial and the first derivative of the curvature is the identity on the linearized plaquette. Extending these sums back to the whole cover costs the same exponential path tail. The two-slot terms give zero up to this tail by the zero-order loop jet, since their differentiated slots are constant for each face type on the affine test. The higher degrees give zero. This proves (128). No assertion about a globally periodic affine field was used.


### Measuring the same Hessian with random exterior data

**PROVED.** Define \(A\) to be the links of a box of max-radius \(4r\), including all links with both endpoints in the box except the links lying on its boundary. We will alter just these links while retaining arbitrary sampled data outside. Increase the power in \(r\) if needed. For the true law on either cube with \(h<N\), with probability \(1-o_h(1)\) in the original draw, the following experiment is possible. Using just the boundary values, choose an assignment \(u_*\) on \(A\) equal to identity on the radius \(2r\) box. If \(k_A\) is the density of \(U_{h,A}\) given **all** other level-\(h\) links of the draw, then
\[
        |{\cal J}_r((-\log k_A)''(u_*))-\beta_h|\le e^{-b^6}.
                                                                    \tag{129}
\]
The assignment can be the same on two such draws with identical boundary.

Here are the details. The threshold \(t^{-2}\) and grid repair are from step 2 of (17). Use (30) on the entire \(A\). Its proof gives the stronger error \(e^{-10 b^7}\) in the log on an event of probability tending to one: take the auxiliary buffer there a sufficiently large fixed power of \(b\) so that both \(\lambda\) times the buffer and the buffer divided by \(L_0\) dominate \(b^7\) with arbitrarily large fixed factors. The no-mark requirement on a polynomial region still costs \(o_h(1)\), by the threshold-mark bound. The result holds for all changes in \(A\) preserving those marks, with the same exceptional event. Require also no boundary plaquette chord above \(t_1^{-2}\) for \(t_1\) a sufficiently large fixed multiple of \(t\), rounded up, and no original marks in or touching the box. These have cost \(o_h(1)\) by (13) since \(t_1^{-2}\) is still at least a fixed positive multiple of \(\tau\).

Subdivide the box with grid sides in \([t_1,2t_1]\). Keep the boundary links fixed. Choose identity on the grid one-dimensional edges off the boundary, and fill all cells not lying on the boundary in increasing dimension by the construction in step 2 of (17). Keep prescribed lower-dimensional faces and choose identity fills for identity boundaries. The boundary plaquettes are already bounded by \(t_1^{-2}\). Hence the fill has chords at most \(C_*/t_1^2\le t^{-2}/2\) inside by the choice of multiplier. Cells sufficiently far from the boundary are identity throughout, by the dimension-by-dimension rule. This defines \(u_*\), with the required central identity region. No exterior plaquette changes, since an edge in \(A\) has an interior endpoint and all its incident plaquettes lie in the box. The assignment and small changes of one or two central links up to a fixed small multiple of \(t^{-2}\) in Lie coordinates preserve the mark set.

On these changes all selectors and masks in \(F\) are constant, even for long paths. Indeed every changing plaquette is well below \(\tau\), and the remaining tested plaquettes are fixed. Terms killed by masks stay zero. Thus (128) applies to \(F''\) at \(u_*\) with the same short terms and at most the extra exponential tail just estimated. To avoid any differentiability claim for a forced label, use values of the log density instead. The log density \(\log k_A\) is smooth in the central variables with third derivatives bounded by \(C b^C\), by the last-noise mixture. Derivatives through order three of each translated noise in these variables are bounded by a polynomial in \(b\) times its value, by the fixed smooth price and band. This property passes under integration, then the quotient formulas give the log bounds. The same polynomial derivative estimate for \(F\) follows from the path and regular bounds in (128). The difference of \(-\log k_A\) and \(F\), up to a constant, is bounded in oscillation by \(2e^{-10b^7}\) on these changes by the strengthened (30). Use a second difference with step \(e^{-b^7}\) in one link direction or a sum of two such directions. The Hessian error is bounded by \(C e^{-8b^7}+C b^C e^{-b^7}\) by Taylor's formula, and polarization gives the mixed entries. The coefficients and number of entries in (127) grow polynomially. This proves (129).


### Comparing the two measurements

**PROVED.** Work down from \(N\). Suppose (126) is known for \(k>h\). Put
\[
                  E_h=C_1\sum_{k=h+1}^N d_{k-1}^4\delta_k^\beta ,
                                                                    \tag{130}
\]
where \(C_1\) is a sufficiently large fixed constant. Then \(E_h\le1\) for late \(h\). Compare the two choices of parameters on the **same** geometry for a moment. In a bounded physical region the forward history from \(N\) to \(h\) under the two choices has density ratios between \(e^{-E_h}\) and \(e^{E_h}\), for any of the small regions below. Indeed the top law is unchanged and the tag probabilities and predictors at a given input do not use the parameters \(\beta_k\). The noise log and its log normalization each change by at most \(2c_p\delta_k^\beta\) per output. The forward cones of the reads lie in a fixed bounded physical enlargement and use at most \(C d_{k-1}^4\) outputs at step \(k\). Integrate just those ancestors and the needed uniforms, or enlarge the set to include every input of those factors, and use normalization on all unused draws. This proves the ratio claim. The analogous comparison for an **interior conditional** given its annular boundary uses the factors reading the interior and an extra normalization, so costs at most \(2E_h\) in log. These facts concern the augmented local version with uniforms. They do not compare entire global laws at a cost independent of the volume.

As in (96), set \(u_h=d_h^{-1/3}\) in physical units. Let \(Z_0\) contain all level-\(h\) links other than \(A\) at bases up to \(2u_h\) from zero. Let \(Y_0\) be all level links and forward uniforms in the annulus from \((3/2)u_h\) to \((5/2)u_h\), in the augmented law down to level \(h\) (no lower levels). Write
\[
     k^j_z={\cal L}_j(U_{h,A}\mid Z_0=z),\qquad
     k^j_{z,y}={\cal L}_j(U_{h,A}\mid Z_0=z,Y_0=y),
               \qquad j=0,P ,
\]
also denoting densities by the same symbols. The superscript is now the geometry with **its own** parameter choice. Superscript \(0\) on the second of these kernels may also be used on the larger geometry with the reference parameters: the kernel uses only the common local interior factors by the annulus separation in (95). Overlap of \(Y_0,Z_0\) just means repeating the given links.

For each \(j\), the mean TV distance of \(k^j_{Z_0}\) from \(k_A^j\), the conditional given **all** other level-\(h\) links, is bounded by \(C e^{-c d_h^{1/3}}\). This follows from the anchored form of (17) with \(A\) of polynomial size in \(b\) and gap \(\ge u_hd_h\) for late \(h\). The prefactor and inverse rate in that proof can be taken polynomial in \(b\): in (25)–(27) use the polynomial \(L_0\) and \(\lambda^{-1}\), and in (18) the given polynomial bounds. For distances smaller than the fixed multiples of \(t\) used there, increase the inverse rate to absorb them. This removes dependence on the possibly large \(P\).

On the reference cube,
\[
           \mathbb E_0\, d_{\rm TV}(k^0_{Z_0,Y_0},k^0_{Z_0})
                                     \le C e^{-c d_h^{1/3}} .      \tag{131}
\]
Indeed first add all far level-\(h\) links, using the preceding estimate. Then generate the higher annulus from the distant level-\(h\) links alone with the successive reverse replacements of (96). The radii there start at \(u_h\), so the retained predecessors at level \(h\) read no \(A\). With these replacements, adding the higher annulus is a separate kernel of the given outside links. The same summable TV error proves (131).

The TV integrand of (131) is a bounded local function, within the small read cube of (92) after the forward inputs are averaged. Transfer (131) to the larger cube with reference parameters by (91)–(92), and then to the actual parameters there by (130), at cost at most a factor \(e^{E_h}\) in expectation. This gives
\[
             \mathbb E_P d_{\rm TV}(k^0_{Z_0,Y_0},k^0_{Z_0})
                                      \le C e^{-c' d_h^{1/3}}.    \tag{132}
\]
In the same way an event or a function in \([0,1]\) of \(Z_0\) with mean \(\epsilon\) on the reference cube has mean at most \(C\epsilon^{1/16}\) on the actual larger cube. All these comparisons are on **local data**. Conditional kernels evaluated as functions of the given local data are allowed even if their defining tables used integrations over an entire cube.

Introduce the intermediate density
\[
              \widetilde k_z=\int k^0_{z,y}\,d\Pr_P(Y_0=y\mid Z_0=z)
\]
where the notation denotes integration against the conditional measure. Thus the boundary averaging is under the **larger** law. From (132) the mean TV of \(\widetilde k_{Z_0}\) from \(k^0_{Z_0}\) under \(P\) is at most the same error. On the other hand \(k^P_z\) and \(\widetilde k_z\) have the following **derivative** comparison, through order two of the log in any two central links:
\[
           \left|\partial^\ell\log k^P_z
                     -\partial^\ell\log\widetilde k_z\right|
                       \le C b^C E_h\qquad(1\le|\ell|\le2).      \tag{133}
\]
The bound is uniform over \(A\)-assignments for almost every \(z\). To check it, use the same interior integration variables with \(z,y\) fixed. For these interior weights the absolute difference divided by the reference weight is at most \(C E_h\) by (130) and \(E_h\le1\). The only dependence on the links in \(A\) is in the corresponding output noises of step \(h+1\). The ratio of each differentiated integrand to the undifferentiated integrand is a polynomial in \(\beta_{h+1}\) with bounded coefficients from price derivatives. Its change is at most \(C b^C \delta_{h+1}^\beta\). Thus for each derivative of order at most two, the difference of the two differentiated weights is bounded by \(C b^C E_h\) times the undifferentiated reference weight. The normalizers differ by the same multiplicative control and do not depend on the \(A\)-argument of the resulting densities. Integrate first in the interior, then against the common conditional measure on \(y\). The densities are comparable and the derivative differences are then bounded by \(C b^C E_h\) times \(\widetilde k_z\). The first two log derivative formulas give (133). This linear dependence on \(E_h\) matters in backward induction.


We make explicit how to use the TV errors with derivatives, since an unrestricted passage from small TV to accurate Hessians would be false. Draw \(z\) with the larger cube's law, then extend to a full level-\(h\) configuration in each geometry by its own conditional law given that same \(z\). Both extensions can be chosen so that (129) holds and
\[
      d_{\rm TV}(k_A^P,k_z^P)+
      d_{\rm TV}(k_A^0,k_z^0)+
      d_{\rm TV}(k_z^0,\widetilde k_z)
                                            \le e^{-d_h^{1/4}}    \tag{134}
\]
for sufficiently late \(h\). Indeed the bad probabilities for the reference extension are bounded by transferring their conditional probabilities as functions of \(z\) using the comparison following (132). Use the same procedure for the conditional mean of the middle TV error. For the actual extension use the estimates under \(P\) directly. The probability of failure of (129) tends to zero for each, and Markov's inequality on the three TV errors, with the preceding bounds, shows that (134) also holds with probability tending to one. Their common \(z\) includes the boundary needed to choose \(u_*\).

All the densities in (134) are mixtures of last noises on \(A\), with parameters in the common band. Indeed all other conditioned variables at level \(h\) are off \(A\), and conditioned variables at finer levels simply restrict the predictors and their weights. Thus their log derivatives through order three in one or two links are at most \(C b^C\), and each density is at least \(\exp(-C b |A|)\). A TV error at most \(e^{-d_h^{1/4}}\) between such densities makes the **uniform log difference** at most \(e^{-b^9}\) at late \(h\). If there were a larger difference at any assignment, the single-link log Lipschitz bounds would keep at least half that difference on the product of chord balls there of radius \(e^{-2b^9}\), using \(|A|\) polynomial in \(b\). The Haar volume bound of (15) gives this product mass at least \(\exp(-C b^9 |A|)\), and the density lower bound would contradict the TV error since \(d_h\) grows exponentially in \(b\). Second differences with step \(e^{-b^8}\), Taylor's formula and polarization then give a Hessian difference at most \(e^{-b^7}\) in each indicated entry. This applies to the three comparisons of (134), while (133) is used separately without taking a root of its error.

Apply (127) at the **same** \(u_*\), using (129), (133) and (134). The result, after polynomial factors, is
\[
                    \delta_h^\beta\le e^{-b_h^5}
                                     + C b_h^C E_h .              \tag{135}
\]
By the induction hypothesis the second term here is \(o(e^{-b_h^4})\). In fact \(d_{k-1}^4\le e^{C b_k}\), and \(b_{k+1}-b_k\ge g_G\log 3>0\). In the sum of \(\exp(C b_k-b_k^4)\) the first possible term has a gain of order \(\exp(-c b_h^3)\) relative to \(e^{-b_h^4}\), and subsequent terms are bounded by a geometric tail by the same spacing. This also justifies \(E_h\le1\). Starting with \(\delta_N^\beta=0\), all choices of lateness have been uniform. This proves (126). \(\square\)


### Applying the comparison to the fixed-shift experiment

**PROVED.** Take the actual step parameters of the \(p\)-cube for its spatially enlarged rectangles, with common top parameter across periods. Keep the fixed reference \(P_0\). Under the represented assumptions with S, for all sufficiently late **fixed** \(m\),
\[
 \boxed{\displaystyle
   \liminf_{\substack{M_{\min}\to\infty\\N\to\infty}}
       d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},(\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
          \ \ge\ 1-C_m e^{-c_m p}
                  \qquad\text{for all scheduled }p\ge P_0 .}     \tag{136}
\]
In particular the cutoff-first fixed-shift variant fails for this choice of rectangular extension under the literal top specification. This does **not** use equality of the actual lower-level parameters across periods.

To check the extension of (117), put the \(p\)-cube's step parameters on the **reference geometry** temporarily, keeping the same independent-input sampler tables used there in (119). The new augmented law from \(N\) through \(h-1\) on this fixed torus differs from the reference by a factor between \(e^{-\xi_h}\) and \(e^{\xi_h}\) where \(\xi_h\le e^{-b_h^4/2}\) at late \(h\). This follows from (126) and the step count in (130), this time including step \(h\), over the fixed volume \(P_0^4\). The whole top contribution is equal. Thus (119) for the new law, supplying the new true pin marginal to the old sampler, holds with error at most \(\delta_h^*+2(e^{\xi_h}-1)\) by contraction and the triangle inequality. In \(L\) in (120) and all exchange comparisons use the **new** log weight \(W\) and unchanged trial density \(v\). All read bounds remain valid. Take the exchange threshold \(\epsilon_h=\exp(-b_h^3)\). Equation (122) with the new trial error gives both means at most \(e^{-c b_h^4}\) at late levels. Equation (118) still uses the same Wilson top and copies the new forward rule, so (121) and the path estimate go through with \(b_h^3\) in place of \(d_h^{1/3}\).

For completeness, for the short separations in (117) the local near kernel of (95) still works to mean error at most \(C e^{-c b_h^3}\). In (96) at the fixed reference, the joint density ratio comparing new and old histories is between \(e^{\pm\xi_h}\), so the two conditional laws given the same pins and annulus differ by a factor between \(e^{\pm 2\xi_h}\), for almost every choice. The old TV integrand in (96) has mean under the new reference at most \(e^{\xi_h}\) times its old mean. Thus the new interior conditional is close in mean to the old near kernel. Transfer that local error to the new rectangular geometry by (92) as in (95). Use the actual new parameters on both sides of this transfer, the same top parameter, and the old near kernel just as a fixed comparison table. This proves the stated short-range estimate. Consequently for all \(s\), adjusting the constant at \(s<5u_h\), the bound (117) now holds with \(C\exp(-c b_h^3 s)\).

Use widths \(w_h=p b_h^{-3/2}\) in (111)–(112). Their sum from \(m+1\) up is less than \(p/16\) for late \(m\) since \(b_h\) grows at least linearly. The site count costs at most \(C p V_s d_h^4\), and the exponential from the preceding paragraph is \(e^{-c p b_h^{3/2}}\) at half this width. It absorbs the polynomial factors and \(d_h^4\le e^{C b_h}\). By the minimum spacing of \(b_h\), the sum is bounded by \(C V_s e^{-c' p b_m^{3/2}}\). The entropy-per-volume conclusion (113) still holds. In (114) the raw shell information bound can be obtained by the original reference maps of (95)–(104), since the top parameter agrees and both observed experiments only use their own finite cones for the data processing through those shells. Alternatively the new short-range version of (95) is summable with the site counts as well. Spatial reflection positivity of the actual observations used in (115)–(116) follows from the same local patch symmetries, or by using the original \(p\)-cube read neighborhoods for that argument.

Finally (105) concerns just the top and is unchanged. Comparing the two exponents as after (125) proves (136). In (110), (125) and (136) the observation count in space is allowed to grow without restriction **at fixed time period**. The proof of (113), especially the order of limits in (115)–(116), does not give an error small enough on cubes to compare with \(e^{-C p}\) in (105). \(\square\)


## A finite-volume bound for the fixed shift

**PROVED under S with common top parameter as in (136).** In fact the limiting TV in (136) is **one**. Here is a quantitative statement that only requires growth of the spatial period in the direction of the shift. Write \(p\) for the physical time period, \(M=M_1\) for the first spatial period, \(V_\perp=M_2 M_3\), \(V_s=M V_\perp\). As in (136), take all lengths at least \(P_0\), multiples of four, with \(p\) in the schedule, and use the \(p\)-cube parameters at each cutoff. Under the fixed-reference convention of (125) one can use any \(p\) of these sizes. For every sufficiently late fixed \(m\), uniformly in \(N>m\) and the lengths,
\[
 \boxed{\displaystyle
  1-d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},(\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
              \ \le\ C_m e^{C p}\, M^{-1/8}.}                    \tag{137}
\]
In particular this disproves exponential forgetting in the **fixed unit shift with space sent to infinity** variant, with the literal top choice, in either order or jointly in the spatial and ultraviolet limits. It even suffices to take \(M\ge \exp(C' p)\) with sufficiently large \(C'\) for the discrepancy to tend to one as \(p\to\infty\). This last sufficient size is far larger than the side of the original cube.

Two quantitative arguments are needed. First, spatial reflection makes a common part approximately invariant under separate shifts on short intervals. Second, many distant sites in a reverse draw can be treated in one conditional experiment. This avoids multiplying an extensive reconstruction error by the reciprocal of the possibly tiny common mass.

### A quantitative bound on the information in a common part

**PROVED.** Use \(Q,q,q',R,\alpha_0,A,B\) as for (111), abbreviating \(\alpha_0=\alpha\). All spatial translations in this section are measured in physical units. We prove
\[
                         I_R(A;B)\le
                  C_m p V_s\,\alpha^{-1} M^{-1/8}.                 \tag{138}
\]
We can assume \(M\) exceeds any fixed constant needed in the argument. For bounded \(M\) the one-link log-ratio bound for the minimum of densities, used in (115), gives the result with a larger constant.

Let \(T\) translate jointly in direction 1 by one unit and \(\theta\) be the spatial reflection in that direction through zero. Let \(|F|\le1\) read observations with first coordinates of endpoints between \(-a\) and \(a\), for \(1\le a<M/8\), without restriction on the other three coordinates. Put \(G=F-\theta F\). For \(0\le j<M/2\) with \(j\) and \(M/2-j\) both larger than \(a+R_m+2\), we have
\[
                          \mathbb E_q[G\,T^{2j}G]\le0 .
\]
Indeed reflection through \(j\) takes \(G\) to \(-T^{2j}G\). The fine cones lie strictly inside the corresponding two halves, so the reflected pairing is nonnegative by the cut argument of (8). This applies to the rectangular geometry by the patch symmetries, including inversion of the shifted base of a reversed bond. The remaining \(O_m(1+a)\) terms are bounded in modulus by four. Expanding the square by translation invariance gives
\[
              \mathbb E_q\left[\left(\frac2M
                 \sum_{j=0}^{M/2-1}T^{2j}G\right)^2\right]
                                      \le C_m(1+a)/M .
\]
Under \(R\) the mean of the average is \(\mathbb E_R G\). Since the observed \(R\)-law is at most \(q/\alpha\), Cauchy–Schwarz gives
\[
              |\mathbb E_R(F-\theta F)|
                              \le C_m\sqrt{(1+a)/(\alpha M)}.
\]
There is the same bound with \(\theta\) replaced by its conjugate by the shift of the second slab. Use \(q'/\alpha\) and apply the square estimate after undoing the shift, increasing the radius by one. Composing the two reflections moves just the second slab by two units. Simultaneous invariance permits moving the first one by two units instead. Thus for either sign of the two-unit shift, writing \(T_A\) for the unit shift of the first array,
\[
                    |\mathbb E_R(F-T_A^{\pm2}F)|
                          \le C_m\sqrt{(1+a)/(\alpha M)}           \tag{139}
\]
with room for the two extra steps in the radius. These estimates bound TV on the stated support, without a count of its tests.

Use spatial intervals in direction 1 times the **full** two transverse circles. The combined observed record of each such strip consists of both windows there. For strips separated by a fixed even gap \(g_0\), the mutual information under \(Q\) of any one combined record with the rest is at most \(C_m p V_\perp\). This follows exactly by the two-shell argument of (114), using now two pairs of faces perpendicular to direction 1. Explicitly, take raw link shells at distances \(g_0/3,2g_0/3\) from both ends of the strip, rounding and thickening by at most a fixed number of fine steps, as in (114). They separate all top reads if \(g_0\) is large enough. Both include the whole time and transverse circles. The proof of (104) with the original reference parameters at the common top bounds their mutual information, since their enlargements by \(6u_h\) have at most \(C p V_\perp d_h^4\) groups at every step. One may stop the reconstruction at a fixed late level. Thus for any \(J\) such strips the total correlation under \(R\) is at most
\[
                        C_m\alpha^{-1}Jp V_\perp .               \tag{140}
\]
Indeed use the chain rule under \(Q\) and the comparison of total correlations before (115), with \(\eta=\alpha\) and \(\log(1/\alpha)\le1/\alpha\). This also holds for strips in one of the two observations alone.

Take an even integer \(L\) and an integer \(K\), both comparable to \(M^{1/8}\). Use \(K\) strips of length \(L\) consecutively starting at zero with gaps \(g_0\). Denote the records of the first array there by \(A_1,\ldots,A_K\) and that of the second on the initial strip by \(B_1\). For large \(M\) these strips and their gaps fit in a length much smaller than \(M/8\). By telescoping (139) over at most \(K(L+g_0)\) translations, the joint laws of \((A_i,B_1)\) and \((A_1,B_1)\), in translated coordinates, differ in TV by at most
\[
                  \xi=C_m [K(L+g_0)]^{3/2}/\sqrt{\alpha M}.
\]
Their mutual informations differ by at most \(C_m p V_\perp L\,\xi\). Indeed each joint and separate density on these strips has log bounded in modulus by \(C_m p V_\perp L\), since the per-link log-ratio bound passes to marginals. The derivative of \(t\log t\) is bounded in modulus by one plus the log bound on the interval of such densities. Integrate the absolute differences in the joint and the two marginal entropies.

By the chain rule,
\[
       \sum_{i=1}^K I_R(A_i;B_1)
          \le I_R((A_i)_{i=1}^K;B_1)+{\rm TC}_R((A_i)_{i=1}^K).
\]
The difference on the right is the conditional total correlation given \(B_1\). The first term on the right is at most \(C_m p V_\perp L\) by the same one-link conditional density bounds for \(B_1\). Use (140) on the second. Thus
\[
       I_R(A_1;B_1)\le C_m p V_\perp L
                    \big(\xi+K^{-1}+(\alpha L)^{-1}\big).
\]
Now use all \(\lfloor M/(L+g_0)\rfloor\) strips separated by the same gaps. The total information is bounded by the sum of these within-strip informations, plus (140) for all strips and the entropy expense of the omitted sites, exactly as before (115). The omitted fraction is \(O(g_0/L+L/M)\). Dividing by \(p V_s\), the resulting bound is
\[
        C_m\big(\xi+K^{-1}+(\alpha L)^{-1}+g_0/L+L/M\big).
\]
This proves (138). In particular (113) can be bypassed in the common-top case.


### Estimating the reverse error at many positions at once

**PROVED.** Continue with \(N>m\). Use the widths \(w_h=p b_h^{-3/2}\) of (136), and write \(s=w_h/2\) at step \(h>m\). We may increase the minimum \(m\) throughout. The widths sum to less than \(p/16\). Use the records and histories of (111)–(112), starting from the central windows at \(N\), with these widths and the full observations at \(m\). In particular for each of the two sides the history includes all original \(U_{h-1}\) links based in the preceding window. The reduced sites to be drawn have distance at least \(s\) from the omitted coarse bases and the opposite reduced window. Indeed \(w_h d_h\gg l_{h-1}\) uniformly, and the two windows are at distance at least \(p/4\).

For one side, divide the required level-\(h\) site groups into batches with pairwise spatial distances greater than \(20(1+s)\) within a batch. Use a common time and the same fractional spatial coordinates within physical unit cubes for each batch. There are at most
\[
                          C p d_h^4 (1+s)^3                      \tag{141}
\]
batches, by taking the time and fractional coordinates first and coloring the integer spatial positions greedily. The number of positions within the excluded distance of any one is at most \(C(1+s)^3\), also for unequal transverse periods. For each batch let \(Z_*\) here denote the **same pins for every site in it**, namely the original \(U_{h-1}\) in the preceding own window, and all reduced groups in earlier batches of this side. For \(i\) in the current batch let \(D_i\) comprise
* all missing original \(U_{h-1}\) links,
* all the opposite reduced groups and all other groups in the current batch.

These additional data are at distances at least \(s\). The pin set \(Z_*\) in this section is unrelated to (43). We use \(X_i\) for the nonforest group of links as in (95). For \(s\ge1\) set \(K_i=Q(X_i\mid Z_*)\). For \(s<1\) take the near kernel from the local comparison in (136), using the pins in \(Z_*\) up to distance \(2u_h\). This is admissible since \(s>5u_h\) for late \(h\). In either case put
\[
          e_i=d_{\rm TV}\big(Q(X_i\mid Z_*,D_i),K_i\big).
\]
The assertion for each batch \(J\) is
\[
 \begin{split}
       \sum_{i\in J}\mathbb E_R e_i
           &\le C |J|\exp(-c p b_h^{3/2})+\log(1/\alpha),\\
       \sum_{i\in J}\mathbb E_R e_i
           &\le C |J|\alpha^{-1}\exp(-c p b_h^{3/2}).
 \end{split}                                                       \tag{142}
\]
All constants independent of \(h,p,M,N\) here can depend on the reference. For the second inequality use (117) as extended in (136), or (95)'s near comparison there, and \(R\le Q/\alpha\). For the first, it is crucial to pay for this change of measure just once for the whole batch.

**Proof when \(s\ge1\).** Use the two-copy exchange experiment of (119)–(124) with exactly the common pins \(Z_*\). This gives one and the same pair and one active graph for **all** \(i\in J\). First average under \(Q\) for the common pins and use two independent true conditionals. For each \(i\) call \(E_i\) the event of connection from its read cells to the cells for \(D_i\) or to any noninterior cell, as in the proof of (117). Uniformly for subsets \(I\subseteq J\) we have
\[
           \Pr\left(\bigcap_{i\in I} E_i\right)
                         \le \exp(-c b_h^3 s\,|I|).               \tag{143}
\]
Indeed for each connection take a simple path up to the first hit and retain just an initial segment of length \(k\) comparable to \(K_0 s\), chosen so its whole segment is within physical distance \(s/2\) of its source. Here \(K_0\) is the fixed number of cells per unit axis in (121). This is possible by the two-cell jumps and the margins there, decreasing the absolute constant in the segment length. The segments for distinct \(i\)'s are disjoint by the batch spacing. For any prescribed segments the \(k|I|\) departure cells are distinct and interior. If at least half are costly apply (121), with the exponent \(b_h^3\) as in (136), and sum over subsets. Otherwise there must be at least \(k|I|/(2D')\) distinct active edges incident to noncostly interior departures, with \(D'\) the fixed edge-size bound of (124). Conditional on the relabeled arrays and the signs, the activation probabilities are at most \(2e^{-b_h^3}\) for these edges. Sum the bounded number of choices per departure as for (117). The number of choices of all segments, including their starting cells, is at most an absolute constant to the power \(k|I|\). Both estimates absorb this count and yield (143).

Now tilt this experiment by the density
\[
               r(U_{h-1}^{(1)})=
                 \mathbb E_Q[dR/dQ\mid U_{h-1}^{(1)}]
\]
on the first copy, which has mean one and is at most \(1/\alpha\). This produces the required first-copy law under \(R\) for all the variables occurring in \(Z_*,D_i,X_i\). Indeed \(dR/dQ\) depends just on \(A,B\) at level \(m<h\), and all the higher history is independent of the lower levels given the full \(U_{h-1}\). The second copy still has the \(Q\)-conditional given \(Z_*\).

For each \(i\) the tilted probability of \(E_i\) bounds \(\mathbb E_R e_i\). To verify, compare the joint laws of \(Z_*,D_i\) from the first copy with \(X_i\) from first or second copy. Their TV is exactly the stated mean: the first conditional at \(Z_*,D_i\) remains the true \(Q\)-conditional, since the tilt is determined by those data, and the second is \(K_i\). On the complement of \(E_i\) the component flip in (124) exchanges those source values and preserves \(D_i\). It therefore also preserves the tilt, because **all** of the unobserved coarse links were included in \(D_i\). The two laws restricted to that complement agree, giving the bound. This argument uses the untilted sign and edge construction and only afterwards multiplies by the tilt. It makes no independence assumption about edges under tilting.

Let \(T_J=\sum_{i\in J}\mathbf1_{E_i}\). By expanding \(\exp T_J\) as a product of \(1+(e-1)\mathbf1_{E_i}\) and using (143),
\[
           \mathbb E\exp T_J\le
                     \exp\{(e-1)|J|\exp(-c b_h^3 s)\}
\]
in the untilted experiment. Under the tilt this moment is multiplied by at most \(1/\alpha\). Jensen with the logarithm now proves the first line of (142), since \(b_h^3 s=p b_h^{3/2}/2\).

**Proof when \(s<1\).** For each \(i\) add the annulus of (95) to the conditioning on \(Z_*,D_i\). Given this annulus the conditional of \(X_i\) is exactly the interior conditional given the nearby pins and annulus. As in (136), take \(H_i\) to be its TV from the chosen near kernel. This is a local function of the pins and annulus in \([0,1]\). In particular \(e_i\le\mathbb E_Q[H_i\mid Z_*,D_i]\) by conditional Jensen. The same conditional expectation is obtained under \(R\), again since the entire original \(U_{h-1}\) is given. Hence \(\mathbb E_R e_i\le \mathbb E_R H_i\).

Under \(Q\) the functions \(H_i\) satisfy
\[
                  \mathbb E_Q\prod_{i\in I}H_i
                             \le \exp(-c b_h^3 |I|),\qquad I\subseteq J .
\]
Indeed their individual means with the same local pin pattern and new step parameters on the reference torus are at most \(C e^{-c b_h^3}\) by the short-range proof after (136), before the transfer to the larger rectangle. Their reads through the forward draws have radii \(O(u_h)\) in physical units. Use disjoint unit cubes with a common offset, possible by the batch spacing and common fractional coordinates, and apply (118) to the functions averaged over forward inputs. The power loss is fixed by \(P_0\) and the pressure cost is bounded by (91). The moment argument for \(T_J\) applies to \(\sum_{i\in J}H_i\), using \(e^x\le1+(e-1)x\) for \(0\le x\le1\). Now \(b_h^3>p b_h^{3/2}/2\), proving (142) also in this case. \(\square\)


### Summing the information bound

**PROVED.** The increase of mutual information of the two histories upon appending their step-\(h\) records under \(R\) is at most
\[
                      C b_h^C \sum_{i}\mathbb E_R e_i ,           \tag{144}
\]
summing over both sides. Here the use of the entire history prevents a loss at every step. To see this, in the chain rule for the increase as in (112), in the denominator use the product of the trial one-side conditional densities given their respective histories, formed in batch order using the \(K_i\)'s independently within a batch and independent Haar for the trees. This substitution adds nonnegative conditional relative entropies. Each trial is normalized and requires only its own preceding history and earlier batches. Factor the numerator in the same order for the two sides, completing one before the other, and in any order within the batches. The resulting expectation is a sum of conditional relative entropies to the individual trial kernels.

Original tree values at \(h\) are still independent Haar given the lower levels and the reduced groups under \(R\), since the tilt depends only on level \(m\). They contribute zero and can be ignored. For each reduced site conditional in the numerator, add the full \(U_{h-1}\), all current batch peers and all opposite reduced groups to its conditioning. This only increases the expected relative entropy to \(K_i\) by convexity, since \(K_i\) was already measurable in the lesser conditioning. Given the whole \(U_{h-1}\), earlier lower levels and the tilt no longer affect the draw. Thus the new numerator conditional is \(Q(X_i\mid Z_*,D_i)\), regardless of which side came first. Both densities have the bounds \(e^{\pm b_h^C}\) of (104), after enlarging \(C\) to include the near kernel. The symmetrized log-ratio estimate used in (86) proves (144).

Use the first line of (142) for \(d_h\le M^{1/16}\). The total of (144) from these steps, divided by \(V_s\), is at most
\[
 C\sum_{h>m}p b_h^C d_h^4 e^{-c p b_h^{3/2}}
     + C\frac{p(1+p)^3\log(1/\alpha)}{V_s}
                      \sum_{d_h\le M^{1/16}} b_h^C d_h^4 .
\]
The first term is bounded by \(C e^{-c' p b_m^{3/2}}\) as after (136). The last sum is bounded by \(C M^{1/4}(1+\log M)^C\) by geometric mesh growth. Since \(V_s\ge M\), the second term is at most \(C p(1+p)^3 M^{-1/2}\alpha^{-1}\), with a larger constant. For \(d_h>M^{1/16}\) use the second line of (142). The resulting sum after division by \(V_s\) is at most
\[
           C\alpha^{-1}\sum_{d_h>M^{1/16},\,h>m}
                              p b_h^C d_h^4 e^{-c p b_h^{3/2}}
                              \le C\alpha^{-1} M^{-1}.
\]
Indeed the first \(b_h\) in that sum is at least \(\bar\beta+(g_G/16)\log M\), the spacing is at least \(g_G\log3\), and the power \(3/2\) beats any fixed linear exponent. No upper bound on \(N\) was used.

The first line in (111), projection from the histories to the central slices, (138) and the preceding estimates now give
\[
              c e^{-C p}\le
            C_m p(1+p)^3 M^{-1/8}\alpha^{-1}
                    + C e^{-c' p b_m^{3/2}} .
\]
This includes \(\log(1/\alpha)/V_s\) from (111). The constants in the last term are independent of all sufficiently late \(m\). Take \(m\) so large that this term is at most half the left side uniformly for \(p\ge P_0\). This proves (137), absorbing fixed powers of \(p\) into the exponential. \(\square\)

**PROVED, scope of the strengthening.** The proof of (137) uses neither a spatial infinite-volume Gibbs rule for limiting coarse laws nor an exchange of the order of two unjustified limits. The sign in the reflection estimate preceding (139) is one reason it is effective for a **fixed** spatial displacement. Also (105) supplies an extensive lower bound with a factor \(e^{-Cp}\). On the cube the estimate (138) is much larger than this lower bound per spatial volume for growing \(p\). This proof gives no subexponential lower bound there.


## Uniformity even for a different top shooting parameter at each period

**PROVED for the represented \(SU(2)\) histories with S.** The conclusion (137) holds also with the **actual, possibly period-dependent** top and step parameters of each scheduled \(p\)-cube, frozen when varying its spatial lengths. In this version take \(M_i\ge p\) for all three spatial lengths, still multiples of four. The constants are independent of \(p,N\). The proof below is an alternative to parameter matching. It works directly with each \(p\)-cube. No equalities of parameters between different time periods enter. In particular this strengthening does not use (126).

Here is the issue with using (137) as previously proved. If \(P_0=p\) grows, the power in (118) tends to zero and the error from the pressure in (92) may grow. We need two estimates with constants independent of the reference length. We will prove
\[
 \begin{split}
  &\mathbb E\,d_{\rm TV}\big({\cal L}(X_i\mid Z,D),{\cal L}(X_i\mid Z)\big)
                           \le C e^{-c b_h^4 s},                  \tag{145}\\
  &\hspace{12mm}\log(Z(n)/\lambda_0^n)\ge c V_s e^{-C p}.          \tag{146}
 \end{split}
\]
The notation and pin choices for (145) are those of (117), with all lengths at least \(p\) and parameters from \(p\), and it holds for every sufficiently late \(h\). In (146) use the notation of (105), time period \(p\), all sufficiently large cutoffs. A many-source estimate as in (143) will come with (145). We give the details because single-event probability transfer with a constant depending arbitrarily on \(p\) would not prove either assertion.

### A norm for local tests repeated over a cube

**PROVED.** Fix a late \(h\le N\), put \(b=b_h\), let \(d_\circ\) be the first mesh denominator at least \(b^4\), and put
\[
                 \rho=1/d_\circ,\qquad n_c=(p/\rho)^4 .
\]
Then \(b^4\le d_\circ\le b^5\) eventually by S, and \(d_\circ\mid d_{h-1}\). Indeed the preceding denominator tends to infinity and is \(<b^4\), and its block factor is at most \(b\) for late \(h\) by the calendar and S. Tile the reference \(p\)-cube by cells of side \(\rho\), with common offsets on the level-\((h-1)\) grid. Place a test \(0\le H_0\le1\) in the interior of one cell, with its full forward reads inside the cell. Average any forward sampling randomness given the Wilson top, obtaining a function \(H_0^\flat\). Use the norm notation
\[
     \|H_0\|_{\rm ch}=
        \left(\mathbb E_{p}\prod_{C}
                      \theta_C H_0^\flat\right)^{1/n_c},           \tag{147}
\]
where \(\theta_C\) places it in cell \(C\) by alternating face reflections from its original cell. Only the Wilson law is used in this expectation. Powers and inequalities below suffice, without needing abstract norm properties. In particular at least \(n_c/16\) copies use plain translations, exactly \(n_c/16\) if we take the cells of the original coordinate parities.

For an arbitrary larger compatible torus (all physical lengths \(\ge p\), multiples of four) and different such tests on distinct cells of the same grid,
\[
              \mathbb E\prod_{i=1}^q H_i
                    \ \le\ \prod_{i=1}^q
                 \left(e^{A_\beta(p d_N)/n_c}\,
                                       \|H_i\|_{\rm ch}^{1/16}\right).
                                                                    \tag{148}
\]
For each reference norm use a placement agreeing with the local coordinates of the corresponding test, including any local choice of numerical tables. In particular parameters **agree within this comparison**. Here \(A_\beta(p d_N)/n_c\le C\) by (91), uniformly in \(p\). To verify (148), integrate the disjoint forward inputs and use the chessboard proof of (118) with cells of side \(\rho\). For a single disseminated test, group along each direction into intervals of width \(p/2\), taking \(K_i\) the largest power of two fitting. Drop only the excess strips. In the compression argument of (92), **keep both reflected intervals** of each compressed direction in the expectation from \(\operatorname{Tr}DD^*\). The disseminated pattern on the reference cube is then complete, since every grouping face is a reflection face for the pattern. If \(M_c'\) is the number of cells on the large torus, the log pressure cost before the final root is at most \(M_c' A_\beta(p d_N)/n_c\) as in (118), and the retained expectation in (147) before its \(n_c\)-th root has power \(\prod_i(K_i/2)\ge M_c'/(16n_c)\). This gives (148). On the reference cube itself the ordinary chessboard estimate uses the factor \(\|H_i\|_{\rm ch}\) alone.

Suppose for a test in (147) that \(\|H_0\|_{\rm ch}\ge e^{-\Lambda}\), with
\[
                  1\le\Lambda\le (\log b)^4 .
\]
On the full forward history of the reference cube consider a change of probability by the product in (147) divided by its expectation. Allow any factors to be realized by their original bounded tests **before** averaging the forward randomness, provided the single factors have the indicated conditional expectations and their reads including forward inputs are inside their cells. Denote the resulting law by \(\widehat Q\), and the unmodified law by \(Q\), taking the augmented variables with uniforms of (90) when needed. The change is normalized by disjointness of the reads given the top. In particular
\[
      d\widehat Q/dQ\le e^{\Lambda n_c},\qquad
                           D(\widehat Q\|Q)\le\Lambda n_c .         \tag{149}
\]
We use the word tilt for this change of probability. Retaining the test as an actual variable on the translated cells will be important.

**PROVED.** In the tilted law at every level \(k\ge h\), the marks of (80)–(81) in a single true forward draw, written \(Y^{(k)}\), satisfy
\[
                \widehat Q(X\subseteq Y^{(k)})
                         \le \exp(-H_k^{1/5}|X|).                 \tag{150}
\]
The same inequality holds for marks defined just by plaquette chords at the stricter threshold \(t^{-2}/4\) at level \(h-1\), with \(H_{h-1}\). Here \(t\) is the repair length at that level. To see this, first work under the original law. The mark probabilities are bounded by (81), or by the proof of (14) for the last rule. Membership depends only on the link arrays \(U_k,U_{k-1}\) locally (or \(U_{h-1}\) in the last rule), including the forest gauge computed from the links. The full physical forward reads at these levels have radii \(o(\rho)\) by the schedule and the cone bound. A simultaneous reflection or translation of a list of these tests enjoys the same probability estimate by symmetry of the joint link laws. Individual forest choices need not be reflection covariant.

Group the cells into blocks of side \(2\rho\). By choosing the offset from two consecutive cell faces in each direction we can retain at least \(|X|/16\) sites whose reads are wholly inside their blocks. In fact in one coordinate at least one of the two choices puts a given site at distance at least \(\rho/2\) from the grouping faces. Drop all tilting factors in each block meeting this retained set. In that block use instead the indicator of the retained marks, averaged over forward inputs. In all other blocks use the original tilting pattern after averaging. This bounds the unnormalized expectation from above by disjointness, positivity and \(H_0\le1\).

Apply the ordinary chessboard inequality to this pattern of blocks on the reference cube. There are even block counts since \(4\mid p\). For an unchanged block the individual factor is the original normalizing integral of the tilt to the power \(16/n_c\), because the pattern reflects across every grouping face. For a block with \(l\) retained sites the disseminated mark test costs at most \(e^{-c H_k^{1/3} l}\) after the chessboard root. Indeed retain just the translated copies of that block, all with the same orientation, a fraction \(1/16\). Their averaged tests give the same joint expectation as the original marks on those translated sites by disjoint inputs. Translations are integral numbers of the coarser steps and preserve the forests. For the single-level stricter rule use its stronger bound. Thus division by the tilt normalizer loses at most \(16\Lambda\) in log per changed block. This proves (150), since \(\Lambda=o(H_k^{1/5})\) uniformly here. This argument is why the chessboard **root** of a densely repeated test, even on a very large reference, can be bounded from above by showing that a large value is incompatible with typical fields.


### A box estimate with arbitrary outside data

**PROVED.** We need a deterministic form of the comparison behind (74). In this paragraph work at a single level \(k\ge h\) in its lattice steps, with \(b'=b_k\) and
\[
                          r=\lfloor d_k^{1/10}\rfloor .
\]
Use the unmodified reference law, forest coordinates, full \(U_{k-1}\) and forward uniforms as in (90). Take a box \(C\) of site variables with side lengths in \([r,2r]\) and let \(B_C\) be its enlargement by \(\lfloor r/3\rfloor\). The site variables here are all nonforest groups and the step uniforms, with tree inputs kept separately. Pins can fix reduced link groups or previous entire site variables in \(B_C\). Hold fixed all coarse observations based there and all these pins. Allow changes to the rest of the data **outside** \(B_C\), including the outside coarse values. We use full assignments of all the outside variables in this comparison. At a fixed cutoff all the densities on unpinned coordinates are positive and bounded in both directions, using uniforms.

Use the following condition on a set \(Y\) of marks, with parameter \(D\ge1\):
\[
 {\cal G}(C,Y,D):\quad
 r+\ell(X\cup\{x\})>D|X|
          \quad(\varnothing\ne X\subseteq Y,\ x\in C).           \tag{151}
\]
A larger \(D\) is a stronger condition. Let \(I_C\) consist of possible mark bases within \(R_0\) of \(B_C\), with \(R_0=H_k^{o(1)}\) large enough for every mark whose determination could read a variable inside \(B_C\). Marks off \(I_C\) are determined by the outside alone. Take \(a=\lfloor r/1000\rfloor,\ k_0=\lfloor a/(100D_2)\rfloor\), and define
\[
    L_C=\{\text{no }X\subseteq Y^{(k)}\cap I_C\text{ with }
                         |X|\ge k_0,\ \ell(X)\le a\}.              \tag{152}
\]
Here and in this section \(D_0,D_1,D_2,D_3\) denote sufficiently large powers of \(b'\), chosen successively larger, with the power of each strictly larger than that of its predecessor. They are local to this proof. In particular \(k_0\) grows faster than any fixed power of \(b'\).

Call an outside completion \(\Phi\) admissible here if \({\cal G}(C,Y^{(k)}\setminus I_C,D_1)\) holds. Define \(a_C(\Phi)\) to be the conditional probability of \(L_C^c\) given this complete exterior and the specified data in \(B_C\), with **no** mark condition imposed. Use \(P_C^\Phi\) for the marginal of the unpinned variables in \(C\) in that conditional law. For any two admissible completions \(\Phi,\Psi\) of the same specified data,
\[
       d_{\rm TV}(P_C^\Phi,P_C^\Psi)
                  \le e^{-r^{1/2}}+a_C(\Phi)+a_C(\Psi).           \tag{153}
\]

Here are details of the deterministic comparison. Draw the two conditional interiors independently, pinning the two exteriors, and then condition on the full union \(Y\) of the marks. If \(L_C\) holds in both samples, \({\cal G}(C,Y,D_0)\) holds. Indeed a violating set can be split into four parts by copy and by membership in \(I_C\), using one membership at any ties. A part with at least a quarter of the sites lying outside \(I_C\) contradicts admissibility, by following a doubled tree tour from \(x\) and keeping just that part. If the large part is inside, its points occur on a tour of length at most \(2D_0 |X|\), and \(|X|\ge r/D_0\). Split into runs as in (48) at length \(a\). Fewer than \(k_0(1+2D_0|X|/a)<|X|/8\) points can be in runs shorter in count than \(k_0\). One remaining run contradicts (152). Thus conditional weight of a union failing (151) with \(D_0\) is at most the sum of the two stated risks, under the original two conditional draws.

Fix a union satisfying (151) with \(D_0\). Compare the paired model at these exteriors with that at their swapped exteriors. The two have the same weight for the union and interchanged marginal roles. The model with the union fixed has exactly the test, constraints, and comparison (47) used for (74), including the uniform-input version. Here the coarse data outside may also differ. All inside coarse data are common, and exterior coarse values are included among the disparate exterior variables. We detail why the comparison is uniform in the distant changes, since (74) itself was an average.

Use \(\mathcal B'\) of the proof of (81), namely balls of radius \(D'|X|\) generated by nonempty \(X\subseteq Y\) with \(\ell(X)\le D'|X|\), with \(D'\) a sufficiently large fixed polynomial in \(b'\) as in that proof. Take the comparison radius \(R=\lceil H_k^2\rceil\), with \(D'\gg R\). Start (49) with **all exterior variables** as the source. Include in that source all unpinned members of every component of \(\mathcal B'\) meeting it or coming within \(2R\). None of these components can extend to within \(r/6\) of \(C\). If one did, it would have diameter at least \(r/7\) for late \(k\). Its witness in (51), attaching to the nearby point of \(C\), would violate (151) once \(D_0\) dominates a sufficiently large multiple of \(D'\). All unpinned members of a component used this way are thereafter permanently pinned on a child branch. This initial enlargement is legitimate by mixtures as in (49).

At the first node short steps test good sites with all their \(8R\)-neighborhoods of coarse observations common. Long steps use (47), anchoring on the still unrevealed **inner** side, of size \(O(r^4)\), so there is no cost involving the exterior volume. Indeed the relative determinant proof can anchor on either side, and the feasible product property gives overlap independently of the numerical estimate. No component can meet both sides in that application after the enlargement. The total outgoing weights times \(e^{l_i/R}\) at this node are bounded by \(C(b')^C(1+r)^8\), since there are \(O(r^4)\) possible new sources and \(1/R\le\gamma_k/4\) in the notation of (50) for the fixed-union model. Thereafter use (52) unchanged. All varying child sites are in \(B_C\), and disparate coarse observations are only at the exterior. At a child the original source is pinned commonly, with **either one** of the two original choices, as in (49). To ensure short tests do not need more common coarse data, one can fix all coarse data throughout the torus at this child. They are the same within the child comparison. The local test is available anywhere good with the coarse data given, including next to the earlier source. Feasibility is as in the proof of (74).

Any terminal branch must now travel at least \(r/6\) up to the stopping buffer, counting the first step and subsequent component traversals. If \(T\) is total step length and \(K'\) the sum of the witness sizes at subsequent nodes, the proof after (52) gives \(r/6\le 10R+T+C D'K'\). Failure of \(T-C_2 D'K'\ge c r\), for sufficiently small absolute \(c>0\), would give \(K'\ge c' r/D'\) and \(T\le C D'K'\). The witness sets are disjoint, and their tree attaches to a point of \(C\) at cost \(O(T+D'K'+10R)\) by the same tour, this time starting from the target. This contradicts (151) by the choice of \(D_0\). We conclude by (52) that the oscillation of every event of the paired array in \(C\) is at most \(C(b')^C(1+r)^8 e^{-c r/R}\le e^{-r^{1/2}}\). Comparing with the swapped exterior and integrating over \(Y\) proves (153). Conditioning here was on the union only. We did not require a diameter estimate for two arbitrary exteriors after imposing separate dense-set exclusions throughout the intervening region.

**PROVED, choice of a local trial table.** Given just the specified data in \(B_C\), use a mixture of \(P_C^\Psi\) over admissible completions with \(a_C(\Psi)\) within \(e^{-r^{1/2}}\) of its essential infimum. For instance use product reference on outside coordinates restricted and normalized on these conditions, and if no positive-measure admissible set exists use product reference in \(C\). The essential infimum here is with respect to product reference restricted to admissible exteriors. It is measurable, by using rational sublevel sets and integrating their indicators. The full conditional density formulas use bounded positive weights at each cutoff, so this rule gives measurable positive tables with upper and lower density bounds at each fixed geometry and cutoff. It ignores what groups may have been pinned far outside the buffer. Denote the table by \(v_C\). For almost every admissible \(\Phi\) under the unmodified law,
\[
                  d_{\rm TV}(P_C^\Phi,v_C)
                       \le 2e^{-r^{1/2}}+2a_C(\Phi).             \tag{154}
\]
This follows by integration of (153), since the infimum is no larger than the actual risk almost surely. Absolute continuity suffices whenever the estimate is used under a tilt. We use tables for the unpinned components of the site variables, and take the trivial rule on empty lists.


### Simultaneous changes in separated small regions

**PROVED.** Here is the comparison we use to turn conditional risks into actual mark events. Keep the level \(k\) and \(r\) above. Suppose a list of the boxes \(B_C\) is separated by distances at least \(s_*=c\rho d_k\) with a fixed \(c>0\), including their mark neighborhoods up to adjustment of \(c\). Assume on an original sample that \({\cal G}(C,Y^{(k)},D_0)\) holds at each of the corresponding \(C\)'s. Keep the original coarse field, all variables outside these boxes and any specified interior pins. For any one box, changing **all the other listed boxes arbitrarily** changes its normalized full interior conditional density by a factor in
\[
                  [\exp(-e^{-r}),\exp(e^{-r})] .                 \tag{155}
\]
The result holds at late \(k\) uniformly in \(p\) and \(h\le k\) in this application, enlarging the power of \(D_0\) before choosing the later powers. It also holds for a single-level field without observations or forests, with small regions of diameter polynomial in \(b_k\) in place of the boxes, with \(s_*\) decreased by any fixed power of \(\log b\). This single-level version also permits \(k=h-1\), since \(b_h/b_{h-1}\to1\) by S, so \(d_\circ=O(b_k^5)\) still holds. One may use the mark threshold \(t^{-2}/4\), which includes all marks for the repair. In the latter assertion the test (151) with \(r\) as displayed may be strengthened by using a smaller number in its left side.

For precision, compare any two choices in the first box and any two choices in the other listed boxes. The indicator of where a mark can change is supported on the indicated neighborhoods. For the comparison of \(g\) use common marks given by the union of original marks with **all** the sites in those neighborhoods. There are at most \(C r^4\) such extra points per box. Local step likelihoods have zero cross difference and positive weights. For the determinant estimates (24)–(27), anchor in the first box and take separating distance a fixed fraction of \(s_*\). A violation of the sparse case would require a nonempty subset \(X\) of these common marks with
\[
                 s_*+\ell(X\cup\{x\})\le D'' |X|
\]
for some \(x\in C\), with \(D''\) bounded by a fixed polynomial in \(b_k\) from the proof of (25)–(27). Moving the anchor to \(C\) costs \(O(r)\), negligible against \(s_*\). For the smaller boxes use their central anchor. If the subset uses extra points from \(j\) neighborhoods, a doubled tree tour through them has length at least \(c_1 s_* (j-1)\), since points from distinct neighborhoods have that separation. Hence the number of extra points is at most
\[
                    C r^4\big(1+D''|X|/s_*\big)<|X|/2 .
\]
Indeed \(|X|\ge s_*/D''\), and \(s_*/(r^4 D'')\to\infty\) by \(d_\circ\le b_h^5\) and \(r\le d_k^{1/10}\), also with the logarithmic loss allowed above. The original points then contradict (151) by another doubled tour if \(D_0\) has been chosen large enough. Apply the anchored summation in (26)–(27) with an \(O(r^4)\) prefactor. The same anchor in (18) bounds the regular and principal cross differences. The resulting relative determinant is at most \(C b_k^C (1+r)^4 e^{-s_*/b_k^C}\) for the full weights. Integrating as in (47), or comparing log ratios before normalization, proves (155). We use the much weaker error \(e^{-r}\) for convenience. The same argument works with arbitrary groups of local sites in these boxes held fixed.

**PROVED, simultaneous risk estimate.** Fix one color of boxes, with exterior and nearby pins as in (154). For boxes of that color in distinct prescribed well-separated physical cells, a distance at least \(c\rho\) apart, we have
\[
 Q\!\left(
   {\cal G}(C,Y^{(k)},D_0)\text{ and }
               a_C(\Phi_C)\ge e^{-2 r^{1/2}}\text{ at each of }j
                              \text{ specified boxes}\right)
                    \le \exp(-r^{1/2}j) .                        \tag{156}
\]
Here \(\Phi_C\) is taken from the actual full configuration, keeping the pins required by the given order. The event is evaluated under **unmodified** \(Q\).

To prove it, condition on everything at this step except the unpinned variables inside the \(j\) respective \(B_C\)'s, with the full \(U_{k-1}\) given. No higher levels are conditioned on. All mark tests in \(L_C\) then use only their own unpinned box and the common data. Whenever this conditioning admits an original configuration as in (156), (155) shows that each probability of \(L_C^c\), even after arbitrary choices on all the other boxes, is at least \(e^{-2 r^{1/2}-e^{-r}}\). By successive conditioning the conditional chance of all \(j\) violations together is at least the product of those lower bounds. One may restrict to conditioning data for which the displayed event has positive conditional probability. Integrating shows its probability is at most \(e^{(2 r^{1/2}+e^{-r})j}\) times the probability of the simultaneous actual violations.

Each violation has at least \(k_0\) distinct marks within its \(I_C\). The \(I_C\)'s are disjoint, each with \(O(r^4)\) sites. By (81) and a union bound, the cost per box for these violations is at most \(\exp[-(H_k^{1/3}-C\log(2r))k_0]\) if counted by all site subsets. **That coarse count would not suffice**, since \(\log r\) has order \(b_k\). Instead count the required trees. Retain a subset with \(k_0\) points of tree length at most \(2a\) by a doubled traversal. Anchor at one of the \(O(r^4)\) sites and use (27) with \(v=k_0/(2a)\). The count per box is at most
\[
                   C r^4\,[C(1+a/k_0)^4]^{k_0}.
\]
The log cost per marked point is \(O(\log b_k)+O(b_k/k_0)=o(H_k^{1/3})\). Since \(k_0\ge r/b_k^C\), the resulting probability absorbs the conditioning loss with room to spare, proving (156).

In using (156) we may choose **one box anywhere in each of the \(j\) physical test regions**, of diameter less than \(\rho/2\), retaining separation \(c\rho\). The number of choices per region is at most \(C d_k^4\), absorbed by reducing the coefficient of \(r^{1/2}\) in (156). Also, under any tilt of (149), the expected fraction of regions containing such a high risk with the indicated geometry is at most
\[
                            C(1+\Lambda)/r^{1/2}                  \tag{157}
\]
when the number of regions is comparable to \(n_c\). Indeed if \(T\) counts them, expand \(\exp(c' r^{1/2}T)\) as a product as in (143), with \(c'>0\) sufficiently small. Its unmodified expectation is at most \(\exp(C n_c e^{-c' r^{1/2}})\) by the joint estimate. Apply (149) and Jensen. The direct level-\(k\) mark rule (150) also shows that the expected fraction of regions containing a failure of (151) with **any** one of the fixed powers \(D_i\), or a failure of (152), is at most \(C e^{-c r^{1/2}}\) under the tilt. Use (27) with an anchor in the region for (151), \(|X|\ge r/D_i\), the same tree count as above for (152), and the polynomial-in-\(d_k\) number of anchors. The exponent \(H_k^{1/5}\) of (150) still dominates \(O(\log b_k)\). A connectivity criterion over the whole torus was essential here, since suppressing only marks close to an individual changed bond would not control a very small summed signed gas far away.


### Coupling the reverse inputs in a tilted history

**PROVED.** Use the trial sampling coordinates of (119)–(120) with two changes. At each level \(k\ge h\) partition **each interval of length \(\rho\)** identically into an even number of intervals of \([r,2r]\) lattice steps with \(r=\lfloor d_k^{1/10}\rfloor\). This is possible since \(\rho d_k/r\) is uniformly large. Use the parity colors with a fixed order, and the \(B_C\) buffers above. Second, use the positive tables \(v_C\) of (154) for the free center variables, given the near part of the full preceding level, any nearby prescribed groups and the previous colors there. Use any fixed measurable ordering of coordinates local to the boxes in taking their inverse cumulative maps. The extra variables supplied at the outset can be arbitrary nonforest groups at \(h\), in addition to \(U_{h-1}\). One can supply any subset of the independent original tree values at \(h\) as well. The other tree values are sampled independently in the unmodified step. As in (120) the exact log weight relative to this normalized trial in its input coordinates has read radii, also for the local inverse and forward reads, at most
\[
                    C\sum_{k\ge h} d_k^{-9/10}
                              \le C' d_h^{-9/10}=o(\rho).         \tag{158}
\]
All tables can be chosen compatibly with translations by \(\rho\), with a given local pattern of prescribed positions translated too. In fact the forest and the step laws have those translation symmetries and the choices by the restricted outside prior in (154) preserve them. Use the same absolute placement of the trial grid on the two geometries to be compared. A table copied to the larger torus is a function just of its stated neighborhood, defined by the reference computation.

Let \(Z_{\rm in}\) be the supplied data at the outset. Given a true history let \(z\) be its **actual inverse trial inputs**, so applying the trial map recovers it. Use a family of \(n_c/16\) test regions of diameter at most \(\rho/2\), with mutual distances at least \(c\rho\), at the centers of the cells of one coordinate parity pattern. Translations of this placement with the same separations work too. We claim that on an extension of the tilted probability space there are proxy inputs \(\bar z\), of the same types as \(z\), with
\[
 \begin{split}
   &\frac{16}{n_c}\sum_{\text{regions }U}
       \widehat Q(z\ne\bar z\text{ somewhere in }U)\le d_h^{-c_0},\\
   &D\!\left(\widehat Q_{Z_{\rm in},\bar z}\ \big\|\
                              Q_{Z_{\rm in}}\otimes{\rm iid}\right)
                                \le C\Lambda n_c ,                \tag{159}
 \end{split}
\]
where \(c_0>0\) is absolute up to choices of exponents, and \({\rm iid}\) means the product of independent uniform trial inputs. If the tilt depends only on \(Z_{\rm in}\), the conditional law of \(\bar z\) given \(Z_{\rm in}\) is exactly this product. We only require the comparison in (159) at matched positions, and the statements include the tree inputs.

**Proof for a single color.** Use first the true untilted law \(Q\). In one reverse step, conditional on the whole preceding link level, the current step has the represented level-\(k\) density times its local forward factors. All previous levels and uniforms are irrelevant given the preceding link level. At the first step include any supplied pins. A color at this step uses the earlier colors as given data too. The goal is to couple its actual variables to independent trial draws given those preceding data, including the earlier colors. For this one color alone further reveal the site variables **outside** all its \(B_C\)'s. These halos are separated from each other by at least \(r/3-O(1)\), since the same-color centers have at least one intervening interval. At this point also reveal, for each of the halos, whether \(L_C\) holds. Pin the entire halo at every failure. The remaining possible assignments are a product of separate domains. Indeed each condition in (152) reads just its own halo and already fixed data. All other likelihoods are strictly positive. We perform no independence assumption on these still random halos.

Call the marks outside all remaining \(I_C\)'s frozen. A remaining box is called clean if (151) for \(D_3\) holds at \(C\) for those frozen marks. This is determined before revealing the remaining halos. In every possible completion with the given data, marks near any clean box satisfy (151) with \(D_1\), even allowing a fixed enlargement of that parameter. For proof, if a violating set has half its points frozen, a doubled tour contradicts the \(D_3\) condition. Otherwise list the nonfrozen half along the tour from the anchor and split into runs of length at most \(a\). As in (153) a run has at least \(k_0\) points, since \(D_2/D_1\) tends to infinity. Each run is inside a single \(I_{C'}\) by the separation of the neighborhoods, contradicting \(L_{C'}\). A further doubled tour therefore gives the sparse condition also for the union of the marks in any two such completions, with a parameter dominating \(D_0\).

For a clean box, vary the assignments at **all other remaining halos**. The conditional law of its entire halo, with its own \(L_C\) imposed, varies by at most \(e^{-r^{1/2}}\) in TV. In fact (26) with the anchor in this halo applies to the comparison with those other halos at distance at least \(r/3-O(1)\). A dense connected witness in the exceptional alternative would violate (151) as just proved, moving the anchor by \(O(r)\) from the halo to the center box. The anchored sum and (18) give the stated error since the inverse rates and prefactors are polynomial in \(b_k\), and the halo size is \(O(r^4)\). Local forward factors do not cross the gap. The conditions (152) are already on a product domain, so normalization as in (47) applies. This use of the determinant is across **different** separated halos. It does not use a recursion through the separate exclusion constraints of (152).

Draw the remaining halos successively from their exact conditional distributions. For the current box, given all the extra revelations and earlier halo draws, the center law is a mixture over assignments in the other halos. It is thus within \(e^{-r^{1/2}}\) of its law given any actual such assignments, at a clean box. At the latter assignment removing \(L_C\) costs at most \(a_C(\Phi_C)\) by the conditional mixture decomposition. This exterior is admissible for (154) by the clean-box argument. Consequently for almost every eventual realization the TV from the center trial at this draw is bounded by
\[
                      3e^{-r^{1/2}}+3a_C(\Phi_C)                  \tag{160}
\]
at a clean box. The distinction between the actual risk on the right and the draw conditional on the left is useful.

At the draw couple that center to its trial table with disagreement probability equal to the TV, using the minimum density and independent residuals, then complete the halo by true conditioning. For a pinned failed halo use an independent trial draw. Use the inverse trial transform at the trial output to obtain the proxy inputs. They are uniform independent of the preceding data, and mutually independent within this color, because the table conditioning uses only the original preceding data and the trial marginal is exact at each draw. When there is agreement, these proxy inputs coincide with the actual inverse inputs, since the earlier conditioning values for computing the two inverses are the same.

For each physical test region include all boxes of this color supplying any input there. Their \(O(r/d_k)\) enlargements still preserve separation of regions after a fixed decrease of \(c\). A disagreement in such a region can come from three situations.
* A box failed (152) or was not clean. In the latter case the frozen witness is also present in the actual marks. Under the tilted history the expected fraction of regions involved is at most \(C e^{-c r^{1/2}}\) by (150) and the count following (157).
* At a clean draw the TV of the draw from the trial exceeded \(e^{-r^{1/2}/2}\). By (160) this implies \(a_C(\Phi_C)\ge e^{-2r^{1/2}}\) in the final full configuration, which also has (151) at \(D_0\). Estimate (157) applies under the tilt.
* At a draw with TV at most \(e^{-r^{1/2}/2}\) there was a disagreement. The draw test is known before coupling that box. Under \(Q\) the probability of this event at a specified choice of \(j\) different boxes is at most \(e^{-jr^{1/2}/2}\), by successive conditioning. The union over the choices of one box per region costs at most \((C d_k^4)^j\). On the joint space of histories and this coupling multiply by the actual-history tilt of (149), and repeat the exponential-moment argument of (157).

Therefore the expected fraction of regions with any disagreement of this color, under this tilted **single-color** coupling, is at most \(C(1+\Lambda)/r^{1/2}\). The coupling can be defined conditional on the true history by retaining the conditional law of its extra randomness given the true data of this level and earlier levels. It does not use later, finer levels.

**Combining the colors.** The extra revelations for one color need not be appropriate at a later color. We explain how to combine the bounds without retaining those revelations. At each \(k\), let \(D_k'\) be the mean relative entropy under the tilted history of its **whole current level** given all preceding levels and initial data relative to the true kernel under \(Q\). The current level means its free reduced groups, step uniforms and free tree values. The chain rule gives \(\sum_{k\ge h}D_k'\le\Lambda n_c\), including only \(k\le N\). For a color, take the conditional joint law of its true variables and its proxies in the single-color tilted coupling given only the true past through earlier colors of that level. Its proxy marginal has mean conditional relative entropy to independent uniform inputs at most \(D_k'\). Indeed one can attach this coupling to the full level by the same conditional rule given its true values under either law, then project onto the earlier colors and the proxies. Under \(Q\) the latter are conditionally independent uniforms. Dropping the nonnegative earlier-color entropy proves the bound. For the separate tree inputs one takes the true values and uses the same argument with the prior Haar coordinates.

Generate the true and proxy arrays in order using these pair kernels, each time conditioning just on the **true** past, ignoring previous proxies. This has the correct full tilted history by the chain rule. It retains all the individual mean disagreement estimates, since actual inverse inputs for this color are functions of that color and the true past. By conditional Jensen, the mean relative entropy of the next proxies given just earlier proxies and \(Z_{\rm in}\) is at most the bound given that true past, since previous proxies are ignored in this generation. Summing costs at most \(17\sum D_k'\), plus the initial entropy bounded by (149). If the tilt is only on the supplied data, all step costs are zero. Finally
\[
              \sum_{k\ge h} C(1+\Lambda) d_k^{-1/20}
                            \le d_h^{-c_0}
\]
for a sufficiently small fixed \(c_0>0\) and all sufficiently late \(h\), by geometric growth and \(\Lambda\le(\log b_h)^4\). This proves (159). \(\square\)


### Turning (159) into a bound on the exchange probabilities

**PROVED.** We prove (145) with a quantitative many-source version. Use the exact seed-coordinate formula of (120), with the new tables and (158). At this step \(Z\) still denotes the actual partial coarse pins and previous reduced groups in (117). Missing coarse links are free Haar inputs as there. Subdivide each cell of side \(\rho\) into \(K_0^4\) exchange cells, \(K_0\) a sufficiently large fixed integer as in (121). Choose their half-open grid once, repeated every \(\rho\). For a given exchange cell \(x\), the chessboard grid of side \(\rho\) in (147) can be offset to put \(x\) near the center, with rounding to a level-\((h-1)\) lattice site. For late \(h\), (158) is smaller than a tenth of an exchange cell side. Use the interior test, neighborhoods \(\mathcal N_x\) and exact conditional TV \(g_x\) of (121)–(122) at this new scale. The costs will use fixed sufficiently small thresholds. We give the choices in their order of dependence.

Take \(t_0>0\) an arbitrarily small fixed constant and \(0<u_0<t_0/100\) sufficiently small. In the costly-cell definition use threshold \(u_0\) for changes in \(L\), the exact log weight relative to the new trial. For interior \(x\), extend \(\mathcal N_x\) to \(\mathcal D_x\) including all reads for the change of \(L\) under **any replacement of the whole** \(\mathcal N_x\) input. We may use radius seven in exchange cells, with the same ten-cell interior criterion. Thus the relevant \(L\)-differences use only the data in \(\mathcal D_x\) and fixed pins there. Put \(m_x^+\) equal to the product-input probability of the union of
* the old costly-cell test, including every mixed choice in (121),
* a change by more than \(u_0\) in \(L\) on replacing the entire \(\mathcal N_x\) by fresh independent product inputs, leaving the ring \(\mathcal D_x\setminus\mathcal N_x\) unchanged.

All inputs here come from two independent product arrays in \(\mathcal D_x\). Local pin data are supplied. In particular \(m_x\le m_x^+\) for the original type of risk of (122), now at threshold \(u_0\). Write \(\Lambda_1=(\log b)^2,\ \Lambda_2=(\log b)^3\). For the local tests, using the unmodified reference with the matching pin pattern in their read neighborhoods, we claim
\[
 \left\|\mathbf1_{\{m_x^+>e^{-\Lambda_2}\}}\right\|_{\rm ch}
          \le e^{-\Lambda_2},\qquad
 \left\|\mathbf1_{\{g_x>t_0\}}\right\|_{\rm ch}
          \le e^{-\Lambda_1}.                                   \tag{161}
\]
The full forward reads in both formulas fit in a region of diameter \(<\rho/2\) by (158) and the fixed padding. These are one-copy tests of an **unconditioned** history, with the indicated values of the pins read from the sample as in (123).

**First test.** Suppose its norm is at least \(e^{-\Lambda_2}\), and form the tilt of (149). This event uses only the \(U_{h-1}\) and prescribed reduced groups of \(U_h\) in a neighborhood. On the translated cells use the event itself, copying the pin pattern by translation. On the reflected cells realize the same test on the locally reflected pair of original link fields, using its corresponding forest calculation. These choices have the required conditional expectations given the top. In detail, the full steps commute with simultaneous reflections through coarse lattice planes, including translations by multiples of the level-\((h-1)\) spacing, so the marginal law on the reflected reads is the reflected law. The functions on the original link arrays can include arbitrary deterministic computations, such as the reference tables. On the translated cells the trial partitions and orders agree by the periodicity in (158). On all other cells one may supply sufficiently many additional level-\(h\) reduced groups and tree values near those tests to recover their original links. The inverse forest needs only an extra cell of the forest in radius. This does not change any translated test's local tables or likelihood differences, since those regions are separated. This constructs **one** global pin pattern on the reference torus for the comparison. Arbitrary additional positions away from the read regions may be left unpinned. The tilt therefore depends only on the initial supplied data.

Under this tilt the joint conditional law of the true inputs given \(Z_{\rm in}\) remains the unmodified true conditional. The proxies are independent products given \(Z_{\rm in}\). For each translated cell consider the marginal of the true inputs in \(\mathcal D_x\), given those data. Its TV error \(e_x'\) from product has mean over the data and then over those translated cells at most \(d_h^{-c_0}\) by (159). The density \(f\) of this marginal against product satisfies the exact log-ratio identity
\[
       \log f(z)-\log f(z')=L(z)-L(z')
             \quad\text{if the change is inside }\mathcal N_x,   \tag{162}
\]
where the right side is evaluated using any common completion. Indeed all terms touching the change read inside \(\mathcal D_x\), so their ratio survives integration over its complement. Statements in input coordinates hold almost everywhere, sufficient for all product draws and replacements. Since \(\int|f-1|=2e_x'\), the probability under product of \(|\log f|>u_0/2\) is at most \(C_{u_0} e_x'\). For the first event defining \(m_x^+\), complete every mixed choice by the same first-copy ring, and for the second use the stated common ring. Each individual array is product-distributed. By (162) and the finite number of choices this proves \(m_x^+\le C_{u_0} e_x'\) with a fixed enlarged constant. On every translated cell the event of the tilt requires \(m_x^+>e^{-\Lambda_2}\). This contradicts \(C_{u_0}d_h^{-c_0}<e^{-\Lambda_2}\) at late \(h\), proving the first bound.

**Second test.** Suppose its norm is at least \(e^{-\Lambda_1}\). This time realize the test using the actual inverse inputs on the translated cells. Use simply the averaged functions of the top on the other cells. Use one global pattern agreeing with all the translated tests, without needing any additional pins near the others. Given all supplied data and inputs outside one translated \(\mathcal N_x\), the true conditional on that \(\mathcal N_x\) is **unchanged by the tilt**. Indeed \(g_x\) uses only the exterior of \(\mathcal N_x\) and the supplied data, and the other tests' reads, including those of the top in trial coordinates, are disjoint from it by (158). This conditional density against product on \(\mathcal N_x\) is a function \(f_x\) of the local ring and the interior inputs, obtained by normalizing the exponential of the affected terms of \(L\).

The expected fraction of translated cells with \(m_x^+>e^{-\Lambda_2}\) under this tilt is \(o_h(1)\). Under \(Q\) the probability at any specified list of \(j\) translated cells is at most \(e^{-\Lambda_2 j}\) for their simultaneous violation, by the first bound of (161) and the reference chessboard estimate. As for (157), use an exponential moment of the count with parameter \(\Lambda_2/2\) and (149). The fraction is at most \(C(\Lambda_1/\Lambda_2+e^{-\Lambda_2/2})\).

For every remaining set of local supplied data, under product inputs the ring has probability at most \(e^{-\Lambda_2/2}\) of having the following property: two independent product interiors at that ring differ in \(\log f_x\) by more than \(u_0\) with probability greater than \(e^{-\Lambda_2/2}\). This is Markov's inequality and the second test in \(m_x^+\). Call such a ring exceptional. At a nonexceptional ring there is a real number \(v_x\) such that
\[
              \Pr_{\rm product}(|\log f_x-v_x|>2u_0)
                                \le 2e^{-\Lambda_2/2}.            \tag{163}
\]
For example take a median of the product-law values of \(\log f_x\), defined by its lower quantile. An observation outside that interval differs from an independent one by more than \(u_0\) with probability at least half. On the complementary high-product-probability set the density ratio of any two values of \(f_x\) is at most \(e^{4u_0}\). Therefore if \(g_x>t_0\), the **true** conditional probability of the exceptional interior in (163) must be at least \(t_0/2\) for late \(h\). Indeed conditioning both laws on the good set costs the sum of the discarded probabilities, and their normalized TV there is at most \(e^{4u_0}-1\). Take \(u_0\) small enough for this to be less than \(t_0/4\).

Define a local event \(J_x\) when \(m_x^+\le e^{-\Lambda_2}\) by taking the exceptional ring or, at a nonexceptional ring, the exceptional interior in (163). Declare it empty for other supplied data. Under independent uniform inputs it has probability at most \(3e^{-\Lambda_2/2}\) **for every supplied data value**. On the other hand the tilted expectation of the fraction of translated cells where \(J_x\) occurs is at least \((t_0/2)(1-o_h(1))\). Use \(g_x>t_0\) at every translated cell, the unchanged conditional there, and the preceding bound on the fraction of large \(m_x^+\)'s.

These conclusions contradict (159). Indeed \(J_x\) can be tested on the proxies at cost at most \(d_h^{-c_0}\) in expected fraction. Under \(Q_{Z_{\rm in}}\otimes{\rm iid}\), conditionally on the initial data, the proxy tests are independent by their disjoint input regions. The log moment of their count with parameter \(\Lambda_2/4\) is at most \(C n_c e^{-\Lambda_2/4}\). For any probabilities \(P',P\) and bounded \(F\),
\[
                \mathbb E_{P'} F\le D(P'\|P)+\log\mathbb E_P e^F
\]
by Jensen, or nonnegativity of entropy relative to the exponential tilt. Apply this with (159) to conclude that the expected fraction on the proxies is \(O(\Lambda_1/\Lambda_2+e^{-\Lambda_2/4})\). This proves the second bound of (161).


**Conclusion of (145).** Transfer the tests (161) by (148). For a set of distinct interior exchange cells in identical positions modulo \(K_0\) in each axis, joint expectations of the \(m_x\)'s or the \(g_x\)'s are bounded by \(v^{\,j}\) on any \(j\) positions, with \(v\) as small a fixed positive constant as desired. Indeed choose \(t_0<v/2\), bound each variable by its threshold plus the indicator of excess, expand the product, and use (148) on indicator terms. Each indicator costs at most \(e^{C-\Lambda_1/16}\). The grids for those locations can be aligned by the same offset, with disjoint reads in their cells. The tests in (147) can each use a different local pin pattern, as justified in the proof of (161).

Repeat the conditional two-copy argument of (123). Retain at least the fraction \(1/K_0^4\) of matching positions in any list of exchange cells. Conditional independence across the separated neighborhoods, followed by the bound \(m_x+g_x(z)+g_x(z')\) and retention of a most numerous type, gives a joint costly-cell probability at most
\[
                       v_1^{\,j}
\]
on arbitrary \(j\) interior exchange cells, where \(v_1>0\) can be made arbitrarily small by decreasing \(v\). For specificity, the bound before the loss in the number of positions is \((3v^{1/3})^{j'}\) for the retained \(j'\). In the sign expansion (124) the incident coefficients at noncostly interior cells are bounded by \(u_0\). The incidence counts \(D,D'\) in that expansion and the geometric path count are absolute, independent of the thresholds and the level. Choose \(v_1\) so small that the costly-departure bound \(2^k v_1^{k/2}\) for a \(k\)-step path absorbs the path count with an exponential to spare. Then choose \(t_0\) accordingly and \(u_0\) so small that \((1+D)^k(2u_0)^{k/(2D')}\) does so too, respecting also the requirement after (163). This fixes all thresholds before taking the levels late.

For \(s\ge\rho\) the needed path length is at least a fixed multiple of \(K_0 s/\rho\), exactly as in (117). Thus the conditional dependence is bounded by \(C e^{-c s/\rho}\), giving (145). For \(s<\rho\) increase \(C\), since \(b_h^4\rho\le1\). Moreover, for source batches separated by \(20(1+s)\) and the common pin pattern of (142), the paths in (143) can again be taken with disjoint initial segments inside the radius \(s/2\) neighborhoods. The joint estimates above on all the departure cells together prove
\[
               \Pr\left(\bigcap_{i\in I} E_i\right)
                        \le e^{-c b_h^4 s\,|I|}\qquad(s\ge\rho).    \tag{164}
\]
All constants are uniform over the time periods and all compatible larger tori. In particular these two conclusions used no comparison of different top parameters.


### Transfer of the local signal at every time period

**PROVED.** We finish (146) by giving a period-uniform proof of (106). Use the preceding notation at \(h\), and take the packet level \(m_0=h-1\). We need \(N\ge h\). Use the parameters from the \(p\)-cube in the packet definition, with \(L=\lfloor b_{m_0}^\epsilon\rfloor\) as before. At a spatial center and time origin let \(W_i\) be either of
\[
             B_0,\qquad (B_0-\mu_0)(B_{4L}-\mu_0),
\]
with the subscript \(i\) denoting the center. Write \(w\) for the corresponding constant \(\mu_0,c_0\) in (106). The following argument is used separately for each choice. Take a group of
\(J=\lceil(\log b)^4\rceil\) centers within max-distance \(\rho/100\) of the center of a cell in (147), on a single time slice. Place them on a short segment of the first spatial axis with mutual separations at least \(c\rho/J\), rounding to the \(m_0\) grid. This is possible by \(d_{m_0}\gg J/\rho\). All their packet reads and forward cones fit there with room to spare, by the growth of the mesh. Allow a grid offset and rounding of the cell center as needed, using the same placement in subsequent comparisons.

Take as \(Y\) in this paragraph all original links and forward uniforms of the augmented law from \(N\) to \(m_0\) based at distances between \(\rho/12\) and \(\rho/8\) from the cell center. Use max-distance in physical units. The conditional means \(k_i(Y)=\mathbb E_Q(W_i\mid Y)\) are defined by the common interior kernel. Indeed the annulus separates the finite-range positive factors by (158) and the shorter forward reads, as in (95). These functions are the same on larger geometries with this period's parameters. For every fixed \(\epsilon'>0\) the event
\[
                 H_0=\mathbf1_{\{J^{-1}
                          \sum_i |k_i(Y)-w|>\epsilon'\}}
\]
satisfies, at all sufficiently late \(h\),
\[
                              \|H_0\|_{\rm ch}<e^{-\Lambda_1}.     \tag{165}
\]

To prove this suppose the norm is at least \(e^{-\Lambda_1}\). Use (149) with actual annular tests on the translated cells and averaged versions on the others. There are \(n_c/16\) translated cells, hence \(q_0=Jn_c/16\) tested centers. On these cells write \(S_i(Y)=\operatorname{sign}(k_i(Y)-w)\). Under the tilt,
\[
          \frac1{q_0}\sum_i\mathbb E_{\widehat Q}
                              [S_i(Y)(W_i-w)]>\epsilon' .          \tag{166}
\]
Here \(Y\) is the appropriate annulus at each occurrence. In fact the tilt leaves the conditional interior rule given the annulus unchanged even when all exterior data are included, since its other factors are exterior. This proves (166) by conditioning. Use the coupling (159), starting with just \(U_{m_0}\) given, and generate the annulus values by the trial with the proxy inputs \(\bar z\) in place of \(z\). Denote the resulting signs by \(\bar S_i\). By (158)–(159) this changes the left side by \(o_h(1)\), since the expanded annulus fits inside the test region of diameter \(\rho/2\) about its cell center and all quantities are bounded. Importantly the new signs are functions just of the proxies and of \(U_{m_0}\) **outside** the small packet neighborhoods. The law of these input data together with the full \(U_{m_0}\) has relative entropy at most \(C\Lambda_1 n_c\) relative to \(Q_{U_{m_0}}\otimes{\rm iid}\) by (159). We next show that the signed average tends to zero, giving the contradiction.

**Local conditional means of the packets.** Work in the \(m_0\)-mesh, writing \(b'=b_{m_0}\), \(H'=H_{m_0}\). At each tested center make a box of links \(A_i\) of radius \(4a\) in lattice units, where \(a\) is a sufficiently large fixed power of \(b'\), rounded up. Include all bonds based in the box. Use the stronger marks, namely bases of plaquettes of chord \(>t^{-2}/4\) at this level. The boxes are separated by at least \(c\rho d_{m_0}/J\), larger than any fixed power of \(b'\). Let \(a_i'\) be the conditional probability under the **unmodified** single-level law, given all links off \(A_i\), of a stronger mark within \(4a+3\) of the center. This includes every base whose plaquette can read \(A_i\). Let the geometry at \(i\) be good if the stronger marks have no nonempty subset \(X\) with
\[
                  a+\ell(X\cup\{i\})\le D |X|                    \tag{167}
\]
where \(D\) is a sufficiently large fixed polynomial in \(b'\), chosen before the power in \(a\). Use also the condition \(a_i'\le \exp(-(H')^{1/12})\).

For any actual sample satisfying these two requirements, the conditional mean under the unmodified law of \(W_i\) given all other links off \(A_i\) differs from \(w\) by \(o_h(1)\), uniformly. We justify this application of (35) with the whole exterior held fixed. Except for conditional probability \(a_i'\), there are no stronger marks within \(4a+3\). For changes in the packet cube of radius \(R_*=O(L^6)\), all marks used in the anchored gas comparison are then determined by the fixed exterior. They are a subset of those of the original sample. Condition (167) rules out the exceptional alternative in (30), with separating distance \(a\), since the packet read radius is \(o(a)\) and the chosen \(D\) can absorb the anchor adjustment. For example if \(a+\ell(X\cup\{x\})\le L_0|X|\) at a packet anchor \(x\), attaching \(i\) costs \(o(a)\), contradicting (167) for \(D\ge 2L_0\). The resulting log error is at most \(C R_*^4 e^{-c a/(1+B)}\) by the proof of (30).

The change of variables for (35) is internal to \(A_i\) and preserves conditional prior Haar. Use as its starting set no threshold marks in the radius \(4a+3\) region and chords at most \(t^{-2}/2\) in and touching the radius \(R_*\) cube. This set and its image both have conditional complements of probability at most \(a_i'\), by the inverse bound for \(\Psi\) and the stronger threshold. For all such choices the anchored estimates use only the exterior marks just discussed, or a subset of them outside the unchanged region. Thus all the errors in (36)–(37) are uniform for this conditional integration. The discarded probability times any fixed power of \(b'\) tends to zero since \(\log b'=(H')^{o(1)}\). With the remote multiplier one, the characteristic-function argument and sphere integration of (35) give the asserted conditional means.

These estimates persist if one conditions only on the outside of the **union** of the \(A_j\)'s and on any preceding boxes, at a sample meeting the stated conditions at \(i\). Indeed the argument of (155) at this one box allows arbitrary assignments within all the other boxes, taking separation \(c\rho d_{m_0}/J\) and allowing only the smaller radii of (167) in its density exclusion. The point count \(O(a^4)\) per changed region is polynomial in \(b'\), negligible against this separation even times any of the fixed powers in that proof. Only the original good geometry at \(i\) is needed to compare the conditional at \(i\). The uniform ratio estimate for the whole \(A_i\)-law allows taking any mixture over the other assignments. Proxies are independent in \(Q_{U_{m_0}}\otimes{\rm iid}\), so the same claim holds in that comparison law with all proxies given.

Under the actual tilt the expected fraction of centers failing either requirement is \(o_h(1)\). For (167) use (150), (27) with the fixed center as anchor and \(|X|\ge a/D\), choosing \(a\) much larger than \(D\). For the conditional risk use (155) and the argument of (156) on any \(j\) of the centers with good geometry. If the risks exceed the stated threshold at all those centers, the estimate (155) allows the simultaneous insertion of a stronger mark at each of them at cost at most \(\exp(j((H')^{1/12}+1))\) in the inverse probability. The probability of the actual marks in the \(j\) disjoint radius-\((4a+3)\) regions under \(Q\) is at most
\[
                         (C(1+a)^4 e^{-(H')^{1/3}})^j
\]
by the stronger threshold estimate (13) and a union bound. Here the cost of a possible mark among polynomially many in \(b'\) choices is absorbed. Thus one can use the exponential count moment with parameter \((H')^{1/6}\), and (149) gives expected fraction \(o_h(1)\). In detail the entropy term in this fraction is at most \(C\Lambda_1 n_c/((H')^{1/6}q_0)\), and the other term tends to zero by the count expansion. This proves the claim.

**Conclusion of (165).** In the joint law of \(U_{m_0}\) and the proxies under the tilt, first condition on all proxies and the links outside the union of packet boxes. All \(\bar S_i\)'s are now measurable by (158). Reveal the packet boxes in any order. The sum of the expected conditional relative entropies of these draws relative to \(Q_{U_{m_0}}\otimes{\rm iid}\) is at most \(C\Lambda_1 n_c\) by the chain rule. Thus the average of the expected conditional TVs is at most \(C\sqrt{\Lambda_1 n_c/q_0}=o_h(1)\). Here one may use \(d_{\rm TV}^2\le D/2\), obtained by projecting to an event attaining the TV and integrating the second derivative \(1/(x(1-x))\ge4\) of the binary entropy divergence in its first probability, with continuity at endpoints. Then use Cauchy–Schwarz. The conditional means in the comparison law are within \(o_h(1)\) of \(w\) except at the just-bounded fraction of centers. Boundedness on the remainder and the conditional TV estimate now show that the average with the \(\bar S_i\)'s in (166) tends to zero. This proves (165).

**Conclusion of (146).** Apply (148) to the event in (165). On every larger compatible torus the average of the expected absolute conditional deviations in its definition tends to zero as \(h\to\infty\). Indeed \(\epsilon'\) was arbitrary and the constants in (148) are uniform. Any bounded multiplier on links at physical distance at least one from the centers is exterior to the annulus, so each error against such a multiplier is bounded by the corresponding mean absolute deviation. By translation invariance in level-\(m_0\) units, we can use the same translated multiplier at every one of the \(J\) centers and average. Equivalently take the supremum over single-center remote multipliers after this bound. One can use any fixed positive distance in place of one once \(h\) is late enough. For the two-time product itself use multiplier one. The cone placements and annulus definitions commute with these translations of the true link laws. By sending the time length to infinity at the fixed spatial lengths and fixed parameters as before (106), the two assertions of (106) follow uniformly in the ground process for the remote packet tests used in (107). For example use the integer physical centers and allow remote tests at distances at least \(1/2\), since the packet widths then fit. This is all that is required in the orthonormal bit proof (107)–(108). Fixing a sufficiently late \(m_0\) there, independently of \(p\), proves (146) for all \(N\ge m_0+1\).


### The fixed-shift theorem in the full band convention

**PROVED.** For any selected \(SU(2)\) history with S, for every sufficiently late fixed \(m\) and \(N>m\), with each \(p\)-cube's own actual parameters used in its extension and \(M_i\ge p\),
\[
             \boxed{\displaystyle
     1-d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},(\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
                     \le C_m e^{C p} M_1^{-1/8}.}                 \tag{168}
\]
The same proof works for any history with the quantitative representation and step hypotheses actually used above and the stated common calendar bounds, including literal \(b_N\) where these hold.

Here are the remaining uniformity checks in applying (137). Use (145) in (87) and (114) with physical widths \(b_h^{-2}\). At all sufficiently late levels their sum is bounded and as small as desired by the minimum spacing of \(b_h\). Their half-width estimates give \(e^{-c b_h^2}\), summable even with \(d_h^4 b_h^C\), because \(d_h\le e^{C b_h}\). In more detail, take as common pins the preceding reduced groups of the same side and the original \(U_{h-1}\) in its enlarged shell. Apply (145) with the other reduced array and the other coarse observations as the distant data, as in (87). The one-site density bounds of (104) hold since only local forward factors and gauge invariance were used there. This proves the required two-shell information bound \(C_m p V_\perp\) uniformly, hence (138). For the main reverse comparison use widths \(p b_h^{-3/2}\) as in (136), with \(s=p b_h^{-3/2}/2>\rho\) eventually uniformly. By (164) the common-sign proof of (142) works with \(e^{-c p b_h^{5/2}}\), also bounded by \(e^{-c p b_h^{3/2}}\), and only its \(s\ge\rho\) version is needed. The second line there follows from (145) and domination. Insert (146) in the first line of (111) and apply (144) and the same split of the level sum. Taking \(m\) above the fixed level used in (146) proves (168).

**PROVED consequence.** In particular for every such fixed \(m\), every scheduled time period \(p\), and either order of the spatial and ultraviolet limits or a joint limit,
\[
                  \lim_{M_{\min},\,N\to\infty}
                d_{\rm TV}\big(q^{\boldsymbol M}_{p,N},(\sigma_1)_2 q^{\boldsymbol M}_{p,N}\big)
                               =1 .
\]
For iterated limits, if an inner limit is not assumed to exist, the corresponding lower and upper limits give the same final value, by (168). This is a negative result for the stated infinite-space variant. In particular spatial expansion here keeps the test on **the full spatial arrays**. Local weak convergence of bounded observations alone would not imply such a result. The shorter proof (38) already handles the order with the spatial limit first.

## Two further consequences for the cube problem

### Pressure at a period-dependent parameter

**PROVED under S.** At the actual top parameter of any scheduled \(p\)-cube, uniformly in that \(p\), in \(N\) sufficiently large and in all multiples of four \(R\ge p\),
\[
             A_{\beta_{N,p,N}}(R d_N)\le C R^3 .                 \tag{169}
\]
Here \(p\) denotes the physical period, with the corresponding schedule index understood on \(\beta\). This extends (104). In fact use (145) in its proof in place of (95). Begin at the two central slices on each of (102), using the step parameters of \(p\) throughout. Use widths \(b_h^{-2}\) in physical units as in (168), stop at a fixed large \(m\), and enlarge the fine site groups on the two sides separately as in (87). The sum of widths is as small as desired for late \(m\), independent of \(R,p,N\). The conditional entropy expenses sum to at most \(C R^3\sum_{h>m}d_h^4 b_h^C e^{-c b_h^2}\) by the single-site density argument of (104). The last noise at \(m\) gives a cost \(C_m R^3\). The Hellinger estimate of (86), the four telescoping doublings and the sum over dyadic scales in (104) prove (169). The pressure error in (148) only used (91), so this improvement is not circular.

### Which slow modes are visible at a fixed mesh?

**PROVED under S, without assuming the target.** In a common infinite-volume limit of the hierarchy, all sufficiently slow modes of the positive-time reflection construction are already present at a fixed late mesh. The statement concerns precisely the Hilbert space constructed below. In particular it does not identify that space with a separately constructed continuum theory.

Use the two successive subsequences in the paragraph before (67) on the **joint** fields of all fixed levels, disregarding levels above the cutoff before passing to the limit. The first limit is in \(N\), the second in the scheduled period. Existence on finite sets follows by compactness and diagonal selection. We can take convergence in TV on each finite array. At its finest involved level \(h\) include all the links needed by the other reads, a finite set for fixed \(h\). It has uniformly bounded and equicontinuous densities for \(N>h\) by the last noise, including when \(P\) varies. Pass also to limits of the finitely many step parameters. Convergence of each kernel in TV at these parameters is uniform in the input, since all tags have laws independent of the parameter and each noise has that uniform continuity. This proves the assertion by composition and projection, and gives the same downward conditional block rules in the joint limit. The joint law is invariant under simultaneous translations common to the included grids, and under simultaneous site reflections.

Fix a time direction. At level \(h\) use bonds with both endpoints at physical times
\[
                     t\ \ge\ a_h:=R_h+3/d_h .
\]
This convention gives the same lattice cutoff as \(b_*\) in (67) with \(m=h\). In the joint law use all levels \(h\ge m\) with \(m\) sufficiently late. Take real \(L^2\) observables of these positive half-spaces, quotient by the null space of
\[
                         [F,H]=\mathbb E[(\Theta F)H]
\]
and complete. Denote the resulting Hilbert space by \(\mathcal K\), the canonical map by \(F\mapsto [F]\), and the closed subspace generated by just level \(h\) by \(\mathcal K_h\). Positivity follows first on finitely many local reads by the fine reflection proof of (8), then by continuity since the form is bounded by the product of the \(L^2\) norms. The buffer ensures that no input of a positive read touches the reflecting plane. Conditional on \(U_h\), a local positive observable of any of the levels from \(m\) to \(h\) has a conditional mean \(F_h\) supported on the \(h\)-positive half. Indeed a read on level \(j\le h\) spends at most \(R_j-R_h\) in its cone and \(3/d_j\ge3/d_h\). The negative and positive reads have independent downward sampling randomness given \(U_h\), and their conditional means correspond by reflection. Thus \([F-F_h,F-F_h]=0\). In particular
\[
             \mathcal K_h\subseteq\mathcal K_{h+1},\qquad
             \overline{\bigcup_{h\ge m}\mathcal K_h}=\mathcal K .
\]
The same facts for \(L^2\) reads follow by approximation. This argument uses the joint conditional law only on fixed finite cones.

Translate toward positive time by \(a=1/d_m\), writing \(T_a\) for translation of observables. On \(\mathcal K\) this induces a self-adjoint contraction \(B\). Indeed \([T_a F,H]=[F,T_a H]\) by invariance. The nonnegative bounded sequence \([T_{ja}F,T_{ja}F]\) is log-convex by this identity and Cauchy–Schwarz, hence nonincreasing. This also proves that the action respects the null space. Each \(\mathcal K_h\) is reducing for \(B\), by invariance and self-adjointness. In the following statement one may use \(|B|\), so no reflection in a plane through the middle of a link is needed.

There are constants \(c,C>0\) independent of the subsequences and all late levels such that
\[
 \boxed{\displaystyle
   \left\|B\big|_{\mathcal K\ominus\mathcal K_h}\right\|
              \le \exp(-a\,\Gamma_h),\qquad
     \Gamma_h=c\,d_{h+1} b_{h+1}^{-C}\ \longrightarrow\ \infty .} \tag{170}
\]
Equivalently every spectral interval with \(-a^{-1}\log |B|<\Gamma_h\) has its entire spectral subspace inside \(\mathcal K_h\), with the convention of infinite energy at zero. The rate \(\Gamma_h\) estimates the missing subspace only.

**Proof.** We spell out the volume dependence needed from (74). For a fixed finite set \(A\) the prefactor \({\rm Vol}\) there can be replaced by \(C(|A|+1)\), with constants enlarged in the exponent. Use the anchored one-site form in the proof of (86) on the reduced groups of \(A\). Reveal these groups in order with the preceding ones pinned, keeping the whole target. Summing the mean conditional TVs bounds the joint TV by the chain rule for kernels, obtained by replacing one conditional kernel at a time with true preceding draws. The number of reduced groups is at most \(|A|\) if all nonforest bonds at a base are grouped. Independent tree variables reconstruct the original links with disjoint tree inputs at the two sets at the separations used here. For arbitrary fixed level one could also absorb all fixed local group counts into the prefactor. This estimate on fixed observed coarse sets and fixed target sets passes to the limit law by finite-array TV convergence. Indeed replacing a joint law by another at distance \(\epsilon\) changes the mean conditional TV from independence by at most \(6\epsilon\), by disintegration, contraction, and \(\int d_{\rm TV}(\mu_{X|z},\nu_{X|z})\,d\mu(z)\le2d_{\rm TV}(\mu_{X,z},\nu_{X,z})\). In applying the estimate one can require that all coarse links within a specified finite distance of the source be observed.

Take a bounded local \(F\) of the \(k\)-positive half, \(k=h+1\), and set \(F_n=T_{na}F\). Let \(L_n\) be its conditional mean given the entire \(h\)-positive half, and put \(G_n=F_n-L_n\). For all large \(n\), every unobserved coarse link has base at physical distance at least \(na/2\) from the translated support. The negative finer support of \(\Theta F_n\) is also this far. Apply the preceding conditional estimate, initially with a finite piece of the positive coarse half containing the required neighborhood and with its reflection among the unobserved links. Test the resulting conditional covariance of \(F_n\) with \(\Theta G_n\), using the corresponding finite conditional means in \(G_n\). Both factors are uniformly bounded. Increasing the piece to the full half gives \(L^2\) convergence of the conditional means by orthogonal projection onto increasing subspaces. It follows that
\[
  0\le [G_n,G_n]\le C_F
                      \exp(-c b_k^{-C} d_k na).
\]
This passage uses finite pieces first for each \(n\), with the bounding constant independent of \(n\). In particular no limit of a bound growing with \(P\) was taken. The same passage handles nonlocal \(\Theta L_n\) on the negative side by the finite approximations.

Since \([L_n]\in\mathcal K_h\), for the orthogonal projection \(Q_h\) onto \(\mathcal K_h^\perp\) this shows
\[
           \|B^n Q_h[F]\|^2
                  \le C_F\exp(-c b_k^{-C} d_k na).
\]
By the spectral theorem the spectral measure of this vector \(Q_h[F]\) vanishes on \(\{|B|>\exp(-c b_k^{-C} d_k a/2)\}\). Otherwise some closed subinterval strictly above that threshold in absolute value has positive mass and violates the power bound. These vectors span a dense subspace of \(\mathcal K_k\ominus\mathcal K_h\). The estimates on successive orthogonal differences combine by the nesting and reduction. Finally \(d_k b_k^{-C}\) is increasing for all sufficiently late \(k\) by the calendar. Decreasing \(c\) proves (170). \(\square\)

**PROVED consequences.** For each axis \(i\), the invariant variables of the joint law under translation by \(1/d_m\) in that axis can already be represented as functions of just \(U_m\), without any target assumption. To see this, an invariant \(L^2\) function can be represented in the positive half by translating its finite approximants into that half. Reflection fixes it, by applying positivity to its difference with its reflection, exactly as for (73). Thus its image is isometric and fixed by \(B\). Conversely the eigenspace at 1 of \(B\) is the closure of the images of these invariant variables, by taking Cesàro means of the positive translates of a dense set, which converge already in \(L^2\). By (170) the eigenspace is inside \(\mathcal K_m\). Taking the same means on \(\mathcal K_m\) gives a dense set in that eigenspace from invariant functions of \(U_m\) alone. The isometry on the invariant subspace gives the assertion in the original probability space. This reasoning works separately in each direction.

If the cube assertion holds at this \(m\), the invariant sigma-fields for all the directions therefore coincide by (67). Write \(\Pi\) also for the joint projection onto this common space. For any real \(L^2\) functions \(F,H\) on the joint buffered half-spaces and integer \(j\ge0\),
\[
 \boxed{\begin{split}
 &\big|\Pi[(T_{2ja}F)\,\Theta H]-(\Pi F)(\Pi H)\big|\\
 &\hspace{8mm}\le
  e^{-2ja\min(8\kappa/3,\,\Gamma_m)}
     \sqrt{\Pi[(F-\Pi F)^2]\,\Pi[(H-\Pi H)^2]} .
 \end{split}}                                                    \tag{171}
\]
Indeed on \(\mathcal K_m\) orthogonal to the invariant subspace, (73) gives the spectral bound \(|B|\le e^{-8\kappa a/3}\) by the same power argument as for (170), using the centered dense set. On the remaining orthogonal differences use (170). This proves the diagonal estimate for the expectation using \([F,F]\le \mathbb E F^2\). Multiplying by the square root of a bounded nonnegative invariant test and polarizing as in (73) gives (171). In particular in this hierarchy a sequence of arbitrarily slow noninvariant positive-time modes cannot be confined to successively finer meshes. Neither (170) nor (171) gives a decay estimate for the noninvariant subspace of \(\mathcal K_m\) without an infrared input.

## A single rectangular test and a single cubical test

### More than half of one trace

**PROVED.** The four probes (103) can be replaced by **one** at a larger, fixed aspect ratio, with much more latitude on the accuracy. The proof works also for the center-sensitive partition function (61). Write \(Z_*\) for either \(Z\) or \(\mathfrak Z\), \(f_*\) for the corresponding normalized log, and \(p_i^*,\Delta_*\) for the logarithmic differences defined by that choice. The facts used are positive trace powers in each direction and permutation symmetry of lengths. For \(\mathfrak Z\) the latter follows directly by permuting the complementary pairings in the Pfaffian.

Fix any \(0<\xi<1/2\). There is an integer \(k_\xi\) such that for any integer \(k\ge k_\xi\), \(t\ge4\), \(L=kt\), the following holds. Use time length \(t\) and the **three other lengths all equal to \(L\)**, in fine steps, and let \(\lambda_*\) be the largest eigenvalue of the transfer giving \(Z_*\) in that direction. Then
\[
 \boxed{\displaystyle
  \frac{\lambda_*^t}{Z_*(t,L,L,L)}\ge\frac12+\xi
       \quad\Longrightarrow\quad
          \Delta_*(L)\le C_\xi e^{-c_\xi k}.}                    \tag{172}
\]
The constants do not depend on the transfer, \(t\), or the coupling. In particular the right side can be made smaller than the threshold of (4) by the choice of \(k_\xi\). One need not compute the eigenvalue to use this. For example the ratio \(Z_*(2t,L,L,L)/Z_*(t,L,L,L)^2\) is a lower bound for the displayed weight.

**Proof.** Use \(s_r\) for the sum of all other \(r\)-th powers divided by the leading one, including other possible copies of that leading eigenvalue. At the three transverse lengths in (172),
\[
       \log(1+s_t)\le H:=-\log(1/2+\xi)<\log 2 .
\]
Choose a small fixed \(0<\gamma<1\) with \((1+\gamma)^3 H<\log2\). Put \(u=\lfloor(1+\gamma)L\rfloor\), and take \(k\) sufficiently large that \(u\ge(1+\gamma/2)L\). Let
\[
             B(\boldsymbol y)=L^4[f_*(L\mathbf1)-f_*(\boldsymbol y)] .
\]
It is nonnegative above the \(L\)-cube in componentwise order.

First grow from \(L\mathbf1\) to \(u\mathbf1\) in four steps, one side at a time. Suppose at some step \(B(\boldsymbol y)\le1\), put \(A\) equal to the product of the three other lengths, and use \(s\) now for the transfer with **these** transverse lengths. Shorten the side to be grown from \(L\) to \(t\) and denote the shortened box by \(\boldsymbol z\). By monotonicity and (172)'s hypothesis,
\[
 \begin{split}
 (1-1/k)\log(1+s_t)
  &\le\log(1+s_t)-k^{-1}\log(1+s_L)
    =tA[f_*(\boldsymbol z)-f_*(\boldsymbol y)]\\
  &\le tA[f_*(t,L,L,L)-f_*(L\mathbf1)+B(\boldsymbol y)/L^4]\\
  &\le (1+\gamma)^3(H+1/k).
 \end{split}                                                     \tag{173}
\]
For the last inequality take the difference on the original transverse geometry, where it is at most \(H/(tL^3)\). For all sufficiently large \(k\), (173) puts \(s_t\) below a fixed \(q_\xi<1\). Thus \(s_L\le s_t^k\le q_\xi^k\). The increase of \(B\) on growing this side is bounded by \((L^4/(LA))\log(1+s_L)\le q_\xi^k\), by dropping the excited term of the longer box. Starting with \(B=0\), this both proves the bound \(B\le1\) inductively and gives \(B(u\mathbf1)\le4 q_\xi^k\).

To finish, grow each of the four sides from \(u\) to \(2L\). At any step compare first to the current box with that side reduced to \(L\), where \(f_*\le f_*(L\mathbf1)\). The same comparison as before gives
\[
                 (1-L/u)\log(1+s_L)\le (LA/L^4)B(\boldsymbol y)
                                                \le 8 B(\boldsymbol y).
\]
The new increase of \(B\) is bounded by \((L^4/(uA))\log(1+s_u)\le C_\gamma B(\boldsymbol y)\), since \(1-L/u\) is bounded below. Only four such steps are needed. Using \(\Delta_*(L)=16 B(2L\mathbf1)\) proves (172). This argument explains the role of strict majority. It gives a contraction by a high power even after a small **transverse** enlargement. A trace estimate at fixed transverse lengths alone would not generally provide this enlargement. \(\square\)

**PROVED scope.** With \(Z_*=\mathfrak Z\), suppose for an unbounded set of target periods, for every sufficiently large \(N\) at each of them, the majority in (172) holds with some \(k\ge k_\xi,\ 4\le t,\ kt\le M d_N\), at the actual top coupling. Here \(M,\xi\) are fixed. This implies the requested half-shift estimate by the proof of (62), using (4) directly after (172). The restriction \(L\ge1024\) in (62) was for the larger threshold there. The same implication for \(Z\) uses just (4). Conversely if (54), respectively (62), holds with a given \(M\), then either corresponding majority test holds at every **fixed** aspect \(k\) and all sufficiently large fixed physical \(t/d_N\), by the dyadic interpolation already proved. For instance bound \(p_i^*\) by comparing the cube just below \(t\) in the dyadic sequence to the cube just above \(\max(2t,kt)\). There are at most a fixed number of intervening doublings and the volume ratios are bounded in terms of \(k\). The resulting bound is \(C_k\exp(-c_k t/(M d_N))\), and the leading weight is at least \(\exp(-p_i^*)\). This proves equivalence in the bounded physical size quantifiers, separately for the two choices of partition function. **GUESSED input, unproved.** I have not established the majority in (172) at those sizes.

### One observation of ordinary dependence

**PROVED under S with a fixed matched reference, including the literal calendar.** Write \(d_{\rm ind}(r,k;m,N)\) for the TV of the two **blocked** slabs from the product of their actual marginals, on the rectangle of physical lengths
\((r,kr,kr,kr)\), time first, \(r\ge P_0\) a multiple of four. Use half-width \(r/16\) and the step parameters of the reference as for (103). Fix **any**
\[
                          0<\varepsilon<1-1/\sqrt2.
\]
For a sufficiently large fixed integer \(k\), depending only on this \(\varepsilon\), the following test would imply the target:
\[
       \boxed{\displaystyle
            \limsup_N d_{\rm ind}(r,k;m,N)\le\varepsilon
                   \quad\text{at one fixed }r,\ m .}              \tag{174}
\]
Here \(m\) must be sufficiently late depending on the reference data, \(k,\varepsilon\). It can be chosen **independently of \(r\)**. Conversely if (54) holds in the matched sequence with a fixed \(M\), (174) holds for all sufficiently large fixed \(r\) and all sufficiently late \(m\). In particular the problem of attaining this test is equivalent to attaining the ordinary sufficient seed. There is no claimed equivalence of ordinary independence and the shift question.

Indeed reconstruct the two central raw slices as in (97), now using (117) with widths \(r d_h^{-1/6}\) at \(h>m\). Their sum fits in the prescribed slabs for late \(m\). At each sequential draw the available separation is at least half this width, and (117) applies to all the unobserved coarse data and distant fine groups as in (87). The mean TV is bounded by \(C\exp(-c r d_h^{1/6})\), with the possible tree operations contained in the other half of the width. The sum of the costs over both arrays and the steps is at most
\[
                 C k^3 r^4\sum_{h>m} d_h^4 e^{-c r d_h^{1/6}}=o_m(1)
\]
uniformly over \(r\ge P_0\) for fixed \(k\). Using just (97) with \(m\) allowed to depend on \(r\) would suffice for the basic implication. The Hellinger bound of (98) shows that at \(t=r d_N\) the leading fraction is at least \((1-d_{\rm ind}-o_m(1))^2\). Under (174) this is eventually at least \(1/2+\xi\) for a fixed \(\xi>0\) depending just on the chosen \(\varepsilon\). Choose \(k\ge k_\xi\) of (172). Its conclusion proves (4) with \(M=kr\). The converse follows from the ordinary ground-state replacement proof after (103) with the stated fixed aspect ratio, using the same interpolation as after (173).

**GUESSED input, unproved.** In (174) the observable law is determined by the forward construction alone. No inserted twists, noise deconvolutions or estimates uniform over pin values are involved in the proposed observation. The missing estimate is the upper bound (174) itself.

### A polynomial trigger on one equal-sided box

**PROVED with the same reference assumption.** One can use the exact geometry of the question if one has a stronger accuracy than in (174). Let \(R\) be any sufficiently large integer multiple of four, \(n=R d_N\), and take either partition function as in (172). Denote the ratio of the rest of its power trace to its leading summand on the \(n\)-cube by \(s_n^*\). There is a constant \(C\) independent of \(R,N\) such that, eventually in \(N\) for each \(R\),
\[
          \boxed{\displaystyle
                 \Delta_*(n)
                   \le C R^9\,(s_n^*)^{1-2/R^3}
                   \qquad\text{if }s_n^*\le1 .}                 \tag{175}
\]
The only required prior pressure information is (104) at a physical side between \(R/4\) and \(R/2\). Thus (175) also holds under (169) in its range with the tested side at least four times the side used as reference. It does not assume that the pressure is close to its bulk value to order \(R^{-4}\).

To prove this, at the original transverse lengths use \(s_j^*\) also at time \(j\). By (64) the limiting bulk normalized log for the signed partition function equals that for the ordinary one, and its normalized log differs by at most \((\log 8)/{\rm Vol}\). Monotonicity and (104) at \(R_0=4\lfloor R/8\rfloor\) give
\[
        \log(1+s_{n/2}^*)\le p_{\rm time}^*(n/2,n,n,n)
                  \le n^4 (f_*(R_0 d_N\mathbf1)-f_{\beta,\infty})
                  \le C R^3 .
\]
Put \(v=\lfloor n/R^3\rfloor,\ u=n-v\). Then \(n/(2R^3)\le v\le n/R^3\) eventually. By Hölder on the other eigenvalues,
\[
  s_u^*\le (s_n^*)^{1-2v/n}(s_{n/2}^*)^{2v/n}
                        \le C(s_n^*)^{1-2/R^3}=:D .
\]
In particular \(n^4[f_*(u,n,n,n)-f_*(n\mathbf1)]\le 2D\).

Grow the four sides from \(n\) to \(2n\) successively. Write \(B=n^4[f_*(n\mathbf1)-f_*(\boldsymbol y)]\) at the current box. The first increase is at most \(s_n^*\). At any subsequent step use \(s'_j\) for the current transverse lengths, with product \(A\). Compare the current side of length \(n\) to length \(u\). As in (173), by monotonicity in the other three lengths,
\[
                (v/n)\log(1+s'_u)\le (uA/n^4)(2D+B) .
\]
The increase of \(B\) is at most \((n^4/(nA))\log(1+s'_n)\le (u/v)(2D+B)\). Thus there are just **three** costs of order \(R^3\) after the first step. Multiplying the final \(B\) by 16 gives (175).

**PROVED consequence.** At the literal common top, with the represented data at one fixed reference, choose a sufficiently late **fixed** \(m\) as in (174). For positive constants \(c_*,R_*\) depending only on this choice and the reference, the one-cube test
\[
       \boxed{\displaystyle
       \limsup_N d_{\rm ind}(R,1;m,N)\le c_* R^{-9}
              \quad\text{for a single } R\ge R_*}                \tag{176}
\]
suffices for exponential forgetting at every fixed mesh. Indeed at this \(m\) the reconstruction error estimated before (175) for \(k=1\) is at most \(C_m e^{-c_m R}\), by geometric summation. Increase \(R_*\) after choosing \(c_*\). By (98) the ordinary \(s_n^*\) is then bounded eventually by \(C'c_* R^{-9}\). The right side of (175) is at most \(C'' c_*^{1/2}\) for \(c_*\le1\), \(R\) large, since \(R^{18/R^3}\) is bounded. Choose \(c_*\) small enough for (4). The argument after (103) gives the converse from the ordinary seed at every sufficiently large fixed \(R\), even with an exponential in place of \(R^{-9}\). All tests here use the fixed-reference kernel parameters when testing an auxiliary box. With actual period-specific step parameters and a common top one may instead use the uniform comparison in the proof of (136), or (145) with widths \(R b_h^{-3/2}\), on the scheduled test cubes. The same reconstruction error \(C_m e^{-c_m R}\) follows in the latter case since \(b_h^4 b_h^{-3/2}=b_h^{5/2}\) and \(d_h\le e^{C b_h}\). The pressure input for (175) still uses the common top.

**GUESSED input, unproved.** In particular \(\liminf_{R\to\infty} R^9\limsup_N d_{\rm ind}(R,1;m,N)=0\) would be more than sufficient, with \(R\) restricted to the scheduled periods if desired. A small value of the TV under the relative shift alone cannot be substituted for the left side of (176) by this proof. The Hellinger step uses the product of marginals.

## One test which ignores the center labels

**PROVED.** There is a way to let the two slabs retain even perfectly shared information about a center label. On the same wide rectangle as for (174), mark a spatial seam in each of the three directions. On the second slab apply the three operations \(C_j\) of (63) with independent fair bits, without revealing the bits. That is, independently in each direction multiply the wrapping spatial bonds there by a common central sign. For a law \(q\) on the two arrays put
\[
      q^{\rm av}=\frac18\sum_{\alpha\in\mathbb F_2^3}(C^\alpha)_2 q,
             \qquad
      d_{\rm av}(q)=d_{\rm TV}(q^{\rm av},q_A\otimes q_B).         \tag{177}
\]
Here the one-slab marginals are center invariant. This is a proposed **test on a different fixed box**, used to bound the original discrepancy. No step of the target experiment requires a change of the data.

Choose any fixed \(0<\epsilon<1\) so small that
\[
          v=\frac{(1-\epsilon)^2}{8}>\frac19,
            \qquad (1+\sqrt2)\sqrt{\epsilon/v}<1.                 \tag{178}
\]
Such \(\epsilon\) exist by continuity at zero. I first prove a purely Wilson statement. Take the rectangle \((t,L,L,L)\) in lattice steps, \(t\ge4\) even and \(L\ge4\). Let \(q^0\) be its two **raw central spatial slice** law. There is an absolute \(K_\epsilon\) such that at any coupling \(\beta>0\)
\[
 \boxed{\displaystyle
   L/t\ge K_\epsilon,\quad d_{\rm av}(q^0)\le\epsilon
        \quad\Longrightarrow\quad
     \min\{\Delta_\beta(L),\,\Delta_{\mathfrak Z_\beta}(L)\}
                                          \le 1/40 .}            \tag{179}
\]
The notation on the right means the two differences in (54) and (62). The threshold in (179) could be replaced by any fixed positive number, changing \(K_\epsilon\). I do not have a numerical bound for \(K_\epsilon\).

### What the center-averaged measurement forces on the eigenstates

**PROVED.** On the original transverse geometry let \(T\) be ordinary time transfer, and write \(\psi_j\) for a real orthonormal eigenbasis on its positive spectrum, including multiplicities and diagonalizing all three \(C_i\). Denote the characters by \(E_j\subseteq\{1,2,3\}\), with the indices here referring to the spatial axes. Let \(w_j=\lambda_j^t/Z(t)\) and \(p(x)=T^t(x,x)/Z(t)\). The ground state has \(E_0=\varnothing\). By Hellinger comparison,
\[
 \begin{split}
  1-d_{\rm av}(q^0)
   &\le\int\sqrt{(q^0)^{\rm av}(x,y)\,p(x)p(y)}\,dx\,dy\\
   &\le\sqrt8\,\frac{\langle\sqrt p,T^{t/2}\sqrt p\rangle}
                                      {\sqrt{Z(t)}}\le\sqrt{8w_0}.
 \end{split}
\]
Indeed the square root of the sum of eight squared entries \(T^{t/2}(x,C^\alpha y)\) is at most their sum by nonnegativity, and the terms give identical integrals. In particular
\[
                         Z(t)/\lambda_0^t\le 1/v<9.                \tag{180}
\]

For every real center-invariant \(F\), \(|F|\le1\), write \(F_c=F-\int Fp\), also denoting its multiplication operator by \(F_c\). With \(d_{\rm av}(q^0)\le\epsilon\),
\[
            \sum_{i,j}\sqrt{w_iw_j}\,
                   |\langle\psi_i,F_c\psi_j\rangle|^2
              = \operatorname{Cov}_{q^0}(F(X),F(X'))
              \le 2\epsilon .                                    \tag{181}
\]
This follows by the spectral theorem on the two powers \(T^{t/2}\). The covariance is the change in the expectation of \(F(X)F(X')\) from the product to the averaged law. In particular
\[
    \|\psi_i^2-p\|_1\le\sqrt{2\epsilon/w_i},\qquad
    \int|\psi_i\psi_j|\le\sqrt{\epsilon/\sqrt{w_i w_j}}
                     \quad(i\ne j,\ E_i=E_j).
\]
Use the signs of \(\psi_i^2-p\) and of \(\psi_i\psi_j\), both invariant in the required cases, retaining both ordered off-diagonal terms for the second estimate. But the overlap on the left in the second estimate is at least
\(1-\tfrac12\|\psi_i^2-\psi_j^2\|_1\), by comparison to the pointwise minimum. By (178), two different indices of the same character cannot both have weights at least \(v-o(1)\) along a sequence. This uses the test on whole slices, including observables constructed from the very eigenstates being compared.

### The possible characters at a bounded fraction of the long side

**PROVED.** Suppose (179) fails along a sequence with \(L/t\to\infty\), allowing different \(\beta\) each time. In this proof the variable \(x>0\) denotes a dimensionless **time length ratio**. Normalize every partition function on a rectangle of volume \(V\) by dividing by
\(\lambda_0^{V/L^3}\), with the same \(\lambda_0\) of the original transverse geometry at this member of the sequence. This simply rescales each transfer by a positive constant for fixed other lengths. It preserves the positive trace powers, comparisons and all the purity differences. Use normalized values until the end of the contradiction.

By (180), the numbers \(z_j=(\lambda_j/\lambda_0)^t\), in decreasing order, sum to at most \(1/v<9\). In particular \(z_j\le(9v)^{-1}<1\) after the first eight positions. At times \(r\) with \(r/L\to x>0\), the whole tail after those positions tends to zero, since
\(\sum_{j\ge8} z_j^{r/t}\le v^{-1}(9v)^{1-r/t}\). The same is true with any temporal seam signs inserted. Pass to limits of \(z_j^{L/t}\) for the first eight positions and to fixed characters there, padding by zeros if necessary. At a position with positive limit, \(z_j\to1\), so its weight at \(t\) is at least \(v-o(1)\). By (181) there is at most one such position per character. The trivial character occurs, with limit one.

Let \(\mathcal D\) be the surviving characters and \(r_E\in(0,1]\) their limiting powers at \(L\). For a temporal twist vector \(\alpha\), the normalized limit at time \(xL\) is therefore
\[
             F_\alpha(x)=\sum_{E\in\mathcal D}
                           (-1)^{\alpha\cdot E}r_E^x .            \tag{182}
\]
The statement includes any rounding of the time lengths with the specified limiting ratio. Each function is analytic at zero by this formula, although we took the limit only at positive arguments. Write \(C(x)=F_0(x)\).

For fixed \(\alpha\), \(F_\alpha(x)\) is nonnegative, and deleting any of the temporal twist edges can only increase it. Indeed use (63) with the corresponding **spatial endpoint** of that edge as time to remove all edges incident to it, here just that edge. These inequalities extend to \(x=0\) by continuity. The sum of \(F_\alpha(0)\) over all \(\alpha\) is eight by the trivial character. For any \(E\in\mathcal D\) the signed sum with \((-1)^{\alpha\cdot E}\) is also eight. Hence \(F_\alpha(0)=0\) whenever \(\alpha\cdot E=1\). If \(\mathcal D\) contains a nontrivial character, at least one single-edge value at zero vanishes. Spatial permutation symmetry makes all three vanish. Deletion then shows all nonempty twist values vanish at zero. Thus \(F_0(0)=8\), and all eight characters survive. This proves the dichotomy of the **number** of characters.

### A transverse power bound forbids an intermediate splitting

**PROVED.** In the eight-character case each single-edge function in (182) is in fact identically zero. This is the key extra step. The comparison at zero alone would not give it.

Take one temporal edge, joining time to spatial axis 1, and write \(D(x)\) for its function. If it is not identically zero, it vanishes at zero to some finite order \(b\ge1\). Enlarge the length of spatial axis 2 to \(\lfloor y L\rfloor\), where \(y>1\) is close enough to one that
\[
                                (1/v)^y<9 .
\]
Use the **same volume normalization** as before. Denote by \(C_y(x),D_y(x)\) the two normalized limits for no edge and this single edge. They exist after subselection, simultaneously at all positive \(x\), as we verify next. Along the enlarged axis each of the two values on the original volume was a positive power trace, even with the edge, since it is a purely spatial twist for this transfer. The power-norm inequality therefore gives
\[
               0\le C_y(x)\le C(x)^y,\qquad
               0\le D_y(x)\le D(x)^y .                            \tag{183}
\]
Already at time \(t\), the enlarged untwisted trace is at most \((1/v)^{\lfloor yL\rfloor/L}\) by the same comparison.

For the latter trace in temporal transfer, write \(\widehat\lambda_j\) for its eigenvalues including the volume normalization. All \(\widehat\lambda_j^L\) are bounded, since the trace at \(L\) is bounded by the transverse power comparison. The bound at \(t\) gives a geometric tail bound after the first eight positions for powers at any positive \(xL\), precisely as for (182), using a constant strictly less than 9. Thus after subselection \(C_y(x)\) is a sum of at most eight powers \(r_j(y)^x\), with \(r_j(y)>0\) bounded above uniformly for \(y\) near one. The edge function \(D_y(x)\) is the same sum with signs by temporal transfer. This proves the assertion about limits, including (183). We can make the subselection diagonally for a sequence \(y_l\downarrow1\), \(y_l>1\).

For each fixed \(x\ge1\) these limiting functions at \(y_l\) converge to the original \(C(x),D(x)\). To check the boundary continuity, take time length \(\lceil xL\rceil\) and vary the enlarged side. At side \(\lfloor L/2\rfloor\) the untwisted normalized trace stays bounded by a constant depending only on \(x\). Indeed at time \(L\) this follows by exchanging the shortened and time axes and using (180), since \(\lfloor L/2\rfloor\ge t\) eventually. Then apply the power comparison in time. The twisted value is bounded by the untwisted one. In the transfer with side 2 varying, the sums of the \(\lfloor L/2\rfloor\)-th powers of the nonnegative normalized eigenvalues \(\mu_j\) are thus bounded. For the trace at side \(zL\), \(1\le z\le2\), the terms are \((\mu_j^L)^z\). Their differences from the terms at \(z=1\) are bounded by
\[
                  C_x |z-1|\mu_j^{\lfloor L/2\rfloor}.
\]
For \(\mu_j^L\le1\) use the boundedness of \(u^{1/2}|\log u|\) on \(0<u\le1\), and for \(\mu_j^L>1\) use the uniform upper bound on this power from the shorter trace. The zero terms cause no problem. Summing proves the asserted continuity.

Pass along \(l\) to fixed signs and limits of the at most eight \(r_j(y_l)\), using zero padding. For \(x\ge1\) the resulting sum of positive powers equals \(C(x)\). Finite sums of positive bases to the power \(x\) determine the multiset of nonzero bases with multiplicities. Divide by the largest power and let \(x\to\infty\) to find its multiplicity, then subtract and repeat. Since \(C\) has eight nonzero bases counted with multiplicity, all eight limits are strictly positive. In particular the signed sums converge with **all derivatives at zero** to the signed sum on the limiting bases. This last sum agrees with \(D\) for \(x\ge1\), hence everywhere by the same uniqueness of finite exponential sums. Yet \(0\le D_{y_l}(x)\le D(x)^{y_l}=O_l(x^{b y_l})\) as \(x\downarrow0\). For each \(l\) its derivative of order \(b\) at zero must vanish since \(b y_l>b\). This contradicts the definition of \(b\). The claimed absence of a splitting follows.

### Conclusion of (179)

**PROVED.** In the one-character case the normalized untwisted trace tends to one at every fixed positive time ratio \(x\). Its leading weight thus tends to one. In the eight-character case all single temporal edges vanish in the limit just proved. At the **cube**, by symmetry of all axes, the same is true for single spatial edges. Every nonempty \(Z(B)\) is bounded by the weight for any one of its edges, by removing all other vertices' incident twists as in (64). Thus every nonempty twist tends to zero there. The vanishing persists for all fixed \(0<x<1\) at time \(xL\). To see this, retain any spatial edges and remove the temporal ones first if there is a spatial edge. The purely spatial twist gives a positive temporal trace, bounded at \(t\) by (180), and tending to zero at \(L\). Interpolate its powers by Hölder between those two lengths. For twists with only temporal edges use (183)'s conclusion for the single-edge function and deletion.

In particular (182) gives \(F_\alpha(x)=0\) for \(\alpha\ne0\) at these \(x\). Inverting the array gives \(r_E^x=C(x)/8\) for every \(E\). The trivial one equals one, hence \(C(x)=8\). Formula (61) now gives a normalized signed trace tending to one. It includes the ordinary trivial-character ground state of weight one before normalization to probabilities. The leading fraction of the signed trace therefore tends to one as well.

In either case use (172) with any fixed \(0<\xi<1/2\), taking a small fixed \(x>0\), \(t'=\lfloor xL\rfloor\) and \(k=L/t'\). The proof of (172) uses no integrality of the ratio \(k\), only integer side lengths. Make \(1/x\) sufficiently large and \(t'\ge4\) eventually. This forces the corresponding defect at \(L\) below the fixed positive threshold, a contradiction. This proves (179). \(\square\)

### The test at a fixed observation level

**PROVED under S with the matched reference of (174).** In particular take the literal common top and use the step parameters of the fixed reference on auxiliary geometries. Fix any \(\epsilon'<\epsilon\) positive with \(\epsilon\) as in (178). For any sufficiently large **fixed** integer \(k\), the following test implies the original cube assertion:
\[
 \boxed{\displaystyle
      \limsup_{N\to\infty} d_{\rm av}
                (q^{(kr,kr,kr)}_{r,N})\le\epsilon'
       \quad\text{for one fixed multiple of four }r\ge P_0
                   \text{ and one sufficiently late fixed }m .} \tag{184}
\]
As in (174), the required lateness can depend on \(k,\epsilon-\epsilon'\) and the reference parameters, independently of \(r\). Conversely, if at each sufficiently large cutoff **either** of the bounded-size seeds (54), (62) holds, with a common size bound, then (184) holds at any such fixed aspect ratio for all sufficiently large fixed \(r\) and sufficiently late \(m\). The choice between the two seeds can depend on the cutoff.

First, the joint law of a step commutes with the simultaneous center operations, defined on all times. Lift the operation to the lattice cover, placing the seam just before coordinate zero. There it is the gauge with central value
\[
              \prod_{i=1}^3(-1)^{\alpha_i\lfloor x_i/n_i\rfloor}
\]
at a lifted site \(x\), where \(n_i\) are the fine periods. On projected links the effect is exactly a sign on crossings, and on embedded centers its ratio gives the corresponding coarse crossing sign. Every patch sees the lifted ordinary gauge. With center normalization the frames therefore transform with the two endpoint gauges by the argument of (75), also on the fallback. The two connector factors and the straight transport telescope. The scores, branch choices and tag weights are unchanged, and multiplying the output and predictor by the same sign preserves the translated noise. One may choose lifts separately in each patch since changing a lift multiplies the gauge by a common central constant. This proves equivariance of the full joint step with its shared frame choices. At the Wilson level every plaquette is unchanged by the operation.

Consequently the reconstruction in (174) intertwines the center operations separately on the two sides. Indeed its step conditionals are the true ones given their own earlier window, and the conditional versions may be averaged over the finite group or obtained by taking equivariant density ratios. The observation-to-slice kernels also preserve the true marginals. By contraction and averaging over the eight transformations of the second slab, the resulting raw value in (177) is at most the tested value plus the same reconstruction error as in (174). Apply (179) at \(t=r d_N,\ L=k r d_N\), taking \(k\ge K_\epsilon\), \(m\) sufficiently late and then \(N\) sufficiently large. Both seeds yield the target, using the smaller of the two uniform rates and the larger onset. This proves the sufficient direction.

**PROVED, reverse implication from the two seeds.** For the ordinary seed use the proof after (103) and contraction. For the signed one we detail why the surviving ordinary characters are harmless for (177) as well as for the half-shift. Work in the original transverse lengths \(kr d_N\), with time \(n=r d_N\). Write \(a=n/2\). At lengths \(a,2a\) the arguments (65)–(66) and the auxiliary sums \(U_E\) apply with error \(\zeta=C_k e^{-c_k r}\). Indeed all boxes and their doubles fit into a bounded number of dyadic intervals at this fixed aspect. Normalize time transfer by dividing by its ordinary \(\lambda_0\). On both boxes the signed power trace is \(1+O(\zeta)\), since in the trivial ordinary sector its largest eigenvalue carries fraction \(1-O(\zeta)\). That eigenvalue must be the ordinary ground eigenvalue by simplicity and positivity.

For each \(E\), in the ordinary character at time \(a\) either the entire normalized power trace is \(O(\zeta)\), or there is one real unit eigenvector \(\psi_E\) with eigenvalue \(\sigma_E\) satisfying \(\sigma_E^a=1-O(\zeta)\) and the rest of that trace is \(O(\zeta)\). This follows from the majority of the auxiliary sum \(U_E\) proved after (66). The second alternative includes \(E=\varnothing\) with \(\psi_\varnothing=\psi_0\). Put \(D\) equal to the set in the second alternative. The ordinary trace at \(n\) is \(|D|+O(\zeta)\).

For \(E\in D\),
\[
                        \||\psi_E|-\psi_0\|_2\le C\sqrt{\zeta}.   \tag{185}
\]
In fact the absolute value belongs to the trivial character and its Rayleigh quotient against the normalized \(a\)-th power is at least \(\sigma_E^a\), by the nonnegative kernel. The norm of that power on the trivial sector orthogonal to \(\psi_0\) is \(O(\zeta)\), by its remaining trace. Therefore the squared projection on \(\psi_0\) is at least \(1-O(\zeta)\), with nonnegative inner product. This proves (185).

Use the raw windows containing the two full observation cones, with width \(h\) and gaps \(g=(n-2h)/2\) as in (2), so \(h\le a,\ 2g\ge a\) for large \(r\). For normalized transfer \(P=T/\lambda_0\) replace both gap kernels by
\[
                       \sum_{E\in D}\sigma_E^g
                                      |\psi_E\rangle\langle\psi_E|.
\]
Each difference has Hilbert–Schmidt norm \(O(\sqrt\zeta)\), since \(2g\ge a\). The exact and replacement gap norms are bounded, and \(\|P^h\|_{\rm op}=1\). The integrated \(L^1\) error of replacing both is \(O(\sqrt\zeta)\). Indeed for each term after telescoping take pointwise absolute values on the gap kernels. The resulting integral is the trace pairing of their compositions with the two \(P^h\)'s. Hilbert–Schmidt Cauchy–Schwarz bounds it by the product of the two gap norms, unchanged by pointwise absolute value. This works even though a replacement kernel may take both signs.

Averaging the second window by the center kills the terms of different characters at its two ends. The resulting unnormalized measure up to this error is
\[
                   \sum_{E\in D}\sigma_E^{2g} W_E\otimes W_E .
\]
Here \(W_E\) is the possibly signed single-window path measure for \(P^h\) with \(\psi_E\) at both endpoints. Its total mass is \(\sigma_E^h\ge1-O(\zeta)\). Its total variation norm is at most one by Cauchy–Schwarz with \(|\psi_E|\) in place of \(\psi_E\) and the contraction \(P^h\). Thus the cost in \(L^1\) of replacing it by its absolute value is \(O(\zeta)\). By (185) and the same contraction estimate, the absolute value is within \(O(\sqrt\zeta)\) of \(W_\varnothing\), the corresponding ground-state probability. Since \(2g\le2a\), all coefficients in the sum are \(1-O(\zeta)\). Dividing by the ordinary normalized trace and comparing marginals gives \(O(\sqrt\zeta)\) in TV to the product of the actual marginals. The forward slab kernels preserve the averaging by the seam calculation above. This proves the converse. \(\square\)

**GUESSED input, unproved.** Attainment of (184) is the first unknown in this route to the original assertion. The input ignores center labels, but it still counts other types of shared data, including spatially invariant scalar information. It is stronger than what the question demands by the method of proof. I have not deduced (184) from weak curvature, or from the conditional estimates in this answer.

## A bounded number of low states suffices

**PROVED.** Here is a more general criterion for the original relative shift. It permits an arbitrary fixed number of thermally important states, without assigning them center characters or requiring their separation from each other. Four ingredients are used.

* On taking a very large aspect ratio with bounded thermal trace, the limiting number of significant states is an integer continuous in the transverse lengths.
* An elementary symmetric sum detects the tail after this many states. Its expression by power sums lets one control a transverse enlargement, including when eigenvalues almost coincide.
* In the ground-state Markov process, one low state of high translation order would generate too many low orthogonal trial functions.
* Two readings of the same skew torus remove a possible divisibility restriction from the remaining finite orders.

The last ingredient is specific to a shift by a fixed fraction. The argument below treats the requested half. It uses positivity in different directions of the **ordinary Wilson law**, with no assumptions on its weak-field effective action. We return to a sufficient test entirely in terms of the blocked field after the proof.

### The criterion

**PROVED.** Let \(H\ge1\) be any fixed finite constant. There is a finite \(K(H)\), independent of the coupling, with the following property. Suppose at the given top Wilson parameter one has, in fine units,
\[
 \boxed{\displaystyle
       4\le t,\quad K(H)t\le L,\qquad
       \frac{Z(t,L,L,L)}{\lambda_0(L,L,L)^t}\le H.}               \tag{186}
\]
The lengths here are integers and \(\lambda_0\) is for time transfer with the three displayed transverse lengths. For every \(n\) divisible by four, \(n\ge C_H L\), and any \(0<h<n/2\) with the window geometry of (2) and \(2g\ge n/2\), the ordinary Wilson discrepancy on the \(n\)-cube obeys
\[
                         \delta_{\rm w}\le C_H e^{-c_H n/L}.     \tag{187}
\]
Consequently if \(L\le M_0 d_N\) with fixed \(M_0\) in the quantifiers of (4), the target holds on the same set of physical periods after discarding a bounded initial part, for **each** fixed observation level. This last assertion follows from (1) and the geometric fit after it. Here \(H,M_0\) must be independent of both period and cutoff. The time length \(t\) in (186) need not equal any designated period. The aspect restriction depends on \(H\), a crucial order of choices. Just knowing finiteness at each fixed aspect is insufficient for applying the theorem.

Use \(M=\lfloor H\rfloor\), \(D=M+1\), \(B=64D\) for the proof. All constants below can depend on \(H\). The largest eigenvalue of every ordinary transfer is simple, strictly positive and fixed by all translations, as shown before (2). At fixed transverse lengths \(\boldsymbol w\), in any chosen axis, write
\[
  u_j(r)=(\lambda_j/\lambda_0)^r,\qquad
  A_r=\sum_j u_j(r),\qquad
  E_r=e_D(u(r))
       :=\sum_{j_1<\cdots<j_D}\prod_{\ell=1}^D u_{j_\ell}(r).
\]
These temporary symbols \(E_r,A_r\) are used only in this argument, with \(\boldsymbol w\) indicated when needed. In particular \(E_r\) here is a scalar, distinct from the even operator of (2). Eigenvalues are ordered starting at \(j=0\) with multiplicities, and padded by zeros if necessary. We use only \(r\ge 2\).

For any nonnegative summable list, the normalized elementary sum \(\widetilde E=e_D(u)/(\sum u)^D\) has the following interpretation. For \(D\) independent samples with probabilities \(u_j/\sum u\), the probability they are all distinct is \(D!\widetilde E\). After any number from one to \(M\) have been sampled, the chance the next is new is at least the mass \(p_*\) outside the first \(M\) positions, since no \(M\) entries have more total mass than the first \(M\). Hence \(p_*^M\le D!\widetilde E\). In the notation above, if either \(\widetilde E\) or \(E_r\) is sufficiently small, then
\[
          A_r\le 2M,\qquad \sum_{j\ge M} u_j(r)
              \le 2M(D!\widetilde E)^{1/M},\qquad
          E_r\le(2M)^D\widetilde E.                               \tag{188}
\]
Indeed \(\widetilde E\le E_r\), and \(1-p_*\le M/A_r\). We will also use \(E_{2r}\le E_r^2\) by positivity term by term.

### From one bound to small tails on a fixed range of geometries

**PROVED.** Under the bound in (186), as \(L/t\to\infty\), uniformly over couplings, with \(s_0=2L\),
\[
                  \sup_{\boldsymbol w\in[s_0,Bs_0]^3}
                                  E_{s_0}(\boldsymbol w)\ \longrightarrow\ 0 .
                                                                    \tag{189}
\]
Integer transverse lengths are understood. Here and below the statements are symmetric in the four choices of propagation axis.

For proof take any sequence with the ratio tending to infinity, and normalize \(Z\) on every box of volume \(V\) by dividing by \(\lambda_0(L,L,L)^{V/L^3}\) at that sequence member. Write \(\widehat Z\) for the normalized values. As before this is still a positive power trace in each length, since the multiplier is exponential linear in that length. For \(r\ge t\), \(w_i\ge L\), the power-norm inequality gives
\[
             \widehat Z(r,\boldsymbol w)\le
                      H^{\,w_1w_2w_3/L^3}.                       \tag{190}
\]
Indeed at the original transverse lengths the normalized powers of time transfer are nonincreasing in \(r\), and the other directions can be increased in turn. At \(r=L\) we have also
\[
       \widehat Z(L,\boldsymbol w)\ge c_{H,A}>0
                         \quad (L\le w_i\le A L)                  \tag{191}
\]
for any fixed \(A\) and all sufficiently late sequence members. Start at all lengths \(L\) with trace at least one. In each transverse increase from \(L\) to \(w_i\), the value with this same side shortened to \(\lfloor L/2\rfloor\) is bounded above by \(H^{A^3}\), by a permutation and (190), since \(\lfloor L/2\rfloor\ge t\). The log of a positive trace is convex in its variable length, by Hölder. The slope between \(\lfloor L/2\rfloor\) and \(L\) bounds the slope to \(w_i>L\) from below. This gives a bounded loss in log at each of the three steps, proving (191).

Consider the normalized functions at \(r=\lfloor xL\rfloor,\ w_i=\lfloor y_i L\rfloor\) on
\[
                           x>0,\qquad y_1,y_2,y_3>1 .
\]
After subselection they converge locally uniformly to a continuous \(F(x,\boldsymbol y)\). Here are precise continuity estimates for this assertion and for the use of \(x\downarrow0\). For one varied length \(l\), let \(a_j\) be the corresponding normalized transfer eigenvalues. On a compact interval interior to the indicated domain one can decrease \(l\) by \(m'=\lfloor\eta L\rfloor\) for some fixed \(\eta>0\), still within the bounds of (190). The sum \(\sum a_j^{l-m'}\) is bounded by a fixed \(C\). For \(a_j\le1\), \(a_j^{m'}(1-a_j)\le 1/(m'+1)\), by the geometric sum. For \(a_j>1\), \(a_j^{l-m'}\le C\) and \(l-m'\ge cL\), so \(a_j-1=O(1/L)\) and \(a_j^{m'}=O(1)\). Thus
\(\sum a_j^l|a_j-1|\le C'/L\). Telescoping, the modulus in the rescaled variable is \(C'(|\Delta x|+1/L)\) or \(C'(|\Delta y_i|+1/L)\). This proves local compactness by a diagonal subsequence on dense grids. In the **transverse** estimates the constants are uniform even as \(x\downarrow0\) after passage to the limit. Indeed for each \(x>0\) the only time-size requirement in proving these estimates is eventually \(\lfloor xL\rfloor\ge t\), and the right side of (190) does not depend on \(x\).

For every fixed \(\boldsymbol y\), \(F(x,\boldsymbol y)\) is a sum of finitely many positive bases raised to \(x\), with unit multiplicities when counted in the list. To see this, at time \(t\) the normalized trace is bounded by \(H^{y_1y_2y_3}\). Choose an integer \(J\) strictly larger than this bound. After the first \(J-1\) positions the \(t\)-th powers are bounded above by a constant strictly less than one, hence their total contribution tends to zero when \(r/t\to\infty\), by the same estimate as before (182). For the first positions their \(L\)-th powers are bounded by (190), so pass to further limits at this \(\boldsymbol y\). Keep the positive limiting bases only. At least one survives by (191). More explicitly, if \(a_0\) is the top normalized eigenvalue at those transverse lengths, then
\[
                  a_0^{L-t}\ge
              \widehat Z(L,\boldsymbol w)/\widehat Z(t,\boldsymbol w)
                            \ge c'_{H,A}
\]
on each such compact range, so \(a_0^L\) is bounded away from zero.

It follows that the number of positive bases counted with multiplicity is
\[
                 m(\boldsymbol y)=\lim_{x\downarrow0} F(x,\boldsymbol y)
                                          \le H^{y_1 y_2 y_3}.
\]
It is a continuous function of \(\boldsymbol y\) by the transverse modulus just proved. The region \((1,\infty)^3\) is connected and the function takes integer values. It is therefore constant, of value at most \(M\) by approaching \((1,1,1)\) from above. This is the rank bound needed here. No continuity of eigenvectors was used.

Finally, for a sequence of transverse lengths in \([2L,2BL]^3\) take a subsequential limit of their ratios in the interior compact cube \([2,2B]^3\). The very same tail and subselection argument applies to these varying lengths by local uniform convergence. The total of the normalized powers at \(2L\) after the first \(M\) tends to zero, and division by the leading \(2L\)-th power is harmless by the lower bound. Every term in the \(D\)-th elementary sum uses a tail entry, and the remaining sums are bounded by powers of the total mass. Thus \(E_{2L}\to0\). This subsequence argument proves the uniform assertion (189). \(\square\)

### Transverse growth of an elementary symmetric sum

**PROVED.** We use an elementary extrapolation fact. Suppose
\[
                 f(y)=\sum_{\ell=1}^{J'} c_\ell u_\ell^y,
        \qquad 0<u_\ell\le1,\quad J'\le J,
\]
with arbitrary real coefficients. At \(J\) arguments \(a,a+h,\ldots,a+(J-1)h\), where \(h>0\), suppose \(|f|\le\eta\). At \(a+\theta h\), \(J\le\theta\le A\),
\[
                             |f(a+\theta h)|\le C_{J,A}\eta .     \tag{192}
\]
Indeed interpolate \(z^\theta\) at the distinct nodes \(z=u_\ell^h\) by a polynomial of degree at most \(J-1\). Its sum of absolute monomial coefficients is bounded in terms of \(J,A\). In Newton form the divided differences up to order \(J-1\) are bounded by the suprema of the derivatives divided by the factorials, by repeated Rolle applied to the interpolation error. These derivatives are bounded on \([0,1]\) in the indicated range. Each product of \(l\) linear factors with roots in \([0,1]\) has absolute coefficient sum at most \(2^l\). This proves the polynomial bound. Substitute in \(\sum c_\ell u_\ell^a (u_\ell^h)^\theta\), proving (192), including coincident bases. The same conclusion holds for an integer \(\theta\) among the sampling indices by assumption.

**PROVED.** Define
\[
             e(s)=\sup_{\boldsymbol w\in[s,Bs]^3} E_s(\boldsymbol w).
\]
For all sufficiently large integers \(s\), whenever \(e(s)\) is sufficiently small in terms of \(M\),
\[
                     e(2s)\le C_M e(s)^2 .                       \tag{193}
\]
The constants, including the required lower bound on \(s\), are independent of the coupling. To prove this, write \(\delta=e(s)\). We first bound \(E_s\) on the entire enlarged transverse range \([s,2Bs]^3\) by \(C_M\delta\), without changing \(s\). Induct on the number of transverse sides exceeding \(Bs\). For zero such sides this is the definition of \(\delta\). Suppose there are \(q\ge1\) such sides and the assertion holds with a constant \(A_{q-1}\) up to \(q-1\). Let \(y\) be one side to be increased beyond \(Bs\) and fix the two other transverse sides \(w,w'\).

In the direction \(y\), use the largest ordinary transfer eigenvalue \(b_0\) for transverse lengths \(s,w,w'\). Put
\[
             Z_p(y)=\frac{Z(p s,y,w,w')}{b_0^{p y}},
                                    \qquad 1\le p\le D.
\]
As functions of \(y\) each is a sum of nonnegative powers \(a_{p,j}^y\). We have \(a_{1,0}=1\) and all \(a_{p,j}\le1\). For the latter, \(Z_p(y)\le Z_1(y)^p\) by the power comparison in the first direction, and \(Z_1(y)^{1/y}\to1\) by its leading eigenvalue. For each \(p\), the three lengths \(ps,w,w'\) lie in \([s,2Bs]\) and at most \(q-1\) exceed \(Bs\), since \(D\le B\). Thus the induction hypothesis and (188) in direction \(y\) give
\[
               \sum_j a_{p,j}^s\le 2M,\qquad
               \sum_{j\ge M}a_{p,j}^s\le C_M(A_{q-1}\delta)^{1/M}.
\]
The normalization by \(b_0^p\) rather than the separate top eigenvalue can only reduce these sums. For \(y\ge Ds\) it follows that the tail of each \(Z_p(y)\) is at most \(C_{M,q}\delta\), by powering the last sum, using \(D>M\) and sufficiently small \(\delta\). This is why we kept a range of transverse lengths in the definition of \(e(s)\).

Let \(T_y\) now denote transfer **in the first direction**, with transverse sizes \(y,w,w'\). Form
\[
                 G(y)= e_D\big((\lambda_j(T_y)^s/b_0^y)_j\big).
\]
There is a polynomial \(P_D\) depending only on \(D\) with \(G(y)=P_D(Z_1(y),\ldots,Z_D(y))\). Indeed for a summable list \(u\), compare the logarithmic derivative of \(\prod_j(1+z u_j)\) with the sum of the geometric series of \(u_j/(1+z u_j)\). Coefficients give \(k e_k=\sum_{p=1}^k(-1)^{p-1}e_{k-p}\sum_j u_j^p\) with \(e_0=1\), first for finite lists and then by absolute convergence. Replace every power sum \(Z_p\) by its first \(M\) terms, obtaining \(G_0\). In the range \(y\ge Ds\),
\[
       |G(y)-G_0(y)|\le C_{M,q}\delta,\qquad
              G_0(y)=\sum_{\ell=1}^{J'}c_\ell u_\ell^y,
                   \quad 0<u_\ell\le1,\quad J'\le J(M).
\]
The error follows from bounded derivatives of the fixed polynomial on \([0,2M]^D\). Expand the finite polynomial for the second assertion and drop zero bases.

For \(Ds\le y\le Bs\) the induction hypothesis applies to the **first** direction itself. Here \(\lambda_0(T_y)^s/b_0^y\le Z_1(y)\le2M\), so \(G(y)\le (2M)^D A_{q-1}\delta\). Therefore \(|G_0(y)|\le C_{M,q}\delta\) at all integer lengths in this interval. Use (192) with \(a=Ds\) and \(h=\lfloor (B-D)s/(2J)\rfloor\), taking \(J\ge1\) to be the fixed bound on the number of terms. For sufficiently large \(s\), the first \(J\) arguments are inside the interval and any \(Bs<y\le2Bs\) corresponds to a \(\theta\) at least \(J\) and bounded above in terms of \(M\). This gives \(G(y)\le C'_{M,q}\delta\) throughout the required extension. Finally the normalized elementary sum in (188) is \(G(y)/Z_1(y)^D\le G(y)\) because \(Z_1(y)\ge1\). Apply (188) to conclude \(E_s(y,w,w')\le A_q\delta\). Choosing the constants for the three successive steps and then the starting smallness of \(\delta\) justifies all uses of (188). Now \(E_{2s}\le E_s^2\) on the new transverse range proves (193). \(\square\)

Combining (189) with (193), choose \(K(H)\) so that \(s_0\) is sufficiently large and \(e(s_0)\) is below the required threshold and below \(1/(2C_M)\), with \(C_M\ge1\). Induction gives
\[
                      e(2^j s_0)\le C_M^{-1}2^{-2^j}.            \tag{194}
\]
In particular, at any sufficiently large \(n/L\), take \(s=2^j s_0\) with \(n/32<s\le n/16\). For **all** transverse lengths in \([n/16,2n]\) and all time lengths \(r\ge s\), we have
\[
        A_r\le 2M,\qquad
        \sum_{j\ge M}(\lambda_j/\lambda_0)^r\le C_H e^{-c_H n/L},
        \qquad 1-\lambda_M/\lambda_0\ge c_H/L .                  \tag{195}
\]
For the first two inequalities use (188) at \(s\), (194) and monotonicity. The second at \(s\), with half the rate to absorb its prefactor when \(n/L\) is large, gives \(\lambda_M/\lambda_0\le e^{-c'_H/L}\) since \(s\le n/16\). The claimed last inequality follows from \(1-e^{-z}\ge z/(1+z)\) for \(z\ge0\). No separation is required among the first \(M\) positions.

### Translation of the low states and the skew torus

**PROVED.** Let \(\sigma\) be translation by one lattice step along one of the transverse circles. Work in the complexification and diagonalize \(\sigma\) on each positive eigenspace of \(T\). If a simultaneous eigenfunction has translation eigenvalue \(\omega\) of order greater than \(M\), its transfer eigenvalue satisfies
\[
                         1-\lambda/\lambda_0\ge c_H/L.            \tag{196}
\]
Indeed divide the normalized eigenfunction by \(\psi_0\). This gives a unit \(f\) for the stationary law \(\psi_0^2\,dx\) of the Markov operator \(P\) from (105), with \(P f=(\lambda/\lambda_0)f\) and the same translation eigenvalue. The transformation by \(\psi_0\) is unitary between these \(L^2\) spaces. Consider the \(M+1\) functions
\[
        f_j=|f|\,(f/|f|)^j,\qquad 0\le j\le M ,
\]
defined to vanish at zeros. They have norm one and mutually distinct translation eigenvalues. Their span has diagonal quadratic form for \(I-P\) in this basis because \(P\) commutes with translation. For each \(j\) the scalar map on \(\mathbb C\) defining \(f_j\) is \(\max(1,j)\)-Lipschitz. For two radii \(r,r'\) and unit vectors \(v,v'\) use
\(|rv-r'v'|^2=(r-r')^2+rr'|v-v'|^2\) and telescope \(v^j-(v')^j\). The Dirichlet form \(\langle f,(I-P)f\rangle\) is one half the mean squared increment in one stationary step, by stationarity and reversibility. Hence on this whole span its Rayleigh quotient is at most \(M^2(1-\lambda/\lambda_0)\). The span has a unit vector orthogonal to the first \(M\) eigenvectors. Apply (195) to prove (196).

Put \(b=M!\), which is divisible by all orders at most \(M\). By (195)–(196), for \(r\ge s\) as in (195), and any integer \(l\) divisible by \(b\),
\[
   0\le Z(r)-\operatorname{Tr}(T^r\sigma^l)
                      \le C_H e^{-c_H n/L}\lambda_0^r .          \tag{197}
\]
The trace with the translation is real by the real kernel. Low orders contribute zero to the difference. In the first \(M\) positions use (196) on the other orders, and in the tail use (195), with the modulus of a difference of phases bounded by two. In particular the inequality is uniform in the number of spatial steps of the translation. This proof does not require a preferred basis when there are equal eigenvalues.

**PROVED.** To handle the half-shift for arbitrary allowed \(n\), fix the spectator lengths at \(n,n\). Denote the ordinary partition function in the other two directions by \(Z(t,x)\) and the one closing time \(t\) with a shift by \(x/2\) along the even spatial length \(x\) by \(Y(t,x)\). Then
\[
                            Y(t,x)=Y(x/2,2t).                     \tag{198}
\]
Indeed the period subgroup in these two lattice directions is generated by \((t,x/2),(0,x)\), equivalently by \((t,x/2),(2t,0)\), since each of the latter long generators is obtained by doubling the first generator and subtracting the other. Read the latter basis with the axes interchanged. The sign of the half shift is immaterial. More explicitly a twisted temporal gluing identifies the top copy of the spatial links with the translated bottom copy in the last temporal plaquettes. Its integration is the same transfer trace with that translation inserted. A change of fundamental representatives in this quotient only relabels the nearest-neighbor links and plaquettes, preserving product Haar and the action. Equation (198) is exact on the fine Wilson theory.

Choose a multiple \(t'\) of \(b\) between \(n/3\) and \(n/2\), possible for all sufficiently large \(n\). Let \(m'\) vary over integers in \([n/4,n/2]\). For those \(m'\) divisible by \(b\), (197) and (198) show that the two **ordinary** numbers
\[
                           Z(t',2m'),\qquad Z(m',2t')              \tag{199}
\]
are relatively close, with error \(O_H(e^{-c_H n/L})\). The first half-shift is by \(m'\), the second by \(t'\). All transverse lengths and times used here fit (195).

Here are details removing the requirement on \(m'\). In the first of (199) use transfer in the \(2m'\) direction and in the second use the \(m'\) direction. Let \(a_0\) be the larger of the square of the former leading eigenvalue and the latter leading eigenvalue. Divide both expressions by \(a_0^{m'}\). Each is then a sum of bases in \([0,1]\) to the power \(m'\), bounded by \(2M\) by (195), and at least one of the sums is at least one. After the first \(M\) terms in each, the whole remainder is \(O_H(e^{-c_H n/L})\). Thus the difference of the two truncated sums, using at most \(J=2M\) bases, is of that order at the indicated multiples of \(b\). In (192) take \(a=b\lceil n/(4b)\rceil\), \(h=b\lfloor n/(16J b)\rfloor\). For sufficiently large \(n\) the \(J\) sampled arguments all lie in \([n/4,n/2]\) and are multiples of \(b\), and \(m'=n/2\) has \(\theta=(n/2-a)/h\) bounded above in terms of \(J\) and at least \(J\). Hence the same estimate holds at \(n/2\). This interpolation does not require that \(\theta\) be an integer. Restoring the tails, the normalized values there differ by \(O_H(e^{-c_H n/L})\). Since the larger is at least one, this also bounds the relative difference for \(n/L\) sufficiently large.

At this last argument the second reading of the skew torus still has a shift by \(t'\), a multiple of \(b\). Therefore (197)–(199) give
\[
          0\le Z(t',n)-Y(t',n)
                      \le C_H e^{-c_H n/L} Z(t',n).
\]
The left side equals \(2Z_-(t')\) for the spatial \(n\)-cube. By (195) its ordinary trace divided by \(\lambda_0^{t'}\) is bounded, so the **normalized** odd trace at \(t'\) is exponentially small. By monotonicity of each normalized power it remains so at \(2g\ge n/2\ge t'\). The other normalized trace in (2) is bounded by (195) and \(Z(n)\ge\lambda_0^n\). This proves (187), decreasing the rate to absorb the square root. In particular the proof does not replace the user's periods by a subsequence with an unprovided arithmetic property. \(\square\)

### Just a positive overlap with the product of marginals

**PROVED for \(SU(2)\) under S at a common top parameter as in (174).** Fix any sufficiently late \(m\), independent of the aspect ratio. At each \(N\) take one fixed represented reference cube at this top parameter and use its maps on auxiliary rectangles. Write, as above, \(d_{\rm ind}(r,k;m,N)\) for TV from the product of the marginals on \((r,kr,kr,kr)\) with half-width \(r/16\), and \(I_{\rm obs}(r,k;m,N)\) for the mutual information of these same two observed slabs. All limits in \(r\) are through multiples of four. Consider
\[
  \boxed{\displaystyle
     \liminf_{k\to\infty}\ \liminf_{r\to\infty}\
                         \limsup_{N\to\infty} d_{\rm ind}(r,k;m,N)<1 .}    \tag{200}
\]
Here \(k\) runs through integers. This is enough for the **original exponential half-shift estimate**. Equivalently for sufficiency, given any fixed \(\eta>0\), it suffices that at one integer \(k\ge K(4/\eta^2)\) and one sufficiently large fixed \(r\) in terms of \(k,m,\eta\),
\[
                  \limsup_N d_{\rm ind}(r,k;m,N)\le1-\eta .
\]
An arbitrarily small **constant** overlap suffices, if the aspect ratio is chosen after the constant. An alternative sufficient input is \(\limsup_N I_{\rm obs}(r,k;m,N)\le H_1<\infty\) with \(H_1\) fixed before choosing a sufficiently large \(k\), and \(r\) sufficiently large as above. Neither asks for independence with improving accuracy.

To verify, the argument before (175) transfers the TV bound to the two raw central slices with an error at most \(C_m k^3 e^{-c_m r}\), uniformly in \(N>m\). Choose \(r\) to make this at most \(\eta/4\), then take the cutoff sufficiently large. The raw overlap is at least \(\eta/2\). By the Hellinger inequality before (98),
\[
        \frac{Z(r d_N,kr d_N,kr d_N,kr d_N)}
                     {\lambda_0(kr d_N,kr d_N,kr d_N)^{r d_N}}
                                      \le 4/\eta^2 .
\]
This is exactly (186) with \(M_0=kr\), so the sufficiency follows. For the information version, if \(P,Q\) are probabilities of finite divergence \(D(P\|Q)\), Jensen yields \(\int\sqrt{dP\,dQ}\ge e^{-D(P\|Q)/2}\). The TV distance is at most the square root of one minus the squared integral, by Cauchy–Schwarz on the difference and sum of square roots. Apply this with the product law for \(Q\). Alternatively (87) and (117) give \(I(X;X')\le I_{\rm obs}+C_m k^3 e^{-c_m r}\) in this same reconstruction. Indeed at step \(h\) the entropy cost per site has the additional factor \(C b_h^C\) of (86), absorbed by the exponential in the proof of (174).

**PROVED converse to the test, starting from (186).** A uniform (186) with bounded \(L/d_N\) as above gives
\[
            \sup_{k\ge1}\limsup_{r\to\infty}\limsup_N
                              I_{\rm obs}(r,k;m,N)\le 4\log M.   \tag{201}
\]
Here \(M=\lfloor H\rfloor\) from that criterion. The limits in (201) have **time length growing at each fixed aspect before** considering all aspects. This statement is compatible with (168), where the spatial length tends to infinity at fixed time. In particular (200), (201) with some finite bound, and the availability of (186) at a bounded physical size are equivalent tests with their displayed order of choices. No converse from the original relative-shift assertion is being claimed.

First, (195) includes \(A_n\le2M\) in every direction of a cube of any sufficiently large side \(n\) and of its successive directional doubles up to \(2n\). The same proof of (195) works without \(4\mid n\), since only the subsequent skew-torus argument used the divisibility. Thus \(p_i\le 2\log(2M)\) on these boxes and the telescoping formula of (104) gives, at any such fine length \(n\ge C_H L\),
\[
                       n^4[f(n\mathbf1)-f_{\beta,\infty}]\le C_H .
\]
For the spatial lengths now all \(k n\), at time \(n/16\) rounded down, the ratio \(A_{\lfloor n/16\rfloor}\) is bounded by a constant depending on \(H,k\), once \(n/L\) is sufficiently large. Indeed its log is bounded by the time purity defect, at most twice the volume times the last pressure error per unit volume on the smallest cube. At time \(kn\), the sum of normalized powers **after the first \(M\)** is at most \(C_H e^{-c_H k n/L}\) by (195). Hölder on that tail between the two lengths shows it is \(o(1)\) for any time at least \(n/8\), at each fixed \(k\) as \(n/L\to\infty\), uniformly in the eligible cutoffs. The exponent on the small upper bound in the interpolation to \(n/8\) is bounded below in terms of \(k\) alone. Real powers in this comparison are just the powers of nonnegative eigenvalues. Consequently \(A_{\alpha}\le M+o(1)\) throughout \(\alpha\ge n/8\).

For two raw windows of width \(h\), gaps \(g\) as in (2), their information is bounded by
\[
                 I(\text{window 1};\text{window 2})\le4\log A_{g/2}.       \tag{202}
\]
To see this, divide the transfer by \(\lambda_0\), and write \(dW(a)\) for the internal path measure of one window, with endpoints \(x,y\), so its endpoint kernel is the normalized \(h\)-th power. Reflect the other window as in (8). The joint law has density relative to \(dW(a)dW(a')\) given by
\[
          \frac{1}{A_n}\sum_{i,j} v_i v_j
               \psi_i(x)\psi_j(y)\,\psi_i(x')\psi_j(y'),\qquad
                 v_i=(\lambda_i/\lambda_0)^g .
\]
The endpoint order here is chosen so the two gaps join corresponding endpoints, \(n=2h+2g\). By Cauchy–Schwarz and contraction, \(\int|\psi_i(x)\psi_j(y)|\,dW\le1\). This proves absolute \(L^1\) summability and justifies the expansion, or one can first use Hilbert–Schmidt truncations as after (185). Define
\[
                 U(a)=\sum_{i,j}\sqrt{v_i v_j}
                                      |\psi_i(x)\psi_j(y)|.
\]
Then \(\int U\,dW\le A_{g/2}^2\) and the joint density is bounded by \(U(a)U(a')\), using \(A_n\ge1\) and retaining diagonal products of the two nonnegative sums in this bound. Relative to two copies of the probability proportional to \(U\,dW\), the log density is bounded above by \(4\log A_{g/2}\). Comparing to a product of the true marginals can only decrease the divergence, by the entropy chain rule. This proves (202). Finally take \(n=r d_N\). The blocked observations use separate forward kernels with \(2g\ge n/2\) for large \(r\), so (202) and data processing prove (201).

**GUESSED input, unproved.** The remaining estimate in this approach is (200). Equivalently one can seek **any** finite bound in (201). The area estimate with growth in the time and transverse sizes does not provide such a bound. In particular choosing an aspect, bounding the information by a constant depending on that aspect, and then increasing the aspect to meet (186) would be circular.


## How large an aspect ratio is sufficient?

**PROVED.** With \(M=\lfloor 2H\rfloor\) in place of \(\lfloor H\rfloor\), it is sufficient in (186) to take
\[
                           K(H)=\exp(C H)                         \tag{203}
\]
for an absolute \(C\). In particular a test in which the information is allowed to **grow** with the aspect ratio still suffices. We give the quantitative proof. It replaces just (189) and keeps track of the constants in (193). Changing \(M\) here does not affect the earlier version with the possibly larger unspecified \(K\) and \(M=\lfloor H\rfloor\).

### Initial control by interpolation over short intervals

**PROVED.** Keep \(D=M+1,\ B=64D,\ k=L/t\). Use the normalization of (190), writing \(\widehat\lambda_j(\boldsymbol w)\) for the corresponding time bases, so \(\widehat Z(r,\boldsymbol w)=\sum_j \widehat\lambda_j(\boldsymbol w)^r\). These bases are at most one on \(\boldsymbol w\ge L\) by (190) as \(r\to\infty\). Use
\[
             Q(\boldsymbol w)
                    =e_D\big((\widehat\lambda_j(\boldsymbol w)^{2L})_j\big)
                    =P_D\big((\widehat Z(2Lp,\boldsymbol w))_{p=1}^D\big).
\]
We will show for absolute constants \(C\), increasing as necessary,
\[
        \sup_{\boldsymbol w\in[2L,2BL]^3} E_{2L}(\boldsymbol w)
                  \le \exp(-k/D^C)
                              \qquad (k\ge D^C).                  \tag{204}
\]
Polynomial losses in \(D\) are harmless for (203).

Take \(\gamma=c/\log(2D)>0\) with an absolute \(c\) small enough that
\(H^{(1+\gamma)^3}\le\sqrt2 H\) and \(\gamma\le1/16\). This is possible by \(((1+\gamma)^3-1)\log H=O(c)\). On \([L,(1+\gamma)L]^3\), (190) gives \(\widehat Z(t,\boldsymbol w)\le\sqrt2 H\). Since \(D>2H\), the \(t\)-th power in position \(M\) is at most \(1/\sqrt2\). Summing the tail at \(2L\) and bounding all remaining factors by the total mass gives
\[
                  0\le Q\le(\sqrt2 H)^D(1/\sqrt2)^{2k-1}.         \tag{205}
\]
We need to extend this from the small cube to the much larger one without spending an exponential in \(D^3\) in the required value of \(k\).

For one varied transverse side \(y\), all other transverse sides fixed at integers in \([L,2BL]\), the second expression for \(Q\) defines an analytic function of \(y\) in \(\Re y>2\). Indeed each power trace is a sum of powers of positive bases with their ordinary real logarithms, omitting zeros, locally normally convergent by summability at exponent two. Its absolute value is bounded by the sum at \(\Re y\). For \(L/2\le\Re y\le4BL\) this last sum is at most \(H^{(5B)^3}\). Use first the neighboring integers and log convexity. In (190) use the varied side as the time direction if it is shorter than \(L\), since \(2Lp\ge L\) and \(\lfloor L/2\rfloor\ge t\). The monomials of \(P_D\) have weighted degree \(D\) with weight \(p\) on the \(p\)-th variable, and the sum of their absolute coefficients is at most one. In fact \(P_D\) is the coefficient of \(z^D\) in
\[
              \exp\left(\sum_{p=1}^D (-1)^{p-1} Z_p z^p/p\right),
\]
by the product identity used in (193). After removal of signs and substitution of ones the coefficient is one, by the expansion of \(1/(1-z)\). Thus throughout this strip
\[
                         |Q(y)|\le e^A,\qquad
              A=C D B^3\log(2D) ,
\]
also taking \(A\) large enough to cover the positive log prefactor in (205).

Here are interpolation details to handle integer lengths. Suppose up to a real \(X\in[(1+\gamma)L,2BL]\) all integers from \(L\) to \(X\) have \(|Q|\le e^{A-U}\). Extend to \(X(1+a)\), only as far as needed, with \(a>0\) a sufficiently small absolute constant. Use \(w=\min(a/2,\gamma/4)\) at the first step and \(w=a/2\) at subsequent full steps. Thus \([X-wX,X]\subset[L,X]\). We may assume \(U\le c_1 wX\) and \(U\ge C_1\log(C_1/w)\) with \(c_1\) sufficiently small and \(C_1\) sufficiently large. Take
\[
                   j=\left\lfloor\frac{U}{C_1\log(C_1/w)}
                                                         \right\rfloor
\]
equispaced integer nodes in that interval, beginning at \(\lceil X-wX\rceil\), with spacing \(\lfloor wX/(2j)\rfloor\). This gives spacing at least \(wX/(4j)\). For a point in \([X,(1+a)X]\) the Lagrange interpolation polynomial has modulus at most \(e^{A-U}(C_2/w)^j\). Indeed each numerator factor is at most \((a+w)X\), and the denominator in term \(i=0,\ldots,j-1\) has modulus at least \((wX/(4j))^{j-1} i!(j-1-i)!\). Sum using the binomial theorem and \(l!\ge(l/e)^l\), the latter by integrating \(\log x\). The remainder is bounded by \(e^A(4(a+w))^j\) by the real interpolation remainder and Cauchy's derivative bound on circles of radius \(X/4\) around the intermediate points. Those circles are in the indicated strip. The real remainder follows by subtracting a multiple of the monic polynomial vanishing at the nodes to get an additional zero at the evaluation point, and applying Rolle \(j\) times. The function is real on the real interval by its power expansion.

Choose \(a\) small and \(C_1\) large. The resulting bound on the enlarged interval is \(e^{A-U'}\) with
\[
                         U'=c_2 U/\log(C_2'/w)
\]
for an absolute sufficiently small \(c_2>0\), provided \(U/\log(C_1/w)\) exceeds an absolute constant. This bound includes the sum of the polynomial and remainder bounds. Start with \(U=c_3\gamma k\) for \(c_3\) sufficiently small using (205). There are at most \(C\log(2B)\) steps in each of the three successive coordinate enlargements. Only the first step in each direction uses the potentially small \(w\). Hence at every step \(U\ge k/D^{C_4}\), with \(C_4\) absolute, including at the end. In detail the loss per ordinary step is a fixed factor and the three exceptional factors are each at most \(C\log(C/\gamma)\). These bounds also justify the size requirements at all steps for \(k\ge D^C\), since \(L\ge4k\), \(w\ge c\gamma\), and \(U\) only decreases. This proves \(Q\le \exp(A-k/D^{C_4})\) on the full range.

Finally the lower bound (191) on the present range can be taken to be \(\exp(-D^C)\). Indeed each of the three slope extrapolations there multiplies the current bound on the absolute loss in log by at most \(1+4B\) and adds at most \(4B(2B)^3\log H\). Thus \(\widehat\lambda_0^{L-t}\ge \exp(-D^C)\) by the ratio used after (191), and \(\widehat\lambda_0^{2L}\ge\exp(-D^{C'})\) since \(k\ge2\). Dividing \(Q\) by \(\widehat\lambda_0^{2LD}\) and absorbing the polynomial log costs proves (204), with larger absolute exponents. \(\square\)


### Counting the terms needed in the iteration

**PROVED.** In (193), the number \(J=J(M)\) of exponential terms after truncation can be taken at most \(e^{C D}\). A monomial after expansion is specified by nonnegative integers \(n_{p,j}\), \(1\le p\le D\), \(1\le j\le M\), with \(\sum p n_{p,j}=D\). Evaluating their generating function at \(1/2\) bounds the count by
\[
              2^D\prod_{p=1}^D (1-2^{-p})^{-M}\le e^{C D}.
\]
Use \(-\log(1-x)\le 2x\) for \(0\le x\le1/2\). The multiplicities of choices giving the same monomial do not cost extra sampling points in (192).

In (193) take \(s\ge e^{C D}\) to ensure the spacing conditions, so the largest \(\theta\) in (192) is at most \(C'J\). Its interpolating polynomial has absolute coefficient sum at most
\(\sum_{j<J}(2C'J)^j/j!\le\exp(2C'J)\), by the derivative estimate there. All remaining constants can be bounded as follows. For (188) require \(\widetilde E\le2^{-M}/D!\). In the induction, if \(x=A_{q-1}\delta\) is the previous bound, each tail after power \(y/s\ge D\) is bounded by \((2M)^D D!^{D/M} x\), provided \(x\le1\) and \(2M(D!x)^{1/M}\le1\). The derivative sum of \(P_D\) on \([0,2M]^D\) is at most \(D(2M)^D\) by its coefficient bound. Applying (192) and (188) therefore multiplies the previous bound by at most \(\exp(\exp(C D))\), including the two factors \((2M)^D\) in the argument. Only three enlargements are made before squaring. Increasing \(C\), the constant in (193) is at most \(\exp(\exp(C D))\), and all required smallness conditions including \(e(s)\le1/(2C_M)\) hold for \(e(s)\le \exp(-\exp(C' D))\) with a larger absolute \(C'\). This follows directly by using the multiplication bound at all three steps and \(D!\le D^D\). Together with (204) this proves (203). The later requirement that \(n\) be sufficiently large in terms of \(H,L\) is separate and does not affect the aspect needed to start the iteration.

**PROVED consequence under the same observation hypotheses as (200).** Define
\[
     i(k)=\liminf_{r\to\infty}\limsup_N I_{\rm obs}(r,k;m,N),
     \qquad o(k)=\limsup_{r\to\infty}
                         \big(1-\limsup_N d_{\rm ind}(r,k;m,N)\big).
\]
There are absolute constants \(C_*,C^*>0\) such that either one of
\[
     i(k)\le \log\log k-C_* ,
          \qquad
     o(k)\ge C^*/\sqrt{\log k}                                    \tag{206}
\]
at a sufficiently large integer \(k\) implies the original exponential assertion. For the first test choose arbitrarily large fixed \(r\) realizing the liminf within one and use (87), (117) as after (200), taking \(r\) large enough that the reversal error is below one. By the Jensen calculation for the raw slices in (86), \(A_{r d_N}\le \exp(i(k)+3)\) for all sufficiently late cutoffs on the indicated rectangle. For the second, take an overlap at least half the displayed bound and use the TV argument after (200). In both cases the resulting \(H\) is at most \(c\log k\) for \(c\) small enough for (203), by choosing \(C_*,C^*\) large enough. Fix the resulting \(k,r\) before applying (187). The rate can depend on this choice.

In particular if \(\liminf_{k\to\infty} i(k)/\log\log k<1\), the conclusion follows. A further consequence of the proof is that in this case even \(\sup_k\limsup_r\limsup_N I_{\rm obs}(r,k;m,N)<\infty\), by (201) with \(M=\lfloor2H\rfloor\). This is an implication with the indicated order of limits. It gives a dichotomy for this test. It provides no unconditional upper bound of that size.

**GUESSED input, unproved.** I do not have (206) for the Wilson histories. In particular (86) and its rectangular extension by (117) allow growth proportional to \((kr)^3\).


## A summability test using the relative shift itself

**PROVED.** There is a way of bounding the number of low states that never asks to separate the slabs from a product. It uses the shear (198) **before** the rank argument. Only three shapes at dyadic sizes will be needed. The key point is that the half-shift compares the cost of doubling different sides of the *same* base box.

Take a common top coupling for each cutoff, for example the literal \(b_N\). Write \(Z(\boldsymbol a)\) for any four-dimensional rectangular partition function at this coupling, in lattice steps. Write \(2_i\boldsymbol a\) for the tuple with side \(i\) doubled and define
\[
 \begin{split}
     p_i(\boldsymbol a)&=2\log Z(\boldsymbol a)
                                    -\log Z(2_i\boldsymbol a),\\
     d_{ij}(\boldsymbol a)&=\log Z(2_j\boldsymbol a)
                                    -\log Y_{ij}(2_j\boldsymbol a).
 \end{split}                                                       \tag{207}
\]
Here \(i\ne j\), and \(Y_{ij}\) closes direction \(i\) by the half-period shift in \(j\). All lengths will be even and at least four. The first quantity is the ordinary purity defect, nonnegative and nonincreasing as \(a_i\) grows with the transverse lengths fixed. Indeed, with \(f(r)=\log\sum \lambda_\ell^r\), the function \(2f(r)-f(2r)\) is nonincreasing by convexity of \(f\), and nonnegative by the power inequality. Also \(d_{ij}\ge0\) by the ordinary transfer in \(i\). The key inequality is
\[
             p_i(\boldsymbol a)-p_j(\boldsymbol a)
                =d_{ij}(\boldsymbol a)-d_{ji}(\boldsymbol a)
                \ \le\ d_{ij}(\boldsymbol a).                     \tag{208}
\]
Indeed \(Y_{ij}(2_j\boldsymbol a)=Y_{ji}(2_i\boldsymbol a)\) by (198). Moreover \(1-e^{-d_{ij}}=2Z_-(a_i)/Z(a_i)\) on \(2_j\boldsymbol a\). This is bounded by TV for the **two opposite raw slices alone** there. For these slices the densities are \(T^{a_i/2}(x,y)^2/Z(a_i)\) and \(T^{a_i/2}(x,Sy)^2/Z(a_i)\). Their Hellinger affinity is \(Y_{ij}/Z\) by nonnegativity and composition, and the overlap is at most the affinity.

Fix a physical \(r_0\) a multiple of four, and \(r_l=2^l r_0\). The three experiments, listed with the first axis as propagation direction and the second as shift direction, have physical sides
\[
   \begin{array}{c|cccc}
         &\text{time}&\text{shift axis}&\multicolumn{2}{c}{\text{spectators}}\\ \hline
       1&r_l&4r_l&r_l&r_l\\
       2&r_l&4r_l&2r_l&r_l\\
       3&r_l&4r_l&2r_l&2r_l
   \end{array} .                                                   \tag{209}
\]
Use shifts by \(2r_l\). Denote \(1-Y/Z\) on these boxes by \(\epsilon_{l,a,N}\), \(a=1,2,3\), converting all physical lengths to fine steps via \(d_N\).

**PROVED under a bounded initial pressure error.** Assume
\[
 \limsup_N F_N(r_0 d_N)<\infty,\qquad
 F_N(n)=\log Z(n,n,n,n)-n^4 f_{\beta,\infty},
 \qquad
          \sum_{l\ge0}\sum_{a=1}^3
                            \limsup_N\epsilon_{l,a,N}<\infty .     \tag{210}
\]
Here \(f_{\beta,\infty}\) is the infinite-volume pressure per site for that same cutoff and coupling as in (91). No uniform limit in \(l\) of the cutoff errors is needed. The first bound follows from (91) for a fixed large reference period with common top under S. It then holds at every larger fixed \(r_0\) by the power comparison for the pressure. The second bound is an infrared input. Under (210), the bounded-trace criterion (186) holds at a bounded physical size for all sufficiently large cutoffs. In particular the original exponential half-shift estimate follows.

**Proof.** Discard finitely many initial dyadic scales so that each limiting upper defect is below \(1/4\). The first bound at the new starting point still holds by monotonicity of pressure per site. Relabel from zero. At each cutoff start at \((n,n,n,n)\), \(n=r_0 d_N\), and double directions \(1,2,3,4\) in turn, repeating at each new cube. Let \(\boldsymbol a^v\) be the tuple just before step \(v\), counted from zero, \(i_v\) the direction about to be doubled and
\[
    P_v=p_{i_v}(\boldsymbol a^v),\qquad
    L_v=P_v-p_{i_v}(2_{i_v}\boldsymbol a^v)\ge0 .
\]
From (208)
\[
                         P_{v+1}\le P_v-L_v+D_v ,                \tag{211}
\]
where \(D_v=0\) at a return to a cube by permutation symmetry, and otherwise \(D_v=d_{i_{v+1},i_v}(\boldsymbol a^{v+1})\). The boxes used by these three successive \(D_v\)'s are exactly (209), since the side just increased is doubled once more in (207). Thus
\(\sum_v\limsup_N D_v<\infty\), using \(-\log(1-x)\le2x\) for \(x\le1/2\).

We give details of the compactness argument to handle the order of limits. Take any subsequence of cutoffs going to infinity. Pass to a further subsequence on which each fixed \(P_v,L_v\), each fixed \(F_N(2^l r_0 d_N)\), and the \(D_v\)'s converge. All are eventually bounded at each fixed index, by the first hypothesis, monotonicity of pressure per site, \(P_0\le 2F_N(n)\), (211), and the preceding estimates. Write overbars for the limits. Then (211) implies
\[
              \sup_v\overline P_v\le C,\qquad
              \sum_v\overline L_v\le C                            \tag{212}
\]
for \(C\) determined by (210), independent of the subsequence, by nonnegativity. In particular the loss in the first doubling of a cube tends to zero as \(l\to\infty\).

Here is a finite telescoping bound which avoids any need to interchange the infinite-volume and cutoff limits. Put \(f_v=\log Z(\boldsymbol a^v)/V_v\), \(V_v\) the volume in lattice sites. For any \(v<u\)
\[
              f_v-f_u=\sum_{j=v}^{u-1}\frac{P_j}{2 V_j},
                     \qquad V_j=2^{j-v}V_v.                        \tag{213}
\]
This follows directly from (207). In particular, keeping the indices fixed, the limiting value of \(V_v(f_v-f_u)\) is at most \(C\) independently of their distance. Pressure per site is nonincreasing under increasing any one side, by the power comparison.

On the spatial cube with side \(n_l=2^l r_0d_N\) write \(A_t=Z(t)/\lambda_0^t\). We have
\[
                  \log A_{n_l}\le P_{4l}\le 2\log A_{n_l}
\]
by \(1\le A_{2n_l}\le A_{n_l}\). The analogous first inequality holds at every time. For each fixed power of two \(k\) and large \(l\), the finite telescoping bound gives
\[
                  \limsup_{N\ {\rm in\ subsequence}}\log A_{n_l/(2k)}
                                           \le 2(2k)^3 C .         \tag{214}
\]
Indeed the corresponding purity is twice the volume of this rectangle times the drop in pressure per site on doubling its short side. Bound the drop by that from the cube of side \(n_l/(2k)\) to the cube of side \(n_l\), since both rectangles fit between them. Use (213) on just these indices, with the volume ratio \((2k)^3\). The constant in (214) may be increased to account for a finite starting segment.

We claim that for every such fixed \(k\)
\[
                \limsup_{l\to\infty}\ 
                    \limsup_{N\ {\rm in\ subsequence}} A_{n_l/k}
                                                    \le e^C .     \tag{215}
\]
If this fails, choose \(l\to\infty\) and cutoffs sufficiently far along the subsequence for (212) and (214) at these indices to hold within \(o(1)\), and \(A_{n_l/k}\) to exceed the claimed bound by a fixed amount. In particular \(L_{4l}\to0\). Order \(u_j=(\lambda_j/\lambda_0)^{n_l}\) decreasingly. We have \(u_0=1\) and \(\sum u_j^{1/(2k)}\) bounded by a fixed number \(C_k\). Pass to componentwise limits. All sums \(\sum u_j^z\) with \(z\ge1/k\) pass to their limits as the ordered \(u_j^{1/(2k)}\le C_k/(1+j)\) give a summable square bound. Writing the limits as \(u_j^*\), the vanishing loss says
\[
       2\log\sum u_j^*-3\log\sum(u_j^*)^2+\log\sum(u_j^*)^4=0 .
\]
This is equality in log convexity between exponents one and four at two. It forces every positive entry to be equal. Indeed Hölder in
\(\sum u_j^2=\sum u_j^{2/3}(u_j^4)^{1/3}\)
is strict unless the lists \(u_j\) and \(u_j^4\) are proportional on their joint support. Thus every positive limit is one. Their number is at most \(e^C\) by (212), so also \(\sum (u_j^*)^{1/k}\le e^C\), a contradiction. This proves (215).

Fix \(H>e^C\) and a power of two \(k\ge K(H)\). In particular every cutoff subsequence has a further subsequence and a **fixed** \(l\ge\log_2 k\) at which \(A_{n_l/k}<H\) eventually. In fact finitely many \(l\)'s suffice as alternatives on all sufficiently late cutoffs. Otherwise for each \(j\) choose a cutoff tending to infinity failing the bound at every \(l\) from \(\log_2 k\) to \(j\), contradicting the preceding subsequence conclusion. Hence (186) holds with \(L=n_l,\ t=n_l/k\), \(L/d_N\) bounded. This proves the assertion. \(\square\)


**PROVED clarification.** In place of the first hypothesis of (210), one needs only a bounded \(\limsup_N\) of the ordinary cube purity at one fixed dyadic starting size after the discarded scales. Start (211) there. In the diagonal subsequence omit the \(F_N\)'s entirely, and use (213), which involves just the \(P_j\)'s. This also shows why a pressure-per-site limit depending on the cutoff causes no difficulty.

### A blocked version and its converse

**PROVED for the represented \(SU(2)\) histories with S, common top and the rectangular convention of (200).** Let \(\delta_{l,a,N}^{\rm obs}\) be TV from the **relative half-shift**, with the usual two slabs of half-width \(r_l/16\), on (209). Any of the following inputs suffices.
\[
        \boxed{\displaystyle
                \sum_{l\ge0}\sum_{a=1}^3
                     \limsup_N \delta_{l,a,N}^{\rm obs}<\infty .}           \tag{216}
\]
One can replace TV by one minus the Hellinger affinity in (216). Either input follows in particular from an upper bound \(C(1+l)^{-1-\eta}\), \(\eta>0\), at the indicated dyadic scales, on all three corresponding limiting upper distances. This last rate is only a negative power of the logarithm of the physical side.

In fact, reconstruct the two raw central slices by the separate local conditional samplers as in (174). The dimensions in (209) are within a factor four, so the sum of errors there is \(C_m e^{-c_m r_l}\). The second kernel can be used with a translated input and translated output. The exact conditional versions on the rectangle are equivariant by simultaneous symmetry, or one can average over the two choices of half-shift in the individual approximation to the conditional kernel before using it. To see the approximation point explicitly, replace the true joint conditional law of the raw windows given the two coarser records by the product of their respective one-record conditional laws, as in (84); the bounds on conditional dependence from (117) give the above error. Each such conditional law intertwines translations by disintegration, and successive products retain the property. On applying the kernels to the shifted observed experiment the reconstructed raw law is thus the shift of the original reconstruction, within the same error of the shifted raw law. The triangle inequality and data processing give
\[
       \epsilon_{l,a,N}\le \delta_{l,a,N}^{\rm obs}
                                      +2 C_m e^{-c_m r_l}.
\]
For the Hellinger version use \(h^2(\mu,\nu)=1-\int\sqrt{d\mu\,d\nu}\), the squared \(L^2\) distance of square roots divided by two. It decreases under kernels by conditional Cauchy–Schwarz and is bounded by TV, and \(h\) satisfies the triangle inequality. On the raw slices \(h^2=\epsilon_{l,a,N}\) exactly. Hence
\(\epsilon_{l,a,N}\le 2 h_{\rm obs}^2+8 C_m e^{-c_m r_l}\).
The initial pressure bound follows from (91), or use the initial purity estimate just discussed. This proves sufficiency from (210).

Conversely, if (186) is available uniformly with bounded \(L/d_N\), the observed defects in (216) are exponentially small in \(r_l\) for large \(l\). Indeed use (195)–(199) with the spatial period along the shift now \(4n\), \(n=r_l d_N\), and spectator lengths \(n\) or \(2n\). In detail choose the scale parameter of (195) to be \(2n\), so the transverse range is \([n/8,4n]\) and \(s\le n/8\). Choose \(t'\in[n/3,n/2]\) divisible by \(M!\) as before. Vary the argument \(m'\) of (199) over \([n,2n]\). All transverse lengths, including \(t',2t'\) for the transverse readings, lie in the required range. Interpolate to \(2n\) exactly as after (199), multiplying the sample origin and spacing scales by four, still taking multiples of \(M!\) and rounding as there. Thus the odd trace normalized by \(\lambda_0^{t'}\) is exponentially small. Since \(2g\ge n/2\) for the enlarged raw windows, (2) and the forward kernels give the claim. This also proves the corresponding converse for (210) under the first pressure bound. Consequently (216) and (200) are equivalent tests in this common-top setting. The equivalence is between the tests, without asserting necessity of either for the original cube target.

**GUESSED input, unproved.** I do not have (216) from the appendix. In particular \(Y_{ij}\) is the *same* skew partition function in the two readings in (208), but the **ordinary** partition functions need not agree. The required small quantity for the one-sided comparison is the defect on the longer shifted circle. Measuring instead on the other reading reverses the inequality. Symmetry of an equal-sided box alone cannot justify that substitution.


### One shape, arbitrarily near a doubled side

**PROVED.** For any fixed \(a>1\), put \(s_v=4\lceil a^v\rceil\), starting sufficiently far along the sequence. It suffices that
\[
          \sum_v\limsup_N
              \delta^{\rm obs}_N(s_{v+1},2s_{v+4},s_{v+2},s_{v+3})<\infty,   \tag{217}
\]
where the first axis is time, the second is shifted by half its length, and the other notation and hypotheses are as in (216). Thus one limiting aspect \((1,2a^3,a,a^2)\) suffices, for example exactly \((1,16,2,4)\) with \(a=2\). The criterion with \(a\) near one has a time and two spectators all of nearly the same size.

For proof use at step \(v\) the sorted physical lengths \((s_v,s_{v+1},s_{v+2},s_{v+3})\), growing the first to \(s_{v+4}\), then cyclically permuting the axes. All such lengths in partition functions are multiplied by \(d_N\). Define \(P_v,L_v\) as for (211), using the loss of the first purity on the actual increase, which may differ from doubling. Formula (208) at the end of that increase gives (211) with the sole shift measurement in (217). Reconstruction as in (216) gives summable limiting upper \(D_v\)'s after discarding finitely many scales. An initial \(P_v\) is bounded by the pressure comparison from the fixed reference cube. Thus (212) holds again.

For use in (214), when one side \(x\) grows to \(u x\), \(u\ge1\), the drop in pressure per site is bounded by \(C_a P_v/V_v\). For \(u\le2\) this follows by comparison to doubling. In general bound \(u=s_{v+4}/s_v\) by a fixed power of two and use that the purity is nonincreasing along its own axis. Since \(V_v\) grows geometrically up to bounded factors, the limiting value of \(V_v(f_v-f_w)\) for any fixed \(w>v\) is bounded independently of \(v,w\). One may take a limsup throughout. To bound the log thermal ratio at time \(s_v/(2k)\) rounded to lattice steps with transverse lengths \((s_{v+1},s_{v+2},s_{v+3})\), start the pressure comparison a fixed number of steps earlier, when the largest side is below \(s_v/(3k)\), and end when the shortest side exceeds \(2s_{v+3}\). The volume factors are bounded in terms of \(k,a\) alone for the earlier box relative to the tested one. This gives the analogue of (214). The vanishing loss in (212) now compares exponents \(1\) and \(s_{v+4}/s_v\to a^4>1\) in the purity of the ordered list. For a nonconstant list of positive limiting entries, \(2\log\sum u_j^z-\log\sum u_j^{2z}\) is strictly decreasing in \(z\), by strict log convexity. Thus the proof of (215) still works, with the same uniform bound on the number of surviving modes.

We detail why a box with these unequal transverse sides suffices. For any fixed \(b_0>1\), suppose \(w_i\in[L/b_0,L]\), \(t\ll L\), and \(A_t(\boldsymbol w)\le H\), at the cutoff in question. Divide every partition function by \(\lambda_0(\boldsymbol w)^{V/\prod w_i}\) as in (190). On increasing all the transverse lengths to \(L\), the normalized trace at time \(t\) is at most \(H^{b_0^3}\), by the power comparison. At time \(L\), it is at least \(c_{H,b_0}>0\) after these increases. To check the latter, begin with at least one, and when increasing side \(w_i\) first bound the trace with that side halved and rounded down. Use the halved side as time, \(L\) in place of the old \(w_i\) in the transverse triple, and the other two transverse sides, each unchanged or increased. The former time length \(L\) thus supplies the missing transverse length, and \(\lfloor w_i/2\rfloor\ge t\). The upper bound \(H^{b_0^3}\) applies. Log convexity as in (191) gives the required lower bound. Hence at the final spatial cube the normalized leading base to power \(L-t\) is at least \(c_{H,b_0}/H^{b_0^3}\). The ordinary \(A_t(L,L,L)\) is bounded by \(H'\) depending on \(H,b_0\) alone. We may first fix \(b_0\) in terms of \(a\), then \(H>e^C\), then \(k\) large enough for \(K(H')\). Apply this comparison with \(L=s_{v+3}d_N\) and \(t=\lfloor s_v d_N/k\rfloor\). The same finite-list argument after (215) proves (186) and the claim. Rounding the shorter times in the spectral limits does not affect the argument, by the summable bound there with a slightly earlier comparison time.


## The exact shape \((1,2,1,1)\) and an integral test

**PROVED.** There is also a single fixed-shape criterion at \(a=1\), using lengths that vary continuously in physical units after taking the cutoff limit. This is first a criterion for **ordinary Wilson slices**. It uses only a shift measurement, and no adjustable thickening of the long side. On the box
\[
                      (n,2n,n,n),\qquad n=\lfloor x d_N\rfloor ,
\]
let \(h_N(x)\) be the Hellinger distance \(h\) from shifting the second of two opposite raw slices by \(n\) in direction 2. Use the nearest lower multiple of four for \(n\) here and throughout this test to have exact opposite slices. In particular
\[
                         h_N(x)^2=1-Y_{12}/Z .
\]
At the common top parameter assume a finite limiting upper pressure error at some fixed large reference cube as in the first part of (210). Then
\[
         \boxed{\displaystyle
               \sup_{R>x_0}\limsup_{N\to\infty}
                         \int_{x_0}^R h_N(x)\,\frac{dx}{x}<\infty}            \tag{218}
\]
for any sufficiently large fixed \(x_0\) implies (186) at a bounded physical size, hence the original assertion. For example it suffices to bound the limiting upper TV for these slices by \(C(1+\log x)^{-2-\eta}\), \(\eta>0\), for every large real \(x\). Indeed \(h^2\le d_{\rm TV}\) and the interval of integration is compact before the limsup, so apply Fatou to \(1-h_N\). Conversely, (186) at a bounded physical size gives (218), by (195)–(199) and the raw trace formula. The transverse ranges in this application are contained in those used for (216).

The exact aspect has a complication. On the base cube the two ordinary readings in (208) coincide. One needs to control a **derivative** of their difference. Positivity in a spectator direction gives the needed one-sided derivative inequality. All derivatives below are derived from finite-volume transfer, with no continuum theory assumed.

### Differentiation of the limiting functions

**PROVED.** Start with any cutoff subsequence. Use physical side variables \(a_i\) strictly larger than the reference side \(r_0\). Subtract the bulk term \(V f_{\beta,\infty}\) in logs, where \(V\) is the actual fine volume. Equivalently divide partition functions by its exponential. Denote by \(Z_0(\boldsymbol a)\) the subsequential limit of these normalized ordinary partition functions and by \(Y_0(\boldsymbol a)\) the analogously normalized skew functions on \(2_2\boldsymbol a\), with twist along direction 2 in closing direction 1. Here \(Y_0\) takes **base** lengths as arguments. Select the subsequence and smooth representatives as follows.

On any compact subrectangle in \(a_i>r_0\) the normalized ordinary functions are between one and a fixed finite bound. This follows by monotonicity of the pressure per site, using the first part of (210). This holds for the doubled lengths also. In one varied side, after the volume normalization the functions are sums of powers of positive bases, in physical units, with coefficient one. For \(Y_0\) before taking the limit, in each of its first two base variables use (198). The resulting sums in that variable have coefficients \(+1,-1\), bounded in absolute sum at every exponent by the corresponding ordinary power trace. In either spectator variable they have positive coefficients and positive bases. In fact the transverse graph now has the skew identification entirely inside it. The transfer in the spectator axis is built by the same site-gauge projection and product of link factors as before (2), with the spatial plaquette sum over this graph. Its powers give this skew partition function and are bounded by the ordinary one at integer lengths, using the original direction of the twist.

For the grid of base lengths in multiples of \(4/d_N\), interpolate in **one variable at a time** by the real positive-base powers, holding the rest on the grid. The bounds just obtained imply uniform bounds on this interpolation and every fixed number of its derivatives in the varied variable on the compact subrectangle. Indeed move each endpoint slightly out, still in the domain, and use
\[
             b^x|\log b|^j\le C_{j,\eta}
                                  (b^{x-\eta}+b^{x+\eta})\quad(b>0).
\]
At nongrid endpoints use the adjacent grid bounds on the sums of absolute powers and log convexity. Thus all first differences are bounded by a constant times the mesh. By a diagonal subsequence on dense grids the functions converge locally uniformly, including with arguments rounded to the grid. The limits are continuous with continuous partial derivatives of all pure orders. For the first order, at grid points approximate the derivative by a difference quotient with step tending to a fixed small \(\delta>0\), incurring \(O(\delta)\) from the second derivative bound. The difference quotients converge locally uniformly to the corresponding continuous quotients, and as \(\delta\downarrow0\) these form a uniformly Cauchy family by the same bound. Integration along a grid line and passage to the limit identifies the limit as the partial derivative. Apply the argument successively to the pure derivatives. In particular the functions are jointly \(C^1\), and derivatives along the diagonal obey the ordinary chain rule. This construction uses no analytic interpolation jointly in the sides.

Write \(z=\log Z_0\). Write \(p_i=2z-z(2_i\boldsymbol a)\) as functions of the base tuple. The bulk terms cancel. They are nonnegative with \(\partial_i p_i\le0\) and \(z\) is convex in each side separately. Put
\[
 \begin{array}{ll}
   u(\boldsymbol a)=1-Y_0(\boldsymbol a)/Z_0(2_2\boldsymbol a),
       &0\le u\le1,\\
   P(x)=p_1(x\mathbf1),\qquad B(x)=-x\,\partial_1 p_1(x\mathbf1)\ge0,
       &U(x)=u(x\mathbf1),\\
   F(x)=z(x\mathbf1),\qquad \rho(x)=F(x)/x^4,
       &\dot f(x)=x f'(x).
 \end{array}                                                       \tag{219}
\]
In particular \(h_N^2\to U\) locally uniformly on this subsequence, so (218) gives a common bound on \(\int_{x_0}^\infty\sqrt U\,dx/x\). We may increase \(x_0\) to have \(x_0>2r_0\).

Define \(S(x)=F(x)-x\partial_1 z(x\mathbf1)\). By permutation symmetry and the pressure comparison,
\[
        -x^4\dot\rho(x)=4 S(x),\qquad
                       0\le S(x)\le P(x)+B(x)/2 .                 \tag{220}
\]
Indeed the lower bound follows from the first equality. For the upper write \(f(t)=z(t,x,x,x)\). Then \(B/2=x(f'(2x)-f'(x))\), and \(x f'(2x)\ge f(2x)-f(x)\) by convexity.

### A local derivative budget

**PROVED.** Put
\[
             W(x)=1+P(x)+\int_{x/2}^x(P(v)+B(v))\,\frac{dv}{v}.
\]
At the diagonal \(\boldsymbol a=x\mathbf1\),
\[
 \begin{split}
     x|\partial_1 u|&\le C W(x)\sqrt U,\qquad
     x\partial_3 u\ge -C W(x)\sqrt U,\\
     x|\partial_1 p_2-\partial_1 p_1|&\le C W(x).
 \end{split}                                                       \tag{221}
\]
The same spectator estimate holds for direction 4. The constants here are absolute. We verify carefully the dependence on the scale. In particular the budget uses **only past scales** and the current \(P(x)\).

At a fixed \(x\) first take the prelimit power sums with the base diagonal rounded to a common grid length \(x'\to x\). Further divide the normalized partition functions by the exponential of their **physical** volume times the normalized log pressure per physical volume of that grid cube, namely the prelimit value of \(\rho(x')\). Use this same number as a constant when differentiating any of the lengths at the tuple in question. At the cube this makes the ordinary normalized sum one, and on each singly doubled cube the sum is \(e^{-P_N(x')}\), where \(P_N\) denotes the corresponding purity. It changes neither the \(p_i\)'s nor \(u\). All bases in any variable on these boxes are at most one in this normalization. Indeed increase that length without bound, using that the ordinary pressure per site is at most the cube value. A base greater than one would violate the resulting upper bound one. For the positive spectator sums of the skew box use their domination by the ordinary pressure. For signed sums in time use the ordinary list with the signs removed.

In the variable \(y\) equal to a short side at \(x'\), or the **base** length of a doubled side at \(x'\), the log of the ordinary sum with \(y\) decreased to \(x'/2\) is bounded by
\[
                         C (x')^4\big(\rho_N(x'/2)-\rho_N(x')\big)
\]
when \(x'/2\) is on the grid. We can take \(x'\) divisible by two grid steps in this argument, since all the same limits result. Use the cube with the shortest side as comparison. The bound holds also for the skew spectator sum. By (220) the limiting upper bound is at most \(C\int_{x/2}^x(P+B)\,dv/v\). It follows that the ratio of the short-exponent sum to the ordinary sum at \(y=x'\) is at most \(\exp(C W(x))\) on sufficiently late sequence members, simultaneously for these finitely many lists.

In more detail, weight the ordinary bases \(b\in(0,1]\) by \(b^{x'}\) divided by their sum at \(x'\). The variable \(T=-x'\log b\ge0\) has exponential moment at \(1/2\) at most \(\exp(C W)\). Hence its first two moments are at most \(C_j W^j\), by integrating the tail bound \(\min(1,\exp(CW-t/2))\) on \(T\ge t\). The same bounds hold for the skew spectator list divided by the **ordinary** sum at \(x'\), since its mass is at most one and the same exponential estimate applies. These estimates apply to derivatives of the power lists, since differentiating in \(y\) multiplies by \(-T/x'\). In particular the difference of the two partial derivatives of \(p\) in (221) satisfies the stated estimate, using the ordinary lists. The common volume normalization cancels identically in that difference.

For \(u\) in direction 1 its numerator after writing it as a single fraction is twice the ordinary sum restricted to negative translation sign. This sublist has mass \(u/2\) in the ordinary weights. Cauchy–Schwarz with the second moment thus bounds its first derivative, divided by the ordinary sum, by \(C W\sqrt u/x'\). Differentiating the denominator costs at most \(C u W/x'\). This proves the first estimate of (221) in the limit.

For the spectator direction the same moment bounds show that in the limiting interval \(x\le y\le x+c x/W\),
\[
                |\partial_y^2 u|\le C W^2/x^2 .
\]
In fact the differentiated sums up to order two, relative to the ordinary sum at \(x'\), have the bounds just proved even on increasing \(y\), since \(b\le1\). On this short interval the ordinary denominator stays at least half its value at \(x'\), using the first derivative bound and choosing \(c\) small. Use the quotient rule and then take limits. Now \(u\ge0\) throughout. For \(U>0\), Taylor's estimate at \(y=x+c x\sqrt U/W\) implies \(x\partial_3 u\ge-CW\sqrt U\). At \(U=0\) the derivative vanishes at this minimum. This proves (221). The positivity in the spectator direction enters the moment estimate, and the sign restriction in direction 1 enters a different estimate.


### Integrating out the shape change

**PROVED.** At the diagonal,
\[
      (1-U)(\partial_1 p_2-\partial_1 p_1)=\partial_2 u-\partial_1 u .
\]
To see it, the normalized \(Y_0\) is invariant under exchange of the first two base arguments by (198), so their first partial derivatives of \(Y_0\) agree there. In the quotient defining \(u\) only the difference of derivatives of the ordinary denominator remains. Use \(z(2_2\boldsymbol a)=2z(\boldsymbol a)-p_2(\boldsymbol a)\) and permutation symmetry. This calculation does not divide by \(1-U\). Also
\(\dot P=-4B+3x(\partial_1 p_2-\partial_1 p_1)\)
by symmetry, and \(\dot U=x(\partial_1 u+\partial_2 u+2\partial_3 u)\). Thus
\[
 \begin{split}
       \dot P-3\dot U+4B
           &=3x U(\partial_1 p_2-\partial_1 p_1)
                                    -6x(\partial_1 u+\partial_3 u)\\
           &\le C\sqrt{U(x)}\,W(x).                              \tag{222}
 \end{split}
\]
This gives an integral inequality even if the affinity is arbitrarily small at some scales.

For clarity set \(J(x)=1+\sup_{x_0\le y\le x}P(y)+\int_{x_0}^x B(v)\,dv/v\). The terms on \([x_0/2,x_0]\) in (219)–(221) have a common finite bound by the compact estimates. Thus \(W(x)\le C_0 J(x)\). Integrate (222) first to any \(y\le x\), bounding the endpoint contribution of \(3U\) by three. Using \(P,B\ge0\) once for the supremum and once for the integral gives
\[
                  J(x)\le C_1+C_2\int_{x_0}^x\sqrt{U(v)}\,J(v)
                                                              \frac{dv}{v}.
\]
The right side has log derivative with respect to \(\log x\) at most \(C_2\sqrt U\), by the inequality itself. Consequently (218) implies
\[
                 \sup_{x\ge x_0}P(x)+
                    \int_{x_0}^\infty B(x)\,\frac{dx}{x}
                                        \le C_3<\infty ,          \tag{223}
\]
with the same bound for every selected limit. The finite initial terms may depend on the reference cube, and \(C_3\) also on the bound in (218).

Choose \(x_j\to\infty\) with \(B(x_j)\to0\). At time \(x_j/(2k)\) and spatial cube \(x_j\), for any fixed integer \(k\ge1\) the limiting upper log thermal ratio is bounded in terms of \(k\) and \(C_3\) alone, for all large \(j\). Indeed its purity is at most the physical volume times twice \(\rho(x_j/(2k))-\rho(x_j)\), by comparing the two pressures to the enclosing and enclosed cubes. Equation (220), integrated using (223), bounds this product by a constant depending on \(k,C_3\). The same holds with \(4k\) in place of \(2k\). These assertions concern cutoff limits at each \(j\), with rounding to the grid as above.

We obtain the counterpart of (215), with \(e^{C_3}\) in place of \(e^C\). Suppose it fails for a fixed \(k\). Choose offending boxes along \(j\to\infty\) and cutoffs tending to infinity on the selected subsequence, sufficiently late at each \(j\) to have \(B_N(x_j')\to0\), \(P_N(x_j')\le C_3+o(1)\), and the preceding short-time bounds, with primes denoting grid points tending to the desired sizes within each cutoff limit. In \(B_N\) take the indicated pure derivative of a power sum at the grid point. Its convergence follows from the first part of this proof. Use \(u_i=(\lambda_i/\lambda_0)^{x_j'd_N}\) in decreasing order. The sum of \(u_i^{1/(4k)}\) is bounded uniformly along this choice by the short-time estimate, using the lower grid endpoint for the short time. Thus as before we can pass to limiting ordered entries \(u_i^*\) and their sums of powers near \(z=1,2,1/k\), including first and second derivatives at \(1,2\). For derivatives the additional log factors are absorbed by lowering the exponent a little, since the positive entries are at most one. More explicitly \(u_i^{1/(4k)}\le C_k/(1+i)\), and \(u^z|\log u|^j\le C_{j,\eta}u^{z-\eta}\) on \(0<u\le1\). Use zero contribution from zero bases. With \(\ell(z)=\log\sum_i(u_i^*)^z\) we now have
\[
                          0=2(\ell'(2)-\ell'(1))
\]
by \(B_N\to0\). This requires equality of all positive entries, by strict log convexity otherwise. As in (215) the positive entries are ones and there are at most \(e^{C_3}\) of them. This contradicts failure of the bound at \(1/k\).

Choose \(H>e^{C_3}\) and then \(k>K(H)\). The same compactness argument as after (215) gives (186) uniformly. In detail, if no fixed physical upper bound on the witness size works eventually, choose successive cutoffs with no witness of physical side at most \(j\). Pass to one of the subsequences used in (219). On that subsequence a **fixed** sufficiently large \(x_j\) from (223) gives a witness on all late members by the bound just proved, with time rounded down and spatial side rounded to its grid value. This is a contradiction. This finishes the proof of (218). \(\square\)

**GUESSED input, unproved.** Estimate (218) would be enough in the original common-top problem. It is a criterion at the Wilson level. The integral is over real physical scales after the cutoff limit on compact intervals. For (216)–(217) the observation level can instead be fixed throughout and the periods are discrete. I have not deduced (218) just by comparing the values of the ordinary partition functions at the exactly symmetric base cube.


## The signal can be distinguished inside a finite part of space

**PROVED.** This section strengthens (168) in two ways. It localizes the test and shows that distinguishability persists even if one first forms an infinite spatial **weak limit of the blocked laws**. In general this would not follow merely from TV tending to one on entire finite tori.

Use the full parameter convention of (168). Let \(p\) be the scheduled time period, \(N>m\) and \(m\) sufficiently late but fixed. Take a spatial cube of physical side \(L\), a multiple of four, inside the slabs, with the ambient spatial sides at least \(8L\) and at least \(p\). Denote the observed restrictions there by \(A_L,B_L\), using half-open spatial coordinates for base points. Write \(Q_L\) for their joint law and \(Q_L'\) for its counterpart when the **whole second slab is shifted by one physical unit before restriction**. The letters \(Q_L\) here denote marginals of the ambient experiment. Then
\[
             \boxed{\displaystyle
          1-d_{\rm TV}(Q_L,Q_L')\le C_m e^{C p}/L .}              \tag{224}
\]
The constants are independent of \(N\) and of all spatial periods. No spatial ergodicity assumption enters. A second estimate, for every fixed \(0<\eta<1\), is
\[
      \sup_{\pi_1,\pi_2}
                    \int\sqrt{dQ_L\,d(\pi_1\otimes\pi_2)}
                                   \ \le\ e^{-c_\eta L^{3-\eta}}             \tag{225}
\]
for \(L\ge C_{m,\eta}\exp(C_\eta p)\), with arbitrary probability factors. Constants in the proof may depend on the history. We keep the size requirements explicit up to such constants. In particular (224)–(225) concern spatial lengths which can be much larger than the time period.

The argument is in four steps. First the reverse comparison can use short, well-separated initial path segments even under a tilt costing almost the spatial volume in log. Second, Wilson reflection compares local tests on large tori with mirrored tests on eight pieces of a smaller torus, with a surface cost. Third, low information under a change of probability on one piece would give low information on the whole smaller torus. Finally a common part of the two possible placements would have just such low information by spatial reflection.

### 1. More choices of comparison scale and stability under changes of probability

**PROVED.** The proof of (145) gives the following flexibility. For every fixed \(0<\xi<1/10\) and all sufficiently late \(h\) depending on \(\xi\), one can use
\[
 \begin{split}
       d_h^{1-\xi}\le d_\circ\le d_h^{1-\xi/2},\qquad
       \rho=1/d_\circ,\qquad
       r_k=\lfloor d_k^{\xi/32}\rfloor\quad (k\ge h).
 \end{split}                                                       \tag{226}
\]
At these choices (145) has right side \(C_\xi e^{-c_\xi d_h^{1-\xi}s}\). In the many-source estimate (164) one may use the exponent \(c_\xi d_h^{1-\xi}s\,|I|\) when \(s\ge\rho\), with sources separated by at least \(20s\) in **four-dimensional** physical max-distance, and the same common-pin and target-distance conditions. Here and below one may raise the lower bound on \(s/\rho\) by any necessary absolute constant. We will only use ratios tending uniformly to infinity.

Here are the checks for these changed scales. Choose the first denominator at least \(d_h^{1-\xi}\). It satisfies the upper bound in (226) and divides \(d_{h-1}\) for late \(h\), since \(\log l_{j}/\log d_j\to0\). For every \(k\ge h\),
\[
        \rho d_k\ge d_k^{\xi/2},\qquad
    \frac{\rho d_k}{b_k^C r_k^4}\longrightarrow\infty
                 \quad\text{uniformly for each fixed }C .
\]
Thus all forward radii used in (147)–(150) are \(o(\rho)\), including the forest radii at the preceding level. The proof of (148) has the same uniform pressure bound, since \(n_c\) only increased. The exponents \(D_i\) in (151)–(157) are powers of \(b_k\), and \(r_k\) still grows faster than every such power. In (153) one has \(r_k/R\gg r_k^{1/2}\), even after polynomial prefactors in \(r_k,b_k\). The displayed separation ratio gives exactly the absorption of extra points and of log-ratio errors in (155), now with \(r_k\) in place of \(r\). The log count \(O(\log b_k)+O(b_k/k_0)\) per mark for (156) is still \(o(H_k^{1/5})\), and the \(O(d_k^4)\) choices per region cost \(O(b_k)\) in log, absorbed by \(r_k^{1/2}\). We need only the \(k\ge h\) case here.

The periodic partitions for (158) exist because \(\rho d_k/r_k\to\infty\), and the new read bound is \(C\sum_{k\ge h}d_k^{-1+\xi/32}=o(\rho)\). In (159) the loss summed in \(k\) is now at most \(C_\xi\sum_{k\ge h}(1+\Lambda)d_k^{-\xi/64}\), still at most \(d_h^{-c(\xi)}\) for a fixed \(c(\xi)>0\). This suffices since it is \(o(\exp(-(\log b_h)^3))\) as used in (161). That proof, including the one using the unchanged conditional in (163), is otherwise identical. The common-sign estimate uses only disjoint initial segments contained in the radius-\(s/2\) neighborhoods of the sources. These are disjoint at the stated four-dimensional spacing, with every peer and all missing coarse inputs at distance at least \(s\) as before. The departure count is a fixed positive multiple of \(s/\rho\). These checks prove the variant of (145), (164) claimed in (226). In particular no rate constants from a level depending on the *ambient volume* were used.

**PROVED.** On a torus of spatial side \(2L\), all three axes, time \(p\), take the usual observations \(A,B\) on the full slabs. Use \(Q\) for the whole history. Let \(R\) be obtained by a density depending only on \(A,B\) with
\[
        dR/dQ\le e^{D_*},\qquad D_*\le C_* L^{3-\eta}.
\]
For every fixed \(C_*<\infty\), sufficiently late fixed \(m\) as in (168), and \(L\ge C_{m,\eta,C_*}e^{C_\eta p}\) a multiple of four,
\[
                          I_R(A;B)\ge c e^{-C p} L^3.             \tag{227}
\]
The threshold for \(m\) need not depend on \(\eta\). We show where to use the flexibility of (226).

The first line of (111) holds with \(D_*\) in place of \(\log(1/\alpha_0)\), by the same proof and (146). To go down to \(A,B\), use the history widths \(w_h=p b_h^{-3/2}\) of (168). Keep (144) and the two estimates of (142) with \(D_*,e^{D_*}\) in place of \(\log(1/\alpha),1/\alpha\). The proof of the tilt step there used only the dependence on \(A,B\) and the upper bound on the density. For the first estimate it is enough to retain **only short initial segments** in proving (143) and to take the peers at the shorter corresponding separation. All the missing coarse inputs must still be included in \(D_i\) so that the tilt is fixed under a source flip. Their distance and that of the opposite window remain at least \(w_h/2\).

Choose \(\xi=\eta/100\) and a fixed starting level \(h_0(\eta)\) sufficiently large for (226), enlarged below if needed. For \(m<h<h_0(\eta)\), use (164) with \(s=w_h/2\) as in (168), and the first bound in (142). The total conditional entropy cost over these steps is bounded by
\[
           C L^3 e^{-c p b_m^{3/2}}+
                                    C_\eta(1+p)^C D_* .
\]
This uses (141) for only finitely many levels. At levels \(h\ge h_0(\eta),\ h>m,\ d_h\le L^5\), take \(s=p d_h^{-1+2\xi}\). We have \(s\le w_h/2\) and \(s/\rho\ge p d_h^\xi\). Color the required sites greedily at separation \(20s\) in four dimensions. The number of batches is at most \(C(1+s d_h)^4\), the bound on the number of sites in an excluded max-ball. We use \(K_i=Q(X_i\mid Z_*)\) at all these distances. The short-segment estimate in (226) and the proof of (142) give per batch the bound
\[
               \sum_{i\in J}\mathbb E_R e_i
                    \le C_\xi |J| e^{-c_\xi p d_h^\xi}+D_* .
\]
In (144) summing the first term costs at most
\[
             C_\xi L^3\!\sum_{h\ge h_0(\eta)}
                       p b_h^C d_h^4 e^{-c_\xi p d_h^\xi}.
\]
Choose \(h_0(\eta)\) sufficiently large that this is less than one eighth of the lower bound \(c(2L)^3 e^{-Cp}\) from (146), uniformly in \(p\), by geometric mesh growth. The \(D_*\) terms, including the factors \(b_h^C\), cost at most
\[
                 C_\eta(1+p)^4 D_* L^{40\xi}(1+\log L)^C .        \tag{228}
\]
Here every batch carries the same cost regardless of its number of sites. It is important that the short distance used in the coloring **decreases** with the fine mesh.

Finally for \(d_h>L^5\), taking \(L\) large enough that \(h\ge h_0(\eta)\), return to \(s=w_h/2\). Use singletons if desired, the second bound of (142) and the rate of (226). The cost is at most
\[
        C_\xi L^3 e^{D_*}
                    \sum_{d_h>L^5} p b_h^C d_h^4
                                e^{-c_\xi p d_h^{1-2\xi}},
\]
since \(d_h^\xi\gg b_h^{3/2}\). This is \(o(e^{-Cp}L^3)\) uniformly for \(p\ge1\) and the indicated \(D_*\), as \(5(1-2\xi)>3\). The earlier first term \(C L^3 e^{-c p b_m^{3/2}}\) can be made less than an eighth of the thermal lower bound by taking \(m\) sufficiently late independently of \(\eta\). All terms proportional to \(D_*\), including (228), are also absorbed when \(L\ge C_{m,\eta,C_*}e^{C_\eta p}\), since \(40\xi<\eta\). The history chain rule of (144) and projection onto the raw slices now give (227). \(\square\)


### 2. Spatial compression and separation at a surface cost

**PROVED.** At the same fixed time period \(p\), for arbitrary spatial sides \(M_i\ge p\) divisible by four and the matched \(p\)-cube parameters, transfer in any spatial direction \(i\) satisfies
\[
    \log A_{p d_N}^{(i)}\le C p\,M_j M_k,\qquad
    0\le p_i\le 2\log A_{p d_N}^{(i)}
                         \quad (\{i,j,k\}=\{1,2,3\}).             \tag{229}
\]
Here \(A_t^{(i)}\) is the trace normalized by the leading power in direction \(i\) for transverse lengths \(p,M_j,M_k\) in physical units. The actual direction-\(i\) length in the second bound is \(M_i\). For the first, use the two raw central slices with direction \(i\) of length \(p\), and the proof of (169) up to its Hellinger estimate, with enlarged arrays of size \(O(p M_j M_k d_h^4)\) and widths \(b_h^{-2}\). All sides are at least \(p\), so (145) applies with unchanged constants. At the fixed terminal mesh the number of links is at most \(C p M_j M_k\). The second bound uses decreasing normalized powers. This proves (229), including for unequal spectator lengths.

First, for a test \(E\) of the observed arrays all of whose full forward reads lie strictly in a spatial cube of side \(L\), with **no time restriction**, let \(E^\#\) be its eight reflected copies imposed together on a torus of spatial side \(2L\). Reflections here are only spatial. Assume \(L\ge p\) and ambient sides \(M_i\ge2L\), all lengths divisible by four. With \(Q_{\rm sm}\) for the smaller law and \(Q_{\rm amb}\) for the ambient law,
\[
               Q_{\rm sm}(E^\#)\ge
                         e^{-C p L^2} Q_{\rm amb}(E)^8 .           \tag{230}
\]
To check the pressure cost, let \(f\) denote log partition function per fine site. Increase the spatial lengths \(2L\) together by powers of two, one side at a time, until all the \(M_i\)'s are exceeded. At spatial length \(a\) in an individual doubling (229) gives a drop in \(f\) at most \(C/(a d_N^4)\), since the volume is \(p a M_j M_k d_N^4\) with the current spectator lengths. By monotonicity and the geometric sum the difference \(f_{\rm sm}-f_{\rm amb}\) is at most \(C/(L d_N^4)\). Apply the reflection and compression argument of (92) in just three directions, with intervals of width \(L\). Keep **both** intervals after each compression as in (148). The initial power on the ambient probability is \(\prod_i K_i\), and the final power on the probability of all eight reflected tests is \(\prod_i(K_i/2)\), where \(K_i\) is the largest power of two with \(K_i L\le M_i\). The log cost is at most \(p\prod M_i\,d_N^4(f_{\rm sm}-f_{\rm amb})\) before taking roots. Since \(K_i\ge M_i/(2L)\), this proves (230). The product of the conditional probabilities of the eight tests given the top is the conditional probability of their intersection, by disjoint read cones. The reflected link laws use the pulled-back arrays, including inversion of reversed links. The equivariance is local since the cubes and the block grids are aligned.

A consequence for a marginal on read sets in such a cube is
\[
 D(R_0\|Q_{\rm sm}^{\rm loc})
       \ \le\ C\{1+p L^2 +D(R_0\|Q_{\rm amb}^{\rm loc})\}.         \tag{231}
\]
Indeed (230) after retaining just the original test gives \(P(E)\le e^a Q'(E)^{1/8}\) with \(P=Q_{\rm amb}^{\rm loc}, Q'=Q_{\rm sm}^{\rm loc}\), \(a=C p L^2\). Thus \(P\ll Q'\) and, for \(W=\log(dP/dQ')\),
\[
                    P(W\ge t)\le e^{8a/7-t/7}.
\]
Use \(Q'(W\ge t)\le e^{-t}P(W\ge t)\) in the event comparison. The exponential moment under \(P\) of \(W_+/14\) is at most \(1+e^{8a/7}\) by tail integration. Jensen's entropy inequality as after (163) bounds \(\mathbb E_{R_0} W_+\) by \(C(1+a+D(R_0\|P))\). Factoring the densities proves (231).

Second, suppose two spatial intervals in one axis, including their observed full reads, leave two gaps each of physical width at least \(2p\). Include **both** slabs or the full time period in each. On a torus of spatial side \(2L\), the joint law on the intervals is bounded above as a measure by
\[
                         e^{C p L^2}\,\pi\otimes\pi'               \tag{232}
\]
for some probabilities on the two intervals. Use integer raw gap widths at least \(2p d_N\). In (202) the two intervals may have different lengths, and the two gaps may have different lengths \(g,g'\). Use \(v_i=(\lambda_i/\lambda_0)^g,\ v_j'=(\lambda_j/\lambda_0)^{g'}\) in the two factors there. For each interval the integral of its envelope is at most \(A_{g/2}^{(i_0)} A_{g'/2}^{(i_0)}\), with \(i_0\) the axis, since its own internal path operator is still a contraction after normalization. The cyclic normalizer is at least one. Bound the two envelope integrals by (229), and apply the separate forward kernels. This proves (232). For any marginal \(R_0\) on the two sets with relative entropy \(D_0\) to the actual corresponding marginal, we conclude
\[
                       I_{R_0}(\text{set 1};\text{set 2})
                                       \le D_0+C p L^2 .           \tag{233}
\]
Use (232) in the relative entropy to its comparison product and minimize over products. Neither an upper density against a flat prior for the entire raw slice nor independence between touching boundary variables is being asserted.

### 3. Local information cannot be small under a low-cost tilt

**PROVED.** For \(Q_L\) in (224), on the same size range as (225), every probability \(R_0\) on the observed cube with \(D(R_0\|Q_L)\le L^{3-\eta}\) satisfies
\[
                        I_{R_0}(A_L;B_L)\ge c e^{-Cp} L^3 .        \tag{234}
\]
First prove it for the smaller cube within the spatial \(L\)-box obtained by removing a margin \(g\) on all faces, where \(g\) is a multiple of four of order \(p+1+R_m\) chosen to allow (230), (232) for the eight images. For example take \(g=4(p+\lceil R_m\rceil+4)\), and use \(L\ge 8g\). The observed links with bases in the remaining half-open core have all their reads strictly interior. If (234) holds there it holds on the original cube by projection and monotonicity, since entropy to the reference also decreases under projection. In the following use \(R_0\) for that core marginal, \(I_0\) for its information, \(\pi\) for the product of its marginals, and \(q_c\) for the **unmodified smaller-torus** core law.

Consider the core event
\[
                       E=\left\{\log(d q_c/d\pi)
                                              \le 2(I_0+2)\right\}.           \tag{235}
\]
Use the ratio of densities on the positive-density set of \(\pi\), excluding its complement from \(E\). All measures under consideration have densities relative to the finite product Haar by absolute continuity. We may treat \(I_0=\infty\) separately. Under \(R_0\) the expectation of the positive part of the log in (235) is at most \(I_0+2\). Indeed \(\log(dq_c/dR_0)_+\), with the positive part taken **after** the log, has expectation at most one by \(\log^+ t\le t\). The negative part of \(\log(dR_0/d\pi)\) likewise has expectation at most one. Add these bounds. Thus \(R_0(E)\ge1/2\). By applying the entropy bound to this event and its complement,
\[
                    Q_{\rm amb}(E)\ge e^{-2(L^{3-\eta}+\log 2)} .
\]
The loss \(\log 2\) bounds the binary entropy. By (230) the event \(E^\#\) has probability at least \(\exp(-D_*)\) on the torus of spatial side \(2L\), where
\[
                        D_*\le C(L^{3-\eta}+p L^2+1).
\]
For the required size range this is at most \(C_*L^{3-\eta}\) with a fixed \(C_*\). Tilt the smaller torus by conditioning on \(E^\#\), and denote its law by \(R'\). It is a tilt on the observations and (227) applies.

On each of the eight cores, the information under \(R'\) between its two records is at most
\[
                            D_*+2(I_0+2).
\]
Indeed compare to the corresponding image of \(\pi\), factoring the density through the unmodified \(q_c\) in the reflected coordinates. The relative entropy to the unmodified law is at most \(D_*\) by projection, and (235) bounds the second log ratio on the event. The product structure of \(\pi\) survives spatial reflection. The total correlation of the eight **combined** records under \(R'\) is at most \(7(D_*+C p L^2)\). Split the collection by the first axis into two groups of four, then by the second into pairs, then by the third into singletons. At each split (233) applies, and total correlation equals the sum of the two within-group total correlations and the mutual information between the groups, by factoring densities. Thus the information of all retained first records with all retained second records is bounded by the sum of the eight within-core informations plus this total correlation. To see it directly, compare to the product of all sixteen marginals and subtract the nonnegative total correlations within the first and second lists.

The omitted level-\(m\) links of the smaller torus number at most \(C_m (1+p)^2 L^2\), since the removed spatial volume is \(O(g L^2)\) and each slab has time width \(O(p)\). This also covers the reflected base-point convention with shifts by one link. Adding them back costs at most \(C_m(1+p)^2 L^2+D_*\) in mutual information. Indeed use as comparison product the two tilted retained marginals, each extended by independent product Haar on its omitted links. The conditional log density of omitted links under the **untilted** law against Haar is bounded above by a constant per link by the last noise bounds. The added conditional relative entropy of the tilted law to the untilted one is at most \(D_*\) by the chain rule. This proves the claim without a uniform per-link density assumption under conditioning on \(E^\#\).

It follows from (227) that
\[
               c e^{-Cp}L^3\le 16 I_0+C_m(1+p)^2 L^2+C(D_*+1).
\]
Enlarge the lower bound \(C_{m,\eta}\exp(C_\eta p)\) on \(L\) to absorb the last terms. This proves (234). To obtain (225), for any candidate product of factors let \(a\) be its Hellinger affinity with \(Q_L\). If \(a>0\), the normalized geometric mean \(R_0\) of the two laws has sum of divergences to those laws exactly \(-2\log a\), by multiplying the two density ratios. This formula also follows by using a common dominating measure, and both logs are integrable since each negative part has integral at most one and the sum is constant. The second divergence dominates the information under \(R_0\). Thus either the first divergence exceeds \(L^{3-\eta}\), or (234) applies. This proves (225) after adjusting constants and the size threshold.


### 4. An interior common part and its translations

**PROVED.** Let \(\alpha=1-d_{\rm TV}(Q_L,Q_L')\). We may take \(L\) larger than \(C_m\exp(Cp)\) with constants to be specified by the bounds below, since (224) otherwise holds by increasing its constant. We can assume \(\alpha\ge1/L\). Normalize the minimum of the two observed densities by \(\alpha\), and call the resulting law \(R\). Let \(l=4\lfloor L/16\rfloor\). Form \(R_0\) on a cube of side \(l\) by averaging restrictions of \(R\) over translations of this smaller cube in direction 1 by consecutive **even** physical steps within the interior of the original cube, translating the records back. Use an interval of offsets of length between \(L/4\) and \(L/2\), leaving at least \(L/16\) on either end. Take the other two spatial intervals fixed well inside the original cube. Then
\[
           R_0\le Q_l/\alpha,\qquad
           D(R_0\|Q_l)\le\log(1/\alpha)\le\log L
\]
by translation invariance of the ambient law. In particular (234) with, for instance, \(\eta=1/2\) applies to \(R_0\), with lower bound \(c e^{-Cp} l^3\).

For a test \(|F|\le1\) of records in an interval of the first coordinate of width \(a\), let \(\theta\) be a reflection through an integral coordinate near the midpoint of that interval. We require that the test, its reflections below and the needed shifted positions fit, leaving a few units of margin. The interval may use the whole remaining transverse square of side \(l\). Reflection acts trivially on the time coordinate. With \(G=F-\theta F\),
\[
          |\mathbb E_{R_0}G|
                         \le C_m\sqrt{(1+a)/(\alpha L)}.           \tag{236}
\]
Indeed its expectation is the \(R\)-expectation of the average of the corresponding translates of \(G\). In the square of this average under the unshifted ambient law all pairs at distance above \(a+2R_m+O(1)\) have nonpositive expectation, by the reflection argument before (139). For completeness, the midway plane of the two translated reflection centers is a lattice plane since the offsets are even. It takes the first copy to the negative of the second, and their full reads are inside opposite halves. The upper bound on the distance from the opposite plane is harmless since the ambient side is at least \(8L\). At most \(C_m(1+a)\) other indices per summand can violate this separation, with products bounded by four. This proves a second moment bound \(C_m(1+a)/L\), giving (236) by \(R\le Q_L/\alpha\).

Use \(R\le Q_L'/\alpha\) to get (236) also for the conjugate reflection, translating the second record by one before reflection and back afterwards. On undoing the shift in the ambient law the same square proof applies with width enlarged by two. Composing the two reflections as in (139) gives
\[
          |\mathbb E_{R_0}(F-T_B^{\pm 2} F)|
                          \le C_m\sqrt{(1+a)/(\alpha L)} ,         \tag{237}
\]
where \(T_B\) moves only the **second** record. There is no need for the common part on a finite cube to be invariant under translations. That is why the same average of restrictions was used in both applications of (236).

Every group of \(v\) observed links under \(R_0\) has log density against product Haar bounded in absolute value by \(C_m v\), and the same bound holds conditionally on other observed links. Indeed the one-link density-ratio bound for the unshifted and shifted laws passes to their pointwise minimum and then to every marginal and average over placements, as in (115). Sequential normalization proves the conditional assertion.

Choose an even gap \(g\) as in the proof of (234). Use strips of an even integral length \(l_0\ge g\) in direction 1, times the full retained transverse square, separated by gaps \(g\). Leave ten units at the ends and omit a possible final remainder of length below \(l_0+g\). Let \(A_i,B_i\) be the two records in strip \(i\) and \(J\) the number of strips. For any \(j\) of these strips the total correlation of their combined records satisfies
\[
         {\rm TC}_{R_0}\big((A_i,B_i)\text{ on these strips}\big)
                                          \le C_m j\,p\,l^2 .     \tag{238}
\]
To prove it, use (231) for the whole \(l\)-cube with the enclosing \(L\)-box, enlarging the latter around the \(l\)-cube if needed to center it. All reads fit and the ambient sizes permit this. Its comparison law is the corresponding marginal from the torus of spatial side \(2L\). The divergence is at most \(C(1+pL^2+\log L)\). Each strip is separated from the others by two gaps of sufficient length on this torus, including after adding its forward reads. Apply (233) to that strip and to a complementary interval containing all the other strips. Project to the actual records and use the total correlation chain rule, bounding each mutual information with the earlier strips by this estimate. Since \(L/l\) is bounded, this gives (238), including for the records on only one side.

Take \(K\ge2\) with \(J\ge 2K\). For each \(i\) choose \(K\) consecutive strips including \(i\). By (237), telescoping over the shifts of \(B_i\) to the designated \(B_j\)'s, in their translated coordinates we have
\[
  d_{\rm TV}\big({\cal L}_{R_0}(A_i,B_j),{\cal L}_{R_0}(A_i,B_i)\big)
         \le \zeta=C_m [K(l_0+g)]^{3/2}/\sqrt{\alpha L}.
\]
The separations are even and each term and its two intermediate reflections fit by choosing the reflection center within one of the midpoint of the hull of the two current intervals, with the stated end margins. If necessary take \(L\ge C K(l_0+g)\). The information difference is at most \(C_m p l_0 l^2\zeta\), by the derivative bound for \(t\log t\) on the indicated range of densities as in (138). On the other hand
\[
    \sum_{j\text{ chosen}} I_{R_0}(A_i;B_j)
          \le I_{R_0}(A_i;(B_j)_{j\text{ chosen}})
                        + {\rm TC}_{R_0}((B_j)_{j\text{ chosen}})
          \le C_m p l_0 l^2 + C_m K p l^2 .
\]
Use the conditional density bounds for \(A_i\) for the first term and (238) for the second. Dividing by \(K\), summing in \(i\), applying (238) to all retained strips, and adding omitted links back by the conditional density bounds, gives
\[
       I_{R_0}(A_l;B_l)
         \le C_m p\, l^3
            \left\{\zeta+K^{-1}+\frac{1+g}{l_0}
                                     +\frac{l_0+g}{l}\right\}.     \tag{239}
\]
Here \(A_l,B_l\) denote the records on the \(l\)-cube. The omitted fraction is bounded by a constant times \(g/l_0+(l_0+g)/l\). These estimates use fixed-mesh densities only at the observed level.

In (239) choose \(K,l_0\) large enough that the two middle terms times \(C_m p\) are at most a quarter of \(c e^{-Cp}\) in (234). They may be chosen bounded by \(C_m e^{C' p}\), including \(l_0\ge g\). Then \(L\ge C_m e^{C''p}\) suffices to have the required number of strips and the same small bound on the final term. Consequently (234) forces \(\zeta\ge c_m e^{-C p}\), so \(\alpha\le C_m e^{C p}/L\), with increased constants. This proves (224). \(\square\)

**PROVED consequence for infinite spatial laws.** Fix \(p\) and a sufficiently late \(m\). Let spatial periods tend to infinity and allow the cutoff to tend to infinity simultaneously or in either order. At every fixed finite set of observed bonds the original laws, \(N>m\), have relatively compact densities in uniform norm by the last-noise argument after (1), independent of spatial size. The same is true of translated laws. Thus along any locally weakly convergent subsequence their finite-dimensional marginals converge in TV. Such subsequences exist by compactness on countably many coordinates, using the fixed time circle and mesh. The limiting shifted law is the unit shift of the limiting second array by the cylinder definition. For each \(L\), (224) passes to the finite spatial restriction of the two laws. Letting \(L\) tend to infinity proves TV one for the **infinite observed laws themselves**. Equivalently they are mutually singular. For example take a subsequence of finite boxes with summable overlap bounds and in each the positive-density-difference test. The sum of its two error probabilities is the overlap, so the event of eventual success separates the laws. Also, by restriction from the full tori, (224) gives a finite-volume bound \(C_m e^{C p}/\min_i M_i\) on the overlap, choosing a fitting \(L\) of that order for large enough spatial periods. Bound (168) is useful separately if only one spatial length is large.


## What a cube estimate would imply at finite volume

**PROVED implication, no S.** There is a finite-volume strengthening of the idea in (67). It controls transitions **between** transfer eigenstates, including any for which the individual eigenvalues are very close. It applies to observables which can vary with the period and can occupy two entire coordinate directions.

Use the original \(P\)-cube and cutoff, and let \(\delta\) denote its observed TV in the question. Choose two axes, called time and \(x\). Write \(n=P d_N,\ d=d_N/d_m\). Take a real level-\(m\) observable \(|F|\le1\) whose links fit in intervals of width \(P/32\) in each of time and \(x\), endpoints included, with no restriction on the other two axes. Translate it so its time cone fits strictly inside \([0,w]\), now in **fine steps**, with \(w\) an even multiple of \(d\), \(w\le n/16\), and its \(x\)-interval centered within one coarse step of zero. This is possible for all sufficiently large \(P\), uniformly in \(N\ge m\), by the cone estimate. All translated or reflected observables below include the corresponding changes of the links. Denote by \(D_F\) the raw endpoint kernel across \([0,w]\) with \(F\) inserted after averaging its local block randomness. Thus \(|D_F|\le T^w\) pointwise. Use an orthonormal real eigenbasis of ordinary time transfer including the kernel. Define
\[
 \begin{split}
     L'&=n-2w,\qquad
     a_{ij}=\frac{|\langle\psi_i,D_F\psi_j\rangle|^2
                             \max(\lambda_i,\lambda_j)^{L'}}{Z(n)},\\
     E_{ij}&=d_N|\log(\lambda_i/\lambda_j)|
                          \quad(\lambda_i\lambda_j>0).
 \end{split}
\]
For a single zero eigenvalue in the pair take \(E_{ij}=\infty\), and ignore pairs of two zeros. These are absolute energy **differences** in physical units. In particular all weights are nonnegative and \(\sum a_{ij}\le2\), by bounding the maximum power by the sum of the two powers and using \(|D_F|\le T^w\) in the two resulting endpoint traces. For instance \(\operatorname{Tr}(D_F^*D_F T^{L'})\le\operatorname{Tr}T^{2w+L'}\), directly by nonnegative kernels. The other endpoint uses \(D_F D_F^*\).

Put \(a=d\lceil P d_m/8\rceil,\ r_*=2d\lceil3P d_m/16\rceil,\ b=L'-n/2-a\). Then for all sufficiently large \(P\)
\[
 \boxed{\displaystyle
       \sum_{\lambda_i\lambda_j>0} a_{ij} e^{-a E_{ij}/d_N}
                        (1-e^{-(b-a) E_{ij}/d_N})(1-e^{-P E_{ij}/2})
                                     \le C\delta^{a/r_*}.}         \tag{240}
\]
Consequently if the target holds with rate \(\kappa\), then for every \(0<\gamma<8\kappa/3\), with \(c_\gamma>0\), along the stated periods
\[
       \limsup_N\ \sup_F
                \sum_{E_{ij}\le\gamma} a_{ij}\min(1,(P E_{ij})^2)
                                  \ \le\ C_\gamma e^{-c_\gamma P}.           \tag{241}
\]
The supremum includes the allowed translated placements and window widths used above. The estimate is insensitive to \(E_{ij}=0\).

**Proof.** Let \(\Theta\) be time reflection about zero, \(S\) spatial half-translation, and \(T_t^r\) time translation by \(r\) fine steps when \(d\mid r\). Put
\[
       C(r)=\mathbb E[(\Theta F) T_t^r F],\qquad
       C_S(r)=\mathbb E[(\Theta F) T_t^r S F].
\]
For \(0\le r\le L'\) the spectral expansion of \(C(r)\) has nonnegative terms
\[
          Z(n)^{-1}|\langle\psi_i,D_F\psi_j\rangle|^2
                                          \lambda_i^r\lambda_j^{L'-r}
\]
up to exchange of the labels of the two ends. This follows by the reflected path trace, since the other endpoint kernel is the transpose, including any time-link inversions. If the ends are labeled oppositely, transpose \(D_F\) in this formula. The conclusions (240)–(241) are unchanged under this transpose. The same assertion holds for \(G=(F-SF)/2\), whose reflected correlation is \((C-C_S)/2\). This last correlation is nonnegative and log convex in \(r\) by the power sum, with the values at both endpoints bounded by one. At \(r_*\) and \(L'-r_*\) it is at most \(\delta\). Indeed translate the midpoint of the gap to zero so the two intervals are centered on opposite sides within the given observation slabs with centers at \(\pm n/4\). In the second placement use the complementary gap. The nearest distance to the midpoint is \(r_*/2\) and the farthest is \(r_*/2+w\); both fit the two slab faces after the translation. The tested product is odd under shifting one slab. The four gap values
\(a,b,a+n/2,b+n/2\)
are in \([a,L'-a]\). Therefore
\[
                     |C(r)-C_S(r)|\le 2\delta^{a/r_*}
\]
at these four points by log convexity, including zero cases by continuity or Hölder. The choice of \(r_*\) keeps the time shift used for the endpoints on the coarse mesh. No integer rounding of a derivative or a continuum transfer is used here.

Now use the original TV estimate with \(x\) as time direction. The \(x\)-strips for \(F\) and \(SF\) lie inside the opposite slabs, and the half-shift is now in the original time direction. Hence
\[
                      |C_S(r+n/2)-C_S(r)|\le 2\delta
                                     \quad(r=a,b).
\]
It follows that \(C(b+n/2)-C(b)-C(a+n/2)+C(a)\) is at most \(C\delta^{a/r_*}\). In the spectral sum this mixed difference is precisely the left side of (240). For a decreasing term in \(r\) factor out the value at \(a\), for an increasing term factor out the value at \(b+n/2\), using \(L'-(b+n/2)=a\). Both give the same two factors. Terms with a zero eigenvalue vanish at the four interior points. This proves (240).

We have \((b-a)/d_N\ge cP\) with an absolute \(c>0\) for all sufficiently large \(P\), and \(a/d_N=P/8+O(1/d_m),\ r_*/d_N=3P/8+O(1/d_m)\). The two parenthetical factors dominate \(c'\min(1,(P E_{ij})^2)\) by \(1-e^{-v}\ge v/(1+v)\) for \(v\ge0\). Removing the first exponential at \(E_{ij}\le\gamma\) costs at most \(\exp(\gamma a/d_N)\). The resulting decay exponent per \(P\) can be taken strictly below \(\kappa/3-\gamma/8\), proving (241).

### Arbitrary displacements in a strip correlation

**PROVED under the same affirmative cube hypothesis.** Consider such an \(F\) and an arbitrary second bounded observable \(|H|\le1\), on a full spatial window of cone width \(w'\le n/2\) in time, with the two gaps at least \(\varepsilon n\) in fine steps for some fixed \(\varepsilon>0\). The second observable may use all three spatial directions. For any spatial translation \(U\) in the \(x\)-axis through an integer number of mesh steps,
\[
          \limsup_N\sup_{F,H,U}
               \left|\mathbb E[((I-U)F)H]\right|
                                    \le C_\varepsilon e^{-c_\varepsilon P}.
                                                                    \tag{242}
\]
Thus for these product tests even a displacement not related by divisibility to \(P/2\) would be harmless. The conclusion concerns **products** of two tests and does not replace joint TV for arbitrary test functions of both records.

First vary the **time placement** of \(F\) with the cyclic order and both gaps still satisfying the margin. In the two-kernel expansion as in (70) the absolute coefficient bounds, after extracting the larger eigenvalue in both gaps, are \(\sqrt{a_{ij} a'_{ji}}\), where \(a'\) uses \(D_H,w'\). Indeed the sum of the two gaps is \(n-w-w'\). The endpoint trace bound for \(a'\) holds also at \(2w'=n\), by the Hilbert–Schmidt norm of \(D_H\). Terms using zero eigenvalues vanish. For \(E_{ij}>\gamma\) the difference of the two exponential factors is at most \(2e^{-\varepsilon P\gamma}\). For \(E_{ij}\le\gamma\) it is bounded by \(\min(1,P E_{ij})\) by the mean value theorem. Cauchy–Schwarz, \(\sum a'_{ji}\le2\) and (241) give an exponentially small difference for the two expectations, uniformly in the stated margins. This applies also with the roles of \(x\) and time interchanged for two copies or reflections of \(F\), since then both fit in both narrow directions.

For any fixed small \(c>0\), consider \(C_V(r)=\mathbb E[(\Theta F)T_t^r V F]\) with a spatial translation \(V\) through a distance between \(P/4\) and \(3P/4\) modulo \(P\), and \(c n\le r\le L'-c n\). The preceding placement comparison in the \(x\)-direction shows that \(C_V(r)\) differs exponentially little from \(C_S(r)\), since the \(x\)-gaps have a fixed positive fractional margin. Log convexity of the odd correlation as in (240) bounds \(C(r)-C_S(r)\) exponentially on this whole \(r\)-interval, with rate possibly depending on \(c\). The map \(F\mapsto C(r)\) is a positive semidefinite quadratic form by its spectral representation, invariant under spatial translations. Thus the norm of \((I-V)F\) in this form is exponentially small, by expanding its square. Every spatial translation on this even cyclic mesh is the difference of two translations in the indicated half-circle, including endpoints since \(4\mid P d_m\). The triangle inequality and invariance give the same estimate for \((I-U)F\) for every \(U\).

Finally let the gaps between \(F,H\) be \(g_1,g_2\). Choose a gap \(r\) in the quadratic form of \(F\) so that the two gaps in that form and the two corresponding gaps for \(H\) add pairwise to \(2g_1,2g_2\), with the \(F\)-gaps bounded below by a fixed positive fraction of \(n\). For example take \(r\) proportional to \(g_1\), with total \(L'\), and the gaps for \(H\) proportional to the same \(g_i\)'s with total \(n-2w'\). The ratios are well-defined since \(g_1+g_2=n-w-w'>0\). Real powers may be used here in Cauchy–Schwarz; if \(r\) is not on the mesh, bound the quadratic form of \((I-U)F\) by log convexity between the adjacent mesh points. The \(H\)-form is at most two by the endpoint bound. Cauchy–Schwarz on the two spectral sums proves (242). \(\square\)


### A joint TV consequence with one sparse record

**PROVED under the same cube hypothesis.** In (242), retain on the moving side an arbitrary specified set of \(k\) observed links inside the indicated narrow time and \(x\) strips. Retain the **entire** allowed opposite window. Compare their joint law to the one with the moving links taken at any common displacement \(U\) along \(x\), keeping their order and orientations. There are constants \(c_1,c_2>0\), depending on \(m,\kappa,\varepsilon\), such that for \(k\le c_1 P\) the limiting upper TV is at most
\[
                               C e^{-c_2 P} .                     \tag{243}
\]
This is a uniform bound over the choices. It compares the two placements, without assuming that either is independent of the opposite window.

Let \(y\) denote that opposite record with its common marginal \(\pi(dy)\), and \(x\) now denote the \(k\) observed group elements, with product Haar \(dx\). Write \(p_y(x),q_y(x)\) for the two conditional densities. For \(N>m\), at either placement, condition on the last input level and all corresponding tags as in (12). Any disjoint observed output pins affect only the mixing measure of the product noise densities. Each product as a function of \(x\) is a positive constant times
\[
                      \exp\!\left(\sum_{j=1}^k L_j(x_j)\right),
\]
where each \(L_j\) is a real linear functional of the real and imaginary entries of the fixed matrix representation, with sup norm on the group bounded by \(C_m\). The constant is at most \(\exp(C_m k)\). This follows directly from the Wilson price and penalty in RG/Block.lean 48–67 and the parameter band. Truncating the exponential at total degree \(d'\) gives sup error at most \(\exp(C_m' k-d')\), by inserting the factor \(e^{r-d'}\ge1\) for discarded degrees \(r>d'\) in the absolute Taylor sum. Averaging this polynomial over the mixing measure preserves the error.

Let \(\mathcal P\) be the space of restricted real polynomials of total degree at most \(d'\) on \(G^k\), of dimension \(D'\le {a k+d'\choose a k}\) where \(a\) is the number of real matrix coordinates of one link. A real Haar-orthonormal basis \(f_j\) of this space has \(\sum_j f_j(x)^2=D'\) everywhere. Indeed the sum is basis-independent and is invariant under all left translations, since those act by linear changes of coordinates and Haar is invariant. Integrate to get the value. Thus each \(\|f_j\|_\infty\le\sqrt{D'}\), and \(\|f_j\|_1\le1\).

Project \(p_y-q_y\) orthogonally onto \(\mathcal P\) for each \(y\). Its residual has \(L^1(dx)\) norm bounded by its \(L^2(dx)\) norm and hence by \(2e^{C'_m k-d'}\) from the polynomial approximation. Each coefficient of the projection has mean absolute value over \(\pi\) bounded by \(C\sqrt{D'}\,e^{-cP}\) in the limiting upper sense, by testing (242) with \(F=f_j/\sqrt{D'}\) and \(H\) the sign of the coefficient as a function of \(y\). The estimate (242) was uniform even for cutoff-dependent tests. Consequently twice the limiting upper TV is at most
\[
                    C(D')^{3/2}e^{-cP}+2 e^{C_m' k-d'} .
\]
Here \(d'=\lceil P\rceil\) suffices. The elementary bound
\(\log D'\le ak\log(e(1+d'/(ak)))\) for \(k\ge1\) follows by bounding the numerator of the binomial by \((ak+d')^{ak}\) and using the factorial bound in (204). Its ratio to \(P\) is uniformly small for \(k/P\) sufficiently small. Choose \(c_1\) accordingly and to have \(C_m'c_1<1/2\). This proves (243).

**PROVED additional scope.** One can even allow the opposite record and already read answers to determine which next link is queried, and the opposite record to determine a common shift, at a cost reducing the number of queries to \(c P/\log P\). The rules in the two experiments must agree in the common coordinates, and each possible list must fit the prescribed strips. Indeed for each ordered list and shift the event of following that list and accepting is a measurable event of the opposite record and those specific links. Repeats cause no problem by taking distinct coordinates first. Sum the TV bounds over lists, including shorter lists and shifts. There are at most \((C_m P^4)^{k+2}\) choices, since the total number of links is \(4(Pd_m)^4\) and the number of possible spatial shifts in that axis is \(P d_m\). Choosing \(c\) small absorbs this count. Additional independent randomization can be conditioned on. This argument supplies no comparable bound for \(k\) of order \(P^4\).


## A second source of a strict signal, with an exceptional set

**PROVED, different quantifiers from (38).** This is a finite-cutoff supplement to Part I. For it one may omit S and the representation of the effective density entirely. Keep the same local frame, predictor and noise rules with their branch and symmetry properties. Keep the scale schedule and patch choices fixed and vary just the finite list of positive couplings entering the top Wilson density and step noises. The top parameter may be shared with the first noise as in the question. At **any** fixed \(m\), including an early one, and each fixed \(N\ge m\), the conclusion of (38) for all sufficiently large scheduled \(P\) holds except on a set contained in the zero set of a nonzero real analytic function of these couplings for each \(P,N,m\). On the one-parameter line obtained by adding the same real constant to all couplings, starting from any fixed list, the exceptional set is at most countable on the interval of positivity.

In particular if all the step parameters as well as the top are set to the literal calendar, the statement about countable exceptions holds simultaneously for the countable choices of \(P,N,m\) when varying \(\bar\beta>0\) with the other data fixed. This assertion concerns the kernels as given, and **does not** assert that a selected represented history exists at such changed parameters, or that the actual parameters avoid the exceptional set. Part I establishes its result without that qualification on sufficiently late meshes.

### A sufficient finite conditional test

**PROVED.** Use the spatial \(12\)-plaquette price as the single-slice observation \(B_0\), and let \(f\) be the block-conditional expectation of \(B_0-\sigma_1 B_0\) given the top. Choose the sign convention so the second plaquette is based at \(d_m e_1\) on level \(m\). One may use the opposite convention by reversing the spatial coordinate. Use the geometry of the proof of (42) with \(r=\lceil R_m d_N\rceil+3\) and a spatial bound \(b_0\) covering both fine cones including endpoints, for instance \(\lceil(1+2/d_m+R_m)d_N\rceil+3\). The necessary fit \(b_0+4r+10<P d_N/2\) holds for all sufficiently large \(P\) depending just on \(m\). In using larger rectangles take the time and spatial read bounds identically.

With \(b'=b_0+4r\), consider the finite prism of vertices
\[
                     [-r,r]\times[-b'-1,b'+1]^3
\]
in fine integer coordinates. The set \(\mathcal A\) of links of the proof of (42) consists of all links incident to an interior vertex of this prism. Indeed within the open time interval it includes spatial links with at least one endpoint of spatial max-norm \(\le b'\), and at every time step in the prism the temporal links at such spatial sites. All touching plaquettes lie in the prism. Its boundary links are fixed by the exterior. We need just that the unnormalized finite Wilson integral of \(f\) over \(\mathcal A\), using the plaquettes touching it, be nonzero on a set of boundary data of positive Haar measure. This contradicts the vanishing of \(D\) for Haar-a.e. finite boundary in the proof of (42) directly. All arguments from the inversion step through the distinguishing event then apply. This finite integral is continuous as a function of its boundary data even if the block rules have branch changes. Indeed \(f\) only reads strictly interior links, and the boundary dependence is in continuous Wilson factors. Thus a single nonzero value suffices.

### A boundary field giving a nontrivial analytic function

**PROVED.** Fix a unit Lie color \(v\) in the physical normalization. For fine coordinates \(x\) use the real Lie-algebra-valued link field
\[
           A_2(x)=(x_1^2-x_3^2)v,\qquad A_i(x)=0\ (i\ne2).
\]
Prescribe on every boundary link \(e\) of the prism the value \(\exp(\epsilon A_e)\), for a sufficiently small fixed \(\epsilon>0\) chosen below. We first minimize the sum of the Wilson prices over \(\mathcal A\) at that boundary. At this stage all sizes are finite.

Every minimizer, in a gauge fixing the exterior, has links \(1+O(\epsilon)\) in the fixed matrix embedding. In fact the extension \(\exp(\epsilon A)\) on the interior gives total cost \(O(\epsilon^2)\), so every touching plaquette has chord \(O(\epsilon)\), and the wholly boundary plaquettes obey that estimate as well. Take the coordinate tree gauge of the repair proof rooted at a boundary corner. All links in it have chords \(O(\epsilon)\), using path commutation and fixed size. The gauge values at boundary vertices are \(1+O(\epsilon)\) too. Follow connected boundary paths from the root, using that both original and gauged boundary links are within \(O(\epsilon)\) of one. Replacing the gauge at all boundary vertices by one therefore keeps the link bound. Extend the gauge by one outside.

Take any subsequential limit \(Z\) of the gauged logarithms divided by \(\epsilon\) as \(\epsilon\) tends down to zero. The boundary values are \(A\), and \(Z\) minimizes \(\frac12\sum|d Z|^2\) with those data, over all plaquettes in the prism. This follows by Taylor expansion as in (36) and comparison with the exponential of every fixed competing array times \(\epsilon\), adding the common plaquettes not meeting \(\mathcal A\). We have \(d Z=d A\). To prove it, \(d^*d A=0\) on every link of \(\mathcal A\). Indeed \(A\) has zero divergence since it is independent of \(x_2\), and its componentwise scalar second differences sum to zero by cancellation of the two squared coordinates. Apply the curl identity before (32), or expand the differences, with all plaquettes touching a free link included. Thus the cross term with \(Z-A\) vanishes and the remaining excess is \(\|d(Z-A)\|^2/2\). A zero-curl array on this rectangular grid is a gradient. Integrate it on the coordinate paths from a corner, commuting an appended step into place using the zero curls to verify the edge differences. In particular the sole first-order ambiguity in the interior logarithms is a gradient.

On sufficiently small fields in these finite cones all step predictions are on their minimizing branches. Here are details of their linear term, needed even on early levels. As the input tends to identity the minimizing frame tends uniformly on its finite patch to identity. At identity its minimum score is zero, attained only by the constant frame equal to one by the center constraint. Use compactness and continuity of the score. The same argument applies to the bond minimizer at constant identity connectors, with weights summing to one. Thus both open tests hold for small fields by the positive cutoffs. Moreover for \(O(\epsilon)\) inputs every minimizing frame value is \(1+O(\epsilon)\). The identity frame has score \(O(\epsilon^2)\), and taking the individual paths from the center in that finite average bounds each corresponding chord by \(O(\epsilon)\). For the bond minimizer compare to the candidate identity and use any one positive-weight connector. These bounds may depend on the fixed size.

Write \(Z\) for a first-order input along a subsequence, and \(H_x(y)\) for the corresponding scaled frame logarithms at offset \(y\) in the patch around coarse site \(x\), passing to subsequences as needed. If the block factor is \(l\), the first-order connector for direction \(i\) is
\[
      H_x(y)-H_{x+e_i}(y)+\sum_{a=0}^{l-1} Z_i(lx+y+a e_i).
\]
The first-order predicted link is the weighted mean of these connectors. Indeed the limiting least-squares problem for the scaled bond logarithm has that unique minimizer, by the same Taylor comparison with all scaled competitors. See RG/Block.lean 31–48, RG/Patch.lean 79–91, 106–125, 145–179. The frame terms contribute only a coarse gradient after averaging. A gradient in \(Z\) contributes only another coarse gradient by telescoping. The weight is centered and invariant under exchanging spatial axes 1 and 3, since it is the \(J\)-fold sum distribution of independent uniform offsets in a centered box. Thus the averaged straight line sum for \(Z=A\) has only component 2, equal to \(l^3(x_1^2-x_3^2)v\). The terms linear in the offsets have zero mean and the two second moments cancel. All these arguments need just the links actually used in the observation cones. Iterating gives first-order predicted field \((d_N/d_m)^3 A\) up to a gradient, in level-\(m\) integer coordinates. Gauge fixing the fine input has no effect on the final plaquette prices by equivariance, also in the zero-noise limit.

Consequently on every minimizing fine configuration, with the deterministic predictions and zero output noises, the difference of the two observed plaquette prices divided by \(\epsilon^2\) tends to
\[
                \tfrac12(d_N/d_m)^6\big(1-(2d_m+1)^2\big)<0 .     \tag{244}
\]
Indeed the forward difference of \(x_1^2\) is \(2x_1+1\). The assertion is uniform over minimizers by the subsequence proof above. Choose \(\epsilon\) small enough for a strictly negative bound and for the open branches at all required reads. The minimizing set is compact. These properties persist in a neighborhood, including sufficiently small noises at all the finitely many relevant bonds. This follows by continuity of the unique minimizing branches, working in the gauges above, or by taking subsequential limits in the finite products. In the latter argument one may use gauge-equivariance of the kernel at the given positive parameters first, since gauges on the interior preserve this observed difference in law.

Increase every free coupling by the same parameter \(a\to+\infty\). The conditional Wilson law in the prism concentrates in every neighborhood of the minimizing set. The price above its minimum has strictly positive infimum off such a neighborhood and a smaller value on an open positive-Haar set near a minimizer. Comparing the two integrals proves concentration. Similarly each translated noise concentrates at its predictor uniformly in that predictor by Haar invariance and the strict price minimum at identity. A finite union bound over the cone now shows that the normalized conditional mean is strictly negative for large \(a\). Boundedness of the observable controls the discarded part. This also covers \(N=m\) with no block steps.

Finally the unnormalized integral in the conditional test is real analytic in the listed positive parameters. Multiply by the product of the finitely many noise normalizers for the read bonds, each positive. The remaining expression is a finite tag sum and finite product-Haar integral with bounded parameter-independent coefficients and exponentials of linear forms in the parameters with bounded coefficients. The exponential series is locally uniformly absolutely convergent there, giving real analyticity even across measurable branch boundaries in the fields. The preceding large-coupling limit proves nonidentity to zero along the claimed lines. A nonzero one-variable analytic function has isolated zeros on its interval by its power series and connectedness. The union over countably many fixed tests of their isolated exceptional sets is at most countable. This proves the stated supplement. \(\square\)

