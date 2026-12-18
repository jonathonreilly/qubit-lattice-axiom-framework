# OA60. Four link colours and a parity restriction on the thermal pressure

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-outside60. Same-family working argument at [0252b89](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f). No independent verification. Fixed lattice units throughout.

## 1. Statement

On an ordinary periodic four-dimensional SU(2) lattice with probability Haar and plaquette exponent $\beta\operatorname{ReTr}(U_p)/2$, take even spatial side $n\ge64$, even period $B\ge64$, and $0\le\beta\le0.72$. Write $Z_B$ for the partition function and $R=T/\|T\|$ for the standard symmetric transfer with half spatial weights at each end and temporal links integrated. I obtain
$$
 0\le\log\operatorname{Tr}R^B\le 2\log Z_B-\log Z_{2B}
 \le 16 D B n^3 e^{-h B},\quad D=0.0142,\quad h=0.002.               \tag{1}
$$
This includes every sector and all multiplicities. Taking $B\to\infty$ at each such **fixed** $n$ gives $\|R|_{\perp}\|\le e^{-h}$ orthogonal to the top vector. Thus for every centered vector and nonnegative integers $w,t$,
$$
 \langle f,R^{w+t}f\rangle\le e^{-ht}\langle f,R^wf\rangle .
$$
This cannot furnish a nontrivial continuum gap by refinement within this coupling interval.

## 2. A projected two-spin integral

Use the straight-line prescription of Bhattacharjee, Bhattacharya, Lockwood and Romanov as in [OD57 §2](outside57.md) and all four translates. For a positive link starting at $v$ let $p=\sum_{i=0}^3 2^i(v_i\bmod2)$ and $s$ the string 0023312112133200 indexed from zero. Its direction is $s[p\mathbin{\rm xor}m]$ for a unique mask $m\in\{0,3,5,6\}$ giving colour $A,B',C,F$ respectively. Every face has one of each. Make the bipartite graph $G$ with vertices the $A,B'$ links and edges the plaquettes joining their two vertices. It is simple and 6-regular. Keep **both** other links of each face as labels. No link is gauge fixed.

Simultaneously invert a subset of the vertex spins so that in each plaquette word the two graph spins have opposite exponents. This is a finite sign check. In face order $(v,i),(v+e_i,j),(v+e_j,i),(v,j)$ with exponents $\sigma=(1,1,-1,-1)$, require the product of the two vertex signs to be $-\sigma_a\sigma_b$ at their two positions. Propagate these signs from a root on the 32 residues of the graph and test all 96 equations. The [replay](outside60.py) implements this and the counts below. Thus the face variable is $x\cdot Oy$, $x$ at $A$, $y$ at $B'$, with $O$ acting by left and right SU(2) multiplication determined by $C,F$. One may reverse the whole plaquette word. Inserting a central minus sign at either label takes $O$ to $-O$.

Identify a unit quaternion $x$ with its unitary matrix $X$ and write $|x\rangle=\operatorname{vec}X/\sqrt2$ in two copies of $\mathbb C^2$ tensored together. The four real quaternion basis elements give a complex orthonormal basis in this convention. Write $P_m$ for the product of the two separate symmetrizers on the $m$ left and $m$ right indices, each the uniform average of all $m!$ permutations. For $z=Oy$ and $X^*Z$ having eigenvalues $e^{\pm i\theta}$,
$$
 2^m\langle x^{\otimes m}|P_m|z^{\otimes m}\rangle
 =\operatorname{Tr}_{\mathrm{Sym}^m}(X^*Z)
 =\sin((m+1)\theta)/\sin\theta=U_m(x\cdot z).
$$
Indeed the two symmetrizers reduce to one by simultaneous permutation invariance, and contracting the other index gives $X^*Z$ in each slot. Use continuous values at the ends. Divide each Boltzmann factor by $2I_1(\beta)/\beta$ and expand as a sum of these matrix elements with coefficients
$$
 c_m=2^m(m+1) I_{m+1}(\beta)/I_1(\beta),\qquad c_0=1 .
$$
This follows by multiplying the Fourier series of $e^{\beta\cos\theta}$ by $\sin\theta$, using $I_m-I_{m+2}=2(m+1)I_{m+1}/\beta$. Both follow by the power series of $\exp(\beta(z+z^{-1})/2)$. At zero take limits. All expansions on a finite graph are absolutely convergent before contraction.

Choose multiplicities $m_e$ with $k=\sum m_e$. Haar integration at a vertex kills odd degree. At degree $2r$ the integral is a sum over pairings with coefficient
$$
 [4\cdot6\cdots(2r+2)]^{-1}=4^{-r}\,2^r/(r+1)! .
$$
This is the normalized real Gaussian moment divided by its radial moment. In the spin indices a pair contributes $J\otimes J$, $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, since the bilinear form of a quaternion is its determinant in matrix coordinates. Equivalently $E[x_{ab}x_{cd}]=J_{ac}J_{bd}/4$ for the normalized vector entries, also for conjugates. All vertex legs are bras at one colour and kets at the other. A pair from the same edge vanishes after symmetrizing, by antisymmetry of $J$ and commutation with the common rotations. Drop those pairings before expanding the projectors.

For each remaining pairing, route the left and right strands on every edge by independent uniform permutations. Each closed strand contracts to a trace of a product of unitary matrices or their transposes, including the $J$ factors, of magnitude at most two. The two counts of closed strands $L,R'$ are identically distributed. Thus the absolute integral is bounded using
$$
 E2^{L+R'}\le E(4^L+4^{R'})/2=E4^L .
$$
The remaining $C,F$ integrations cost at most one, and their central signs require **even total multiplicity at each such link**. This constraint applies to the chosen face multiplicities independent of the routing.

Set $q_0=b/(4+b^2/(6+b^2/8))$, $b=0.72$. The product of scalar coefficients, before summing pairings, is at most
$$
 \prod_e c_{m_e}4^{-m_e}\prod_v\frac{2^{r_v}}{(r_v+1)!}
 \le q_0^k/\prod_e m_e! .                                          \tag{2}
$$
Indeed $c_1/4=I_2/I_1\le q_0$ by the Bessel recurrence and positivity, using the increasing upper function on $[0,b]$. For $m\ge2$, termwise series comparison gives $c_m4^{-m}\le (b/4)^m/m!$. Each vertex incident to any such edge has $r\ge2$ since self-pairing was excluded. There $2^r/(r+1)!\le (2/3)^{r/2}$. The sum of these $r$ is at least the total multiplicity on the edges with $m\ge2$, and $(b/4)\sqrt{2/3}\le q_0$.

The remaining sum is bounded by a gas of cyclically nonbacktracking closed walks on $G$. Give each based oriented walk of length $l$ weight $4q_0^l/(2l)$ and divide lists of $j$ walks by $j!$. To see the counting, fix a single strand permutation at each edge and relabel half-edges at its $B'$ end so the routing is identity, bijectively preserving the allowed local pairings. With the $m_e$ copies distinguishable each paired configuration is an unordered collection of cycles, with $2l$ choices of direction and base position on a length $l$ cycle. Conversely decorating the steps of a list of walks with distinct copy labels gives $\prod m_e!$ choices. Forgetting these labels cancels the denominator in (2), including periodic walks. Walks still obey the two parity constraints and retain the same whole link support.

## 3. Prices of a forced visit

Use walk weights from §2 with $q_0$ replaced by $q=0.187$. An occurrence is a visit at a graph vertex or a use of a $C,F$ label. For each fixed graph vertex the total weight counting all occurrences is at most $Z$, and counting occurrences only in walks even in **both** label colours gives at most $Y$. At a fixed label these bounds are $2Z$ and $2Y$. The constants below have no dependence on periods once $B,n\ge64$.

Here is the finite certificate and its reduction. For even length $k\le14$ use these counts at a fixed graph vertex, based and oriented.

| $k$ | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---:|---:|---:|---:|---:|---:|
| $N_k$ all | 4 | 168 | 1428 | 29440 | 536620 | 10214792 |
| $H_k$ upper for both even | 0 | 24 | 4 | 360 | 2808 | 22008 |

One reproduces each entry on the ordinary lattice from the positive direction-zero link at the origin. List the two nonbacktracking halves of length $k/2$ from the root as an ordered pair, with common endpoint, distinct first neighbors and distinct penultimate vertices. For $H_k$ require the sets of odd $C$ labels on the two halves to coincide. This upper drops the $F$ requirement only at the counting step. The graph has no loops or multiple edges and only even closed lengths. All bounded counts here lift without wrap since each step changes a link midpoint coordinate by at most one.

For uniformity, on the infinite lattice enumerate the $24\cdot16$ coordinate permutations and translations by zero-one vectors. Keep those that permute the four masks globally preserving the two unordered pairs $\{0,3\},\{5,6\}$. There are 32, transitive on each collection of 32 link residues. Even translations give full transitivity within each pair. Thus both unrestricted walks and the subset even in **both** labels have uniform incidence counts within each pair. The total label incidence is twice the graph vertex incidence, with equal numbers of sites of each kind. One can double count first on a sufficiently large even equilateral torus. These local counts transfer to rectangular tori as well. Counting occurrences at a graph vertex replaces the $1/k$ in a walk weight by fixing its base there, giving the contribution $2q^k N_k$ or upper $2q^k H_k$.

For $k=16,18,20,22,24$ use $S_k=\sum_y D_{k/2}(x,y)^2$ in both rows, where $D_l$ counts nonbacktracking walks without cyclic closure. Drop the two join constraints to obtain this upper. With graph adjacency $J_G$, $D_0=I$, $D_1=J_G$, $D_2=J_G^2-6I$ and $D_l=D_{l-1}J_G-5D_{l-2}$ thereafter by subtracting immediate reversals. The replay gives respectively
$$
 330253218,\ 6553835398,\ 133293520786,\ 2764437834174,\ 58260088966154 .
$$
For $k\ge26$, force the first directed edge. The remaining $k-1$ steps are bounded by the corresponding entry of $D_{12}D_{k-25}D_{12}$. By Cauchy and the middle row and column sums the entry is at most $S_{24}\,6\cdot5^{k-26}$. There are six possible first edges at a vertex or twelve choices with a specified label, since every such link lies in six faces. This argument needs no transitivity of the long walks.

Thus with
$$
 T_* = 2\sum_{k=16,18,\ldots,24}q^kS_k+
 2\frac{36}{25}q^{24}S_{24}\frac{(5q)^2}{1-(5q)^2},
$$
the bounds are
$$
 Z=T_*+2\sum_{k\le14}q^k N_k <0.042817,\qquad
 Y=T_*+2\sum_{k\le14}q^k H_k <0.010164.
$$
Here and below $Z$ without subscript denotes a walk price. Direct rational arithmetic gives
$$
 Y+\frac{2Z^2}{1-2Z}<D,\qquad q_0\exp(h+4D)<q.                   \tag{3}
$$
For the exponential use $e^u\le 1+u+u^2/(2(1-u/3))$ for $0\le u<3$ by its Taylor series.

## 4. Keeping both parity constraints through the logarithm

A polymer is a nonempty choice of face multiplicities connected by sharing any lattice link. Its weight $w$ is the integral of the corresponding term of §2, and $S$ its set of touched links. Disjoint polymers factor exactly. For a nonzero polymer $|S|\le2k$ because every used link has at least two incidences. I claim, for each lattice link $a$,
$$
 \sum_{S\ni a} |w|e^{hk+D|S|}\le D,                                \tag{4}
$$
where the sum includes each polymer once. This is a bound for the actual expansion before any logarithm.

Use §2 to majorize by connected families of walks even at each label of either colour, with list factorials as there. Connectivity uses any common site (graph vertex or label). Give a family the extra factor $e^{(h+2D)k}$. We bound the resulting sum touching $a$ by $D$ by induction on a cutoff on the number of walks. The empty family does not count. Distinguish a first walk and an occurrence of $a$. If $a$ is a label divide this marked sum by two, since every contributing family has at least two occurrences in total. If the first walk alone has even incidences at all labels, finish this block. Otherwise take the least currently odd label in a fixed order. Some remaining walk must contain it, so adjoin such a walk, marking one occurrence of the required label. Continue until this block has even incidences. There is no choice of a new attachment site to pay for while a label is odd.

Each connected component of the remaining family is itself even at all labels. Indeed the full remainder is even, and different components cannot share a label. Each component touches a site of the first block. By induction sum attached nonempty components with cost at most $D$ per chosen site per component. The unrestricted collection of attachments costs at most $\exp(D|S_{\rm block}|)\le\exp(2Dk_{\rm block})$, as the block is even. To justify factorials, start with an ordered list of $j$ distinguishable positions at weight $1/j!$. Choosing $p$ positions in order for the block leaves $1/(j-p)!$. Partitioning the remainder among $r$ ordered nonempty components and then dividing by $r!$ gives the individual list factorials and $1/r!$. Every component has a choice of attachment site. Dropping incompatibilities only increases the sum. The cut on $j$ guarantees each remaining component uses fewer walks.

Thus block walk costs, including the attachments and initial tilt, may be evaluated at $q$ by (3). A one-walk block costs at most $Y$ with the initial mark convention. A longer block costs at most $Z(2Z)^{p-1}$ for length $p$ in walks, by the forced visit at every subsequent step. These bounds sum to less than $D$. This proves the induction and then (4) by increasing the cutoff.

For completeness insert a variable $z^k$ on each polymer, and use the power-series norm $\|f\|_* =\sum_j |[z^j]f|e^{hj}$. For a set of allowed links $V$ let $\Xi(V)$ denote the disjoint polymer partition function restricted to $S\subset V$, with constant coefficient one. Deleting a link $a$ gives
$$
 \Xi(V)/\Xi(V\setminus a)=1+\sum_{a\in S\subset V}
 w z^k\,\Xi(V\setminus S)/\Xi(V\setminus a).
$$
Induct on $|V|$ that the logarithm of each such ratio has norm at most $D$. By deleting $|S|-1$ other sites in the smaller system, the last ratio has norm at most $e^{D(|S|-1)}$. By (4) the deviation from one has norm at most $D e^{-D}\le1-e^{-D}$, giving the claimed log bound by the absolute Taylor series. The base is the empty system. Therefore $\|\log\Xi(V)\|_*\le D|V|$. This proves convergence and identifies the real logarithm at $z=1$ by exponentiation and positivity.

The coefficients in this logarithm are supported on connected face clusters. Attach separate formal variables to faces. If the support splits into link-disjoint parts, setting all other variables to zero factors the integral and kills the mixed log coefficient. A connected support of total degree $k<B$ on either period has a consistent lift to the other period, with exactly two lifts from $B$ to $2B$. Indeed compare the time coordinates of face centers across shared links, changing by at most one. A simple cycle of at most $k$ faces cannot wind in time. Any additional link identification upon projection would give such a winding via a simple connecting path and that identification. Thus the incidence, colours and Haar integrals on the support agree, with no restriction on spatial winding. The coefficients through degree $B-1$ cancel in the doubling difference. The per-face constants cancel too. The two log tails cost at most $(2\cdot4Bn^3+8Bn^3)D e^{-hB}$.

Finally $Z_B=\operatorname{Tr}T^B$ by the full Wilson kernel. Its positivity follows from the nonnegative spherical expansion of each edge convolution, commuting gauge projection and congruence by the spatial half weights. The continuous strictly positive kernel has a simple top vector (or use saturation of the absolute-value variational inequality). Then $\operatorname{Tr}R^B\ge\operatorname{Tr}R^{2B}\ge1$ proves the other sides of (1). At fixed $n$ any next eigenvalue $r$ has $r^B\le e^{16DBn^3 e^{-hB}}-1$. Taking $B$-th roots proves the norm bound, and positivity gives the all-wait inequality.

## 5. A large-coupling obstruction even after canceling nonwinding terms

Keep the **exact** expansion in §2. Give each face $p$ its own variable $z_p$, raised to its harmonic degree. In the doubled period use that same variable for both lifts. Form the formal series
$$
 \mathcal D(\mathbf z)=2\log\Xi_B(\mathbf z)-\log\Xi_{2B}(\mathbf z).
$$
For every fixed $\beta\ge4$ there are arbitrarily large even $B$ with even spatial side $n=8B$ where the sum of absolute values of just certain squarefree coefficients in $\mathcal D$ grows exponentially in $B$. It suffices to take coefficients on boundaries of tubes winding once. Thus taking absolute values separately on these monomials, even **after** canceling all local terms, cannot prove a decaying bound at these couplings. This is no lower bound on the heat itself.

### Building and recovering the tubes

Use axes $x,y,z,t$ and closed unit three-cubes in the four-dimensional grid. A cube with three active axes $S$ has coordinatewise upper vertex $v$ and lower vertex $v-\sum_{i\in S}e_i$. Start with $S=\{x,y,t\}$ and lower vertex zero. Exit any high square (choose $i\in S$ and hold coordinate $i$ at its upper value). Extend the square one unit in positive direction $j$, where $j=i$ or $j$ is the one axis missing from $S$. The new data are
$$
 S'=(S\setminus\{i\})\cup\{j\},\qquad v'=v+e_j.
$$
There are six choices. The new cube meets the entire earlier union **exactly** in its attaching square. All earlier points have $j$ coordinate at most $v_j$ while the new cube has minimum $v_j$ there, with precisely that square at the minimum. This argument allows nonconsecutive edge and corner contacts, all in the attaching square. The exit is a boundary square because the previous attachment was a low square and the earlier union met this cube only on that low square. The union stays a three-ball by gluing balls on boundary disks.

Take $k$ cubes by these freely chosen steps. The final upper time coordinate has expectation at least $1+(k-1)/6$ under uniform choices. At each step $j=t$ is available in at least one of the six choices. Since the coordinate is at most $k$, at least a fraction $1/12$ of the words have it at least $k/12$. Append one more cube to restore the original active set. If already there take $i=j=t$. Otherwise exit with $i=z$ and extend in the missing axis. Orient the first cube by the ordered axes $(x,y,t)$. At each step replace $i$ by $j$ in its slot of this ordered frame. This orients adjacent cubes coherently, since deleting that slot induces opposite signs on the high and low copies of the common square. At the final cube the active axes are restored, but their order can have either parity. Choose a common final upper vertex $v=(a,b,c,d)$ **and a common orientation sign** for at least
$$
 J_k=\frac{6^{k-1}}{24(k+2)^4}
$$
of these extended words by pigeonholing. Then $k/12\le d\le k+1$.

Use one such extended word, eight straight cubes advancing in time from its high $t$ face, a second independently chosen extended word reflected in all three spatial coordinates and translated by $(a,b,c,d+8)$, then eight more straight time cubes. The reflection takes $(X,Y,Z,T)$ to $(-X,-Y,-Z,T)$ before this translation. The first connector ends at the reflected initial low $t$ square. The last connector ends at the original initial square modulo $B=2d+16$. All spatial coordinates stay in $[0,k+1]$ and $n=8B>k+3$.

To check the gluing, cut midway through the last straight connector. Each word with both neighboring straight portions is a monotone chain in its own signed coordinates. The same minimum-coordinate proof also applies to the first cube after a preceding straight portion. The two words lie in time slabs separated by eight steps and different connectors have disjoint time intervals for large $k$. Thus there are no other intersections in the opened tube. The two cut squares are disjoint boundary disks and the only identification upon closing is their translation. The straight portions preserve orientation sign. Spatial reflection changes two active axis signs at both ends of the second word, preserving its relative orientation sign. The two words thus multiply the initial sign by the square of the same sign. Hence the cut squares have opposite boundary orientations under the closing translation. Hence the boundary is an orientable torus. Its faces are precisely the exposed squares. Every surface edge has two incident squares. There are $M=2(k+1)+16$ cubes and $4M$ exposed faces, since one attachment per cube removes two of the six faces.

The boundary determines both words. Restrict to faces in each closed time slab of a word, reversing the reflection as appropriate. The straight connectors have no exposed face wholly in those slabs. The initial low and final high time caps have been removed. In positive coordinates the height of a square is the sum of the coordinates of its upper vertex. At an intermediate joint, the current cube has upper height $r$, the next $r+1$. The exposed squares of height $r$ consist exactly of the current two high faces and the next two low faces. The former have upper vertex $v$, the latter upper vertices $v+e_j-e_l$ for the two distinct axes $l\in S\setminus\{i\}$. These are different from $v$, and no other cube can contribute at height $r$. Thus from the known current cube its missing high face recovers $i$ and the positive displacement of either other upper vertex recovers $j$. Induction from the first cube proves injectivity. Consequently at least $J_k^2$ different surface monomials occur.

### Coefficients on the two periods

On a surface of $A=4M$ squares select degree one on every square and zero elsewhere. Each face contributes $2p\operatorname{Tr}U_p$ with $p=I_2(\beta)/I_1(\beta)$. Orient the faces consistently, using reality of the trace. Orthogonality $\int U_{ij}\overline U_{kl}=\delta_{ik}\delta_{jl}/2$ gives a factor $1/2$ per surface edge and one free index of size two at each vertex. Indeed the cyclic vertex link connects all its incident face corners. The Euler characteristic is zero, giving weight $p^A$. Any nonempty proper subset leaves an odd edge by face adjacency connectivity, so its integral vanishes and the full coefficient survives unchanged in the formal log.

At doubled period a contribution would need one lift of every selected face and even incidence on all lifted edges. No proper subset can do this by projection. On the full surface adjacent choices must agree across every edge. Cutting midway through a straight connector leaves a connected surface cylinder whose two boundary circles differ by one time period. Its faces are connected by edge adjacency, so fixing one lift forces all lifts on that cylinder. The two circles then lie on opposite sheets and fail to rejoin. This excludes the full coefficient also in the doubled logarithm.

The sum of absolute coefficients in question is therefore at least
$$
 2 J_k^2 p^{4(2k+18)}.
$$
The mean $p$ of a half trace under one Haar exponential tilt increases with $\beta$ by its positive variance. At four the recurrence $I_j/I_{j-1}=4/(2j+4I_{j+1}/I_j)$ for $j=7,6,\ldots,2$, starting the omitted ratio at zero, gives the lower $585/889$ by six reversals. Thus $6p^4>1$. The displayed sum is exponentially growing and $B$ is comparable to $k$. The obstruction concerns this resolution by individual face degrees. Signed summation at common coupling, or resumming multiple degrees before an absolute value, could change the estimate.

### The same obstruction at $n=2B$

One may keep the same $J_k$ and $M$ at every even $n\ge 2B$ on a subsequence. To see this, restrict the $k$-cube words before restoration. First form $k-1$ cubes starting at lower vertex zero from **any** of the four active triples. By coordinate permutation symmetry at least $6^{k-2}$ of these $4\cdot6^{k-2}$ words have final upper time coordinate maximal, allowing ties. That coordinate is at least $(k+1)/4$ by the coordinate sum. Prepend the standard initial cube. If the chosen triple is already standard use $i=j=t$, translating the shorter word by $e_t$. Otherwise exit the unique standard axis $i$ absent in the chosen triple, enter $j=z$ and translate the shorter word by $e_i$. In either case this is one of the six allowed moves, and the map is injective by removing the first cube. Append restoration as before. All spatial extents are now at most $d+2$ since the two additional steps increased each coordinate by at most two. There is no spatial identification at $n\ge2B$. Pigeonholing the endpoint and orientation still gives at least $6^{k-2}/[2(k+2)^4]\ge J_k$. The same recovery and lifting proofs apply.

## 6. Discrimination, scope and next test

For example $B=32768$, $n=2B$ gives the right side of (1) below $7.24\cdot10^{-11}$. The following are non-Wilson controls. A stationary bit with arbitrary positive masses and nonconstant eigenvalue $r$ gives doubling cost $2\log(1+r^B)-\log(1+r^{2B})$. At $r=e^{-0.01}$ this decays exponentially in $B$. At $r=e^{-1/B^2}$ it tends to $\log 2$ even when one mass is $e^{-B^2}$. Its normalized ratio at increment $B$ is $e^{-1/B}$ at every wait. An oscillator with levels $j/n$, $j\ge0$, has doubling cost $-\log\tanh(B/(2n))$, equal to about $1.40683$ at $n=2B$. Both collapsing controls violate (1) there for large $B$. These tests use the full thermal trace.

At fixed coupling in §1, take infinite time at each even $n$ first. In any subsequent subsequential limit of reflected Gram functions for a total family of local cylinders, subtract their means and pass the return inequality at each integer time. Continuity in Hilbert norm extends it to the completed centered span. This gives a simple time-invariant space and the lattice bound in that reconstruction. No assertion about uniqueness among all Gibbs laws is needed. If spacing tends to zero within this interval, any centered matched family with bounded reflected norm has zero return at fixed positive physical time since $e^{-h\lfloor T/a\rfloor}\to0$. In a strongly continuous positive-transfer limit these vectors vanish. The proof therefore cannot supply a nontrivial matched continuum. It is consistent with [GA30](activation30.md), whose heat upper at physical times on an interacting tuning remains open.

Keep the four-colour estimate as a fixed-coupling comparison. Retire the corresponding absolute sum over individual winding monomials at $\beta\ge4$. A reversal requires cancellation **between** degrees or a new expansion. An immediate test is to integrate the dressings of a winding surface before applying a norm. This would have to pay for the entropy $6^{2k}$ in §5 at large coupling, while preserving enough signed information to bound the true normalized heat at a matched duration. No such estimate is established.

## 7. Sources and replay

* Searched the supplied branch record including [CR59](critic59.md), [MA59](match59.md), [GA30](activation30.md), and the locally available [OD57](outside57.md) and [CO57](critod57.md) calculations. Default-branch code and open PR searches for “Wilson loop gas”, “Wilson nonbacktracking” and “SU2 harmonic projector” returned no matches. These are limited retrieval results.
* Jan Philipp Neumann, [A Multi-Body Dobrushin–Sokal Criterion, Part I, Theorem 2.1, pair specialization and §2.3](https://arxiv.org/pdf/2508.12078#page=5), [proof §4, especially §4.5](https://arxiv.org/pdf/2508.12078#page=16). In the hard-core pair case its activity hypothesis is $|z_x|\prod_{y\sim x}(1-r_y)^{-1}\le r_x<1$ with each $r_x\ge0$. Deleting the incompatible neighbors one by one in the smaller graph gives exactly these reciprocal factors from the effective-activity denominators. Bounding the final added-site ratio away from zero completes the induction. Section 4 above instead deletes an original link, prices all incident polymers at once and performs the proof in an absolute series norm. No general many-body theorem is required.
* Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov, [line geometry, §2, Lemmas 2.1–2.2 and Appendix A Table 3](https://hexagonmath.org/pdf/2610.00341v5#page=9). Used the residue prescription as given in OD57 and tested each incidence explicitly. The four translates, harmonic argument and vertex-sign test here require no gauge fixing.
* A relevant concurrent item is José Cláudio da Silva Junior, [An Explicit Strong-Coupling Bound on the Thermal Doubling Defect](https://aixiv.online/abs/2612.06467) (16 December 2026). Its abstract reports a gauge-fixed loop gas, a cavity recursion, nonbacktracking counts and a bound through $0.6246$. It motivated checking the nonbacktracking counts carefully. The [Zenodo record](https://doi.org/10.5281/zenodo.25303933) and linked PDF were inaccessible through the search connector. The same numeric identifier on arXiv is a different paper. No claim about the proof or about priority, and no estimate from that abstract used. 
* Same-family challenge by the round 60 critic caught the need to match terminal frame signs in §5. For example starting with $(x,y,t)$ the replacements $x\to z,y\to x,z\to y$ and $x\to z,z\to x,y\to y$ give the same sequence of added directions but opposite final signs. The common-sign condition and factor two in $J_k$ above address this issue.

Run [outside60.py](outside60.py) under Python 3 with assertions enabled. It computes the finite incidence, walk counts and price bounds in integers and rationals. The printed bit and oscillator diagnostics use floating point. It also reconstructs all 216 paths with four initial cubes followed by restoration, pairs them cyclically in endpoint and sign classes, and checks distinct boundaries, orientability, Euler characteristic and connected doubled preimages. These small tests do not certify the proof or evaluate Wilson path integrals.
