# Exact common-adjoint sign transport and its thermal limitation

Same-lineage Codex heat worker, 15 December 2026. Pure isotropic Wilson SU(2), all four periods integers at least four. Conditional on the r17 partition bound in [heat17](heat17.md), this proves a sparse-face joint estimate and an exact conditional parity-code mixing estimate at macroscopic separation. It does **not** prove the normalized thermal seed (J9.1), a physical mass gap, or a new continuum construction. In particular this is not an independent or formal audit of (H17.1).

Let V be the number of vertices, six V the number of faces, and h_f=1-Re(U_f). For electric twist tau relative to transfer direction zero let t(tau) be the fixed closed seam 2-cochain, h_f^tau=1-(-1)^t_f Re(U_f), and Z_tau the corresponding raw probability-Haar partition integral. Z=Z_0 denotes the untwisted sum here. W_0=(1/8)sum_tau Z_tau is the neutral sum of [joint9](joint9.md), not the untwisted sum. The positive neutral ensemble is the joint law of (tau,U) with density exp(-beta sum h_f^tau)/(8W_0) against counting measure on tau and probability Haar on U. In particular the twist prior is uniform **before weighting**, not after normalizing the eight individual integrals. Ordinary trace positivity gives Z/8 <= W_0 <= Z.

## 1. Arbitrary sparse-face exponential moments

There is an absolute C (depending on the constants of H17.1 only) such that for any subset S of distinct faces, beta >= 2 (increasing the lower bound to four if needed), and all such periods,

    E_neutral exp[(beta/12) sum_{f in S} h_f^tau] <= 8 exp(C |S|).      (H18.1)

For the untwisted law the factor 8 can be deleted. Consequently

    P_neutral(h_f^tau >= b for all f in S)
      <= min(1, 8 exp[(C-beta b/12)|S|])       (b >= 0).                  (H18.2)

The new input is the logarithmic volume-independent partition ratio bound of heat17, which permits joint moments for many arbitrarily arranged marks, not merely their sum or single-face moments.

First fix a face orientation o. For S of that orientation insert exp[(beta/2) sum_S h_f^tau] into the unnormalized integral: exactly reduce the selected face couplings from beta to beta/2 with their constant terms retained. Replicate in time (axis zero) first. For each slab j, its positive transfer factor has the marks on that slab only. If the orientation crosses time, use the usual common tangential multiplication on both sides of the crossing operator with individually reduced crossing couplings. Positivity follows from the exponential inner-product expansion at each link with positive coupling, and the commuting gauge average. If the orientation is tangential, write the cyclic trace using the common positive crossing square root on the two sides of the individually marked tangential multiplication. Thus the factors are positive, bounded, with trace-class powers as in H17.3. A twisted seam is a unitary flat-sign insertion (norm one) into the closing trace, including for a marked crossing face on that seam. In either representation it implements exactly the corresponding sign on those crossing faces; all tangential actions are invariant under the simultaneous flat sign.

For a trace-class audit, the crossing operator on the probability-Haar spatial link space has bounded kernel and is Hilbert-Schmidt. Exponentiating the real inner product at each link with nonnegative coupling gives a positive operator, since its power-series terms are Gram kernels. Simultaneous vertex-gauge equivariance commutes with the orthogonal Haar gauge projection; composing with that projection preserves positivity. The tangential weights commute with gauge projection and all flat sign flips since their plaquette holonomies do not change. In the crossing-mark case A_j has two bounded ordinary spatial half weights around the individually marked positive crossing. In the tangential-mark case A_j = K^(1/2) M_j K^(1/2), with common positive K and bounded nonnegative marked multiplication M_j. Since K is Hilbert-Schmidt its square root is in Schatten class 4, so A_j is Hilbert-Schmidt. The cyclic traces agree by cyclicity for these products (period >=4), including the twist because it commutes with K and M_j. All A_j are therefore in Schatten P for the actual period P>=4. After replicating time no twist survives, and the two cases are identical in each of the other three directions; which case applies is decided solely by whether that direction belongs to the fixed marked orientation. This also handles nonidentical periods and no reflection-fundamental-domain assumption.

For period P, Schatten Holder with the unitary in S-infinity gives

    |Tr(S_tau A_1 ... A_P)| <= product_j (Tr A_j^P)^(1/P).

Each trace on the right is ordinary *untwisted*, with the marked pattern from slab j copied to every slab. Now repeat the argument in each other direction; no twist stays in any right-hand trace. For each branch of the four replications the exponent is 1/V. Since the orientation is fixed, the terminal branch with coordinate tuple x is the fully marked orientation-o uniform coupling model if that original face was selected, and the unmodified model otherwise. The branch count with a nonempty mark is precisely |S|. If Z_o is the partition with beta/2 on all faces of o,

    integral_twisted(exp[(beta/2)sum_S h_f^tau])
       <= Z^(1-|S|/V) Z_o^(|S|/V)
       <= Z (Z(beta/2)/Z(beta))^(|S|/V).

The last step uses nonnegative untwisted action. H17.1 bounds the log ratio by C V uniformly (the singular beta powers and logarithm cancel up to that price). For mixed orientations write S as a disjoint union over the six orientations and apply six-factor Holder to the positive raw twisted measure with a sixth power of each marked factor. This gives Z exp(C|S|), uniformly in tau. Averaging the raw integrals and dividing by W_0 >= Z/8 proves H18.1. Markov gives H18.2. In particular for all-negative effective trace faces b=1. No statistical independence of marks under the weighted measure is postulated. The proof cost is exponential per distinct face and each replication charges its 1/P root; overlapping separate applications cannot be counted as independent configurations.

## 1a. Sharper slice compression budget

For R distinct orientations present one may use R-factor Holder instead of six in H18.1, gaining beta/(2R) in the exponent, and the same C (for untwisted, no prefactor). In particular on a spatial slice of N=n^3 vertices there are m=3N faces of three orientations. Let G_a select slices with <=ma nonpositive faces, k=floor(ma)+1. For all ordinary temporal periods >=4, the discarded mass is bounded by

    delta_1 = min(1, binom(m,k) exp[(C-beta/6)k])

for 1<=k<=m. This is the union over distinct k-face subsets using the three-orientation improvement. A complementary one-orientation pigeonhole bound is even stronger for some scales: if there are >=k bad faces, at least l=ceil(k/3) of one orientation are bad. Each orientation has N possible faces. Thus

    delta_2 = min(1, 3 binom(N,l) exp[(C-beta/2)l]).                    (H18.7)

For a<=1/2 the indices lie in these ranges. The same bounds hold in the stationary infinite-time cylinder by taking the positive Perron limit at fixed spatial periods and beta (the one-slice insertion is bounded). Consequently all of (C18.1)--(C18.5) of [compress18](compress18.md) hold with delta=min(the original delta,delta_1,delta_2), including the periodic trace bound, not merely vacuum concentration. In particular spectral comparison at actual top normalization costs this delta times the actual time length.

Take a=exp(-beta/4). Since l>=Na, log(N/l)<=beta/4, and binom(N,l)<=(e N/l)^l. If beta>=8(C+1) then

    delta_2 <= min(1, 3 exp(-beta l/8)) <= 3 exp(-beta Na/8).

The stronger integer form holds even when Na<1, where l>=1. For growing beta and sufficiently large N a, one can therefore compare relative thermal traces even when u diverges exponentially on the scale beta N a, as long as u exp(-beta l/8)->0. This replaces the earlier Markov condition u exp(-beta/4)->0. The common compression fiber rank cost remains exp(3N h(a)), and controls neither relative adjoint heat nor matched observables. The improvement is in the discarded path probability only, not in those costs; absolute comparisons still need the bounded heat assumption where C18 requires it.

## 2. Exact conditional twins, not bins

Condition on the entire SO(3) link record A, i.e. the images of all SU(2) links in the adjoint group, and choose a fixed Borel section b_e(A_e) from SO(3) to SU(2). The lifted links are U_e=(-1)^sigma_e b_e. Under the Haar reference the sigma_e are independent fair bits conditional on A; this does not hold after weighting. Define the effective face-sign word

    c = delta sigma + t(tau)  (mod 2).

In the ordinary integral its possible words are C=B^2=im(delta on link cochains). In the neutral ensemble they form the subspace C=B^2+span of the three electric seam classes. Each word has equal reference multiplicity since the map from (sigma,tau) is linear, and tau is determined by the class of c mod B^2. The true conditional probability p_A(c) is proportional to

    1[c in C] product_f exp(J_f(A) (-1)^c_f),   J_f=beta Re(b_boundary f).

All constant action terms cancel in this conditional law. This uses full adjoint links and exact signs, not an approximation or a coarse quantization. Trace-zero reference faces occur on a Haar null set (condition on all but one link of the face); positive finite-beta density preserves that null set. Let r_f(c,A) be one exactly when the effective trace is negative. For two independent draws c,c' from p_A at the **same** A (first draw A under its true Gibbs marginal), each marginal pair (A,c) has the actual ensemble law. Their disagreement cochain D=c+c'=r(c,A)+r(c',A) belongs to C and is closed. Thus D is supported in the union of the two negative face records. For a fixed set F of k faces,

    P(F subset D) <= 8 q^k,      q = 2 exp(C/2-beta/24).               (H18.3)

Indeed sum over the 2^k assignments of F to the two negative sets and apply Cauchy--Schwarz under the joint twin law to each product of indicators, using H18.2(b=1) separately for each marginal. Neither unconditional independence nor independence of the two adjoint records is used. This provides an integrated bound, not a uniform-in-A Peierls law.

Use dual edge adjacency on faces: two faces sharing a surrounding cube are adjacent. The dual degree is at most D0=24 (four edges per dual plaquette, at most six faces around each edge). The number of connected k-face subsets rooted at one face is at most D0^(2(k-1)): choose a deterministic spanning tree and encode by its depth-first walk of length 2(k-1). Write theta=D0^2 q and restrict to beta large enough that theta <= 1/2. A rooted D-component of size at least k contains a connected rooted k-subset. Hence for every face f,

    P(f lies in a D-component of size >= k) <= 8 theta^k.              (H18.4)

This is not a new loop-switch mechanism relative to [center8](center8.md) and [winding7](winding7.md): the distinction is the exact common full adjoint record, no bins or active-face marks, arbitrary periods including the neutral twist law, no global error requiring V exp(-c beta) small, and arbitrary bounded conditional tests below. It also complements, not replaces, the simultaneous-cut adjoint compression in [adjoint17](adjoint17.md).

Each D-component, viewed as a 2-cochain with its support, is itself closed. All incident D-faces of a given cube share dual edge adjacency, so closure of D implies even parity separately for each component. If a component is not exact then it pairs nontrivially with some coordinate 2-torus: cellular cohomology of the product of four circles has six basis 2-cycle classes represented by such tori, and exactness is equivalent to having zero pairing with every cycle. Every parallel translate of the corresponding torus is homologous and hence contains at least one face of the component. Distinct translates have disjoint orientation-specific face sets. The component therefore has size at least

    M = min_{i<j} n_i n_j.

This applies even to ordinary exact D, since distinct nonexact components of D need not be individually exact.

## 3. Exact conditional transport

Let S,T be disjoint deterministic face sets separated by graph distance d>=1 and write ell=min(M,d+1). The bad event is that a D-component touching T either is nonexact or also intersects S. H18.4 and a union bound over roots in T give P(bad)<=8 |T| theta^ell. On its complement add to both words the sum of all D-components touching T. This is an exact 2-cochain, so both changed words stay in C. The transformation is an involution: D is unchanged and so are the selected components. It preserves the product conditional weight for fixed A, because it exchanges the two word values exactly on those components, and is identity outside. Thus it preserves the actual joint twin probability. It fixes c_S and exchanges c_T with c'_T; on T where the words agree no change is needed.

The change of variables is measurable: the code is finite, component selection and cohomology are deterministic tests on D, and the lift section was Borel. Changing the section replaces both words by the same exact shift, keeps D, and leaves the effective trace sign r unchanged. Vertex gauge transformations similarly change the choice of section by link signs and vertex lifts; the closed effective parity and physical sign record obey the same identity. No gauge fixing, exceptional gauge orbit assumption, or raw link-sign transport is used; the transported variable is the effective plaquette code. Flat winding link signs not determined by c are not claimed to be transported.

Consequently for **every** measurable |g(A,c_S,c_T)|<=1, including tests adapted to the complete adjoint record,

    |E g(A,c_S,c_T) - E g(A,c_S,c'_T)|
         <= min(2,16 |T| theta^ell).                                (H18.5)

The second law uses independent conditional marginals given A, not independent Gibbs backgrounds. Equivalently the average signed variation (L1) of the joint conditional sign law from the product of its conditional marginal laws has the same bound. This follows also by choosing g to be the sign of the finite conditional density difference for each A. For J pairwise d-separated deterministic face records S_j, peel one group at a time, applying H18.5 to the previous union and newest group, then contract variation under multiplication by the remaining conditional marginals. The resulting signed variation from the product of all true conditional marginal laws given A is at most min(2,16 sum_j |S_j| theta^ell). This gives a genuine multi-record estimate without an exponential alphabet factor. The sample space is nevertheless still the common full A.

Let delta=min(1,8 min(|S|,|T|) theta^ell). For delta<=1/2, also

    I(c_S;c_T | A) <= h_binary(delta)+delta min(|S|,|T|) log 2.

Indeed for fixed A,c_T, couple the conditional S-law with its A-only law via their common probability mass. The conditional probability of mismatch equals variation distance; the expected entropy loss is at most binary entropy of mismatch plus that probability times log of alphabet size. Average and use concavity. Apply the argument with S,T exchanged and the smaller alphabet. This is information conditional on all of A; it is not heat-trace entropy.

## 4. The global twist decoder

In the neutral ensemble a difference tau!=tau' of twin electric twists implies a nonzero cohomology of D, hence at least one nonexact component. From H18.4 with k=M and all six V possible roots,

    P(tau!=tau') <= min(1,48 V theta^M).                              (H18.6)

Consequently the MAP decoder of tau from the *full* adjoint record A (fixed lexicographic tie breaking) has average error bounded by this quantity: for conditional probabilities p_i, 1-max_i p_i <= 1-sum_i p_i^2. Calling the bound epsilon, when epsilon<=1/2 the conditional twist entropy is at most h_binary(epsilon)+epsilon log 7 (decode, then reveal whether error; on error at most seven possible twists).

The electric charge-sector raw trace ratio W_e/W_0 is E_neutral (-1)^(e dot tau) by Fourier projectors; replacing tau by the decoder costs at most 2 epsilon in that signed expectation. This does not determine the distribution of decoded labels and so does not bound a charged-sector gap or even the size of that ratio. As an example, n spatial and u temporal with u asymptotic to a fixed positive fraction of n have M growing as n^2. The decoder error is then tiny as beta,n diverge; separated sign slabs likewise have small errors provided d exceeds a constant times log(n)/beta. No restriction V exp(-c beta)<<1 is needed.

## 5. Attempt to extract a heat seed and failure

The intended application was to replicate independently the neutral temporal cut records, use sign transport to remove binary redundancy and then dominate the actual finite-time normalized neutral heat by a reduced comparison across the adjoint records. H18.5 removes the sign correlation in bounded tests *at the same A*. It is insufficient for this last comparison: normalization of the Gibbs boundary distribution by its small marginal masses can magnify rare-state contributions. Furthermore the full adjoint conditioning includes the evolution between the cuts; it is not a projection commuting with the physical transfer, nor an independent replication of the underlying adjoint path.

An explicit positive-transfer control illustrates the missing normalization. Take a single neutral hidden two-state variable of stationary law pi=(1-p,p), 0<p<1, with Markov operator P=r I+(1-r)1 pi, 0<r<1. This is reversible and strictly positive with eigenvalues 1,r on L2(pi); its symmetric similarity has strictly positive entries. The joint two-time law at time u is pi_i(P^u)_ij. Its signed variation from the product law is exactly 4 p(1-p) r^u. But the neutral normalized heat excess is r^u. Taking r=exp(-1/n), u<=eta n and p arbitrarily small yields arbitrarily small bounded-test errors while the excess stays at least exp(-eta). Deterministic or independent sign marks satisfy conditional sign mixing identically. One may tensor an independent eight-state regular flat-sign representation with positive normalized operator Q=s I+(1-s)J/8 (0<s<1, J all ones). Projection onto flat-sign invariants leaves precisely P, while charged ratios depend on s, not binary conditional sign independence. This is an abstract positive-transfer control, not a Wilson counterexample. It exposes the normalization needed for a heat estimate and the distinct role of charged sectors.

The massless neutral free box control in H17.2 also passes trivial sign conditioning and the extensive heat upper bound: its even two-quantum contribution at least exp(-4 pi eta) at u=eta n persists. The Wilson sign sparsity estimate does not address this kind of low adjoint excitation. The common-record comparison is inspired by the saved weighted comparison and multiplicity accounts [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md); independent sampling here is only conditional on the full common record, and face replication price is explicitly charged. Neither arithmetic theorem, simultaneous height bound, theta lift nor common-period zeta conclusion is used as a physical estimate. No new primary-source claim is made by this file.

Next concrete obligation: bound the adjoint part of the true normalized transfer heat at a matched short aspect, with weighted/relative normalization controlling rare boundary configurations. Alternatively prove a time-local sign transport bound in the relevant Hilbert-Schmidt (rather than absolute variation) normalization, then show the remaining adjoint transfer contributes a sufficiently small neutral excess. H18.1--6 and slice compression alone do not supply such an estimate. The SU(2) short neutral seed, matched nontrivial continuum construction, uniqueness in the required physical vacuum representation and strictly positive physical lower spectral edge still remain open here; the general compact-simple-group problem is further from this sign-specific estimate.

The companion [heat18.py](heat18.py) checks folding counts/weights, closed-component swaps and a nonexact-sheet construction, and positive-transfer rare-state/massless controls. These finite checks are from the same lineage and certify neither H17.1 nor the continuum problem.
