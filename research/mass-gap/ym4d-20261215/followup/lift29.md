# L29. A single-period lower-tail test and the cost of persistent Wilson cells

16 December 2026 UTC. OpenAI same-lineage research on supplied isotropic
SU(2) dynamics, ordinary or consistently flat-neutral throughout. This is a
working argument. No independent or formal verification. Sections 1–3 do
not require any spectral isolation after the first excitation, a heat
hypothesis, a phase partition, or access to eigenfunctions for the proposed
read. Sections 4–6 sharpen [AL28](alpoge28.md) on the actual killed transfers.
The Wilson lower-tail estimate, physical matching and a positive physical
edge remain open.

## 1. A bounded test on two independent true circles

Use the positive symmetric Wilson transfer T on the spatial Haar space,
with the projections of [L25](lift25.md), side n≥4 and β>0. Write r for
the leading eigenvalue and ψ for the strictly positive normalized eigenvector.
As in [LP25](lift25-phase.md), R is the reversible Markov operator with
kernel T(x,y)/(r ψ(x)ψ(y)) relative to π=ψ² dx. Its spectrum lies in [0,1]
and it is unitarily equivalent to T/r. Let λ be its largest nonvacuum
eigenvalue. Take integers s≥2, u=2s, and set

    S=R^s,    z=λ^s,    M=Tr S²,    L(x,y)=the kernel of S relative to π.
    J(dx dy)=L(x,y)² π(dx)π(dy)/M,    ν(dx)=J(dx × Ω),    U=ν⊗ν.

These are the true opposite-endpoint pair and independent marginal product
at period u. Take two independent complete periods, giving P=J⊗J with
endpoints (x₁,y₁,x₂,y₂). Use the fully marginalized [L25](lift25.md) read

    W=L(x₁,y₂)L(x₂,y₁)/(L(x₁,y₁)L(x₂,y₂)),
    p=E_P[2W/(1+W²)],    q(t)=P(W<t),    t>0.

Exactly the same W is obtained with the kernel of T^s relative to spatial
Haar. All ψ, r and common endpoint factors cancel. If Q swaps y₁ and y₂
in P then dQ/dP=W², W goes to 1/W under this swap, and
p=E_P W=Tr S^4/M²≤1/M. The first equality follows by averaging the
swap-invariant bounded read under P and Q. The trace follows by composing
the four kernels. The following is a finite-cutoff bound.

    1−z ≥ [2p²−q(t)]₊ / (8p²+p^(3/2)/t).                      (L29.1)

In particular a common positive lower bound on p and upper bound on q(t)
strictly below twice the square of that lower bound at one common t>0
suffice. For numerical purposes one can use
[2−q_upper/p_lower²]₊/(8+1/(t√p_lower)). This uses two bounded observables
under exactly the same law. It can pass with p≤1/2. An independent upper
bound on M is unnecessary.

Even **uniform tightness of the lower tail at zero**,
lim_{t↓0} sup P(W<t)=0 over the family in question, suffices. First choose
t₀ with sup q(t₀)≤1/2, yielding p=E W≥t₀/2. Then choose a smaller common t
with sup q(t)<t₀²/2. Conversely simple positivity at each cutoff gives no
uniform estimate. If the right side of (L29.1) is at least c>0 uniformly
and ua≤T₀ with lattice spacing a, the cutoff physical edge in this sector
is at least −2 log(1−c)/T₀. Constants for one fixed physical box need not
persist as that box grows.

## 2. Proof by disjoint sign parts and the opposite marginal

If λ=0 the assertion is automatic. Otherwise take a real normalized
mean-zero eigenfunction f and write f=αg₊−β₀g₋, with α,β₀>0,
α²+β₀²=1 and g₊,g₋ unit nonnegative functions supported on its two
respective signs. Here β₀ is unrelated to the Wilson coupling. Then

    C=⟨g₊,S g₋⟩ ≤ αβ₀(1−z),
    S gⱼ ≥ z gⱼ   on the support of gⱼ,     j=+,−.             (L29.2)

The second assertion is just the eigenfunction equation and positivity.
For the first, the diagonals of I−S in this pair are
1−z−(β₀/α)C and 1−z−(α/β₀)C. Its determinant is nonnegative, hence
(1−z)²≥(1−z)C/(αβ₀). The vacuum is simple, so z<1.

Write m=dν/dπ. The row norm formula and Cauchy–Schwarz give
m(x)=∫L(x,y)²dπ(y)/M≥z²gⱼ(x)²/M on each sign. Put ηⱼ=gⱼ²π and
let V be the probability measure (η₊⊗η₋+η₋⊗η₊)/2. Thus

    U ≥ b V,    b=2z^4/M²,    ∫ √(dV dJ)=√(2/M) C.             (L29.3)

The affinity is exact since the two rectangles are disjoint and L is
positive. For Y=√(dJ/dU), domination gives
E_V Y≤(∫√(dV dJ))/√b=√M C/z². Consequently
U(Y<t)≥b(1−√M C/(t z²)). The same estimate holds for the **observable**
q(t). Indeed the marginal of (x₁,y₁) is U under Q and J under P.
Lift bV to a submeasure of Q by weighting Q by b(dV/dU)(x₁,y₁).
Conditionally on (x₁,y₁) under Q,

    E_Q[1/W | x₁,y₁] ≤ √(E_Q[1/W² | x₁,y₁])=Y(x₁,y₁).

This is conditional Cauchy–Schwarz and the marginal likelihood identity.
Markov's inequality under the lifted probability V and
Q(1/W<t)=P(W<t) prove the assertion. Substituting (L29.2) gives

    q(t) ≥ 2z^4/M² [1−√M αβ₀(1−z)/(t z²)]₊
         ≥ 2p² z^4 [1−(1−z)/(2t z²√p)]₊.                     (L29.4)

Now use z^4≥1−4(1−z) and z²≤1 after expanding the last bracket without
the positive part. This proves (L29.1). No lower bound on π of either
sign, or number of other near-top levels, appears.

The conditional expectation step also explains a direction of data
processing. The complete marginalized swap can have a worse lower tail
than its one-pair projection. A bound on the microscopic seam of an
unintegrated graph is not required for (L29.1).

For finite exact iid groups the two bounded means can be replaced by
the empirical mean minus ε for p and empirical frequency plus ε for q.
The chance either one-sided comparison fails is at most
2 exp(−2k ε²) for k independent groups, by the bounded Hoeffding bound.
For completeness the log moment generating function of a [0,1] reading
centered by its mean has value and derivative zero at zero and second
derivative at most 1/4, the variance bound under exponential tilt.
Optimizing the exponential Markov bound proves the stated error.
If |log W_est−log W|≤δ simultaneously, use
exp(−δ) times the estimated bounded mean before subtracting ε and count
W_est<exp(δ)t before adding ε. The first follows from the log derivative
of sech bounded by one in absolute value. Include the failure probability
of that simultaneous approximation separately, and pay for any threshold
selection. The exact arc computation or its certified approximation is
still expensive, as in [AL26](alpoge26.md) and [AL27](alpoge27.md).
The argument does not manufacture independent groups by rereading slices.

## 3. Reverse information alone and amplified multiplicity

There is a correction to the necessity of a separate heat premise suggested
by [LP25](lift25-phase.md), especially its final oscillator discussion.
On the same true endpoints the exact affinity is

    ∫√(dU dJ)=⟨√m,S√m⟩/√M ≤ 1/√M.

The vector √m has norm one. Jensen applied to the square root likelihood
in either direction shows

    min{D(U||J),D(J||U)} ≥ log M.                             (L29.5)

Thus **bounded reverse information already supplies bounded heat**.
The forward inequality alone cannot exclude a nearly disconnected finite
set of phases. The massless oscillator with diverging M necessarily also
has diverging reverse information at the stated period.

Write H=D(U||J), and h(b)=−b log b−(1−b)log(1−b), with 0 log 0=0.
Splitting U=bV+(1−b)V₀ gives
H≥bD(V||J)−h(b). Indeed the weighted divergences from J differ from H
by the weighted divergences from U, bounded by h(b) using the two mixture
weights. From (L29.2–3) and Jensen,

    H ≥ b log[M/(2α²β₀²(1−z)²)] − h(b).                       (L29.6)

If H≤H₀ uniformly, then M≤exp(H₀). Either z<1/√2 or
b≥exp(−2H₀)/2. Since αβ₀≤1/2 this implies

    1−z ≥ min{1−1/√2, √2 exp[−exp(2H₀)(H₀+log 2)]}.            (L29.7)

A bounded uniform upper estimate on H is still missing for the actual
matched Wilson kernel. Equation (L29.1) even allows a rare, unbounded
negative-log tail so long as its probability is controlled as specified.

Here is the version for **many** disjoint nonnegative orthonormal vectors
gⱼ with Sgⱼ≥zⱼgⱼ on their supports, 0<zⱼ≤1. Examples include normalized
positive eigenvectors of the killed one-step transfers on disjoint
positive-measure cells, with zⱼ=θⱼ^s for killed eigenvalue θⱼ, by
positivity of the full path kernel. Set

    b=∑_{j≠k} zⱼ² zₖ²/M²,     E=∑ⱼ (1−zⱼ).

Assume at least two vectors. The same submeasure bV under U now uses all
ordered cross pairs ηⱼ⊗ηₖ with weights zⱼ²zₖ²/M². It has mass b≤1 and

    ∫√(dV dJ) = ∑_{j≠k} zⱼzₖ⟨gⱼ,Sgₖ⟩/(M^(3/2)√b)
              ≤ E/(M^(3/2)√b).

Indeed the unweighted sum of all off-diagonal entries is at most E,
by applying S≤I to the sum of the vectors and subtracting the diagonal
lower bounds. Hence, exactly as above,

    q(t) ≥ b−E/(t M^(3/2)),    H ≥ b log(M³b/E²)−h(b).         (L29.8)

For K such vectors, b≥[K(K−1)−4(K−1)E]/M² by expanding the losses.
If E=o(K) and M/K→1, the bad-swap probability at any fixed t>0 is
at least 1−1/K−o(1). No independence of the K terms or K² artificial
measurements is used. If M≫K this particular submeasure can be small.

## 4. Retained cells with no isolation penalty in the killed energy

This section uses the real top d-band of [AL28](alpoge28.md) §§2–5.
For the band and stationary exits alone any integer lag u≥2 is allowed.
For the thermal endpoint reads return to u=2s, s≥2.
Let 1=λ₁≥...≥λ_d, with λ_d^u>γ bounding all subsequent u-step
eigenvalues from above by γ<1. Here λ₁ is the vacuum, unlike λ in §1.
Use the entire real orthonormal frame F, A=||F||≥1, w=F/A,
dμ=A²dπ (mass d, distinct from thermal ν), and

    D=∑_{i≤d}(1−λᵢ^u),   D₁=∑_{i≤d}(1−λᵢ),   B=D/(1−γ),
    ρ²=||w(x)−w(y)||²+log²(A(x)/A(y)),    c=w(x)·w(y),
    b(x)=∫c²[1−c exp(−log²(A(x)/A(y))/2)]dμ(y).

Use h₀=1/16, τ₀=h₀²/512, η=2B/τ₀. The b in this section is a function,
unrelated to the pair mass in §3. The AL28 input is ∫b dμ≤2B, with
bracket at least min(ρ²,1)/4. The good set W₀={b≤τ₀} has bad complement
of μ-mass at most η. Its classes Wⱼ have diameter at most h₀ and
pairwise distance at least 6h₀. Retain those of μ-mass at least 1/2
as in AL28 §5. There are K of these, K=d for η<1/32. If there are none,
cell conclusions are vacuous. They transform equivariantly under the
spatial symmetries. For common radius r₀∈[h₀/2,h₀] let
Cⱼ(r₀)={x : dist_ρ(x,Wⱼ)<r₀}. The upper endpoint recovers the original
AL28 cells. All these open neighborhoods in feature space are disjoint.

Let θⱼ be the top eigenvalue of 1_Cⱼ R 1_Cⱼ. The cells are invariant
under gauge and, in the neutral case, the flat projection. Put

    qⱼ(x)=[1−dist_ρ(x,Wⱼ)/r₀]₊,     Hⱼ=A qⱼ.

At each x at most one coordinate is nonzero, ||q||≤1, and the vector
q is √2/r₀-Lipschitz in ρ. Its components satisfy ||Hⱼ||²_{L²(π)}≥1/2.
If a=A(x)≥a'=A(y), then

    ||F(x)−F(y)||²=(a−a')²+aa'||w(x)−w(y)||² ≥ (a'ρ(x,y))²

by a' log(a/a')≤a−a'. Thus the vector H is
(1+√2/r₀)-Lipschitz as a function of F. Summing one-step Dirichlet
energies and testing the killed transfers on the respective components,

    ∑ⱼ(1−θⱼ) ≤ 2(1+√2/r₀)² D₁.                               (L29.9)

In particular for λ_d^u≥1/2 one has uD₁≤2D, by summing the geometric
series for each eigenvalue, and ∑(1−θⱼ^u)≤4(1+√2/r₀)²D.
This is independent of the factor 1/(1−γ) in B. Isolation is still used
in identifying many retained cells in the first place.

For any positive integer l the **actual period** lu has probability
Tr(1_Cⱼ R 1_Cⱼ)^(lu)/Tr R^(lu) of staying inside Cⱼ at every slice,
where the numerator means the trace of the powered killed operator.
Positivity of its spectrum and θⱼ^(lu)≥1−lu(1−θⱼ) give

    Pr(no one retained cell contains the entire period)
       ≤ [Tr R^(lu)−K+lu∑ⱼ(1−θⱼ)] / Tr R^(lu).                (L29.10)

The same estimate holds for any disjoint invariant cells, in particular
those below. If ∑(1−θⱼ)≤1/2 then ∑(−log θⱼ)≤2∑(1−θⱼ).
These are the actual stationary killed entropy rates of
[TE26](tensor26.md). For the resampling of a full b₀-slice block in
each phase, [TE27](tensor27.md) gives summed violation probability
at most (b₀+1)∑(−log θⱼ). It concerns same-phase exterior data.

## 5. Angular enlargement and the asymptotically optimal constant two

Write mⱼ=μ(Wⱼ), m₀=min(1,minⱼ mⱼ), β*=maxⱼ ∫_{Wⱼ}b dμ/mⱼ,
δ=√(β*/(9h₀²m₀)). Thus m₀≥1/2, β*≤min(τ₀,2B/m₀) and δ≤1/48.
Take the equivariant mean directions vⱼ=∫_{Wⱼ}w dμ/mⱼ, without
renormalizing. For distinct classes the bracket in b is at least
9h₀², hence for x∈Wⱼ and k≠j,

    |w(x)·vₖ| ≤ √(b(x)/(9h₀²m₀)),     |vⱼ·vₖ|≤δ.

The first follows by averaging c² on Wₖ, the second by another average.
On one class c²≥1/2, c≥0 and the bracket is at least 1−c. Hence
1−||vⱼ||²≤2β*/m₀. Now define a map on real frame vectors by

    Gⱼ(v)=[v·vⱼ−max({0}∪{v·vₖ : k≠j})]₊.

The positive sets C'ⱼ={Gⱼ(F)>0} are disjoint and equivariant. They
contain Cⱼ(h₀), since there w(x) is within h₀ of some good direction
of class j and within 2h₀ of all its directions. Thus its own score
is at least 1−2h₀², while every competing score is at most h₀+1/48.

The **vector** G has Euclidean Lipschitz constant √(2+2δ).
Indeed for a single output the linear pieces have slopes vⱼ or
vⱼ−vₖ, of norm at most this constant. If v and v' have different
positive outputs j and k, then

    Gⱼ(v)+Gₖ(v') ≤ (v−v')·(vⱼ−vₖ).

This controls the vector difference as well. On Wⱼ the average of
Gⱼ(w) is at least 1−2β*/m₀−δ, by the pointwise competitor bound and
Cauchy–Schwarz. Homogeneity and Jensen therefore give
||Gⱼ(F)||²_{L²(π)}≥m₀(1−2β*/m₀−δ)². With θ'ⱼ the new killed tops,
the one-step energy test yields

    ∑ⱼ(1−θ'ⱼ) ≤ C_* D₁,   C_*=(2+2δ)/[m₀(1−2β*/m₀−δ)²] < 4.3.  (L29.11)

As B→0, m₀→1 uniformly even if d grows. Indeed each retained class
has a point x with b(x)≤4B/m₀ for B>0. The probability measure
c(x,y)²dμ(y) has mass outside ρ<h₀ at most 4b(x)/h₀². The good
points inside belong to Wⱼ, and the bad mass is at most η.
This gives m₀≥1−16B/(m₀h₀²)−η. For B=0 use a zero-cost point.
Consequently C_*→2 as B→0. The enlarged cells leave less uncovered
mass, but they need not have uniform amplitude ratios throughout.
Use §6 for relative exits under the original stationary starting law.

There is also a lower bound by the same spectral sum when K=d.
The normalized killed eigenfunctions are disjoint and orthonormal.
The sum of their R Rayleigh quotients is at most the sum of the first d
eigenvalues, by expanding in an eigenbasis and using diagonal weights
in [0,1] summing to d. Therefore D₁≤∑ⱼ(1−θ'ⱼ).
In (L29.8) one can take zⱼ=(θ'ⱼ)^s, E≤s C_* D₁. The interval from
D₁ to (2+o(1))D₁ cannot generally be narrowed at either end, as the
following examples show.

## 6. A common threshold for all relative whole-interval exits

Unlike the killed energy, the relative probability of an exit under
stationary starts can depend on B. A common choice of r₀ in §4 reduces
the cost from order B to order √(BD). Suppose λ_d^u≥1/2.
For a stationary R path put

    Z=max_{0≤i≤u} ||F(Xᵢ)−F(X₀)||,     A₀=A(X₀).

Then E Z²≤66D. For each coordinate apply the L² martingale maximal
inequality to λⱼ^(−i)fⱼ(Xᵢ)−fⱼ(X₀). Its terminal second moment
λⱼ^(−2u)−1≤8(1−λⱼ^u). Rescaling back, the squared maximum costs
at most twice the martingale maximum second moment plus
2(1−λⱼ^u)², hence at most 66(1−λⱼ^u). Sum over coordinates.
For the maximal inequality, if Z' is the maximum modulus of a
martingale with terminal value V', stopping at level t gives
t Pr(Z'≥t)≤E[|V'|1_{Z'≥t}]. Integration and Cauchy–Schwarz give
E(Z')²≤4E|V'|².

For every x in Cⱼ(r₀), 1/π(Cⱼ(r₀))≤4 A(x)², since the class has
μ-mass at least 1/2 and the amplitudes in the cell differ by factors
at most exp(3h₀). Put eⱼ(r₀)=Pr(ever exiting by u | X₀∈Cⱼ(r₀)).
Average over a common uniform r₀∈[h₀/2,h₀]. A path starting in a good
retained class cannot exit if Z≤h₀ A₀/8, since then every intermediate
ρ-distance from the start is at most 2Z/A₀ by the radial identity in
§4. A good point in a discarded class cannot belong to a retained cell.

For a bad start, at most one cell is possible as r₀ varies. For an exit
the threshold must lie above its initial distance to the class and at
most its maximal subsequent distance. The fraction of radii that work
is at most 4Z/(h₀ A₀), using the same bound on ρ when Z≤A₀/2 and
the trivial probability bound otherwise. Consequently some single radius
satisfies, simultaneously for the disjoint cells,

    ∑ⱼ eⱼ(r₀) ≤ (256/h₀²)·66D + (16/h₀)√(66ηD).              (L29.12)

Indeed multiply the two probabilities by 4A₀², integrate over stationary
starts, and use E[A₀²1_bad]≤η. This bound is O(√(BD)) since D≤B.
It preserves exact spatial equivariance, and (L29.9) holds for this same
radius. The existence proof does not provide a cheap threshold oracle.

## 7. Controls and limitations

* For a refresh chain R=λI+(1−λ)Π on two labels of masses ρ,1−ρ, Π is
  stationary averaging. Here α²β₀²=ρ(1−ρ), C=αβ₀(1−z), M=1+z².
  The thermal cross probabilities are ρ(1−ρ)(1−z)²/M each. At z→1
  the reverse information has leading divergent term
  (1/2+o(1)) log[1/(ρ(1−ρ)(1−z)²)], even if ρ→0. Equation (L29.6)
  captures its coefficient. With ρ fixed and 0<t<1, q(t)→1/2 and
  p→1/2. Dropping q(t) from the test gives a false positive edge.
  On d refresh labels the singleton killed deficits sum to
  (d−1)(1−λ)=D₁, attaining the lower bound when the whole label
  space is used. The eight-label uniform refresh example in the runner
  has λ=3/4, s=2 and p<1/2, yet passes (L29.1) at t=0.003.
  An independently refreshed continuous coordinate
  supplies a nonatomic extension.
* The bounded-tail criterion is strictly weaker than bounded reverse
  information in this abstract class. On the same two labels, take
  z→0 and ρ=exp(−1/z^4), with fixed s and λ=z^(1/s). Then J puts
  probability tending to one on the common-common pair, so W=1
  with probability tending to one. Finitely many initial strictly
  positive models cause no problem for uniform tightness. Yet
  ν(rare)=[ρ+z²(1−ρ)]/M is asymptotic to z² while the J cross
  probabilities are at most ρ. Binary data processing on the cross
  event gives H→∞. This is no Wilson example.
* A weak bridge gives the upper constant two and the square-root loss
  for hard cuts. Use labels 0,…,L, L≥2, endpoint masses (1−p₀)/2
  and interior masses p₀/(L−1), with 0<p₀≤1/4. Let P₀ have common
  nearest-neighbor conductance c₀=p₀/[8(L−1)] and hold otherwise.
  It is reversible and PSD since all holding probabilities are at least
  1/2. Make the kernel strictly positive by
  R=(1−ε)P₀+εΠ, ε=c₀/L². Write δᵢ=1−λᵢ, with vacuum index 1.
  Testing 1−2i/L gives δ₂≤4c₀/[L(1−p₀)]+ε. For functions vanishing
  at both endpoints, |f(i)|²≤L∑|Δf|² by telescoping, whence
  δ₃≥(1−ε)c₀/(p₀L) by codimension two. At d=u=2 with γ=λ₃²,
  D=O(c₀/L), B=O(p₀). Thus B→0 as p₀→0.
* For any two disjoint nonempty cells, one missing both endpoints costs
  at least (1−ε)c₀/(p₀ L) in killed deficit by the same estimate.
  Otherwise each contains a distinct endpoint. Let l₁,l₂ be distances
  from the respective endpoints to the first excluded site, so
  l₁+l₂≤L+1. For a function supported in one cell its squared norm is
  at most [(1−p₀)lⱼ/2+p₀ L]∑|Δf|². Use the first excluded site for
  the endpoint bound and the other endpoint for interior sites.
  The sum of the two killed deficits is therefore at least
  4(1−ε)c₀/[(1−p₀)(L+1)/2+2p₀L] in this case. Compared with the
  upper bound on δ₂, the ratio is at least 2−o(1) as L→∞ and p₀→0.
  Every nonempty proper cell also loses at least (1−ε)c₀ in
  unconditioned stationary one-step cross flow. The two relative
  whole-interval exits sum to at least 4(1−ε)c₀, whereas
  √(BD)=O(c₀) and D=o(c₀). Thus a universal O(D) claim for hard
  stationary exits fails. These are positive reversible controls,
  with no assertion that a Wilson phase realizes such a bridge.

Local source comparison used [L25](lift25.md), [LP25](lift25-phase.md),
[TP25](tensor25.md), [TE26](tensor26.md), [TE27](tensor27.md), [AL28](alpoge28.md)
and the R27 handoff. Searched the followup records for lower-tail,
contiguity, reverse information versus heat, common thresholds and killed
tops. The calculations here are internal to those transfer assumptions.
No priority claim or fresh external source verification. The finite
[diagnostic](lift29.py) exercises the swap and sign identities, the
multi-cell estimates, a perturbed rare-class model, and the countercontrols.
No numerical check supplies the missing uniform Wilson lower-tail estimate.
Next seek just a single *positive* margin 2p²−q(t) after integrating
both full half-arcs, or a uniform lower-tail tightness proof for W.
Neither bounded heat on its own nor low cost for bridges whose exterior is
already in a common killed phase establishes that margin. The isotropic
continuum construction, physical vacuum, matched positive edge and general
compact simple groups are separate open questions.
