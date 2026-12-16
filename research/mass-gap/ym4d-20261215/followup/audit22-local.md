# Local all-axis positive-fold countercontrol to normalized defect heat comparison

R22 OpenAI Codex same-lineage exploratory obstruction to a proposed inference, extending [audit21-fold](audit21-fold.md). The older countermodel was a finite nonmicroscopic sign-group convolution. Here even **finite-range homogeneous weights, strict positivity, and marked PSD transfer crossings in all four axes** coexist with strong actual-soft defect occurrence/deletion bounds and order-one normalized hard/soft heat discrepancy. The hard reference is a ferromagnetic four-dimensional Ising-type spin model with equal spatial and temporal coupling of order beta. This is emphatically NOT the Wilson SU(2) dynamics, and cannot disprove a microscopic Wilson estimate using additional structure. The softening lifts an almost degenerate color pair; the two-state color is an ordinary spin, not a Wilson gauge/magnetic class. All finite-cutoff tops are simple.

## A finite local model with arbitrary marked fugacities (AL22.1)

Take a periodic four-dimensional cubic lattice, even spatial side n≥4, N=n³, time period P≥4. Slice spins x in {+,-}^N have counting reference (probability reference just supplies an overall scalar, immaterial to normalized traces; keep counting throughout). Spatial nearest-neighbor links at each time have positive weight exp(-J 1_{x_i≠x_j}), J>0. At each temporal bond there is a local auxiliary bit b with a four-coordinate defect word either 0000 or 1111 (tied coordinates in one cell only). Define its joint positive bond weights by

    L_0 = [[1,r],[r,1]],  r=e^-J,
    D=diag(1,1/2),       L_1 = t^4 D L_0 D,  0<t<1,
    L_eta = L_0 + eta^4 L_1, 0≤eta≤1.

The bit weight for b=0 is L_0(s,s'); for b=1 it is eta^4 L_1(s,s'). Thus eta acts as an actual per-coordinate fugacity for the length-four defect. Each bit reference is counting and its hard b=0 term is normalized as above; independent fair-bit reference would cancel a common factor. All entries of L_0 and L_1 are strictly positive. Both are positive definite, since L_0 has eigenvalues 1±r>0 and D is invertible. L_eta is positive definite even for arbitrary nonuniform eta bond by bond, and the model after summing bits has strictly positive local nearest-neighbor weights. At eta=0 hard weights are exp(-J 1_disagree) **in all four axes**. At eta>0 the time-bond perturbation discriminates the + and − colors; no same-vacuum or preserved exchange symmetry premise is implied.

These are genuine marked positive crossings in every direction, not just temporal RP. Read the transfer along the original time: crossing bit sums on each bond give the PSD L_eta, tensor across sites, and tangential weights are positive multipliers. Read along any spatial direction: crossing spatial bonds have PSD L_0, original time-bond variables and their nonuniform eta factors lie wholly within the slice. Integrating tangential bits makes positive slice multipliers, or keeping them as slice reference gives the same result. Thus the usual PSD-factor Schatten replication applies for arbitrary deterministic bond/cube fugacity marks in any axis, using the same actual denominator. This statement is about crossing factors/slice measures needed for folds (not RP for observables assigned ambiguously to crossing bits).

Conditioned on an actual whole spin path, all bits are independent but spins are not: for any bond,

    P_eta(b=1 | spin path) = eta^4 L_1(s,s') / L_eta(s,s') <= (eta t)^4.

For a deterministic set A of defect coordinates, let k be the number of touched bit cells; k≥|A|/4. Their joint occurrence probability under the fully normalized model is ≤(eta t)^(4k)≤(eta t)^|A|, uniform cutoff/time and actual background. More generally for nonuniform fugacities retain the factors of each touched cell with its own eta. A one-layer defect is at least four coordinates; marks in a single coordinate cost (eta t)^4. At each changed bond the hard-to-defect unweighted insertion ratio L_1/L_0≤t^4 pointwise, irrespective of endpoint spins. Thus deleting any nested actual word history with D removed coordinates costs a ratio at most t^D of the unweighted joint path integrands, and also after summation; including fugacity gives its additional eta^D. There is no all-flat-only denominator or long-range deletion issue for these disjoint cells. Uniform stationary local occurrence follows by the fixed-cutoff top limit, since the transfer has strictly positive entries and simple Perron top. Two independent actual full experiments pay the product of the occurrence bounds for their separate touched cells (not independence of spin paths within a single sample). Colored overlap moment counting on these disjoint length-four words is at least as simple as RG21's min-four component control.

## AL22.2: actual normalization and two different heat limits

Choose any constants c,d,γ>0 with 3c+d>4γ. Let beta→∞, with even n=exp(c beta+o(beta)), integer u=exp(d beta+o(beta)), t=exp(-γ beta), and **J=K beta**, K any fixed number >3c+2d. Thus J is linear in beta, volume-independent as a bare coupling (the wrong model, not Wilson). Let

    M(x)=exp(-J #{disagreeing spatial bonds in the slice x}),
    C_eta(x,y)=prod_{i=1}^N L_eta(x_i,y_i),
    T_eta=M^(1/2) C_eta M^(1/2),     r_eta=||T_eta||,
    H_eta(u)=Tr[(T_eta/r_eta)^u].

T_eta is a strictly positive finite PSD transfer; physical spin configurations are all counted, not conditioned on constant color. Its actual own top r_eta is simple. Write Q for the orthogonal projection onto the two constant-spin slices and A_eta=Q C_eta Q on the full slice Hilbert space. Put h=(eta t)^4. On those two constant configurations its nonzero block is

    [[a,b],[b,e]],
    a=(1+h)^N,    e=(1+h/4)^N,    b=r^N(1+h/2)^N.

Because M=1 on constants, Q T_eta Q=A_eta. We need a cutoff- and period-controlled error on the full actual normalized heat, not simply assuming constants exhaust the model.

A spatial slice with root spin specified is uniquely determined by the set of disagreement bonds, by connectedness. There are 3N spatial bonds. Consequently the total M mass of nonconstant slices satisfies

    S := Σ_{x nonconstant} M(x)
      <= 2 Σ_{k≥1} binom(3N,k) e^-Jk
      = 2[(1+e^-J)^(3N)-1] <= C N e^-J

for all sufficiently large beta along the prescribed sequence (Ne^-J→0). This sum upper counts inadmissible disagreement sets; no lower bound or independence claim. Every matrix entry C_eta is ≤a, because r≤1 and the maximum single-site entry is 1+h. The matrices T_eta and A_eta agree on the constant-constant block, and A_eta is zero elsewhere. Thus

    ||T_eta-A_eta||²_HS / a² ≤ (2+S)²-4 = 4S+S²,
    ||T_eta||²_HS/a² ≤ (2+S)².

These use exact counting over the amplitudes sqrt(M(x)M(y)). Let δ=(4S+S²)^(1/2)=O(√(N e^-J)); then uδ→0 by K>3c+2d. In particular no omitted 2^N factor. Eigenvalue min–max gives r_eta≥||A_eta||≥a and third and later eigenvalues of T_eta at most aδ. For u≥2 their total normalized heat contribution is at most

    Σ_{j≥3} (λ_j(T_eta)/r_eta)^u ≤ δ^(u-2) (2+S)² ->0.

This pays for the **whole** tail despite exponentially many slice states.

At eta=0, a=e=1,b=r^N, so eigenvalues of A_0 are 1±r^N. By Weyl the second eigenvalue of T_0 is ≥1−r^N−δ, and r_0≤1+r^N+δ. Since u(r^N+δ)→0, their ratio to power u tends to 1. Together with the actual HS tail this gives H_0(u)→2.

At any **fixed eta>0**, the second eigenvalue of A_eta is ≤e (min–max with the basis vector of color −) and the top ≥a. Hence

    λ_2(T_eta)/r_eta ≤ e/a+δ
                   = ((1+h/4)/(1+h))^N +δ
                   ≤ exp(-C_eta N t^4)+δ

for absolute C_eta>0 depending only on fixed eta (integrate derivative log(1+h)−log(1+h/4)≥(3/10)h for h≤1). Since uNt^4→∞ and uδ→0, the u-th power tends to zero: |(q+δ)^u−q^u|≤uδ(1+δ)^(u−1)→0 for q=exp(-C_eta N t^4)≤1. The same tail bound yields H_eta(u)→1. In particular

    H_eta(u)/H_0(u) -> 1/2 not 1.                                    (AL22.2)

All statements use own tops at every cutoff. The choice γ=0.26156... of REn21 or even any larger γ satisfying 4γ<3c+d is permitted. No amount of just stronger PSD-fold bookkeeping, local rarity (even conditional given all actual continuous/spin analogue records), deletion, or local replication eliminates the accumulation of a bulk perturbation splitting an almost-degenerate vacuum pair. This example has no requirement of microscopic SU(2) geometry, no true Wilson gauge sectors and no correct Yang-Mills continuum matching. In particular the original independent-spin-sign group construction has been replaced by an ordinary local spin model; this does not certify a Wilson sign-code counterexample. It identifies exactly another hypothesis insufficient on its own. A Wilson argument may exploit Ward identities, its unchanged gauge structure or a continuous-sector insertion cancellation not present here.

Tensoring the entire model with a decoupled regulated gapless Gaussian factor preserves its defect statistics and all ratios AL22.2, while multiplying actual normalized heat by the Gaussian thermal factor with a low excitation at energy O(1/n). Even a heat comparison that exactly succeeded would leave that continuous obstruction. This follows from separate actual tops and exact tensor traces, not independent measurements of two modes from one field. The saved distinct OpenAI and Alpöge reading records in magnetic21 and audit22 specify which source locations were read with their pin/mirror limitations; no arithmetic theorem has been imported. This concrete check stresses that common-period comparison and charged replication alone do not compare true top-relative dynamics under a small extensive change. Diagnostics use exact small-spin local eigen/mark/fold arithmetic and the limiting inequalities/HS cost, not a numerical Wilson simulation. No independent/formal verification.
