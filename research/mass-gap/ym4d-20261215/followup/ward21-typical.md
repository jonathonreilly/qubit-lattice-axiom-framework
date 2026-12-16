# Entropy-ranked neutral transfer via conditional typical-event readings

R21 OpenAI Codex working argument, 16 December 2026 UTC. Actual isotropic pure Wilson SU(2) finite-spatial Perron-normalized transfer. Inherited W20.3–4 from [ward20](ward20.md); the L2 refinement MB21.4 in [ward21](ward21.md) improves the entropy budget but **is not essential** here. Same-lineage only. This removes the growing-group restriction caused by inverse minimum-pattern probability in MB21.1. It uses a joint typical-event truncation and charges the retained marginals and the past projection explicitly. It does not extend the packet support scale to the physical scale or solve the mass gap.

## Quantifiers and claim

Use the geometry and limits of W20/MB21: beta=lambda², 0<alpha<1/3 fixed, dyadic m→∞ with m≤lambda^alpha, fixed derivative order J≥3 and any fixed 0<b≤1 with bJ>2 (e.g. J=3,b=1), even L sufficiently large including all inherited margins, and true finite-spatial Perron passage T→∞ first at fixed spatial cutoff and coupling. Choose a fixed sufficiently large packet spacing D multiple of four and pack s≥c_0(L/(Dm))³ labels in the deterministic cube. Set τ=floor(κm) with sufficiently small fixed κ>0 so each same-label pair at time lag τ has positive signal as in W20.8. Both packet and readout support belong to their respective genuine slice. All operators below act in the actual stationarity law and real PSD transfer ℛ; centered means orthogonal to the actual vacuum.

There are constants h_0,C,c_1,c_2>0, independent of L,m,lambda, and of the group size h, such that for all sufficiently large m in this regime and **every integer** h_0≤h≤s,

    rank Π(1-P_Ω) 1_[exp(-C h/m),1](ℛ)
          ≥ c_1 floor(s/h) exp(c_2 h).                   (TY21.1)

In particular s has the full dense power (L/m)^3 (D fixed). For h≈log m this gives a positive-power many-body enhancement at energy O(log m/m) with no loss of spatial packing power. For larger groups, the same comparison yields exponential rank in h at energy O(h/m), including all h≤s. Only the low-energy regime is intended (h/m→0 if a shrinking lattice-energy edge is desired). The constants are not asserted uniform in changing alpha or profiles. No construction, matched physical lower edge, infinite-volume/continuum vacuum uniqueness, or extension to general simple groups follows.

## A local observation with a joint label-density budget

Partition the simultaneous noisy bits X into q=floor(s/h) groups of size h, with earlier groups E and current group G. Both are observations at one stationary spatial slice, not independently sampled spatial fields. P_G denotes the true unconditional group law (every pattern has positive probability), P(G|E) its realized conditional. Denote the ratio by

    r_E(g)=P(G=g|E)/P_G(g).

The actual entropy I(E;G) is bounded by the sum of h one-bit relative entropies against their unconditional marginals:

    I(E;G)=H(G)-H(G|E)
          ≤ Σ_j [H(X_j)-H(X_j|E,G_{<j})]
          ≤ C h ε²                                       (TY21.2)

using (MB21.4). All Bernoulli probabilities are in [1/4,3/4]; the one-bit KL from conditional p to marginal q is ≤(8/3)(p-q)² by Taylor with second derivative ≤16/3 in this interval. Integrate the actual conditional squared difference, not a product law. Alternatively, using only W20.4's L1 error gives the same argument with RHS C h ε rather than C h ε² (use squared difference ≤absolute difference). Thus no new uniform conditional Hessian/pointwise assumption enters TY21.1. In either version denote the resulting coefficient by b_*=C ε² or C ε, and make it arbitrarily small uniformly at eventual m by first taking D fixed sufficiently large and then m large. It suffices to treat only the labels of the preceding full groups; the probability laws remain those of one complete noisy slice.

Fix a small δ>0 to be specified. For each group define a **local observation event in the noisy slice** (not a finite-period bridge event)

    good(E,G) = { r_E(G) ≤ exp(δ h) }.

The field readout uses all earlier bits through this event; 'local' here means one time slice, not strictly spatial-local support. It is a measurable function only of the same-time noisy array. Its bad probability satisfies

    P(bad) ≤ (b_* h + 1/e)/(δ h).                        (TY21.3)

Indeed E log r_E(G)=I(E;G). Its negative part is at most 1/e: expand under the product law P_E P_G with density r, and use r|log r|≤1/e for 0≤r≤1. Markov applied to the positive part of log r proves the claim. No bound is asserted on each conditioned distribution separately, and the rare discarded patterns are not silently set to zero without mass cost.

For the pair of actual stationary time slices at 0 and τ use exactly the same conditional probabilities and the same rule for good, but with fresh noisy bits at the second slice (independent noise conditional on each field pair). At both times the earlier/current partition is identical. Their true marginal laws are identical by stationarity. If a positive probability mass r_* is retained by requiring both events good, then

    r_*≥1-2 (b_*+1/(eh))/δ

by a union bound — not a product or independence premise about the two good events. Write P for the unconditional joint law of (G,G') at times 0 and τ, and P^g for its normalized retained law, so the retained *subprobability* μ^g=r_* P^g. In particular P^g's marginals need not equal P_G. W20.8, applied just to the h labels, yields I(P)≥c h with fixed c>0, provided original ε small. If r_*=1 the next inequality is trivial; otherwise P=r_* P^g+(1-r_*)P^bad. The elementary entropy-of-mixture bounds yield

    |H(P)-H(P^g)| ≤(1-r_*) log(2^(2h)) + H_b(r_*).

Apply the same bounds to the two marginals (alphabet ≤2^h). Hence

    I(P^g) ≥ ch - 4(1-r_*)h log2 - 3 H_b(r_*).           (TY21.4)

Choose 0<c≤1 and δ=c/8. Choose D fixed large, and then eventual m, so b_*≤δ c/(64 log2). Take h_0 large enough so 1/(eh)≤δ c/(64 log2), 3 log2≤c h/4, and the later exponential deletion inequality holds. Then 1-r_*≤ c/(16 log2), r_*≥1/2, and I(P^g)≥c h/2. These choices depend only on the fixed model constants, never on the number of labels or the spatial/temporal periods.

## Retained prediction in the original group normalization

Define A_G:L²(P_G)→L²(X) by

    A_G f = 1_good(E,G) f(G).

It is a contraction with reference the **original** group marginal P_G. It is not an isometry on the normalized retained marginal. C_X denotes conditional expectation given the actual slice (conditional noise averaged), another contraction into the neutral slice Hilbert space. Use the genuine normalized transfer ℛ^τ; as in W20, K_g=A_G^* C_X^* ℛ^τ C_X A_G is a positive contraction. This formula uses A_G at both actual observation times, including their own earlier bits; it would be false to simply multiply K_G by a diagonal mask in G alone. The matrix entries in the original normalized point-indicator basis are exactly μ^g(g,g')/√(P_G(g)P_G(g')). Consequently

    ||K_g||²_HS = r_*² Σ_{g,g'} P^g(g,g')²/[P_G(g)P_G(g')]
                ≥ r_*² exp(D_KL(P^g || P_G⊗P_G))
                ≥ r_*² exp(I(P^g))
                ≥ (1/4) exp(ch/2).                       (TY21.5)

The first inequality is Jensen under the normalized retained law; the second is the chain identity for relative entropy with the two original marginals, adding their nonnegative discrepancies to retained MI. No claimed cancellation of marginal renormalization: the retained pair normalization is explicitly r_*², and reference marginal costs are paid in the KL inequality. PSD and contraction give Tr K_g≥||K_g||²_HS. Therefore

    ||ℛ^(τ/2) C_X A_G||²_HS ≥ (1/4) exp(ch/2).

This is an actual matrix estimate on one common physical time lag. The normalized retained group law never replaces the Perron vector/top of the Wilson transfer.

## Delete both past and constants; add the groups

Let P_E be conditional expectation onto preceding groups in the *whole* noisy slice. The HS deletion budget in the original normalized point-indicator basis is

    ||P_E A_G||²_HS
        = E_E Σ_g 1_{r_E(g)≤exp(δh)} P(G=g|E)²/P_G(g)
        ≤ exp(δh).                                      (TY21.6)

Indeed each term in the good sum is bounded by exp(δh)P(G=g|E). This is the improvement over the inverse-minimum-pattern factor 4^h of MB21.5. There is no need for full group variation or small chi-square of the original untruncated law. The cost consists of a small **probability** erasure at both times, an explicitly charged retained-law entropy reduction, and an exponential but smaller-dimensional past norm budget. Dropping the normalization or treating every pattern as good would not give this gain.

Define J_G=(I-P_E)A_G, F_G=C_X J_G. Importantly use the **full** L²(P_G) domain, including its constant; simply centering f beforehand would not remove the good-indicator component of the prior. J_G subtracts the conditional mean of the already truncated function and removes all constants exactly. It is a contraction into the martingale subspace of the current group (earlier+current minus earlier), so images of different group subspaces are orthogonal in L²(X). Squared coefficients of all F_G applied to all group orthonormal bases sum to at most ||v||² for every v in the physical slice by contraction/orthogonality as in MB21.4–6. Each vector is invariant and flat neutral because its noisy probabilities depend only on invariant contractible packet functions. Measurability in the entire collection does not violate the neutrality. Each vector has zero true stationary mean, even the image of the domain constant.

By HS triangle and contractions, ||ℛ^(τ/2)(C_X A_G-F_G)||_HS≤exp(δ h/2). Since δ=c/8, increase h_0 so exp(δ h)≤(1/16)exp(ch/2) for h≥h_0. With TY21.5, it follows

    Tr(F_G^* ℛ^τ F_G) ≥ (1/16) exp(ch/2).

Let Λ be the centered neutral spectral projection of ℛ^τ for eigenvalues ≥exp(ch/2)/(32·2^h). Since F_G contraction and dim L²(P_G)=2^h, each group has sum of squared projected norms ≥exp(ch/2)/32, by subtracting the contribution from below the threshold. The actual ℛ^τ is PSD and norm at most one. Summing over q groups is legitimate by the Bessel bound just proved, so rank Λ≥q exp(ch/2)/32. The threshold translates to eigenvalues of ℛ ≥exp(-C h/m) since τ≥κ m/2 eventually. This proves TY21.1 with c_1=1/32 and c_2=c/2. This rank argument is not circular: positivity is needed for the retained K_g trace conversion, and the exact Perron normalization is needed for the Hilbert–Schmidt/Bessel spectral estimate, all on the actual Wilson operator.

A possible concern is that the group cardinality h could approach s, which grows with the box. Every finite-cutoff bit law has strictly positive pattern probabilities, so conditional expectations, thresholds and finite-dimensional maps are well-defined. Establish all constants independently of h,s and pass T→∞ at fixed lambda,m,L before letting these grow. No approximation of a growing joint law under the time cutoff is required. For threshold eigenvalues below the physical regime (e.g. h~s) TY21.1 is simply a many-body rank lower bound at very high dimensionless energy, not a low-energy theorem in that regime.

## Scope, sources and falsification

The bound includes the massless oscillator control of MB21: for s independent slow oscillators with energies ≤C/m, occupations chosen from them give binomial many-body rank at energy Ch/m for h≪s; for all h≤s one can use combinations of occupations including repetitions to exceed the lower bound. Thus it gives a stronger necessary spectral constraint on a proposed heat truncation, but does not distinguish massless from massive physical continua where these lattice momenta are still ultraviolet. At physical u extremely larger than m, the corresponding thermal lower bound q exp(c_2 h) exp(-C h u/m) need not be informative. Nor does conditioning partially rare bit patterns prove any upper bound on normalized heat. The hard remaining issue is a renormalized packet construction or a continuous-sector upper estimate at the matched scale. The SU(2) argument cannot be asserted for arbitrary compact simple gauge groups.

This follows the two source strands separately as in MB21 and their saved pinned primary reading records: [reading-openai](reading-openai.md) common-label tensor comparisons, simultaneous compatible weights and Dedekind activation costs; [reading-alpoge](reading-alpoge.md) original November multiplicity/common-period outline and the **distinct** December collaborative mirror modules. The concrete cost here is an actual same-period joint entropy/log-density truncation retaining a sufficient subspace after conditional past deletion; no arithmetic product theorem or automorphic lift is assumed. No additional primary retrieval in this lane. Independent whole-period replicas would multiply collision values (and dimension of tensor-product Hilbert spaces) at a price of additional entire systems, not add rank to the single system considered; here only the conditional readout noises are independent within or between observations. Finite [diagnostics](ward21-typical.py) test exact retained-law normalization, entropy continuity, the conditional deletion charge, rank aggregation and massless controls. These do not establish the inherited Ward estimates. Same-lineage only.
