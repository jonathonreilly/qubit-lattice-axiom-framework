# Orthogonal innovation products and polynomial-in-volume neutral rank at fixed inverse packet scale

R21 OpenAI Codex working argument, 16 December 2026 UTC. Actual isotropic Wilson SU(2), true ordinary finite-spatial stationary Perron-normalized transfer. Uses [W20](ward20.md), its Ward/Hodge/rectangle inputs, and L2 noisy-readout estimate [MB21](ward21.md). Same-lineage conditional on those inherited derivations, not independent/formal verification. This gives a stronger **fixed low lattice-energy many-body rank floor** than the grouped entropy estimate: products of all subsets of labels are orthonormal in the one actual noisy law even when the labels are dependent. The two-time comparison requires a new joint-history Ward charge and retention of true local slice frames.

## Result and quantifiers

Fix 0<alpha<1/3, fixed packet differentiation order J≥3, fixed b with bJ>2, geometry and margins of W20. Take dyadic m→∞, m≤lambda^alpha, R≈m^(1+b), even spatial side L sufficiently large as there. At fixed lambda,m,L take the true even-period T→∞ limit first. For **any fixed integer h≥1**, there exist constants c_h,C_h>0, such that for eventual m uniformly in allowed L,

    rank Π(1-P_Ω) 1_[exp(-C_h/m),1](ℛ)
                          ≥ c_h (L/m)^(3h).              (IP21.1)

Here ℛ,Π and vacuum as in W20; constants can deteriorate with h and alpha. Unlike W20.2's linear volume rank, this gives every fixed power of the packet volume at a fixed multiple C_h of inverse lattice packet size, with no independent-field product assumption. Only c_h and C_h vary with h; no claim at h→∞ from these constants. The corresponding normalized heat lower bound is 1+c_h (L/m)^(3h) exp(-C_h u/m). This is not a physical upper heat or mass-gap construction, and m remains in the polynomial weak-coupling domain. A useful variable-h extension is given below.

## 1. A single exposed magnetic Ward test against joint two-time histories

Use the simultaneous packet grid of step Dm, D≥100 multiple of four, with s≥c(L/(Dm))³ labels, aligned side-4m cells and time zero lower face. Let τ∈[1,m]. At times 0 and τ independently sample readout bits X_j,Y_j conditional on the actual pair of slices, with p_j=1/2+g_j(0)/4 and p'_j=1/2+g_j(τ)/4 in [1/4,3/4]. The two fields are not independently sampled. Let A(U)=E[a|entire field] be the reading of any bounded or L2-unit test a of arbitrary bits at both times with indices j<i. The product Bernoulli readout probabilities give the exact single-hit derivative against each label with L2 norm ≤4, by the conditional score identity of MB21.4. No derivative of the test on the discrete labels occurs.

An exposed magnetic Hodge potential for packet i at time zero has the same W20.5 bounds and cutoff error. To apply W20.7 to prior bits at time τ, one cannot silently compute their radial marks using the common four-dimensional root paths (they were defined by spatial paths in the true slice). Here is a direct derivative charge preserving the original marks. Every touched side-4m cell is an aligned child of an enlarged shifted grid as in W20. Both times are in that child's time extent. For a spatial packet at τ, prepend the common grid's path to its spatial cell root at time τ and then use its own spatial-only paths. This changes its vector by one common conjugation, leaving the radial test unchanged. Derivatives of that entire prepended prefix contribute a common commutator annihilated by radiality. At a marked face's positive edge with tail x compare this prepended-and-spatial path to the original common-grid path to x. Their outer prefix to the side-4m cell cancels. The remaining paths are monotone (time first or permuted) inside that cell, with length O(m). Coordinate sorting by O(m²) elementary unit swaps bounds the difference between their products in L2 by Cm²/λ, using the elementary plaquette L2 defect and telescoping unitary products. This is the coarse **area**, not an assumed perimeter improvement. Similarly each spatial-frame local face transport costs at most Cm²/λ by sorting; the original W20 time-zero frame has the sharper bound there but it is not needed here.

At fixed marked local spatial frame, variation of each face has four elementary generator insertions. The generator in the new frame is the old deterministic h0(e) conjugated by the compared paths, where h0 denotes the cut-off exposed potential. Replacing every bounded local transporting product by identity costs C m²/λ in L2 times the generator supremum, by unitary telescoping; the leading signed sum is the deterministic curl dh0. Derivative of the remaining internal spatial frame path has at most Cm generators and introduces commutators with the unscaled plaquette, of L2 norm C/λ after the Ward factor λ^(-1) cancels the scaling λ. This contribution is covered by the same coarse (m²/λ)sup|h0| bound. Radial gradient has bounded norm. Applying Minkowski with the deterministic absolute packet weights gives on every allowed grid

    ||λ^(-1)D_h0 g_j(τ)||₂
      ≤ C ||f_j||₁ [sup_near_j |dh0| + (m²/λ)sup_near_j |h0|].     (IP21.2)

This argument differentiates actual spatial paths; it does not need a time-frame equivalence of the joint distributions. The generator's coefficients themselves are not differentiated in applying the vector field. For g_j(0) W20.6/MB21.4 already gives the smaller m/λ coefficient. Since ||f_j||₁≤Cm², W20.5 and the same summable spatial shell count bound the total derivative charge on the double-history A by

    E|λ^(-1)D_h0 A|
       ≤ C[D^(-J-4)+(m³/λ)D^(-J-3)].

This is uniform over the number of other packets, including all earlier labels at both times. The weight of a varied generator on a remote touched cell is the corresponding deterministic potential supremum, not a sum of all other packet coefficients. The test against a double-history bit law costs one derivative per touched probe, not a product of copy probabilities.

Apply the W20 exposed characteristic ODE using L2 residuals W19.7–8 and the just-proved derivative estimate. It works also for the squared exposed radial mark: write g_i(0)^2 as a double independent sphere integral of exp(i(ξ+ξ')·Y_i(0)), and use the same Ward comparison uniformly for color length ≤2 (fixed-order coefficient bounds as in W19 section 7). This is a deterministic angular integration on one actual magnetic vector, not two independent Wilson field measurements. After integrating and subtracting the no-history expectation, both centered radial mark and centered squared radial mark have L2 conditional projection onto the paired history bounded by

    ε'=C[D^(-J-4)+m³ log^C(2λ)/λ+m^(2-bJ)+(m³/λ)D^(-J-3)].
                                                               (IP21.3)

The ordinary time-zero mark can be used without its square for the earlier single-time estimate. Taking a dual L2 supremum as in MB21.4 is permissible since the conditional readout distribution is finite, and the derivative score charge was L2. All projections use the actual double-history bit law. Fixed-spatial stationary limit passes these finite-dimensional conditional norms as before (all pattern probabilities are positive).

## 2. Approximate conditional paired-bit correlations, not independent slices

Let ℱ_i be generated by the paired history X_j,Y_j,j<i. Write p=E X_i=E Y_i (stationarity, p∈[1/4,3/4]); translation gives identical marginals but is not required. From IP21.3 and conditional independent noise, ||E[X_i|ℱ_i]-p||₂≤C ε'. For Y_i use W20.3's genuine lag cost ||g_i(τ)-g_i(0)||₂≤C sqrt(τ/m) and conditional contraction. For X_iY_i its conditional expectation is the conditional expectation of p_i p'_i; replacing p'_i by p_i costs C sqrt(τ/m), and p_i² is a fixed degree-two polynomial of g_i(0). IP21.3 controls its projection. Also subtract the error in replacing the unconditional joint expectation. It follows that the ℱ_i conditional mean of the ordinary normalized **marginal** bit product (X_i-p)(Y_i-p)/(p(1-p)) differs from its unconditional r_i by L2 error ≤C(ε'+sqrt(τ/m)). No assumption of conditional independence of paired observations after conditioning just on past is made.

Now in the single-slice noisy law let

    a_i(X)=P(X_i=1|X_<i),     e_i(X)=(X_i-a_i(X))/sqrt(a_i(X)(1-a_i(X))).

Use the same functions on the second slice. Pointwise a_i∈[1/4,3/4] (conditional expectation of actual readout probability) and |e_i|≤sqrt(3). MB21.4 bounds ||a_i-p||₂≤ε≤ε'. Replacing normalized marginal bits by these conditional innovations costs ≤C ε' in L2 (each function of a_i is uniformly Lipschitz on this interval, and both factors bounded). Conditional contraction gives

    ||E[e_i(X)e_i(Y)|ℱ_i] - r_i||_1
                           ≤ C(ε'+sqrt(τ/m))=:ζ.          (IP21.4)

We have used L2 to bound L1; the latter is enough below. By W20.3, for τ≤κ_0 m with κ_0 sufficiently small fixed, the covariance of the actual two noisy bits is at least γ>0, so r_i=Cov(X_i,Y_i)/[p(1-p)]≥r_*>0 uniformly in i. Cauchy–Schwarz gives r_i≤1. This is explicit same-period signal, not a marginal variance alone.

## 3. Orthogonality of all subset-products in one dependent noisy law

For each subset S⊂{1,…,s} define w_S(X)=∏_{i∈S} e_i(X), with w_empty=1. These are **exactly orthonormal** under the one true noisy marginal: for S,S' peel their largest index; if present only once, conditional mean of e_i given X_<i is 0; if present twice, conditional second moment is exactly 1 and remove it. Recurse to the empty set. No assertion that the innovations themselves are mutually independent. This gives an exact complete family of 2^s functions and handles every subset simultaneously without grouping or conditional-density truncation.

Across the actual pair of slices, for a subset S of size h peel the largest index in the same order using IP21.4. The preceding product ∏_{j<i,j∈S} e_j(X)e_j(Y) is ℱ_i-measurable with absolute value ≤3^(h-1). Recurring and using r_i≤1,

    E[w_S(X) w_S(Y)] ≥ ∏_{i∈S} r_i - ζ Σ_{j=0}^{h-1}3^j
                       ≥ r_*^h - (ζ/2)3^h.              (IP21.5)

Error is an explicit price per retained product, growing exponentially in h, not assumed free. Choose fixed h, then D large and τ=floor(κm) with κ∈(0,κ_0] sufficiently small fixed, and eventual m, to ensure ζ3^h ≤r_*^h. Constants from IP21.3 are uniform in s. Then (IP21.5)≥r_*^h/2 for **every subset** of size h. This common estimate does not require independent sampling of the subsets.

Compress w_S via C_X, the true conditional expectation on the single stationary slice, obtaining f_S=C_X w_S invariant gauge and flat neutral, and centered for h≥1. Bessel across all subsets follows from orthonormality and contraction of C_X^*, exactly as W20 but exponentially many domain directions. The exact Markov pairing on the actual normalized Wilson transfer gives ⟨f_S,ℛ^τ f_S⟩=E[w_S(X)w_S(Y)]≥r_*^h/2. Thus each f_S contributes squared spectral weight ≥r_*^h/4 onto the centered-neutral projection of ℛ^τ for eigenvalues ≥r_*^h/4, since ||f_S||≤1 and ℛ^τ is PSD norm≤1. Summing and Bessel gives

    rank Π(1-P_Ω) 1_[(r_*^h/4)^(1/τ),1](ℛ)
                           ≥ (r_*^h/4) binom(s,h).         (IP21.6)

The finite spatial transfer is compact. For fixed h, τ≈κ m and s≥c_h(L/m)^3→∞, so this proves IP21.1. The norm and trace are of the same true normalized transfer throughout. Products of unrelated noisy variables from independently sampled fields would have zero centered paired correlation and would not be Bessel vectors in the Hilbert space of this one slice.

## Variable-h variant, controls, and limits

One can let h grow logarithmically without relying on unknown h-dependent profile constants. Fix b=1 and any fixed J≥3. Fix 0<a,d<1, round D≈m^d to a multiple of four, and choose τ=floor(m^(1-a)). With zeta=1/alpha-3>0 set rho=min(zeta/2,J-2,d(J+4),a/2)>0. Then ζ=O(m^-rho) in IP21.4 at eventual m (absorb fixed log powers in zeta/2). Let h=floor(rho log m/[2 log(3/r_*)]), with any fixed r_* as above less than one. Then ζ3^h/r_*^h=O(m^-rho/2) and IP21.6 holds on the growing family. This gives rank ≥(r_*^h/4)binom(s,h) at lattice energy O(log m/m^(1-a)), with s≥c(L/m)^3 m^(-3d) (and L≫m², so s≫h). In particular log rank grows at least as a positive constant times (log m)^2, stronger than the grouped construction's volume times exponential-in-h count. The threshold worsens by the factor m^a relative to h/m, as explicitly paid for the vanishing lag discrepancy in the paired Ward argument. For every fixed h, the fixed D,κ construction is sharper at inverse packet energy and avoids all power loss. Neither result controls arbitrarily large m at a specified matched beta.

Massless control: with n≥c(L/m)^3 independent oscillator modes of dimensionless energies ≤C/m, occupying h distinct modes gives binom(n,h) orthogonal states at energy ≤Ch/m. This satisfies the fixed-h rank order and the variable-h comparison. The many-body constraint is therefore a UV obstruction to truncation, not an infrared positive-edge inference. The true jointly observed law and Perron pairing, rather than unweighted tensor ranks or pointwise deterministic product of eigenvalues, are essential.

The concrete inspiration and source scope are as in MB21 and [TY21](ward21-typical.md): an actual common-alphabet inner-product comparison, every derivative cost charged, and multiplicity arising from orthogonality in the same experiment. The distinct saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) pinned primary/mirror notes describe respectively Euclidean/arithmetic/adelic simultaneous tensor costs and the November iterated-lift/common-period multiplicity outline versus the December collaborative project-zeros proof. No arithmetic or number-theoretic theorem is assumed here. Replicating independent actual experiments yields a tensor-product Hilbert space, not the orthonormal subset-products of a single correlated noisy observation. No new primary retrieval in this lane; use the saved record. [Finite diagnostics](ward21-products.py) test exact basis orthogonality in a correlated law, paired-history peeling and actual spectral Bessel comparison. Same-lineage only; no verification of Ward prerequisites. Next: either renormalize packet-scale arguments beyond m polynomial in lambda or attack the actual coupled continuous thermal upper bound at matched physical scale; these rank floors limit only proposed truncations.
