# Proposed expert prompt — Barry Simon (my formulation)

> Start with the spectrum of the normalized thermal state. Use its exact doubling identities to isolate what a positive density of occupied scales forces in pure Wilson theory. A comparison of local group averages can lose the thermodynamic signal, a gap estimate asks for more than the target, and a continuum gas can pass every purely kinematic test. Find the first estimate that distinguishes the Wilson measure, prove it uniformly through the ordered limits, and test the quantifiers against radiation and escape to infinity. If the estimate fails, give the sharpest surviving theorem and exhibit the obstruction.

# Row 2502 · Occupation of positive pressure intervals

**B remains open.** No A witness was supplied or assumed. Work on any one admissible common extraction with the reference length fixed independently of refinement. No additional owner resource is needed for these results.

**PROVED here, conditional on the named inputs.** The shortest route to the main result is §1 and §§7–13. Use only a fixed list per edge of bounded-length commutators of bare loops. Bin their scaled traces in one fixed positive range, blank both tails alike, and independently replace each letter with a small fixed probability, without showing the replacement flags. At every fixed physical time the rate for detecting which two opposite strips go together is exactly the full pressure coefficient \(C(t)\), in the ordered sense of (47). The key Wilson estimate is the conditional exchange (26) and its binned version in §8.3. In the other direction even \(o(\beta^{1/1200})\) exact links, arbitrarily placed in advance and tested jointly against the entire opposite strip, lose the whole signal, by (45). The two vanishing portions of a positive integral, its remaining cost, and the first missing scale estimate are (36), (39), (43)–(46).

**PROVED on the additional matched history inputs.** The alternative §§2–6 gives the exact same **occupation deficit** with a fixed grid, fixed bins and finite patch probabilities, (15)–(16). It uses blocked links. The bare commutator result allows its alphabet to grow with refinement. §14 deals with changing reference length and with nonconstant profiles. §15 records the scope of the kernel checks.

**Checkpoint.** Staged lane 866847a36, outside thread 45d75281d24b796f54f64a754a2e62fda690f4b4 (revisions as supplied). CHECKED by the author with shasum, the staged BLD SHA-256 is 0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d. The surviving estimates give (43), (45)–(47). A sum of rounding errors over the microscopic volume is unusable, and the local law (40) still leaves a growing range of noise levels. The open decision is whether their integrated response has the uniform deficit (44).

## 1. Input and the observable

**CITED, conditional throughout.** Write BLD for `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md` at the staged lane tip. I take the OpenAI 4 November matched selection as in BLD:8412–8425, 8990–9015, 9025–9047 ((540)–(543)), with the common limits of BLD:18214–18219, 26662–26693 ((1689)), 52501–52507 ((3459)). No offset is taken. This is ordinary pure SU(2), plaquette cost \(1-\operatorname{ReTr}(U_p)/2\), product probability Haar. I use the true Wilson transfers. The additional **forward observation kernels** and history assumptions for §§3–6 are specified there. Results here are conditional on the stated upstream theorems, without a replay of the construction. The pressure test (3615) at BLD:55119–55153 has additional premises. I do not invoke it as a property of this trajectory. For the distinction between a necessary lower pressure test and an exclusion of radiation see BLD:34502–34535 and the row 2480 audit, `library/check-november-pressure-carbon.md:315–361` relative to the lane. I make no existence claim for the audit's perturbative comparator.

**PROVED.** At one mesh write \(R=T/\lambda_1\) on the spatial link slice and
\[
 M(b)=\operatorname{Tr}R^b,\qquad G(b)=\log M(b).
\]
For even \(b\) the density of the opposite slices \(X_0,X_1\) is \(R^{b/2}(x,y)^2/M(b)\), by cutting the two arcs in the transfer integral. In particular the negative log purity of the normalized heat state is
\[
 D(b)=2G(b)-G(2b)=2\log Z(b,n)-\log Z(2b,n).
\]
The top powers cancel before any limit. Write \(\operatorname{Lim}^{\pm}_{\rm ref}\) for either ordered upper or lower refinement limit on the same compatible choices as the heat lists, retaining any nested selections. No particular convergence of auxiliary observations in a fixed box is implicit. With \(I\) denoting mutual information in nats,
\[
 G(b)\le D(b)\le 2G(b),\qquad G(b)\le I(X_0;X_1).
 \tag{1}
\]
The first pair follows by monotonicity and \(M\ge1\). For the second, the square root of the density is a nonnegative kernel of operator norm \(M(b)^{-1/2}\). Test it on the square roots of the two marginal densities. The result is at least \(\exp(-I/2)\) by Jensen under the joint law. This is the argument of BLD:8050–8060.

Multiply \(D(b)\) by \((b/n)^3\), refine at \(b/d_N\to t,\ n/d_N\to L\), then let \(L\to\infty\). Thus \(C(t)=2P(t)-P(2t)/8\), where \(P(t)=t^4p_1(t)\). In fact (1689) gives
\[
 \tfrac32 P(t)\le C(t)\le 2P(t),\qquad
 P(v)\le (v/u)^2P(u)\quad(Q<u\le v).
 \tag{2}
\]
In particular a pressure tending in these units to \(p>0\) gives \(C(t)\to 15p/8\). It fails B. A coefficient tending to infinity passes B. Multiplying a list by a fixed finite ground label multiplicity changes \(D\) by its log, which disappears in this density. These are tests of the statement, with no assertion that a profile is realized.

## 2. An upper bound in the other direction

**PROVED.** In one time circle of length \(b\) take two disjoint full spatial slabs of temporal widths \(a_0,a_1\), separated cyclically by free gaps \(g_0,g_1>0\), all in lattice units. Include any separate randomized readings of the slabs. Their information \(I_{\rm read}\) satisfies
\[
 I_{\rm read}\ \le\ G(g_0)+G(g_1)-G(b).
 \tag{3}
\]
Here the gaps can be taken integral and large, which suffices below. The two surfaces at the edges of a slab may both fluctuate. No price proportional to the number of links in its interior is needed.

Indeed integrate a slab with its two end configurations retained, using normalized transfers \(R\) and half magnetic factors at the ends. This gives a positive finite base measure on slab paths with endpoint kernel \(R^{a_i}\). Relative to the product of the two base measures the joint law has density \(R^{g_0}(y_0,x_1) R^{g_1}(y_1,x_0)/M(b)\), with \(x_i,y_i\) incoming and outgoing. For a gap \(g\), put \(h_g(x)=R^g(x,x)\). Positivity and the split into two half powers give
\[
 |R^g(y,x)|\le \sqrt{h_g(y)h_g(x)},\qquad \int h_g=M(g).
\]
One can use even gaps. Multiplication by the corresponding two square roots on each slab makes its total mass at most \(\sqrt{M(g_0)M(g_1)}\), by the contraction \(R^{a_i}\). Normalize these two reweighted slab measures to probabilities. The joint law is dominated by their product times \(M(g_0)M(g_1)/M(b)\). Integrate the log ratio. The divergence to any product is the mutual information plus the two nonnegative marginal divergences. Separate local processing decreases divergence by conditional Jensen. This proves (3), even as a product domination for the processed measures.

## 3. Removing the fine levels in information per unit area

**CITED inputs and selection.** Use the matched choice retained in BLD:8725–8744, 8884–8894, 8990–8998. I condition specifically on the following part of the construction, including its use at the selected tuning. It is important that the estimates for auxiliaries use the assigned coupling. Merely satisfying the published bare band is insufficient.

* Fix a sufficiently large supplied auxiliary cube side \(Q\) for BLD:16157–16178, unrelated to the reference time \(t_*\). Take integer physical sides \(\ge 2Q\) for auxiliary rectangles below. On them use the local forward rules of this \(Q\), from \(N\) down to a fixed high level \(k\). The integer denominators \(d_i\) grow by factors at least three, \(b_i^{\rm cal}=\bar\beta+g_G\log d_i\) with \(g_G>0\), and \(d_i=d_{i-1}^{1+o(1)}\). The \(b_i^{\rm cal}\) are calendar values, distinct from periods. See BLD:8087–8095, 8418–8425, 8937, 8957, 16157–16170. All forward scopes down to \(k\) enlarge support by less than a fixed physical unit if \(k\) is high. These are observations on pure Wilson configurations. Integrating their probability kernels out gives back precisely the original measure.
* Use BLD Lemmas 460, 463 and Theorem 539, including its small-cell version and pins (16157–16204, 16210–16212, 18356–18393). Here is exactly the form used. Stop the forward process at \(i-1\ge k\). Observe all \(U_{i-1}\) bonds within radius \(r\) of a small cell, optionally more, and an arbitrary prescribed subset of individual coordinates in the tree and tag description \(D_i\) of level \(i\). For a reading in that cell the conditional law, even given remote readings at distance at least \(r\), is within
\[
             C\exp(-c d_{i-1}^{\delta} r)                       \tag{4}
\]
in mean total variation of a common local kernel independent of those remote readings. The fixed exponent \(\delta>0\) can be small. Cells are of sides between \(d_{i-1}^{-\delta}\) and twice that, \(r\ge C d_{i-1}^{-\delta}\), with the balls embedded. Constant changes of radius allow for endpoints and reconstruction. The pinned-set estimate averages over the readings of a prescribed set of pins. This input is from the matched forward history on rectangles, including (981), (979), (1120), (1124). No mixing of the retained field is in (4).
* For the elementary positive transfer and its cuts see BLD:1637–1645. The single-coordinate estimate used with (4) is the one in BLD:9083–9091. To spell out its scope, a field variable in tree coordinates, including a separated vertex gauge, conditional on the other field coordinates and all output bonds of this step, has Haar density between \(\exp(\pm C(b_i^{\rm cal})^2)\), with the smaller number as lower bound. Indeed changing one coordinate affects polynomially many links in a block side in the ordinary field. Each ordinary-link log cost is \(O(b_i^{\rm cal})\) by the preceding output noise or the bare Wilson action. For the present observation delete all noise factors whose predictors or input frame distributions can be affected, then sum the tags. Remaining factors integrate with identical tag law. Putting the deleted factors back in the two integrals costs \(O(b_i^{\rm cal})\) per factor by the noise bounds. The number of affected links and factors is \((b_i^{\rm cal})^{o(1)}\) by (509). Tree change preserves the Haar product. Normalize and average over omitted data. This argument uses neither a lower bound on a prescribed tag probability nor conditioning on arbitrary finer data. See also BLD:8108–8114, 8257, 8626–8632. The bound survives further coarser observations drawn from the whole output by conditional independence.

**PROVED, uniform comparison.** Let \(\Sigma\) be a cut covered by \(A\) physical unit cells, for example an entire spatial slice, or the boundary of a rectangular region. Put a list \(X\) of microscopic links there. Given \(w\ge1\), take a band of all level \(k\) bonds about \(\Sigma\) of radius \(a w\), with constant \(a\) chosen below. Assume there is room for the enlarged chart balls at each step. For two such cuts use separation at least \(10 a w\). Then
\[
 I(X_0;X_1)\ \le\ I(Y_0;Y_1)+C(A_0+A_1)e^{-c w},               \tag{5}
\]
where \(Y_i\) are the two level \(k\) bands. For a single cut the corresponding bound is
\[
 I(X;Z)\ \le\ I(Y;Z)+C A e^{-c w}                               \tag{6}
\]
if \(Z\) consists of level \(k\) observations at distance at least \(10 a w\). The same bounds hold with larger final bands by data processing. Constants are independent of volume and refinement \(N>k\). In particular the loss in (5) is a bound on a log quantity even if the affinity on the original rows is exponentially small in the volume.

*Proof.* At step \(i\) set \(r_i=w d_{i-1}^{-\delta/2}\). Enlarge the current region by \(C_0 r_i\) and keep all ordinary output bonds in the enlargement. One can cover input links by the tree coordinates in their incident blocks, separated gauges included, since they reconstruct those links. Denote this enlarged input list by \(D\) (no tags needed) and the output by \(Y'\). The changes for block locations, cell covers and reconstruction are \(O(d_{i-1}^{-\delta})\) in physical length, absorbed in \(C_0 r_i\) with \(k\) high. Since \(\sum_{i>k}d_{i-1}^{-\delta/2}<\infty\), a single \(a\) suffices, with room for the necessary radii and one-unit margins. We need only \(w\) bounded by a sufficiently small constant times the shortest circumference.

For the other side \(Z'\) take its input tree list and output together in (5). For (6) use \(Z\) throughout. In the latter case its forward cone back to \(i-1\) stays remote. One can first give all remote \(U_{i-1}\) in that cone and then generate \(Z\) using fresh draws. Apply the chain rule to \(I(D;Z'\mid Y')\). Pin all preceding tree coordinates for each summand. By (4) with and without \(Z'\), or averaging the first conditional, the mean TV between the two one-coordinate laws is at most \(C e^{-c w d_{i-1}^{\delta/2}}\). Both have the one-coordinate density bounds above. For densities \(p,q\) between \(e^{-K}\) and \(e^K\),
\[
 D_{\rm KL}(p\Vert q)\le\int(p-q)\log(p/q)\le 4K\,d_{\rm TV}(p,q).
\]
Thus each summand costs at most \(C(b_i^{\rm cal})^2 e^{-c w d_{i-1}^{\delta/2}}\). Only the other region on this same level and its output, or coarser readings, were conditioned on here.

A cover gives at most \(C A(1+w)^4 d_i^4\) coordinates. Sum first over coordinates and then over \(i>k\). Polynomial factors in \(w,d_{i-1}\) are absorbed by decreasing \(c\), and geometric growth of \(d_{i-1}\) leaves at most \(C A e^{-c' w}\). To telescope, append both outputs. The information of the two expanded lists is at most the information between their outputs plus the two terms just estimated, by the chain rule and nonnegativity. For (6) append one output and use the single conditional term. This proves (5)–(6). In particular there was no multiplication of a whole-torus TV bound by a microscopic log density. \(\square\)

**PROVED, spatial boundary estimate.** Let \(D\) be a box of spatial side \(s\) times a whole temporal circle of physical length \(u\), in a larger periodic spatial cube of side \(L\gg s\). For \(Y=U_k\) let \(Y_D,Y_{\rm out}\) be lists on the two sides, assigned by bond base. Then
\[
                  I(Y_D;Y_{\rm out})\le C_k u s^2                \tag{7}
\]
for large integer \(u,s\). This remains true of functions on either side reading a bounded number of extra layers if these functions have a fixed finite alphabet per cell and one drops or separately counts the boundary letters.

Indeed first put a fixed thick collar of level \(k\) bonds on both sides in one list \(W\), with the remaining lists \(Y_-,Y_+\). For any disjoint lists \(V,V'\) of \(U_k\) bonds,
\[
                        I(V;V')\le C_k\,\# V
\]
by comparison with product Haar on \(V\). Its conditional density is bounded above by \(\exp(C_k\# V)\) by the last independent noises with their predictors given. The chain rule thus costs at most \(C_k\# W\) beyond \(I(Y_-;Y_+)\), using the same conditional density bound also when conditioning on other disjoint lists. Take a separating shell \(X\) of all microscopic links of fixed physical thickness at the box boundary. Conditional on it the two remaining bare regions are independent by the plaquette factorization. So are \(Y_-,Y_+\) by locality and independent randomness, with the collar chosen wide enough. Hence \(I(Y_-;Y_+)\le I(X;Y_-)\). Use (6) at \(w=1\), covering the shell by \(O(u s^2)\) unit cells and taking the collar sufficiently wide for the distance there. Its right side is \(O_k(u s^2)\) by the last-noise bound again. This proves (7). An omitted finite letter costs at most the log of its alphabet size in entropy. \(\square\)

## 4. A finite reading with a fixed noncommutativity threshold

**PROVED below.** At a single fixed \(k\), one can use a finite alphabet per unit cell, and keep no internal coordinates or incident transports of a cell where two specified based Wilson loops almost commute. One keeps the mask of which cells pass. The tolerance for passing is strictly positive, independent of \(N,L,t\). The observation uses the actual blocked links on one fixed physical grid. The alphabet, though finite, can be very large.

### 4.1. Frames and the product reference

**CITED and PROVED.** Write \(Y=U_k\). For ordinary \(Y\) the law is invariant under independent vertex gauges even on our auxiliary rectangles. See BLD:12197–12201 and the public OpenAI 4 November release, files under `_releases/OpenAI-YM-20261104/lean/YM/RG/`, `Patch.lean:93–179`, `Block.lean:16–68`, `History.lean:111–125`. In detail, paths transform at their endpoints. At a frame the axial construction, after its centre normalization, transforms by the gauge at the centre on the left and the inverse gauge at the endpoint on the right. The score and branch tests are invariant and the minimizing frame transforms the same way by uniqueness. Eligible tags have unchanged probabilities. Connector gauges cancel at intermediate points. Thus predictors transform at their coarse endpoints by uniqueness on the minimizing branch and directly on the fallback. The noise is bi-invariant under the corresponding simultaneous actions. This is local and works on these rectangles. Any coarse gauge extends to the finer vertices. Induct from the gauge-invariant pure Wilson law. No assumption on a coarse effective action is needed.

Partition the periodic spacetime rectangle into unit four-cells, with half-open ownership of vertices, at the fixed level \(k\). Each contains a \(d_k\)-by-\(d_k\)-by-\(d_k\)-by-\(d_k\) array of vertices. Use a common rooted spanning tree inside each cell, and two distinct internal non-tree links. These can give two elementary squares. For example include three sides of each of two coordinate squares meeting only at the root, in complementary coordinate planes, and extend that forest to the tree. Orient the missing sides consistently. Transport internal non-tree links back to the root on the tree. Call the two resulting loop variables \(A,B\), and write \(A=(a_0,a), B=(b_0,b)\) in unit quaternions. Write \(\varphi\) for scalar part. Call a cell active if
\[
        h(A,B)=|a\times b|^2
              =\tfrac12[1-\varphi(ABA^{-1}B^{-1})]\ge \eta.       \tag{8}
\]
The small constant \(\eta>0\) will be fixed once. On the product Haar base the probability of \(h<\eta\) goes to zero, since the two holonomies are independent Haar and parallel imaginary parts have measure zero. On the sampled field the same holds uniformly in \(N\) and the geometry at fixed \(k\). Indeed conditional on the penultimate input and tags the whole last field has independent translated noise, and the density on this fixed collection of bonds is bounded by a finite constant depending on \(k\). This estimate applies jointly to any number of distinct cells with the corresponding product bound, since internal bonds are disjoint.

Here are the coordinates used under the Haar base.

1. Keep the tree transports from each root to its vertices. The remaining internal links in the tree gauge, and bridges between cells transported at both ends to the roots, are independent Haar, also independent of the trees. Solve for tree links outwards and apply bi-invariance conditional on the trees.
2. At each root use the oriented orthonormal frame obtained from \(a,b\) by Gram–Schmidt and a positive cross product. Denote its rotation by \(O_v\) and choose a measurable unit quaternion lift \(g_v\) acting by conjugation. Off a Haar null set this works also on inactive cells. In the frame keep the shapes of \(A,B\) (the two scalar parts and the mutual angle of the axes) and the other internal quaternions. A bridge \(T_e\) from root \(v\) to \(v'\) has coordinates \(z_e=g_v^{-1}T_e g_{v'}\). The two choices of lift differ by a sign. The rotation description follows for instance by conjugating by \(\cos(\theta/2)+n\sin(\theta/2)\), which rotates about the unit axis \(n\) by \(\theta\), and only the central signs conjugate trivially.
3. The product base is now a product of cell tuples. A tuple consists of its tree, frame, internal shapes and other internal coordinates, and the outgoing \(z_e\)'s. In particular the rotations are independent Haar rotations given the shapes by simultaneous conjugation, which acts transitively on the frames of each nondegenerate pair. The remaining quaternion coordinates have independent Haar bases by conditional translations. The lifts can themselves be used as coordinates with their induced probability measure. Inverting this parametrization reads only the cell or the two endpoint cells. In these coordinates, changing one tuple affects a bounded number (depending on \(k\)) of last-level likelihood factors.

**PROVED, preliminary alphabet.** Initially record the active flag at each cell, bins of the trees, lifts and internal shapes and quaternions of active cells, and bins of bridges whose endpoints are active. For a bridge, select the representative of \(\{z,-z\}\) whose first largest-in-modulus component is positive, in a fixed order. Record a bin of the representative and the sign separately. Use finite Borel partitions of diameter at most \(\lambda\) of the compact coordinate ranges, including the angle coordinates and the lifted frames. Choose the partitions by finite covers and disjointification, dropping zero-measure bins on the relevant bases. A bound on a bin's diameter concerns the coordinate being recorded. In particular the diameter of a lift bin concerns the lift itself. All flags, including inactive ones, are recorded. No geometry-dependent tuning of the partitions will be needed.

Given the flags and recorded bins the base in a region of complete records still factors by cell tuples. In fact the flag restricts the internal shape alone, and then the bin of each retained bridge restricts just its coordinate. One may uniformly put hidden coordinates on product bases by conditioning each base on its restriction. On an all-active patch, two admissible tuples of values in the same recorded bins determine actual \(Y\) bonds within \(\omega_k(\lambda)\to0\) of each other. This uses only the continuous **inverse** formulas, including the reconstruction of the two vectors from their angle and lengths. No derivative of a frame choice is needed.

### 4.2. Why a fixed partition works

**PROVED, conditional on the local inputs below.** Let \(S\) be the central part of a band, with \(m\) unit cells, and \(V\) the preliminary alphabet in the band, with at least \(r\) further unit layers around \(S\). Allow a fixed enlargement for reading actual link endpoints. Let \(Z\) be a disjoint remote list of level \(k\) readings beyond this band, with separation from \(S\) at least \(2r\). For large \(r\) with the local balls embedded,
\[
                        I(Y_S; Z\mid V)\le C_k m e^{-c_k r}.      \tag{9}
\]
Here \(Y_S\) consists of ordinary level \(k\) links. The same holds with the full hidden tuples of the indicated central cells instead. Constants for the fixed choices are uniform in the dimensions. In this estimate the flags in \(V\) matter.

**CITED local inputs.** I use the finite-range experiment (974) of BLD:16043–16055 with its common cost (981), BLD:16157–16180. There is one list per unit cell containing its finer history, extending by at most one cell. For a ball of fixed cell radius \(R_0\ge20\), conditional on the observations \(Y\), pins of any union of the prescribed lists, and the remaining full collar, the central list law has a comparison kernel independent of the remaining collar. Its TV error is at most the conditional mean of a **common** local cost \(h_0\in[0,1]\) of mean at most \(\exp[-\exp(c b_{k+1}^{\rm cal})]\) on \(Q\). Also use the local propagation theorem BLD:18282–18297, 18341–18350 (Theorem 537), and the simultaneous test bound (979), BLD:16128–16146. The perturbation idea for smooth noisy links occurs in BLD:21706–21733. Here we need partitions in local frames, erased cells, partial bands and exact pins. The following proves the extension.

*Proof of the base estimate.* Enlarge each old list by the hidden tuple at its centre. For the chain rule we also permit a prescribed subset of hidden tuples pinned from the start. The only factors in the old history that read the last ordinary field are the final noise likelihoods given the input and tags. Each has uniformly Lipschitz log in its single output bond at this fixed \(k\), by the chord cost and compact parameter bounds (BLD:21715, 8108). The remaining factors are unchanged. After transformation a bridge factor may use the two endpoint cells for the output. Its fine stencil is within \(o(1)\) of the bridge, so still all factor diameters in unit-cell maximum distance are at most one. For a bridge crossing a unit-cell face, its fine stencil meets only the same two cells in the crossing direction. In any other direction a stencil of diameter less than a unit containing the base meets at most two consecutive cells. Bin restrictions use just the tuples and observed flags. Work well inside the band, with all flags and bins needed for interior factors available. A buffer of a fixed number of cells suffices.

Use the old local experiment at radius \(R_0\) and the new one at \(R_0+2\). If any cell in that larger patch is inactive use cost one and a default comparison kernel respecting the pins. Otherwise condition further on the old exterior including the old collar and on the actual last tuples except the central one (also on it if pinned). It suffices to compare the resulting law of the old central list and the free central tuple. The older pins from lists too far to be old pin centres affect only the old exterior. We keep the pins at their actual readings throughout.

For a freeze, draw auxiliary values \(y'_v\) of **all** tuples out to radius \(R_0+1\) independently from their restricted bases given the records, ignoring actual tuple values even on pins and the collar. Reconstruct \(Y(y')\) on the old patch. The extra layer covers both endpoints of every output bond there. Use the frozen output arguments in the last likelihoods meeting the old free interior or the central tuple. Change no older factor. For every such freeze, the unnormalized density changes by factors between \(\exp(\pm K_{k,R_0}\omega_k(\lambda))\), since all output bonds needed come from tuples in the same bins. This bound on the common support also handles zeros in the unchanged factors. After normalization the TV error is at most \(\epsilon_\lambda\to0\), uniformly. In this new conditional the free central tuple is just a restricted base draw, independent of the old interior. The latter has precisely the old law with frozen outputs, since factors now on fixed data alone cancel.

Use the comparison kernel (974) for that old law and append the central base draw or its actual pin. Average these kernels over the freeze. The result does not use the remaining collar or other unpinned tuples. With the same averaging of the old cost, the price is at most the conditional mean of
\[
   h_{\rm new}=2\epsilon_\lambda+
          \int h_0(\text{history above }k,Y(y'))\,
                   \prod_v d\mu_v(y'_v\mid\text{record}).
                                                                  \tag{10}
\]
Here \(\mu_v\) are tuple bases. One TV price changes the conditional law, the second returns the expectation of the bounded old cost to the original conditional law. Integrate out the extra conditioning just imposed. This gives (974) with one cost for all prescribed pins, including additional hidden tuple pins. The bound is by two for small \(\lambda\), and we do not clip it inside the expectation.

To bound the reference mean, condition on the finer history and tags, the whole record and the tuples outside the freeze. On the active patch the conditional density of the tuples to be replaced differs from their restricted product base by a factor between \(\exp(\pm o_\lambda(1))\). Indeed the affected last noise factors, including those across the edge of the freeze, have this uniform total oscillation. All their endpoint cells are within radius \(R_0+2\). Thus averaging (10), including the defective alternative, gives
\[
       \mathbb E_Q h_{\rm new}\le 2\epsilon_\lambda+
       e^{o_\lambda(1)}\mathbb E_Q h_0+
       C_{R_0}\Pr_Q\{h(A,B)<\eta\}.
                                                                  \tag{11}
\]
Drawing within each bin avoids evaluating an old measurable cost at a possibly exceptional bin centre.

*Propagation and information.* Fix \(R_0\) and \(Q\) large enough for the enlarged local scopes in (979), with the unit-cell geometry just used. Choose \(k\) high first, then \(\eta>0\) small and \(\lambda>0\) small. This makes (11) smaller than any required fixed threshold. The cost is common to the pins, since the old cost was common and the new integration ignores tuple pins. All kernels on conditional null sets can be extended arbitrarily as in (974). The frozen values are drawn on positive-measure bin products. The old restrictions on admissibility are unchanged because the last likelihoods are positive. The new tests use only the old forward scopes with bounded enlargement and have independent randomizations for disjoint scopes conditional on the bare input.

For clarity, Theorem 537 gives a bound \(K(e^{-n/C}+\mathbf1_{\mathcal D_n})\) for the cost at radius \(n\) cells. Its exceptional event requires a connected set of at least \(c n\) centres through the tested cell with a fixed positive average of the base costs, at a fixed connection range. The proof applies to the enlarged lists with the prescribed initial pins, since they are fixed throughout, and with costs bounded by two as just noted (BLD:18307–18335). A positive fraction of the set must exceed a fixed threshold. By (979) applied to these threshold tests at separated centres, the probability for \(l\) specified such centres is at most \((C_Q(\mathbb E_Q h_{\rm new}/c')^{1/16})^{c_Q l}\). There are at most exponentially many candidate sets of each size, by walking a spanning tree twice, and at most exponentially many choices of the fraction. The smallness in (11) beats those exponentials. Summing gives \(C e^{-c n}\). This proves a mean TV bound \(C e^{-c' r}\) at each central tuple using a ball of radius a small fixed fraction of \(r\), by conditioning additionally on its collar and then averaging, as at BLD:18391. This remains true with or without \(Z\), since the interior conditional given the collar does not use the exterior.

Order the central tuples, pinning predecessors. The conditional density of one tuple relative to its restricted base is between \(e^{-K_k}\) and \(e^{K_k}\). Indeed given all other tuples and the earlier history, changing this tuple sees only a bounded number of positive last factors, and internal flag and bin restrictions have already been included in the base. The bound averages to all the stated conditionings. The chain-rule calculation of (5) now gives (9), including on configurations with erased cells. This proves the assertion. \(\square\)

## 5. Exactly which SU(2) data carry the information

**PROVED.** Use a finite rectangular set of cells in a band, with open boundaries for now. Include only bridges with both endpoints in the set. Replace the preliminary alphabet by the following record \(\mathcal R\).

* Keep all flags. At active vertices keep just the internal shapes and framed non-tree coordinates in their bins.
* On the multigraph of active cells joined by all their retained bridges, keep the binned representatives modulo sign.
* For the sign left on each bridge, retain its products around cycles, equivalently on a cycle basis. A pair of parallel edges is allowed as a cycle.

For disjoint such sets the mutual information of the two records equals that of the preliminary alphabets. This assertion includes any pattern of inactive cells.

*Proof.* Average jointly over the vertex gauge groups, independently in each set. This preserves the law, and the action on internal link data needs no gauges from the complement. At each root the rotation of its two-loop frame becomes independent uniform given the orbit, and all tree coordinates become independently Haar after using the non-root gauges. Given the new frame, the root multiplier has two equiprobable lifts. Hence bridge signs are multiplied by \(\sigma_v\sigma_{v'}\) for independent uniform root signs, with any offset from changing the section absorbed into those signs. All other recorded coordinates are invariant under this operation. Two assignments agree in their cycle products exactly if related by vertex signs. Indeed fix one root per connected component and propagate signs along a spanning tree, then use each remaining edge's fundamental cycle. This includes isolated vertices and parallel edges. Thus from \(\mathcal R\) the preliminary record is obtained in law by binning fresh gauge data and choosing uniformly in the recorded sign orbit. For two sets use independent kernels. Conversely \(\mathcal R\) is a function of the preliminary record. Data processing gives equality. The proof uses only the gauge invariance of the marginal field, without gauge invariance of a law with arbitrary fine pins. \(\square\)

### 5.1. Localizing the cycle products

**PROVED.** In an open cell rectangle the cycle data can be truncated to cycles within distance \(m+2\) of a cell, at a conditional entropy cost at most
\[
                     C_k |\mathcal V| e^{-c_k m},                 \tag{12}
\]
where \(\mathcal V\) is its vertex set and distance is in unit cells. Equivalently one can use all simple cycles of length at most \(K m\), with \(K\) fixed. Both statements allow the same mask. On a spatial torus one could additionally pay at most three global bits, but no assertion about periodic homology is needed for the open-box argument.

*Proof.* Given the last input and tags, the inactive flags on distinct cells are independent with probabilities at most \(p_k(\eta)\to0\), by (8) and the uniform density bound. Decrease \(\eta\) if necessary when making the choices in §4.2. Join inactive cells at maximum distance one. The probability that a fixed vertex is in an inactive component of size \(\ge m\) is \(\le C e^{-c m}\). Indeed such a component contains a connected subset of size \(m\) through the vertex. Counting by a doubled tree walk gives at most \(D^{2m}\) choices at fixed maximal degree \(D\). Use \(D^2p_k(\eta)<1\). This argument is uniform on finite rectangles including boundary cells.

First retain all parallel pairs, reducing to one edge per active nearest-neighbor pair. Before deletions every mod-two cycle in a rectangular grid is a sum of elementary square boundaries. Split an even subgraph into closed walks and commute steps along different axes by unit square moves, keeping every intermediate vertex in the rectangle, then cancel the opposite steps on each axis. In a filling of a surviving cycle keep the all-active squares separately. Group all remaining squares by the inactive component they touch. Each touches only one such component. Every edge with a deleted endpoint cancels within its own group, since it is absent on the original cycle and any square containing it belongs to that group. The boundary of each group is therefore an even **surviving** graph among the neighbors of the component. Its edge count is at most a fixed constant times the component size by bounded incidence. It splits into simple cycles there. This proves the generation claim for small components, without assuming the punctured grid is simply connected. If a spatial direction is periodic, step commutations work on the lift with the endpoint shifted by a winding. The full grid cycle space modulo square boundaries has dimension at most the number of periodic directions. The subspace of surviving cycles has image of at most that dimension, accounting for the optional global bits.

The remaining cycle data can be supplied by signs of the surviving edges in the neighborhoods of components of size at least \(m\). Their locations are known from the mask. Each component costs at most a constant times its size in bits. Expectation gives (12), with conversion to nats absorbed in \(C_k\). Including redundant short cycles has no additional information cost. For two records the difference in their mutual information after truncation is bounded by the sum of these two conditional entropies, by the chain rule. \(\square\)

### 5.2. A reading using differences of loop traces

**PROVED.** There is a deterministic implementation of the resulting finite record on the actual \(Y\)'s using only flags and functions of alternating trace differences on bounded paths. In particular, with both records measured this way, an abelian link law gives mutual information zero at every size. Define, for three loops with a common base,
\[
       D(A,B,W)=\tfrac12\{\varphi(AWB)-\varphi(ABW)\}.
\]
Quaternion multiplication gives
\[
 \begin{split}
    D(A,B,W)&=(a\times b)\cdot\operatorname{Im} W,\qquad
    D(A,B,AB)=h(A,B),\\
    D(A,B,ABV)+D(A,B,ABV^{-1})&=2h(A,B)\varphi(V).
 \end{split}                                                       \tag{13}
\]
Indeed the vector part of \(AB\) is \(a_0 b+b_0 a+a\times b\), and \(V+V^{-1}=2\varphi(V)\mathbf1\). Also \(AB-BA\) has vector part \(2a\times b\) and scalar part zero, so its squared chord is \(4h=2-2\varphi(ABA^{-1}B^{-1})\). These identities are also kernel checked below. In (13) the two anchors alone give the flag. Use the last formula only at active roots, with a denominator bounded away from zero.

To specify the required finite functions, \(\varphi(V)\) and \(\varphi(EV)\) for \(E=A,B,AB\) determine \(V\) in the local frame. Indeed \(\varphi(E)\varphi(V)-\varphi(EV)\) is the dot product of the two imaginary parts. The three row vectors have determinant \(h\). The coordinates of the rows themselves follow from the two scalar parts, \(\varphi(AB)\), and the positive frame convention, using the displayed product law. This reads every internal shape and framed variable. For a bridge \(T\) read the three loops \(TE'T^{-1}\), with the analogous three choices \(E'\) at its other root. These determine the rotation of the other frame into the first and thus the projective bridge and its chosen representative. For a cycle read the quaternion of the ordered bridge product based at its start. The product of the exact selected representatives, using inverses for reverse traversal, differs from that quaternion by the desired central sign. Binning of representatives is **after** this sign computation. All loops used in these instructions are tree transports and their concatenations within the indicated active cells and bridges. Thus with the length version of (12) the required word lengths are \(O_k(1+m)\) on the fixed grid. No path through an inactive cell is used to read a surviving sign. The flag test itself uses the two specified loops in every cell.

This gives a finite output per box with a fixed number of bins per continuous coordinate and the short cycle bits. The real trace comparisons for binning are exact measurable functions. I do **not** claim that an arbitrary rounding of each individual raw trace to a fixed number of decimal places implements these functions. If the holonomies commute at all cells, every flag is inactive, so the record is constant, including the mask. This remains true for any law supported there, even with spatial dependence. In pure SU(2) the estimate in (11) uses the opposite regime, in which the exceptional cells can be made rare with a single positive threshold at fixed \(k\).

## 6. The physical pressure statement reached by this argument

**PROVED theorem, conditional on the named matched inputs.** Fix a common extraction in §§1,3,4 and any sufficiently large fixed \(t_*>0\) in the question's range. No compact interval, tolerance in B, realization of A, or tuning of \(t_*\) to a mesh is used to choose \(k,\eta,\lambda\). They may be fixed once in the indicated order. For any \(q>0\) put \(t=t_j=2^j t_*\), and use
\[
 \begin{split}
 u&=16\lfloor t/16\rfloor,\qquad s=\lceil t^{4+q}\rceil,\\
 w&=\lceil K_q\log(2+t)\rceil,\qquad m=w .
 \end{split}
\]
Use integer physical spatial periods \(L\) arbitrarily large compared to \(s\), the Wilson time circle \(u\), and two bands centred at \(0,u/2\) of half-width \(b_0 w\) in unit cells. Here \(b_0\) is a sufficiently large fixed integer and \(K_q\) a sufficiently large fixed constant. Make the bands half-open unions of cells. Restrict to the **same** open spatial cube of \(s^3\) cells in both bands. Read there just the finite records of §§4–5 through cycles of length \(K m\) as in (12). Write \(R_0,R_1\) for these records, now using subscripts for the two bands. Define
\[
                 F_j=(t/s)^3\, I(R_0;R_1)                         \tag{14}
\]
in any ordered limit of their finite tables, refinement first at fixed \(u,L,s\), then \(L\to\infty\). The initial finitely many times without room may be ignored. These limits exist after a common further extraction by finite-dimensional probability compactness and diagonalization over integer \(L,j\). Entropy is continuous on each such finite simplex, with \(0\log0=0\). No stationarity or extremality assumption at infinity is imposed. The estimates hold for every such choice, and as bounds on ordered lower and upper limits if one prefers not to select the tables.

Then for all large \(j\)
\[
 \boxed{\quad C_j/2-O_q(t_j^{-q})\ \le\
                P(t_j)-O_q(t_j^{-q})\ \le\ F_j\
                     \le\ 128 P(t_{j-2})+O_q(t_j^{-q}).\quad}      \tag{15}
\]
The same lower error may be used in the first two expressions. In particular, writing
\[
 \mathfrak d(V)=1-\sup_{0<l<M<\infty}
  \limsup_{J\to\infty} J^{-1}\#\{0\le j<J:V_j\in[l,M]\},
\]
one has the **exact identity**
\[
                  \boxed{\mathfrak d(C)=\mathfrak d(F).}          \tag{16}
\]
This statement concerns occupation on the common Wilson construction. The finite tables need the true joint probabilities. The size of their supports does not evaluate those probabilities.

*Proof of (15), uniform estimate before limits.* Let \(I_{\rm all}\) be the information of the preliminary alphabets of the two bands on the whole periodic spatial section. Take \(X_i\) the opposite microscopic slices. In (5) take physical distance parameter \(w\). Apply (9) to the resulting inner bands with another buffer of order \(w\), choosing \(b_0\) large enough for the endpoint margins. Append the two alphabets to the inner lists and use the chain rule as in (5). The remote observations here are generated by the other band's ordinary \(Y\), as required in (9). The number of inner cells is \(O(L^3 w)\). This gives
\[
        G(u d_N) \le I_{\rm all}+ C_k L^3 (1+w)e^{-c_k w}.
                                                                  \tag{17}
\]
Conversely all preliminary data are obtained separately by the two disjoint forward cones of the bands, with independent kernel randomness. Enclose each cone in a bare slab about its centre. Both free gaps can be made at least \(t/4\) in physical length for all large \(j\), since \(u=t+O(1)\) and \(w=o(t)\). They may be rounded to even lattice lengths by slightly enlarging the slabs. Thus (3) gives
\[
             I_{\rm all}\le 2G(\lfloor t d_N/4\rfloor).           \tag{18}
\]
All \(G\)'s refer to the original spatial section of side \(L d_N\) at one and the same bare parameter. No value of a pressure at the rounded time is identified with its value at \(t\).

Tile the spatial section by \(\lfloor L/s\rfloor^3\) disjoint \(s\)-cubes, leaving the remainder unobserved. Discard all preliminary symbols based in the remainder and bridge symbols across tile boundaries. This costs at most
\[
             C_k w \big(L^2 s + L^3/s\big)
\]
in any of the two marginal entropies or the joint entropy, by finite alphabet size. For each of these three entropies the difference between the sum of tile entropies and the entropy of their union is nonnegative and at most \(C_k\lfloor L/s\rfloor^3 u s^2\). Indeed the difference is the sum of the informations of each tile with its predecessors. Each is bounded by (7) and data processing, since every retained symbol uses only the \(Y\)'s on that tile. All tile laws agree by block translation invariance. Subtract the three entropy comparisons and use §5 within each open tile. By (12) the long-cycle cost per tile is \(O_k(s^3 w e^{-c_k m})\). Consequently
\[
 \left|\frac{I_{\rm all}}{L^3}-\frac{I(R_0;R_1)}{s^3}\right|
           \le C_k \left(\frac{u}{s}+\frac{w s}{L}
                                      +w e^{-c_k m}\right).       \tag{19}
\]
Here \(w\le u\) on the tail. Replacing the tile count by \(L^3/s^3\) uses the same finite alphabet bound before quotienting.

Multiply by \(t^3\). By monotonicity \(G(u d_N)\ge G(\lceil t d_N\rceil)\). Apply the physical limits in (17)–(19). The latter bare time gives \(P(t)\), and the right of (18) gives \(2\cdot4^3 P(t/4)\) after normalization. The period-\(2t\) comparison in (1)–(2) uses the exact double of the chosen period for \(t\). All approximants here are allowed by (540), (3459) and the common lengths hypothesis. The boundary term is \(O(t^4/s)\), and the two exponential terms after normalization are \(O_q(t^{-q})\) by increasing \(K_q\). This proves (15). In particular \(s\) is an observation size held fixed when space opens. We never replace the thermodynamic limit by a torus of side \(s(t)\).

*Proof of (16).* More generally, suppose \(X,Y\ge0\) and \(aX_j-e_j\le Y_j\le b X_{j-d}+e_j\), with \(a,b>0\), fixed nonnegative integer lag \(d\), and \(e_j\to0\). For fixed \(0<l<M\), outside finitely many indices,
\[
 \{Y_j<a l/2\}\ \subset\ \{X_j<l\},\qquad
 \{Y_j>2 b M\}\ \subset\ \{X_{j-d}>M\}.
\]
Sum the counts. The lag changes a single tail count by at most \(O(d)\). The two tails for \(X\) are disjoint in the original prefix. Dividing by \(J\) and taking lower limits bounds the lower outside frequency for \(Y\) on the expanded interval by that for \(X\). Enlarge the new interval further if necessary. Conversely use \(X_j<l/(2b)\Rightarrow Y_{j+d}<l\) and \(X_j>2M/a\Rightarrow Y_j>M\). Infimize over endpoints on both sides. This proves equality, since the deficit is the infimum of lower outside frequencies. Use \(X=C,Y=F\) with (2), (15). No interchange of the two tail limits, or tightness of either tail, was used. \(\square\)

**PROVED, a control and a necessary consequence.** Any positive finite limiting \(P\) forces \(F_j\) to stay between two fixed positive finite constants eventually. Moreover the information itself in a tile then grows on the order of \((s/t)^3\), with a positive lower coefficient. A finite common label has entropy bounded independently of tile size and cannot supply this lower bound. A genuine abelian law on the measured links gives zero for this same statistic by (13), regardless of the information in its other coordinates. This comparison excludes an account of a positive thermal coefficient solely by a channel invisible in these SU(2) data. It does not exclude an emergent radiative field whose values are encoded in the active data. Nothing here proves that those data cease transmitting information at the required rate.

## 7. A second result, exact at the same time using only bare commutators

**PROVED below.** This result does not use §3's reverse history, the constants in §4, or any coarse action. It uses the fixed-box heat bound (540), \(\beta_N\to\infty\), and the Wilson plaquette product. For the constant-width version use also \(\liminf\beta_N/\log d_N>0\), the selected SU(2) slope input of BLD:45677–45684. The bands here are in **microscopic** units. This gives a separate path to the physical observable and a stronger conclusion than a one-sided information test.

For two random lists with joint law \(p\) use the affinity
\[
 {\cal A}(p)=\int\sqrt{p(x,y)p(x',y')p(x',y)p(x,y')}.
                                                                  \tag{20}
\]
This is the affinity of the two wirings of independent pairs, with any common dominating measure. It is unchanged by separate reversible processing in law and can only increase under separate probability kernels by Cauchy–Schwarz. The zero-noise identity used here also occurs in the outside thread, `_astra-thread/research/mass-gap/ym4d-20261215/followup/force62.md:9–24`. Use the probability laws before taking any limit, including when the readings satisfy identities and have singular coordinate distributions.

Let \(b\) be the even temporal period and \(n\) the common spatial side. In each of the two strips of integer radius \(w\) about times \(0,b/2\) take all internal links. At each vertex and outgoing edge of these strips use the fixed finite list of local loops specified in §7.5. For the measured links take **only**
\[
                    1-\varphi(U V U^{-1} V^{-1})                 \tag{21}
\]
for the indicated pairs of loops, based together. Both the number per vertex and their lengths are bounded by absolute constants. Denote the resulting pair law by \(p_{\rm com}\). Either of these versions works.

* Use actual bare links and a sufficiently large **constant** \(w\).
* Use \(w=\lceil K\log(2+d_N)\rceil\) and, before reading the loops, independently perturb every strip link by group heat of time \(\tau\le c_0/\beta_N\), generator the Laplacian on the unit three-sphere. Here \(c_0>0\) is a sufficiently small fixed number and \(K\) sufficiently large. Zero noise is allowed. The noise is a measurement kernel integrated against the original measure. One may instead use any independent bi-invariant errors with the small-tail property in §7.3.

For either version and every fixed \(t\) in range sufficiently above \(Q\),
\[
 \boxed{\displaystyle
        C(t)=\lim_{L\to\infty}\ \operatorname{Lim}^{\pm}_{\rm ref}
             (b/n)^3[-\log {\cal A}(p_{\rm com})].}               \tag{22}
\]
The inner expression may use liminf or limsup with the same final answer. More precisely, at fixed \(t,L\), every limiting unscaled cost is between the full finite-section limiting \(D(b)\) minus \(24\log2\) and that \(D(b)\). No claim of separate convergence of the unscaled cost is needed. As throughout, \(b/d_N\to t,\ n/d_N\to L\), and the \(2b\) period used for comparison has exactly the same coupling and \(n\). Only the \(b\) circle is required for (21). In the abelian experiment all the numbers (21) are zero, even with independent errors in that group. A hypothetical positive limiting coefficient in the selected pure SU(2) theory must be visible at **full strength in (22)**.

### 7.1. Vanishing physical thickness

**PROVED.** Write \(p_X\) for the opposite bare central rows, \(p_S\) for the two full raw strips. By (1), the square roots in (20) join four positive half-period kernels, so \({\cal A}(p_X)=M(2b)/M(b)^2=e^{-D(b)}\). If \(w/d_N\to0\), then at fixed \(t,L\)
\[
                     {\cal A}(p_S)= e^{-D(b)}+o(1).                \tag{23}
\]
In fact choose the continuous positive normalized Perron function \(v\) of \(R\). Existence follows by the compact variational maximum, replacement by absolute value and the strictly positive kernel in (104). Use invariant probability \(v^2 dx\) and reversible Markov densities \(K_a(x,y)=R^a(x,y)/(v(x)v(y))\) against it. They compose by the transfer rule. On a strip take its stationary path law with these transitions, restoring intermediate temporal links with their actual conditional law, or integrate them out since they carry no extra cross-strip information given the rows. Against two independent such strip laws the joint density is
\[
             K_g(X_0^+,X_1^-)\,K_g(X_1^+,X_0^-)/M(b),
                     \qquad g=b/2-2w,
\]
where the signs index the end rows. Compare with \(K_{b/2}(X_0,X_1)^2/M(b)\), which appends independent conditional strip draws to the central rows. For each gap factor separately its squared \(L^2\) difference from the central kernel is
\[
                 M(b-4w)-M(b).
\]
Indeed the two squared norms are \(M(2g), M(b)\) and the inner product is \(M(g+b/2+2w)=M(b)\), by closing the path. The difference tends to zero by (540). Explicitly for a fixed earlier time \(b'\) in range with \(b-b'\) of order \(d_N\), use
\[
 e^{-(b-4w)E}-e^{-bE}\le 4w E e^{-(b-4w)E}
                  \le \frac{4w}{b-4w-b'}\,e^{-b'E}\quad(E\ge0)
\]
on the lattice energies and sum. Hence the products differ in \(L^1\) by \(o(1)\) by Cauchy–Schwarz, and \(M(b)\ge1\). Affinity is continuous under TV in this estimate, since \(\|\sqrt f-\sqrt g\|_2^2\le\|f-g\|_1\), and either wiring uses just two independent copies and a permutation. The central-row comparison has exactly the original affinity by retaining those rows and appending separate kernels. This proves (23).

### 7.2. A uniform bound on specified costly faces

**PROVED.** We need a bound uniform in the number, shape and disposition of the specified faces. A useful proof uses just the SU(2) electric convolution and trace Hölder. Related estimates are BLD:3180–3186, the outside thread `followup/rare55.md:63–84` (same directory prefix as for (20)), and the lane `library/next-plan-astra63.md:301–305`. Here is a proof for the actual rectangles. For a set \(S\) of \(m\) distinct elementary faces,
\[
       \Pr\{\|1-U_p\|_{\mathbb R^4}>H/\sqrt{\beta}\ \ (p\in S)\}
             \le (C e^{-cH^2})^m                                  \tag{24}
\]
for \(H\) sufficiently large and \(\beta\ge2\). This includes \(H\) proportional to \(\sqrt\beta\).

Take a single orientation first and use one of its axes as time. Put \(h(u)=1-\varphi(u)\). The one-bond convolution \(L_\beta\) with \(e^{-\beta h}\) satisfies \(0\le L_{\beta/2}\le C L_\beta\) in operator order. For completeness, on spherical harmonics of degree \(l\) its multiplier divided by the constant multiplier is \(I_{l+1}(\beta)/I_1(\beta)\), with \(I_j\) the modified Bessel function. Here is a derivation. The spherical average of a degree-\(l\) harmonic about a pole is its value at the pole times \(\sin((l+1)\theta)/((l+1)\sin\theta)\). Indeed the radial Laplacian \(\partial_\theta^2+2\cot\theta\,\partial_\theta\) has eigenvalue \(-l(l+2)\) on that average by the Euclidean polar Laplacian, and multiplication by \(\sin\theta\) gives the ordinary sine equation with the stated normalization. Harmonics span by polynomial density and the decomposition of homogeneous polynomials into harmonic polynomials times powers of the squared radius (subtract the Laplacian successively, using \(\Delta(|x|^{2r}Y_l)=4r(l+r+1)|x|^{2r-2}Y_l\) in four dimensions). Integrate the radial average with \(2\sin^2\theta\,d\theta/\pi\). Integrating by parts gives the unnormalized multiplier \(2e^{-\beta} I_{l+1}(\beta)/\beta\), with \(I_j(z)=\pi^{-1}\int_0^\pi e^{z\cos\theta}\cos(j\theta)\,d\theta\).

For integer \(j\ge1\), \(I_{j+1}(z)/I_j(z)\) is the mean of \(x\) under the density proportional to \(e^{zx}(1-x^2)^{j-1/2}\) on \([-1,1]\). For example the Fourier integral gives \(I_j(z)=\sum_{r\ge0}(z/2)^{2r+j}/(r!(r+j)!)\) by expanding the two complex exponentials. The integral of the tilted density is proportional to \(z^{-j}I_j(z)\), by even moments with successive moment ratio \((2r+1)/(2r+2j+2)\) by parts. Differentiate its log using the series. Thus the ratios are positive and increasing by the variance derivative. Their product for \(j=1,\ldots,l\) proves the normalized order. The scalar ratio is bounded by the Haar formula in \(h\), with density \(2\sqrt{2h-h^2}/\pi\), by scaling at zero.

Insert the moment \(e^{(\beta/2)\sum_{p\in S}h(U_p)}\) in the original law for this orientation. Each affected electric factor now has the smaller exponent. Tensor products, the commuting vertex projection and the magnetic sandwiches preserve the order, giving \(0\le T_i\le C^{m_i}T\) for the modified step with \(m_i\) insertions. For period \(B\), trace Hölder gives
\[
       |\operatorname{Tr}\prod_i T_i|
          \le\prod_i(\operatorname{Tr} T_i^B)^{1/B}
          \le C^{\sum m_i}\operatorname{Tr}T^B
\]
by eigenvalue ordering from the variational characterization. The trace inequality can equivalently be obtained in finite rank from the bound on products of the first \(r\) singular values by the product of the individual first \(r\) products (take exterior powers), then sum using convexity of the exponential on the ordered log lists and use scalar Hölder. For that summation, the partial sum inequalities bound every sum of positive parts above a common log threshold by maximizing over \(r\). Integrate against the exponential of the threshold. Pass to compact kernels by finite-rank approximation in the indicated Schatten norms, or directly use the same exterior-power bounds. On the event, \(h>H^2/(2\beta)\). For arbitrary \(S\) keep its most populous orientation, at least a sixth of its faces, and use exponential Markov. This proves (24). There is no increment of the matched bare coupling. The smaller one-bond exponent is only a moment estimate.

### 7.3. Conditional exchange in a strip

**PROVED.** Write \(\pi:SU(2)\to SU(2)/\{\pm1\}\) for the quotient. Observe in a strip \(O_e=\pi(U_e E_e)\), where the errors are independent and independent of the input. Use either the noiseless case or an error law satisfying
\[
                  \Pr\{|1-E_e|>\epsilon/\sqrt\beta\}\le p_*       \tag{25}
\]
with fixed sufficiently small \(\epsilon,p_*\). This includes the heat in §7. The coordinate functions have Laplacian eigenvalue \(-3\), so \(\mathbb E |1-E|^2=2(1-e^{-3\tau})\le6\tau\) and Markov suffices.

Use any measurable lifts \(o_e\) of \(O_e\). In the strip write the actual links as
\[
                         U_e=s_e o_e E_e^{-1},\qquad s_e=\pm1 .
\]
Under the product Haar base, conditional on \(O\), the signs are independent fair and the errors retain their independent original laws. This follows by first right translating each independent link by its error, then disintegrating Haar over the two-element fibers. The conditional Wilson law is obtained by weighting this representation and the exterior variables by the plaquette product, including all boundary factors. Let \(A_X\) be the central spatial row modulo the vertex **sign** gauges only. Let \(Z\) be any exterior data separated from the internal strip variables, allowed also to use independent draws there. The key estimate is
\[
 \mathbb E\, d_{\rm TV}\big(\mathcal L(A_X^0\mid O,Z),
                                  \mathcal L(A_X^0\mid O)\big)
            \le C n^3\begin{cases}
                         e^{-c\beta w}&(E_e=1),\\
                         e^{-c w}&\text{under (25)} .
                      \end{cases}                                 \tag{26}
\]
Here \(A_X^0\) means the central errors and spatial plaquette sign products \(\prod_{\partial p}s_e\), relative to \(O\). With \(O\) they give \(A_X\) up to three signs. We have \(n,b\) large compared with \(w\), and the exterior does not read any of the strip interior to be exchanged. In particular \(Z\) may include the whole opposite strip and its observations. Neither a worst conditional nor independence of the plaquette signs is claimed.

*Splitting the positive factors.* A face wholly inside the strip has factor
\[
        f_p(s_p,E)=\exp[-\beta h(s_p V_p(E))],\qquad
        s_p=\prod_{\partial p}s_e,
\]
where \(V_p(E)\) is the ordered product of the unsigned lifts with errors, accounting for edge inversions. Split it into two nonnegative summands, the first
\[
    m_p(s_p)\prod_{e\in\partial p}\mathbf1_{\{|1-E_e|\le\epsilon/\sqrt\beta\}},
    \qquad
    m_p(s)=\inf_{\text{all four errors small}} f_p(s,E),
\]
and the residual. Give each face a mark when the second summand is used, independently conditional on all actual data with probability residual divided by \(f_p\). At zero noise use the exact constant \(m_p(s)=f_p(s,1)\) and no marks. Other plaquettes, including those going outside the strip, are unchanged.

If the four errors are small and \(|1-U_p|\le H/\sqrt\beta\), the conditional mark probability is at most \(C(H\epsilon+\epsilon^2)\). Indeed changing the four errors within the balls changes a unit product by at most \(8\epsilon/\sqrt\beta\) in chord. Use \(2h(u)=|1-u|^2\) to compare the two log factors and \(1-e^{-a}\le a\). Fix a large \(H\), then a small \(\epsilon\), and a small \(p_*\). In the noisy case call a face exceptional if it is marked or expensive in (24). Without noise call it exceptional if \(\varphi(U_p)\le0\). For any prescribed \(l\) distinct interior faces, the probability that **all** are exceptional is at most \(\kappa^l\), where \(\kappa\) can be chosen arbitrarily small on a sufficiently late tail. In fact each exception requires an expensive face in (24), a large error on an incident edge, or a mark produced by an independent uniform draw below \(C(H\epsilon+\epsilon^2)\). Nonpositive trace is expensive for large \(\beta\). For each assignment of causes at least one cause accounts for at least a third of the faces. For the link cause each edge is in at most six faces, so at least \(l/18\) distinct errors are needed. Sum over at most exponentially many assignments including choices of edges and use (24), (25) and the independent uniforms separately. In the noiseless case take \(\kappa\le e^{-c\beta}\), using (24) with \(H=\sqrt\beta\). These are estimates under the unconditioned true law with its observations and marks.

*Exchange with pins.* Expose the central sign products and the central errors in a deterministic order. At any step let \(P\) be the earlier readings. Draw two independent complete samples given \((O,P)\), including their marks and exteriors. Averaged over \((O,P)\) each sample still has the original law. For an interior face put \(d_p=s_p^{(1)}s_p^{(2)}\). Take the union of all marked faces from the two copies and all faces with \(d_p=-1\). Join faces sharing a vertex or belonging to a common elementary three-cube, including opposite faces of a cube. Every member of this union is exceptional in at least one copy. Indeed if both faces are unmarked and the signs disagree, each copy has small errors on all four links. The two unsigned products are within \(8\epsilon/\sqrt\beta\), but the signed products have opposite signs relative to them. In the noisy case, if neither is expensive in (24), then \(2\le (2H+8\epsilon)/\sqrt\beta\), impossible on the tail. At zero noise one scalar part is nonpositive. Expensive faces enter only the probability estimate. The exchange set itself uses just marks and sign disagreements.

A component touching the tested face or a face incident to the tested edge has probability at most \(C e^{-c m}\) of reaching size \(m\), or \(C e^{-c\beta m}\) without noise, after averaging. For a prescribed connected set of \(m\) faces in the union, at least half must be exceptional in one copy. Sum over subsets and copies and use their **individual** unconditional estimates, then the bounded-degree doubled-walk count from the tested location. This uses no conditional product estimate on rare events.

On the complement of this long-component event, take \(m\) a sufficiently small fixed multiple of \(w\), rounded down. If the target is a face with \(d_p=1\), the two answers already agree. If it has \(d_p=-1\), choose its component. For an error target choose the component of the union incident to the edge, if any. All its incident union faces belong to a single component. When there is none, exchange just that error. Otherwise the chosen component and a box around it fit strictly inside the strip, in an embedded lift with several layers to spare. All unmarked factors at the tested edge in the no-component case have both errors small.

On this component the differing faces alone form a compactly supported closed mod-two 2-cochain in the lift. Indeed the product of all \(d_p\)'s on a unit cube is one, and its differing faces, if any, belong to one component. There is a sign cochain on edges supported inside the box with coboundary exactly this subset. Here is a direct construction in additive notation. Write \(f_{\mu\nu}\) for the closed cochain extended by zero. Set the first-direction primitive to zero and the transverse entries to \(\sum_{i<x_1} f_{1\nu}(i,x_\perp)\). Its curl is \(f\) by summing the cube relations from the empty side. Past the upper end this leaves a compactly supported closed transverse 1-cochain. It is the gradient of a function on the three-dimensional transverse grid by path integration (step commutations and backtracking). Choose the function zero in the connected exterior of the transverse box. If this function is \(v(x_\perp)\), subtract the full gradient of the product \(v(x_\perp)\mathbf1_{\{x_1\text{ in upper tail}\}}\). This removes the tail with at most one layer of extra support and keeps the curl. Choose this rule deterministically from the component, breaking coordinate ties in a fixed order.

Multiply **both** sign fields by the resulting common edge signs. Swap the errors on all edges incident to the component's faces and swap the two mark choices on those faces. On those faces the sign products exchange and all error arguments exchange, so the paired weights are preserved. Elsewhere an adjacent affected face outside the component is unmarked in both copies. Any swapped error there was small in both, its sign product does not change, and the constant factors are preserved. Farther factors, including all exterior ones, do not change. The union itself is unchanged, since all \(d_p\)'s and the union of marks are unchanged. Thus this is a measure-preserving involution for the pair, preserving the sign counting and error product bases. It fixes the common pins, since a pinned sign product has no discrepancy and a pinned error agrees in both. It also fixes the exteriors. These statements can equally be read by disintegrating the two histories with the common sign-product constraints and common error coordinates first. The signs have uniform counting base on the corresponding affine fibers and the remaining errors still have product base before weighting. No pin of an individual link sign or of a winding is used.

Consequently for every test of the target in copy one paired with \(Z\) of copy one, replacing that target by copy two costs at most the long-component probability for tests in \([0,1]\). The replacement gives the product conditional on \((O,P)\). This yields the mean conditional TV bound at this step, allowing the test also to depend on \((O,P)\). Replace the conditional draws from last to first, keeping the actual earlier readings at each comparison. The errors add, there are \(O(n^3)\) draws, and this proves (26). \(\square\)

### 7.4. Winding signs and the two wirings

**PROVED.** Define the reduced central row \(B_X\) independently of noise by keeping its actual projective links and the plaquette products of signs relative to any fixed lifts of those links. It is a function of \((O,A_X^0)\), since \(o_e E_e^{-1}\) differs from the chosen lift by a computable sign. To reach the full row up to vertex signs add just the three winding signs in the spatial directions. In fact the ratio of two sign assignments agreeing on the plaquettes is flat. Lift to the grid and propagate a vertex sign by paths, independent of the path by square commutations. The propagated signs descend if and only if the three periods are trivial. As in §5 the independent vertex sign gauges of the two central rows are uniform on each orbit, by invariance of the pure Wilson law. Thus adding the three signs on each side to \(B_X\) recovers the full-row joint law by separate randomizations.

Here a small entropy statement alone would be insufficient. For any joint law augmented by labels with at most \(r_0,r_1\) values on the two sides, its affinity **after dropping the labels** is at most \((r_0r_1)^4\) times the original affinity. Indeed take the nonnegative square root kernels \(K_{ij}\) for each label pair against common product bases. For the dropped law the kernel is \((\sum K_{ij}^2)^{1/2}\le\sum K_{ij}\) pointwise. The affinity is the fourth power of the Schatten 4-norm of the kernel, monotone for nonnegative kernels in pointwise order by (20). Use the triangle inequality and bound each subkernel norm by the full block kernel norm, by restriction to an input and an output subspace. Here the measures admit product bases since the full Wilson density is bounded at any fixed lattice and processing is separate. Thus
\[
            {\cal A}(p_X)\le {\cal A}(p_{B_X})\le
                                2^{24}{\cal A}(p_X).              \tag{27}
\]

From the two \(O\)'s produce the two reduced central rows by independent conditional draws given their **own** \(O\)'s. By (26) the joint error in TV is at most twice its right side. Indeed first replace the central reading on one side given both observations and the other central reading, then the other given both observations. Both remote lists are admissible. For constant \(w\) chosen so \(c w\liminf\beta_N/\log d_N>3\) in the noiseless case, or sufficiently large \(K\) in the noisy case, this tends to zero at each fixed \(L\). Write \(p_O\) for the pair of full observed projective strips. By processing and TV continuity,
\[
              e^{-D(b)}-o(1)\ \le\ {\cal A}(p_O)\
                       \le\ 2^{24}e^{-D(b)}+o(1).                 \tag{28}
\]
The lower inequality uses (23) and the separate observation kernels. The upper uses the just constructed recovery and (27). At fixed \(t,L\), (540) bounds \(D(b)\) from above uniformly. Hence these absolute errors vanish also after taking logs at fixed dimensions. The log loss of \(24\log2\) in the remaining direction vanishes upon multiplication by \((t/L)^3\) and opening space. Using TV in (28) **after** opening space would not justify this argument.

### 7.5. Local commutator list

**PROVED.** The pair affinity of the \(O\)'s equals that of a finite list per site of the measurements (21). In this subsection choose arbitrary SU(2) lifts of the observed projective links to evaluate words. Central changes in the links do not affect (21). The following recipe avoids measuring a long loop to get a global frame.

At every vertex choose the two positive spatial unit squares in planes \(12,13\) based there, with holonomies \(A,B\). At every positive edge \(e=(v,v')\) internal to the strip, also use \(C\) equal to either square at \(v'\) transported back by that edge. All frames of the squares will be constructed at the corresponding vertices. For a based word \(W\), the following subroutine obtains \(\chi(W)=\varphi(W)^2\). For \(V=A,B\) read \(\tfrac12(1-\varphi([W,V]))\) and \(\tfrac12(1-\varphi([W^2,V]))\), where \([W,V]=WVW^{-1}V^{-1}\). The second is \(4\chi(W)\) times the first, by (8) and \(\operatorname{Im}(W^2)=2\varphi(W)\operatorname{Im}W\). If both first values vanish then \(W\) is central provided the anchors are nonparallel. Return one in this case.

Use the subroutine on the words \(A,B,AB,C\) and on \(D^{-1}E,DE\) for the pairs
\[
                    (A,B),\quad (A,C),\quad (B,C),\quad (AB,C).
\]
Do this for each of the two possible \(C\)'s. This specifies a fixed list, wholly within the strip. For computations take the lifts of the individual squares with positive scalar part, retaining the product lift for \(AB\). Then
\[
       \operatorname{Im}D\cdot\operatorname{Im}E
                =\frac{\chi(D^{-1}E)-\chi(DE)}
                       {4\varphi(D)\varphi(E)}.                  \tag{29}
\]
This is the difference of the squared sum and squared difference of the scalar product of the real parts and the dot product of the vectors. First recover \(a\cdot b\) and hence the signed \(\varphi(AB)\). For each \(C\) the other three pairs now recover its imaginary part in the root frame, including the normal component, since \(\operatorname{Im}(AB)=a_0 b+b_0 a+a\times b\). With both \(C\)'s this determines the rotation carried by the edge between the endpoint frames. Rotating the two axes and their oriented cross product specifies an element of \(SO(3)\), so every projective link in those frames has been recovered. The two square variables at each vertex under product Haar have independent Haar laws by conditioning on all but one private edge in each. Thus parallel axes and the zero scalar parts used as divisors, including that of the product lift, form null sets. Absolute continuity at each finite mesh, also after the independent link noise, suffices. The exceptional union is finite on each torus. No uniform inverse bound is claimed in this calculation.

The law of both observed strips is invariant under independent vertex rotations, by local gauge invariance and the conjugation-invariant errors. A fixed lift change only changes signs and leaves all the used squared quantities unchanged. The reconstructed representative can therefore be independently randomized by Haar vertex rotations on each strip to recover the joint law. Conversely (21) is determined by \(O\). This proves the equality of affinities. Equations (27)–(29) and (1) prove (22) with the stated limits. \(\square\)

**PROVED scope.** The measured sign-insensitive data in (22) need no global flux bits. There is no projected partition function. The full original thermal lists occur in (23) and the bound (28). Neither an exact equality of finite-volume traces for different gauge groups nor a claim about an SO(3) Wilson theory follows. The probability distribution used on the measured links is the pushforward of the selected SU(2) law. The small errors in (26) concern conditional recovery. They leave the affinity between the two measured strips to be estimated.

## 8. Quantitative version of (22) with binned bare loop data

**PROVED below.** The exact recovery in §7.5 uses small denominators. The following version has a hard lower cutoff and a finite table on **bare, unperturbed** Wilson links. It has the same physical limit (22). The proof uses a local probability kernel for comparison, which disappears from the statement.

There are absolute constants \(0<\eta_0<T_0<\infty,\ \rho>0,\ K<\infty\) and a fixed finite list per vertex and edge of pairs of closed words of bounded length, independent of every period, mesh and scale, with the following property. Put
\[
       q_\beta(U,V)=\tfrac12\beta^2[1-\varphi(UVU^{-1}V^{-1})].
\]
In the two strips of radius \(w=\lceil K\log(2+d_N)\rceil\), for each listed pair record **one common blank symbol** if \(q_\beta\notin[\eta_0,T_0]\). Otherwise record the interval of a partition of \([\eta_0,T_0]\) of mesh at most \(\rho/\sqrt\beta\). One can use equal intervals with the least sufficient count, \(O(\sqrt\beta)\). Write \(\mathcal T\) for the pair of these records. Then
\[
 \boxed{\quad
  C(t)=\lim_{L\to\infty}\operatorname{Lim}^{\pm}_{\rm ref}
       (b/n)^3[-\log{\cal A}(\mathcal L(\mathcal T))].
       \quad}                                                     \tag{30}
\]
The ordered upper and lower limits agree, with the same \(24\log2\) allowance before opening space as in §7. Thus e.g. the normalized contribution lost by this deterministic channel is zero after the two physical limits. The cutoff applies to the **scaled** commutator. The corresponding unscaled trace can approach identity as the mesh vanishes. These finite tables do grow with refinement. The separate result in §6 uses a fixed grid and fixed bins.

### 8.1. Word list and reconstruction accuracy

**PROVED.** At each vertex use as anchors the three positive spatial elementary squares in cyclic planes \(12,23,31\), based there. For an edge use also the three anchors at the other endpoint transported back along the edge. Use the same spatial axes at both ends. There is no need for a temporal loop extending out of a strip. For the list on a vertex or edge let \(A,B,C,D\) range over these based anchors, allowing repetition. Read \(q_\beta\) on anchor pairs and on the following word pairs, for both signs \(\sigma,\tau\) separately,
\[
              (A C^\sigma,\ B D^\tau),\qquad
              (A D^\sigma,\ B C^\tau).
\]
Include both orders within each product independently. The notation here refers to actual closed path concatenations. All the measurements are unaffected by changing any individual link lift. Use the centre-insensitive convention for analysis that a small anchor has its scalar part positive. Put \(a=\sqrt\beta\,\operatorname{Im}A\), and likewise for the other anchors. Define \(q(a,b)=|a\times b|^2\). In particular \(q_\beta(A,B)=q(a,b)\).

For each anchor triple at \(v\) form the matrix of columns
\[
             D_v=(a_1\times a_2,\ a_2\times a_3,\ a_3\times a_1),
             \qquad H_v=D_v^T D_v.
\]
At the far end of an edge use its own frame for \(D_{v'}\), with transport denoted by \(R_e=\operatorname{Ad}(U_e)\) from \(v'\) to \(v\). When the three vectors are independent, \(D_v\) has positive determinant \(\det(a_1,a_2,a_3)^2\), so \(F_v=D_v H_v^{-1/2}\) is a covariant rotation. On Haar null exceptions use arbitrary defaults. In this frame the projective link is
\[
                  F_v^T R_e F_{v'}=
                  H_v^{-1/2}D_v^T R_e D_{v'} H_{v'}^{-1/2}.       \tag{31}
\]

Here is the needed polarization, with the sign sums unnormalized,
\[
 \begin{split}
  S(a,c;b,d)&=\sum_{\sigma,\tau=\pm1}
                   \sigma\tau\,q(a+\sigma c,b+\tau d),\\
  S(a,c;b,d)-S(a,d;b,c)&=24\,(a\times b)\cdot(c\times d).
 \end{split}                                                      \tag{32}
\]
Indeed the first sum is eight times \((a\times b)\cdot(c\times d)-(a\times d)\cdot(b\times c)\). Subtract its exchanged version and use the dot-product expansion of cross products. This identity reads both the same-vertex Gram entries and all the mixed entries in (31).

If the scaled axes are bounded by \(H\), the average of the four ordered-product observations for a given sign pair, before binning, equals \(q(a+\sigma c,b+\tau d)+O_H(\beta^{-1})\). In fact the first scaled vector for the two orders is
\[
       c_0 a+\sigma a_0 c\ \pm\ \sigma(a\times c)/\sqrt\beta ,
\]
where \(c_0=\varphi(C), a_0=\varphi(A)\) differ from one by \(O_H(\beta^{-1})\). There is an independent sign of the same kind for the second product. Terms odd in either error cancel. The remaining extra terms each have at least two error factors. This also follows by applying the parallelogram identity twice. If a product has the other central sign it has identical \(q_\beta\). This proves the approximation.

In the decoding rule set blanks to zero and take bin midpoints elsewhere. Compute Gram estimates by (32), symmetrizing the diagonal blocks. Use (31) if the symmetric estimates are sufficiently positive and take a nearest rotation in matrix norm. Else use a fixed default. All choices can be fixed on finite tables. On any patch with the following properties the decoded rotation is within
\[
              C\big(\rho/\sqrt\beta+\beta^{-1}\big)               \tag{33}
\]
of the true framed rotation. The constant may depend on the patch thresholds, which will be fixed before \(\rho\).
* The axes are bounded by a fixed constant, and both \(H_v,H_{v'}\) have smallest eigenvalue bounded below by a fixed positive constant.
* Every blank for the word list used in (31)–(32) has unbinned value \(O(\beta^{-1})\). No large value is clipped on these patches.

Indeed each matrix error has this bound by the finite linear combinations. The inverse square root is Lipschitz on the indicated positive matrices. For instance integrate \((M+s^2 I)^{-1}\) from zero to infinity with factor \(2/\pi\), using scalar diagonalization and the resolvent difference. The product has bounded factors. Taking a nearest rotation at most doubles the error by the triangle inequality. Matrix norm and quotient chord distance on rotations agree up to fixed factors by the axis-angle formula. Fix this last distance, denoted by \(d\), equal to the smaller chord between the two possible lifts.

### 8.2. Safe patches have uniform probability bounds

**PROVED.** Around each edge take a fixed finite grid box containing the listed paths, within the strip, or its intersection with the strip when needed. Only a finite number of shapes occurs. The following claims hold for all large \(\beta\). Given any sufficiently small \(p>0\), one can choose the thresholds in §8.1, sets of good and intermediate projective patches and \(r_*>0\) so that

1. The probability for \(l\) prescribed distinct patches all failing goodness is at most \(p^l\), uniformly in \(n,b\).
2. Perturbing every projective link of a good patch by at most \(r_*/\sqrt\beta\) gives an intermediate patch. Perturbing an intermediate patch by that much gives a patch satisfying the two properties for (33). Good patches themselves satisfy those properties.

*Proof.* Use tree gauge on each box. Denote its non-tree coordinates in positive-scalar lifts by \(U_i=(\sqrt{1-|x_i|^2/\beta},x_i/\sqrt\beta)\). Gauge at the root only rotates all \(x_i\) together. On bounding \(|x_i|\le H_1\) all based words of the finite list, lifted as products of these coordinates, have scaled imaginary part
\[
                           L_W(x)+O_{H_1}(\beta^{-1/2}),           \tag{34}
\]
where \(L_W\) is the signed linear sum along the word. This follows by the finite product expansion, using the identity coordinates on tree edges. In particular for each pair its leading scaled value is the polynomial \(Q_{UV}=|L_U(x)\times L_V(x)|^2\). If this polynomial is identically zero the actual \(q_\beta\) is \(O_{H_1}(\beta^{-1})\), by squaring the cross product after the vector estimate. We do not need a classification of these identities or a numerical minimum.

Also take the determinant polynomials of the three **linear** anchor vectors at each needed vertex. They are nonzero polynomials. Before tree fixing, each square has an edge not used by either other square of that triple. Their three linear sums can be prescribed arbitrarily using these edges. Subtracting an additive vertex gradient to kill tree values leaves all these sums unchanged. Transport to a root does not affect a first-order loop sum. This proves the assertion for any box tree.

First choose a large fixed bound on the \(x_i\)'s. Its failures can be made arbitrarily rare with an exponential cost in the number of disjoint specified boxes. In fact an internal tree loop is a product of a bounded number of conjugated plaquettes or inverses, by step sorting. The chord obeys the product triangle inequality. If \(|x_i|\) exceeds the bound, at least one actual plaquette of the box has chord exceeding a fixed multiple of the bound divided by \(\sqrt\beta\). Sum over the bounded choices and use (24).

On this bounded domain exclude small neighborhoods of zero for each nonidentically-zero \(Q_{UV}\) and for each indicated determinant. Their Lebesgue volumes tend to zero by the polynomial zero-set property (induct on the number of variables using the univariate root bound and Fubini on the coefficients). To use this fact with the true Wilson measure, the conditional density of one link given all the others is at most \(C\beta^{3/2}\) against Haar. Indeed its quaternion density is an exponential of a linear functional of norm at most \(6\beta\). Integrate on a spherical ball of radius \(\beta^{-1/2}\) at a maximizer, where it is within a constant factor of the maximum. This estimate survives averaging a subset of the conditioning and hence multiplies along any fixed finite list by the chain rule. Condition on the trees and the exterior of the non-tree lists of disjoint boxes. The tree changes of the latter are Haar translations. In the bounded positive-scalar charts the projective Haar element is at most \(C\beta^{-3/2}d^3 x_i\), by the sphere graph parametrization and the two lifts. Thus any such small-volume tests in disjoint boxes cost at most their product volumes times a fixed constant per box. This argument does not assume independent plaquettes. For mixtures of the two failure types keep whichever accounts for at least half, and sum over assignments. For overlapping patches select a disjoint subfamily of size at least a fixed fraction by bounded packing. Choosing both prices sufficiently small proves assertion 1.

Use these bounds and strict positive margins as the good conditions. For the intermediate set enlarge the coordinate bound and decrease the polynomial margins by fixed amounts, and do so once more for the final safe set. A change by \(r_*/\sqrt\beta\) per projective link changes the tree loop by at most a fixed multiple of that distance. On the bounded charts its scaled \(x_i\) therefore changes by at most \(C r_*\), choosing the near-identity lifts. Polynomial uniform continuity proves the two inclusions for small fixed \(r_*\). All tests can use any fixed tree, with root-rotation invariant bounds. By (34) the final set has uniformly invertible \(H_v\)'s and bounded axes. Take \(\eta_0\) below half the remaining positive lower bounds on the nonzero \(Q_{UV}\)'s, and \(T_0\) above all their uniform upper bounds with slack. Only identically zero leading polynomials can then give blanks, with the \(O(\beta^{-1})\) price proved above. This proves assertion 2 and the claimed uniformity. \(\square\)

### 8.3. Comparing whole strips without a union bound over all rounding errors

**PROVED.** We construct a channel **from the binned table** and control the hidden errors of this channel. Moving all the input links to representatives of their bins with a summed TV estimate would not work.

For a fixed small \(r>0\), from the decoded rotations \(M_e\) of (31)–(33), apply independent Haar vertex rotations \(f_v\), giving centres \(f_v M_e f_{v'}^T\). Independently draw each \(Z_e\) uniformly in the projective ball of radius \(r/\sqrt\beta\) there. This is a separate probability kernel on each table, including for the defaults. We analyze its law in a second realization. Use the *actual* matrices \(F_v\) from the raw vertices in place of \(f_v\). Their joint law conditional on both invariant tables is independent Haar on the rotation group, since the tables are invariant and the \(F_v\)'s transform by arbitrary independent left rotations. The true frames exist almost surely by absolute continuity and the three private edges. This realization thus has exactly the same joint \(Z\)-law. Its advantage is that conditional on the true bare fields the likelihood for \(Z_e\) is a local function,
\[
 L_e(U,Z)=v_r^{-1}
       \mathbf1_{\{d(Z_e,F_v M_e F_{v'}^T)\le r/\sqrt\beta\}},
\]
where \(v_r\) is the Haar volume of that ball at the given \(\beta\). It is insensitive to **all** link signs and uses only the fixed patch \(\Lambda_e\) at that edge. The full observed law in this realization is the Wilson law times these normalized likelihoods. No assertion about conditioning in the first realization is required.

Choose \(0<\alpha<r/4\). By choosing \(\rho\) small after the other thresholds, the centre of \(L_e\) is within \(\alpha/\sqrt\beta\) of the true projective link on every final safe patch of §8.2. Call a true edge close when
\[
               d(\pi U_e,Z_e)\le(r-\alpha)/\sqrt\beta .
\]
Take \(r<r_*\). Split \(L_e\) into the following floor and a nonnegative residual,
\[
 v_r^{-1}\mathbf1_{\{Z|_{\Lambda_e}\ {\rm intermediate}\}}
                          \prod_{a\in\Lambda_e}\mathbf1_{\{a\ {\rm close}\}} .
                                                                  \tag{35}
\]
Here the product ranges over the patch links. Indeed if the indicators hold, \(U\) projects into the final safe set by §8.2 and the triangle inequality puts \(Z_e\) in the required ball. In that case the floor is exactly \(L_e\). A zero from an unobserved or inadmissible configuration is harmless. Mark the residual as in §7.3.

For a true good patch an edge fails closeness only if its ball draw is outside the concentric ball of radius \((r-2\alpha)/\sqrt\beta\). The probability is bounded by \(C\alpha/r\), by the radial Haar density near zero. This shell event may be generated by an independent uniform per edge. The residual in (35) requires a bad true patch at \(e\), or a non-close edge in \(\Lambda_e\), since a good true patch with all edges close gives an intermediate observed one. Thus arbitrary prescribed lists of residual marks or non-close edges have exponential bounds with arbitrarily small base on the true law. In detail each such location has a bounded list of possible causes, a bad patch or an independent shell event within fixed range. Each cause can account for only boundedly many locations. Take the more numerous type of cause, use assertion 1 of §8.2 or the independent uniforms, and sum over the at most exponentially many assignments. The same counting works when including prescribed expensive faces of (24), choosing \(H\) there large.

For the exchange at fixed \(Z\) disintegrate bare product Haar into independent projective coordinates and independent signs \(s_e\), using the lift of each projective coordinate nearest a fixed lift of \(Z_e\), breaking ties measurably. For a close edge the lift is within \((r-\alpha)/\sqrt\beta\) of that fixed lift. Split each internal Wilson factor as in §7.3 at fixed \(s_p\), using the infimum on the four close sets times their four indicators. Its residual mark outside the preceding exceptions has probability at most \(C(Hr+r^2)\), by the same chord calculation. It follows that all the exceptional-set bounds needed for the exchange hold. To make explicit the order of choices, fix the required small exponential base from the bounded patch graph. Choose \(H\) for (24) and the patch failure bounds of §8.2 small enough in probability. Next fix \(r<r_*\) sufficiently small for the Wilson residuals, then \(\alpha/r\) sufficiently small for shell events, then \(\rho\) for (33) and take the refining tail. The size of the patch graph is fixed before these choices.

Use the exchange in §7.3 with these changes.

* The graph consists of the discrepant faces, either copy's marked Wilson faces, and either copy's marked measurement factors. Join supports sharing a link, also faces sharing a vertex or a three-cube. It has bounded degree, diameter per step bounded in lattice units. A discrepant face is expensive in one copy or marked in one copy, since otherwise all its lifts are close to the same observed ones. The long-component estimate remains \(C e^{-c w}\).
* The continuous central readings are now the true **projective coordinates**. Pin them and the sign products in the same way. Swap projective coordinates on the union of link supports of the selected component. Swap the marks on its factors. The common sign correction uses only the discrepant faces as before. Every marked measurement factor that can be affected by an exchanged coordinate belongs to the component. Unmarked measurement factors outside it see just the indicators of closeness in (35), which remain true in both copies. They never see signs. The analogous assertion for unmarked Wilson factors uses the same common sign correction as in §7.3. When a tested continuous coordinate touches no component, exchange it alone. The compact primitive, involution and exterior argument are unchanged, reducing the allowed component size by a fixed factor for the larger supports.

This proves the \(C n^3 e^{-c w}\) conditional TV estimate for the reduced central row given \(Z\). No estimates on probabilities given a rare \(Z\) were inserted. Use §7.4 for the entropy-free comparison of the windings. At fixed physical dimensions the channel order is
\[
 {\cal A}(p_S)\ \le\ {\cal A}(\mathcal L(\mathcal T))\
                   \le\ {\cal A}(p_Z)\
                   \le\ 2^{24}e^{-D(b)}+o(1),
\]
where the middle inequality is from the first realization and the last one uses the second. Use (23), (540) and then open space. This proves (30). \(\square\)

**PROVED consequence.** No part of the density \(C(t)\) has to be inferred from the commutator values outside a *single* finite positive range in the scaled variable \(q_\beta\), except for knowing that the reading was blank. The distinction between below and above the range is discarded too. This is a statement at every fixed \(t\) after the ordered limits. The interval here is an interval of local curvature readings. It must not be confused with the interval of physical thermal coefficients in B. All the retained bits of one strip can have a complicated joint law.

## 9. A positive part of the cost which vanishes, and the exact cost left

**PROVED.** Package the finite table of §8 as one letter for each positive internal strip edge. Include, redundantly, all the readings for its two endpoint frames in that letter, so that \(M_e\) is a function of just that letter. Use as alphabet all possible strings of those bin and blank indices, including unreachable ones, with fixed decoding defaults. Duplicating deterministic entries has no effect on (20). For each edge type fix a full-support replacement probability \(\nu\) on its alphabet, identical on corresponding copies. It may depend on \(\beta\) but is independent of the data. Uniform probabilities work in this section. §10 makes a specific choice. Independently replace each letter by a draw from its replacement probability with probability \(1-e^{-z}\), keeping no replacement flags. This is processing of the observation, with **no** perturbation of the Wilson action. Write \(p_z\) for the law of the resulting pair and \(D_z=-\log{\cal A}(p_z)\). There exists \(z_0>0\) independent of refinement, physical lengths and the interval in B such that
\[
 \begin{split}
  \lim_{L\to\infty}\limsup_{N\ {\rm selected}}
                 (b/n)^3 (D_0-D_{z_0})&=0,\\
  \lim_{L\to\infty}\operatorname{Lim}^{\pm}_{\rm ref}
                         (b/n)^3 D_{z_0}&=C(t).                   \tag{36}
 \end{split}
\]
The second line has the same upper and lower limit interpretation as (30). This noise parameter is for a binned **edge record**. It is not heat time for a bare link.

*Proof.* Carry out §8.3 from these corrupted tables. The alternative realization by actual frames still works by independence of the replacement draws. Conditional on the true links, each local \(Z_e\)-likelihood is now \(e^{-z} L_e+(1-e^{-z}) L_e^{\rm repl}\) where the second one averages the same ball kernel with a decoded replacement letter. It remains local and centre insensitive and the factors multiply, since the channel uses independent replacements for the redundant edge records. Use \(e^{-z}\) times the floor (35). A residual mark in a conditional split of this mixture can be sampled by retaining the replacement indicator as a *hidden* mark and always marking a replacement. When there is no replacement the old rule applies. Non-closeness and marks thus have just one additional possible cause per edge, of probability \(1-e^{-z}\) independently. Use the same counting with \(z_0>0\) sufficiently small, allowing slack in the original choices. In the switch proof one can integrate the replacement indicators out, retaining just the split into floor and residual. The weights exchanged on marked factors are the resulting residuals. In particular the decoder requires no knowledge of which entries were replaced. Equations (23), (26)–(28) prove (36), since \(0\le D_0-D_{z_0}\le 24\log 2+o(1)\) at fixed \(t,L\). \(\square\)

**PROVED integral form.** At each \(z>0\) put the two wirings on the four lists \(s=(x,x',y,y')\) as
\[
  f_z(s)=p_z(x,y)p_z(x',y'),\qquad
  g_z(s)=p_z(x',y)p_z(x,y'),\qquad
  W_z=\sqrt{f_zg_z}/{\cal A}(p_z),\qquad
  h_z=\tfrac12\log(f_z/g_z).
\]
All densities here use the product of the replacement probabilities as base. For a location \(i\) in any of the four lists let \(s^{i,V}\) replace its letter by an independent draw from \(\nu_i\). Define the nonnegative quantity
\[
 \mathcal E_N(z)=\sum_i\mathbb E_{s\sim W_z,V}
            [\cosh(h_z(s^{i,V})-h_z(s))-1].
\]
Then, exactly at finite mesh,
\[
             D_0-D_{z_0}=\int_0^{z_0}\mathcal E_N(z)\,dz,\qquad
             D_{z_0}=\int_{z_0}^{\infty}\mathcal E_N(z)\,dz .     \tag{37}
\]
Indeed all entries are positive for \(z>0\), and both wirings evolve under the sum of coordinate refresh generators \(\Pi_i-I\), where \(\Pi_i\) averages the letter under \(\nu_i\). Differentiate the integral of \(\sqrt{f_zg_z}\) against the product base. For a refresh from \(s\) to \(s'\), the two incoming terms have coefficients \(\tfrac12\sqrt{g_z(s')/f_z(s')}\) on \(f_z(s)\) and its reciprocal square-root ratio times \(\tfrac12\) on \(g_z(s)\), by detailed balance of each refresh in this base. Their sum is \(\sqrt{f_z(s)g_z(s)}\cosh(h_z(s')-h_z(s))\). The outgoing term subtracts \(\sqrt{f_z(s)g_z(s)}\). Divide by the affinity. Integrate the resulting log derivative, using continuity at zero and convergence to independent replacement draws at infinity. This proves (37), including at zeros of the original table by an improper integral.

**PROVED boundary of the reduction.** The first *positive* integral of (37) costs nothing in the physical pressure, simultaneously at every fixed \(t\) of the construction. The second, with the normalization and **ordered** limits of (36), costs exactly \(C(t)\). One must keep the tilt \(W_z\). The finite integrals are performed before either physical limit. In particular this proof neither bounds a single-site response by its unweighted mean nor exchanges a sum of sites with a thermodynamic limit. Although the replacement test changes one edge record, the likelihood ratio can depend on both whole strips. This is where a gas of propagating modes could still contribute.

## 10. The other end of the integral

**PROVED.** There is a choice of replacement probabilities independent of all remote data for which the following cutoff also works. Put
\[
 R=\lfloor\beta^{1/200}\rfloor,\qquad
 e^{-2 z_+}=\frac{\beta^{1/3200}}{b^3(1+w)}.
                                                                  \tag{38}
\]
Here \(w\) is the logarithmic strip radius of §8. Use (38) on the fine tail, so \(z_+>z_0\) by the matched slope BLD:45677–45684. Then
\[
       0\le (b/n)^3 D_{z_+}\le C\beta^{-1/3200}.                  \tag{39}
\]
This bound is uniform in the spatial size for dimensions large compared to \(R\), the two strips separated by more than \(10R\) in lattice steps and \(e^{-z_+}a_\beta R^4\le R^{-1}\), with \(a_\beta\) the maximal single-letter alphabet size using the equal bins in §8. All these requirements hold eventually in the stated limit. The proof gains over the factor \(b^3(1+w)e^{-2z_+}\), which itself diverges. It uses no upper bound on the thermal coefficient. I include the local proof because it matters that the binning, and even discontinuities in that binning, may change arbitrarily with refinement.

### 10.1. A local conditional estimate against a common measure

**PROVED.** For a fixed-size box of links carrying a gauge-invariant letter, use a fixed internal tree and let \(V\) be the vector of its \(m_0\) non-tree link values in that gauge. For trace letters we can choose the common root orientation by extending the tree to a larger one as below. Take an \(R\)-box around the letter with deterministic placement specified below, and let \(\mathcal F\) be generated by the links outside the box, its boundary edges and the chosen larger tree. For \(p_{\mathcal F},p\) the conditional and unconditional densities of \(V\), there is a reference probability \(q\,dV\) such that
\[
         \mathbb E\int (p_{\mathcal F}-p)^2/q\,dV
                           \le C R^{-1/8}.                        \tag{40}
\]
Here \(dV\) is product Haar. The tree at long distance is just for proving the bound. The reference and the resulting replacement probabilities require no conditioning. The projection estimate below uses the local curvature method of the lane `library/next-plan-astra63.md:297–349`. We need the law of a finite list, beyond its quadratic moments.

*Proof, two estimates for a choice of gauge.* Use an \(R\)-box of unit intervals in four directions with all its faces. Boundary edges are those lying in its boundary subcomplex. In particular a link running from a boundary vertex into the strict interior is an inside edge. In a tree frame rooted at a corner write \(U_e\) for the transformed links, \(A_e=\sqrt\beta\,\operatorname{Im}U_e\), and \(F_p=\sqrt\beta\,\operatorname{Im}U_{\partial p}\) with fixed oriented faces. The conclusion of (24) for one plaquette gives bounded moments of every fixed order for its scaled chord by integrating the tail. A tree loop has length \(O(R^4)\). Sorting steps uses \(O(R^8)\) unit squares inside the box. Consequently
\[
 \|\sqrt\beta\,|1-U_e|\|_{L^k}\le C_k R^8,\qquad
 \|(dA)_p-F_p\|_2\le C R^{16}/\sqrt\beta ,
                                                                  \tag{41}
\]
where \(d\) is additive curl. The second inequality follows by expanding four unit factors with quadratic remainder in the chords. For any two trees rooted at the corner, the change of frame at a vertex has the same chord bound by sorting their two paths. Conjugating the plaquette and using Hölder thus changes \(F_p\) by \(O(R^8/\sqrt\beta)\) in second norm.

For the coordinate tree in fixed axis order, indicated by a superscript \({\rm ax}\), we also have \(\mathbb E|A_e^{\rm ax}|^2\le C R\). Here is the width-one estimate used for this, following the lane `library/cmtey-crux-astra63-mini.md:498–514`. A width-one strip of length \(l\) shorter than the corresponding circumference \(N_1\) has expected squared chord at most \(Cl/\beta\). Read the long direction as time. Multiplication by the transverse link is an isometry from gauge-invariant slice functions to matrix-valued functions covariant at the two endpoints, with squared matrix norm \(\operatorname{tr}(U^*U)/2\). Call it \(V_1\). The ungauged transfer, with the electric convolution and spatial halves, commutes with site gauges and is positive on both spaces. With spectra \(\lambda_i,\mu_j\) respectively, the mean normalized strip trace is
\[
           \frac{\sum_{ij}\lambda_i^{N_1-l}\mu_j^l
                                    |(V_1)_{ji}|^2}
                {\sum_i\lambda_i^{N_1}} .
\]
Indeed set temporal links to identity along the observed arc by changing successive slice gauges, placing the closing projection in the complementary arc. The remaining two transverse factors are the matrix inner product, giving the displayed spectral expansion. Thus the trace is the \(l\)-th moment of \(\mu_j/\lambda_i\) with probabilities proportional to \(\lambda_i^{N_1}|(V_1)_{ji}|^2\), ignoring zero weights. Jensen and (24) at length one give the result. Moving a final edge across the later coordinate segments uses a bounded number of such strips, with conjugations. This proves the coordinate-tree bound.

Let \(P\) project onto curls of edge arrays zero on the boundary edges, in the counting norm, componentwise. Cut \(A^{\rm ax}\) off to zero at the boundary, using a Lipschitz scalar cutoff equal to one beyond \(\lceil\sqrt R\rceil\) steps and changing by \(O(R^{-1/2})\) around a face. Its curl differs from \(F^{\rm ax}\) by (41) in the interior. In the boundary layer the extra terms have bounded second moments from the face moments and \(R^{-1}\mathbb E|A^{\rm ax}|^2\). There are \(O(R^{7/2})\) such faces. Thus
\[
              \mathbb E\|(1-P)F^{\rm ax}\|^2\le C R^{7/2}.
\]
Move the fixed local box over the central half of the \(R\)-box. By averaging there is a deterministic placement with the sum of the expected squared residuals on its faces at most \(C R^{-1/2}\). Equivalently move the larger box relative to the observation by translation invariance. This placement uses the coordinate tree **before** changing it.

Now take a tree containing a spanning tree of the boundary graph and the prescribed local tree, extending the two disjoint trees to span. The first tree can be rooted at the same corner. On boundary edges the gauge uses only boundary data. In this new gauge the projected residual of \(dA\) has the same local estimate, since (41) and the frame comparison give a difference of at most \(C R^{18}/\sqrt\beta\) in global root mean square before projection. This is smaller than \(R^{-1/4}\) in the stated range.

*Proof, conditional Gaussian approximation.* Given \(\mathcal F\) the remaining non-tree links inside have their Haar bases with just the Wilson factors on faces of the box. Every face incident to a free edge is internal. Use the real Gaussian density proportional to \(\exp(-\|dA\|^2/2)\) on those free coordinates with boundary \(A\) given and tree values zero. Curl is injective on the free variations, since a closed edge form is an additive gradient by step sorting and vanishing on the tree kills it. These variations give exactly the range of \(P\) under curl. Indeed fixing a boundary-zero variation to vanish on the tree costs a gradient constant on the boundary because the tree contains the boundary tree. The Gaussian mean \(\bar A\) therefore has curl \((1-P)dA\). Each local non-tree value of \(\bar A\) is a fixed sum of its local curls by the local tree loops, so its expected square is \(O(R^{-1/2})\).

Here are details ensuring TV accuracy with increasing dimension. Except with probability \(O(R^{-2})\), all boundary chords scaled by \(\sqrt\beta\) are at most \(R^9\) by (41) and eighth moments. Then extending by zero gives \(\|d\bar A\|\le C R^{11}\) by minimization, hence \(\max|\bar A_e|\le C R^{19}\) by step sorting. The Gaussian curl fluctuation is standard on the range of \(P\), by linear change of variables, so its expected squared norm is \(O(R^4)\). By sorting, the Gaussian probability of any \(|A_e|>R^{21}\) is \(O(R^{-2})\). In the true law, by (41) the expected conditional probability of any free scaled chord exceeding \(R^{21}\) is \(O(R^{-2})\). In particular this covers nonpositive scalar parts and failure of the same coordinate cutoff.

On the positive chart with \(\max|A_e|\le R^{21}\), the log densities before normalization, up to constants, differ by at most
\[
                    C(R^{67}/\sqrt\beta+R^{46}/\beta).
\]
Indeed expanding each face product about identity gives chord vector to first order with imaginary part \(dA/\sqrt\beta\), remainder \(O(R^{42}/\beta)\). Use the squared chord for the action, and the graph Haar Jacobian proportional to \((1-|A_e|^2/\beta)^{-1/2}\). Sum over \(O(R^4)\) variables or faces. This is \(O(R^{-2})\) for our \(R\). Normalize on the cutoff first and add the two complementary probabilities. Thus in mean TV the actual local tuple is within \(O(R^{-2})\) of the local Gaussian pushed back to the chart (with an arbitrary default outside). Its covariance is deterministic. The full precision is bounded above by an absolute constant because curl has bounded counting norm. Hence the local covariance is bounded below uniformly. Removing the local mean costs \(O(R^{-1/4})\) in mean TV by its squared bound above, e.g. integrate the absolute first derivative of a translated normal density in its whitened coordinates. Comparison through this same centred distribution and convexity give
\[
                       \mathbb E\int|p_{\mathcal F}-p|\,dV
                                      \le C R^{-1/4}.             \tag{42}
\]

*Proof, strengthening for arbitrary binnings.* Both densities are bounded by \(C\beta^{3m_0/2}\) by the one-link bound of §8.2 applied successively, since the local non-tree edges are free. Take \(q\) proportional to the product of \((1+\sqrt\beta|1-V_e|)^{-8}\). Its normalizing integral is comparable to \(\beta^{-3m_0/2}\) by the Haar angle formula. Each \(V_e\) is a conjugated local loop of fixed size. All moments of its scaled chord are bounded uniformly by (24) and the triangle inequality. Thus
\[
 \frac{(p_{\mathcal F}-p)^2}{q}\le
       C |p_{\mathcal F}-p|\prod_e(1+\sqrt\beta|1-V_e|)^8 .
\]
Integrate and apply Cauchy–Schwarz with the absolute difference as weight, bounding its weighted second moment by the sum of the two densities and then the unconditional moments. This proves (40). A rotation of the whole local tree at its root is immaterial to the letter and to this \(q\). \(\square\)

### 10.2. Chain rule with a growing alphabet

**PROVED.** Write \(T_e\) for the function of the local \(V\) giving one ideal letter. For the corresponding type of letter take
\[
       \nu_e=\tfrac12(T_e)_*(q\,dV)+\tfrac12\,{\rm Unif}(\text{alphabet}).
\]
This is the same on the two copies and does not depend on the larger box or on any sample. There are only finitely many shapes. Write \(\|r\|_e^2=\sum_v r(v)^2/\nu_e(v)\) and \(P_{\mathcal F},P_*\) for the conditional and unconditional laws of the ideal letter. On each preimage apply Cauchy–Schwarz with weight \(q\). Thus
\[
      \mathbb E\|P_{\mathcal F}-P_*\|_e^2\le C R^{-1/8},
      \qquad \mathbb E\|P_{\mathcal F}\|_e^2\le C.
\]
For the second bound use the argument following (42) with \(p_{\mathcal F}^2/q\) and the moment bound directly. Empty cells cause no difficulty. Crucially neither bound has an alphabet factor.

Set \(u=e^{-z_+}\). Take any fixed list \(\mathcal D\) of other **reported** letters in this pair of strips at that noise. Write \(Q_{\mathcal F,\mathcal D}\) and \(Q_{\mathcal D}\) for the laws of the ideal current letter given the indicated data. Given the links, the likelihood relative to \(\nu_i\) of each report is between \(1-u\) and \(1+2u a_\beta\). Conditional on \(\mathcal F\), all but \(O(R^4)\) of the ideal inputs to these reports are determined, by the fixed support radius. Their likelihood factors cancel in Bayes' formula. Even for a specified history the remaining product, after normalization, lies between \(\exp(\pm C u a_\beta R^4)\), where the two signs denote the endpoints. This uses independence of the reporting channels, with no independence requirement on overlapping true inputs. Therefore
\[
 |Q_{\mathcal F,\mathcal D}(v)-P_{\mathcal F}(v)|
           \le C R^{-1} P_{\mathcal F}(v),
 \qquad \mathbb E\|Q_{\mathcal D}-P_*\|_e^2\le C R^{-1/8}.
\]
The latter follows by conditional Jensen and the two preceding bounds. The smallness assumed after (39) follows since \(a_\beta\) is polynomially bounded for our fixed list, \(b/d_N\to t>0\), and \(\beta=O(\log d_N)\) by the cited slope.

Order the first strip's letters arbitrarily. In the chain rule for mutual information of the two reported strips, each term is an expected relative entropy for the next report given the preceding ones and the opposite strip, against its law given the preceding ones alone. In each case the law is \((1-u)\nu_e+u Q_{\mathcal D}\) since the current channel uses fresh randomness. Bound relative entropy by the sum of squared differences divided by the second probability, using \(\log x\le x-1\). The denominator dominates \(\nu_e/2\). Subtract \(P_*\) from both \(Q\)'s. Each term is at most \(C u^2 R^{-1/8}\).

For any such joint law \(p\), \(\mathcal A(p)\) is the sum of fourth powers of singular values of the square-root kernel. Its top singular value is at least \(\exp(-I/2)\) by the marginal test of §1. Hence \(-\log\mathcal A(p)\le 2I\). Summing over \(O(n^3(1+w))\) letters now gives
\[
 (b/n)^3D_{z_+}\le C b^3(1+w)u^2 R^{-1/8}
                  \le C\beta^{-1/3200}.
\]
This proves (39). \(\square\)

## 11. What remains at physical scales

**PROVED, conditional on the stated upstream inputs.** For every fixed \(t\) sufficiently in range on the common extraction, define
\[
 \boxed{\displaystyle
 \mathscr J(t)=\lim_{L\to\infty}\operatorname{Lim}^{\pm}_{\rm ref}
      (b/n)^3\int_{z_0}^{z_+}\mathcal E_N(z)\,dz=C(t).}           \tag{43}
\]
Indeed the integral equals \(D_{z_0}-D_{z_+}\) by (37). Apply (36) and (39). Thus **both discarded parts are nonnegative and have separately vanishing density**. One is an interval of fixed length at the low-noise end. The other starts while the expected sum per thermal volume of the squared retention probabilities still diverges. No exchange of limits in \(t,L,N,z\) is used. Equations (22), (30), (36) and (43) require no common convergence of new fields. They hold for both limit choices on the original extraction. In particular \(t_*\) is free and fixed independently of refinement.

**OPEN.** The first missing estimate on this route is that there is \(\delta>0\), fixed once the construction and \(t_*\) are fixed, such that for **each** \(0<l<M<\infty\) and **every sufficiently large** \(J\) (threshold allowed to depend on \(l,M\)),
\[
  \#\{0\le j<J:\ \mathscr J(2^jt_*)<l
                   \ \text{or}\ \mathscr J(2^jt_*)>M\}\ge\delta J .
                                                                  \tag{44}
\]
This is exactly the remaining cost. Taking a smaller positive deficit if necessary shows the equivalence to B by (43) and the definition of limsup. Failure allows a different subsequence for each accuracy, with an interval fixed for that accuracy. It need not yield a single compact interval with upper frequency one. Nothing in (44) selects the low end of the complement. There is no bound here on how often large pressure occurs.

**PROVED scope of the exclusions.** A nonzero density cannot be lost by forgetting all link lifts, by retaining only the indicated bounded-length commutator tests with a common blank outside their scaled acceptance interval, or even by the unflagged fixed positive replacement probability in (36). This concerns the two-wiring cost after the physical limits. It does not make a reconstruction claim about individual continuum states. In a commuting group the commutator record is deterministic, and independent reporting noise gives zero cost at every noise level. A sector in SU(2) that is invisible in the whole joint law of these tests cannot contribute extra density at fixed \(t\) beyond (43). A sector encoded collectively in that law remains possible. In particular no conclusion here excludes radiative SU(2) pressure approaching a finite positive constant in the dimensionless units of §1. The growing intermediate range in (43) could carry that entire signal. The remaining estimate is equivalent to B. I claim no strict weakening.

## 12. A growing number of exact links can be left out of the replacement experiment

**PROVED.** The high-noise conclusion is stable under giving both readers additional **exact bare links**. In fact, the following is a direct statement about the unprocessed Wilson law. In the first strip choose any deterministic set \(S\) of \(m\) positive links. It can depend on the mesh and dimensions. There is **no separation assumption within \(S\)**. Write \(U_S\) for their actual SU(2) values, and \(Y\) for the entire opposite bare strip. For the \(R\) of (38), \(n,b\gg R^2\), and \(1\le m\le R^{1/6}\), one has
\[
 d_{\rm TV}\big(\mathcal L(U_S,Y),\mathcal L(U_S)\otimes\mathcal L(Y)\big)
       \le C\big(m R^{-2}+m^{3/2}R^{-1/4}\big).                  \tag{45}
\]
The strips here are separated by more than \(10R\). In particular when \(m=o(\beta^{1/1200})\) the right side tends to zero **before** opening space. This concerns a joint test against the whole remote row. A bound on the marginal change of each link would give no such conclusion. In fact a single link has an exactly Haar marginal by gauge symmetry.

### 12.1. Proof of (45)

Use a grid of disjoint \(R\)-boxes, with \(R+1\) vertices per direction and a possible remainder of fewer than \(R+1\) vertices in each direction. Translate independently and uniformly around the periodic axes. Except for a fraction at most \(C m(1/R+R/\min(n,b))\) of translations, every observed edge has both vertices strictly inside one box. This follows by counting boundary, remainder and nearest layers separately and summing over the edges. For \(R\) large this leaves at least half of the shifts. The grid will be fixed deterministically. Only boxes containing readings will be conditioned inside, at most \(m\) boxes. Their interiors miss \(Y\).

For each connected component of the graph of \(S\), choose a root and spanning tree, both depending only on the graph. In a good shift the component lies in one box. In that box choose the larger tree of §10.1 to contain the prescribed component trees as well as a boundary tree. This is possible since they are disjoint. Condition on the exterior, boundaries and larger trees of the occupied boxes. Given these data the remaining variables are independent **between boxes** by the plaquette factorization. The expected TV cost for replacing their joint conditional law by the box Gaussians of §10.1, pushed through the chart, is at most \(C m R^{-2}\). Indeed the proof there up to removal of the Gaussian mean applied on the whole free array. The tree length bound used there is uniform over these choices.

We need not remove the whole Gaussian mean. Write \(H=d\bar A=(1-P)dA\) in one of these larger tree gauges. Its squared expectation summed over the box is \(O(R^{7/2})\) by §10.1. For a **fixed** microscopic lattice face \(p\) in the bounding rectangle of a component, the average over good shifts of \(\mathbb E|H_p|^2\) in its box is \(O(R^{-1/2})\). To see this use \((1-P)F^{\rm ax}\) first. For any given relative position of \(p\) in the box the fraction of all shifts realizing it is at most \(C R^{-4}\), and the expectation at that position is independent of the absolute box placement by translation invariance. Restricting to good shifts costs at most a factor two. The squared global error \(O(R^{36}/\beta)\) to change the array being projected is smaller than this bound, uniformly in the trees and shifts. All rectangles used here are unambiguous on lifts, since their diameters are at most \(m\) steps per axis and the components fit without wrapping in the boxes.

Here is a way to bound the cost of the projected mean without paying a path length for each branch of a spanning tree. For each component, view \(\bar A\) in the **additive** gauge of coordinate paths from its root to each vertex of the bounding rectangle. Thus subtract the gradient of its path integrals on these paths. Restricted to a measured edge \(e\), the result \(a_e\) is a signed sum of at most \(C m\) entries of \(H\), by moving that single step past the later coordinate segments. The faces in this sum are prescribed by the component geometry, independently of the shift. Hence the good-shift average of \(\mathbb E\sum_{e\in S}|a_e|^2\) is at most \(C m^3 R^{-1/2}\) by Cauchy–Schwarz. Fix a good shift realizing this bound.

In each box extend \(a\) by zero on all unmeasured edges, including the boundary. Kill its values on the larger tree by subtracting a gradient, constant in potential along the boundary. Call the resulting free variation \(v\). On \(S\) its values are precisely the desired \(\bar A_e\). Indeed their difference is a gradient on each component and vanishes on that component's tree. Its energy satisfies
\[
                  \sum_{\rm boxes}\|dv\|^2
                     \le C\sum_{e\in S}|a_e|^2
\]
by bounded incidence, since the gradient does not change curl. This argument does not require disjoint bounding rectangles. Only the measured edge sets and their component trees have to be disjoint across components.

Translating the independent centred box Gaussians by these \(v\)'s now gives exactly the desired Gaussian marginals on the measured free edges. In the whitened coordinates the squared length of this translation is \(\sum\|dv\|^2\). Integrating the absolute directional derivative of the Gaussian as in §10.1 and using Jensen bounds its mean TV cost by \(C m^{3/2}R^{-1/4}\). For chart projection here use the positive graph coordinate map on each link with its own default if necessary, so the marginal comparison is unchanged. The measured tree coordinates in that gauge are identity. The centred marginal comparison law is deterministic, independent of the exterior.

Finally to get the raw observed links, average these tree-gauge measurements over independent Haar vertex gauges at the vertices of \(S\). The operation on the true marginal jointly with \(Y\) recovers \(\mathcal L(U_S,Y)\), because each sample is in the same site-gauge orbit and the original law is invariant with \(Y\) fixed. There is no claim that conditioned tree gauges were initially independent Haar. On the deterministic reference side it gives a product with \(Y\). Using the marginal TV estimate once more to replace the reference by the true marginal proves (45). \(\square\)

### 12.2. The same integral even with these links revealed

**PROVED.** On each side augment the noisy letter array of §9 by \(m=o(\beta^{1/1200})\) arbitrary predetermined raw links from its own strip, never subject to refresh. This condition is at each fixed \(t,L\). For example a factor of \((L/t)^3\) in that count does not change the conclusion. Let superscript \(+\) indicate the augmented costs, tilted laws and responses, with the refresh sum still over the letters only. Then
\[
  \lim_{\rm ref}D^+_{z_+}=0,\qquad
  C(t)=\lim_{L\to\infty}\operatorname{Lim}^{\pm}_{\rm ref}
       (b/n)^3\int_{z_0}^{z_+}\mathcal E^+_N(z)\,dz.              \tag{46}
\]
The first conclusion is unscaled at fixed \(t,L\).

To prove it, take the first side's raw readings \(U_S\) and its reported letters \(X\) at \(z_+\), and the **whole** raw other strip \(Y\). Estimate \(I(X;Y\mid U_S)\) by the chain rule of §10.2. For a letter whose chosen \(R\)-box misses \(S\), both \(U_S\) and \(Y\) are known given \(\mathcal F\). They can be included in the appropriate histories with no change in the posterior proof there. At most \(C m R^4\) letters are left. For these the squared weighted norm of any probability vector is at most \(2a_\beta\), so use the direct bound \(C u^2 a_\beta\) per letter. This gives
\[
 I(X;Y\mid U_S)
       \le C(n/b)^3\beta^{-1/3200}+ C m R^4 u^2 a_\beta=o(1)
\]
at fixed physical dimensions. Consequently the joint law of \((U_S,X,Y)\) differs in TV by \(o(1)\) from the law obtained by drawing \(X,Y\) independently given \(U_S\). For example the square-root affinity of two laws is at least the exponential of minus half their relative entropy by Jensen, and TV is bounded by the \(L^2\) distance of their square roots by Cauchy–Schwarz. Apply this to the conditional product law. By (45), in this comparison law one may further draw \(Y\) independently of the whole first side, at an additional TV cost \(o(1)\). Process \(Y\) separately to obtain the other side's reported and revealed data. Thus the two augmented sides are asymptotically independent in TV, which gives the first conclusion of (46) by continuity of affinity.

On the low-noise side \(D_{z_0}\le D^+_{z_0}\le D^+_0\le-\log\mathcal A(p_S)\), where \(p_S\) here means the full strip pair of §7.1. The bounds agree in physical density by (23) and (36). The differentiation argument for (37) applies with the added coordinates fixed and their Haar bases included in the integral. For each mesh the raw Wilson link density is bounded above and below by positive constants, and for \(z\) on a compact interval in \((0,\infty)\) each letter has a uniform positive floor relative to its replacement law. Thus differentiation on that interval is legitimate. Integrate from \(z_0\) to \(z_+\). This gives (46). The readers could equally keep a subset of the records exact by putting all their underlying links into \(S\) within the same count. This last option uses the bounded microscopic length in §8.

**PROVED negative conclusion.** Even an optimally placed predetermined set of this many exact links tested against the entire other strip has zero limiting two-wiring cost. One cannot recover a positive thermal coefficient from such an experiment alone. Nor can augmenting the very noisy array in (39) with such readings save any of the coefficient. This statement is uniform over the deterministic choices with that size bound. It does not cover choices made with knowledge of the field, macroscopic thin loops, or a number of consultations proportional to the microscopic volume.

## 13. An error exponent for the physical measurement

**PROVED.** There is a direct distinction between the loss of individual measurements and the loss of thermal pressure. Give a reader two independent strip pairs, randomly either preserving or crossing the matching of the two sides, with equal prior probabilities. The observer sees the two left lists and the two right lists. With the noisy finite commutator records of §9 at the single fixed \(z_0\), let \(e_N\) be the least probability of guessing the matching incorrectly. Then
\[
     \lim_{L\to\infty}\operatorname{Lim}^{\pm}_{\rm ref}
                  (b/n)^3 \log(1/e_N)=C(t).                       \tag{47}
\]
In contrast, using at most the sparse measurements of (45) on one side and even the entire other strip, the optimal error tends to \(1/2\) at fixed physical dimensions. The same happens with (46) at \(z_+\). The latter two facts follow by TV convergence to independent lists, since the two possible laws then have TV distance tending to zero and the minimal error is half the integral of their smaller density.

Here is the sharp exponential comparison needed for the first assertion. The elementary TV bounds alone would allow a factor two in the rate. Use \(f,g,h,W\) of §9 at \(z_0\), and \(D=D_{z_0}\). The exact optimal error is
\[
                     e_N=\tfrac12 e^{-D}\mathbb E_W e^{-|h|}.
\]
Since \(\mathbb E_W e^{\pm h}=e^D\), put \(r=D+\log 4\) to get \(\Pr_W(|h|\le r)\ge1/2\). Given \(x,x'\) under \(W\), the two right observations are independent with identical laws proportional to \(\sqrt{p(x,y)p(x',y)}\) relative to their common base. In particular \(h\) is the difference of two conditionally independent copies of \(\tfrac12\log(p(x,y)/p(x',y))\).

Take a third such copy as centre of an interval of radius \(r\). Conditional on the left observations and the centre let its probability mass be \(\gamma\). Its mean is at least \(1/2\) by the preceding tail bound. Partition that interval into \(k=\lceil2r\rceil+1\) parts of diameter at most one. The probability the first two copies land in the same one of these parts is at least \(\gamma^2/k\) by Cauchy–Schwarz. Average and use Jensen. Hence
\[
             \frac{e^{-D}}{8\,\mathrm e\, k}
                        \le e_N\le \frac{e^{-D}}2 .
\]
At fixed \(t,L\) the upper limit of \(D\) is finite by (23), and it grows at most as \(O_t(1+L^3)\) after refinement by (3459). The correction \(\log(8\,\mathrm e\,k)\) therefore disappears in (47), proving the assertion by (36).

In particular if \(P(t)\to p\in(0,\infty)\), this guessing rate in units of thermal volume has to tend to \(15p/8\) even with the fixed unflagged corruptions. If B fails without a limit, for every tolerance one can still trap the **rates** in a single finite positive interval on arbitrarily long prefixes apart from that tolerance in frequency. This assertion concerns the rates of (47) after the prescribed limits. All the inputs for the guesses are measured on the original homogeneous Wilson law. Evaluating the optimal decision still requires its joint probabilities. There is no rate computation from cardinalities or individual commutator expectations alone.

## 14. Quantifiers and a scale balance forced by failure

**PROVED.** On one compatible set of limits, the numerical deficit itself is independent of the choice of sufficiently large fixed reference length. Indeed (2) and the argument for (16) give \(\mathfrak d(C)=\mathfrak d(P)\) on each grid. Up to shifting the indices and deleting finitely many, the second grid is \(\lambda t_j\) with \(1\le\lambda<2\). By (2),
\[
       (\lambda/2)^2 P(t_j)\le P(\lambda t_{j-1})
                                  \le\lambda^2 P(t_{j-1}).
\]
Apply the same argument with lag one. This assertion compares only times present on the same construction. It gives no uniformity between unrelated selections.

Here is a further necessary condition that keeps track of the order of the two extrema in B. Write the sequence of physical pairs as \((P_j,C_j)\), using for the second coordinate the rate (47) or (43). One may also include the third coordinate \(F_j\) of (14) on a compatible choice of those tables. Extend by arbitrary values at negative indices. In the countable product of copies of \([0,\infty]\) for all these coordinates and all integer shifts, let \(\mathcal M\) be the set of weak limit points of the laws of the sequence seen from a uniform index in \([0,J)\), as \(J\to\infty\). Then
\[
  \mathfrak d(C)=\inf_{\mu\in\mathcal M}\mu\{C_0\in\{0,\infty\}\}.
                                                                  \tag{48}
\]
Under each such probability, the sequence almost surely belongs to one of three classes. All its coordinates at all shifts are zero, all are infinite, or all are positive finite. In the third class, if it has positive mass, use expectation conditional on that class. Then
\[
 \begin{split}
  \mathbb E\log(P_1/P_0)&=\mathbb E\log(C_1/C_0)=0,\\
  \mathbb E\log(C_0/P_0)&\le\log(15/8).
 \end{split}                                                      \tag{49}
\]
Equality in the last line forces \(P_j\) constant in \(j\) almost surely on this component, allowing different constants on different paths. No integrability of \(\log P_0\) is assumed.

*Proof.* The space is compact metrizable, using for example \(x/(1+x)\) in each coordinate. For sequential compactness of probabilities take nested finite Borel partitions of vanishing mesh, and diagonalize the atom masses. The limits are consistent. Subdivide a unit interval successively according to these masses. A uniform point selects nested atoms whose closures meet in a unique point by compactness, ignoring null endpoints. The selected point is a measurable limit of atom representatives and its law has the required integrals by uniform continuity. All limit laws are shift invariant by telescoping. A closed positive finite interval at the zeroth coordinate has upper frequency bounded by its probability under some limit law, by taking a subsequence for the upper frequency and using continuous majorants decreasing to its indicator. Conversely for any limit law, the probability of any open interval strictly inside the positive half-line is at most the upper frequency for its closure, by continuous minorants. Exhaust \((0,\infty)\) by such intervals. This proves (48) with an **infimum**, without claiming a minimizing law.

The slope \(P_{j+1}\le 4P_j\) persists under limits. The zero event propagates forward and the infinity event backward. By stationarity the respective inclusions are equalities up to null sets. Use countably many shifts, (2) and, if included, (15) to obtain the three classes. On the finite class the exact doubling identity passes to the limit by continuity there. The conditional law is stationary. For each of \(\log P_j,\log C_j\) the positive increments are bounded by (2). Truncate the log values to \([-n,n]\). The expected increment is zero for every \(n\). Its positive and negative parts increase to the corresponding parts of the untruncated increment, since the absolute change is the length of an interval intersected with \([-n,n]\). Thus both limiting parts are integrable and their means agree. This proves the first line of (49). For the second use strict concavity of \(z\mapsto\log(2-e^z/8)\) on \(z\le\log4\), with \(z=\log(P_1/P_0)\), and the doubling identity. Equality requires \(z=0\) almost surely, hence the conclusion by stationarity. \(\square\)

Thus failure of B requires limit laws with finite-class mass arbitrarily close to one and the balance (49) on that class. The proof permits fluctuation there. Ruling out only paths of constant positive pressure would leave the inequality case of (49) untouched. Neither the sparse obstruction nor the early and late integral estimates have supplied a uniform positive lower bound in (48).

## 15. Kernel record and verification boundary

**CHECKED by the author with Lean 4.36.0.** The machine's default version differed, so I selected the installed 4.36.0 toolchain explicitly. In `ym4d-B-2502/` the replay command for each of `Frames.lean`, `Gram.lean`, `Margins.lean`, `Sparse.lean` was

```sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 FILE.lean
```

The memory checks before these jobs showed 71 percent free. The four final runs exited zero. The sources print axioms after every theorem. They check quaternion identities, polarizations and orientation, time and finite-label arithmetic, counting factors, exponents and numerical margins. The algebra tactics produce proof terms. The finite decisions use kernel reduction. No numerical experiment supplies a proof step.

Verbatim output, in order from `FramesFinal.log`, `Gram.log`, `Margins.log`, `Sparse.log` in that directory (`Frames.log` is an earlier, shorter run).

```text
'FrameCheck.alternating' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.anchor' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.commutator' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.readTrace' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.squareProbe' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.dotProbe' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.overlapTimes' depends on axioms: [propext, Classical.choice, Quot.sound]
'FrameCheck.torusLabels' does not depend on any axioms
'FrameCheck.pressureFactors' depends on axioms: [propext, Classical.choice, Quot.sound]
'GramCheck.polarize' depends on axioms: [propext, Classical.choice, Quot.sound]
'GramCheck.oriented' depends on axioms: [propext, Classical.choice, Quot.sound]
'GramCheck.evenAverage' depends on axioms: [propext, Classical.choice, Quot.sound]
'BoundsCheck.faces' does not depend on any axioms
'BoundsCheck.charts' does not depend on any axioms
'BoundsCheck.noise' depends on axioms: [propext, Classical.choice, Quot.sound]
'SparseCheck.powers' depends on axioms: [propext, Classical.choice, Quot.sound]
'SparseCheck.testConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Verification boundary.** PROVED in this note means an author proof conditional on the inputs explicitly cited in the relevant sections. The analytic arguments, probability disintegrations, propagation uses and ordered limits have no independent check here. They were not formalized. I did not replay the public construction or the team's upstream proofs. The second route, §§7–13, does not need the fixed-level reverse estimates used in §§3–6. No realization of a more selective subsequence or auxiliary physical hypothesis is asserted.

RESULT: PROVED here conditional on the cited matched inputs, the fixed-grid deficit identity (16), recovery of the full thermal pressure coefficient from noisy binned SU(2) commutator data (36), (47), the two vanishing contributions and remaining positive integral (43), and the obstruction for sparse exact links (45)–(46). Lean checked 17 algebra and arithmetic lemmas only. I did not prove B. A radiative sector encoded collectively in the remaining integral is still possible. The first unproved step is (44), one positive lower frequency outside every finite positive interval for that integral on the same construction and fixed grid of physical times.
