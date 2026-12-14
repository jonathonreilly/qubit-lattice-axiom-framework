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


