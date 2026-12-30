*Row 2765, gpt-6.3-astra max, ended 30 December 2026, 08:13 UTC, after four sessions. Extract: the summary and sections 1, 24, 31, 35, 41, 42, 44, 47 and 54 to 56 with the checkpoint; the whole file is 2765-full.md.gz. Written by the author, NOT CHECKED by another model, the Lean drafts were not run.*

# Widening and the neutral spectrum

**Expert prompt** (imagined for Jürg Fröhlich, continuation)

> Start with the full finite-volume transfer spectrum. Seek a comparison that survives a change of cross-section and detects even a single soft neutral state. Centre flux can miss that state, and a hot-box trace can bury it under entropy. Try to break the comparison first with a local, reflection-positive gauge action. If it breaks, prove exactly which measurements cannot distinguish the two spectra. If it survives, prove the first widening at a specified coupling and account for every constant.

## Current summary

**ARGUED, question.** Keep the Jaffe–Witten continuum existence and open-interval spectral target. The quoted one-box test has a geometry issue. The checked version I found uses spatial periods **twice** the time period (§1). Also a statement at each bare coupling may lose its entire gain in physical units. I asked which **individual neutral states**, including multiplicities and momenta, one can follow through a widening. No payment, account or owner action was needed.

**PROVED on paper in §§41–54, with a finite rational check.** Use the standard continuous-time pure SU(2) Hamiltonian on the three-dimensional periodic spatial lattice with all electric harmonics, and ordinary four-dimensional SU(2) Wilson link integrals at small positive time spacing. Write \(D\) for the sum of unit three-sphere Laplacians, taken nonnegative, and \(W\) for the sum of spatial half-traces. Subtract each box's own vacuum. In units of \(D-zW\) take
\[
  0< z=32/g^4=2\beta^2\le8/25,\qquad
  \text{in particular }g^2=10,\quad\beta=2/5 .
\]
Multiply Hamiltonian energy differences by \(g^2/8\) for the conventional normalization at spatial spacing one. For step a the two Wilson exponents have strengths \(1/(2a)\) in time and \(az\) in space. The assertion holds for every sufficiently small fixed \(a>0\), with a common existential ceiling. These are strong **bare** results. At positive step the action is anisotropic.

* **Spectrum and start.** On all sufficiently large rectangular spatial tori the first band has exactly **three neutral states at every momentum**, with energies between 10 and 14. Every other excitation costs more than 14. No measured small reading is assumed. The argument conjugates by operators adding a tensor on empty links, controls the full quotient after vacuum subtraction, and counts all higher states. The per-link estimates use that the squared norm of any invariant input has product Haar marginal on a forest.
* **Width alone.** Double any selection of spatial periods, leaving the others fixed. Let L be the smallest period actually changed and M the lowest positive energy. Then
\[
                   M-C/L^2\le M'\le M+C e^{-cL}.
\]
At every old momentum the three levels move by at most \(C e^{-cL}\). The quadratic cost comes from new momenta. The loss is summable even if the longitudinal period stays fixed. The positive-step comparison is uniform as the time cutoff is removed. The odd winding and static-source energies grow at least linearly in winding length and source separation, respectively (§52).
* **Thermal trace and local field.** For comparable sides of order B and time \(t\asymp B\), doubling d spatial sides multiplies \(p(t)=2\log Z(t)-\log Z(2t)\) by \(2^d(1+O(e^{-cB}))\). Doubling time too gives \(p'(2t)\le C B^{-3/2}p(t)^2\), starting below one at all sufficiently large B. The estimate is on the full trace and also on the neutral trace. In spatial limits of the time-first vacua every band energy is locally visible. For positive a one can use continuous gauge-invariant one-step slab observables (§53.4). The ordered band matches continuous time uniformly in all spatial periods with error (208). At smaller z the minimum is proved to occur at zero momentum, with the sharp leading thermal prefactor (§55).

**Controls and failure.** Section 56 tests the compact Wilson photon, both parts of 2763 Theorem 4.2 and coexistence. At \(\beta=1\) the first coefficient of the present absolute series already costs \(1/3\) per link against a budget of .09. **FAILED for the spatial continuum gap.** No passage from a matched bounded physical coupling to this family of actions is proved. The time cutoff result leaves spatial spacing fixed.

**Earlier work retained.** Sections 2–11 give width obstructions, examples and the compact photon test. Sections 12–23 treat the isotropic SU(3) Wilson start at \(0<\beta\le1\) and the failure of individual worst-square estimates on SU(2). Sections 24–40 treat weak volumes. In their polynomial window the neutral energy scales as \((\beta V)^{-1/3}\), losing a factor two on simultaneous spatial doubling. The short-time decrease is summable and is also present for compact photons. The charged levels can behave quite differently.

**Status.** Written proofs, no independent review. [band.py](work/band.py) gave [band.log](work/band.log) in rational arithmetic. [Band.lean](work/Band.lean) and the earlier arithmetic drafts are **unrun**. No kernel verification is claimed.

## 1. Which box and which sign

**CITED.** The checked premise I found is [new-tools §4, (9)](drafts/new-tools.md#L157), with the check in [2667 §1.1](drafts/push/2667.md#L27). At a common bare coupling the required ratio is
\[
             Z((2s)^4)/Z(s,2s,2s,2s)^2\ \ge 6/7,\qquad s\ge4.
\]
The first entry is time. The cube version in the brief tests time equal to the spatial side. That distinction changes the question. I have not found a proof that the quoted threshold at the colder aspect suffices. **PROVED** that the colder test is easier as a trace inequality on the same spatial box. If \(p_i\) are the normalized weights at the shorter time, the doubled-time weights are \(p_i^2/\sum p_j^2\). Their sum of squares is at least \(\sum p_i^2\) by Jensen applied to \(x^3\) with weights \(p_i\). One cannot use this argument in reverse.

**CITED, scope.** [2761 §27](drafts/push/2761.md#L1187) propagates a pinned electric sign with both transverse periods fixed. [2763 Theorem 3.1](drafts/push/2763.md#L149) uses an affinity on two walls to get the opposite trend in one transverse period, the other fixed. Its proof for SU(2) allows isolated exceptional couplings. Its asymptotic by itself does not prove monotonicity at small widths. [Theorem 4.2](drafts/push/2763.md#L230) motivates tracking neutral levels separately. These are points of comparison. I will give the arguments I need on the lattice without the continuum comparison inputs.

**ARGUED.** A useful first question about the *actual* law is how much independent evidence of the twist is compulsory per unit of transverse area, even if the other transverse period is arbitrarily long. In a cut formula it is the half-cylinder amplitude that is linear in the unknown exterior law. Working with the normalized full-cylinder density instead can hide this.

## 24. A real failure of widening at weak coupling on fundamental Wilson tori

**PROVED on paper.** One cannot ask for a repeatable full-spectrum gain on every shape on this very action, even far from a bulk phase transition assumption. Here is an answer to the issue raised in [2762 §34](drafts/push/2762.md#L2434). No inference from spontaneous breaking in a thermodynamic state to finite-spatial-volume energy will be needed.

Use SU(d), fixed \(d\ge2\), normalized real trace x and ordinary homogeneous fundamental Wilson weight \(e^{\beta x}\). Put \(R=\lfloor\beta^{1/100}\rfloor\), and take
\[
          4\le L\le R^{1/5},\qquad B=nR,\qquad n\ge4\ \text{even}.
\]
There are positive constants depending only on d such that for all sufficiently large \(\beta\), the first energy of **unit centre charge around the short spatial circle** on \((L,B,B)\) satisfies
\[
         0<E_{\rm ch}(L,B,B)
             \ \le\ \frac{C}{R}\exp[-c(R/L)^3 n^2].               \tag{82}
\]
The other two electric charges can be required to vanish. Reversing the sign of the unit charge gives the same result. The upper bound holds also for the full first energy. Both energies are measured above the finite-volume vacuum with propagation time sent to infinity **first**. We allow L to grow with the bare coupling to exhibit a family of obstructions with no fixed microscopic period. The exponents in R and L are conservative choices.

At fixed such \(\beta,L\), each of the two energies along successive width doublings consequently has infinitely many steps with ratio at most \(\exp[-c'(R/L)^3 n^2]\), with n the smaller width in units R, decreasing \(c'\) if necessary. Indeed telescope the logarithms on dyadic n. The sum of the previous squared sizes is less than the final squared size divided by three. A bounded initial logarithm cannot supply the deficit in (82). In particular there is no lower gain of the proposed kind at small \(B E\) in this geometry. One can split each doubling into separate doublings of the two long spatial dimensions. At least one step in each offending pair then has at most the square root of the quoted ratio. This can also be done with the *same* named width by interchange of the equal starting sides. The obstruction does **not** yet apply to the periodic fully neutral level or to a family of comparable four-dimensional lengths.

### 24.1 A finite holonomy integral

Write the probability with weights \(\exp[-\beta(1-x)]\). Use a spatial block of \(R^3\) vertices in the three long directions, with **free** ends and with the entire short circle. For this calculation call the short coordinate s and the others the base. Let W be the oriented short holonomy at one root of the base. The centre is denoted by Z. Fix any small constant \(\delta>0\). We show that the partition integral on this block restricted to
\(\operatorname{dist}(W,Z)\ge\delta\)
is at most
\[
                         G_R(I)\exp[-c_\delta(R/L)^3].            \tag{83}
\]
We use normalized Hilbert–Schmidt distances, with \(\|U-I\|^2=2(1-x(U))\). Below, lengths, Gaussian norms and Haar densities in charts use this fixed normalization. We define \(G_R\) exactly and give a gluing lower bound with the *same* normalization.

Use a maximal tree made of all short edges except the wrapping ones, and a coordinate tree in the base layer \(s=0\) consisting of the root paths in fixed coordinate order from the corner root. Tree gauge makes its links identity. This is an exact Haar parametrization, retaining independent Haar variables for the site changes at every nonroot vertex. Indeed order the tree out from the root, solving successively for these variables by left or right multiplication and inversion, then transform all other edges by fixed endpoint multiplications. At a flat configuration the other base links are identity and all wrapping links equal W. In a neighbourhood write the base links as \(\exp(iA_e(s))\), the wrapping links as \(\exp(iH_v)W\), with tree \(A(0)=0\) and \(H_{\rm root}=0\). All algebra variables are Hermitian traceless. Let q be the number of free matrix variables in this chart **apart from W**. Let \(j_0\) be the Haar density at zero in one exponential chart and write a for the list of the q variables. Define
\[
 G_R(W)=j_0^q\int_{\mathbb R^{q(d^2-1)}}
                    \exp(-\beta\|\mathcal F_W a\|^2/2)\,da .
\]
Here \(\mathcal F_W\) is the first derivative of the plaquettes at the flat point, in algebra coordinates. Explicitly it consists of spatial curls of \(A(s)\), differences \(A_e(s+1)-A_e(s)\) in the open short chain, and
\(\operatorname{Ad}(W)A_e(0)-A_e(L-1)-(H_y-H_x)\)
on a wrap for \(e=(x,y)\), up to signs or unitary transport. We use the orientation giving this sign for the H difference. This follows by multiplying the four factors, or by starting with the short edge then the positive base edge. The eigenvalues of \(\mathcal F_W^*\mathcal F_W\) lie between \(cR^{-8}\) and C uniformly in W.

For the last assertion, a base edge at zero plus the two tree paths to its endpoints bounds a word reducible by at most \(CR^2\) elementary commuting squares. Slide the step of the edge back through the later coordinates of the root path and cancel the common parts. Therefore \(A_e(0)\) is bounded by \(CR^2\) times the largest linearized face. Move up the short chain with its differences. Along a **tree edge** \(A_e(0)=0\), so the wrapping equation bounds the H difference there by \(C L\) times that largest face. Summing on a tree path of length at most \(3R\) proves the same \(CR^2\) bound on H. There are \(O(R^3L)\le O(R^4)\) coordinates, proving the lower eigenvalue bound. Bounded incidence gives the upper bound.

The identical path estimates in the group use products of conjugated plaquettes, inversion and the two-sided triangle inequality. Thus when all plaquettes have distance at most \(R^{-42}\) from I, every variable in the chart is at most \(C R^{-40}\), uniformly in the root holonomy. For H use again tree edges at zero to compare the two neighbouring wraps, without summing a general \(O(R^2)\) bound R times. With \(\beta\) between \(R^{100}\) and \((R+1)^{100}\), the total error in replacing the exponent by the quadratic one is at most \(C \beta R^4 R^{-120}=o(1)\), by Taylor's theorem on each face. Replacing the chart densities by \(j_0\) costs a factor \(\exp(O(R^4 R^{-40}))\). These estimates apply on the entire indicated chart range even without the face restriction. Configurations violating the small-face condition have integral at most \(\exp(-\beta R^{-84}/2)\) by nonnegativity of all other costs. This is negligible compared with \(G_R(I)\ge\exp(-C R^4\log R)\) from the upper eigenvalue bound. It remains to compare the Gaussian integrals.

### 24.2 Computing the determinant ratio, including the gauge directions

Let D be the incidence gradient on the free base graph, acting on site functions constant-fixed at the root, and C its next curl. Write each base edge list uniquely as
\[
                     A(s)=a_\perp(s)+D u(s),
          \qquad a_\perp(s)\perp\operatorname{im}D,\quad
                         u(s)_{\rm root}=0 .
\]
At zero the tree constraints solve for \(u(0)\) as a linear function of \(a_\perp(0)\), by the tree incidence isomorphism. All Jacobians so far are independent of W. For the gradient variables and H use new variables
\[
 u(s+1)-u(s)\quad(0\le s<L-1),\qquad
       \operatorname{Ad}(W)u(0)-u(L-1)-H .
\]
The absolute Jacobian is one, by successive differences and translation of H. Since D commutes with the common colour rotation, the corresponding part of the cost is a sum of squared D norms of just these independent variables. There is no gradient determinant left in the ratio. The transverse part has spatial operator \(C^* C\) on \(\ker D^*\) and the short difference with end rotation \(\operatorname{Ad}(W)\). In particular no root mode has been silently discarded.

For each positive spatial eigenvalue \(\lambda\) there and each eigenangle \(\theta\) of the complexified adjoint, the ratio \(G_R(W)/G_R(I)\) contains the factor
\[
        \left[\frac{\cosh(L\gamma)-1}
                         {\cosh(L\gamma)-\cos\theta}\right]^{1/2},
        \qquad 2\cosh\gamma=2+\lambda .                            \tag{84}
\]
Here the spatial multiplicity is for one real colour and each angle is counted with multiplicity. The real determinant equals the determinant after complexification. The L eigenvalues in the short direction are \(\lambda+2-2\cos((2\pi j+\theta)/L)\) by the geometric sequences with the prescribed end rotation. Factoring each as \(e^\gamma(1-e^{-\gamma+i\omega})(1-e^{-\gamma-i\omega})\) gives (84).

At least \(c(R/L)^3\) spatial eigenvalues on \(\ker D^*\) are at most \(1/L^2\). To see this on a line of R sites, the vertex cosines \(\cos(\pi k(j+1/2)/R)\), \(0\le k<R\), are eigenvectors of the path Laplacian with eigenvalues \(\sigma_k^2=4\sin^2(\pi k/(2R))\), directly by differencing, including the endpoints. Normalize them, and use their gradients divided by \(\sigma_k\) for the edge basis when \(k>0\). Tensor these bases in the three coordinates, using the edge basis in an edge or face direction. For a fixed multi-index the gradient is multiplication by the vector of \(\sigma\)'s in the available directions, and curl has entries \(\sigma_i a_j-\sigma_j a_i\). Its squared norm on the perpendicular complement is \(\sum\sigma_i^2\) times the squared norm. The all-zero index has no edges. Taking \(1\le k_i\le\lfloor R/(6L)\rfloor\) gives the count and bound with two perpendicular directions for each triple.

Off the \(\delta\)-neighbourhood of Z some adjoint angle has \(1-\cos\theta\ge c_\delta>0\), by compactness and the kernel of conjugation. For these low spatial eigenvalues \(L\gamma\le1\), so at least \(c(R/L)^3\) of (84) are bounded strictly below one, uniformly, and the rest are at most one. Integrate W in its probability Haar measure and include the preceding uniform errors. This proves (83).

### 24.3 Gluing without losing the determinant gain

**PROVED.** Take the base a periodic grid of \(n\times n\times m\) blocks of R sites per direction with n and m even, \(m\ge n\), and write \(N=n^2 m\). Partition the vertices into **disjoint** half-open blocks. For the periodic integral there is the lower bound
\[
                    Z\ \ge\ [G_R(I)\exp(-C R^2 L\log R)]^N .      \tag{85}
\]
The normalization here still subtracts one in each Wilson exponent. To prove it, in each block use the independent tree gauges of §24.1. Restrict W to distance \(\beta^{-2}\) from I, and all site changes on its boundary to distance \(\beta^{-1}\) from I. Take the links joining blocks, in the original coordinates, within \(\beta^{-1}\) of I. The Haar cost of these restrictions is at most \(C R^2 L\log R\) in negative log per block, by positive chart density. Restrict each algebra variable in a to norm at most \(R^{-40}\). For internal plaquettes one can replace W by I at total cost \(O(R^4/\beta)\) in the exponent by bounded derivatives. The Taylor and chart errors of §24.1 then apply.

For the plaquettes between blocks, every internal edge used has both endpoints on the boundary of its block. In the original coordinates its deviation from identity is bounded by its chart norm times a constant plus \(C/\beta\), by the restrictions on site changes and W. By telescoping the four factors and squaring, the additional cost per block is bounded by
\[
               C R^2 L/\beta + C\beta\|\Pi_{\partial}a\|^2 ,
\]
where the projection uses \(O(R^2L)\) boundary coordinates. This quadratic penalty on a Gaussian with precision \(\beta\mathcal F_I^*\mathcal F_I\) costs at most \((1+C R^8)^{C R^2 L}\) as a ratio of integrals, by conjugating the added form by the inverse square root of the old form and using rank and the lower eigenvalue bound. Under the penalized Gaussian the expected total squared norm of a is at most \(C R^4 R^8/\beta\). The chance of violating the chart cutoff is at most \(C R^{92}/\beta=o(1)\) by Markov's inequality. This proves (85). A pointwise upper cost on the boundary at the chart cutoff would have been too expensive. The rank of the extra quadratic form is what matters.

For reflections now take **closed** blocks with the same lower corners, including both end planes, hence R edges per base direction. Fix a radius \(\rho>0\) less than a quarter of the separation of distinct central matrices. A block is good of colour z if all short holonomies in it have distance less than \(\rho\) from \(zI\), \(z^d=1\). Adjacent good blocks have the same colour by the shared wall. If every mixed plaquette in a block is within \(R^{-42}\) of identity, the distance of a short holonomy to any specified centre element changes by at most \(3RL R^{-42}\) across the block. Transport the base point along a shortest path and telescope the short ribbons. Thus each bad block satisfies at least one of two reflection-invariant events

* some internal mixed plaquette has distance greater than \(R^{-42}\) from identity,
* **every** short holonomy in the block has distance at least \(\rho/2\) from Z.

When every block has the first event, each marked plaquette belongs to at most eight closed blocks. The integral is at most \(\exp[-N\beta R^{-84}/16]\). When every block has the second event, delete the between-block weights, increasing the integral, and use (83) on the half-open blocks separately. The cost (85) is negligible in comparison since
\[
                    \frac{R^2L\log R}{(R/L)^3}
                       =\frac{L^4\log R}{R}=o(1).
\]
Both full disseminations have probability at most \(\exp(-cN(R/L)^3)\).

Here is the chessboard step, following the duplication argument of [2762 §32.4](drafts/push/2762.md#L2365). For either one event, let M(S) be the probability of its occurrence on a specified set of blocks S. Bisect at two opposite block walls perpendicular to a base direction. Given the links tangent to both walls, the two open halves have independent reflected laws, also when marks use wall links. Thus \(M(S)^2\le M(S_+)M(S_-)\), where the two new patterns duplicate one half by reflection. With \(r=M(\text{all})^{1/N}\), or with a positive regularization inside the root, maximize \(M(S)r^{-|S|}\), breaking ties by the fewest adjacent disagreements of membership. If the maximum were larger than one, bisect through an unlike pair. Both duplications must still maximize by the cardinality sum. The average number of disagreements decreases strictly, as all cut disagreements disappear. This contradiction proves \(M(S)\le r^{|S|}\), taking the regularization down to zero. Finally split a list of bad blocks between the two events in every possible way, use Cauchy–Schwarz on the two lists, and absorb \(2^{|S|}\) into the exponent. We have proved
\[
                 {\Pr}(\text{all of S bad})\le
                          \exp[-c(R/L)^3|S|].                      \tag{86}
\]
This estimate uses reflection in the three long directions only.

### 24.4 Interfaces and the energy of the true vacuum

**PROVED.** Assign a colour to each block by the nearest centre element to the short holonomy at its lower corner. Ties have measure zero, by the continuous Haar density and the nonconstant trace differences, and can be assigned arbitrarily. This colour agrees with the label of every good block. Identify the d colours additively with \(\mathbb Z/d\). The cochain of colour differences on the coarse base graph vanishes except on edges incident to a bad block. Call its nonzero edges marked. Join marked edges into components by adjacency through a unit base square, including opposite edges. The cochain restricted to one component is closed because all marked edges on each square are in the same component.

For a specified connected set of j edges, the probability they are all marked is at most \(2^j\exp[-c(R/L)^3 j/6]\). Choose a bad endpoint on each edge and use (86), since at most six edges use a given endpoint. The number of connected sets of size j through one prescribed edge is at most \(C^j\) by a depth-first traversal of a spanning tree in the bounded degree adjacency graph. All constants below absorb these factors, with R sufficiently large.

Consider two coarse vertices separated by k forward steps along the m direction, \(1\le k<m/2\). If their colours differ, some component has nonzero integral on this straight path. For a component of size \(j\ge n^2\), take a seed edge on the path. For \(j<n^2\) the restricted cochain is exact. Indeed in each direction at least \(n^2\) disjoint parallel loops represent its period. One misses the component, and closure gives the same period on all translates. With all periods zero, integrating along paths defines a potential, by commuting adjacent steps using the unit squares and removing windings. No dual surface regularity is needed for this argument.

For this smaller exact component choose a column in the m direction free of marked edges **of that component along the column**, at transverse distance at most \(2j\) from the original column. Such a column exists since at most j columns are hit. For \(j<n\) use \(j+1\) adjacent columns starting at the original one, and for \(j\ge n\) use all columns. The detour out to that column, along it, and back has the same component integral. Hence a seed must be within \(2j+1\) of one endpoint, giving at most \(C(j+1)^3\) seed choices. Summation proves
\[
 {\Pr}(\text{different colours})\le
         C e^{-c(R/L)^3}+ C k e^{-c(R/L)^3 n^2}.                    \tag{87}
\]

Restore the colour as a complex d-th root of unity, denoting the reading by F. It uses only the actual short loop at one site on one propagation slice. It is invariant under site gauge changes and transforms by unit charge under a centre seam in the short direction, trivially under the others. The strict positive finite-volume transfer kernel has simple top and an invariant top vector. It is positive semidefinite by the positive character expansion of the fundamental Wilson weight (expand the exponential of the sum of the fundamental and its conjugate traces, then decompose the tensor powers). Thus at fixed \(L,B\), sending even m to infinity with k fixed, the real part of the correlation \(\langle\bar F(0) F(kR)\rangle\) is bounded above by \(e^{-kR E_{\rm ch}}\), since F has norm one and zero vacuum mean. This limit follows by closing the complementary transfer power on the simple top vector. The kernel is compact with square integrable density, so the other powers vanish relative to the top in the trace. By (87) the real part is at least \(1-2\Pr(\text{different colours})\), uniformly before the limit. Choose \(k=\lfloor\exp(c(R/L)^3 n^2/2)\rfloor\) with c from (87). For sufficiently large R the lower bound is at least \(1/2\), proving (82). Strict positivity of the energy follows by compactness and simplicity. The count of marks and the vacuum order of limits are both essential here.

## 31. A neutral start and a repeated widening at the weak end

**PROVED.** For either k = 1 or k = 2, choose \(1<\alpha<2^{1-k/3}\). There are absolute constants \(C_0,\beta_0\) for this choice such that for all \(\beta\ge\beta_0\) and \(V,2^kV\le\beta^\epsilon\), one has
\[
   0<p_0(2t;\Sigma')\le p_0(t;\Sigma)^\alpha,\qquad
      p_0(t;\Sigma)<\log(7/6),\qquad t\ge C_0(\beta V)^{1/3}.       \tag{115}
\]
Here \(\Sigma'\) doubles any k distinct sides, and time can be rounded up to an even integer at the start. No measured input is needed. In particular one can start at a fixed shape and repeatedly double both transverse widths and the time, at the **same** bare coupling, for a number of steps tending to infinity with \(\beta\). The loss is on the true projected thermal number, without discarding a multiplicity factor at each step.

To see this, write \(S_0(t)\) for the sum of relative neutral weights other than the top. At \(t_0=\lceil1/s\rceil\), (99) gives \(S_0(t_0)\le C\). For later t,
\[
       e^{-t E^0_1}\le S_0(t)\le C'e^{-t E^0_1}.
\]
Use the first level for the lower bound and \(E^0_1 t_0=O(1)\) with the whole sum for the upper. By the elementary bounds in §26.1 this gives
\(\frac12e^{-t E^0_1}\le p_0(t)\le2C'e^{-t E^0_1}\).
Equation (100) gives \(2 E^0_1(\Sigma')-\alpha E^0_1(\Sigma)\ge c s\). Taking \(C_0\) sufficiently large proves both estimates, and \(2t s'\ge ts\). A strict loss below two in (100) by itself would not have proved (115).

**PROVED, sharp limitation.** Put \(Z_H(b)=\sum_j e^{-b(e_j-e_0)}\), \(P_H(b)=2\log Z_H(b)-\log Z_H(2b)\). If \(st\to b\in(0,\infty)\), then
\[
       p_0(t)\longrightarrow P_H(b)>0,\qquad
       p(t)\longrightarrow \log 8+P_H(b).
\]
All eight sectors enter the latter. At a simultaneous doubling of all four periods the two limits are unchanged. This defeats a coupling-independent repeated strict improvement even on an arbitrarily cold but fixed positive neutral reading at these aspect ratios. Indeed \(P_H\) continuously decreases from infinity to zero by the count, infinitely many levels, and strict decrease of the mean energy in b. Also \(N E_1^0\sim D\beta^{-1/3}\) on cubes. For \(t=N\) or \(N/2\) on cubes, any fixed number of neutral relative weights tend to one, so \(p_0(t)\to\infty\). No extrapolation of the trace convergence down to \(st=0\) is needed. This is consistent with §27, whose one-sided conclusion applies on a different, explicit range.

**Controls for (99)–(115).**

* **PROVED, compact Wilson U(1).** There is a continuous flat shift symmetry on spatial links, so (102) has identically zero shift cost. The fast vacuum has no dependence on the three commuting constant angles and (109) fails for them. More quantitatively a winding \(F\) of modulus one on a line of \(N_i\) links on a fixed even box has a small one-step defect in the vacuum. In temporal gauge use the real vacuum factor v of §27.3. In the two-end integral replace the mixed angles on that line by their common translate u. The resulting integral is a positive definite function of u by the Fourier coefficients with nonnegative weights. Its maximum is at zero, so its second derivative there gives
\(\mathbb E(\sum_e\sin D_e)^2\le N_i/\beta\), where \(D_e\) are mixed angles. This gives \(1-\operatorname{Re}\langle\bar F(0)F(1)\rangle\le N_i/(2\beta)+o(\beta^{-1})\). Indeed (94) with the same proof for circle Haar bounds every \(|e^{iD_e}-1|\) by \(K\sqrt{\log\beta/\beta}\) except on a set of probability \(O(\beta^{-30})\). The sum of the principal angles differs from the sine sum by \(O_{N_i}((\log\beta/\beta)^{3/2})\) there. Apply \(1-\cos y\le y^2/2\) and Cauchy–Schwarz. The same proof gives an \(O_{N_i,m}(\beta^{-1})\) defect for each fixed winding power m. They have distinct electric characters. Thus even on a fixed box arbitrarily many distinct charges fit below \(Ds/2\) at sufficiently weak coupling. The local neutral photon in §7 is a separate issue.
* **PROVED for the comparisons, row 2763 Theorem 4.2.** In A the independent symbol transfer of §9.1 adds its own spectrum and multiplies the relative heat sums on aligned boxes. A bound on the Wilson factor cannot give (113) on that extra space. A product with a fixed block transfer having a positive finite-box gap would disappear from (99) at fixed spatial size in the long-time limit, even if it becomes gapless as the block count grows. In B the one-link sign flip of §27.4 shows that the first discard in (103) would already fail for a cost centered only at identity. More decisively the uniform charged lower bound (13) at fixed small fundamental coefficient precludes the seven extra levels at \(o(s)\) in (99) as the adjoint coefficient grows. Thus strong confined flux and a soft neutral sector can occur with a different low spectrum.
* **PROVED for coexistence.** The same sign and charge objections apply at the coexistence example of §5. For a direct sum of two equal phases with identical neutral transfer, every \(p_0\) is increased by \(\log 2\). The estimate (113) into a **single** slow space with a simple ground state would miss an orthogonal copy. More generally a pressure jump forces the periodic remainder of §9.3. The argument here uses one central family modulo electric cuts and has no assertion of thermodynamic uniqueness from this weak-volume calculation.

**FAILED as a physical start.** The times in (115) are longer than the side of a comparable box by a factor of order \(\beta^{1/3}\), and the full reading stays hot on that time scale. This weak-end widening is exact within its range, but its occurrence alone cannot be used to certify an infinite-volume gap. The fixed-spacing positive result of §§12–21 and this result have no proved overlap through refinement.


## 35. Simultaneous doubling at the entrance aspect

**PROVED on paper in §§35–37.** There is a strict improvement even of the hot reading on the ordinary four-dimensional lattice, at weak bare coupling in a growing range. It is **summable** and gives a warning about using strict improvement as the target. Here take \(a=1/2\) (the recorded test) or \(a=1\) (the cube). Write \(p_a(N)=p(aN;N^3)\) and likewise \(p_{0,a}\). For even N tending to infinity with \(2N\le\beta^{\epsilon'}\), some absolute \(\epsilon'>0\), uniformly as \(\beta\to\infty\),
\[
 \begin{split}
    p_a(N)-p_a(2N)&=\frac{3 C_a}{4N^2}+o(N^{-2}),\\
    p_{0,a}(N)-p_{0,a}(2N)&=\frac{3 C_a}{4N^2}+o(N^{-2}),\\
    C_a&=\frac{6 a\pi^3}{3}\sum_{j\in\mathbb Z^3\setminus\{0\}}
         \frac{|j|^3+\sum_i j_i^4/|j|}{\sinh(2\pi a |j|)}>0 .
 \end{split}                                                       \tag{129}
\]
The common leading growth of the two readings is \(\frac32\log\beta+\log\log\beta\). The formula gives an actual repeatable step, with two numerical positive bounds times \(1/N^2\) for the gain at every sufficiently large N in range. Thus an arbitrarily long sequence of genuine simultaneous improvements is possible without getting appreciably closer to the entrance. The same leading **difference** occurs for three free photons, as specified below.

**CITED for comparison.** The rank-one singularity in the fixed-size integral is in [2667 §2.2, steps 2–3](drafts/push/2667.md#L139). The thermal determinant and the leading shape constant in the cube case occur in [2631 §757, (1570)](drafts/push/2631.md#L129), with blocking assumptions there for the long range. Here a mere relative \(o(1)\) in the integral, even \(O(1/\log\beta)\), would obscure (129). We retain a finite part after the logarithmic divergence **on each grid**, and control its change with the grid. There is no blocking assumption.

### 35.1 A normalized scalar determinant

Use periods \(N,N,N,T=aN\), now allowing \(a=1/2,1,2\), with \(D_4=N^3 T\), denoted d in §§35–37. Write \(\Delta_\theta\) for the scalar four-dimensional difference Laplacian with phases \(\theta_\mu\) around the periods, spectrum \(\sum_\mu|e^{i(2\pi k_\mu+\theta_\mu)/N_\mu}-1|^2\), and \(\det'\Delta\) for the unshifted product omitting zero. Set
\[
     R_{N,a}(\theta)=\sqrt d\,\frac{\det\Delta_\theta}{\det'\Delta},
      \qquad Q_a(\theta)=\sqrt d\sum_\mu \theta_\mu^2/N_\mu^2 .
\]
Here \(Q_a\) is independent of N. Represent shifts in \([-\pi,\pi]^4\), writing \(\theta=(\alpha,\theta_t)\).

**PROVED.** There is a limiting function \(R_{\infty,a}\) positive away from zero such that, with constants independent of N,
\[
 c|\theta|^2\le R_{N,a}(\theta)\le C|\theta|^2,\quad
 R_{N,a}(\theta)=Q_a(\theta)+O(|\theta|^4),\quad
 |R_{N,a}(\theta)-R_{\infty,a}(\theta)|\le C N^{-2}|\theta|^4.       \tag{130}
\]
For the proof set \(f(p)=2\operatorname{arsinh}((\sum_i\sin^2(p_i/2))^{1/2})\), \(w_j(\alpha)=N f((2\pi j+\alpha)/N)\), j in a centered set of representatives of the spatial frequency grid including zero. Time factorization as in (102) gives exactly
\[
 R_{N,a}=\frac{\sqrt d}{T^2}\,
  2\big(\cosh(a w_0(\alpha))-\cos\theta_t\big)\exp(H_N+K_N),
\]
where
\[
 \begin{split}
 H_N&=a\sum_{j\ne0}[w_j(\alpha)-w_j(0)],\\
 K_N&=\sum_{j\ne0}
      \log\frac{|1-e^{-a w_j(\alpha)+i\theta_t}|^2}
                     {(1-e^{-a w_j(0)})^2}.
 \end{split}
\]
The primed time product for zero spatial frequency is \(T^2\), by differentiating the roots polynomial at one. At \(\theta=0\) the formula is interpreted by continuity. Both exponents vanish there and have zero gradient by symmetry.

For \(K_N\) replace \(w_j(\alpha)\) by \(|2\pi j+\alpha|\) and use all nonzero integers to get a limit with \(O(N^{-2})\) error through two derivatives. Indeed \(w_j\ge c|j|\) for \(j\ne0\), by the sine bound on centered representatives including either choice at the Nyquist endpoint. For \(|j|\le N/4\) Taylor expansion gives errors \(O((1+|j|)^3/N^2)\) also through two derivatives, using the distance from zero. The log and its differentiated differences then cost this bound times \(C e^{-c'|j|}\). For larger j all terms and derivatives have exponentially small tails, using bounded derivatives away from the cusp. The limit and its first derivatives also vanish at zero.

For the vacuum sum \(H_N\) the cancellation requires more care. Use the absolutely summable Fourier coefficients of f on the three-torus. For \(m\ne0\) they have the form
\[
                      \widehat f(m)=c_*|m|^{-4}+O(|m|^{-6}).       \tag{131}
\]
Here is a derivation. Subtract \(|p|\) times a smooth radial cutoff equal to one near zero and supported inside the fundamental cell. The remainder near zero has derivatives of each fixed order b bounded by \(C_b |p|^{3-b}\), by expanding the sine and inverse hyperbolic sine on rescaled annuli. On a dyadic annulus of radius u its Fourier coefficient is bounded by \(C u^6\min(1,(u|m|)^{-8})\) by eight integrations by parts in the largest frequency direction, using a smooth partition scaled from one annulus. Sum and include the smooth far part. The radial term contributes a constant times \(|m|^{-1}\int_0^\infty r^2\chi(r)\sin(|m|r)\,dr\) by integration in polar coordinates. Integration by parts at zero gives a constant times \(|m|^{-4}\) with rapidly decreasing remainder. This proves (131).

Summing over the grid **including zero** gives
\[
     \sum_j [w_j(\alpha)-w_j(0)]
       =N^4\sum_{m\ne0}\widehat f(Nm)(e^{i m\cdot\alpha}-1).
\]
The difference from the leading Fourier series in (131) is \(O(N^{-2})\) through two derivatives because \(\sum |m|^{-4}<\infty\) in three dimensions. Now subtract \(w_0(\alpha)=|\alpha|+O(|\alpha|^3/N^2)\). The error here is \(C^2\) of norm \(O(N^{-2})\) by the same annulus estimate. Thus \(H_N\) differs from a fixed function by \(O(N^{-2})\) in \(C^2\). That function is itself \(C^2\) since each \(H_N\) is, even though the two individual limiting cusp terms need not be. Both exponent differences from their limits are consequently \(O(N^{-2}|\theta|^2)\). The hyperbolic factor is comparable to \(|\theta|^2\), has error \(O(N^{-2}|\alpha|^4)\) from its limit, and after multiplication by \(\sqrt d/T^2\) its quadratic term is exactly \(Q_a\). This proves (130).

### 35.2 The finite part

Let q range over \((\mathbb R/2\pi\mathbb Z)^4\), with ordinary Lebesgue measure. Near each of the 16 points \(q_* \in\{0,\pi\}^4\) put \(y_\mu=d^{1/4}(q_\mu-q_{*,\mu})/N_\mu\) using local differences. This has Jacobian one and depends only on the aspect. With \(j_0=1/(2\pi^2)\) set
\[
 \begin{split}
     \kappa&=\frac{|S^3||S^2|}{2}(\pi/2)^3=\pi^6/2,\\
     J_{N,a}&=\lim_{r\downarrow0}
       \left[4\pi^4\!\int_{\text{outside the 16 balls }|y|<r}
                   R_{N,a}(2q)^{-2}\,dq-16\kappa\log(1/r)\right].
 \end{split}                                                       \tag{132}
\]
By (130) the density at a point is \((\pi^4/4)|y|^{-4}+O(|y|^{-2})\) in these coordinates, so the finite part exists with truncation error \(O(r^2)\). The last bound in (130) gives an integrable difference bounded by \(C N^{-2}|y|^{-2}\) near those points. Hence \(J_{N,a}=J_{\infty,a}+O(N^{-2})\) for the identical limiting prescription. This controls the grid dependence of the noncentral part at the order needed below.


## 41. Keep the links and subtract the moving vacuum

**ARGUED, choice.** I will use the spatial lattice with continuous time and the usual untruncated electric energy. This takes away the simultaneous use of the four directions in §16.1. In exchange one can follow a whole spectral subspace during a widening, including its dependence on spatial momentum. A pressure or a local correlation length alone need not give that information. I take the coupling convention of [2762, §1, (1)](drafts/push/2762.md#L42). No result about its spectrum is imported.

Put the spatial spacing equal to one. Let \(W_p=\operatorname{Tr}(U_p)/2\) on SU(2), with a single term for each unoriented elementary spatial square. On the full product of link Haar spaces put
\[
   D=\sum_e D_e,\qquad
   H(z)=D-z\sum_p W_p,\qquad z=32/g^4=2\beta^2,\quad \beta=4/g^2. \tag{152}
\]
Here \(D_e\) is the nonnegative round unit three-sphere Laplacian with eigenvalues \(n(n+2)\). The generators in (1) of 2762 have length \(1/2\) in this metric. Thus multiply all energy differences below by \(g^2/8\) for the usual Hamiltonian. Restrict to site gauge invariants for the physical spectrum. A choice of \(\beta\) here does not give the isotropic Wilson integral at the same \(\beta\).

**Method.** A preliminary choice was an ordinary exponential of plaquette functions. Its logarithmic equation has products of derivatives on overlapping links. The estimates I obtained by taking supremum norms there lost the high electric energies. Instead exponentiate operators which add an arbitrary excited tensor only if all its links are empty. They commute even when two tensors overlap, because in that case both products vanish. The desired comparison will use that a plaquette has only four possible slots at which it can remove a prior excitation. Gauge invariance will enter a second time in identifying the states at the bottom. The argument below includes the analytic details for infinite dimensional link spaces.


### 41.1 Result

**PROVED on paper in §§41–46 with a finite rational comparison.** Write \(\Sigma=(L_1,L_2,L_3)\), \(B=\min L_i\), \(V=\prod L_i\). Use periodic boundary conditions. For
\[
    0\le z\le 8/25,\qquad\text{in particular}\quad
                       g^2=10,\quad \beta=2/5,                       \tag{153}
\]
the following hold for all sufficiently large B, with no restriction on the ratios of the three sides. The numerical estimates on cubes will use only \(B\ge12\).

* Subtract the true vacuum energy on each box. The gap in (152) is at least 10. Exactly three states per spatial momentum have energies below 14 and above zero. All three are neutral. Every other positive energy is above 14. We can bound the full trace, even though each link has infinitely many electric levels.
* There is a **common** function of continuous momentum specifying an unordered triple of real energies. At **every** momentum of the finite box, the three levels agree with the triple to \(O(e^{-cB})\), including at crossings. Thus every such level can be transported with exponentially small error to the doubled torus, whether we double one spatial period or several. This comparison has to account for the new momenta on the larger torus.
* Write \(M(\Sigma)\) for the first physical energy above the vacuum. For some \(M_\infty\) and at fixed coupling,
\[
  M_\infty-C e^{-cB}\le M(\Sigma)\le M_\infty+C_z/B^2 .           \tag{154}
\]
Consequently on doubling a single width or both widths the loss in the lowest energy is at most \(C'_z/B^2\). If the third period is also doubled when needed, the losses are summable. For a long rectangular tube one can use the smallest side even if the longest side grows without bound. There is also a comparison of the whole thermal sum below.

This is a strong bare regime. No cold input, measured coupling flow, perturbative truncation of the link space or identification of an effective lattice action is assumed. A physical-time Hamiltonian replaced by a spatial update generator would not give this band statement. We do **not** reach \(\beta=1\) in (152).

### 41.2 A bounded conjugation at each volume

**PROVED.** Decompose the Haar tensor product orthogonally by exact support X. On X take the mean-zero space at each link and off X the constant vectors. Denote the projection by \(P_X\). Empty support is the span of the unit constant \({\bf1}\). Gauge transformations and the three centre cuts preserve these subspaces. The invariant subspace of a nonempty X vanishes if the graph has a vertex of degree one. Indeed integrating the gauge there averages the incident factor to zero. In particular \(|X|\ge4\), and on four links the only possible supports are squares. On a square the gauge invariants are class functions of its product, by setting a tree to one. Their nonconstant eigenvalues under D are \(4j(j+2)\), \(j\ge1\), one state for each. This follows by the SU(2) characters or the radial three-sphere Laplacian. The first state is \(2W_p\). There are no five-link supports at these periods. A cycle must have length at least four, a fifth edge cannot be a diagonal of the four-cycle, and a five-cycle is impossible. On seven links the kinetic cost is at least 26. If all labels were one, the central gauge changes at vertices would force even degree everywhere and hence a union of even cycles. One label at least two adds at least five to 21. These statements apply with nonconstant functions, by decomposing in the individual round harmonics. In particular there is no truncation.

For \(f_X\) in an exact nonempty support set let \(A_X(f_X)\) act by \(|f_X\rangle\langle {\bf1}_X|\) on X and by identity elsewhere. It has norm \(\|f_X\|_2\). For a vector f with no empty component put \(A(f)=\sum_X A_X(f_X)\). These operators commute. Their product on intersecting supports is zero. Also \([D,A(f)]=A(Df)\) on the operator domain for \(f\in\operatorname{Dom}D\), by separating the link Laplacians. All exponentials are finite polynomials because the number of links is finite. Write \(P_+=1-P_\varnothing\). Solve
\[
      f=zD_+^{-1}\mathcal F(f),\qquad
      \mathcal F(f)=P_+\sum_p e^{-A(f)} W_p e^{A(f)}{\bf1}.       \tag{155}
\]
Here \(W_p\) also denotes multiplication. If this equation holds, \(e^{A(f)}{\bf1}\) is an exact eigenvector. Its eigenvalue \(E_0\) is the empty component of the transformed Hamiltonian on \({\bf1}\). On the quotient by the constant vector that Hamiltonian minus \(E_0\) acts exactly by
\[
                D_+-z\mathcal F'(f),\qquad
 \mathcal F'(f)u=P_+\sum_p e^{-A(f)}[W_p,A(u)]e^{A(f)}{\bf1}.      \tag{156}
\]
Indeed commute \(A(u)\) through the transformed operator on the constant. This subtraction is crucial. The original sum of multiplication operators has norm of order V. The estimate on (156) will charge an input only for the squares it touches.

The exponentials preserve the domain by the commutator identity, as soon as (155) holds in the Hilbert space. All the differentiations here are of bounded polynomial maps at each fixed volume. The Laplacian has compact resolvent by its product eigenbasis and finite multiplicities below each fixed energy. Bounded perturbations, the similarity and the two diagonal blocks for the constant and its quotient have compact resolvent. For the blocks one can also use the displayed bounded perturbation in (156). The spectra add with algebraic multiplicities, by inversion of the triangular operator off both spectra and contour integration. We will see directly that for real z the eigenvalue called \(E_0\) is the lowest physical eigenvalue and is simple.

### 41.3 The local calculation on exact supports

**PROVED.** In the expansion around p in (155), discard all terms of A whose supports miss p **before expanding**. Their exponentials commute with everything in that expression and cancel. The terms to the right of \(W_p\) in a nonzero product form a disjoint family of tensors, each meeting p. Call them the inputs. There is no factorial cost or gain, since the exponential cancels their permutations. After multiplication, split into exact supports on p and denote by J the links there which are constant. J is contained in the union I of the input intersections with p. Indeed a previously empty link of p now carries the fundamental harmonic. All exterior links retain their exact supports. The negative exponential can only add disjoint tensors meeting J, avoiding the occupied links. If
\[
        s(f)=\max_e\sum_{X\ni e}\|f_X\|_2\le s,
\]
their summed cost is at most \((1+s)^{|J|}\). Assign each added tensor a distinct point where it meets J, for instance its first such point in a fixed order, and then drop all other restrictions. In (156) the marked tensor u is either an input or one of the additions, with opposite signs.

For a fixed product of gauge-invariant inputs of norm one let \(v_J\) be its projected output immediately after multiplication. Set \(t=|I|\). Use \(a=1\) if **one** input covers all four links, and \(a=1/2\) otherwise. Then
\[
      \sum_J\|v_J\|^2\le a^2,\qquad
      \sum_{J\ni e}\|v_J\|^2\le a^2/4\quad(e\in I).              \tag{157}
\]
For the first exceptional case use \(|W_p|\le1\) and the operator norm \(1/2\) of averaging \(W_p\) times a function over a single link. The latter follows from \(\int W_p^2\,dU_e=1/4\). In every other case the marginal of the squared norm of any input on its subset of p is product Haar. Any proper subset is a forest and the local site gauges act transitively there, so invariant probability is unique. Different inputs are independent under the product squared norm. This proves equality in the first bound. For the second pick the input containing e, and hold its other variables fixed. Some other link of p lies outside that input. With the other inputs integrated against their squared norms, the real four-vector giving \(W_p\) as a linear functional of the quaternion at e is uniform on the unit sphere. Thus the squared norm of the average over e is \(1/4\) times the sum of squares of the four moments of the distinguished tensor against quaternion coordinates, integrated over its remaining variables. This sum is at most \(1/4\) times its squared norm by orthogonality, since the four coordinate functions have norm \(1/2\). This proves (157), also for complex tensors.

Consequently for any nonnegative prices \(r_J\),
\[
 \sum_J r_J\|v_J\|\le a\left[(1+t/4)
                    \sum_{J\subset I}\frac{r_J^2}{1+|J|}\right]^{1/2}.     \tag{158}
\]
Use Cauchy with weights \(1+|J|\). For \(s=9/100\), \(r_J=(1+s)^{|J|}\), upper bounds on the square root in order \(t=0,1,2,3,4\) are
\[
                  b_t=1,\ 1.42,\ 2,\ 2.85,\ 4.08.                 \tag{159}
\]
The calculations will only use rational comparisons. The same inequalities apply to sums of norms of Taylor coefficients weighted by a fixed radius. Expand each input in its coefficients before multiplication and apply the bounds term by term.

One further counting fact will be used repeatedly. If r positions remain on p, for m disjoint further inputs covering h of the r positions the summed cost against a nonnegative function \(C(h,m)\), summed over h, is at most
\[
    {r\choose m}s^m\max_{m\le h\le r}\frac{C(h,m)}{h-m+1}
                          \qquad(m\ge1).                           \tag{160}
\]
Give each tensor a distinct position in its intersection. This counts a family with intersection sizes \(a_i\) exactly \(\prod a_i\ge 1+\sum(a_i-1)=h-m+1\) times. For each choice of marked positions the sum with the disjointness restrictions dropped costs at most \(s^m\). For zero further inputs just use \(C(0,0)\).


## 42. A start independent of the spatial volume

**PROVED.** Use only invariant tensors. For the derivative in (156), consider a single unit vector on X meeting p on k links. It has no contribution for \(k=0\). In the positive term the mark is an input. Put
\[
  A_k=\begin{cases}
  \displaystyle\tfrac12\sum_{m=0}^{4-k}{4-k\choose m}s^m
        \max_{m\le h\le4-k}\frac{b_{k+h}}{h-m+1}, & k<4,\\
  b_4,&k=4 .
  \end{cases}                                                       \tag{161}
\]
Here and below the zero-input maximum evaluates at \(h=0\) only. By (158)–(160) this is an upper bound for the sum of the output norms. Thus \(A_k/k\le1.02\).

If the mark is an addition, all k of its positions have to be vacant after multiplication. Some input must contain a designated one of those positions. Its cost is at most s. If this input covers p, projecting onto that vacancy gives a norm at most \(1/2\), and there is no further input. Otherwise (157) gives \(1/4\) in norm, and the other inputs cost at most \((1+s)^3<2\) by assigning one of the remaining positions to each. The other possible vacancies use the \(4-k\) unmarked positions. By Cauchy on the sum over these subsets, including the costs of the remaining additions, the bound for this term is
\[
         D_k'=\tfrac{s}{2}\left(1+(1+s)^2\right)^{(4-k)/2}<.15.   \tag{162}
\]
This counts the designated input only once. Supports overlapping the mark outside p cannot occur in this term, since those exterior links stay occupied.

Let \(\|u\|_{(i)}=\sum_{X\ne\varnothing}|X|^i\|u_X\|_2\) for \(i=0,1\). Every link occurs in four spatial faces. Equations (161)–(162) give
\[
   \|\mathcal F'(f)u\|_{(0)}\le4(1.17)\|u\|_{(1)},\qquad
   \|D_+^{-1}v\|_{(1)}\le\tfrac13\|v\|_{(0)}.                      \tag{163}
\]
At \(|z|\le R=321/1000\) the resulting derivative bound for (155) in norm (1) is less than .51. The proof applies also to formal power series with absolutely summed norms at R, using the same s bound on the sum at any link.

### 42.1 The cubic calculation

Use the formal solution of (155) at zero. Its coefficients are uniquely determined in order, are gauge and centre invariant and have full cubic symmetry on a spatial cube. On that cube the sum at each link is the average \(\|f\|_{(1)}/(3V)\), also for truncated series in the absolute norm. We claim the partial sums at R are at most .089 at each link. The first-order tensor on p is \(zW_p/12\), so its cost at R is \(R/24\).

Assume the previous partial sum is at most \(s=.09\). Compute the next by (155), using that polynomial as input. On each square the no-input term costs \(1/2\). For all nonempty families one may overcount by designating any one input. If it meets p in k positions the remaining cost is at most \(A_k\), times that input's norm. The designated **first-order** tensor on p itself has a better bound. The product after multiplication is a class function on this square, supported either on all four links or on none. For a unit input the former part costs at most one and the latter at most \(1/2\). In the latter case there must be at least one addition to survive \(P_+\). Hence its bound in place of \(A_4\) is \(1+((1+s)^4-1)/2<1.21\). Summing intersection counts and using that the number of faces equals the number of links gives the following upper bound per link after inversion:
\[
  \frac{R}{3}\left[\frac12+1.02(4s-R/6)+1.21\,R/24\right]<.089 . \tag{164}
\]
The first step only has the no-input term. This proves the induction and absolute convergence. In particular there is slack even at R.

### 42.2 Arbitrary rectangles

The coefficient of order j of f is a sum over connected lists of j squares, with repetitions allowed, with the output supported on their links. Here connected means via shared links. This follows by induction in (155). Every exponential tensor that survives the cancellation meets the distinguished square, and the inverse of D preserves supports and acts on the occupied variables alone. For a fixed order only finitely many harmonics occur, as the operation is polynomial multiplication, projection and diagonal inversion starting from the fundamental character. There is no change in a coefficient on lifting a connected list of small diameter to the covering grid. To make the last assertion precise, anchor at an output link and use the ball of graph radius \(4j+4\) there. For \(10j+12<B\) this ball and its incident squares have the same identifications as in a sufficiently large cube. The tensors in the coefficient at a specified exact support are summed **before** taking its norm. All lists contributing to that support lie in the ball of any one of its links. Thus even these norms agree with the cubic ones. Orientations may be permuted in the comparison cube.

Let \(R_1=641/2000\), strictly between \(8/25\) and R. Retain the polynomial through \(J=\lfloor(B-13)/10\rfloor\) for large B. Its summed norms at R are bounded by .089 per link. Its residual in (155) starts at \(J+1\). In norm (1) divided by \(3V\) the absolute sum of the residual at R is bounded by a fixed constant by (163) and the no-input term, using integration along the segment from zero. At \(R_1\) it is therefore at most \(C(R_1/R)^{J+1}\). Work on translation invariant series on this rectangle. The largest sum at a link for a difference is at most **three times** its average, because translations act transitively within each orientation. Hence in the closed ball of average radius \(1/4000\) about the polynomial at \(R_1\) the maximum stays below s. The map (155) is a contraction there by (163), with the same constant in the averaged norm. For sufficiently large B the residual is less than \((1-.51)/4000\), so the ball maps into itself. This is a Banach space of absolutely summable sequences in finite sums of Hilbert spaces. The solution has the unique formal coefficients and is analytic for \(|z|<R_1\). This proves the same per-link s bound on every such rectangle. No bound on its other two periods was used.

### 42.3 Counting all high energies

**PROVED.** In this paragraph the coupling is real. One needs a trace estimate and thus a Hilbert space estimate. A sum of output norms for each input need not bound a sum of block operator norms. We give the extra argument.

Write \(R_f=z\mathcal F'(f)\). There exist numbers \(b_{YX}\ge0\) with
\[
 \sum_Y b_{YX}\le .51(3|X|),\qquad
 \sum_Y\frac{\|(R_f)_{YX}u_X\|^2}{b_{YX}}
                      \le .51(3|X|)\|u_X\|^2 .                    \tag{165}
\]
Zero denominators denote zero operators and are omitted. Here is how to keep the same prices. A finite family of outputs \(T_i u\) with \(\sum_i w_i\|T_i u\|^2\le L^2\|u\|^2\) and \(w_i>0\) has both sums in (165) bounded by \(L(\sum_i1/w_i)^{1/2}\), using prices \(L/(w_i\sqrt{\sum_j1/w_j})\). In (158) take the outputs including scalar multipliers \(r_J\) and the weights \((1+|J|)/r_J^2\), omitting zeros. In (162) take the vacancy projection first and use ordinary orthogonality for the remaining subsets with the analogous scalar prices. When an upper price \(r_J\) counts several actual additions, divide its allocated denominator among them proportionally to their tensor norms, increasing the total to the stated upper price if necessary. Tensoring on disjoint links multiplies the norm exactly. More explicitly, outputs with factors \(\alpha_i\) of sum at most \(r_J\) and denominators \(b\,\alpha_i/r_J\) have squared sum divided by those denominators bounded by \(r_J^2\|v_J\|^2/b\). The selection of permissible supports depends only on the support labels. Finally add the prices for all terms reaching the same Y, using Cauchy with those denominators. All these prices are independent of the unit vector in X. Summing the remaining positive bounds as in (161)–(163) proves (165).

Put \(N_X=3|X|\). There is a strictly positive vector d with \(\sum_X b_{YX}d_X\le .52 N_Y d_Y\). Indeed the column sums of \(b(.52N)^{-1}\) are less than one, so apply its Neumann series to the all-ones vector and multiply the result by \((.52N)^{-1}\). On rescaling the Hilbert blocks by \(d_X^{-1/2}\), the real part of the operator in (156) is at least \(.48D_+\) in quadratic form. To see this, the absolute perturbation form is bounded by
\[
  \sum_{Y,X}\sqrt{b_{YX}d_X/d_Y}\,\|v_Y\|\,
                  \frac{\|(R_f)_{YX}v_X\|}{\sqrt{b_{YX}}}
       \le \sqrt{.52\cdot .51}\,\langle v,Nv\rangle .
\]
This rescaling is bounded with bounded inverse at each finite volume. No uniform condition number is asserted.

It follows first that \(E_0\) really is the simple physical bottom. For every k the sum of the first k eigenvalues of the quotient is at least .48 times the corresponding sum for \(D_+\) on physical states. Indeed take an orthonormal basis of the invariant span of these eigenvectors after both similarities. The trace there is bounded below by the form comparison and the minimum sum principle for the diagonal D. The physical operator was self-adjoint before similarity. The quotient is diagonalizable on the images of these eigenvectors since the bottom is separated. The comparison of partial sums bounds the sum of \(e^{-tE}\) over positive levels by the corresponding sum for \(.48D_+\). For example compare \(\sum_i(a-E_i)_+\) by maximizing over k, then integrate against \(t^2e^{-ta}da\) on \(a>0\). Dropping gauge invariance on the right gives
\[
   x_\Sigma(t)=\sum_{E>0}e^{-tE}
       \le \left[1+\sum_{j\ge1}(j+1)^2 e^{-.48t j(j+2)}\right]^{3V}-1 .
                                                                    \tag{166}
\]
The single-link multiplicity is the dimension of degree j spherical harmonics in four real coordinates, obtained by subtracting the dimension at degree \(j-2\) from that at j. Thus the full relative trace is bounded at a time \(u=C(1+\log V)\) with a numerical C, by summing a geometric tail. This proves a start already, without the sharper low-level analysis that follows.


## 44. Widening the band, including at crossings

**PROVED.** Use the momentum grid \(k_i=2\pi m_i/L_i\) in the three-torus. Write \(A=D_+-z\mathcal F'(f)\). For \(j=0,1,2,3\) form the operators
\[
      T_j=\frac1{2\pi i}\oint_{|w-12|=2} w^j(w-A)^{-1}\,dw .        \tag{170}
\]
Use positive contour orientation. They are analytic, of norm in (0) at most \(14^j/(1-.94)\) by (167) and the bound \(1/2\) on the free resolvent. In a momentum sector their traces for \(j>0\) are the power sums of the three levels in that sector. In particular these scalar functions have absolute value at most \(3\cdot14^j\) even for complex z. Here \(T_0\) is the spectral projection, with no choice of eigenvectors at a degeneracy.

### 44.1 Finite propagation in the Taylor degree

At degree m every term of (170) that survives integration involves an intermediate lowest harmonic \(2W_p\) in some square p. To verify this, expand the resolvent in insertions of \(z\mathcal F'(f)\) at zero and insert the free projection onto the 12 eigenspace or its complement on every free resolvent. The term with only complements is analytic through the disk and integrates to zero. Between consecutive free resolvents, an insertion at degree l changes links only on a connected list of l squares. The list touches the incoming support, by the commutator in (156) and the construction in §42.2. Outside its links exact support is unchanged. The outgoing support is nonempty but it might **miss the list**. This last possibility matters when following the expansion backwards.

Here is the support argument needed for a trace. In a diagonal term with a translation closing the chain, begin at the lowest harmonic, follow the transitions forward, translate once at the closing and continue to the same lowest harmonic. Translate the remaining portion of the diagram back so the chain runs on one grid from p to a translate of p. Every insertion now touches the accumulated connected set and every support stays in it. Its diameter is at most \(4m+4\). In particular the displacement of the closing translation has a representative of this size. In the momentum projection the character of that translation is the only k dependence. This proves locality **for traces** without assuming a backward support condition. Cyclic permutation under the trace can be made immediately after inserting the finite-rank projection, since all the other factors are bounded. Terms with no such projection are discarded as operators before tracing. For clarity on taking Taylor coefficients, locally in z a finite-rank analytic projection is spanned by the projected basis of its range at the centre of the neighbourhood. The dual coordinates are analytic by inverting the overlap with a fixed dual basis. This supplies a finite-rank analytic factorization of (170), so each coefficient is trace class and its trace gives the scalar coefficient.

More explicitly, the momentum projection is \(V^{-1}\sum_x e^{-ik\cdot x}\mathcal U_x\), where \(\mathcal U_x\) translates supports by x. The sum over anchors of the initial p cancels \(V^{-1}\), leaving only its orientation. All local coefficients, including the free resolvents on an exact support, lift unchanged when \(20m+24<B\). Thus the order m coefficients are restrictions of common trigonometric polynomials on the momentum torus, with degree at most \(4m+4\) in each coordinate. This reasoning also applies to matrix elements **starting** from a local excited tensor, without cyclic permutation, with its support as initial set. The degree-m coefficient on that vector has support within distance \(4m+4\) of the original links. This latter claim means every occupied link in each output lies there. No restriction on the original harmonic labels is needed.

### 44.2 A common dispersion relation

Bound the common coefficient at degree m in the trace by \(3\cdot14^j R_1^{-m}\) on arbitrarily fine cubic grids using Cauchy's formula. Density gives the same bound for all real momenta. The power series at \(|z|\le8/25\) converge absolutely, also in a fixed small complex strip of the momenta. Indeed each Fourier coefficient is bounded by the real supremum and there are only \(O((m+1)^3)\) of them. A sufficiently small exponential increase in m still leaves ratio below one. Denote the resulting functions by \(S_j(k)\). At each allowed momentum their differences from the finite traces are \(O(e^{-cB})\), by summing the two tails after the common range. These estimates include any degeneracies.

Form the monic cubic with coefficients
\[
        1,\quad -S_1,\quad (S_1^2-S_2)/2,\quad
                 -(S_1^3-3S_1S_2+2S_3)/6 .                        \tag{171}
\]
Its roots for real z and k are real and in \([10,14]\), by approximation on the grids. In fact they are uniformly inside this interval. In (167) one can move the line to the right by a small absolute \(\epsilon\) and shrink the excluded disk radius by \(\epsilon\). For the latter assertion, compare the free inverse at the new w to one at an old parameter within \(2\epsilon\), multiplying the estimate by at most \(1/(1-\epsilon)\) by the free resolvent identity. Such an old parameter is obtained by moving left to the old line if needed, then moving radially outward from 12 if inside the disk. Thus the band and the remaining spectrum have a uniform separation from 14. Write \(E_1(k)\le E_2(k)\le E_3(k)\) for the ordered roots, with ground energy already subtracted.

The ordered roots on the grids differ from the corresponding finite levels by at most \(Ce^{-c'B}\). For a direct bound let the coefficient error be \(\delta\). Outside disks of radius \(r=(C\delta)^{1/3}\) about the three roots the original polynomial has modulus at least \(r^3\). On the union boundary in a fixed bounded region this exceeds the perturbation for large enough C. Each component retains its root count by the argument principle along the linear interpolation, using a slightly enlarged radius to avoid tangencies. Each component has diameter at most \(6r\). Real ordering gives the matching, with a decrease of the exponential rate. This also proves continuity of the limiting ordered roots. In particular at every **old** momentum after a doubling, none of the three levels can move more than exponentially in the smallest side.

### 44.3 New momenta and the lowest level

Take a global minimum of the lowest root at \(k_*\), write \(M_\infty=E_1(k_*)\), and surround the entire cluster equal to this minimum at \(k_*\) by a small isolated contour. If all three coincide take all three. The mean of the enclosed roots is analytic near \(k_*\), by integrating \(w P'(w)/P(w)\) for (171) and dividing by the count. Here the prime differentiates in w. This real mean is bounded below by \(M_\infty\) and equals it at \(k_*\). Its first derivatives vanish there. It exceeds that value by at most \(C_z|k-k_*|^2\) in a neighbourhood. The smallest root is at most the mean. Choose a nearest grid momentum, with coordinate errors at most \(\pi/L_i\), and apply the preceding exponential comparison in both directions. This proves (154). It takes no differentiability of the lowest ordered branch at crossings. The constant is allowed to depend on z because the isolated contour may depend on z.

In particular for any nonempty selection of spatial doublings, once the shortest side is sufficiently large,
\[
 \begin{split}
  M(\Sigma)-C_z'/B^2\ \le\ M(\Sigma')&\le M(\Sigma)+C e^{-c' B},\\
       M(\Sigma')&\ge (1-C_z''/B^2)M(\Sigma).
 \end{split}                                                        \tag{172}
\]
Use the old minimizing momentum for the first upper bound and \(M(\Sigma)\ge10\) for the second line. The lower loss comes entirely from new momenta up to the exponential error. The formula in terms of B alone need not be summable if a shorter period stays fixed forever. Section 47 below will address the distinction between the shortest side and the changed side.


## 47. Charging the width that actually changed

**PROVED.** In (172) one can replace B on the right by the smallest **changed** period L, with uniform constants when the other two periods are held fixed anywhere in the admissible range. This includes an indefinitely long sequence of transverse widenings with a fixed longitudinal period. For a single changed side the bound is
\[
          M(\Sigma)-C L^{-2}\ \le\ M(\Sigma')
                           \le M(\Sigma)+C e^{-c L}.                \tag{182}
\]

First compare the band on the common momenta. In the trace argument of §44.1 lift only the coordinates being enlarged. The other periodic identifications, including every possible winding in those coordinates, are identical on both grids. At any order m with \(20m+24<L\) the closing displacement in a changed coordinate is unambiguous. In unchanged coordinates the translation phase is well-defined modulo the same periods on both grids. The factors of volume cancel as before. The same argument for (155) uses the anchored lift only in the enlarged coordinates. The trace coefficients therefore agree at the common momenta, and the uniform analytic radii give the same exponential comparison with L. Use a minimizing old momentum for the upper bound.

For the lower bound take a minimizing momentum q on the enlarged torus. In every changed coordinate where q is off the old grid the displacements to the two nearest old values are opposite, of size \(\pi/L_i\). Choose one such displacement in each of those coordinates to form h, zero elsewhere. Both \(q+h\) and \(q-h\) are common momenta. On the enlarged torus use a local matrix (178) centred at q. The quadratic form in a fixed unit minimizing vector has second derivative bounded uniformly, so its mean at these two grid points is at most \(M(\Sigma')+C|h|^2\). One of the two lowest eigenvalues there is at most this mean. Transfer that level to the old box with the exponential error. This proves (182), enlarging the constant for bounded L using the numerical band bounds. The proof does not require a consistent choice of eigenvector around a momentum circle.

In particular, starting on any such tube, widening the two transverse periods even with a fixed third period costs a summable loss. One can test a succession of prescribed momentum states by the much sharper exponential estimate. These are distinct assertions. Summability for the first state uses the **new** momenta in (182).

### 47.1 A check on the direction of the dispersion

**PROVED.** At small z the leading dispersion comes from **two** plaquette insertions, with a cancellation of all disconnected terms. On the lowest unperturbed band the second-order operator after vacuum subtraction is
\[
               -\frac{11}{1680}I-\frac1{336}\,\mathcal A,          \tag{183}
\]
where \(\mathcal A\) joins distinct squares sharing a link. Each square has twelve neighbours. Thus the lightest energy at this order occurs at zero momentum, with equal amplitudes on the three orientations. This is a check directly from the untransformed Hamiltonian. The width argument did not use extrapolation of this expansion to (153).

Indeed compress the eigen-equation to the span of \(2W_p\), solving on its orthogonal complement to first order with the free resolvent at 12. The first-order matrix vanishes. At second order the matrix elements are products of two insertions with the intermediate denominator \(12-D\), with the vacuum second-order energy subtracted on the diagonal. Under a central change at any one link the integral must be even. A nonempty set of at most four distinct faces cannot be even at every link since the first face needs four different neighbours. Thus only pairs survive. For \(p\ne q\) the path through the vacuum gives \(1/48\). The other path uses \(2W_p W_q\), of squared norm \(1/4\), by integrating private links. With no shared link this gives \(-1/48\). With one shared link the squared norm on the constant harmonic of that link is \(1/16\), by integrating two quaternion linear functions and then the remaining loop. The other \(3/16\) is on harmonic two. The two kinetic energies are 18 and 26. Hence the sum is \(1/48-1/96-3/224=-1/336\).

On the diagonal every other face contributes the same expression as the off-diagonal pair, since the subtraction of that face's vacuum shift gives \(1/48\). The same face gives \(2W_p^2=(1+\chi_2)/2\), with \(\chi_2\) the three-dimensional character. Thus its contribution is \(1/48-1/80+1/48\), including the vacuum subtraction. Add the twelve neighbour terms to get (183). The maximum eigenvalue of the adjacency is twelve, by the row sums and the constant vector. Equality requires a constant vector by the sum of squared neighbour differences and connectivity. This calculation at each finite size is justified by free spectral separation and the bounded perturbation at that size.


## 54. Removing the time cutoff uniformly in the width

**PROVED.** There are two losses in the preceding positive-step argument which can be removed. The q in (194) needlessly penalizes small time steps. Also a pointwise limit at each spatial size would not justify using the same dispersion when both the number of links and the time resolution diverge. In this section the time a is in the convention of (184), not the spatial cutoff. We keep the spatial spacing fixed throughout.

### 54.1 At the minimum label, charge the departure only once

In the notation of §50 put \(S_0=e^{2a\mathcal N}\), so \(Q=U(a,0)S_0^{-1}\). For a unit basis vector \(e_i\) in support X write \(n_i=|X|\). One has
\[
          \|(Q-S_0^{-1})e_i\|_{(0)}\le 2a n_i .                    \tag{205}
\]
Indeed integrate the derivative of \(U(a,t)S_0^{-1}e_i\) from zero to a. The norm of \(U(a,t)\) from weight \(2(a-t)\) to zero is at most one by the same differential inequality as in §50. The cost of \(z\mathcal F'(f(t))\) on the vector in that weight is at most \(4(1.17)e^{8a}R n_i\), since the initial weight was \(2a\). This proves (205) after decreasing the step ceiling.

For the difference of the two traces in §50, write the first trace as the diagonal entry at i plus the trace compressed on both ends to \(J_{i+1}\). In the latter, telescope against the second trace by splitting at the **last** visit to i before the terminal compression. Explicitly on \(J_i\) write \(T=J_i LQ J_i,\ J=J_{i+1},\ E=J_i-J\). The difference after removing the i diagonal entry is the trace of
\[
          J T^q J-(J T J)^q
             =\sum_{r=1}^{q-1}(J T J)^{q-1-r} J T E T^r J
                   \quad\text{on }J .
\]
The identity follows by inserting \(J+E\) immediately before the last step and recursing on the term with J. Now \(\|J T e_i\|_{(0)}\le2a n_i\ell_i\), since the diagonal part of Q cannot reach J. All other factors cost at most \(\ell_i\) per step. Taking the rank-one trace therefore gives the replacement
\[
              x_\Sigma^a(t)\le \sum_i(1+2t n_i)\ell_i^q .           \tag{206}
\]
The argument works inside any electric sector. There was no need to bound a product of absolute transition matrices. For \(t\ge1\), \(\ell_i^q\le e^{-(v-2)t n_i}\), so the prefactor can be absorbed by halving the exponent with a fixed multiplier. Summation as in (194) with \(t/2\) in place of t now gives \(x_\Sigma^a(u)\le1\) at \(u=O(1+\log V)\) rounded up, uniformly even when \(1/a\) is larger than every power of V. In (199) use the half-time single-link sum with a constant in place of q, giving the stated long-time bound uniformly in a.

### 54.2 Keeping the local constants

In (201) the potential divergent bound arose in the left row. For \(\xi(t)=U(t,0)h\), the derivative estimate of §53.1 gives
\[
 \begin{split}
 |b h|&\le C\int_0^a\sum_X |X| e^{v(a-t)|X|}\|\xi_X(t)\|\,dt\\
    &\le C'\big(\|h\|_{\theta_*}-\|M h\|_{\theta_*}\big).
 \end{split}                                                       \tag{207}
\]
Indeed \(v-4(1.17)e^{4va}R\) is bounded below by a positive constant and the closing P only decreases the endpoint norm after restoring the weight. The bound also holds at complex z. Apply it to \(M^j h\) and telescope. The powers tend to zero at fixed a, for instance by the similarity in §50 which works also for complex z. Thus \(|b(1-M)^{-1}h|\le C'\|h\|_{\theta_*}\) uniformly. This makes (201)–(202) uniform. The bounds on the contour projections and the dual tests in §53 were already uniform. The label cutoff from (200) is only needed when taking a subsequence of seeds for local visibility at a **fixed** a. For the lower Gram bound and the matrix estimates use the original untruncated seeds with bounded support. Thus the constants in (203), (179) for the step law, and the repeated power step can be chosen uniform in a. The upper spectral edge of the band stays below 14 by a fixed amount as used in (196).

### 54.3 Matching the whole band to continuous time

**PROVED.** With the same z in (152) and (184), all ordered band levels at every allowed momentum converge to their continuous-time counterparts **uniformly in the periods in range**, including very elongated boxes. One quantitative bound for the maximum error is
\[
                 C\big[a(1+|\log a|)^9\big]^{1/3}.                \tag{208}
\]
The same bound holds on the continuous momentum torus. This is a comparison for the actual Wilson cosine, with no heat kernel replacing its time weight.

First, for \(b=1/(2a)\) and \(l\ge1\), the normalized Bessel ratio of §48.1 satisfies
\[
    1-\frac{l+1/2}{b}\ \le\ \frac{I_{l+1}(b)}{I_l(b)}
          \ \le\ \sqrt{1+((l+1/2)/b)^2}-(l+1/2)/b.                \tag{209}
\]
For the left bound the law of \(b(1-x)\) is gamma of shape \(l+1/2\) tilted by the decreasing factor \((2-y/b)_+^{l-1/2}\). Its mean cannot increase, by the covariance identity with an independent copy. For the right bound integrate the derivative of \(e^{bx}(1-x^2)^{l+1/2}\) to get \(b\,\mathbb E(1-x^2)=(2l+1)\mathbb E x\), then use nonnegative variance. Thus for \(j\le a^{-1/2}\), summing the negative logs and using Taylor bounds on the two explicit sides gives
\[
              |d_j(a)-j(j+2)|\le C a j^2(j+2).
\]
In particular \(d_j\ge j(j+2)/2\) there for small a, and monotonicity gives \(d_j\ge c/a\) for larger j. Write \(D_a=\sum_e d_{j_e}(a)\) in the harmonic basis. On any free eigenspace with \(D\le 1/a\) the difference of \(D_a\) from D is bounded by \(Ca D^2\) and \(D/2\le D_a\le 2D\). With \(D>1/a\), either one large label or the sum of the low ones gives \(D_a\ge c/a\). Consequently for the diagonal \(J_a=(1-P)/a\)
\[
   J_a\ge c\,\min(D,1/a),\qquad |J_a-D|\le C a D^2 .             \tag{210}
\]
The second assertion uses \(1-e^{-x}=x+O(x^2)\) on the low interval and \(0\le J_a\le1/a\) otherwise. The same bounds include D zero.

Now fix a box with \(a V\) small. Compare H with \(H_a=(1-B_s P B_s)/a\), both on the same physical space and within the same momentum. The operator \(H_a-J_a\) has norm at most \(CV\), by \(\|W\|\le3V\). More precisely, expanding only the bounded half weights gives
\[
     H_a=J_a-z W+\frac{az}{2}(W J_a+J_a W)+O_{\rm op}(a V^2).    \tag{211}
\]
On each span of the first at most four eigenvectors of H at a given momentum which lie at or below its band top, \(\|Dh\|\le C V\|h\|\) by the spectral bound and bounded potential. The physical ground lies between \(-3zV\) and zero by the constant trial. By (210), \(J_a\le C D\). Equations (210)–(211) therefore compare the quadratic forms on these spans with error \(C a V^2\). The minimum principle gives this upper error for the corresponding ordered \(H_a\) eigenvalues, which lie below its accumulation point \(1/a\) when \(a V\) is small.

For the reverse comparison the same spans of the **ordered** \(H_a\) eigenvectors obey \(\|J_a h\|\le C V\|h\|\) by the upper bounds and \(H_a\ge-C V\). Project to \(D\le 1/a\). The omitted norm is at most \(C a V\), so dimension is preserved. On the projected vectors the D norms are bounded by \(C V\) by (210), the \(J_a\) form can only decrease, and the change in the bounded potential form costs \(O(a V^2)\). The anticommutator in (211) costs the same on the original span. Normalizing the projected vectors changes the Rayleigh bounds by at most this order. Apply the minimum principle back to H. This proves the two-sided estimate. The counts of levels in each momentum agree by the two contour proofs, with one extra ground vector at momentum zero. Converting \(H_a\) eigenvalues x to \(-\log(1-a x)/a\) costs \(O(a V^2)\), since \(|x|\le CV\). Subtract the respective ground values. Thus the ordered level error on this box is \(O(a V^2)\).

Finally one must avoid using this estimate on a huge volume. Put \(m=\lceil C_0(1+|\log a|)\rceil\), with \(C_0\) large enough that both trace tails after order m are bounded by a. Use a comparison box with the original periods if at most \(40m+60\), and replace every larger period by \(40m+60\). Keep the original momenta in unchanged directions. The common low-order trace polynomials in the changed coordinates have degrees at most \(4m+4\) by the one-direction lift in §47. On the comparison grid the two truncated polynomials, for each power sum, differ by \(O(a m^6)\) by the just-proved bound since \(V=O(m^3)\). Discrete Fourier inversion has no aliasing at these degrees, so each difference coefficient is at most this large. Summing at most \(C m^3\) coefficients and restoring the tails gives \(O(a m^9)\) at **every** original momentum. Apply the cubic root comparison of §44.2 to get (208). Taking dense grids gives the assertion for limiting momenta. This argument distinguishes removal of the time cutoff, which is uniform here, from removal of the spatial cutoff, which is open.


## 55. A sharper width law when the band minimum can be located

**PROVED for a smaller range.** For \(0<z<z_0\) with some \(z_0>0\), the minimum of the limiting lowest band is simple and at zero momentum, both for (152) and for (184) with a sufficiently small step ceiling. At fixed such coupling the two directions in (182) and (203) have **exponentially** small errors in the shortest side for comparable doublings. In (152),
\[
       M_\infty=12-\frac{71}{1680}z^2+O(z^3).
\]
This last refinement is not used at the explicit endpoint \(8/25\).

Here are details that ensure the expansion really determines a minimum. Let \(b_a=4d_1(a)\), \(b_0=12\). Subtract \(b_a\) from each of the three levels and divide by \(z^2\). The elementary symmetric functions of these three rescaled numbers are analytic at z zero. To see this at finite volume use the contour projection at the free band and identify its range with the free one by projecting the free basis and using the inverse overlap matrix. At fixed volume these operations are analytic near zero by the Neumann series. The linear term of the resulting energy matrix is zero. In (152) it is the compression of \(-W\) minus the vacuum derivative, both zero by the link parity test. In (185) use the symmetric transfer. The linear term before taking the logarithm is the compression of \(a(WP+PW)/2\), again zero. The moving basis terms cancel on a scalar matrix. Thus for the j-th symmetric function the Taylor numerator has a zero of order at least \(2j\). The same is true for the common momentum coefficients by §44.1 on dense grids. Dividing the analytic series by those powers gives uniformly bounded coefficient functions with all fixed momentum derivatives on a smaller common disk, by the exponential degree tail. There is no division by the unperturbed level splitting.

At \(a=0,z=0\) this rescaled cubic is the characteristic polynomial of (183) in momentum space. At positive a its coefficients at \(z=0\) converge in two momentum derivatives to those same coefficients as \(a\downarrow0\). Indeed only orders at most six are needed. Compute them on one fixed sufficiently large cube using the common trigonometric polynomials and exact Fourier inversion. On that cube (211) and the minimum principle give pointwise convergence of the power sums on a real z interval. Their uniform analytic disk bound gives convergence of each fixed coefficient, for example by taking a normal subsequence of Taylor expansions and using uniqueness on the interval. This establishes the claimed derivative convergence without perturbing any degenerate eigenvectors at positive z.

In the three-orientation momentum matrix for \(\mathcal A\), the top at zero is simple. In more detail, two other squares of each perpendicular orientation touch the two relevant edges on either side, giving four neighbours of each such orientation and four coplanar neighbours. The top vector at zero is the constant vector on orientations by the row sums and connectivity. To bound the top away from zero momentum, use the form of \(12I-\mathcal A(k)\). It is the sum of squared differences of amplitudes on neighbouring squares, with the phase factors for translations. A square has a fixed finite path of neighbouring squares to each of its unit translates. For an in-plane translation use the adjacent coplanar square. For a normal translation go by a perpendicular square between corresponding edges. Telescoping along these paths and squaring gives
\[
      \langle w,(12I-\mathcal A(k)) w\rangle
              \ge c\sum_i |1-e^{ik_i}|^2\,\|w\|^2 .
\]
Only finitely many paths are used in the translation cell. Hence the lowest eigenvalue of (183) is simple near zero, with positive definite Hessian at zero, and away from any neighbourhood of zero it is strictly larger. Its value there is \(-11/1680-12/336=-71/1680\). The rescaled cubic converges in two coefficient derivatives to its characteristic polynomial as \((a,z)\to(0,0)\). Root continuity preserves the outside separation. The implicit function theorem and the simple-root separation give positive Hessian throughout a small ball on the lowest branch. Inversion symmetry forces its first derivative at zero to vanish. This proves the claim. Since zero occurs on every grid, §44.2 then gives exponential accuracy in B without rounding a minimizing momentum.

In this range the leading thermal factor can also be computed. With \(H_*\) the positive Hessian of the unscaled lowest dispersion at zero and M its minimum,
\[
         p_\Sigma(t)\sim
            \frac{2V}{(2\pi t)^{3/2}\sqrt{\det H_*}}\,e^{-tM}
\]
at the aspects of (179), using the corresponding a-dependent quantities for (184). Restrict to the simple ball, where the energy is at least \(M+c_z|k|^2\), and rescale k by \(t^{-1/2}\). Dominated convergence gives the Gaussian integral. Everything outside the branch there has a fixed positive additional energy. This verifies that the number of significant momenta at these times can itself diverge. An estimate retaining only the energy of the first level would miss that factor.

## 56. Controls and first failures

### 56.1 Weak compact U(1)

**PROVED using §7.** On the weak compact **cosine Wilson** law in that section a local spatial sine creates positive neutral levels below \(C_\beta/N\) on all sufficiently large spatial cubes, by (32)–(34). Thus neither a positive width-independent lower band edge nor (181) or (197) with a fixed start can hold. In fact at \(t\asymp N\), \(p_0(t)\ge\log(1+e^{-t C_\beta/N})\), since the top-normalized trace is at most its inverse purity. The same lower bound holds for the full reading. Equation (29) also prevents an area exponent as in (199) at fixed aspect. A nonzero fixed lower start for the gap followed by either of the **multiplicative** summable loss bounds would contradict the same excitation. An additive \(C/L\) error alone would be too weak for this conclusion.

The fixed-spacing countercheck works also for any fixed anisotropy with both plaquette coefficients sufficiently large. In (27) tensor the positive kernels with the individual face strengths, each above the same threshold. Use the same u. In the upper Hessian bound use the maximum strength times the orthogonal projection, since the nullspace of exact shifts is unchanged. In the distinguished spatial 12 entry of (32) the covariance coefficient and hence the measure multiplier in (33) use the square of that spatial strength. The proof with the maximum strength in the upper bounds is otherwise identical. Thus at each fixed time resolution it is the weak end which fails. It would be erroneous to take the condition on the minimum face strength through \(a\downarrow0\) in (184).

**PROVED, location of the distinction.** On a link circle a fundamental plaquette cosine already has vacuum norm \(1/\sqrt2\) instead of \(1/2\), and there are two opposite oriented first harmonics on the square. The free electric cost in the unit circle metric is one per occupied link instead of three. The count and derivative estimate do not give (163)–(164) with the SU(2) constants. Even for SU(2), the bare vacuum first-order coefficient alone is \(z/6\) per link at continuous time. At \(g^2=4\), hence \(z=2\), it is \(1/3\), already above .09. This is a rigorous failure of **this absolute Taylor ball**, regardless of the accuracy used on the higher orders. It says nothing negative about the true gap there.

### 56.2 The two laws of 2763

**PROVED with the critical input identified below.** For [2763, Theorem 4.2(A)](drafts/push/2763.md#L232) the conditional medians make the independent fair inner signs when their exteriors are fixed. The products in different large cells are again independent fair signs before the reweighting. Integration gives the extra spin partition factor on aligned periodic boxes and leaves it unchanged under a sheet in the corridors. Its trace pressure adds to the gauge reading. In particular the coarse spin vector is neutral. A uniform positive excitation gap and unique top at all sufficiently large volumes on those block walls would bound its connected time correlation by \(C e^{-cn}\) in every limit of the time-first spatial vacua. This contradicts the algebraic critical lower bound and uniqueness **CITED as in [2763, proof of A.2](drafts/push/2763.md#L250)**. The argument uses those two Ising inputs only for this control. Equivalently use the photon variant with the neutral compact Villain reading of §7.2, for which the same low-momentum proof uses the differentiated Villain log weight as in the next paragraph. The single-square multiplication law and the normalization of the entire quotient in (156) or (188) could not discard this factor.

For the last assertion at fixed sufficiently small u, take \(B_x=-(\log V_u)'((d\theta)_{12}(x))\), a bounded odd periodic function. The first term of the face Hessian is \(\langle-(\log V_u)''\rangle\), bounded above by a finite \(C_u\). The second is minus the covariance of these B's. The Hessian is nonnegative by the nonnegative Fourier weights and annihilates exact shifts. Thus (32) holds with \(C_u\) in place of the upper strength by (28). Use multiplier one in place of \(\beta^2\) in (33), with all character eigenvalues positive. The two-frequency proof of (34) now works with \(C_u\) in the upper estimates. This statement is for sufficiently small u, without claiming that a particular numerical Villain parameter lies below the threshold of §7.

**PROVED, [2763(B)](drafts/push/2763.md#L241).** For \(w(x)=e^{x/2000+A x^2}\), \(A\to\infty\), the normalized convolution multiplier on the degree-two link harmonics is the mean of \((4x^2-1)/3\) in the tilted Haar law. It tends to one by concentration at the two caps. In particular the uniform positive cost per occupied link in (186) fails at any fixed time unit. In the spatial multiplication the second character is present in the exponent and the single fundamental creation in (164) is no longer the source. More decisively (39) gives \(p,p_0\to\infty\) whenever the four-volume is \(o(\log A)\). This contradicts both the uniform thermal start and (179) for a family with common constants, even when all four periods grow together. Yet the pinned bound (13) applies independently of A. This control is a family statement. It does not require a massless state at a single finite A.

### 56.3 Coexistence in a homogeneous action

**PROVED.** One can test the full version of (179) against a pressure derivative jump without using the numerical threshold in §5.3. For an isotropic action with positive transfers in all axes suppose the full p tended to zero exponentially on all comparable rectangles in the time direction. By symmetry the assertion would hold in each axis. Double the four sides successively. If \(\Psi_N=\log Z(N^4)\), then \(16\Psi_N-\Psi_{2N}\) is the sum of four such readings with coefficients \(8,4,2,1\) in that order, by telescoping. It tends to zero. The exact bulk telescope in §5.3 would imply \(\Psi_N-N^4g\to0\), contradicting the positive lower bound there, or (40). This applies to the single fixed action of §5 with a pressure jump, even though it has the strong pinned estimate (13). The use of axis symmetry identifies which readings are being tested. The proof of the new anisotropic result itself never exchanges time and space.

An exact doubling of the vacuum by a direct sum instead adds \(\log2\) to p, spoils the simple-top exclusion and leaves every positive excitation energy above either vacuum unchanged. This exposes why the ground normalization and the quotient by exactly **one** constant in (156) matter. Neither the pressure-jump argument nor this last example asserts gaplessness of each individual pure phase.

### 56.4 Scope for the original question

**FAILED at a physical scale.** This construction handles a genuinely growing width, the uncharged count and the charged energy in one transfer. The sharper fact used for the width step is that the bottom is sampled from three common dispersions, with errors exponential in the changed period at every common momentum. There is no reason from the argument to expect that a fixed three-state band remains isolated along a continuum trajectory. Even before that, the linear coefficient obstruction above forbids a direct increase of the parameter in (164). Replacing the spatial links by effective links would also change both the on-link convolution and the number of supports that can enter one interaction. No uniform comparison supplying the weighted bound in (190) on a matched blocked law has been obtained. The free spatial light scale of §40 and the fixed-spacing energy of §54 are limits in different regimes. No inference bridging them, or a construction meeting the Jaffe–Witten continuum requirements, follows here.

## Checkpoint for continuation

**Previous weak-box work.** Incoming attack SHA-256 prefix `636dab451f37`. This continuation added §§28–40 and updated the opening and checkpoint. The further comparison source 2631 has prefix `d8966b14f737`; §35 credits its leading shape formula and the 2667 cone calculation. Historical papers are linked in §§28 and 32. §40 uses the cited real analytic distance inequality on a fixed triple space. No new finite enumeration or numerical evidence is needed. A structural script checked the sequence of tags and paired math delimiters for the additions. This is not proof verification.

**Source versions.** SHA-256 prefixes of the local inputs used above, for matching the cited sections. The push rows 2667, 2668, 2677, 2678, 2690, 2761, 2763 respectively have prefixes `cd90d05b8824`, `1fdce247e1b6`, `d4a91d615b90`, `8fd24f2ce66c`, `be486ad3dd88`, `f2a096725d59`, `c48dc970afe9`. The prefixes of `drafts/new-tools.md`, `record/library/opus56-free-e.md` and `record/library/opus56-twisted-growth.md` are `3afe74cb582b`, `fdcb0469f596`, `d9d38e1545de`.

**Continuation.** Incoming attack SHA-256 prefix 6bc7a613eafb. Additional source prefixes for the passages cited in §§12–27 are f4c6e0e6e3df (2762), 120e3fda9498 (2738), 6bb7b036d225 (many turns), 555247528a49 (diagonal seam) and 30a4757a6c9b (carbon slope). The source notes are comparisons or credited ideas except for the indicated citations, in particular the critical Ising control. The determinant, gluing, interface and angle estimates in §§24–27 are analytic arguments. No floating point is involved.

**Verification.** All proofs here are written arguments. [Widening.lean](work/Widening.lean) is the earlier arithmetic draft. [Link.lean](work/Link.lean), [Bounds.lean](work/Bounds.lean) and [Frustration.lean](work/Frustration.lean) propose the new integer and rational checks. Lean is unavailable. They are **unrun**, including elaboration and resource use. In particular the large reductions in Link may need splitting. No analytic theorem has a new kernel check. Exact arithmetic outputs are in [kernel_data.log](work/kernel_data.log), [square.log](work/square.log) and [frustrated_exact.log](work/frustrated_exact.log), with their corresponding Python scripts. Floating-point exploration in work/prices.py, work/frustrated.py and the exploratory entry points in work/su3.py and work/bern.py is GUIDE only. The exact scripts import definitions and do not invoke the exploratory entry points. No simulation was used.

**Additional arithmetic.** [AllFaces.lean](work/AllFaces.lean) is an unrun draft for §23.2. The rational calculation in [all_faces.py](work/all_faces.py) gives [all_faces.log](work/all_faces.log). An initial assertion of a margin of one was false. The retained calculation records the maximum and proves the weaker sufficient margin. No kernel check is claimed.

**Current continuation.** Incoming attack SHA-256 prefix e2b83b33e02b. Added §§41–56 and replaced the opening summary and checkpoint. The additional comparison source for the Hamiltonian convention is 2762 (f4c6e0e6e3df). The supplied excerpt of 2754 refers to earlier cluster calculations, but the named compressed full version was absent here. No result from those calculations is assumed. The algebra of adding exact-support tensors, the contour estimates and the physical width statements above have their own proofs. No priority claim.

**Checks in this continuation.** Exact rational script [band.py](work/band.py) (d9888201a8d5), output [band.log](work/band.log) (aa735ba073cf), first failed target [band-initial.log](work/band-initial.log). The latter used the loose seven-square count on ten links. The geometric correction is in §43.2. The unrun [Band.lean](work/Band.lean) proposes only the indicated arithmetic and hopping coefficients. Lean is absent. No elaboration, kernel or resource claim for the draft. The scripts slots.py, band_guide.py and guide2.py with their logs in work are floating-point GUIDE calculations only. The analytic proof does not rely on them. A structural count found all tags 152–209 once, paired math delimiters and local links present in the additions. No numerical experiment, repository build, external communication or review of the entire incoming file was undertaken.

**Open and next decision.** Temporal refinement and the strongly anisotropic Wilson widths are treated in §§48–54. Spatial refinement is open. The first obstruction even on the bare Hamiltonian is the first-order per-link cost in §56.1. A next attack can factor a nonconstant reference out of the creation equation before taking the absolute series. For example, in \(D-zW\) conjugate by ordinary multiplication by \(\exp(zW/12)\). The zero-order-in-derivatives term linear in W then cancels. The new first-order differential term has to be estimated together with the quadratic potential, relative to the marked electric energy, on arbitrary overlapping supports. Direct supremum estimates on derivatives did not do that in §41. Another possibility is to keep the support comparison but change the reference at a real coupling, preserving the exact vacuum subtraction in (156). A new argument must also replace the isolated three-level contour if another band approaches. There is no evidence here that three isolated levels persist to weak bare coupling.

**Earlier weak-window obligation.** On ordinary comparable volumes at a scale surviving refinement the first missing widening is past \(V\le\beta^\epsilon\). The fixed factor target for the neutral energy fails at the weak end by (100). The strict sign in (129) is compatible with a photon. The \(P h^b\) loss of (133) cannot be used on exponentially large grids and (149) already pays a squared four-volume. No decrement after subtracting the free lattice contribution and continuing past the weak range has been obtained.
