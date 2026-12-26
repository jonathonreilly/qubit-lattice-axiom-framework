# AH192. A repeatedly smeared Wilson loop loses even its adjoint reading

26 December 2026 UTC. Working argument on the finite tori of [CT192 (3)](corridor192.md), same lineage. A Haar rotation applied **before** repeated smearing need not act by multiplication on the final product. A small local derivative error suffices, because the product in one accepted interval has a fixed Haar component. The result covers bounded measurable functions of the whole loop holonomy. It does not cover all functions of the surrounding links.

## 1. Statement

Use four-dimensional pure isotropic Wilson SU(2), probability Haar, action $\beta\sum_p h_p$ with $h_p=1-\operatorname{Re}U_p$ in quaternions. Use the ordinary spatial cube times temporal circle of [RC55 §3](rare55.md), all periods even, with four-volume $V\ge\log\beta$. Suppose $\beta\to\infty$ and $\liminf(\log m)/\beta>0$.

Perform $K=o(\log\beta)$ simultaneous rounds on spatial links of a row, or on all spacetime links. Each new link is the unit quaternion in the direction of a convex combination of its old value and its three-edge plaquette staples in those directions. Take fixed deterministic nonnegative weights of sum one, possibly varying by link or round. On zero retain the old link. Use inverses on reversed links. Compare [Rajan Gupta, David Daniel and Jeffrey Grandy, (3.1) and the paragraph following, p. 5](https://arxiv.org/pdf/hep-lat/9304009#page=5) for iterative projected spatial staples in SU(3). Here normalization is on SU(2) and no empirical conclusion enters.

Let $W$ be an ordered product of these final links on a closed path based outside the corridor. Require a single isolated straight passage of length $m$ as in CT192 §1, centered in a transverse cube of side $b=8(K+1)+1$ with two or three transverse directions respectively. More explicitly, use blocks below in the middle half of the passage. There no other portion of the path or its input stencils meets the blocks, and the straight passage's stencils there avoid the transverse boundary. This includes a sufficiently large rectangular loop with the opposite side farther than $2b$. The same proof works if only the indicated side uses the averaging.

Take $L=\lceil\sqrt\beta\rceil$, $r\asymp m/L$ length-$L$ blocks in this middle half with gaps at least $4b$, and free exactly the links in CT192 §1. Write $\mathcal Y$ for all other raw links. For probability Haar $dg$ and total variation defined as the supremum over events,
$$
 E\,\|\mathcal L(W\mid\mathcal Y)-dg\|_{\rm TV}
 \le \exp(-r e^{-\beta^{3/4}}/4)+3\exp(-c r\beta^{2/3})
 =\exp(-m^{1-o(1)})                                               \tag{1}
$$
for all sufficiently large $\beta$. This bounds the distance to Haar independent of the full remaining record. In particular if $f$ is any bounded class function with Haar mean zero and $G$ is exterior measurable, $|f|,|G|\le1$, then $|E[f(W)G]|$ costs at most twice (1). A separated reflected copy qualifies. Every fixed nonconstant bounded class function has its Haar variance in the limit, with nonconstancy understood modulo Haar null sets. For the normalized adjoint character $(4(\operatorname{Re} W)^2-1)/3$ the mean tends to zero and the variance tends to $1/9$ by character orthogonality. This gives a nonzero raw norm and zero separated return even for an observable invariant under the central sign change.

## 2. A conditional mixture

For one block index levels by $0,\ldots,L$. Write $S_y$ for the coordinate-ordered transport on the fixed terminal plane from its corner to $y$. Denote by $J_a$, $a\in SU(2)$, right multiplication of every last longitudinal link by $S_y^{-1}a^{-1}S_y$. This acts on raw links. Spread it as in [TC106 §2](tube106.md). From the terminal corner take transports $T_{k,y}$ down the corner line then transversely in coordinate order. Choose a measurable logarithm $a=\exp v$ with $|v|\le\pi$. Put $z_k=\exp(kv/L)$ and on free edges use the vertex multipliers $T_{k,y}^{-1}z_k T_{k,y}$ on the left and their endpoint inverses on the right, keeping the end planes fixed. Call the map $B_a$. As a map on free links this equals $J_a$ followed by an interior gauge. It preserves product Haar by the transport coordinates of TC106. In detail the interior tree transports change to $a z_k^{-1}T_{k,y}$ by telescoping, other free edges undergo two-sided translations given that tree, and the terminal $S_y$ are fixed. All smearing steps are gauge equivariant, including the zero rule. The path reads no omitted side strand at an interior vertex. Consequently the value of $W$ after $B_a$ equals that after $J_a$. This holds simultaneously on any subset of blocks.

Take $S$ to contain all faces incident to free links, all block faces and all faces internal to the collar of transverse side $b$ and longitudinal levels $[L-b,L+b]$ about the terminal cut. Use precisely this union. The sets for different blocks are disjoint, have size $O(L b^3)$ and read no other free block. Call a sample good in this block if $\beta\sum_{p\in S}h_p\le\beta^{2/3}$. On it, uniformly in $a$, the conditional action $A$ satisfies
$$
 [A(B_a x)-A(x)]_+\le C(\beta b^3/L + b^4\beta^{2/3})
                      \le H=\beta^{3/4}.                           \tag{2}
$$
Indeed each longitudinal or transverse discrepancy in the corner frames is a product of at most $3b$ conjugated plaquettes by strip cancellation, including comparisons to the terminal $S_y$. Thus its square is bounded by $C b$ times their total $h_p$. The transformed link differs by at most $\pi/L$ plus twice the discrepancy, with $\pi/L$ alone at the initial longitudinal step. Bound the changed face by a constant times the sum of its old $h_p$ and the squared changes of its links using chords. Over all free edges the discrepancy sum charges each face at most $C b^3$ times before the factor $C b$, by the count of edges at the corresponding longitudinal step or level. This argument includes faces next to the fixed terminal plane, where a noncentral rotation cannot be dropped.

Given $\mathcal Y$, the block probabilities $\mu_i$ are independent and the good event $G_i$ depends only on that block and $\mathcal Y$. By (2) and preservation of Haar,
$$
             \mu_i\ \ge\ e^{-H}\int (B_a)_*(1_{G_i}\mu_i)\,da .     \tag{3}
$$
At an image point the transported good density is at most $e^H$ times its actual density. Independently per block split off the submeasure on the right, of mass $e^{-H}q_i$ for $q_i=\mu_i(G_i)$. On success draw the good input from its conditional law, then an independent Haar $a$. No acceptance test depending on $a$ follows. The remainder is the normalized positive difference when it has positive mass.

## 3. One successful cut

Fix the preimages of all successes, the other blocks and $\mathcal Y$. In evaluating $W$, use $J_a$ in place of $B_a$ everywhere. A round uses only a link and the other links of incident plaquettes. After $K$ rounds only $O(K+1)$ consecutive path links about each cut can depend on its rotation, their raw inputs lie in its collar, and no such segment depends on any other rotation. Thus $W$ is a product of independent rotation-dependent segments with fixed intervening matrices.

On a successful input gauge the collar by its coordinate paths from the terminal corner, first longitudinally then transversely, using the **preimage** throughout. Extend the gauges arbitrarily outside, independently of the rotations. Every collar link before $J_a$ differs from one by at most $C b\beta^{-1/6}$, since each plaquette chord is at most $\sqrt2\,\beta^{-1/6}$ and each frame discrepancy uses at most $C b$ plaquettes. On the terminal plane the gauge is exactly $S_y$. Thus on the cut the gauged links acquire a common right factor $a^{-1}$. In the maximum over the raw input links the error in value and first derivative in $a$ from the configuration with all links one except $a^{-1}$ on that cut is at most $C b\beta^{-1/6}$. For the derivative use the unit sphere metric. The comparison field is flat in the collar and every staple there equals its direct link.

On the successively shrinking domains needed for the segment, the comparison field stays unchanged at each round. Whenever the maximum error in values and first derivatives is small enough, one round increases its bound by at most a fixed factor $C_0$. Indeed the summands are products of at most three unit quaternions with inversions, the comparison derivatives have norm at most one, weights sum to one, and normalization has bounded first and second derivatives at norms from $1/2$ to $3/2$. The error bound $C_0^K C b\beta^{-1/6}=o(1)$ justifies the induction. Products of $O(K+1)$ links cost a further $C(K+1)^2$ by telescoping before and after differentiation. The segment, up to fixed endpoint matrices, is uniformly $o(1)$ in value and first derivative from $a\mapsto a^{-1}$ or $a\mapsto a$.

Consequently the segment map is a local diffeomorphism of the unit three-sphere with absolute Jacobian at most two, since the comparison is an isometry. Its image is open and compact, hence the whole sphere. By ordinary change of variables on inverse charts its image law dominates half of Haar. One can take a finite cover of the target by inverse charts and integrate over a disjoint partition subordinate to that cover, using one inverse on each piece. The chart preimages of disjoint pieces are disjoint. This step handles arbitrary bounded tests, including discontinuities at scales smaller than the approximation error.

## 4. Probability and scope

With $s$ successful blocks, the product law dominates $(1-2^{-s})dg$ since any independent Haar factor makes the product Haar. Mixing back given $\mathcal Y$ bounds the distance by
$\prod_i(1-e^{-H}q_i/2)$. If $\sum q_i\ge r/2$ this gives the first term of (1). Otherwise the conditional mean count of bad blocks exceeds $r/2$, hence their conditional probability of numbering at least $r/4$ is at least $1/3$. Unconditionally that event forces $\beta\sum_{\cup S_i}h_p\ge r\beta^{2/3}/4$. The exponential moment of [RC55 §3](rare55.md) and $L b^3=o(\beta^{2/3})$ give its probability at most $\exp(-c r\beta^{2/3})$. This proves (1).

The count is $r$ conditional splits and at most $r$ Haar rotations with exact conditional laws assumed. This representation assumes access to the exact laws. The estimate persists for polynomial sums of separated pair tests under the same uniform bounds. Reading two products through the **same** successful cuts can reveal their relative matrix even when both marginal laws are Haar. For example $(U,ZU)$ with Haar $U$ independent of $Z$ reveals $Z$ exactly. On the independent stationary sign controls of CT192 this relative reading can have either a fixed physical energy or an energy tending to zero while all single-product tests pass. The next estimate needed for these words is the relative product for two smearing depths on the same line, with the common rotation removed. Total matching, vacuum and physical edge remain open.

## 5. More rounds with uniform staple weights

The asymptotic upper $\exp(-m^{1-o(1)})$ in (1) also holds for $K=o(\beta^{1/(D+4)})$ with the following weights and block lengths. Thus the powers are $1/7$ in a row and $1/8$ in spacetime. In dimension $D=3$ or $4$ of the smearing, give each of the $2(D-1)$ staples the same coefficient $\alpha\in[0,1/(2D)]$, allowed to vary by round, and the direct link the remainder. For comparison see [Frédéric Bonnet, Patrick Fitzhenry, Derek Leinweber, Mark Stanford and Anthony Williams, (12)–(15)](https://arxiv.org/pdf/hep-lat/0001018#page=7) on the four-dimensional linear multiplier, crediting Claude Bernard and Thomas DeGrand. Their smearing fraction corresponds to $6\alpha$ in four dimensions. We derive the bound used here directly.

With the same $b$, use $L=\lceil\sqrt\beta/b\rceil$, which is much larger than $b$. For a sufficiently large fixed $M$ require both
$$
        \beta\sum_{p\in S}h_p\le M L b^{D-1},\qquad
        \beta\sum_{p\text{ internal to collar}}h_p\le M b^D .
$$
If $r/4$ blocks fail at least one condition, at least $r/8$ fail the same one. Applying the RC55 moment separately to the two full unions gives probability at most $2\exp(-c r b^D)$ by disjointness and the respective bounds on set sizes $C L b^{D-1}$ and $C b^D$ per block.

Replace the corner line of §§2–3 by a uniform transverse spine, using the **same** spine for both the block and the collar, with coordinate paths from the new terminal root. For each fixed spine the Haar argument holds. In either box let $A_*$ denote the sum of squared edge discrepancies in those frames over all internal links. As in [CT192 §4](corridor192.md), averaging over spines gives
$$
               E_{\rm spine} A_*\le C b^2\sum_{\rm box} h_p .
$$
Indeed each strip has at most $b$ faces and the expected multiplicity at a given face is at most $b$ by the fixed target and random spine coordinates. This count applies also to every interior edge, and works in either longitudinal direction from the terminal root. On inputs meeting both energy conditions, at least half the spines have both discrepancy sums bounded by four times their respective right sides, by Markov. In (3) include a uniform average over spines, restricting the preimage good event further to these spines **before** integrating in $a$. For each fixed spine the proof of (2) now gives
$$
 H=C_M(\beta b^{D-1}/L + L b^{D+1})
   =O_M(\sqrt\beta\,b^D)=o(\beta).
$$
Indeed the discrepancy part is charged with bounded incidence and the block sum is at most $C_M b^2 L b^{D-1}/\beta$. Thus in §4 the split mass is at least $e^{-H}q_i/2$, with $q_i$ the conditional probability of the two energy conditions. The two error terms become $\exp(-r e^{-H}/8)$ and $6\exp(-c r b^D)$, once the single-cut Haar component is established.

To check §3, condition also on the selected spines. Work in the collar gauge there and remove the reference cut by an additional vertex gauge equal to one before the cut and $a^{-1}$ after it. The crossing links return to their preimage values and links entirely after the cut are conjugated. Write $X$ for the Lie algebra logarithms in this new gauge. The sum of squared preimage chords in the collar is at most $C_M b^{D+2}/\beta$ by the spine restriction. Thus uniformly in $a$,
$$
        \|X\|_2+\|\partial_a X\|_2\le C_M b^{(D+2)/2}/\sqrt\beta=\eta,
                         \qquad K\eta=o(1).
$$
Here use counting measure on edges and take the supremum over unit input tangents. Conjugating a near-identity matrix differentiates only its difference from identity. All logarithms exist since $\eta=o(1)$.

In these coordinates one round has derivative $I-\alpha d^*d$ at zero, where $d$ is the ordinary lattice curl. Indeed the direct edge minus a staple linearizes to the oriented circulation around its plaquette, with the sign of that edge. Summing over incident plaquettes gives $d^*d$ and quaternion normalization preserves tangent vectors. On the full lattice $d$ has symbol exterior multiplication by $(e^{ip_j}-1)_j$, of squared norm at most $4D$. Hence $I-\alpha d^*d$ has norm at most one. On each shrinking domain extend input tangents by zero, apply this full operator and restrict to the outputs whose stencils fit. This preserves the bound. Near zero the nonlinear derivative differs by at most $C\|X\|_\infty$ in operator norm by bounded local second derivatives and bounded incidences in both rows and columns of the matrix. Thus in one round $u=\|X\|_2$ and $v=\|\partial_a X\|_2$ obey $u'\le(1+Cu)u$, $v'\le(1+Cu)v$. Through $K$ rounds both stay at most $2\eta$ since $(1+2C\eta)^K<2$ eventually.

In this last gauge the product over the affected segment is within $O(\sqrt{K+1}\,\eta)$ of the identity in value and first derivative by summing the edge errors and Cauchy. Undoing the additional gauge at the two endpoints restores the comparison isometry from §3. This proves the claimed extension. The linear bound itself fails beyond the prescribed coefficient on the fully alternating transverse Fourier mode. No failure of the nonlinear conclusion outside the range is inferred.

[Finite checks](staples192.py) test the staple derivative and its coefficient threshold, the noncentral seam, and a repeated-use control. No independent verification.
