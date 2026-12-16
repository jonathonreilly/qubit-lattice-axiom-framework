# Truncating the exact conditional sign partition at a bounded polymer size

Same-lineage Codex heat worker, 15 December 2026. Working consequence of (H18.1) of [heat18](heat18.md), hence dependent on (H17.1) of [heat17](heat17.md). This concerns the exact sign law at a **sampled** common adjoint record and a sampled actual lift, not a uniform estimate on all adjoint configurations. No new physical heat seed, gap, or formal verification is claimed.

Use the ordinary or time-neutral four-dimensional isotropic Wilson SU(2) ensemble of heat18 on periods n_i>=4. V=product n_i, F=6V faces, M=min_{i<j} n_i n_j, D0=24 a bound on dual edge adjacency degree. Use a Borel section of the full SO(3) link record A, effective parity word c, and its admissible space C (ordinary exact cochains, or exact cochains plus the three electric seam classes). Under the conditional law p_A the action is proportional to product_f exp(J_f(A)(-1)^c_f), as before. Sample (A,c) under the actual ensemble before defining any of the quantities below. Write h_f=h_f^tau of this actual word. By the sparse-face estimate, for distinct-face sets S,

    E exp[(beta/12) sum_S h_f] <= 8 exp(C_0 |S|)

with absolute C_0; the ordinary factor can be removed. In particular for every deterministic connected face set gamma of size s,

    P(sum_gamma h_f > s/2) <= 8 exp[(C_0-beta/24)s].                  (Y18.1)

The number of connected sets of s faces containing a fixed root is at most D0^(2(s-1)), without any limit assumption on the periods.

## Exact conditional partition relative to an actual lift

For a fixed sampled (A,c), allowed competing words are exactly c+D for D in C. Each closed disagreement cochain D decomposes into connected components gamma in dual edge adjacency. Each component is itself closed, and any nonexact component has size at least M; see heat18 §2. The unique component family consists of disjoint nonadjacent closed face sets and has total cohomology in the allowed group. Conversely every pairwise disjoint nonadjacent closed-component family whose sum lies in C gives such D. No multiplicity factor arises: decomposition is unique and all words have equal reference multiplicity in C.

The probability ratio of a competing word to the actual word is

    p_A(c+D)/p_A(c) = exp[-2 beta sum_{f in D} (1-h_f)]
                   = product_{gamma component of D} w_gamma,
    w_gamma = exp[-2 beta sum_{f in gamma}(1-h_f)].                   (Y18.2)

It follows that the relative partition Z_full(A,c) is exactly 1/p_A(c), and equals the positive sum of the product activities over these admissible families, including empty family of weight one. This is an exact finite polymer representation of the conditional sign law. A negative effective trace in the reference word gives a negative contribution to the flip energy, so some activities can be much greater than one. No low-temperature expansion treating all such activities as small is valid without extra work.

For an integer 1<=k<=M, define Z_small(A,c;k) to be the sum over disjoint nonadjacent connected closed components gamma with |gamma|<k. Every such component is exact, so no additional cohomology restriction applies. This definition includes only connected sets of distinct faces, not repetitions. For every (A,c), deleting all size>=k components from a full admissible family leaves an allowed small family. For an upper bound on its refinements sum over all subsets of large connected closed sets, relaxing compatibility and total cohomology. Since each full family has one exact small/large decomposition and all weights are positive,

    1 <= Z_full/Z_small <= product_{closed connected gamma, |gamma|>=k}(1+w_gamma).
                                                                    (Y18.3)

This handles the topological restriction without attempting to delete a lone nonexact component and remain in C. The all-large deletion leaves an exact total small word; that is the essential size restriction k<=M.

## Quenched bound on the discarded pressure and mean cost

Let E_k be the event, depending on the **sampled reference** (A,c), that every connected face set gamma of size at least k has sum_gamma h_f <= |gamma|/2. Define

    zeta = D0^2 exp(C_0-beta/24),
    xi   = D0^2 exp(-beta).

For beta large enough that both are <1, (Y18.1) and the rooted counting bound give

    P(E_k^c) <= min(1, 48 V zeta^k/(1-zeta)).                         (Y18.4)

Indeed root over at most 6V faces, sum the geometric bound over sizes from k to 6V, and harmlessly extend to infinity. On E_k all large components have w_gamma<=exp(-beta |gamma|). Thus pathwise on this event,

    0 <= log Z_full - log Z_small <= 6 V xi^k/(1-xi).                 (Y18.5)

This is a conditional partition comparison, not merely a bound on the probability of an individual disagreeing component. The conditional probability that a fresh p_A twin of this reference word has only size<k disagreement components is precisely Z_small/Z_full, at least exp(-6V xi^k/(1-xi)) on E_k. The comparison is relative to the actual sampled word c and is not asserted to hold uniformly in c or A; in particular it does not replace the Gibbs law by a uniform law on sign words.

Always 0<=log Z_full-log Z_small<=6V(log 2+2 beta), because Z_small>=1, there are at most 2^(6V) words, and each h_f<=2. Therefore

    0 <= E log Z_full - E log Z_small
       <= 6V xi^k/(1-xi)
          + 6V(log 2+2 beta) min(1,48 V zeta^k/(1-zeta)).            (Y18.6)

The expectation is over the actual (A,c) as sampled above. The first term on the left is exactly H(c|A), conditional entropy of the full effective code in nats, by Z_full=1/p_A(c). Thus (Y18.6) approximates this exact conditional entropy by the relative small-component pressure, with no branch multiplicity loss. This does not imply a uniform concentration estimate with respect to the adjoint reference Haar law; the rare-environment probability and expectation are weighted by the actual full Wilson law.

For any fixed K>0, on sequences beta->infinity and V<=exp(K beta), choose a fixed integer k>48K and let all periods diverge so k<=M eventually. Since log xi=-beta+O(1) and log zeta=-beta/24+O(1), both errors on the right of Y18.6 go to zero. In particular the small-component size cutoff may remain **bounded** in beta even at exponential lattice periods. No claim that the components smaller than this k have uniformly small activity is made. No physical matched scale is supplied by this estimate.

## Boundary deletion inside the small gas

A separate exact pressure bound applies to a deterministic face partition into blocks. Let B be the deterministic set of faces touching the block boundaries, chosen so that no dual-edge adjacency connects undeleted faces in distinct blocks (e.g. include both endpoints of crossing adjacencies). Remove every small component touching B. The remaining gas is the product of the gases with support in each separate block's undeleted faces. Since all small components are exact and have compatibility defined by disjoint/nonadjacent support, this factorization is exact; denote its partition Z_block.

As in Y18.3, delete these components from each small family and relax all constraints on their reinsertion:

    0 <= log Z_small-log Z_block
       <= sum_{closed connected gamma, |gamma|<k, gamma intersects B} log(1+w_gamma).

This bound remains true for arbitrarily large small-component activities. For each deterministic gamma of size s, on sum h<=s/2 the logarithm is <=e^-beta s, otherwise it is <=log2+2 beta s. Hence Y18.1 gives

    E log(1+w_gamma)
       <= e^(-beta s) + 8(log 2+2 beta s) exp[(C_0-beta/24)s].

Root-count at a B-face, relax the size bound, sum geometric series and its derivative:

    E(log Z_small-log Z_block)
       <= |B| [xi/(1-xi)
             + 8(log 2) zeta/(1-zeta)
             + 16 beta zeta/(1-zeta)^2].                            (Y18.7)

This is a mean log-pressure boundary price of order |B|(1+beta)e^(-beta/24) for large beta, with a constant determined by C_0,D0. We do not assume the absence of small negative-action loops in deriving it. It is a deliberately coarse estimate (counting even one-face candidate components), not a uniform cluster expansion. Combining with Y18.6 yields an absolute bound on the **conditional entropy** error of approximating the relative sign partition by block-local sign pressures. This block product is evaluated in the same sampled environment. Independent blocks of adjoint Wilson dynamics have not been constructed; there is no free independent-sampling or replication result across their continuous variables.

## Failure to turn this into the neutral heat excess

The intended use was to factor the sign contribution to a pressure difference across times u,2u and infinite-time Perron normalization. The exact finite-time conditional marginal for A contains both the relative pressure log Z_full(A,c) and the sampled word action sum J_f(-1)^c_f; their c-dependent pieces cancel to form its log sign partition. The expectation in Y18.6--7 uses each period's true sampled (A,c), not a common measure for different periods. A cut with transverse lattice area O(n^3) can also have a nonvanishing or divergent Y18.7 price on exponential matched scales. Thus this does not provide the normalized comparison (J9.1) or control the remaining adjoint heat. A massless Gaussian field with trivial sign law has Z_full=Z_small=Z_block=1 identically and still fails a sufficiently short-aspect thermal seed. The rare-state positive-transfer control of heat18 additionally shows why bounded-test transport does not imply a Hilbert-Schmidt heat bound.

Concrete next obligation: use the block-local exact sign partition while controlling its coupling to the continuous adjoint transfer and the actual ground-state normalization, with cost at the required physical time scale, or attack the adjoint heat separately. The weighted and common-period source records [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md) motivate keeping the logarithmic price and common environment explicitly. No arithmetic theorem or automorphic statement enters Y18.1--7. The full matched construction, vacuum uniqueness and positive physical spectral edge are not established; the representation here is specific to SU(2).

The companion [polymer18.py](polymer18.py) tests the combinatorial upper bounds with arbitrary large small weights, compatibility and nonexact-class constraints, block deletion, and the exponent accounting. It is a finite same-lineage diagnostic, not an independent proof.
