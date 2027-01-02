# Repo search

Row 2160, research text by Codex at `c206f2912`. The supplied assignment follows the pinned FINISH table. The target-specific prior digest is absent. No second owner appears in `library/open-registry.md`, `library/open-core.md` or `library/l17c.md`.

- **CITED.** Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for CPSRATE, Cao–Park–Sheffield, 2307.06790, symplectic Weingarten, absolute map or surface weights, connected-surface growth, dense matching profiles and pairing entropy. The five ref tips in that order were `8b11ae2bb95e`, `f76f6c649cff`, `89faef229ff6`, `1e70c7211a2c` and `c73ad7b177d9`. Main's `research/mass-gap/ROWS.md:29,79` asks about fixed-rank positivity and lists string trajectories for a literature search. `research/mass-gap/library/prior/gap-lit.md:25` and `research/mass-gap/library/prior/gap-math-lit.md:83` cite the finite-matrix representation at every positive coupling. `research/mass-gap/library/gap-skeleton-max.md:386,413` and `research/mass-gap/library/gap-skeleton-max-b.md:430` identify signed weights as the obstacle to extracting decay. The focused growth search returned no hit on the five refs. A wider pairing search also returned integer/binomial resource estimates in the bus notes. The November 8 digest points to PR 10114's `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149`, a positive one-step centered loop correlation from a rank-one convolution bound.
- **CITED.** Row 1886, `library/gap-strong-cluster-astra62.md`, classifies supports with no free link through eleven faces and evaluates their character activities. Rows 2097/2101 and 2116/2117 give the singlet tight frame and the cube normalization. Carbon (agy), row 2016, and Neon (agy), row 2105, supply the four link colours. Rows 2118/2119 give the relaxed walk's fixed-torus threshold $4/5$. Rows 2133/2134 use a fixed exterior. Row 2157 gives zero for its winding profile, the four-strand Gram test, a finite-volume absolute bound and the signed-marker estimate $|\operatorname{Cov}_{71/100}(u_p,u_q)|\le730000e^{-R/2000}$ on even periods at least 26. Row 2158 checks that forest estimate. The two distinct established endpoints are full KP at $353/500$ (2152/2154) and plaquette clustering at $71/100$ (2157/2158). The weak endpoint is existential.
- **CITED.** The full-read index, `library/sa-index/chunk-01.md`, `library/sa-index/chunk-02.md` and `library/sa-index/obligations.md:38–45`, leads to `YM4_sketch_500.tex:246–270,340–359,1150–1158,1271–1284,1315–1328,2206–2239`. Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the marker partition formula, the rooted theorem conditional on its activity estimate, and the one-link Bessel formula GL3. The outline calls the activity estimate “a separate analytic task.” CA-I, `theorem_0_complete_account_raw_I.tex:2704–2711`, excludes a mass gap from its assertion. The account citations use revision `31a47c543775`. Balaban's regular-background estimates enter the other route as described in `library/lit-balaban.md`, §0. The map formula here belongs to Sky Cao, Minjae Park and Scott Sheffield, symplectic Theorem 6.29, using the conventions transcribed in row 2157. [Original paper](https://arxiv.org/abs/2307.06790).

## Criteria fixed before calculation

1. Identify the objects inside the absolute value and the order of the one-plaquette normalization and connected subtraction. Calibrate them on the cube, two cubes and tubes, including the common-link Haar integral. A mismatch requires resolving the definitions before using a rate.
2. Seek a lower bound first. A positive-weight family with certified divergent absolute sum on an allowed torus rules out its root price at that coupling. Extending a refutation to all β ≥ 4/5 requires control over that range. Compare any threshold with the two-colour walk range.
3. An upper bound must cover all nonzero terms, include the link charge, and pay the actual root price uniformly over even periods at least 26. A finite list of weights or an exponential rate alone cannot certify this.

**Finding.** The rooted sum of individual map moduli grows faster than $(26/25)^V$ for $\beta\ge7/10$, with $V$ sites. This is a counterexample to CPSRATE at both $4/5$ and $1$.

## What survives the logarithm

**PROVED.** Use row 2157's independent markers $t_p$. For distinct marked faces $S$, the coefficient of $\prod_{p\in S}t_p$ in $\log\Xi$ is the joint cumulant of $h_p=e^{\beta u_p}/A-1$, where $u_p=\operatorname{tr}(U_p)/2$ and $A=\int e^{\beta u}\,dg$. Label the $k_p$ Taylor copies temporarily. Since $\Xi(0)=1$, there is no remaining volume denominator in this coefficient. The full block has coefficient $1$. A proper partition of $S$ uses link matchings separately inside each block. Replacing a power by its scalar mean also isolates that physical face. Thus a matching diagram in which all copies communicate has exactly its original coefficient in the connected subtraction for $|S|>1$. Copy permutations preserve signs and connectivity. The Taylor factors $1/k_p!$ remove the temporary labels. This selects a subset for a lower bound on the sum of individual map moduli. The fully summed coefficient $|[\prod t_p]\log\Xi|$ can be smaller.

**CITED and checked.** In CPS conventions both orientations of each face give $\beta=8\beta_{\rm CPS}$ for $N=2$. Fundamental and conjugate traces agree for $\mathrm{Sp}(1)=\mathrm{SU}(2)$. Each copy therefore contributes $\beta/2$ times an ordinary trace before its Taylor factorial. Haar on the unit quaternions has scalar coordinate $\cos\theta$ with density $2\sin^2\theta/\pi$. Integration by parts gives $M_{2s}/M_{2s-2}=(2s-1)/(2s+2)$, so $M_2=1/4$, $M_4=1/8$, $M_{10}=21/512$. At two strands the singlet projector has coefficient $1/2$ since its vector has squared norm two. These tests fix $A=1+\beta^2/8+\cdots$ and the matrix integral normalization independently of the large profiles.

## Cube, two cubes and tubes

**PROVED.** For one copy of every plaquette on a connected closed orientable unbranched sheet there is one matching at each link end. Each link contributes $1/2$ and each vertex has one index loop of value two. If the sheet has $F$ squares and Euler characteristic $\chi$, the connected absolute weight is $2^\chi(\beta/(4A))^F$. In the character expansion the corresponding colour-one weight is $2^\chi r_1^F$ by GL3, since the coefficient of $\chi_1$ is $2r_1$ with $r_1=I_2/I_1$. Its linear term is $\beta/2$, as $2M_2=1/2$. Replacing the bare Taylor coefficient by the full character coefficient sums higher Taylor powers with signs.

| Single-copy profile | Exact weight with $z=\beta/(4A)$ |
|---|---:|
| Elementary cube | $4z^6$ |
| Straight or bent two-cube exterior, common square removed | $4z^{10}$ |
| Common square retained once | $0$, three strands on each rim link |
| Embedded straight capped tube of length $n$ before wrapping | $4z^{4n+2}$ |
| Tube with unit-square cross section winding along a period $L$ | $z^{4L}$ |
| Uncapped tube with free end rims | $0$, one strand on each end link |

The colour-one answers for the first two rows are $4r_1^6$ and $4r_1^{10}$. In particular the first reproduces row 2117. For a higher common character label $k$, Schur integration forces the same label across an unbranched sheet and gives $(k+1)^\chi r_k^F$. Those are signed groups in the Taylor representation. Row 1886 supplies the support classification through eleven faces for such nontrivial character labels.

**PROVED.** At a four-strand link use row 2157's rephased pair tensors $v_i$ with $G_{ii}=4,\ G_{ij}=-2$ for $i\ne j$. Direct contraction of two copies of the alternating tensor gives the diagonals. The relation $\sum_i v_i=0$ fixes the off-diagonals. Thus $G^+=G/36$. For two doubled faces meeting just at this link, the two private paths select matching 1. In lexicographic endpoint order the nine signed numerators are $(64,16,16,16,16,-8,16,-8,16)$ over $36\cdot64$. Their absolute values give every map on this profile. The signed mass $1/16$ equals the product of means, and the absolute mass is $11/144$. Only the first diagram is disconnected. The eight genuinely connected diagrams have absolute mass $7/144$ before the Taylor factors. Their signed sum is $5/144$. The cumulant also subtracts a product on the disconnected diagram. For two Taylor copies per face the common multiplier on these half-trace integrals is $\beta^4/((2!)^2 A^2)$. For two cube shells meeting just at one link, single copies throughout, multiply their product sheet weight by the displayed numerators divided by $144$. Thus the eight connected map moduli total $(7/9)(4z^6)^2$. Cubes meeting only at a vertex have no connected map.

**PROVED.** For two cubes with a shared face retained twice, take one copy on each of the ten outer faces. The two five-face caps each give $2^{-4}\chi_1(g)$ at the common rim. This follows by contracting across a disc, or by four Schur convolutions. On the four links of the rim choose two endpoint matchings each. Read the eight matchings cyclically as $i_1,\ldots,i_8\in\{1,2,3\}$. The modulus for each word is
$$
 \frac{\beta^{12}}{2!\,2^{12} A^{11}}\,
 \frac{2^{-8}}{36^4}\prod_{s=1}^8 |G_{i_s i_{s+1}}|,\qquad i_9=i_1.
$$
Here $|G|$ denotes entrywise modulus. The factor at a link is $|G|/36$, and the corner between links contracts the same four boundary slots, giving $|G|$. The four pieces are the two caps and the two middle discs. Each matching pairs them into two pairs. Two different matchings together connect all four pieces. Hence exactly the three constant words are disconnected. Before the common factor $\beta^{12}2^{-8}/(2!\,2^{12}A^{11})$, the signed sum is $2$, the absolute sum is $7282/729$, and the genuinely connected absolute sum is $21590/2187$. Indeed $G$ has eigenvalues $6,6,0$ and $|G|$ has eigenvalues $8,2,2$. Take eighth powers, divide the traces by $36^4$, and subtract $3\cdot4^8/36^4$ in the last case. The signed normalization agrees with $\int\chi_1^4=16M_4=2$. The same calculation applies to a bent pair by matching the four slots along its rim. With character labels, row 1886 gives $12r_1^{10}r_2$ for two colour-one caps and a colour-two middle.

### All copy multiplicities on these supports

**PROVED.** On any of the unbranched closed sheets in the table, a positive multiplicity profile has a connected map exactly when all face counts have the same parity. Adjacent faces give this condition at every link. On the two caps with their middle square kept, the parity is constant on each cap, and the two cap parities and the middle multiplicity must sum to zero mod two. Two cubes sharing only one link can have either common parity on each cube independently. Necessity follows at the private links and then at the common links. For sufficiency in all cases, choose endpoint matchings with one alternating cycle at every occupied link. This joins every incident copy, and the face support is link-connected. The same argument covers an uncapped tube with positive even counts on its boundary faces. Parity must be tested at its free ends as well as between its faces.

Here is an exact integer formula for the *total* connected absolute weight of every such profile. It is also a way to evaluate higher multiplicities without listing symplectic maps. Assign a commuting variable $Y_{ve,ab}$ to every incident vertex-link pair and bits $a,b\in\{0,1\}$. For a face $p$, let
$$
 D_p(Y)=\sum_{a:\mathrm{corners}(p)\to\{0,1\}}
         \sum_{b:\mathrm{sides}(p)\to\{0,1\}}
         \prod_{v\in e\subset\partial p}Y_{ve,a(v)b(e)} .
$$
The product uses the eight corner-side incidences of that face. Apply the linear functional $W$ to monomials by replacing every variable power of odd degree by zero and every power of even degree $2h$ by $(2h-1)!!$, with value one at degree zero, then multiplying the replacements. Put $U(k)=W(\prod_p D_p^{\,k_p})$, $U(0)=1$. To obtain $J(k)$, fix a physical face $b$ with $k_b>0$ and use
$$
 J(k)=U(k)-
 \sum_{\substack{0\le u\le k,\ u\ne k\\u_b\ge1}}
 \binom{k_b-1}{u_b-1}\prod_{p\ne b}\binom{k_p}{u_p}\ J(u)\,U(k-u).
$$
Then the desired absolute weight of all genuinely connected maps at $k$ is
$$
 J(k)\prod_{p:k_p>0}\frac{(\beta/2)^{k_p}}{k_p!\,A}
          \prod_{e:j_e>0}\frac1{((j_e+1)!)^2},
 \qquad 2j_e=\sum_{p\ni e}k_p .                                    \tag{S}
$$
This formula applies to at least two physical faces with one marker each. For a single marked physical face the scalar subtraction cancels its coefficient.

To verify (S), the bit $a$ follows a vertex index loop and the bit $b$ follows a cycle of the two matchings at a link. At a link end, slots can pair precisely when both bits agree. In each class of $2h$ slots there are $(2h-1)!!$ choices. Thus $U(k)$ counts the two choices of bit on every loop, summed over all diagrams on labelled copies, with no link denominators included. The component containing a fixed copy of $b$ has some multiplicity vector $u$. The binomial factors choose its other labels. All pairings and bits then factor over the two disjoint sets of copies, even when they use the same physical link. Removing the proper possibilities proves the recursion. Applying the shared-link denominator only at the end is essential.

For clarity, on the cube through total degree twelve the admissible positive profiles in (S) are the all-one profile with $0,1,2$ or $3$ extra *pairs* distributed in every way over its six faces, and the all-two profile. On a two-cube exterior through that degree they are all ones with at most one extra pair. With the middle square kept, the sole profile through degree twelve is the doubled middle. With an edge contact it is the two single-copy shells. Formula (S) includes the placement of each extra pair. Its component recursion uses the raw $J(u)$ even when the selected component lies on one physical face.

On any of the closed tubes or exterior shells, tripling just one face gives the four-strand ring above. Its four pieces are the connected punctured surface and three copies of the missing square. The connected absolute coefficient before the face factors is $2^{\chi-F}(21590/2187)$. The factor $2^{\chi-F}$ is fixed by filling the hole with a single disc, for which the rim integral is $\int\chi_1^2=1$. This gives $10795/17496$ on the cube and $10795/279936$ on the two-cube exterior. Together with the single-copy formulas this evaluates every positive multiplicity profile on a two-cube exterior through degree twelve. Two disjoint tripled opposite faces on the cube give $2^{-4}(21590/2187)^2$. The four unchanged faces form a connected belt, and each rim joins its three discs to that belt independently.

**ARGUED, supplemental numerical evaluations.** The [complete cube table](../ym4d-cpsrate/profiles.out) lists all eleven symmetry classes through degree twelve. Each entry multiplies $\prod_p(\beta/2)^{k_p}/(k_p!A)$. The [exact integer evaluator](../ym4d-cpsrate/profiles.py) contracts the vertex tensors and then counts the component of a distinguished copy. Equation (S) is a hand-derived exact expression for each class. The printed fractions beyond the hand evaluations are diagnostics. The rate proof uses none of these machine evaluations.

For the marker interpretation one may also collect equal full diagrams across the cumulant subtraction, even when a diagram itself is disconnected. For $|S|\ge2$ the cumulant of the centered powers equals that of the uncentered powers because a joint cumulant with a constant argument vanishes. In the source logarithm a constant contributes a linear term in its own source. For a full diagram, partition its *physical faces* into blocks $B$. Keep just the partitions $\mathcal P$ for which both matchings at each link preserve the blocks' slots. Relative to its raw signed coefficient the multiplier is exactly
$$
 \sum_{\mathcal P}(-1)^{|\mathcal P|-1}(|\mathcal P|-1)!
 \prod_e\left(\frac{(j_e+1)!}
 {\prod_{B\in\mathcal P}(j_{e,B}+1)!}\right)^2 ,
 \qquad 2j_{e,B}=\sum_{p\in B:p\ni e}k_p .
$$
Indeed all tensor numerators factor over such a partition. Only the denominator changes on splitting a shared link. For a connected map this multiplier is one. In the shared-link table the first signed contribution after subtraction is $1/36-1/16=-5/144$. Its modulus plus those of the other eight is $1/12$, while the eight genuinely connected ones give $7/144$. In the doubled-middle example only the constant word pairing the two caps together separates off a physical face. In the units used above its coefficient changes from $(4/9)^4$ to $(4/9)^4-1$. The full signed coefficient after centering is one and the sum of all corrected diagram moduli is $71587/6561$. The lower bound below uses only diagrams with multiplier one. Both readings of whether to include disconnected correction diagrams therefore give the same obstruction.

## A lower bound from maps occupying the whole torus

**PROVED.** A torus with $V$ sites has $4V$ links and $6V$ geometric plaquettes. Fix any root link. For every $\beta\ge7/10$ the uncharged absolute mass of genuinely connected maps through that link exceeds $(26/25)^V$. The maps used below occupy every physical plaquette exactly once in the *marker*, with at least two Taylor copies on each. In particular, the bound concerns squarefree marker terms and grows along $(\mathbb Z/(2m)\mathbb Z)^4$, $m\ge13$.

### The positive measure used to count the maps

Orient physical links from even sites to odd sites for this calculation. Even periods make this possible. Write inverse matrices using $g^{-1}=\epsilon^{-1}g^{\mathsf T}\epsilon$. At every corner of an oriented square exactly one of the adjacent matrices was inverted. The corner then carries one alternating tensor, up to sign. Face reversal preserves this multilinear tensor even before Haar integration. For arbitrary two-by-two matrices, adjugation reverses products, preserves traces and squares to the identity. Substitute a distinct matrix for each face occurrence to obtain coefficientwise equality on reversing a face. At a link with $2j$ occurrences let $\pi,\sigma$ be the two endpoint matchings of its slots. A link with odd incidence has no matching.

**CITED and applied.** For the pairing tensors as columns of $B$, the singlet frame identity $BB^*=(j+1)!\,P_{\rm inv}$ is in rows 2097/2101 and 2116/2117. In particular $G=B^*B$ has $G^2=(j+1)!\,G$. The canonical symplectic projector uses $G^+=G/((j+1)!)^2$. For a normalization check, the trace of $BB^*$ is $(2j-1)!!\,2^j$. Division by the singlet dimension $\binom{2j}{j}/(j+1)$ gives $(j+1)!$. The signed two- and four-strand projectors were checked above.

**PROVED.** Let $c(\pi,\sigma)$ count the cycles of the two superposed matchings, including a doubled pair as one cycle. Their Gram entry has modulus $2^{c(\pi,\sigma)}$. At a physical vertex $v$, the fixed wiring by face corners and the endpoint matchings form alternating cycles. Denote their number by $\ell_v$. Every such cycle contracts an even number of alternating tensors. Its trace has modulus two because $\epsilon^{\mathsf T}=-\epsilon$ and $\epsilon^2=-I$. Thus the full modulus at fixed matchings consists of the face factors $(\beta/2)^{k_p}/(k_p! A)$, the factors $2^{c(\pi_e,\sigma_e)}/((j_e+1)!)^2$ at links, and $\prod_v2^{\ell_v}$. This gives the exact individual weight for arbitrary copy profiles, including higher multiplicities on the small supports above. For a single ordering of the slots, two copies belong to one map component if their sides are joined by a cycle at a physical link, or by a chain of these incidences through plaquette copies. A blue link polygon connects every incident side in one such cycle.

For fixed $\pi$, sum $z^{c(\pi,\sigma)}$ over $\sigma$. Remove one slot and its $\sigma$ partner. Choosing its $\pi$ partner closes one cycle. Each of the $2j-2$ other choices splices two $\pi$ pairs into one. On the remaining slots the same calculation applies. The polynomial is $z(z+2)\cdots(z+2j-2)$. There are $D_j=(2j-1)!!$ choices of $\pi$, by choosing a partner successively. Hence the total unnormalized weight $\sum_{\pi,\sigma}2^{c(\pi,\sigma)}=D_j 2^j j!=(2j)!$. The sum of the link moduli is exactly
$$
 C(j)=\frac{\binom{2j}{j}}{(j+1)^2}.
$$
It gives $1/2$ and $2/3$ at two and four strands. In the rest of the count use independent link pairs, each sampled with probability $2^{c(\pi,\sigma)}/(2j)!$. This is a finite counting identity. The factors $C(j)$ restore the actual weights.

Two probabilities will enforce connectivity. The chance of one cycle at a link is $1/j$, since the linear term contributes $2^j(j-1)!$ at $z=2$ out of $2^j j!$ per first matching. The chance that both matchings preserve a prescribed $2h$-slot subset is
$$
 \frac{(2h)!(2j-2h)!}{(2j)!}=\binom{2j}{2h}^{-1}.
$$
The chance is zero for an odd subset. Both formulas use the weighted distribution, including all pairing multiplicities.

### Forcing one connected map

**PROVED.** Take the four link colours of Carbon and Neon as verified in rows 2116/2117. Each face has one link of each colour. At every site each colour has one positive outgoing link and the opposite incoming link on the same axis. Call two distinct colours red and blue. Each colour has $V$ links. For every red link require one cycle of its two matchings. Every face copy is incident to exactly one red link, so all copies are now joined within $V$ groups, one per red link.

The plaquette adjacency through links of the three colours other than blue is connected. The retained links connect the lattice because the other three sides of a square join the endpoints of each deleted link. At each site the six retained rays form three opposite pairs. Perpendicular retained rays belong to one square, and opposite retained rays can be joined through a perpendicular one. This connects all retained links by squares, and each square has a retained side. Contracting red groups preserves this connectivity. Greedily select a link of the two remaining colours meeting two or more current groups, and merge all groups at it. This ends after at most $V-1$ distinct selected links. The selection depends only on the lattice.

At such a link the slots fall into six physical face groups with $k_i\ge2$ slots each. Require the graph on the six groups induced by the two matchings to be connected, allowing free travel inside each group. A disconnected graph has an invariant union of $s$ groups, $1\le s\le3$. Use one side of each complementary cut. The binomial coefficient counting that cut is at least $\binom{12}{2s}$ since each side has at least twice its group count in slots. The binomial coefficient is increasing in either side size with the other held fixed. The union bound gives failure probability at most
$$
 6/\binom{12}{2}+15/\binom{12}{4}+10/\binom{12}{6}
 =1/11+1/33+5/462=61/462<1/7.
$$
The red-link condition already connects all copies of each physical face. Thus each selected link effects its prescribed merge. All copies are connected on this event. The probability of the event is at least $(6/7)^V\prod_{e\ {\rm red}}1/j_e$. These maps survive the marker and one-face subtractions as shown above.

### Keeping the vertex index sums

**PROVED.** Reserve the positive outgoing blue link from each vertex $v$. These are distinct physical links and no connectivity event uses them. Condition on all endpoint matchings except the matching at the chosen end of each reserved link. Each unexposed matching occurs at just one vertex and one physical link. The conditional laws are independent. At vertex $v$ the other matchings and the corners leave a pairing $\gamma$ of the $2j$ loose ends, possibly with extra closed loops. The matching $\sigma$ at the opposite end of the chosen link is fixed. The matching $\pi$ yet to expose has probabilities proportional to $2^{c(\pi,\sigma)}$.

Expose the partner of a fixed slot in $\pi$. The $\sigma$ partner has weight two, every other partner one, out of total weight $2j$. This follows from the splice recurrence above. The $\gamma$ partner closes a vertex loop, so with $h$ pairs remaining the conditional probability of gaining this loop is at least $1/(2h)$. After either choice splice both reference matchings on the remaining slots, skipping a closed pair where appropriate. At the last pair the gain is certain. Conditional induction gives
$$
 \mathbb E[2^{\ell_v}\mid\hbox{fixed matchings}]
 \ \ge\ H(j):=2\prod_{h=2}^j\left(1+\frac1{2h}\right).
$$
Dropping other already closed loops only lowers the bound. In particular $H(1)=2$, as at an ordinary sheet vertex. Combining the independent conditional estimates with the connectivity event gives the following lower bound at each profile with even link incidences:
$$
 (6/7)^V
 \prod_p\frac{(\beta/2)^{k_p}}{k_p!\,A}
 \prod_{e\ {\rm red}}\frac{C(j_e)}{j_e}
 \prod_{e\ {\rm blue}} C(j_e)H(j_e)
 \prod_{e\ {\rm other}} C(j_e).                                      \tag{1}
$$

### Summing the even-incidence profiles

**PROVED.** The incoming ratios of $C(j)$, $C(j)/j$ and $C(j)H(j)$ for $j\ge2$ are respectively
$$
 \frac{2j(2j-1)}{(j+1)^2},\qquad
 \frac{2(j-1)(2j-1)}{(j+1)^2},\qquad
 \frac{(2j-1)(2j+1)}{(j+1)^2}.
$$
Each is a product of two positive increasing factors after dividing each numerator factor by $j+1$. Thus for each sequence $f$ and its incoming ratio $r=f(13)/f(12)$ one has $f(j)\ge f(13)r^{j-13}$ for $j\ge6$. This follows by multiplying consecutive ratios on either side of 13. Write
$$
 q=325/98,\qquad t=150/49,\qquad d=675/196,\qquad
 s=\sqrt{q^2td},\qquad x=s\beta/2.
$$
Here $q,t,d$ correspond respectively to an ordinary, a red and a blue link. Each face has two ordinary sides, one red and one blue. Consequently the product of all ratio powers in (1) contributes $s^{\sum_p k_p-26V}$. All $j_e\ge6$ because every one of the six incident faces has at least two copies.

Let $\partial$ be the cellular boundary from plaquettes to links over $\mathbb F_2$ and let $r$ be its rank. The link incidence map to sites on the connected graph has rank $V-1$ by a spanning tree. Its kernel has dimension $3V+1$. The sum mod two on links crossing a fixed periodic seam vanishes on every plaquette boundary and equals one on a loop winding once in that direction. Therefore $r\le3V$. Sum (1) over $k_p\ge2$ with $\partial(k\bmod 2)=0$. The indicator of this event is $2^{-r}\sum_{\xi\in{\rm row}(\partial)}(-1)^{\xi\cdot k}$. This follows by pairing characters of opposite signs when any parity equation fails. Each face factor in that sum is either $e^x-1-x$ or $e^{-x}-1+x\ge0$. Keeping the zero character and using $2^{-r}\ge8^{-V}$ gives
$$
 \sum_{\text{chosen connected maps through the root}} |w|
 \ \ge\ \left[
 \frac{6H(13)}{7\cdot8\cdot13}
 \frac{C(13)^4}{s^{26}}
 \left(\frac{e^x-1-x}{A(\beta)}\right)^6
 \right]^V .                                                       \tag{2}
$$
The finite character sum can be interchanged with the product of the convergent one-face exponential series. The same lower bound holds with $e^x-1-x$ replaced by $\sum_{k=2}^{K}x^k/k!$ on restricting every face to $k\le K$ for even $K$. Taylor's integral remainder for $e^{-x}$ gives $\sum_{k=0}^{K}(-x)^k/k!\ge e^{-x}$, so all parity characters still contribute nonnegative products.

### Rational constants and coupling range

**PROVED.** At $\beta_0=7/10$ the following estimates suffice even with $K=12$. From the ratios above,
$$
 s^2=\frac{5347265625}{46118408},\qquad
 \frac{231}{2}<s^2<116,\qquad s<54/5,\qquad x>94/25 .
$$
For the last bound use $(376/35)^2<231/2$. Directly $\binom{26}{13}=10400600$, so $C(13)=371450/7>53000$. The product for $H$ gives
$H(13)=36\binom{26}{13}/4^{13}=11700675/2097152>11/2$.
The successive ratios of the terms of $A$ from the moment recurrence are $\beta_0^2/[(2j)(2j+2)]\le49/800$ for $j\ge1$. Hence $A\le800/751<16/15$.

For $k=2,\ldots,12$, lower bounds on $100(94/25)^k/k!$ in order are
$$
 706,\ 884,\ 830,\ 624,\ 391,\ 210,\ 98,\ 40,\ 15,\ 5,\ 1.
$$
Start at $b_1=376$ and take $b_k=\lfloor94b_{k-1}/(25k)\rfloor$. Rounding downward proves the bounds by induction. They sum to $3804$. Thus $(\sum_{k=2}^{12} x^k/k!)/A>38\cdot15/16=285/8$. Write this ratio as $w$. Since $116^3=1560896$ and $2\cdot116^3<59\cdot53000$,
$$
 \frac{C(13)^2 w^3}{s^{13}}>
 \left(\frac{2}{59}\right)^2\left(\frac{285}{8}\right)^3\frac5{54}
 =\frac{4286875}{891136}>\frac{24}{5}.
$$
The bracket in (2) with the truncation consequently exceeds $(6/7)(11/2)(24/5)^2/104=2376/2275>26/25$. These integer comparisons, the three monotone ratios and the finite counting argument provide a hand proof.

For $\beta>0$, $A'(\beta)/A(\beta)\le1$ since $u\le1$. Meanwhile
$$
 \frac{d}{d\beta}\log(e^x-1-x)
  =\frac{s}{2}\frac{e^x-1}{e^x-1-x}>\frac{s}{2}>1 .
$$
The untruncated bracket increases for all positive $\beta$. This proves the claimed lower bound for every $\beta\ge7/10$, including both $4/5$ and $1$.

At $7/10$ the truncated family has total Taylor degree $n$ between $12V$ and $72V$. At least one degree has rooted mass greater than $(26/25)^V/(60V+1)$. Taking the supremum over allowed volumes at each degree, then the limsup of the $n$th roots, gives a growth rate at least $(26/25)^{1/72}>1$. Per occupied physical plaquette the lower rate is $(26/25)^{1/6}$. The same degree bound holds up through $\beta=2$, including $4/5$ and $1$. Every term in the finite numerator has degree at least two, so its logarithmic derivative in $\beta$ is at least $2/\beta$, while $A'/A<1$. At any fixed larger coupling the strict slack in (2) persists for some finite even $K$ by monotone convergence of the zero-character sum. The same argument gives a degree growth rate greater than one there. Each map uses all $4V$ links. A nonnegative link charge can only increase this mass. For the usual price $a$ per root link, the charged contribution on each allowed torus exceeds $e^{4Va}(26/25)^V>a$ for every $a\ge0$, since $e^{4Va}\ge1+4Va$.

## Scope and replay

**PROVED in the written argument, awaiting a cross-provider check.** The obstruction occurs at $7/10<353/500<71/100<4/5$. Thus it occurs below even the checked full-KP endpoint for grouped activities. Row 2118's uncharged single-walk series converges there on each fixed torus and reaches its divergence threshold at $4/5$. Row 2157's finite-torus raw absolute bound allows growth in the volume. Equation (2) establishes that growth from below for connected maps after centering. The cancellations in row 2157's signed marker coefficients allow its clustering estimate at $71/100$. The location of the first coupling at which the individual-map price fails remains open below $7/10$. This research row grants no scientific status.

The [small contractions](../ym4d-cpsrate/small.py) reproduce the Haar, cube, tube and shared-link normalizations. The [local pairing and rational checks](../ym4d-cpsrate/rate.py) enumerate through eight slots to test the cut probability and the vertex estimate. All three Python diagnostics ran with exact integers or rational numbers and single-thread limits. Their outputs are [small.out](../ym4d-cpsrate/small.out), [profiles.out](../ym4d-cpsrate/profiles.out) and [rate.out](../ym4d-cpsrate/rate.out).

The [Lean arithmetic replay](../ym4d-cpsrate/CPSRate.lean) targets Lean 4.36.0 with Init and ordinary kernel reduction. Its eight statements cover the moment and cube arithmetic, shared-link sums, doubled-middle sums, cut fraction, link constants, slope bounds, rounded Taylor sum and final site price. The analytic inequalities, component counting and volume argument are written proofs. Local replay was attempted and returned `command not found: lean`. The intended trusted base for those eight statements is the Lean kernel with Init. Each statement has a final axiom query. Replay from the lane directory with `lean -j1 -M 1500 ym4d-cpsrate/CPSRate.lean`.

RESULT: CPSRATE refuted in the written proof, K1 for the individual absolute map weights at every bare SU(2) Wilson coupling β ≥ 7/10, including 4/5 and 1, on rectangular four-tori with every period even and at least 26. The rooted uncharged mass exceeds (26/25)^V for V sites. Cross-provider check and Lean arithmetic replay pending.
