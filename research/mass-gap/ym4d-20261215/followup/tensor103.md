# TL103. Parity at the last walk and four plaquettes per time cut

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof using [OA60 §§2–4](outside60.md), blob 80aff9c34ed5af9c57c9b8326a9c5a73a52c0bf8. No independent verification, framework premise or empirical input.

On the ordinary isotropic four-dimensional pure SU(2) Wilson torus use probability Haar and exponent $\beta$ times each plaquette half trace. Let $B,n\ge64$ be even, with period $B$ and spatial side $n$. Write $Z_B$ for the partition function, $R=T/\|T\|$ for the full positive Wilson transfer, $D=0.00474$. For $0<\beta\le4/5$ put
$$
 p_b=\frac{b}{4+b^2/(6+b^2/8)},\qquad
 h=0.002+\log(p_{4/5}/p_\beta).
$$
Then
$$
 0\le \log\operatorname{Tr}R^B\le 2\log Z_B-\log Z_{2B}
       \le16 D B n^3 e^{-4hB}.                                      \tag{1}
$$
In particular every $f$ orthogonal to the finite-side vacuum, all integers $w,j\ge0$, satisfy
$$
       \langle f,R^{w+j}f\rangle\le e^{-4hj}\langle f,R^wf\rangle .   \tag{2}
$$
This includes renormalizing any surviving vector after any wait. At zero coupling the transfer has rank one. These are **lattice units**. The interval does not reach a coupling tending to infinity.

## 1. Which walk must carry the discrepancy?

Use the four translated line colours $A,B',C,F$, the 6-regular bipartite graph and the normalized harmonic expansion of OA60 §2. Each edge is a plaquette with vertices the $A,B'$ links and labels the $C,F$ links. Write $\sigma$ for the set of labels used an odd number of times, adding sets by symmetric difference. A label here is a lattice link, unrelated to a noisy seam reading.

* The harmonic degree of a face is the symmetric power index $m$. A nonempty multiplicity assignment connected through shared lattice links of total degree $k$ has weight $w_\pi$ and touches $|S_\pi|\le2k$ lattice links if nonzero. OA60 (2) and the routing argument majorize the absolute weights by lists of cyclically nonbacktracking walks with the same total degree, support and zero **total** parity. Each based oriented walk of length $l$ has weight $4p_\beta^l/(2l)$ and a list of $r$ has the additional factor $1/r!$. The extension of that step to $4/5$ only requires $(b/4)\sqrt{2/3}\le p_b$ through this interval, immediate by the formula. The Bessel upper is increasing there.
* Use the raised price $q=0.199$ in place of $p_\beta$. Let $Z$ bound all walks counting occurrences at a specified graph vertex, and $Y$ just walks with $\sigma=0$, counting the same occurrences. At a specified label the bounds are $2Z,2Y$. Let $T_*$ bound the price counting occurrences at a specified label $a$ of walks with **one prescribed** parity $\eta$ containing $a$. This last requirement applies to the entire parity set.

In the induction of OA60 §4 start at a specified lattice link. Mark a first walk and an occurrence there, with factor $1/2$ if the mark is a label since there are at least two such occurrences in the family. While the outstanding parity $\eta$ is nonempty, take its first label $a$ in a fixed order and append a remaining walk marked at $a$. Such a walk exists since the family is even. End this block the first time the parity vanishes. Its last walk, if the block has at least two walks, has parity **exactly** the outstanding $\eta$. Thus the price of a block with $r\ge2$ walks is at most $Z(2Z)^{r-2}T_*$. Intermediate restrictions may be dropped after bounding the last step uniformly over the prefix. The one-walk cost is at most $Y$.

The rest of the induction still applies. Each connected remaining component is even because disjoint components share no label. Each touches the block by connectivity. Selecting ordered block positions cancels the corresponding list factorials. Partitioning the rest into attached components leaves the list factorial in each and the collection factorial, as in OA60. With a cutoff on list length, induction charges at most $D$ for each component at a chosen attachment site, hence at most $e^{2Dk_{\rm block}}$ for all attachments since the block itself is even. The initial tilt $e^{hk+D|S_\pi|}$ costs at most $e^{(h+2D)k}$, distributed by lengths. Thus
$$
 p_\beta e^{h+4D}<q,\qquad 2Z<1,\qquad
 M=Y+\frac{ZT_*}{1-2Z}<D                                           \tag{3}
$$
suffice for $\sum_{\pi:S_\pi\ni a}|w_\pi|e^{hk+D|S_\pi|}\le D$ at every link. Increasing the cutoff gives the unrestricted sum. Neither an independent redraw of the parity nor a requirement that each individual walk be even is valid.

## 2. A finite certificate for (3)

Let $U_i$ be the squared Euclidean norm of the counts of nonbacktracking paths of length $i$ from a graph vertex by endpoint. Let $E_i$ bound that squared norm when the endpoint also records $\sigma$. The lifted graph adds both labels on traversing an edge and has the same degree. Permuting the input parity just permutes the endpoints. The transitivity check in OA60 §3 applies to both norms because the label colours are kept together. Counts through length 62 lift without wrapping since one step changes each link midpoint coordinate by at most one and the periods are at least 64.

A based cyclic walk of length $2i$ at a fixed vertex has count at most $U_i$ by cutting into two halves, dropping the two nonbacktracking join tests. With prescribed parity $\eta$ it has count at most $E_i$ by Cauchy between the lifted count and its translate by $\eta$. With the first oriented edge carrying a fixed label there are twelve choices of that edge. Bounding separately at the initial vertex of each gives $12E_i$. For counting occurrences the choice of starting point cancels $1/l$, leaving $2q^l$ per count, including periodic walks. The counts at a label without a prescribed parity, or with parity zero, are twice the corresponding vertex counts by the OA60 incidence symmetry for these short lengths.

For all $i>m$, force a first edge and use two outer pieces of length $m$ on the remainder. Drop restrictions at the joins. The middle nonbacktracking count matrix, on the lifted graph when needed, has row and column sums $6\cdot5^{2i-2m-2}$, so its operator norm is at most this. Cauchy bounds the resulting entry by that number times $U_m$ or $E_m$. The endpoints may differ by a prescribed parity and the labels on the first edge. There are six first edges at a vertex and twelve at a label. This bound works on the torus even for arbitrarily long walks. Define
$$
 P(A)=2\sum_i q^{2i} A_i,\qquad
 L_m(A)=2\frac{36}{25}q^{2m}A_m\frac{(5q)^2}{1-(5q)^2}.
$$
The long contribution at a vertex is at most $L_m(A)$ and at a label at most $2L_m(A)$.

Here are the short counts for $2i$ steps. $N,H$ are at a graph vertex for unrestricted and even walks. $J$ is the maximum at a label over prescribed parities containing it. For $i=7$ use the OA60 upper for $H$, dropping one parity constraint.

| $i$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| $N$ |4|168|1428|29440|536620|10214792|
| $H$ |0|24|4|360|2808|22008|
| $J$ |2|16|32|232|1976| |

For $2\le i\le6$ enumerate from one label, pairing ordered halves with distinct first and last edges. Tabulate by full parity, counting the first oriented edge at that label. Halve the total and the empty bin for $N,H$. For $J$ take the largest eligible bin **without** halving. This gives
$$
 \begin{aligned}
 Z&=P(N)+P(U_{8:31})+L_{31}(U)<0.109623,\\
 Y&=P(H)+P(E_{8:10})+L_{10}(E)<0.0033355,\\
 T_*&=P(J)+12P(E_{7:10})+2L_{10}(E)<0.0099684 .
 \end{aligned}                                                       \tag{4}
$$
Subscripts denote the inclusive range of original indices. For $U$ use $D_1=A,D_2=A^2-6I,D_i=D_{i-1}A-5D_{i-2}$ for $i\ge3$ with graph adjacency $A$. This subtracts walks reversing at the last step. The squared row norm at 31 is $3247262939738794018428555744345360852990$. For $E_{7:10}$ the bounds are $(212622,1437186,10331846,78367022)$. The [exact replay](tensor103.py) groups paths by a 64-bit value formed by XOR of a fixed integer per label traversal and one integer for the final vertex. Any collision only **increases** the sum of squares. No randomness or assumption on these integers enters. It enumerates $6\cdot5^9$ paths at the largest lifted length. The packed coordinate stride 128 in the separate ordinary recursion exceeds the maximum possible coordinate difference 62.

The resulting $M<0.004736$. The older price $Y+2Z^2/(1-2Z)$ exceeds $D$ with these same bounds. For the first inequality of (3) use $p_{4/5}=38/195$ and $e^x\le1+x+x^2/[2(1-x/3)]$ at $x=0.002+4D$ by the Taylor series. The product is less than $0.19899942$.

## 3. Exact cancellation at each time cut

In the normalized expansion mark each face by $z^m$. OA60 §4 deletes one link at a time, giving $\sum_k |[z^k]\log\Xi_B|e^{hk}\le4Bn^3D$ for the normalized partition $\Xi_B$. Indeed the ratio to the partition with the link excluded differs from one in this series norm by at most $D e^{-D}\le1-e^{-D}$, using (3) and deleting the other touched links in the smaller system. The absolute log series thus costs at most $D$ per link. The per-face normalization cancels in the doubling difference.

Give each temporal face an additional mark $x_t^m$ for its time interval $t$ modulo $B$, using the same mark on both lifts. At each fixed degree in $z$ all coefficients are polynomials in the marks. Setting any $x_t=0$ removes all interactions across that cut. The double integral now factors into two identical cut single-period integrals, including the spatial faces at every row exactly once. Unused temporal links have Haar integral one. Thus every surviving monomial of $2\log\Xi_B-\log\Xi_{2B}$ must use every $x_t$.

At one actual time interval take a graph whose vertices are the temporal links and whose edges are the distinct temporal plaquettes there of positive harmonic degree. A degree-one vertex kills the integral, since the single incident positive-degree character integrates to zero in that link. Therefore any nonempty contributing graph has a cycle. It is a subgraph of the simple spatial nearest-neighbor graph, whose girth is four. Each used interval costs at least four degrees. The same lower bound on each positive mark exponent persists under products and sums in the formal logarithm. This argument includes a mark shared between the two lifts. Setting all marks back to one therefore leaves no coefficient below $4B$. Only the original single-variable norm bound is needed. Summing its two tails gives (1). Positivity gives the first inequalities there. At fixed even $n$, every nonleading eigenvalue $r$ of $R$ satisfies $r^B\le \exp(16DBn^3 e^{-4hB})-1$. Taking even $B$th roots gives (2) by spectral resolution.

## 4. Adverse tests and scope

Run `OPENBLAS_NUM_THREADS=1 python -B -W error tensor103.py` with Python 3 and NumPy. Direct walks without a split verify the entire parity histogram through length eight. For two independently sampled uniform length-six walks marked at the same label the probability of equal parity is $53/1176$. Reusing a walk gives one. This comparison is a test of the counted set, independent of the Wilson integral. For probability $p$ the independent Bernoulli average with $\lceil 1/(p\epsilon^2\zeta)\rceil$ pairs gives relative tolerance $\epsilon$ at failure probability $\zeta$ by Chebyshev. There is no Wilson posterior sampling in the proof. A prescribed parity bound is uniform over all earlier walks and uses a maximum. It cannot be replaced by that average.

A two-level transfer with excited eigenvalue $e^{-ag}$ gives normalized waited return $e^{-ajg}$ for every wait. Replacing $g$ by $L^{-2}$ makes that return tend to one at fixed positive physical duration $aj$ as $L\to\infty$. The bound (2) excludes such a line here. It also eliminates every positive finite-energy signal under refinement within this interval. For $aB\sim C_*\log L$, $L=an\to\infty$, $a\to0$, (1) tends to zero, whereas the massless Bose modes with $0<|2\pi k/L|\le1/(aB)$ contribute at least order $(L/(aB))^3$ to log heat. [GA30](activation30.md) still requires its own nontrivial matching, density and vacuum analysis. Taking absolute values of individual face monomials still fails for $\beta\ge4$ by OA60 §5. The squarefree winding family already has four or more degrees on every cut and survives this cancellation. That obstruction leaves cancellation between different face assignments of the same total degree open.

## 5. Check on the first surviving degree

For the common scalar grading of §3 the coefficient at degree $4B$ is exactly
$$
  [z^{4B}](2\log\Xi_B-\log\Xi_{2B})
       =6n^3\left( I_2(\beta)/I_1(\beta)\right)^{4B}.                 \tag{5}
$$
After the mark cancellation the only remaining possibility has four fundamental temporal faces per mark and no spatial faces. Each used interval has just one elementary square as its cross section by the girth test and $n\ge64$. In any nonconstant partition factor in the formal log, a spatial link of this square must be used in the next interval too, since only those two temporal faces can touch it. Thus the cross section is constant through the whole actual period. This excludes the double and all higher products in the single logarithm. Each of the $3n^3$ elementary spatial squares gives a closed tube. With $P=4B$ faces there are $2P$ edges and $P$ vertices. Orient the tube coherently. Each fundamental face contributes $2I_2/I_1$ times its trace, each edge contracts with factor $1/2$ by fundamental orthogonality and each vertex leaves a free index of size two. This proves (5). Thus raising the degree cutoff beyond $4B$ would require separate treatment of actual nonzero terms.

## 6. A ceiling for this particular estimate

Even perfect enumeration cannot extend **this** test to $\beta\ge0.813$. More precisely keep $5q<1$, $D\ge Y$ with the one-walk price above and $(I_2(\beta)/I_1(\beta))e^{h+4D}\le q$ with $h\ge0$. The 24 even based walks of length six alone require $Y\ge48q^6$. Consequently
$$
 \frac{I_2(\beta)}{I_1(\beta)}\le q e^{-192q^6}
 \le\frac{1/5}{1+192/5^6}<\frac{b}{4+b^2/6},\qquad b=813/1000 .
$$
The function in the middle is bounded as stated since $q e^{-192q^6}$ increases up to $1/5$, and the last comparison is rational. But $I_2/I_1$ increases in the positive coupling, being the mean of one coordinate of the exponentially tilted Haar unit quaternion, with derivative its variance. At $b$ the Bessel recurrence $I_j-I_{j+2}=2(j+1) I_{j+1}/b$ and positivity give $I_3/I_2<b/6$, hence $I_2/I_1>b/(4+b^2/6)$. This contradiction concerns the scalar exponential charge and the geometric long-walk sum together. It places no upper limit on the coupling for which the actual operator contracts.

## 7. Primary sources and decision

Started from [the preceding tensor comparison](tensor102.md), [the posterior tail](tail102.md), [the handoff](sources102.md), [GA30](activation30.md) and the earlier strong-coupling work. The default-branch and open-PR queries for Wilson parity walk doubling returned no hits. A single-link self-avoiding influence test appeared too costly against OA60. The endpoint comparison instead keeps the discrepancy in the walk expansion. The line geometry originates with Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov as credited in OA60 §7. The [abstract of José Cláudio da Silva Junior](https://aixiv.online/abs/2612.06467) mentions nonbacktracking counts and a cavity recursion. No estimate from the abstract is used. Jens Langelage, Gernot Münster and Owe Philipsen, [§2.1, Fig. 1 and (13)–(14)](https://arxiv.org/pdf/0805.1163#page=6), count one fundamental tube with weight $a_f^{4N_t}$ per spatial position and orientation in the finite-temperature subtraction. The caps distinguish the longer graph there. Equation (5) checks the two finite periods directly. No priority inference.

I inspected these further passages of the OpenAI preprints at revision d8a83e95f2784780115951f4e26343f0de305676. The checks concern individual proof steps. No number-theoretic claim or full proof verification is assumed.

* [Euclidean geometry, width.tex 355–441](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L355-L441). With a fixed menu of ratios $T\le1/2$ and $h'=Th+o(h)$ the decrease in squared log pays the denominator $2h'$ in the batched gap. The bounded number of types makes charging one substitution per batch possible. Here the half paths sharing one endpoint and parity are counted together before taking a square. For nonnegative counts even merging distinct such classes gives an upper bound.
* [Arithmetic tensor geometry, 2865–3065](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2865-L3065). The compression lemma assumes a modular $k$-flat and absence of a $(k+1)$-flat. The local substitution uses a weighted squared-distance bound at every modular spectral point. Cauchy against the demand norm and the optimizer $u_e=\lambda q_e d_e/t$ give a strict margin before taking a rational net, with $t=0$ separate. The finite list is simultaneous although the optimal choice can vary. Our tail estimate instead uses actual squared counts and a parity translation of norm one.
* [Adelic comparison, 16326–16450](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16450). A common sample is rescaled at different dyadic levels. If each success has limiting probability at least one half, so does the intersection of the decreasing unions of successes past each threshold. A support point with infinitely many successes preserves each finite indicator cylinder with positive limiting probability. Independence across levels is unnecessary. Our maximum over prescribed parities must work for the actual prefix, with no choice of a fresh endpoint law.
* [Simultaneous adelic comparison, 8850–9042](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8850-L9042). With continuous height, strictly increasing input radii and a compact interior mesh, a violating product has sum of nonnegative line deficits below the chosen bonus. The extra final line gives a positive gap beyond the last interval. Choosing the mesh before scaling all jumps puts every violating barycenter in the enlarged angular window. Here the temporal cuts impose simultaneous degree floors by a separate Haar argument.
* [Dedekind application, 11204–11354](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11204-L11354). At the integral correction step the submodule known on the profile is invariant under multiplication by each letter. Cell confinement gives directness by comparing the other cells on the selected open cell and its complement. Products formed before quotienting give commuting level shifts through degree $2k$. Copying by degree loses idempotence of the bit operator. In our finite lift each edge acts by two commuting involutions on the parity register. Compressing it is used solely for a nonnegative squared upper. Earlier compression which decided that the discrepancy had vanished could end a block incorrectly.

The next test is to sum complete groups of terms at fixed temporal marks **before** taking absolute values. The price above already needs $5q<1$ to sum the unlifted long walks. It supplies neither suppression of arbitrary posterior caps at weak coupling nor the physical estimate on a nontrivial matched trajectory.
