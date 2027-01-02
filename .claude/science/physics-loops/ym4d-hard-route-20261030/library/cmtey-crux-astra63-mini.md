# Proposed expert prompt for Tadeusz Bałaban (my formulation)

> Build a rigorous renormalization argument for the finite-volume excess free energy itself. Carry the actual Wilson density through each change of scale and charge only terms that survive the bulk cancellation. Bare strong-coupling expansions start too late, perturbation theory stops too early, and transfer inequalities alone also hold for Maxwell theory.
>
> Find the first quantitative gain that uses noncommuting continuous holonomies in four dimensions. Track its cost through the physical scale, including every electric sector and multiplicity. If it fails, prove exactly what survives and isolate the unpaid term.

No purchase or account is needed for the work here. I wrote this proposed prompt. It is neither a quotation nor an endorsement.

## What was obtained

**OPEN.** I did not prove or disprove the SU(2) mass gap, or the physical seed. There are three finite-lattice results for checking.

| Status | Setting | What is bounded | Remaining loss |
|---|---|---|---|
| PROVED from the cited closed-walk and return estimates | Bare Wilson \(0\le\beta\le0.8165\), even \(D\ge10^9\) | The full \(\left|\Phi_2\right|<1/1000\) in (4), also for compatible perturbations in (2)–(5) | The fixed coupling does not follow the SA trajectory. A blocked application must pay (12). |
| PROVED by a local spectral construction | SA, every fixed integral \(r\) and all sufficiently fine aligned cutoffs | Equation (24) bounds the error on the full physical fold after projecting **each cube** of \(q^3\) sites, \(q\asymp\beta^5\), to log rank at most \(C_\sigma q^3\beta^{-\sigma}\) for \(0<\sigma<9/32\). | The retained trace still needs (25), essentially the original estimate. |
| PROVED by spatial frame interpolation and Gaussian integration | Actual Wilson law, spatial \(n^3\), \(n\ge\beta\), time \(s\ge3\) | Equation (31) gives log partition error per spacetime site \(O_\nu(\beta^{-\nu})\), \(\nu<3/8\). The thermal asymptotic (40) follows through times \(\beta^\eta\), \(\eta<3/32\). | The extensive error prevents extrapolating the short-time law to physical time. |

The second and third results do not use the walk tables. For checking (24) first, (17) suffices at its elementary exponent. For the stronger (39), use (26)–(38) in place of the small-box estimate (18).

## Scope and current obligation

Target the bare SU(2) Wilson measure and the full untwisted torus fold. The file uses the staged lane at `640f934b4`. No claim of novelty or independent review is made.

I use the aligned SA version of the question. Fix any one admissible choice of the construction data in the brief, with \(a=L^{-k}\) and \(\beta=\beta_k\) at **every** volume for this \(k\). The goal is one fixed positive integer \(r\) with \(\Phi_2(rL^k;\beta_k)\le 1/100\) for infinitely many \(k\). Physical traces impose Gauss invariance and include every electric sector unless a different space is specified. I use no premise about the correctness of a continuum construction to prove a finite-volume inequality.

**CITED for credit.** The two-dimensional purity bootstrap is credited to OpenAI and Grover in the lane. Credit I. J. Sessford for the four-dimensional doubling criterion, D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford and S. Singha Roy for the public one-cube test and related fold estimates, and T. Rayn-McLean for the separate criterion note. The sector split goes back to ’t Hooft. Public and internal dates differ. See the staged `library/prior/external-watch-2026-12-12.md` lines 19–36 and the port comparison `outside-port-2026-12-12.md` lines 248–264, `outside-port-2026-12-12-check.md` lines 138–157 and `outside-port-2026-12-12-check2.md` lines 229–234, 243. In particular the second check distinguishes the team's earlier internal one-cube test from public precedence. No theorem about an orbit in the coupling, or from the separate thread `8e6059353`, is a premise here.

## A first-entrance estimate for the Wilson expansion

**CITED inputs.** All lane paths below are relative to `.claude/science/physics-loops/ym4d-hard-route-20261030`. Use the projected graph of `library/gap-inner-astra62.md` (row 2165, lines 69–104), with the two selected link colours, so steps are plaquettes joining their two selected sides. The degree is six and immediate reversals are forbidden. Use the constants of `ym4d-walk85c-repair/Price.lean` lines 11–24 and `ym4d-effkp/Prices.lean` lines 5–17,
\[
 b_0=816009490/10^9,\quad x=20065024/10^8,\quad t_0=1+b_0^2/24,\quad
 \rho=2t_0/3,\qquad g(0)=1,\quad g(s)=2^s t_0^{s-1}/(s+1)!\quad(s\ge1).
\]
The multiplicative saving at each excess visit is at least the factor \(\rho\) in the sense that \(g(s)\le\rho^{s-1}\) for \(s\ge1\). The additional fact \(g(i+j)\le \rho g(i)g(j)\) for \(i,j\ge1\) follows by taking the maximum of \(t_0(i+1)!(j+1)!/(i+j+1)!\) at \(i=j=1\).

**CITED input, checked by Claude Opus 5.5 in row 2187.** In the uniform five-way nonbacktracking continuation with an incoming arc, a new event that the present vertex is revisited in the next 14 steps has conditional probability at least \(p=26315/10^6\). The sum of outstanding conditional probabilities of *first* such returns at strictly positive ages is at most \(Q=1607/1000\). See `library/gap-walk85c-repair-astra62.md` lines 121–137 and `library/gap-walk85c-repair-check-opus.md` lines 94–106. The inputs hold on every even rectangular torus of minimum period 26. They concern unconditioned continuation given the past. In particular the future in these probabilities can run through a target set.

**PROVED from those inputs.** For any set \(A\) of selected vertices and any start \(v\) (possibly in \(A\)), weight an oriented path \(\gamma\) by
\[
 l=|\gamma|\ge1,\qquad q(\gamma)=4t_0 x^l\prod_z g(m_z),
\]
where \(m_z\) counts only internal visits. Restrict to paths ending in \(A\) with no internal vertex in \(A\). For \(t=1-p/(Q+(1-\rho)^{-1})\), and \(5xt\le1\),
\[
 \sum_{\gamma\text{ from }v} q(\gamma)\le
 4t_0\,6x\,[1+Q(1-\rho)] .                                      \tag{1}
\]
This does not require reversibility of a law conditioned on the endpoint.

Indeed choose the first arc uniformly among six, and continue on an infinite path. Start with no pending events at time 1. At each time \(j\ge1\), just before releasing the event for that vertex, let \(B_j\) be the sum of the outstanding conditional probabilities and set \(F_j=Q+(1-\rho)^{-1}-B_j\). Let \(I_{j+1}\) count events first succeeding on the next step, including the release at \(j\). At most one succeeds, since a first return identifies the most recent earlier visit. Conditional expectation gives
\[
 {\mathbb E}_j[B_{j+1}+I_{j+1}]=B_j+p_j,\quad p_j\ge p,\qquad
 {\mathbb E}_j[\rho^{I_{j+1}}F_{j+1}]\le F_j-p_j\le t F_j .
\]
Here \(F_{j+1}\ge (1-\rho)^{-1}\), which absorbs the success term. Consequently
\((5x)^{j-1}\rho^{\sum_{i=2}^j I_i} F_j\) is a nonnegative supermartingale. Stop at the first visit to \(A\) at time at least 1, capped by \(N\), discarding the contribution without a hit by \(N\). On hits no success is at the terminal vertex, since time zero has no event and no internal visit is in \(A\). Thus each success uses a distinct excess internal visit. The path probability is \(1/(6\cdot 5^{l-1})\). Divide by the lower bound for \(F_j\), multiply by \(4t_0\,6x\) and increase \(N\) to infinity. This proves (1).

The point is that (1) prices a whole set of possible boundary links at once. Applying it separately to paths with unexposed targets would be invalid. I treat the edges that discover new insertions separately below.

### Constants and non-stopped edges

**PROVED.** The same argument permits \(w=(1001/1000)x\) in (1), since \(5wt<1\). The price is then less than \(15/2\). For unrestricted paths starting at one vertex, the sum at \(w\) is less than \(10000\). Indeed, at each deterministic length \(l\), \(I_l\) can now include one return at the unrestricted endpoint. Drop it at cost at most \(1/\rho\) (take zero such returns for \(l=1\)). The resulting geometric sum is bounded by
\[
 4t_0\,6w[1+Q(1-\rho)]/[\rho(1-5wt)].
\]
See `Entrance.stopped` for these comparisons. Orientation is included in both sums.

## The estimate inside the band

**PROVED below using the cited walk estimates.** Let all four periods of a rectangular torus be even and at least \(10^9\). This large minimum is convenient for the choice of gauge. Use independent probability Haar on the links. The following are allowed simultaneously.

* At each plaquette \(p\), use a central factor \(1+\sum_{j\ge1}a_{pj}\chi_j(U_p)\), with \(\chi_j\) the trace on \(\mathrm{Sym}^j\mathbb C^2\), and
\[
 |a_{pj}|\,j!/2^j\ \le\ R^j t_0^{j-1},\qquad R=198682/10^6 .            \tag{2}
\]
* Allow additional factors \(1+F_X\). Each label has a nonempty vertex-connected carrier of physical links \(D_X\), size \(m_X\), and reads only those links. The functions are bounded, measurable, complex and gauge invariant. Use finite lists and translation-invariant nonnegative envelopes \(b_X\ge\|F_X\|_\infty\). That means the candidate list includes translations (zero actual functions permitted), with the same bound under each translation. Require
\[
 \sup_e\sum_{X:D_X\ni e} b_X \exp(4m_X)\ \le\ \zeta=10^{-14}.          \tag{3}
\]
Nonzero unmarked scalars can be taken outside the integral. A constant attached to a label can stay in the accounting even when its carrier lies entirely in the gauge forest.

There is absolute convergence of the connected logarithm in separate unit markers on all the nonconstant parts of factors. More precisely, for the log of the integral with no outside scalar, the coefficients of total plaquette multiplicity \(N_p\) and total insertion carrier size \(M\), both counting repeats, are summable in absolute value with weight
\(\exp((4N_p+M)/160000)\). A bound for this sum is \(4CV\), where \(V\) is the site count and \(C=458/10^5\). I give the rooted estimate and the treatment of constants below.

For the actual bare Wilson measure this gives
\[
 \boxed{\quad |\Phi_2(D;\beta)|\le128\, C D^4 e^{-D/160000}<1/1000
 \quad(D\text{ even},\ D\ge10^9,\ 0\le\beta\le8165/10000).\quad}       \tag{4}
\]
It includes the *unnormalized* partition functions of the question. More generally the same estimate holds for (2)–(3) with compatible local data at the two periods, in the sense specified in the proof of (4). For complex data take the connected logarithms continued from zero markers. The real positive case uses the ordinary logarithms when the marked interpolation stays positive. The theorem is at a named bare coupling. At this point it gives no estimate on a full torus at any late SA cutoff.

### Verification of the head and interaction classes

**PROVED.** Class integration on the unit quaternion sphere has angle density \(2\sin^2\theta/\pi\). Orthogonality of sines with \(\chi_j=\sin((j+1)\theta)/\sin\theta\) and expansion of \(\exp(z\cos\theta)\) give the normalized Wilson coefficient \(a_j=(j+1)I_{j+1}(z)/I_1(z)\) for \(z>0\). Indeed the unnormalized coefficient is \(I_j-I_{j+2}=2(j+1)I_{j+1}/z\), where
\(I_j=\sum_{n\ge0}(z/2)^{2n+j}/[n!(n+j)!]\) by multiplying the two exponential series. The recurrence follows by subtracting these series. At zero only the constant remains, and changing the sign costs \((-1)^j\). Put \(A_j=\sum_{n\ge0} (z^2/4)^n j!/[n!(n+j)!]\). Then
\[
 |a_j|\,j!/2^j=(z/4)^j A_{j+1}/A_1
 \le (z/4)^{j-1}I_2(z)/I_1(z).
\]
The last ratio increases, as the mean of \(\cos\theta\) with exponential tilt (differentiate to get a variance). The recurrence twice and \(I_4/I_3\le z/8\) by series give
\(I_2/I_1\le z/(4+z^2/(6+z^2/8))\).
At \(z=8165/10000\) this is below \(R\), and \(z/4<Rt_0\). This avoids increasing any visit weight in the existing tables. See `Entrance.caps`. All normalized Wilson factors with independent real coefficients of either sign in this interval satisfy (2).

One can even add \(\xi_p\chi_2\), \(|\xi_p|\le1/1000\), **to the normalized density factor** at every plaquette. To see this, \(I_3/I_1=(I_3/I_2)(I_2/I_1)\) is increasing for \(z>0\). For the first factor, \(I_3/I_2\) is the tilted mean of \(u\) for the base weight \((1-u^2)^{3/2}\,du\) on \([-1,1]\). Indeed termwise integration using the even moment ratio \((2n-1)/(2n+4)\) gives a constant times \(A_2\) for its moment generating function and \(A_2'/A_2=I_3/I_2\). At the endpoint put \(a=z^2/4\). Bound \(A_3\) by its constant and first term followed by a geometric series of ratio \(a/10\), and \(A_1\) below by three terms. Thus the left side of (2) for \(j=2\) is at most
\[
 \frac{z^2}{16}\frac{1+(a/4)/(1-a/10)}{1+a/2+a^2/12}+\frac1{2000}< R^2 t_0
\]
by `Entrance.adjoint`. This example is distinct from adding a term to the exponent. Compare the character comparison for dressed atoms of row 2195, `library/gap-effkp-fable.md` lines 114–122, and the sup-norm formulation of row 2194, `library/gap-effkp-astra62.md` lines 27–65.

For a concrete version of (3), allow one potential per connected set of \(n\) links or plaquettes (mixed sets allowed, vertex contact), with full sides included, and
\[
 \|K_X\|_\infty\le\tfrac12 e^{-52 n},\qquad 1+F_X=e^{K_X}.            \tag{5}
\]
Then \(b_X=e^{-52n}\) works by the exponential series. At most seven starting cells read a specified link. Each cell has at most \(4(8+24)=128\) neighbours. Encoding the support by one deterministic depth-first tour of a spanning tree, with \(2(n-1)\) neighbour choices, bounds the count by \(7\cdot 16384^{n-1}\). Since \(m_X\le4n\), the required sum is at most \(7/(e^{36}-16384)<\zeta\) using \(e\ge8/3\), see `Entrance.cellClass`. This is a sufficient radius. For comparison, the existing sufficient point at \(b_0\) uses \(\tfrac12 e^{-24108 n}\) in the same cells (row 2194, lines 38–58, row 2197 §9). The minimum periods differ.

### Retained links and separated cuts

**PROVED, using the colouring and integral argument of rows 2116 and 2159.** Label axes by \(\mathbb F_2^2=\{0,1,2,3\}\), write addition as XOR and let \(J\) cycle \(1,2,3\), fixing zero. The positive \(i\)-edge at \(z\) has colour
\(i+\sum_j(z_j\bmod2)J(i+j)\).
The map \(J\) is linear with \(1+J=J^2\). The linear part in \(i\) at a site is \(1\) or \(J^2\). Opposite sides of an \(ij\)-square differ by \(J(i+j)\), and the two incident colours at its base differ by \(i+j\) or \(J^2(i+j)\). Thus a square uses all four colours and each colour consists of disjoint straight periodic lines. Take colours 0 and 1 as selected, and colour 0 for the forest. The projected graph is simple bipartite of degree six. See `library/gap-sfsheet-repair-astra62.md` lines 68–88.

On each colour-0 line leave one link unfixed (a hole) and fix the rest. Choose the holes at pairwise periodic midpoint \(\ell^1\) distances greater than 50. Here is the construction. For lengths \(N_i\), use circular phase \(\sum_i z_i/N_i\) on midpoints. On lines of axis \(i\) consider only candidates in the closed arc of radius \(1/16\) about \(i/4\). Distinct axes are automatically separated because \(1/8+50/\min N_i<1/4\). On parallel lines assign holes greedily. At most \(101^3\) lines are within transverse distance 50 and each assigned hole forbids at most 101 axial positions on the present line. There are at least \(N_i/8-1>101^4\) candidates. See `Entrance.geometry`. The remaining fixed links form a forest. I use neither a spatially periodic small pattern of cuts nor an equality of cuts at two volumes.

Gauge transformation along the fixed paths sets those matrices to the identity. Conditional on them the other matrices remain independent Haar by left and right invariance. All factors are gauge invariant, so this gives the same integral on **every** subset of the factors, also with fixed character labels. In a factor expansion use as footprint the retained sides of a plaquette, and the **whole** \(D_X\) for an insertion, including fixed links. This latter choice keeps even a constant on a fixed carrier in the accounting. Group occupied factors by connected components of footprint intersection. Disjoint footprints imply independence in the fixed gauge. Every footprint is nonempty. Thus the integral is the gas of these connected collections, with incompatibility by footprint intersection and activity equal to the original full Haar integral of their occupied parts. Unneeded constant factors require no separate estimate. This is the forest identity of `library/gap-forest-astra62.md` lines 15–23, with a harmless enlargement of insertion footprints.

For a polymer \(T\) let \(S\) be its occupied plaquettes, \(F=|S|\), let \(D_*\) be the union of its insertion carriers, \(m=|D_*|\), and \(E\) its total footprint. Denote by \(E_s^o,E_u^o\) the selected and complementary parts of \(E\setminus D_*\). In every nonzero fixed-colouring integral each occupied link outside \(D_*\) meets at least two *different* occupied faces (Haar orthogonality). Then
\[
 |E_s^o|\le F/2+1+2(F+m)/50,\qquad |E_u^o|\le F.                \tag{6}
\]
Indeed colour 1 contributes at most \(F/2\), and colours 2 and 3 at most \(F\) in total. The remaining selected links are holes. Take the graph of the \(F\) occupied face centres and the \(m\) insertion link midpoints, joining centres for shared footprint links, insertion midpoints meeting at a vertex, and centres to any of their insertion midpoints. It is connected and steps have length at most one. For each occupied hole outside \(D_*\) pick the centre of one of its occupied faces. Let \(H\) be the number of such holes. The chosen centres are distinct.

Use the integrality of midpoint distances of parallel or perpendicular lattice links in \(\ell^1\). They are at least 51 under the strict separation, so the chosen **centres** are at least 50 apart. Twice traversing a spanning tree costs at most \(2(F+m-1)\) and at least \(50H\) when \(H\ge2\), by visiting these centres in cyclic order. For zero or one hole the additive 1 suffices. This proves (6). The additive constant is paid once per connected polymer. It is important that the separated objects here are links, rather than all the faces through those links.

### Contraction and the two imported closed-walk sums

**PROVED reduction, following rows 2116, 2165, 2194 and 2195.** Let \(M(T)\) be the sum over \(j_p\ge1\), \(p\in S\), of the product of \(|a_{p j_p}|\) times the modulus of the full corresponding Haar integral, including its insertions. These series converge by (2) and \(|\chi_j|\le j+1\). The bound is applied before summing the colourings. For an elementary cube with no insertions replace only its all-fundamental contribution by \(4R^6\). Indeed the six coefficients are bounded by \(2R\), each of twelve edges on a coherently oriented cube gives the Schur factor \(1/2\) identifying the corresponding endpoint indices, and eight free vertex indices remain. Thus its modulus was at most \(2^{8-12}(2R)^6=4R^6\). This positive majorant includes cubes even if the actual head is absent. A cube boundary stays connected on retained sides. The mod-two boundary of any nonempty proper subset of its faces is a nonempty even subgraph (the dual face graph is connected), so it contains a cycle and cannot lie entirely in the forest. Every dual cut therefore has a retained adjacency.

For clarity, the walk bound used here has the following derivation. Hold complementary link variables and the selected links of \(D_*\) fixed. At every exterior link, parity of the incident strand count \(\sum j_p\) must be even, by multiplication by the central \(-1\) in the original integral. This includes the complementary links before conditioning. On the selected graph write each character as
\(\chi_j(g_v A g_w^{-1} B)\) with fixed unitary transports. Indeed designate endpoint one of a selected link of axis \(i\) to be the even endpoint if \(\lambda(i)+{\bf1}_{\mathrm{colour}=1}=0\bmod 2\), odd otherwise, with the linear bit \(\lambda(1)=\lambda(2)=1\). Adjacent selected axes differ by 1 or 2, opposite ones agree. The designated endpoints are therefore joined to like endpoints along the remaining sides of each plaquette. Orient the selected links consistently from endpoint one. Character reversal has no effect.

The defining representation is self-dual by the invariant antisymmetric two-tensor \(\epsilon\), with unitary matrix. For \(2s\) fundamental slots the Haar projector is \(\sum_P|\epsilon_P\rangle\langle\epsilon_P|/(s+1)!\), the sum over pairings. One derivation is to write a standard real four-dimensional Gaussian as its radius times a uniform unit quaternion. Its matrix is of the form
\(\left(\begin{smallmatrix}z&w\\-\bar w&\bar z\end{smallmatrix}\right)\)
with four independent standard real coordinates in \(z,w\). The entry pair moments without conjugation are \(2\epsilon_{ac}\epsilon_{bd}\) at slots \((a,b),(c,d)\) by expansion. Gaussian pairing (differentiate the exponential quadratic generating function) gives the numerator times \(2^s\). Divide by the radial moment \(2^s(s+1)!\) from integrating the density proportional to \(r^3 e^{-r^2/2}\). The odd moment vanishes. Conjugate slots are converted by the same unitary duality.

Realize each spin by symmetric tensor powers, placing a symmetrizer at each end of each of the two fixed transports, using idempotence and commutation with tensor powers. The resulting row and column sides have independent permutation averages, one net permutation per face on each side. An exterior pairing inside a face vanishes by antisymmetry. On each side the surviving configurations consist of nonbacktracking open chains and cyclically nonbacktracking loops. Open paths end on selected links in \(D_*\) and avoid them internally. If their number is \(d\), the \(2d\) boundary ends are the same in number on both sides. The boundary matrices join open chains of one side to chains of the other side, making at most \(d\) more traces. All transports and dualities have norm one. Thus for closed counts \(j_1,j_2\) the trace bound is \(2^{j_1+j_2+d}\). The two closed counts have the same distribution for fixed vertex pairings (the matching of slots along every face is a uniform permutation on either side). Cauchy–Schwarz gives \(2^d\) times the single permutation average of \(4^{j_1}\). Relabel slots at one end of each face in the pairing sum to absorb that permutation. This works also at a free end on the boundary. This is the two-sided step in `library/gap-sfsheet-repair-astra62.md` lines 80–98 and `library/gap-effkp-astra62.md` lines 81–97.

For fixed unoriented walk multiset, assigning the \(j_p\) distinguishable slots to face traversals realizes every such pairing. Divide \(\prod_p j_p!\) by copy factorials and by the power index (repetitions of the primitive cyclic word) for each closed occurrence. These actions on slot assignments are free and preserve the pairing, and any further symmetry only reduces the count. Open paths are taken up to reversal. With \(K=\sum j_p\), the interior visit counts satisfy \(\sum s_z=K-d\). At most \(F\) exterior selected vertices are visited, by the two-distinct-face condition. Thus \(K-F\le d+\sum_{s_z>0}(s_z-1)\). Combining (2) with the projector denominators gives, in addition to \(\prod_X b_X\),

* one factor \(R\) per traversal,
* \(4/j\) on a closed occurrence of power index \(j\), and \(4t_0\) per open occurrence,
* the joint visit product \(\prod_z g(s_z)\), divided by the multiset copy factorials.

The missing \(2^{-d}\) in the normalization of the exterior projectors and the extra trace factor \(2^d\) account for the 4 on open paths. Each face traversal has a binary mark consisting of its two complementary links. Marks add by symmetric difference. The total mark can be nonzero only on \(D_*\). The enlarged cube term fits this comparison since the simple bipartite degree-two graph of its six projected edges is a single six-cycle. A lone fundamental plaquette with insertion \(u_p=\chi_1/2\) gives integral \(a_{p1}/2\) by orthogonality. In this test \(d=1\), and treating the path as a forbidden open surface would incorrectly give zero.

**CITED quantitative closed-walk inputs.** Use the preceding closed weights with \(x\) in place of \(R\), independently of the forest. A pure block is any inclusion-minimal nonempty multiset of closed walks of total zero mark, with all its joint visits and copy factorials. The sum over pure blocks whose traversed faces have a specified physical link as a side is at most \(P<c_0=45458565/10^{10}\). The individual nonzero-mark walk sum through any physical link is at most \(2U\), where \(1-2U>1/11\). The former uses the *completed* block normalization at a complementary root, the latter does not. These inputs are exactly those preceding the open-path argument in `library/gap-effkp-astra62.md` lines 73–81. Primary estimates are in `library/gap-inner-astra62.md` lines 69–104, `library/gap-e85-repair-astra62.md` lines 101–124, and `library/gap-walk85c-repair-astra62.md` lines 139–176, with `ym4d-walk85c-repair/Price.lean` definitions \(U,P\) and theorems `interval, planted, margins`. The return-count inputs are cited at their checked scope, not rerun here. For the coarse bound on \(U\), keep just \(32x^6 U/(1-2U)\) among the positive terms of the displayed \(P\) there. Total subtractions are at most \(40x^8+3728x^{12}\). Hence \(U/(1-2U)<5\) by `Entrance.ordinary`. No change of graph, \(x\), joint \(g\), prescribed mark, or number of colours is being made.

### Summing components with several insertions

**PROVED.** At this stage give paths and closed walks the traversal weight \(x\), with their own internal visit factors. For each insertion include the additional factor \(\exp((1/40+1/10)m_X)\). The first part will pay for geometry. The second part can pay for both the log weight and counting the footprint, as detailed below.

Assign each endpoint of each open path to one insertion containing it, by a deterministic rule based on the supports. This gives a multigraph on the insertion labels, with loops allowed. Assign each odd complementary link in the total mark to one insertion containing it, as a toggle (a bit). For each connected component of the multigraph, including isolated labels, combine the insertions, all its paths and all its toggles into a single object. Its mark is the sum of the path marks and toggles and its physical footprint is the union of its carriers and all sides of its path faces. The objects together with the ordinary closed walks now have zero total mark. Call the weight of such an object its product of the above factors, keeping copy factorials of its paths and treating each toggle choice as one possibility. We claim a uniform bound
\[
 \sum_{\text{objects through a given physical link}}\mathrm{weight}
 \ \le\ \eta=10^{-8},                                               \tag{7}
\]
where the weight needs only the geometry exponent \(1/40\) and log exponent \(1/160000\) on each \(m_X\). In the counting proof below use \(1/10\) **in addition to** the geometry exponent as a budget for the latter log exponent and the footprint. The proof also specifies how assignments are counted, to avoid charging spurious choices of a recipient for every path.

For a fixed component choose a spanning tree of its endpoint graph by a fixed rule, taking one path per tree edge. Record endpoint labels on tree edges. Keep all remaining paths only as an unoriented multiset. No endpoint label is needed on these paths. The record already specifies the component's entire insertion list, hence the union \(A\) of its selected carrier links. The residual paths have both endpoints in \(A\) and no internal visit there, even when different carriers overlap. For summation we retain only this restriction, discarding restrictions from other components. The original source list, path multiset and all face multiplicities can be recovered without any assignments on residual paths. Identical residual path copies retain their factorial. Dropping the factorials for the paths used in the tree and splitting the rest by components only increases the estimate. Multiple occurrence assignments do not have to be summed because the original unassigned data are counted once.

Use \(w\) in place of \(x\) on open paths while counting. For fixed tree and insertion list the residual path exponential sum is at most
\[
 \exp((15/4)|A|).
\]
Indeed sum (1) from each vertex of \(A\) and divide by two. Every unoriented path has two distinct orientations. A reversal-fixed positive-length path would have a middle reversal or a self-loop. Sum over multisets with the exponential series. The toggles cost at most \(2^{\sum_X |D_X\cap\{\text{complementary links}\}|}\) in this component. Together the two costs are bounded by \(\prod_X e^{15 m_X/4}\). This estimate is applied **after** the component's labels are fixed and **before** the tree is summed. A bound requiring that a path return to its own insertion would omit legitimate terms.

Root the trees at a label whose carrier contains a prescribed link, and at first bound their height. The sum is at most \(\zeta\), inductively. Indeed a child edge leaving a parent with carrier size \(m_X\) has at most \(m_X\) starting points and costs at most \(10000\) summed over all paths to arbitrary terminals. At its far end the sum for the child's tree is at most \(\zeta\) by the induction hypothesis at that terminal. The unordered child list costs at most \(\exp(10000\,m_X\zeta)\). One may order distinct child labels in all ways and divide by the number of permutations before dropping disjointness. This counts every actual tree, allowing the exponential upper bound even if the enlarged family has repeats. By
\[
 15/4+1/40+1/10+10000\zeta<4
\]
and (3) this proves the induction, including its leaf case. Nonnegativity allows all finite heights. Summing over root links costs at most \(4V\zeta\). This is an upper bound even when the distinguished physical link in (7) belongs only to a path, since for now we are counting all unrooted objects by rooting at an insertion.

For the last localization, put \(m_\Sigma=\sum_X m_X\) and \(l_\Sigma=\sum_\gamma|\gamma|\) in the component. There are at most \(m_\Sigma+4l_\Sigma\) physical links in its footprint. Since \(w/x\ge e^{1/2000}\) by \(e^z\le1/(1-z)\), and
\[
 m_\Sigma+4l_\Sigma
 \le 8000\exp\!\left[(1/10-1/160000)m_\Sigma+l_\Sigma/2000\right],
\]
the footprint-weighted sum with the required exponents and \(x\) in place of \(w\) is at most \(8000\cdot4V\zeta\). The displayed inequality follows from \(z\le e^z\) and the coefficients after multiplying the exponent by 8000. Count all tree encodings with the stated envelopes, including all toggle subsets and all allowed residual multisets. This majorant is invariant under translations by even vectors, regardless of the gauge cuts, any assignment rule, or the actual coefficients. The orbit of a link has size \(V/16\). Averaging over its orbit proves (7) by `Entrance.components`. This argument never interchanges the first target of an unrestricted path with a target selected using that path's future.

Now partition the objects and the closed walks into minimal nonempty zero-mark blocks. Fix one choice for the encoding. For a block with an insertion, price its constituents separately, dropping ordinary copy factorials if necessary. If it has more than one constituent, every constituent has nonzero mark. Start with one through the root. Until completion take a deterministic odd link in the accumulated mark. Some unused constituent must contain it in its mark, so can be chosen through that physical link. A record of these choices recovers the block. Mark one position occupied by an insertion object. Summing over positions, including singleton insertion objects, gives at most
\[
 \sum_{j\ge1}j\eta(2U+\eta)^{j-1}
   \le\eta/(1/11-\eta)^2 <\delta=2/10^6 .                         \tag{8}
\]
For a pure block keep its joint visits and its within-block factorials in the cited \(P\). In addition one can keep factorials of identical whole pure blocks. To check this, allocate labelled copies of each walk to its fixed incidence slots. Permutations within each block of identical walks and permutations of identical blocks act freely on allocations. Their product of factorials divides the product of original walk factorials. Mixed blocks cannot repeat since actual insertion labels are distinct. Joint visit products may be split by the inequality for \(g\), reserving the extra \(\rho\) for each merging of two visited groups used in the exploration below.

### Rooted estimate

**PROVED.** Write \(C'=C_3'\) for the retained links on an elementary three-cube \(C_3\), and use
\[
 \begin{split}
 L(E)&=\sum_{C_3}(|E\cap C_3'|-1)_+,\qquad
 h=4(b_0/(4t_0))^6,\quad f=4x^6,\\
 b&=1/10^5,\qquad d=1/40000,\qquad
 a(T)=(C-b)|E|-hL(E),\qquad C=458/10^5 .
 \end{split}
\]
Each physical link lies on twelve cubes, so \(L\) increases by at most twelve per link. By `Entrance.footprint`, \(C-b>12h\). In particular \(a\) is nonnegative. I show for each physical link \(e_0\)
\[
 \sum_{T:E\ni e_0} M(T)
      \exp\{C|E|-hL(E)+dF+m_\Sigma/160000\}
 \ \le\ C-b .                                                       \tag{9}
\]
Here \(m_\Sigma\) is now summed over all the insertion labels in \(T\). The symbol \(M(T)\) includes the elementary cube enlargement.

Explore from a block containing \(e_0\). The footprint of a block in this exploration consists of retained plaquette sides and full insertion carriers. Put these links on a queue. Process each discovered link just once in a fixed order, acquiring all remaining blocks containing it at that time and enqueuing their new links. Connectivity of the original factors ensures completeness since every factor footprint belongs in some block. If a face occurs in more than one block all its occurrences share its nonempty retained footprint. We do not require a block itself to be connected. One can choose a deterministic seed block and exploration for each original record. The weight of each valid record is bounded using unordered child lists, by the factorial argument above.

Put \(\gamma_e=\rho\) on selected links and 1 otherwise. At a selected link already visited by an exposed walk or at a path interior, a new pure child has another visit there. One merge factor \(\rho\) is available for each such child, including multiple children at that link. The total budget for such a single child of either kind is \(\rho c_0+\delta\le\rho C\). At every other link it is \(c_0+\delta\le C\). Write the appropriate bound as \(\alpha_e C\), so \(\alpha_e=\gamma_e\) off \(D_*\) in every valid record. The choice uses only exposed visits. At a selected link with no exposed visit the responsible carrier or path end necessarily lies in \(D_*\), including when its endpoint label has yet to be exposed. At fixed links only insertions can supply footprint intersections, and no pure child is needed there.

Let \(n_e\) count the cubes whose retained footprint contains \(e\) and an earlier processed link. Each corresponding fundamental six-cycle of price \(f\) in the unrestricted pure list is now excluded. All remaining copies would have been acquired at the earlier link. Hence the child-list sum is bounded by \(\exp(\alpha_e C-n_e\gamma_e f)\). This subtraction uses atoms actually present in the upper list, not a lower bound on the actual density at that plaquette. The full physical list through a retained link includes the six-cycle. At fixed links \(n_e=0\). This use of two separate cube counts follows `library/gap-walk85b-repair-astra62.md` lines 67–92 and 125–141.

Here are details of the geometric charge. Set \(w_e=h+\gamma_e f\), and denote its two values by \(w_s,w_u\). The combined saving
\[
 J=hL(E)+f\sum_{e\in E}\gamma_e n_e
\]
is the sum over cubes of \(w_e\) on \(E\cap C_3'\) except for its first processed link. Write \(n\) for the number of occupied faces of a cube, and \(p_C\) for its number of retained edges shared by two of those faces. If \(n>0\), then \(p_C\le2(n-1)\). For \(n\le4\) use \(\binom n2\), at five remove the four edges of the missing face, and at six observe that exactly three edges have colour 0 by double counting face incidences, of which at most one is a hole. Thus the number of cubes with \(n>0\) is at most \(4F-\sum p_C/2\). At a retained link outside \(D_*\), let \(j\ge2\) be its face degree and \(p_e\) the number of perpendicular occupied face pairs there. It meets \(4j-p_e\) distinct such cubes via those faces. Each pair determines one cube and at most two faces share a cube edge. Also \(p_e\le\binom j2-(j-3)_+\le1+11(j-2)/4\) since six incident faces form three opposite pairs. See `Entrance.cells`. Omitting all positive contributions from \(D_*\) and subtracting at most \(w_u\) for each first link gives
\[
 \begin{split}
 J&\ge\sum_{e\in E\setminus D_*}
   [4j w_e-(w_e-w_u/2)p_e]-4Fw_u\\
  &\ge\sum_{e\in E\setminus D_*}(7w_e+w_u/2)-4Fw_u .
 \end{split}
\]
The second inequality uses \(w_e\ge w_u/2\), equality in the substituted expression at \(j=2\), and positive slope in \(j\).

Put
\[
 s=(1+\rho)C-7w_s-w_u/2,\quad u=2C-15w_u/2,\qquad
 Y=(1/2+2/50)s+u+4w_u .
\]
Both \(s,u>0\). By (6), with **no** padding of the faces at an insertion,
\[
 C|E|+\sum_{e\in E}\alpha_e C-J
 \le s|E_s^o|+u|E_u^o|+4Fw_u+2Cm
 \le YF+s+m/40.                                                    \tag{10}
\]
Here \(2s/50+2C<1/40\) follows even from the looser `Entrance.footprint` inequality using \(u+15w_u/2=2C\). The term \(s\) without a size multiplier occurs only once per whole polymer.

Since \(R < x(1-(Y+d)+(Y+d)^2/2-(Y+d)^3/6)\le xe^{-Y-d}\) by `Entrance.caps` and Taylor's remainder, \(K\ge F\) traversals pay \(\exp((Y+d)F)\). The insertions have already paid the \(m/40\) loss and their own log weights. Rearrange (10) so each queue step is multiplied by \(\exp(-\alpha_e C+n_e\gamma_e f)\). Its conditional sum over child lists is then at most one. For precision, one may sum only the finite records terminating within a bounded number of steps, eliminate last lists by the conditional inequality and then take the increasing limit. The bounds at each step depend only on the exposed records. Restrictions to valid completions can always be retained until the conditional upper bound is used. This leaves just the seed block and the single \(\exp(s)\) factor. Thus (9) follows from
\[
 e^s(P+\delta)\le(c_0+\delta)/(1-s)<C-b
\]
by `Entrance.rooted`.

Sum (9) over \(e_0\) in the footprint \(E_T\) of a test polymer. Each elementary cube appearing several times needs to be counted only once. Its enlarged term with all the weights is at least \(4R^6\ge h\). Removing the duplicate offers saves \(hL(E_T)\), independently of the child-list savings already taken. This gives the rooted Kotecký–Preiss inequality
\[
 \boxed{\sum_{T':\,E_{T'}\cap E_T\ne\varnothing}
 M(T')\,\exp\{a(T')+b|E_{T'}|+dF_{T'}+m_{\Sigma,T'}/160000\}
 \le a(T).}                                                       \tag{11}
\]
The proof includes complex factors and arbitrary signs. It uses positive upper sums over absolute fixed-colouring integrals. It does not require positivity of individual spin-network evaluations.

### From (11) to the actual torus fold

**PROVED.** Here is the logarithm argument so that its normalization can be checked. Give each factor its own marker. A polymer has the product of its markers, with repetitions possible in powers of the gas. Formally the partition function sums over ordered tuples with the product of pair factors \(1-{\bf1}_{\text{incompatible}}\) divided by the tuple factorial (self-incompatibility excludes repeats). Expand in graphs. Grouping by connected components gives the exponential of the connected-graph series. The signed sum over connected spanning subgraphs of a given incompatibility graph is bounded in modulus by its number of spanning trees. To see this, put a strict edge order and group subgraphs by their Kruskal tree. For a tree the optional edges are exactly those later than all edges on the corresponding tree path, since Kruskal rejects precisely those already closing a path. Each interval contributes zero or the tree sign. The singleton has coefficient one.

Use enlarged absolute activities \(M(T')\exp(b|E_{T'}|+dF_{T'}+m_{\Sigma,T'}/160000)\). With one root polymer fixed and its own activity omitted, the sum of the rooted tree series is at most \(e^{a(T)}\). Induct on tree height, decomposing into children at the root. The exponential series of their sums is bounded by \(e^{a(T)}\) by (11). The factorials follow by distributing labels among unordered branches with distinct vertex indices. Letting the height increase proves the bound. Rooting each nonempty term at least once and applying (9), summed over at most \(4V\) links, now proves absolute summability with weight \(\exp((4N_p+M)/160000)\) and bound \(4CV\). The graph-series exponential equals the partition function, first near zero by its Taylor expansion, then throughout the unit polydisc by absolute convergence and continuity (or by scaling every marker together). This proves nonvanishing there and specifies the logarithm. It also proves the bound for its actual multivariate coefficients after all cancellations. These coefficients are independent of the forest, since the finite partition polynomial itself is independent of the forest.

For (4) let \(W=4N_p+M\). A nonzero log monomial has connected physical union by shared links of the factors, including the full connected carriers. If it split into disjoint link sets, setting all other markers to zero would give independent Haar integrals and an additive log, forbidding that coefficient. Its union is a connected lattice graph with at most \(W\) edges. For the covering \((2D)^4\to D^4\) a monomial with \(W<D\) lifts in sixteen ways, with coefficient unchanged. Indeed a spanning tree lifts uniquely given any one vertex lift, and each remaining edge is consistent since each fundamental cycle has length at most \(W\) and winding requires at least \(D\) steps. Conversely a connected union upstairs with \(W<D\) projects injectively on vertices since any collision would give a path of length at least \(D\) between the colliding vertices. All its labels therefore project without creating new intersections. Equality of coefficients follows by restricting to the appearing labels, where the two polynomials are identical by renaming Haar variables. This uses neither a comparison of two vacuum projections nor a choice of one gauge on both tori.

The compatibility condition on extra factors here means exactly that each individual carrier of size below \(D\) downstairs has its sixteen transported copies upstairs with the same functions, and all such small carriers upstairs arise this way, including label multiplicities. A translated copy of a connected small carrier cannot equal itself under a nonidentity deck transformation, by the injectivity just proved. Plaquette heads agree under projection. Larger factors need only (2)–(3). For additional extracted scalars their logarithmic fold must be added explicitly. The elementary factors \(e^{-\beta} 2I_1(\beta)/\beta\) per geometric plaquette (with continuous value at zero) of the original Wilson integral cancel exactly. Hence the only loss for the bare integral is the two tails
\[
 (16\cdot4C D^4+4C(2D)^4)e^{-D/160000}.
\]
This proves (4), since the expression decreases beyond \(10^9\) and \(e^{6250}>2^{6250}\), see `Entrance.fold`. In physical terms no cost proportional to the area of a cut was inserted. Cancellation is exact before estimating large clusters.

The same proof applies with absolutely summable lists by truncation if there is a common envelope (3) and small labels can be truncated together. All finite-volume statements in this note need only finite lists.

### What this would buy on SA

**PROVED implication.** For example take \(r=10^9\) and split \(D=rL^k\) into blocks of linear size \(L^k\) in the fine lattice. The corresponding coarse sides are \(r,2r\). If at infinitely many of the admissible \(k\) the two full partition functions factor as \(Z_\beta(n^4)=c_n\,{\cal Z}_{n/L^k}\), \(n=D,2D\), with positive compatible integrals as above (positive factors along the interpolation suffice) and
\[
 16\log c_D-\log c_{2D}\le 1/200 ,
                                                                    \tag{12}
\]
then the actual SA seed holds at that \(r\), by addition of logs and (4). An error bounded in modulus by \(1/10000\) in each log is harmless by `Entrance.fold`. Smaller blocks dividing \(L^k\) are allowed with the same coarse comparison. This is a sufficient use of a terminal action. The scalar condition is essential. In particular one cannot divide by each torus's own partition function before making this comparison. Condition (12) can carry the entire open problem.

**CITED scope.** `lean/gapchain/GapChain/Stage0.lean` lines 150–152 fix \(\beta_k=(\mathrm{renormalizedBareCoupling}(L,M,k,g_0))^{-2}\). Its lines 298–333 give the witness quantifiers and the scaling clause. I use the scaling in the brief on the cuts where it holds. Along these cuts
\[
 D=r\exp\big((3\pi^2/11+o(1))\beta_k\big).
\]
For (1) and the closed-walk estimates the side has no upper limit in the stated even geometry, but the fugacity is fixed. For (2)–(11) there is also no upper limit in lattice spacings at the indicated head, including bare \(0.8165\). At \(\beta_k\to\infty\) they give **no** eventual admissible bare side. A fine-torus application of (12) would use all multiplicities, all momenta, and all eight electric sectors. No phase selection or continuum field reconstruction enters (4). I have obtained no gap for the selected scalar, any October or November fields, or all simple groups.

## A different estimate at the actual running coupling

The next argument does not assume (12). It gives a local finite-rank approximation with a quantitative error on the **absolute logarithms** of the partition functions. It will still leave an extensive number of states.

**PROVED below.** Let \(\beta\to\infty\), put \(\ell=\lceil\beta^2\rceil\), let \(q\asymp\beta^5\) be an integer, and put \(v=q^3\). Tile a periodic spatial triple of volume \(N\) by \(b_*=N/v\) cubes of side \(q\), with at least two cubes in each direction. Assign a positive link to the cube of its initial site. Thus each cube carries \(3v\) link variables, including a layer of outgoing links. Let \(T\) be the actual positive Wilson transfer matrix, on the gauge invariant space with **no electric-sector restriction**, using unnormalized weights. For all sufficiently large \(\beta\) there is an orthogonal projection \(P\) which before gauge restriction is a tensor product of copies of the **same** local projection \(P_q\), with
\[
 \log\operatorname{rank} P_q\le C_\sigma v\beta^{-\sigma},
       \qquad 0<\sigma<1/16 .                                      \tag{13}
\]
The projection is specified using only the Wilson action in one cube, \(q,\beta\), and a polynomial space on its boundary. It commutes with gauge averaging and with representatives of all three spatial centre flips. For every integer \(t\ge\ell+1\), writing \(Z_t=\operatorname{Tr}T^t\),
\[
 \frac{\operatorname{Tr}((1-P)T^t)}{Z_t}\le
 \varepsilon_N=b_* e^{-\beta v},\qquad
 1-t\varepsilon_N\le
 \frac{\operatorname{Tr}(PTP)^t}{Z_t}\le 1.                         \tag{14}
\]
Here and below the power under a trace applies to the operator. There are no fitted bulk constants. Even the one-step compressed operator is the same at the two times. I also give an operator bound independent of the thermal counting argument.

**Credit and comparison.** The short-time density estimate used to price local low spectra is the argument of `library/gap-solve5-astra62.md` §14, lines 423–458, checked in `library/gap-solve5-check-opus.md` lines 65–142. That argument credits Chatterjee for the weak-coupling free-energy method. I give the details needed for these different spatial sizes below. The outside thread at `8e6059353` uses a global total-degree restriction in the tree complement, `research/mass-gap/ym4d-20261215/followup/heat19.md` lines 20–59 and 61–101, especially (H19.7)–(H19.8). Its two-step neutral estimate addresses small **absolute excess** errors with log rank price of order \(N\log\beta\). Here the price in (13) is sublinear per volume in the sense \(\log\operatorname{rank} P=o(N)\). The error in (14) is **relative** to the full trace. An unbounded excited trace could make the absolute excess error large. A low spectral cutoff on the whole torus chosen after solving its eigenproblem would not give the local assertion.

### Transfer, local box and boundary action

**PROVED.** For \(U\in SU(2)\) put \(a(U)=1-\tfrac12\operatorname{Re\,tr}U\in[0,2]\). On the raw link space with Haar probability let \(K\) have kernel \(\prod_e e^{-\beta a(x_e y_e^{-1})}\), and let \(M(x)=\exp(-\tfrac\beta2\sum_{p\ {\rm spatial}}a(x_p))\). Write \(S=MKM\) and \(G\) for averaging over all site gauges. Then \(S\) commutes with \(G\), and \(T\) is its restriction to \(G=1\). In \(\operatorname{Tr}GS^t\) a final-site average supplies the closing temporal links. Equivalently insert \(G\) at every step, since \(G^2=G\). Each \(K\) then supplies the temporal plaquettes and the two half weights give each spatial plaquette once. This proves the trace identity with Haar probability and no extra factor. The coefficients derived above are nonnegative for \(\beta>0\), so each link convolution is positive semidefinite by the matrix coefficient identity for \(\chi_j(x y^{-1})\). Their absolutely summable diagonal series gives trace class, preserved by multiplication on both sides. All these kernels are continuous and strictly positive pointwise. A top eigenvector can be taken nonnegative by the Rayleigh quotient with absolute values, hence strictly positive by the kernel formula. Every real top vector has one sign by strict positivity of the kernel in that same argument, hence the top is simple. Commuting group actions preserve its positive normalization. In particular the raw and physical tops coincide.

In one cube delete every spatial plaquette not wholly internal to its open vertex box. Its outgoing links are retained in \(K\), with no local magnetic weight. Call this raw one-cube transfer \(A_0\). Average gauges only at the strictly interior sites of the cube by \(H\). Let \(A=A_0|_{H=1}\), with kernel \(H A_0\) when extended by zero, and \(\lambda=\|A\|=\|A_0\|>0\). Write \(A_{\rm ext}\) for the analogous raw transfer on all remaining links keeping all spatial faces wholly exterior in the link partition. More precisely the retained faces of the two factors are the internal faces of the chosen cube and all faces using no links of the chosen cube. Then
\[
 S=W(A_0\otimes A_{\rm ext})W,\qquad
 W=\exp\!\left(-\tfrac\beta2\sum_{p\ {\rm omitted}}a(x_p)\right),
 \qquad e^{-B}\le W\le1,\quad B=C_0\beta q^2 .                    \tag{15}
\]
There are \(O(q^2)\) omitted faces. Any such face touching a link of the cube has vertices on its boundary or outside it, since a plaquette through a strictly interior site lies in the cube. The inside links on these faces belong to the list of outgoing links and links tangent to a boundary face, with \(O(q^2)\) elements. In particular \(H\) commutes with every possible multiplier in (15) for fixed exterior. The same conclusion holds for polynomials in the real quaternion coordinates of this link list. No temporal plaquette has been cut in (15). This factorization is on the raw transfer, before imposing the final temporal gauge average.

As a real function on the links, the kernel of \(H A_0\) lies between \(e^{-C_1\beta v}\) and 1, since there are \(O(v)\) factors with action at most two. Thus \(e^{-C_1\beta v}\le\lambda\le1\), using the constant trial function and the probability measure. For all \(j\ge2\),
\[
 \inf_{x,y} A^j(x,y)\ge e^{-C_2\beta v}\lambda^j,\qquad
 \sup_y\|A(\cdot,y)\|_2\le e^{C_2\beta v}\lambda .                 \tag{16}
\]
For the first bound peel off two kernels and integrate the middle against constants. If \(\phi\ge0\) is the normalized leading eigenfunction, this integral is at least \(\lambda^{j-2}\langle1,\phi\rangle^2\) by positivity of the spectrum. Since \(\|\phi\|_\infty\le1/\lambda\), its integral is at least \(\lambda\). This proves (16). These expensive endpoint estimates will be used only a bounded number of times.

### Price of the local spectral space

**PROVED using the short-time argument credited above.** Fix \(0<\sigma<1/16\), choose \(4\sigma/3<\gamma<1/12\), put \(h_0=\lceil\beta^\gamma\rceil\) and
\(m=\lfloor(h_0/\log(2+\beta))^{1/4}\rfloor\).
For the local operator,
\[
 \log\operatorname{Tr}(A/\lambda)^m
       \le C_\sigma v\beta^{-\sigma}.                             \tag{17}
\]
Here is a derivation with the boundary gauge choice and spatial size made explicit.

First replace the open cube by a periodic \(q^3\) cube, connecting the outgoing links to the opposite face. Only \(O(q^2)\) spatial plaquettes change. At interior sites the gauge action on all variables remains the same. Consequently in the positive integral for the \(m\)-th trace with an \(H\) insertion there is a loss at most \(e^{O(m\beta q^2)}\) in going back to the open cube. The open raw top is at least the periodic raw top by testing on the positive periodic top vector and using the pointwise kernel ordering. Both tops are invariant under their own full gauges. On the periodic cube replace \(H\) in the trace by all-site averaging. Even pointwise in the other variables this costs a ratio at most \(e^{O(\beta q^2)}\) since the newly varied closing temporal links have bounded incidence. If \(Z_s^{\rm per}\) is the periodic partition integral, its normalized log trace at \(m\) is bounded by \(2\log Z_m^{\rm per}-\log Z_{2m}^{\rm per}\) because the normalized eigenvalues lie in \([0,1]\). These boundary log costs divided by \(v\) are \(O(m\beta/q)\).

For completeness here are the small-box comparison and the uniformity in \(q\). Partition the spatial axes into lengths \(h_0,h_0+1\), possible since \(q\ge h_0^2\) eventually by distributing the remainder among the intervals. Use the resulting open boxes \(B'\), keeping time periodic at \(s=m,2m\). Denote \(h_0\) temporarily by \(h'\). On each time slice of a box choose the tree from its zero corner that changes coordinates successively in order \(1,2,3\). Fix it by Haar gauge, and fix the time links at the corner except for the last holonomy \(g\). These form a tree, with the unfixed links still independent Haar under the reference measure. At fixed \(g\) the box integral is no larger than at 1. Undoing the spatial tree gauge expresses it as the trace of a positive transfer power on functions invariant under gauges fixing the corner, with the corner rotation \(g\) inserted. Indeed all noncorner time links implement this based gauge average at every step. The rotation commutes with the transfer and normalizes the based gauges, so its trace in modulus is at most the trace at 1 by the spectral decomposition. Dropping all interbox plaquettes for the upper bound is valid since their factors are at most one.

Let \({\cal G}_{B',s}\) be the Gaussian integral at \(g=1\) on all free links in this gauge, with measure \((2\pi^2)^{-1}d^3X\) per link and exponent \(-\beta\|dX\|^2/2\) for the linear plaquette curl \(d\). Uniformly in these boxes,
\[
 \begin{split}
 \log Z_m^{\rm per}
     &\le\sum_{B'}\log{\cal G}_{B',m}+O(vm/h'),\\
 \log Z_{2m}^{\rm per}
     &\ge\sum_{B'}\log{\cal G}_{B',2m}
                -O(vm\log(2+\beta)/h').                           \tag{18}
 \end{split}
\]
To verify the chart estimate, write \(A_{\rm face}=\sum_p a(U_p)\) in one open box. Every free spatial link closes against the tree by at most \(O(h')\) plaquettes. Explicitly for an edge of direction \(i\), slide it towards the plane \(x_3=0\) if \(i<3\), then towards \(x_2=0\) if \(i=1\). Both transverse sides of each successive plaquette are tree links, and the final edge is in the tree. For a temporal link use the spatial tree path to the corner on both time slices, valid across the wrap at \(g=1\). Each chain has distinct faces. The triangle inequality for unit quaternions and \(2a(U)=|1-U|^2\) give
\(\max_e |1-U_e|^2\le C h' A_{\rm face}\).
Linearizing and summing over \(O((h')^4)\) edges gives
\(c(h')^{-5}I\le d^*d\le C I\), the upper bound by incidence. Both bounds hold on principal restrictions.

In exponential coordinates of radius \((h')^{-7/2}\) per link, the vector of plaquette differences from 1 differs from its linear term in Euclidean norm by at most \(C(h')^{-7/2}\|X\|\), by Taylor expansion of a product of four exponentials and bounded incidence. This is at most \(C(h')^{-1}\|dX\|\). The Haar volume relative to the constant density has log error \(O((h')^{-7})\) per link by the sine Jacobian. Outside the chart the Wilson integral costs at most \(\exp(-c\beta/(h')^8)\), negligible compared with the Gaussian lower bound \(\exp(-C(h')^4\log\beta)\) since \(\gamma<1/12\). The probability of leaving the chart in the Gaussian is \(O((h')^4 e^{-c\beta/(h')^{12}})\) by its covariance bound and the one-variable Gaussian tail. These estimates give \(O(s(h')^3/h')\) log error by scaling the Gaussian precision by \(1+O(1/h')\). They apply also with coordinates pinned to zero and \(\beta\) changed by a factor \(1+O(\beta^{-1/4})\). This proves the first inequality of (18).

For the second fix the same forest in the full torus. Restrict each joining spatial link, each free tangential boundary link, all free boundary time links and the residual \(g\)'s to distance \(\beta^{-1}\) of 1, at log cost \(O(s(h')^2\log\beta)\) per box by the Haar ball volume. Each crossing plaquette now has all factors near 1 or fixed. For the internal plaquettes compare to setting restricted variables exactly to 1. Each affected difference changes by \(O(\beta^{-1})\), so squaring with relative tolerance \(\beta^{-1/4}\) costs \(O(1)\) extra in the exponent per affected plaquette. The increased precision costs \(O(s(h')^3\beta^{-1/4})\) in the Gaussian log. Deleting the restricted coordinates in that Gaussian costs at most \(O(\log\beta)\) per coordinate because the Schur complement of \(d^*d\) has spectrum between the same two bounds (invert a principal submatrix of the inverse). This proves (18).

Finally the scalar factors per time slice cancel in \(2\log{\cal G}_{B',m}-\log{\cal G}_{B',2m}\). To see the remaining determinant, in one colour the kinetic quadratic form is \(\sum_t\|x_{t+1}-x_t-\nabla\phi_t\|^2\) for spatial edge fields \(x_t\) in tree gauge and based temporal fields \(\phi_t\). Integration over \(\phi_t\) projects the differences onto \(\ker\nabla^*\). Projection of tree-fixed \(x_t\) onto this space is bijective since subtraction of a unique based gradient fixes the tree, and the spatial curl is unchanged. Each transverse spatial curl-square eigenvalue \(\lambda'>0\) gives \(2\cosh\omega=2+\lambda'\) and time determinant \(e^{s\omega}(1-e^{-s\omega})^2\) by multiplying \(2\cosh\omega-2\cos(2\pi j/s)\). Its contribution per colour is \(\log((1+e^{-m\omega})/(1-e^{-m\omega}))\).

For an upper bound include the full edge Laplacian, adding \(\nabla\nabla^*\) to curl-square. The mixed differences cancel by expansion. In direction \(i\) this is the sum of the path edge Laplacian in \(i\) and vertex Laplacians in the other axes. On a length-\(a'\) path the cosine vectors \(\cos(\pi j(x+1/2)/a')\) have eigenvalues \(4\sin^2(\pi j/(2a'))\), by substitution including the endpoints. Their nonzero gradients give the edge modes. The product modes thus have \(\omega\ge c|\mathbf j|_\infty/h'\) with \(|\mathbf j|_\infty\ge1\). Sum the log by its positive odd exponential series. There are \(O(r'^2)\) modes at radius \(r'\) and \(\sum_{r'\ge1}r'^2 e^{-u r'}\le C u^{-3}\) by twice differentiating the geometric series. This gives \(O((h'/m)^3)\) per box including the three colours. Dividing the two inequalities of (18) in the required log combination by \(v\), the bound for (17) per site is
\[
 O\left(m^{-3}+m\log(2+\beta)/h'+m\beta/q\right)=O_\sigma(\beta^{-\sigma}).
\]
This is a weak-coupling **short-time** comparison. The Gaussian determinant does not approximate the thermal trace at physical time in this proof.

### Keeping the boundary histories

**PROVED.** Put \(E=v/\sqrt{\beta}\) in lattice one-step energy units and let \(L_q\) be the spectral subspace of \(A\) for eigenvalues \(\ge\lambda e^{-E}\). By (17),
\[
 \log\dim L_q\le m E+C_\sigma v\beta^{-\sigma}
       \le C'_\sigma v\beta^{-\sigma}.                            \tag{19}
\]
Define \({\cal M}\) to be the space of polynomial multipliers on the inside boundary link list in (15) of degree at most \(4p_*\) in total, where \(p_*=\lceil(\beta v)^2\rceil\). It has dimension at most \((4p_*+1)^{C q^2}\) by counting powers of the real coordinates. Define \(P_q\) to project onto the span
\[
 {\cal V}_q=\operatorname{span}
 \{M_0 A M_1 A\cdots A M_j f:
        0\le j<\ell,\quad M_i\in{\cal M},\quad f\in L_q\}.          \tag{20}
\]
There are \(j\) copies of \(A\) before \(f\). This definition takes no data from the large box. The rank is at most
\(\dim L_q\,\ell(\dim{\cal M})^\ell\).
The extra log rank per site is \(O(\log\ell/v+\ell\log(\beta v)/q)\), proving (13).

Every vector in (20) is invariant under the strictly interior gauges. The open operator \(A_0\) commutes with all cube vertex rotations and with independent rotations of the far endpoints of the outgoing links, by bi-invariance of the kinetic kernel and absence of outgoing magnetic terms. They normalize the interior gauge group, so preserve \(A,L_q\). Their coordinate maps on the boundary are real linear and preserve \({\cal M}\) under conjugation. They therefore preserve (20). The same applies to signs on any outgoing links, which include representatives of the centre flips across the global seams of the tiling. Thus the product projection \(P\) commutes with \(G\) and with these flips. Translation by one link need not preserve the tiling. No momentum selection is made.

For any fixed exterior variables replace each of \(W,W^2\) by the Taylor polynomial of its exponential through order \(p_*\) in the exponent. The exponent has degree at most four in the inside boundary coordinates. The multipliers belong to \({\cal M}\), uniformly for every exterior. The relative error is at most \(e^{4B}(2B)^{p_*+1}/(p_*+1)!\). This follows from the exponential series and \(W^2\ge e^{-2B}\). By \(\log j!\ge j\log j-j\) from integration, this error, even after multiplication of \(\ell+1\) such factors, is \(\le e^{-(\beta v)^{3/2}}\) for large \(\beta\). The polynomials then have modulus at most two. The error for the product kernel with unrestricted intermediate states is bounded pointwise by this relative error, since all kernels between the exact multipliers are nonnegative. Only **after** this comparison do we split into spectral parts, which may have signed kernels.

### The conditional trace estimate

**PROVED.** Work first at one chosen cube. In \(\operatorname{Tr}G S^t\) write the gauge average as a closing rotation on the last step, and insert \(Q_q=H-P_q\) at time zero, tensored with the exterior identity. This gives exactly the trace with \(1-P_q\) on physical states since \(HG=G\). Fix all exterior variables, the closing rotation and the cube configuration \(y\) at time \(\ell\). The forward kernel from the time-zero cube configuration \(x\) to \(y\), after integrating the intermediate inside links and removing exterior-only factors, is
\[
 F_y(x)=[W_0 A_0 W_1^2 A_0\cdots W_{\ell-1}^2 A_0 W_\ell](x,y).
\]
Time subscripts mean that the exterior has been fixed separately at each slice. The rest of the circle supplies a positive function \(J_y(x)\). It has at least one transfer step, possibly with the closing rotation. The conditional denominator is \(\int J_y F_y\) and the numerator is \(\int J_y Q_q F_y\). This disintegration follows by integrating the product kernels, equivalently by the trace of two Hilbert–Schmidt arcs with a bounded insertion. In particular the insertion does not fix or discard any exterior charge. Dependence of the return arc on its last endpoint \(x\) is through \(O(v)\) Wilson factors incident there. Comparing them before integrating the remaining variables gives
\[
 \sup_x J_y(x)\le e^{C_3\beta v}\inf_x J_y(x).
\]
This remains true at any fixed closing rotation since it acts by separate left and right rotations on each link. The constants are independent of the length of the return arc.

Let \(F_y^H=H F_y\). Commutation and idempotence replace **every** \(A_0\) in this kernel by the extended \(A\). Furthermore \(\int F_y=\int F_y^H\), and \(Q_qF_y=(1-P_q)F_y^H\). By (15)–(16),
\[
 \inf_x F_y^H(x)\ge e^{-2B\ell-C_2\beta v}\lambda^\ell,
 \qquad \|F_y^H\|_2\le e^{C_2\beta v}\lambda^\ell .                \tag{21}
\]
The upper bound uses the norm of the last kernel column and operator norms to its left.

Use the polynomial replacement above on this forward arc. Decompose \(A=A_{\rm lo}+A_{\rm hi}\) at \(L_q\), so \(\|A_{\rm hi}\|\le\lambda e^{-E}\). In the product, every term with at least one low factor has output in (20) **after grouping by the rightmost low factor**. Indeed the operators to its left sum back to unrestricted \(A\)'s. This works also for the last column because \(A_{\rm lo}(\cdot,y)\in L_q\). For the all-high product the last column has norm at most \(\|A(\cdot,y)\|_2\) by orthogonal projection. The other \(\ell-1\) factors give the energy saving. Thus
\[
 \|Q_q F_y\|_2
 \le \left[e^{-(\beta v)^{3/2}}+
             2^{\ell+1}e^{-E(\ell-1)}\right]e^{C_2\beta v}\lambda^\ell .
\]
Divide the Cauchy–Schwarz upper bound for the conditional numerator by \(\inf J_y\int F_y^H\), using (21). Uniformly in all conditioning data,
\[
 \frac{|\int J_y Q_q F_y|}{\int J_y F_y}
 \le e^{2B\ell+(2C_2+C_3)\beta v}
      \left[e^{-(\beta v)^{3/2}}+2^{\ell+1}e^{-E(\ell-1)}\right]
 \le e^{-\beta v}.                                                 \tag{22}
\]
Indeed \(B\ell/(\beta v)=O(\ell/q)=o(1)\), while \(E(\ell-1)/(\beta v)\to\infty\). This is the seam accounting. Paying \(B t\) would destroy the argument on the physical tori. All discarded exterior-only factors are positive and identical on the two sides. Integrate (22), then use the commuting cube projections and \(1-P\le\sum_{\rm cubes}(1-P_q)\) to get the first part of (14).

For the second part let \(\lambda_i,\psi_i\) be the physical eigenpairs of \(T\), repeated with multiplicity. The nonzero spectra of \(PTP\) and \(T^{1/2}PT^{1/2}\) agree by the two products of \(PT^{1/2}\) and its adjoint. The latter operator lies between 0 and \(T\), giving the upper trace bound by the min-max principle. By scalar convexity in each vector's spectral measure, its trace of the \(t\)-th power is at least
\[
 \sum_i\lambda_i^t\langle\psi_i,P\psi_i\rangle^t
 \ge Z_t-t\operatorname{Tr}((1-P)T^t).
\]
This proves (14) including the price of **all** intermediate projections. In the limit \(t\to\infty\) the first estimate gives \(\langle\psi_0,P\psi_0\rangle\ge1-\varepsilon_N\) for the unique positive vacuum at this fixed finite lattice. Testing \(T^{1/2}PT^{1/2}\) on it gives the same lower ratio for the compressed top. No simplicity of the compressed top is assumed.

### Operator test and multiplicities

**PROVED separately from the conditional trace argument.** The same subspace works simultaneously on low-energy vectors, whether or not the partition integral is saturated by them. In raw operator norm,
\[
 \|(H-P_q) S^\ell\|\le e^{-\beta v}\|S\|^\ell .
                                                                    \tag{23}
\]
To see this, use (15) before integrating the exterior. With \(H\) inserted, the product uses \(A\otimes A_{\rm ext}\). Replacing the boundary exponentials by their polynomials costs at most \(e^{-(\beta v)^{3/2}}\|S\|^\ell\) in norm by domination of the kernel by that constant times \(H S^\ell\) (apply it to absolute values of vectors). Each polynomial is a finite sum of inside multipliers from \({\cal M}\) tensored with exterior multipliers. Grouping by the rightmost low factor as before shows that only the all-high product can survive the projection. Its norm is at most
\(2^{\ell+1}e^{-E\ell}(\lambda\|A_{\rm ext}\|)^\ell\).
Testing \(S\) on the product of the two positive leading vectors gives \(\|S\|\ge e^{-2B}\lambda\|A_{\rm ext}\|\), so (23) follows. The \(H\) in the kernel comparison acts on the chosen cube only.

Fix any \(\tau\ge0\). For any unit vector \(f\) in the physical spectral subspace \([\|T\|e^{-\tau},\|T\|]\), write \(f=T^\ell g\) there, with \(\|g\|\le\|T\|^{-\ell}e^{\tau\ell}\). Squaring (23) and summing over cubes gives
\[
 \|(1-P) f\|^2\le b_*e^{-2\beta v+2\tau\ell}=:\delta_\tau .
\]
For every physical eigenvalue \(\lambda_i\ge\|T\|e^{-\tau}\), the correspondingly ordered eigenvalue \(\widehat\lambda_i\) of \(PTP\), padded with zeros, satisfies
\[
 (1-\delta_\tau)\lambda_i\le\widehat\lambda_i\le\lambda_i .
\]
Apply min-max to \(T^{1/2}PT^{1/2}\) using the span down through index \(i\). The image under \(T^{1/2}\) remains in the indicated spectral subspace. The proof works within each of the eight electric sectors since \(P\) commutes with their projections. The estimate also applies to arbitrary superpositions in degenerate spaces. In particular the compression cannot silently erase a second near-vacuum. This test alone would not bound the thermal tail with its full multiplicity, which is why (22) is needed.

### Physical sides and the remaining scalar inequality

**PROVED.** Take the SA data fixed above, \(r=10^9\) for definiteness, or any fixed positive integer \(r\). For all late \(k\) on the stated scaling trajectory take
\[
 D=r L^k,\quad \beta=\beta_k,\quad q=L^{\lceil5\log_L\beta\rceil},
 \quad z=D^4 q^{-3}e^{-\beta q^3}.
\]
Then \(q\asymp\beta^5\) with constants depending only on the fixed \(L>1\), \(q\mid D\), \(D\ge2q\), \(D\ge\ell+1\), \(16z<1\). Use the actual matrix (20) on each spatial cube of side \(D,2D\), and let
\[
 \widehat Z_n=\operatorname{Tr}[(P T_{n^3}P)^n],\qquad
 \widehat\Phi_2=16\log\widehat Z_D-\log\widehat Z_{2D}.
\]
Both traces here are on physical states. There is no extra scalar on either torus. From (14) separately on the two tori,
\[
 \boxed{\quad \log(1-16z)\ \le\ \Phi_2(D;\beta)-\widehat\Phi_2
          \ \le\ -16\log(1-z).\quad}                              \tag{24}
\]
This is an additive approximation to the full fold even if its value diverges. For general \(D\) divisible by \(q\), the same nonvacuous comparison works up to \(D<(q^3 e^{\beta q^3}/16)^{1/4}\), subject to the two lower size bounds. This includes the SA scale \(r\exp((3\pi^2/11+o(1))\beta)\) by a wide margin. In (13), (15)–(23) there is no upper limit on the outer side, with the displayed volume losses when summing local estimates. The short times in (17)–(18) are auxiliary, of order \((\beta^\gamma/\log\beta)^{1/4}\). They do not have physical length. The estimates also apply on the four aligned rectangular triples in the question with \(N\) set to the actual spatial volume. No SA input about limit fields, perturbative matching or a weak renormalized trajectory is used by (13)–(24).

**OPEN.** A sufficient remaining step on this route is
\[
     \widehat\Phi_2\le 1/100+16\log(1-z)                           \tag{25}
\]
at one fixed \(r\) along infinitely many compatible \(k\). This gives the requested seed by (24). Conversely the seed entails \(\widehat\Phi_2\le1/100-\log(1-16z)\) there. Thus (25) has essentially the original difficulty, with the indicated vanishing difference in constants. I do not assert equivalence exactly at equality of the thresholds. The proved input is the **local** restriction and error estimate, not an estimate making (25) small. In particular (13) still allows \(\exp(C_\sigma D^3\beta^{-\sigma})\) states. Dividing by the leading eigenvalue and simply counting these states gives no usable threshold.

## Strengthening the local state count by changing the gauge

The elementary proof of (17) is convenient for checking (24). There is room to improve its exponent. There is a stronger existing comparison. **CITED** `library/gap-solve6-astra62.md` lines 27–107, in particular (2)–(6), uses a penalized tree gauge with rectangle estimates to reach a short-time log trace density \(O(\beta^{-3/16}\log^{9/8}(2+\beta))\). See `library/gap-solve6-check-opus.md` lines 37–155. I use its rectangle argument and change the spatial gauge and the Gaussian comparison. The argument below proves the bound for any exponent \(\sigma<9/32\) in (13). It does not change (20) or any error in (22)–(24).

### Interpolating frames on the spatial slice

**PROVED.** For the periodic homogeneous Wilson law on a spatial \(n^3\) cube with \(n\ge\beta\), at any time circumference \(s\ge3\), one has on each slice, for each \(\xi>0\),
\[
 \frac{1}{n^3}\mathbb E
  \min_{g}\sum_{e=(x,y)\ {\rm spatial}}
       {\rm dist}(1,g_x^{-1}U_e g_y)^2
        \le C_\xi\beta^{-1+\xi}.                                  \tag{26}
\]
Distance is the angle on the unit quaternion sphere. This statement applies also at the actual physical sizes and times. All spatial links in the positive directions are counted once. The minimization can be done separately on each slice.

Here are the probabilistic inputs, with proofs. Write \(d_c(u)=|1-u|\) for the Euclidean chord. For each individual plaquette,
\[
 \mathbb E\exp(\beta d_c(U_p)^2/4)\le C .                            \tag{27}
\]
Rotate one of its axes into time. Halving just that electric coupling replaces one link convolution in one step by the one at \(\beta/2\). After division by their separate scalar integrals these convolutions are increasing in the positive operator order. In fact the eigenvalue on spin \(j/2\) is \(I_{j+1}(\beta)/I_1(\beta)\) by the earlier coefficient calculation and Schur orthogonality. Each consecutive ratio \(I_{h+1}/I_h\), \(h\ge1\), increases since it is the tilted mean under \((1-u^2)^{h-1/2}\,du\) on \([-1,1]\). The moment generating function is proportional to \(A_h\) by the same even-moment integration used above. The unnormalized scalar ratio is bounded since the Haar angle integral of \(e^{-\beta(1-\cos\theta)}\) is comparable to \(\beta^{-3/2}\) by quadratic comparison near zero and exponential decay away from zero. Sandwich the ordered operators with the spatial halves, restrict by \(G\), and take the trace against the remaining positive homogeneous power. This proves (27) without a volume factor.

A spatial rectangle of lengths \(a',b'<n\) obeys
\[
   \mathbb E\, d_c(U_{\partial(a'\times b')})^2
         \le C a'b'/\beta .                                        \tag{28}
\]
Here are details of the reflection positivity step. Rotate the first side to time and let \(V\) be multiplication by the transverse transporter of length \(b'\), from scalar physical functions into matrix functions with the corresponding endpoint gauge transformation law. Equip the matrices with squared norm \(\tfrac12\operatorname{tr} X^*X\), making \(V\) an isometry. The raw transfer tensored with the identity on matrices preserves this covariant subspace by gauge commutation. With eigenvalues \(\lambda_i,\nu_j\) of physical and covariant restrictions, respectively, the expected normalized rectangle trace at length \(a'\) is
\[
 \frac{\sum_{ij}\lambda_i^{\,n-a'}\nu_j^{\,a'}|V_{ji}|^2}
      {\sum_i\lambda_i^n}.
\]
Indeed keep the temporal gauge rotations only on the closing step of the complementary arc. Along the observed arc the two spatial transporters give the matrix inner product at the two ends, with the longitudinal links set to 1 by the temporal gauges. The remaining integration is the physical trace of \(S^{n-a'}V^*(S\otimes1)^{a'}V\) on gauge invariants. At length zero the weights sum to one. Ignoring zero \(\lambda_i\) for \(a'<n\), Jensen bounds the moment of \(\nu_j/\lambda_i\) below by the first moment to power \(a'\). Repeat in the other direction at width one. By (27) the one-plaquette mean is at least \(1-C/\beta\). Bernoulli's inequality now proves (28). No assumption on factorization of rectangles was made.

I describe the interpolation explicitly because cancellation in a quaternion average can invalidate a normalized interpolation. Fix a large integer \(K\) independent of \(\beta\). Start with a spatial grid of step about \(K^J\), where \(J=\lfloor\log_K\sqrt\beta\rfloor\), refining in \(J\) stages to the actual grid. At level \(j\) take the first \(\lfloor n/K^j\rfloor-1\) intervals of length \(K^j\) and the last of length in \([K^j,2K^j)\). These partitions are nested, each parent having between \(K\) and \(2K\) children.

Assign arbitrary unit frames to the coarsest vertices. At any stage let \(e_j\) be the maximum expected squared chord between frames at the two ends of a straight grid bond after parallel transport along that bond. At the start \(e_J\le4\). I claim
\[
 e_{j-1}\le C_* K^{-2}e_j+C_K K^{2j}/\beta ,                       \tag{29}
\]
with \(C_*\) independent of \(K,j,\beta,n,s\). Expectations include the auxiliary randomness in the following construction.

In a parent cell extend each corner frame to each new grid vertex by straight coordinate segments in axis order, transporting along the path from the corner. Only corners on a common face have nonzero multilinear weight on that face, so these extensions with their weights agree between cells there. Use physical multilinear weights \(w_i(x)\) at the eight corners \(i\). They sum to one and vary by \(O(1/K)\) across each child bond. For a fixed new vertex, any two transported corner frames differ in mean square by at most \(C e_j+C K^{2j}/\beta\), with absolute constants. Indeed first compare along at most three coarse bonds, then commute the coordinate segments of the routes to the vertex. Each swap changes the transporter by a conjugated rectangle, and after sorting, collinear segments combine or cancel. The bounded number of swaps and (28) give the bound by the squared triangle inequality. For two adjacent child vertices, a given corner's transported frames compared across that bond differ in mean square by at most \(C K^{2j}/\beta\), using the same swaps with no coarse frame differences.

Mark a parent cell if at any child vertex two of its transported corner frames differ by more than a small absolute constant, say \(1/4\). Its probability is at most
\(C e_j+C_K K^{2j}/\beta\).
In this bound there must be **no factor growing with \(K\)** on the first term. To verify it, use as a first test the twelve parent bond discrepancies against a sufficiently small fixed threshold. This costs \(C e_j\) once. If these discrepancies all pass, the comparison by coarse bonds contributes at most \(1/8\) at every vertex. Only the rectangle errors then need a union bound over vertices, allowed in the second term.

At every coarse vertex incident to any marked cell add to its frame an independent random vector uniform in a fixed ball of radius \(1/8\) in \(\mathbb R^4\), before transport. Do this conditionally on the original frames and links, with one vector per vertex shared between its incident cells. Use zero perturbation at all other vertices. At \(x\) form the weighted sum \(F(x)\) of the resulting transported vectors and normalize to \(F(x)/|F(x)|\). This replaces even the old vertex frames. In an unmarked cell the sum has norm bounded below by an absolute positive constant by proximity to a unit vector. In a marked cell some weight at \(x\) is at least \(1/8\), and that corner has the independent ball perturbation. Condition on all other perturbations. The sum has bounded density, hence uniformly bounded expectation of \(|F(x)|^{-2}\), by integrating the inverse square over the four-dimensional unit ball and using the probability bound outside. In particular normalization exists almost surely.

For a child bond \(xy\), compare \(F(x)\) to the parallel translate of \(F(y)\). In the part from the differences of weights subtract a common transported **unperturbed** frame, since these differences sum to zero. Its squared norm is bounded by \(C/K^2\) times the sum of the squared unperturbed corner discrepancies at \(x\) and the indicators of perturbations at its corners. The transport part with fixed weights is bounded in squared norm by \(C\) times the sum of squared route discrepancies for the same corners between \(x\) and \(y\). This uses that the norm of a difference of left quaternion multiplications is exactly the chord of their group elements, and the perturbed input has bounded length. Both bounds are **independent of the random vectors' values**. Normalization costs at most \(4/|F(x)|^2\) on the squared difference by the triangle inequality. Average over the perturbations first, then the previous frames and links. Each vertex is incident to a bounded number of cells. The estimates just proved yield (29).

Iteration gives
\[
 e_0\le 4(C_*/K^2)^J+C_K\beta^{-1} K^2
             \sum_{j=1}^{J} C_*^{j-1}.
\]
Take \(K\) so large that \(\log_K\max(C_*,2)<\xi\), absorbing constants and the floor of \(J\). The angle is at most \(\pi/2\) times the chord. Taking the minimum before the expectations proves (26). This construction uses the ambient quaternion space only to produce a comparison frame. The measure in (26) is the original Wilson law.

### Spatial gauge coordinates and their volume

**PROVED.** The following details avoid assuming uniqueness of a minimizing gauge. Put \(N=n^3\), \(V=Ns\). On each slice write \(\nabla f(e)=f_x-f_y\) for \(e=(x,y)\). In this section \(D_0\) is the set of sites at which frame rotations are fixed to 1, either one root or a set of walls. Write \(\nabla_0\) for the gradient on vertex functions zero there, \(L_0=\nabla_0^*\nabla_0\), \(W_0=\ker\nabla_0^*\) on spatial edge fields. Operators here include three real colour coordinates unless said otherwise. Use imaginary quaternions for those coordinates and Euclidean volume in orthonormal bases. Put \(h_c=(2\pi^2)^{-1}\).

Consider the equal-dimensional map
\[
 U_e=g_x\exp X_e\,g_y^{-1},\qquad X\in W_0,\quad |X_e|<\pi,
                  \qquad g|_{D_0}=1.
\]
For fixed spatial gauges use \(g_{t,x}^{-1}U_{t,x;0}g_{t+1,x}\) as the temporal link coordinates, still with Haar measure. The spatial Haar volume under the map, counted with multiplicity, is
\[
 \begin{split}
 &h_c^{\,3N-(N-|D_0|)}(\det L_0)^{1/2}
     \,dX\prod_{x\notin D_0}dg_x\,
      \prod_e(\sin|X_e|/|X_e|)^2\,
      |\det B_X|,\\
 & B_X=L_0^{-1/2}\nabla_0^*\,{\cal D}_X\,L_0^{-1/2},\\
 & ({\cal D}_X f)_e
 =H_e(f_x-f_y)+(f_x+f_y)\times X_e ,                              \tag{30}\\
 & H_e=1\ \text{parallel to }X_e,\qquad H_e=|X_e|\cot|X_e|
                \ \text{on its orthogonal plane}.
 \end{split}
\]
Use continuous values at zero. Indeed the derivative in log coordinates of \(e^{u f_x}e^{X_e}e^{-u f_y}\) at zero is the displayed \({\cal D}_X f\). To check, decompose the endpoint vectors into parallel and perpendicular parts. In the imaginary part of the quaternion derivative, parallel differences are multiplied by \(\cos|X_e|\), perpendicular differences by the same cosine and the cross term by \(\sin|X_e|/|X_e|\). The radial derivative of the angle is the parallel difference, and inverting the perpendicular exponential derivative multiplies by \(|X_e|/\sin |X_e|\). The \(X\) columns already give an orthonormal basis of \(W_0\). Projecting the other columns with \(L_0^{-1/2}\nabla_0^*\) thus gives the determinant in (30), with the stated ratio of the edge and vertex Haar densities. Temporal rotations add a volume-preserving triangular block.

With one root, every orbit has a minimizer of the sum of squared angles in (26), by compactness. Fixing one frame is possible by common right multiplication. No minimizing link is antipodal. Varying an unfixed endpoint of such a link in either sign of a nonzero direction would decrease its squared angle to first order in absolute time, with the same effect for every incident antipodal link, and the differentiable terms cancel between the signs. The first variation therefore gives \(\nabla_0^* X=0\), which here equals full transversality since divergences sum to zero. At a stationary point the matrix \(\nabla_0^*{\cal D}_X\) is the Hessian of half the sum of squared angles along vertex rotations. Indeed its first variation in a fixed left direction \(f\) is \(\langle X,\nabla_0 f\rangle\), and the change of direction fields under different coordinate conventions vanishes against the stationary first derivative. Thus \(B_X\) is symmetric positive semidefinite at a minimum. Its trace is at most its dimension. The \(H_e\) contribution is bounded by \(I\) in quadratic form, and the cross contribution to the trace vanishes by the skew colour matrix on each edge and the colour-scalar \(L_0^{-1}\). The arithmetic-geometric mean gives \(|\det B_X|\le1\). The sine factors are at most one as well. Consequently the first line of (30) without these two corrections gives an upper bound on the integral over any chosen minimizing representatives. More explicitly one may select a measurable minimum by successive coordinate minimization on the compact argmin sets (or by nested closed balls of vanishing diameters meeting those sets). Count the preimages by the ordinary change of variables on countably many local inverse charts, partitioned to prevent duplicate counting within each chart. Critical values have measure zero by Sard's theorem. This yields the bound even if extra minimizing preimages are counted. All weighted functions used below can be evaluated on the chosen representative, restricting the domain of the change of variables before enlarging the integral. The angular exponential is used only inside its injectivity radius.

For a lower bound instead fix walls through the root, spaced at most \(2b\) apart along one spatial coordinate, \(b=\lceil\beta^{2/5}\rceil\), with \(O(N/b)\) fixed vertices. The path inequality \(\|f\|_2\le C b\|\nabla_0 f\|_2\) follows by telescoping from a wall on each interval and Cauchy–Schwarz. Write \(d=C'\sqrt{\log(2+\beta)/\beta}\) for any fixed sufficiently large \(C'\). On \(\max|X_e|\le d\) the map is one-to-one for large \(\beta\). Indeed if \(e^{X_e}g_y=g_x e^{Y_e}\) for two fields in the chart and \(g=1\) on the walls, then
\[
   g_x-g_y=X_e g_x-g_x Y_e+O(d\,|g_x-g_y|).
\]
To verify this replace \(g_y\) by \(g_x\) in \(e^{X_e}g_y-g_y\) at the stated cost. For the remaining difference use the analytic remainder of the exponential, Lipschitz with constant \(O(d)\) after subtraction of the constant and linear terms on the radius \(d\) ball, and
\(|X_e-\operatorname{Ad}_{g_x}Y_e|\le C|g_x-g_y|\) by the local inverse and the original equality. Take the real inner product against \(\nabla g\) and sum. The part \(X-Y\) vanishes by transversality against \(\nabla(g-1)\). The rest is bounded by \(C(d+bd)\|\nabla g\|_2^2\). Hence \(\nabla g=0\) and \(g=1\). This proves injectivity without any minimizing requirement.

In this chart \(\|B_X-I\|\le C(d^2+bd)\) from (30) and the wall inequality, and \(|\operatorname{Tr}(B_X-I)|\le C N d^2\) by the same trace cancellation. Also \(\|B_X-I\|_{\rm HS}^2\le C d^2\operatorname{Tr}L_0^{-1}\le C N d^2\). Indeed \(\nabla_0 L_0^{-1/2}\) is an isometry and \(\|{\cal D}_X-\nabla_0\|\le C d\) by incidence. Each diagonal entry of \(L_0^{-1}\) is bounded by testing evaluation at that site against Dirichlet energy. Subtract evaluation at a fixed wall site where the field vanishes and use Cauchy–Schwarz with the full vertex Laplacian pseudoinverse, whose diagonal is bounded by the Fourier estimate immediately below. The logarithmic determinant series now gives a lower log correction at least \(-C N d^2\), including the Haar sines. For terms of degree at least two use the squared Hilbert–Schmidt norm times the operator norm to the remaining power. Finally if \(L_{\rm root}\) denotes the one-root matrix, then
\(\det L_0\ge(\det L_{\rm root})e^{-C N/b}\) because deleting the extra vertices costs at most the corresponding power of the bounded norm of the Schur complement. This compares the two prefactors in the needed direction.

### A reference Gaussian retaining periodic time

**PROVED below.** Let \(W=\ker\nabla^*\) on the spatial torus and \(\Pi\) its orthogonal projection. Write \(d_s\) for spatial curl. Use a small mass in the **comparison integral only**, \(\alpha=\beta^{-2}\). For \(X_t\in W\) and arbitrary vertex fields \(Y_t\), define
\[
 \begin{split}
 {\cal Q}_R(X,Y)=\sum_{t=0}^{s-1}
    (&\|d_s X_t\|^2+\|X_t-R_tX_{t+1}-\nabla Y_t\|^2\\
     &+\alpha(\|X_t\|^2+\|Y_t\|^2)).
 \end{split}
\]
Here \(R_t\) acts at an edge starting at \(x\) by a rotation \(R_{t,x}\) of the colour space. Indices are periodic. Let
\[
 {\cal I}_s=\left(h_c^{\,3N+1}\sqrt{\det L_{\rm root}}\right)^s
       \int_{W^s\times(\mathbb R^{3N})^s}
           e^{-\beta{\cal Q}_I/2}\,dX\,dY .
\]
For the actual homogeneous integral and every \(\nu<3/8\), the claim is
\[
 \boxed{\quad |\log Z_s-\log{\cal I}_s|\le C_\nu V\beta^{-\nu}
       \quad(n\ge\beta,\ s\ge3).\quad}                            \tag{31}
\]
All constants are uniform in the indicated lengths. The regulator has no role in the physical transfer. In particular the comparison allows an error extensive in four-volume.

Here are the required Gaussian estimates. On spatial Fourier mode \(\mathbf k\) the vertex Laplacian eigenvalue is
\(\lambda(\mathbf k)=4\sum_i\sin^2(\pi k_i/n)\).
The gradient symbol is the vector of forward differences up to sign, and the curl symbol is exterior multiplication by that vector. Consequently \(d_s^*d_s\) restricted to \(W\) has this same symbol times the identity there, including the constant mode. With centred indices, \(\lambda(\mathbf k)\ge c|\mathbf k|^2/n^2\). The nonzero reciprocal sum divided by \(N\) is bounded by shell counting in dimension three. The constant mode of the regulated inverse contributes \(1/(N\alpha)\le C\) since \(n\ge\beta\). Thus both the diagonal of the vertex pseudoinverse \(L^+\), \(L=\nabla^*\nabla\), and the diagonal entries of \(\Pi(d_s^*d_s|_W+\alpha)^{-1}\Pi\) are bounded. The same bounds hold for vector components and translates.

For any rotations as above, set
\(J_R=\sum_{t,e=(x,y)}\|R_{t,x}-R_{t,y}\|\)
using the matrix operator norm. Then
\[
 \int e^{-\beta{\cal Q}_R/2}\le e^{C J_R}\int e^{-\beta{\cal Q}_I/2}.
                                                                    \tag{32}
\]
To prove this integrate the \(Y\)'s. The common determinant is independent of \(R\). In the kinetic term the resulting quadratic form on \(X_t-R_tX_{t+1}\) is
\(I-\nabla(L+\alpha)^{-1}\nabla^*\ge\Pi\),
with equality on \(W\) in the sense of both acting as the identity. Use \(\Pi\) for an upper bound on the integral. Call the resulting precision on \(X\), without the factor \(\beta\), \(D_-\). It dominates \(\bigoplus_t(d_s^*d_s|_W+\alpha)\). Restoring the full kinetic norm gives \(D_+=D_-+B^*B\), with \((BX)_t=(1-\Pi)R_t X_{t+1}\). The log integral price for this restoration is
\[
 \tfrac12\log\det(I+D_-^{-1/2}B^*B D_-^{-1/2})
        \le\|BD_-^{-1/2}\|_1\le C J_R ,
\]
where the norm is trace norm. The first inequality uses \(\log(1+x^2)\le2x\). For the second use \(1-\Pi=\nabla L^+\nabla^*\). In \(\nabla^*R_t X\) subtract \(R_{t,x}(\nabla^*X)(x)=0\) at each vertex, leaving only incoming edge terms with the corresponding rotation difference. Each such matrix component gives a rank-one operator. The output column \(\nabla L^+\delta_x\) has squared norm \(L^+_{xx}\), and the input row of \(D_-^{-1/2}\) on an edge coordinate has bounded squared norm by the preceding diagonal estimate and inverse order. Sum the rank-one trace norms.

For \(D_+\) the remaining Gaussian integral is maximal at \(R=I\). Here is a proof which does not assume that \(R_t\) preserves \(W\). On \(W\) the kernel between successive slices is
\[
 a_0(X)\,e^{\beta\langle X,\Pi R_t X'\rangle}\,a_0(X'),\qquad
 a_0(X)=e^{-\beta\|X\|^2/2-\beta(\|d_s X\|^2+\alpha\|X\|^2)/4}.
\]
Factor it as \(F^*\Gamma_t F\). The map \(F\) integrates against the vector
\(a_0(X)\bigoplus_{j\ge0}\sqrt{\beta^j/j!}\,X^{\otimes j}\), and \(\Gamma_t\) acts by \((\Pi R_t|_W)^{\otimes j}\) in degree \(j\). Thus \(\|\Gamma_t\|\le1\), while \(F\) is Hilbert–Schmidt by the positive regulator. Hölder's inequality for traces of products bounds the cyclic trace by \(\|F\|_{2s}^{2s}=\operatorname{Tr}(F^*F)^s\), the desired integral with \(R=I\). For clarity the Schatten inequality used here follows in finite rank by taking exterior powers, which bound every initial product of ordered singular values of a product by the corresponding product of those of its factors. Applying convex increasing exponential to the resulting weak partial-sum inequalities on logarithms bounds the trace norm by the sum of the termwise products. This convex inequality follows by expressing convex increasing functions on a bounded interval by positive combinations or limits of linear functions with nonnegative slope and positive parts \((x-a)_+\), for which it follows by maximizing over the length of an initial segment. Zero singular values follow by approximation. Scalar Hölder and finite-rank approximation give the stated bound. This proves (32).

**PROVED, lower side of (31).** Use the wall gauge of (30) on every slice, taking temporal links in the rotated frames to be \(e^{Y_{t,x}}\). Use the Gaussian \({\cal Q}_I\) on the enlarged spatial subspace \(W_0\supset W\), adding the term \(\sum_t\|(1-\Pi)X_t\|^2\). On \(W\) the spatial variables split off orthogonally, since the extra components are gradients and are killed by spatial curl. On the extra subspace, writing its variable as \(f\), the kinetic and added terms dominate \(c(\|f\|^2+\|\nabla Y\|^2)\) in spacetime norm, because the time difference has norm at most two. All component variances are thus at most \(C/\beta\) by the spatial diagonal bounds, also for \(Y\) since the regulator controls its constant mode. These Gaussian integrals are at least the original ones times \(e^{-C V\log(2+\beta)/b}\). Indeed there are \(O(V/b)\) extra coordinates. Integrating them gives a factor at least \((c/\sqrt\beta)^{O(V/b)}\) by the uniform upper norm of their precision without \(\beta\), and the Schur complement only decreases the remaining precision. The change of the Haar prefactor was bounded after (30).

One needs a simultaneous small-coordinate event even if \(V\) is exponentially large. For a centred real Gaussian vector, the probability of a product of symmetric coordinate intervals is at least the product of its marginal probabilities. One proof conditions on the last coordinate. The conditional probability of the remaining centred box is even and log-concave in that coordinate, by integrating the translated Gaussian density on a convex symmetric set. Hence it is nonincreasing in absolute value, and is positively correlated with the indicator of the final interval by the independent-copy covariance formula. Iterate and take limits for singular covariance. The integration fact follows from the one-dimensional integral form of log concavity iterated over the other coordinates. For two nonnegative sections \(f,g\) on a line, match their normalized cumulative masses by the increasing map \(T\). If the intermediate section at \((1-u)x+uT(x)\) is at least \(f(x)^{1-u}g(T(x))^u\), change variables and use \(1-u+uT'\ge(T')^u\) and \(T'=(f/\int f)/(g(T)/\int g)\). The integral is at least \((\int f)^{1-u}(\int g)^u\). This applies directly on interiors of interval supports with positive continuous density, with endpoint limits, or by positive continuous log-concave approximation to the indicators.

Apply this bound to the real components with thresholds \(d/\sqrt3\). Choosing the constant in \(d\) large makes the log cost at most \(C V\beta^{-2}\) by the Gaussian tail. On the event \(\max(|X_e|,|Y_x|)\le d\), the nonlinear plaquette difference from its linearization is \(O(d^2)\), hence its squared-norm error is \(O(d^3)\). Dropping positive regulator and extra penalties in comparing with the Wilson weight is favourable. Use injectivity, the determinant lower bound of (30), and the temporal sine factors. The total price per site is
\[
 O\big(\log(2+\beta)/b+d^2+\beta d^3+\beta^{-2}\big)
       =O_\nu(\beta^{-\nu}).
\]
No gauge multiplicity lower bound is needed.

### Upper side of (31)

**PROVED.** On each slice choose a minimizing spatial gauge from (26) with one frame fixed. Put \(k_{t,x}\) for the temporal links in the chosen frames. The only regularity estimate on them needed here is
\[
  \mathbb E\left(\sum_{t,e}|X_{t,e}|^2+
           \sum_{t,e=(x,y)} |k_{t,x}-k_{t,y}|^2\right)
      \le C_\xi V\beta^{-1+\xi}=:A_* .                             \tag{33}
\]
Indeed rotating the frames preserves the temporal plaquette chord by conjugation invariance. Removing the two spatial links changes this chord by at most the sum of their angles. Now use (26) and (27). There is no assumption on the size of \(k_{t,x}\) relative to 1.

Write \(l=\lceil\beta^{1/8}\rceil\). Partition space into rectangles with axis lengths \(l\) or \(l+1\). At each time and in each rectangle choose one site and quantize its \(k\) to a unit quaternion on a fixed \(\beta^{-1}\)-net. Such a net with at most \(C\beta^4\) points follows by subdividing the ambient cube into sufficiently small cubes. Use that one value \(B_{t,x}\) throughout the rectangle and write
\[
 k_{t,x}=e^{Y_{t,x}} B_{t,x},\qquad
 e^{Z_{t,e}}= B_{t,y}B_{t,x}^{-1},\qquad R_{t,x}=\operatorname{Ad}_{B_{t,x}},
\]
with principal angles. The antipodal ambiguity on a net chart can be ignored on Haar null sets, since the list is finite and the spatial frames were chosen independently of the temporal coordinates given the spatial links. Let \({\cal J}\) be the edges crossing between rectangles, at all times. We can choose a deterministic partition and sampling sites such that
\[
 \begin{split}
 \mathbb E\sum_{t,x}|Y_{t,x}|^2&\le C l^2 A_* ,\\
 \mathbb E\sum_{{\cal J}}\big(|Y_{t,x}|^2+|Y_{t,y}|^2+|Z_{t,e}|^2\big)
                    &\le C l A_* .                                  \tag{34}
 \end{split}
\]
To check, take a uniform random spatial translation of any such partition and a fixed relative corner in each rectangle. For the first sum compare each site to its corner along coordinate paths of length \(O(l)\), using Cauchy–Schwarz and angle-chord comparison. Each step averaged over translations has squared increment at most the total spatial squared increment at that time divided by \(N\), independently of the chosen frames. Quantization adds \(O(\beta^{-2})\) per site. In the second sum there are only \(O(N/l)\) crossing edges per time and each of the three comparisons uses a path of length \(O(l)\), including the comparison of the two corners. Averaging proves the two bounds for one translation by minimizing the sum of the normalized costs. Consequently \(\mathbb E J_R\le C\sqrt{V A_*}\) by Cauchy–Schwarz on the crossing edges and Lipschitz continuity of the adjoint map.

For a spatial plaquette take the linear curl of \(X\), and for a temporal one take
\[
 {\cal L}_{t,e}=X_{t,e}-R_{t,x}X_{t+1,e}-(\nabla Y_t)_e+Z_{t,e}.
\]
These are the linear expressions used for comparison, regarded as imaginary quaternions. Let \(R_p'\) denote the norm of the difference between the actual plaquette minus 1 in the chosen frames and its indicated linear expression. On spatial plaquettes the error is at most \(C\sum_{e\in p}|X_e|^2\). On a temporal plaquette the exact product is
\[
 e^{X_{t,e}}e^{Y_{t,y}}e^{Z_{t,e}}e^{-R_{t,x} X_{t+1,e}}e^{-Y_{t,x}} .
\]
On \({\cal J}\) Taylor's estimate bounds the error by a constant times the sum of the five squared lengths. For edges off \({\cal J}\), exclude for now endpoints where \(|Y|>1\). With \(a_1=|X_{t,e}|+|X_{t+1,e}|\), \(a_2=|Y_{t,x}|+|Y_{t,y}|\), one has the sharper bound
\[
 R_p'\le C\big(a_1^2+a_1 a_2+a_2\,|k_{t,x}-k_{t,y}|\big).
\]
Indeed write the middle product with \(Z=0\) as
\(e^{Y_y}e^{-Y_x}\) times the conjugate by \(e^{Y_x}\) of \(e^{-R_x X_{t+1,e}}\). The first product minus 1 differs from \(Y_y-Y_x\) by at most \(C a_2 |Y_y-Y_x|\) by the derivative of the exponential remainder. The logarithm on this ball is Lipschitz in chord. Conjugating the other exponent costs at most \(C a_2 |X_{t+1,e}|\) in its linear term. Multiplying out proves the estimate. The difference in the last term is essential. Estimating it by another copy of \(a_2\) on every edge would lose a power of \(l\).

Call the initially excluded plaquettes exceptional. By (33), (34), incidence and Cauchy–Schwarz, their expected number is at most \(C l^2 A_*\) and
\[
 \mathbb E\sum_{\rm nonexceptional} R_p'\le C l A_* .
\]
Delete a set \({\cal B}\) of plaquette rows in the comparison quadratic form, consisting of the exceptional ones, those with actual chord \(>d=C'\sqrt{\log(2+\beta)/\beta}\), and the remaining ones with \(R_p'>\beta^{-1/2}\). By (27), Markov's inequality and a sufficiently large fixed \(C'\),
\[
 \mathbb E|{\cal B}|\le C(l^2 A_*+V\beta^{-2}+\sqrt\beta\,l A_*).
                                                                    \tag{35}
\]
On the retained plaquettes half the squared linear norm exceeds the actual action by at most \(C d R_p'\) per face. Add the regulator \(\alpha\) on all \(X,Y\), which are bounded in length by \(\pi\). Denote the resulting sum of retained squared linear norms plus the regulator by \({\cal Q}'\), including the fixed affine shifts \(Z\). With \(\mathscr A=\sum_p a(U_p)\),
\[
 \mathbb E\big[\beta{\cal Q}'/2-\beta\mathscr A\big]
             \le C(\beta d\,l A_*+V/\beta).                         \tag{36}
\]

The next estimate includes the cost of choosing the retained rows from the same sample being integrated. For a **fixed** net list and deletion set the Gaussian integral with \({\cal Q}'\) over all \(X\in W^s,Y\) is at most the one for \({\cal Q}_I\) times
\[
 \exp\{C J_R + C\log(2+\beta)|{\cal B}|\}.
\]
First remove the affine shift by completing the square, whose residual is nonnegative. Restoring the deleted rows of the precision is a positive update of rank at most \(3|{\cal B}|\), operator norm bounded by incidence and orthogonality, on a matrix \(\ge\alpha I\). The determinant ratio is at most \((1+C/\alpha)^{3|{\cal B}|}\). Now apply (32).

Let \(H_*=C J_R+(C+4)\log(2+\beta)|{\cal B}|\), using constants large enough for that bound. Jensen's inequality in the full normalized Wilson measure \(\mu\) gives
\[
 \log Z_s
 \le \mathbb E_\mu[\beta{\cal Q}'/2-\beta\mathscr A+H_*]
        +\log\int e^{-\beta{\cal Q}'/2-H_*}\,d{\rm Haar}.
\]
Indeed the exponential of the negative of the first random variable has expectation equal to the last integral divided by \(Z_s\). Apply the one-root upper volume bound (30), and the Haar bound \(h_c\,d^3Y\) per temporal link in the chosen chart. Enlarge each region to its full Gaussian domain only after fixing its list and deletion set. The sums over deleted rows cost at most \((1+(2+\beta)^{-4})^{6V}\), and there are at most \(\exp(C V\log(2+\beta)/l^3)\) lists. The remaining integral including the prefactor is precisely \({\cal I}_s\). Thus the upper log error per site by (33)–(36) is
\[
 O_\xi\!\left[
 \log(2+\beta)\left(l^{-3}+
        (\sqrt\beta\,l+l^2)\beta^{-1+\xi}+\beta^{-2}\right)
      +\beta^{(-1+\xi)/2}+\beta^{-1}\right].
\]
Taking \(\xi>0\) sufficiently small proves the upper side of (31). No estimate for the normalized measures on two different volumes was substituted for an estimate of their normalization constants.

### Thermal consequences and the time window

**PROVED.** Set \(g_m=\log\operatorname{Tr}(T/\|T\|)^m\), \(J_m=2\log Z_m-\log Z_{2m}\) on a spatial \(n^3\) cube, \(n\ge\beta\). Then \(0\le g_m\le J_m\le2g_m\) since \(g_{2m}\le g_m\) and the top contributes one. Also \(g_m\) decreases with \(m\). In (31) the temporal \(Y\) integral and all prefactors cancel between the two logs because \(X\) is transverse and \(R=I\). For each nonconstant momentum there are two transverse components per colour and for the constant mode three. Using the time determinant proved after (18), put
\[
 f(u)=\log\frac{1+e^{-u}}{1-e^{-u}},\qquad
 2\cosh\omega_{\mathbf k}=2+\lambda(\mathbf k)+\beta^{-2}.
\]
Thus for \(m\ge3\),
\[
 \left|J_m-6\sum_{\mathbf k\ne0}f(m\omega_{\mathbf k})
                      -9 f(m\omega_{\mathbf 0})\right|
       \le C_\nu N m\beta^{-\nu},\qquad \nu<3/8.                    \tag{37}
\]
The nonconstant sum is \(O(N/m^3)\) by the same exponential shell sum as after (18), and the zero mode is \(O(\log(2+\beta))\). Choose \(0<\nu<3/8\) and \(m=\lceil\beta^{\nu/4}\rceil\). Then
\[
 \boxed{\quad g_t\le C_\nu N\beta^{-3\nu/4}\qquad(t\ge m).\quad}   \tag{38}
\]
Taking \(n=q\) and making the periodic-to-open comparison before (18) at this \(m\) improves (17). The added per-site costs \(O(m\beta/q)\), \(m E/v\), and the boundary-history cost \(O(\ell\log(\beta v)/q)\) are all \(O(\beta^{-3\nu/4})\). Consequently
\[
 \log\operatorname{rank}P_q\le C_\sigma q^3\beta^{-\sigma}
                    \qquad\text{for every }0<\sigma<9/32.          \tag{39}
\]
The projection itself has not changed. Equations (14), (23) and (24) hold with this rank. Equations (26)–(38) have no upper side restriction for \(n\ge\beta\); in (37) the error grows linearly in the time argument. In particular the one-fold quantity in the question satisfies \(h(D;\beta)\le 2 C_\nu(2D)^3\beta^{-3\nu/4}\) at the SA sides. This stand-alone density bound diverges there and does not improve a cutoff-independent anchor on the full trace if one is available.

**PROVED, short-time limit only.** For any fixed \(\eta<3/32\), \(m\to\infty\) with \(m\le\beta^\eta\), \(n\ge\beta\), the argument of row 1153 for converting the oscillator sum to a trace law now gives
\[
 \frac{m^3}{N} J_m\longrightarrow
 A=\frac6{(2\pi)^3}\int_{\mathbb R^3} f(|u|)\,du,\qquad
 \frac{m^3}{N} g_m\longrightarrow
       \frac{A}{2}\sum_{j\ge0}2^{-4j}.                            \tag{40}
\]
Indeed choose \(4\eta<\nu<3/8\). Then \(m^4\beta^{-\nu}\to0\). The zero mode vanishes after multiplication by \(m^3/N\). The grid \(u=2\pi m\mathbf k/n\) has spacing tending to zero. The dispersion converges after multiplication by \(m\) uniformly to \(|u|\) on fixed annuli since \(m/\beta\to0\). Above a large radius the exponential decay dominates the shell sum uniformly. Below a radius \(\delta\), the normalized nonzero sum is \(O(\delta^3(1+|\log\delta|))\) by \(f(z)\le C(1+|\log z|)\) for small \(z\), the lower dispersion bound and shell counting. For example split that ball into dyadic annuli, using \(O((n\delta 2^{-i}/m)^3)\) points until the annuli are empty. This proves the first limit, also at each fixed dilation of \(m\) by the same argument. Iterating \(g_m=(J_m+g_{2m})/2\) leaves after \(j\) terms a remainder at most \(2^{-j}g_m\le2^{-j}J_m\), proving the second limit. The positive constants here arise from massless Gaussian oscillators. The range of the asymptotic, in lattice spacings, is polynomial in \(\beta\). In particular (40) is no counterexample to a bound at physical time. It shows why an estimate that simply replaces \(D\) by \(m\) in the heat trace cannot give \(1/200\) on a spatial cube of side \(2D\).

For comparison with previous work the relevant change in (37) is the error \(O_\nu(Nm\beta^{-\nu})\). The oscillator sum itself, its limiting coefficients and the spectral conversion are already in `library/gap-solve6-astra62.md` lines 80–107 in its smaller time range. The parameter \(1/\beta\) enters here through concentration, interpolation and a Gaussian volume comparison. There is no infinite perturbative series, nor a claim of a continuum small-coupling expansion at physical distance.

### What the Wilson inputs distinguish

**PROVED, a local diagnostic on the same tori.** The upper bound (26) has a lower companion \(c/\beta\) for the expectation on its left. In fact at each individual geometric plaquette for all large \(\beta\),
\[
 c u^3\le \Pr\{|1-U_p|\le u/\sqrt\beta\}\le C u^3,
                   \qquad 0<u\le1.                                \tag{41}
\]
At compact \(U(1)\) with cosine action the two powers are \(u^1\). For any fixed nontrivial finite subgroup with the restricted quaternion action the probability instead tends to one uniformly over such \(u>0\). These comparisons use the bare measure, on arbitrary periods at least three with no upper limit, in particular the physical periods as functions of \(\beta\) specified above.

Here is a proof. With every link but one fixed, the law of the plaquette as a function of that link has density proportional on the sphere to \(e^{v_0\cdot x}\), \(|v_0|\le6\beta\), by the six incident factors, real linearity of multiplication and the orthogonal inversion map. Its maximum relative to normalized Haar is at most \(C\beta^{d'/2}\) on the sphere of dimension \(d'=3\) or 1, since the cap of angular radius \(\beta^{-1/2}\) about the maximum has comparable density and volume \(\ge c\beta^{-d'/2}\). The same upper bound holds for the unconditional mixture density \(p\). Along any unit speed great circle \((\log p)''\ge-6\beta\), by differentiation of the mixture, since the additional term is a variance. The same one-plaquette proof of (27) applies to the circle with Fourier eigenvalues \(I_{|j|}/I_0\). The ratio argument starts at \(h=0\) with integrable weight \((1-u^2)^{-1/2}\). Hence a cap of angular radius \(C_0/\sqrt\beta\) at 1 has probability at least \(1/2\) in both cases. At a point in this cap \(p\ge c\beta^{d'/2}\). The global upper bound and the second derivative lower bound applied for length \(\beta^{-1/2}\) along the gradient show that \(|\nabla\log p|\le C\sqrt\beta\) at that point. Integrating the same lower bound along geodesics of length \(O(1/\sqrt\beta)\) gives \(p\ge c'\beta^{d'/2}\) throughout the required smaller chord ball. Integrate the two density bounds to get (41) and its circle version.

For the finite group, the unnormalized convolution matrix is \(|G|^{-1}(I+O(e^{-c\beta}))\) in operator norm by the fixed cost of nonidentity elements. Positivity also follows by restriction of the positive quaternion kernel. Halving a single electric coupling thus costs a bounded factor by positive operator comparison exactly as in (27). The minimum nonidentity chord is positive, giving exponentially small probability of a nonidentity plaquette, uniformly in the volume. This proves the finite-group comparison, including the quaternion and binary tetrahedral groups.

For SU(2) choose a small fixed \(u>0\) in the upper bound of (41). Every spatial plaquette then has mean squared chord at least \(c/\beta\). For any choice of frames its chord is bounded by the sum of the four link angles in those frames. Squaring and summing by bounded incidence proves the lower companion to (26). In particular a gauge choice alone cannot make the mean square \(o(1/\beta)\). This is a local obstruction only. It does not contradict either (25) or the actual seed.

## Scope, a failure test and verification

### Separation tests

**PROVED scope of the arguments.**

* The first-entrance sum (1) uses the six-valent projected four-dimensional graph and the SU(2) visit saving. Alone it concerns a walk. The conversion to (4) uses the quaternion Haar pairing, antisymmetric two-index self-duality, the Wilson Bessel coefficient bound (or (2)), four colours and the particular four-dimensional incidence counts. Circle Haar integration gives a different contraction. A finite quaternion subgroup does not have the asserted sphere pairing in all orders. For example take a polynomial in the four real coordinates which vanishes exactly at its finitely many elements, the product of squared distances to them. Its Haar integral on the sphere is positive. These real coordinates are linear combinations of matrix entries, so equality of all pairings would contradict this test. In five dimensions a link has eight incident plaquettes, and the same four-colour straight-line decomposition with a different colour for every incident direction cannot hold. No extension to \(SU(N)\), \(N>2\), or to centreless groups has been proved.
* The inhomogeneous part of (2)–(3) allows weak plaquette weights, in the sense of small coefficients, including zero. It gives no comparison uniform over profiles with arbitrarily large local \(\beta\), thin hot slabs, or arbitrary coexistence perturbations. In particular the fundamental tilted mean tends to 1 as \(\beta\to\infty\) by concentration on the angle cap about zero, violating (2). The result does not show entry from an arbitrary bare \(\beta\). Neither a normalization per connected component nor a volume-dependent effective scalar is covered by cancellation of a per-plaquette factor.
* Equations (15)–(24) concern genuine finite-range Wilson weights with a positive electric convolution, bounded face actions, polynomial boundary dependence before exponentiation, and Gauss symmetry. The factorization and trace inequalities are not selective between a massive and a massless low spectrum. The short-time inputs use the actual homogeneous measure. Equation (26) uses its rectangle positivity and the ability to normalize a four-real-dimensional averaged frame with finite inverse second moment. The analogous bounded-density argument in two real dimensions has a logarithmically divergent inverse-square integral at zero. Frames normalized this way also need not lie in a discrete subgroup. Neither fact by itself proves a different infrared phase.
* The spatial determinant estimates use the three-dimensional Green diagonal, gauge rotations of three real colours, and the noncommuting cross term in (30). Equation (41) separates SU(2) from the circle and the finite subgroups on the same physical tori. Equation (40) counts the ultraviolet transverse polarizations. None of (26)–(41) rules out a gapless infrared contribution, including on a small-box sequence with a power relation between \(\beta\) and the outer side where applicable. They make no assertion for thin-slab profiles, the coexistence twins, a free field or a different dimension. In particular the opening prompt's desired noncommutative gain **at the physical time in the retained trace** was not obtained.

**PROVED, K3 test of the information lost.** The spectator idea is in the owner's brief and in the outside comparisons cited above. The following version tests the conclusions at their actual error scales. At large \(\beta\) attach a common bit to the torus, constant across all nearest-neighbour bonds by local equality constraints, with cost \(u_\beta=e^{-\beta^2}\) per vertex in its second state. This gives the factor \(1+e^{-u_\beta V}\) on a connected torus of four-volume \(V\). Equivalently on a spatial slice keep the two constant configurations with transfer \(\operatorname{diag}(1,e^{-u_\beta N})\). It has a simple leading eigenvalue. The Wilson marginal and its twists normalized by the untwisted integral are unchanged. Tensor the cube projection with the span of the two constant-bit vectors in that cube, then restrict to the allowed configurations. This adds only \(\log 2\) to the local log rank and preserves the relative errors (14) and (24) exactly. The norm bound (23) persists on the allowed space. The log pressure comparison (31) still holds, since \(\log 2\le C_\nu V\beta^{-\nu}\) at these sizes. The same applies to (37)–(40) in the sense of their stated errors and limits. All local Wilson diagnostics are unchanged.

Yet at physical \(D\) the fold increases by
\[
 16\log(1+e^{-u_\beta D^4})-\log(1+e^{-16u_\beta D^4})
                  \longrightarrow 15\log 2 .
\]
The original fold is nonnegative since each successive axis doubling contributes a nonnegative \(2\log\operatorname{Tr}T^D-\log\operatorname{Tr}T^{2D}\) by positivity. The spectator therefore prevents the seed at **every** fixed physical \(r\) for large cutoffs. It can be omitted at bounded \(\beta\) without changing any running-coupling assertion. This example changes the model. Its equality constraints fail strict raw kernel positivity, and it is outside the pure Haar Wilson action. It refutes inference of a seed from the listed approximation, density and marginal bounds alone. It does not refute any estimate requested for the actual SU(2) measure. A free massive field and a massless field need not be distinguished by a bound retaining the same ultraviolet terms at short times.

### Arithmetic and status

**CHECKED by the Lean 4.36.0 kernel on this machine.** The output directory is `ym4d-cmtey-crux-astra63-mini/`. The designated external replay directory could not be created under the session's workspace-write policy (operation not permitted). I used the designated local output folder instead, with `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000` on each source file. The last run of each file started with 69% free memory. Both exited with status zero. `Entrance.lean` checks the explicit rational margins in the first argument. `Scale.lean` checks elementary exponent and dimension arithmetic. They import Init and use kernel decisions. Neither formalizes the analysis, the imported walk enumeration, a continuum construction, nor the desired seed. No external replay of these arguments is claimed.

Verbatim `Entrance.log` output follows.

```text
'Entrance.stopped' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.caps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.adjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.cells' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.footprint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.ordinary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.components' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.rooted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.cellClass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.fold' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Verbatim `Scale.log` output follows.

```text
'Scale.spatial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scale.thermal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scale.scales' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Decision for the record

**PROVED implications only.** The first route gives the seed from (2)–(3), compatibility and (12) by (4). The second gives it from (25) by (24). These are two separate sufficient routes. I have no link taking (20) to a density satisfying (2)–(3). In particular a compression of a positive operator can have signed matrix elements in a local basis. Kotecký–Preiss convergence at the bare head is not by itself a bound on that compressed transfer.

**OPEN.** For fixed admissible SA data, exhibit a fixed positive integer \(r\) and infinitely many \(k\) on which the full retained traces at \(D=rL^k\), at the common \(\beta_k\), satisfy
\[
 16\log\widehat Z_D-\log\widehat Z_{2D}
       \le \frac{1}{100}+16\log\!\left(1-D^4q^{-3}e^{-\beta_k q^3}\right).
\]
This is the first unpaid inequality on the physical compression route. The permitted error in replacing the original traces goes to zero, but even the sign of the required slack is not established. No K1 counterexample was found. The K3 test concerns what can be inferred from the proved bounds alone.

**Scope.** All results here are Euclidean finite-volume estimates. The finite-volume vacuum and multiplicities in (14)–(24) refer to the full gauge-invariant transfer. No thermodynamic phase, continuum field domain or mass gap has been constructed here. The requested SA consumer in the brief concerns the selected scalar hierarchy only. I have not run it or the October or November constructions. There is no claim of a solution for another group, of a replay of the earlier walk certificates, or of independent verification of these hand proofs.

RESULT: PROVED from cited walk inputs the full bare |Phi_2| < 1/1000 through beta = 0.8165 at even D >= 10^9. PROVED (24) at the actual SA physical sides with log rank (39), and the Wilson pressure comparison (31). Neither proved nor refuted the physical seed or mass gap. First unproved step (25) bounds the retained full trace, essentially the seed up to the displayed vanishing slack. The other route lacks a compatible terminal action with its scalar bound (12).
