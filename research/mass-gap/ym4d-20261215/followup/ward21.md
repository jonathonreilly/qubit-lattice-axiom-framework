# Dense L2 Ward testing and a many-body neutral microcanonical rank floor

R21 OpenAI Codex working argument, 16 December 2026 UTC. Actual ordinary Perron-normalized isotropic pure four-dimensional Wilson SU(2). Inherited [W20.3–7](ward20.md), [W19.7–9](ward19.md), and the elementary/rectangular moments therein; none is independently certified. This extends the unseeded stationary packet **spectral rank** bound rather than the maximum packet scale. The new ingredients are a full L2 conditional-mean estimate for the dense noisy array, joint conditional chi-square budget for groups of labels, and orthogonal martingale subspaces to add all groups on the **same actual transfer**. This does not produce an upper heat bound, a physical edge, or a construction.

## Claim

Write beta=lambda² and use the fixed-spatial Perron passage, geometry, margins and thin magnetic packets of W20 at dyadic m→∞, m≤lambda^alpha with fixed 0<alpha<1/3. Allow a fixed arbitrary differentiation order J≥3 in the smooth packet (called k in W20), and fixed b=1. Rescale the packet profile by a fixed constant so that its limiting single-color Gaussian variance (F18.6) equals 1. Put R=m². Choose deterministic packet spacing Dm inside a spatial cube of side L/10, with D a multiple of four, D≥100 and L sufficiently large as in W20. The spacing can grow with m provided Dm≪L. Denote the number of packets by s (at least c(L/(Dm))³). Denote by P_Ω the constant/vacuum projection, by Π the gauge-invariant flat-sign-neutral projection and by ℛ the true stationary one-step normalized transfer on L²(Ω² dU). They commute. Define integer τ=floor(κ m) for a sufficiently small fixed κ>0 as in W20.3 (after rescaling). Constants below do not depend on D, s or L.

There are positive constants c, C, C_J (c may be taken independent of J after that normalization; κ and C_J may depend on J) such that, for all sufficiently large m along the stated regime, the following holds. Write
     
    ε=C_J[D^(-J-4)+m³/λ log^C_J(2λ)+m^(2-J)+(m²/λ)D^(-J-3)].

For any integer group size 1≤h≤s, if ε is sufficiently small and

    16·4^h h² ε² ≤ (exp(ch)-1)/4,                         (MB21.1)

then

    rank Π(1-P_Ω) 1_[exp(-C h/m),1](ℛ)
         ≥ (floor(s/h)/8)(exp(ch)-1).                    (MB21.2)

In particular, for each fixed alpha<1/3, choose J sufficiently large but fixed, and choose D growing like m^d for a sufficiently small fixed d>0. There is some sigma>0 such that

    rank Π(1-P_Ω) 1_[exp(-C log(m)/m),1](ℛ)
          ≥ c' (L/m)^3 m^sigma/log(m).                   (MB21.3)

The many-body rank at energy O(log m/m) now grows by a positive spatial-scale power beyond the dense one-mode rank O((L/m)^3) at energy O(1/m) established in W20.2. These are dimensionless lattice energies. At actual physical scaling a→0, divide by a; no estimate here fixes a as a function of beta. The statement is genuinely about spectral multiplicities above the stated normalized eigenvalue thresholds, not inference from a scalar trace alone.

## 1. Upgrade W20.4 to L2 dense conditional prediction

Let X_i be the independent noisy bits given the field, p_i=1/2+g_i/4∈[1/4,3/4]. Fix **any** finite preceding subcollection and a real test a of those bits with joint-law L2 norm at most one. Set A(U)=E[a(X)|U], as in W20; now ||A||₂≤1. The multi-affine derivative has the exact identity

    ∂A/∂p_j = E[a(X)(X_j-p_j)/(p_j(1-p_j))|U].

Its L2 norm under the actual field measure is at most 4: apply conditional Cauchy–Schwarz (or the bound on the single-bit score), then integrate E|a|². Finite cutoffs and nonzero bit-pattern probabilities mean any such a is bounded at fixed parameters, though we make no uniform infinity-norm assumption.

The actual single-hit bound W20.6 is also valid in L2: each scaled local face insertion differs from its deterministic curl by a fixed sum of local framed-edge deviations (no product of random large field factors, because the partial transports are unitary). The rectangular second moments bound each by C m/λ; the common-prefix commutator vanishes on a radial mark as in W20.6. A remaining internal-path generator contributes its deterministic magnitude times the unscaled plaquette deviation, of second norm C/λ, multiplied by at most Cm edges. Radial gradient is bounded uniformly. Hence on every grid the L2 counterpart of W20.6 is

    ||λ^(-1)D_h0 g_j||₂ ≤ C ||f_j||₁ [sup|dh0| + (m/λ)sup|h0|],

where h0 is here the **cut-off** exposed-packet Hodge potential. Use W20.5 and exactly its summable shell count, which is uniform in D≥100 (including growing D). Cauchy–Schwarz against ∂A gives

    E|λ^(-1)D_h0 A| ≤ C[D^(-J-4)+(m²/λ)D^(-J-3)].

For the undifferentiated A times the phase and the hit on the exposed phase, use the average of the true L2 residual/phase errors W19.7–8, with the general-order cutoff in W19 section 7. This is precisely the available stronger norm in W19. There is no independence between A and the residual. Their product is bounded by Cauchy–Schwarz on the same normalized Wilson law. Solve the same characteristic ODE, subtract the case A=1 times EA, average grid and colors. The radial mark is independent of its outer prefix. Conditional readout noise is independent given the field, so the last step of W20.4 remains valid. Consequently

    ||E[X_i|X_preceding] - E X_i||₂ ≤ ε.                  (MB21.4)

One may increase the fixed coefficient C_J. The constants are uniform over **every** preceding subcollection and its full L2-unit dual ball. A sparse preceding set is allowed or may be obtained by tower property. The actual fixed-spatial Perron passage is taken at fixed lambda,m,L. Each involved bit pattern probability is at least 4^(-number of bits), by the conditional p bounds. Thus the conditional-mean norms on the finite array pass to stationarity with no uniform growing-dimension claim.

Why this is different from W20: its bounded test yields an integrated L1 error ε and then squared-norm error ≤ε. (MB21.4) directly yields squared-norm error ≤ε². Simply replacing bounded by L2 tests without charging the derivative of the noisy observation would not justify it.

## 2. A joint chi-square cost for a group, not independent Wilson samples

Partition the s fixed noisy labels into q=floor(s/h) groups of h, discard the remainder, and order by groups. Let G be one group X_{i_1},…,X_{i_h}; E denotes all earlier groups. Let p^0_G be the product of the unconditional one-bit marginals. For every fixed earlier pattern, compare the conditional group law to p^0_G by sequential replacement of transitions. Total variation here is one-half L1 on a finite set. The elementary inequality is

    TV(P(G|E),p^0_G) ≤ Σ_{j=1}^h E[ |P(X_{i_j}=1|E,G_{<j})-P(X_{i_j}=1)| |E ].

To verify it, telescope the h chain transitions, retaining the actual prefix law and the reference product suffix at each comparison. The right side is the sum of the genuine prefix-averaged one-bit distances. Take L2 over E, use conditional Jensen and MB21.4 termwise, obtaining a norm ≤h ε. Unconditioning gives TV(P_G,p^0_G)≤h ε. Thus

    ||TV(P(G|E),P_G)||_{L²(E)} ≤ 2h ε.

Each unconditional pattern has P_G(g)≥4^(-h) by conditional noise. The exact conditional chi-square comparison yields

    E chi²(P(G|E)||P_G)
       ≤ 4^h E (Σ_g |P(G=g|E)-P_G(g)|)^2
       ≤ 16·4^h h² ε²=:B_h.                              (MB21.5)

The reference product here is not the distribution of several Wilson spatial cells; it only charges a cost of comparison of the joint noisy law. The actual normalization in every conditional is retained.

## 3. Spectral weight from the true common-period pair prediction

At time 0 and τ take the same h packet readings with fresh independent readout noise conditional on the field, denoted G and G'. W20.3 gives covariance of each bit pair at least γ=v0/32 for suitably small κ>0 and eventual m; v0>0 may be chosen independent of J after normalizing the limiting magnetic variance to 1. The entropy chain and (MB21.4) give H(G)≥Σ_i H(X_i)-h ε log3. Also H(G|G')≤Σ_i H(X_i|Y_i); one-bit mutual information ≥2γ² as in W20.8. Hence I(G;G')≥c h, with c=γ² for ε eventually small; γ can be the same strictly positive constant for all fixed J, with κ allowed to depend on J.

Let C_G:L²(G)→L²(π) be conditional expectation of a group function given its slice. Both times use identical C_G by stationarity. The **actual** common-period pair prediction is K_G=C_G^* ℛ^τ C_G, a positive contraction. Its squared Hilbert–Schmidt norm is the collision sum of the joint law divided by both true marginals and hence ≥exp(I). Positivity and contraction imply Tr K_G≥||K_G||²_HS≥exp(ch). Constants are invariant. Let H_G be centered L²(G), of dimension 2^h-1, and C_G^0 the restriction. It follows

    ||ℛ^(τ/2) C_G^0||²_HS ≥ exp(ch)-1=:S_h.               (MB21.6)

This step prices the actual normalized trace of the prediction at one lag. We never replace it by an unnormalized transfer or use a second Wilson configuration to stand for the adjacent slice.

## 4. Orthogonal martingale subspaces add all the groups

Work in the law of the **whole** simultaneous noisy array X on the one stationary slice. I_G:H_G→L²(X) is the isometric embedding; let P_E be conditional expectation onto earlier groups and J_G=(I-P_E)I_G. Its image lies in the martingale subspace of the filtration of groups (measurable on current-and-earlier groups, orthogonal to the earlier sigma field). It is a contraction. Different such group subspaces are orthogonal. Write C_X for the full-array contraction into the neutral physical slice; C_X I_G=C_G^0 and define F_G=C_X J_G. For an orthonormal centered basis e_a of H_G, the family {F_G e_a} over all groups is Bessel with constant one: the adjoints J_G^* see only their respective orthogonal martingale subspaces, and C_X is a contraction. Every image has stationary mean zero and is gauge invariant and flat neutral.

The error in deleting past information is **exactly** controlled by joint chi-square:

    ||P_E I_G||²_HS = E chi²(P(G|E)||P_G) ≤ B_h.

Indeed expanding the conditional density ratio minus one in the centered orthonormal basis gives this equality by finite Parseval. Thus ||ℛ^(τ/2)(F_G-C_G^0)||_HS≤√B_h by contractions. If B_h≤S_h/4 as in MB21.1, triangle with MB21.6 yields

    Tr(F_G^* ℛ^τ F_G) ≥ S_h/4.

Let Λ be the neutral centered projection onto ℛ^τ eigenvalues ≥ S_h/(8·2^h). Eigenvalues below this threshold are bounded by the threshold, and Tr(F_G^* F_G) ≤2^h-1. Those above have eigenvalues ≤1. Therefore

    Σ_a ||Λ F_G e_a||² ≥ S_h/8.

Summing over groups, Bessel bounds this sum by rank Λ. Because τ≥κ m/2 eventually and -log(S_h/(8·2^h))≤C h for h≥1, rank Λ gives MB21.2. The finite-spatial Wilson transfer is compact, so the spectral projection at this positive threshold is finite-dimensional. The actual vacuum is excluded exactly; this does not prove vacuum uniqueness in a continuum limit. Note the necessity of pricing the conditional densities: independent samples of unrelated bit arrays would not have the common Bessel family on the actual slice; distinct group functions without subtracting past information need not have an additive rank budget.

## 5. An explicit growing-group regime and limits

Let zeta=1/alpha-3>0; choose p=min(zeta/2,1/2). With c as in section 3 set d=cp/(24 log 2) (decrease c to at most one if necessary). Fix J≥3 so large that d(J+4)≥p and J-2≥p. This is permissible because the packet variance was normalized to a universally fixed Gaussian variance, yielding the same positive c across fixed J (while κ and other constants can degrade). Use D rounded up to a multiple of four with D≈m^d and h=floor(p log m/(2 log 2)). Then geometry Dm≪m²≤L is automatic, and ε=O(m^-p) since the fixed log power in m³/λ is absorbed by zeta/2. Thus B_h=O(m^-p log²m), and MB21.1 holds. The number of groups is at least c(L/(Dm))³/h eventually, while S_h≥c' m^(cp/(2 log 2)). Combining with D³≈m^(cp/(8 log 2)) gives MB21.3 with sigma=3cp/(8 log 2)>0. All constants fixed in advance. If one takes J tending to infinity with m, the moment and kernel constants are not controlled; no such limit was used.

This strengthens the low-energy multiplicity obstruction to a finite-rank continuous heat approximation at thresholds log m/m. It does not control the exponentially long hypothetical physical matching scale where m is much smaller than u. The lower bound on Tr(Πℛ^u) from MB21.2 is exactly 1+rank lower bound·exp(-C h u/m); this may be negligible at long physical times. There is no argument that a gapless theory fails the estimate. A massless oscillator field in a finite box has order (L/m)³ modes with dimensionless energy ≤C/m; choosing h distinct unit occupations among these modes already gives choose(floor(c(L/m)³),h) states at energy ≤Ch/m, exceeding the bound in the above range. This is a genuine massless control, not a solution of the non-Abelian interacting problem. No statement for general compact simple groups.

The source principles are distinctly those in [reading-openai](reading-openai.md)—Euclidean common-label/Hilbert–Schmidt comparison, arithmetic/adelic simultaneous preservation of costs, auxiliary labels in the Dedekind work—and [reading-alpoge](reading-alpoge.md)—the November original p.4 iterated theta/multiplicity/common-period averaging outline and the distinct December collaborative project-zeros mirror readings. We invoke none of the arithmetic/divisibility or analytic number-theory results as a theorem about Wilson fields. The explicit adaptation here is to charge a joint Gaussian-type chi-square cost of retaining readings conditional on other labels at the same normalized experiment, and add a common orthogonal subspace rather than multiple copies of the same state. Independent entire experimental copies multiply collision costs and require separate physical systems, not extra rank in the original transfer; fresh conditional noise is the only auxiliary independent sampling on a fixed field. No new primary-text retrieval in this lane; rely on saved pinned records and the lead's current targeted reads. Finite [diagnostics](ward21.py) check the derivative and group budget, the actual reversible finite-state compression with prior deletion, and growth/massless arithmetic. They do not certify inherited Wilson estimates.

Next: find a genuinely new renormalized packet construction or continuous thermal upper estimate at matched scales; use MB21.2 to quantify how many short-lattice-scale modes a proposed continuous transfer truncation discards. The polynomial support scale and the absence of physical matching remain the main limitations.
