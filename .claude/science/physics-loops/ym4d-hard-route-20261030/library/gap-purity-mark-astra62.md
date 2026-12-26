# Repo search

Row 1975. Codex research note on the checkout at `d1e3bc7da`. This
hand proof grants no status.
The November 8 search covers main and PRs 10114, 10133, 10134 and
10141. It identifies a soft-kernel route and a snapshot of this route.
There is no target-specific prior file at this revision. Row 1968 gives
the marked positive outcomes. Check 1971 gives corrections C1–C4 and
the five-dimensional test. The crux card gives the neutral purity target.
[Row 1968](gap-direction-astra62.md) · [Check 1971](gap-direction-astra62-check-opus.md)

**CITED.** I checked main at `8b11ae2bb9` and the PR sources named by
rows 1968 and 1974. On main, row 697, `gap-crux-restate.md` 90–106,
uses the cubic pressure defect to count states. `gap-phys-seed.md`
115–128 gives a necessary size for its seed. In the soft route, PR 10114,
`MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–169, gives a positive one-step
correlation of one loop. Grok's PR 10133, `MASS_GAP_CROSSOVER_REDUCTION.md`
77–86, leaves the crossover estimate open. PR 10134, `mass-gap-interface.md`
I1–I4, separates an excitation witness from a lower bound on excitation
energy. PR 10141, `research/ym4d/library/fp1.md` 303–311, controls a
gauge-fixed classical field by its curl. These are different readouts.
[Lead search](prior/repo-search-2026-11-08.md)

**CITED.** Row 1151 (26) identifies its two-period normalization using
the no-copy diagram and its known value $G(1,1)=1$. The four-link
success has a rank-one factor only at fixed exterior. Rows 1683 and 1703 use neutral
spectators. Row 1968 tests a two-state identity spectator on its flags.
Row 1974 computes the gap on the 64 pairing choices at a success. The
registry's TWO-PER uses an action derivative. WMIX-SLICE uses the full
two-slice field. I also searched the two research library directories
and the soft-route directory on main and PRs 10114, 10133, 10134,
10141 and 10144 for the named mark, erasure and purity entry. I found
no entry for the outcome-law obstruction below
or for the equal marked data in the seam test. Row 1151, §10, already
uses centrally frustrated plaquettes to separate equal longitudinal
rectangle data. Section 3 below uses that argument and gives the marks
nonzero weight. The November 30 band
notes and the SU(2) ladder supply no signed thermal estimate for these
marks. [Row 1151, §10](gap-solve5-astra62.md) ·
[Row 1683](gap-purity-afield-astra62.md) · [Row 1703](gap-purity-orient-solve-astra62.md) ·
[Row 1974](gap-markedcut-astra62.md) · [Registry](open-registry.md) ·
[Band ledger](gap-band-ledger-opus.md) · [SU(2) ladder](ladders/SU2.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as
authors of their text, give the one-bond convolution and the transfer
trace (outline 2197–2231 and 2315–2335). Outline 588–599 explains why
polynomial clustering leaves the positive gap open. CA-I 3204–3222
gives the scope of reconstruction. CA-I 49495–49511 concerns admission
of classical backgrounds. Credit Tadeusz Bałaban for the ultraviolet
method. No infrared estimate from his papers enters this argument.
[Outline index](sa-index/chunk-02.md) · [Obligations](sa-index/obligations.md) ·
[Account index](sa-index/ca-4.12-4.19/README.md) ·
[Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2315-L2335) ·
[Complete account I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L3204-L3222)

## Pre-filter, before the proof

**Q1 · ARGUED.** Fix the release factor $L$, its calibration $M,g_0$
and a positive physical side
$\ell$ divisible by 1024. Compare the marked law on one periodic cylinder
of length $2u$ with the product of the marked laws on two cylinders of
length $u$, where $n=\ell L^K$, $u=n/512$ and
$\beta_K=\operatorname{betaAt}(L,M,K,g_0)$. Both have zero magnetic twist
and the neutral electric projection. The same comparison can retain the
outcomes on all cuts. Its normalizing factor is exactly the requested
purity. Passing requires purity at least $457/625$ on every cube of
that side at infinitely many common cutoffs. [Crux card](gap-purity-crux-card.md) ·
[Lean definition](../lean/gapchain/GapChain/Purity.lean)

**Q2 · ARGUED.** The cut where the two periods are joined is at physical
time $\ell/512$. There is no proved value of an effective coupling there
in this argument. The proposed negative test uses exact disintegration of
the two finite-volume laws. It needs no perturbation parameter and applies
at that scale even if the effective coupling is of order one.

**Q3 · ARGUED.** Use the same charge $+1,-1$ trace in the compact
abelian tests. Both orders of the three petals then agree on each field.
Every normalized abelian record then consists entirely of failures.
Its response to joining periods is zero in both three and four
spacetime dimensions. In five-dimensional SU(2), keep all four spatial
centre cuts and put the three petals in a spatial three-plane. The
same nonzero determinant is possible as in four-dimensional SU(2).
The positive-outcome proposal therefore fails Q3. The obstruction
below asks how much of the purity can still be bounded by these data.

**Q4 · ARGUED.** The target is the whole neutral sum. There is one change
of time closure and no iteration in scale. A two-state neutral factor
can cost $\log 2+o(1)$ at that join while the observed gain is zero.
This exceeds $h=\log(625/457)$. The projection test (13b) is included
in the comparison. The abelian response test also applies to a
proposed partial payment. The entry under study is (PUR-io).

## 1. What the law of every flag word measures

**CITED (row 1968).** For three petal holonomies with imaginary quaternion
parts $a,b,c$, put $d_j=a\cdot(b\times c)$. At a success the two end
fields $U,V$ supply $d_j(U)^2d_j(V)^2$. Write $t=1+\beta$,
$\rho=\beta/t$, $\kappa=e^{-61}\beta^{24}/(64t)^{48}$.
The success in (9) of that row has factor $\kappa$ and reduces the
electric coupling on the patch to $\rho\beta$. In (11), erasing
$h$ designated links sets their couplings to zero and gives the extra
factor $e^{-h\beta}$. $X_e$ is the temporal half-trace including
the cut sign. [Row 1968, (7)–(11)](gap-direction-astra62.md)

An outcome is the success or failure of the four-link mark, or of one
of its allowed thinnings. At a cut one may record the whole pattern on
any allowed disjoint patch set. Include the empty experiment. Take the
same schedule on both periods to be compared. These are the regrouped
outcomes with nonnegative position kernels. Single diagram columns
before regrouping can give a signed position kernel, as in row 1968
(5). An **outcome statistic**
can use the complete joint laws of these records, their conditionals
on positive-mass events, and known geometry and couplings. In
particular, it need not be a sum of local functions. A response of the
law compares the same readout on two laws. An offset specified from the
dimension alone can be subtracted on both sides.

**PROVED (the missing scalar).** Let $K_{i,f}$ be the positive operator
for pattern $f$ at cut $i$ and let $T$ denote the neutral transfer.
Then $\sum_fK_{i,f}=T$. For one period write
$B_a=K_{1,a_1}\cdots K_{u,a_u}$ and $Z_t=\mathrm{Tr}\,T^t$.
Use the concatenated schedule on the joined period. Define

$$
 p(a)=\frac{\mathrm{Tr}\,B_a}{Z_u},\qquad
 c(a,b)=\frac{\mathrm{Tr}(B_aB_b)}{Z_{2u}},\qquad
 P=\frac{Z_{2u}}{Z_u^2}.
$$

Each trace is a cylinder integral of nonnegative position kernels.
Indeed, split the word into two nonempty products. At finite volume
both have square-integrable kernels. The Hilbert–Schmidt trace pairing
integrates their kernels with the two boundary coordinates exchanged.
The ordered products need no operator-positivity assertion. Multiplication
and summation of the kernels give the displayed normalizations. On
positive split cells put

$$
 r(a,b)=\frac{\mathrm{Tr}(B_a B_b)}
               {\mathrm{Tr}\,B_a\,\mathrm{Tr}\,B_b}
       = P\,\frac{c(a,b)}{p(a)p(b)}.                         \tag{1}
$$

Thus the two record laws give **every relative gluing weight** on
their common support. The absolute ratio $r(a,b)$ at any cell of positive
joined mass would fix them all. The card's item 3 applies to the
remaining scalar because a lower bound $P\ge457/625$ is exactly the seed.
Summing the unnormalized cell masses over any event $A$ gives the
same identity for its two probabilities. On the Wilson cylinders
each finite legal flag word has positive mass for $\beta>0$ in the
range of the marking. Indeed the untwisted integral has positive
weight, each failure factor is positive, and the finitely many required
triple determinants are nonzero on a common open set (the construction
in §3 gives such fields). This also shows why conditioning on a rare
word cannot create an absolute normalization.

**PROVED (the abelian response).** On the circle use the Wilson cosine
action, the charge pair $+1,-1$, periodic space and the half-turn cuts
on every spatial axis. Use the physical aspect of the SU(2) test.
For any field, any based loops and either order, the trace is
$2\cos(\theta_A+\epsilon\theta_B+\eta\theta_C)$. Thus the success
column is zero. Taking its tensor square, changing an electric
coupling or inserting the centre projector still gives zero. Every
allowed binary outcome has the following kernel, including on a joined
period. A pattern with a success has kernel zero. The all-failure
pattern has the unmarked kernel. It follows by taking the trace that
the normalized record is the deterministic all-failure record.

In three spacetime dimensions the spatial cut has two axes and four
half-turn choices. In four dimensions it has three axes and eight.
A two-dimensional spatial vertex also lacks the six distinct edge
germs of row 1968's patch. Omitting that patch leaves the empty
experiment. Even if one supplies three overlapping based loops for the
test, the same order difference vanishes. On each graph, label the two
halves in the same order. Both the joined and split record put mass one
on the identical record for that graph. The expectation difference of
**any** integrable signed readout is zero. The assertion holds at strong
and weak coupling, at every size, at every period, and after any common
random processing. A conditional success readout is void in both
dimensions. This proof uses no assertion about a Coulomb phase.

Consequently a net response supplied solely by these outcomes cannot
have the sign required in the gapped three-dimensional abelian test
and a different sign in the weak four-dimensional abelian test (Q3).
This rules out an outcome-only *partial* gain on the same criterion.
If an unmarked observable or reference supplies those different signs,
the dimension-sensitive input is precisely that extra observable or
reference. In five-dimensional SU(2) the spatial graph has four axes
and sixteen half-turn choices. Take the three petals in its first
three axes. Their private links can set the holonomies to $i,j,k$,
giving determinant one. All centre twists preserve its square. The
ten vertices now have at most 80 incident edges. Replacing $e^{-61}$
in the mark prefactor by $e^{-81}$ allows the larger incident set in
the upper bound for a success probability.
Positivity of the untwisted finite-volume Wilson density gives an open
set of positive mass with nonzero mark. The fourth spatial axis does
not remove this signal. This tests its sign, without assuming a
five-dimensional spectral phase. [Check 1971, (b) and C1–C4](gap-direction-astra62-check-opus.md)

## 2. An invisible cost at the calibrated cutoffs

**PROVED.** Fix an integer $q\ge2$ before all cutoffs. On $q$ neutral
states let $J$ be the projection onto the uniform vector. With counting
measure its entries are $1/q$. Use the auxiliary one-step transfer

$$
 S_\beta=J+a_\beta(I-J),\qquad a_\beta=1-e^{-\beta^2}.
                                                               \tag{2}
$$

Its entries are $a_\beta\mathbf1_{i=j}+(1-a_\beta)/q>0$ for finite
$\beta\ge0$. Its eigenvalues are 1 once and $a_\beta$ with multiplicity
$q-1$. At $\beta=0$ it has rank one. At each fixed $\beta>0$ its top
eigenvalue is simple, and $a_\beta^u$ tends to zero as $u$ increases.
Tensor each cut, including an unmarked cut, by this *same* $S_\beta$.
Let all gauge and centre operations act trivially on the new factor.

For a closed word of length $t$, the unnormalized mass is multiplied by
$s_t=1+(q-1)a_\beta^t$. This follows either by tensor multiplication
under the trace or by summing the $q$-state paths around the time
circle. The latter proof works with any specified fields, vertex gauges
and flags on the Wilson factor. A product of circles gets the product
of the corresponding $s_t$. Thus every normalized outcome law at every
period and coupling agrees exactly with its Wilson value. Conditional
resampling, random schedules within each period, cutoffs chosen from
these laws, and differences of such expectations all agree. In (1)
**each** absolute $r(a,b)$ is multiplied by the same number

$$
 P_S=\frac{1+(q-1)a_\beta^{2u}}{[1+(q-1)a_\beta^u]^2}.
                                                               \tag{3}
$$

The positive order and the fixed-exterior four-link rank bound survive
tensoring. At fixed spectator endpoints its kernel is a scalar times
the old fibre kernel. For the projection test (13b) the new allowed
projection is $H_{\rm all}\otimes I$. To check its low-band side, let
$\lambda_i$ and $b_j$ be the two factor spectra. The new top eigenvalue
is $\lambda_*$. If $\lambda_i b_j\ge e^{-E\ell/n}\lambda_*$ then
$\lambda_i\ge e^{-E\ell/n}\lambda_*$, since $b_j\le1$. Weight the pairs by
$\lambda_i^v b_j^v/(Z_v s_v)$ with $v=u-1$. Summing the leakage first in
$j$ bounds it above by the Wilson leakage, since the full sum of the
spectator weights is one. The first line of (13b) is a flag probability
and agrees exactly. Bounds (7), (11) and (12) agree for the same reason.
This verifies the projection and the scheduling constraints together.
The positive margin in the imported small-cube estimate is
$3\sigma-8\alpha=3/2-4\alpha$ (row 1971 C4). The fieldwise abelian
test above uses none of the additional model identifications flagged
in C3.
For the identity spectator of row 1968 the low-band leakage itself
agrees, because every $b_j=1$.

On each calibrated sequence with $\beta/\log n\to\alpha=11/(3\pi^2)>0$,
$0\le1-a_\beta^u\le u e^{-\beta^2}\to0$. The inequality is the finite
geometric sum. For the limit, eventually $\beta\ge(\alpha/2)\log n$
and $u\le n$, so the logarithm of the upper bound tends to minus infinity.
Equation (3) tends to $1/q$. With $D=-\log P$, the new defect is
$D-\log P_S$. It incurs an extra $\log q+o(1)$ at one join, with zero
change in all observed gains. Already $q=2$ exceeds the whole budget
since $2\cdot457>625$. The Wilson purity is at most one, as the
squares of nonnegative normalized eigenvalue weights sum to at most
their sum. Thus the comparison transfer fails the threshold eventually
on **every** such sequence. If its passing set for a release calibration
were infinite, the release extraction on that set would select just
such a sequence. This gives a contradiction. The extraction here is
for the original Wilson $\beta_K$. The comparison uses those same
couplings. Even if the absolute mass of **every split word** is given,
one can test the same obstruction at that box by replacing $S_\beta$
by $s_u^{-1/u}S_\beta$. Its trace at time $u$ is then one, and (3)
has the same value. [Release quantifiers, lines 392–405](../lean/gapchain/GapChain/PurIo.lean)

This is the card's spectator test, on its tensor comparison class. It
does not describe a second pure Wilson model. It extends the identity
spectator of row 1968 and the slow mode of row 1683 to every marked
word and (13b), while preserving rank one at zero coupling and unit
limiting spectator purity at each fixed bare coupling. Any consumer
that spends a gain from the records must still pay this unrestricted
loss through a premise about the unobserved states. For the exact
Wilson transfer the physical slice is specified. Section 3 uses that
slice.

## 3. Equal marked data and an exponentially different Wilson seam

**PROVED (finite-volume Wilson test).** Let $\beta\ge1$ and $n$ be a sufficiently large
multiple of 1024 and put $N=n^3$. There are spatial fields $A,B$ on the
same periodic cube such that

1. $K_f(A,A)=K_f(B,B)$ for **every** allowed pattern and placement at
   one cut, including the unmarked kernel $K$. Every legal success can
   have strictly positive weight at these fields.
2. There is a constant $\beta_0$ independent of $n$ such that for
   $\beta\ge\beta_0$ the relative weight of joining the two constant
   histories satisfies

$$
 \frac{K(A,B)K(B,A)}{K(A,A)K(B,B)}
       \le e^{-\beta N/32}.                                      \tag{4}
$$

Joining two copies of the $A$ history instead gives one. The equalities
in item 1 include the magnetic weights, the vertex gauge integral and
the neutral centre average. They hold before any flag probabilities
are normalized. The extensive mismatch for central fields is due to
row 1151, §10. Here all the marks are available at the constructed
fields. The almost-sure statement below concerns their conditional
probabilities on open sets of positive measure.

**Invariance of a cut.** Write $M$ for the magnetic half-weight, and
let $z_e\in\{1,-1\}$ be any fixed choice on the spatial links. Apply
it to both ends of a cut. All temporal half-traces $X_e$ stay the same
even with the vertex gauges and the three cut signs held fixed. On
each petal the holonomy acquires a scalar sign. The determinant $d$
acquires the product of the three signs, so $d^2$ stays the same.
The success and failure multipliers in (9), (11) of row 1968 stay the
same, for every choice of erased edges. Consequently

$$
 \frac{K_f(zU,zV)}{M(zU)M(zV)}=\frac{K_f(U,V)}{M(U)M(V)},\qquad
 \frac{K_f(zU,zV)}{K(zU,zV)}=\frac{K_f(U,V)}{K(U,V)} .          \tag{5}
$$

In particular (5) is valid for sign patterns with nontrivial plaquette
curl. The neutral average only identifies the flat half-turn cuts.
For a single diagram before regrouping, the two endpoint products of
walk traces acquire the same sign $\prod_e z_e^{m_e}$, which cancels
in their product. The first identity in (5) holds for those signed
kernels as well.

**The fields.** For a positive oriented edge $(x,i)$ take
$z_{x,2}=(-1)^{x_1}$ and $z_{x,i}=1$ for $i\ne2$. Its product around
every plaquette parallel to axes 1 and 2 is $-1$. Translation $t$ by $n/2$ along axis 1
fixes $z$. Take $s_e=1$ for edge tails in the first half in that
coordinate and $s_e=z_e$ for tails in the second. Then $s_{te}=z_e s_e$.
Take unit quaternions $V_{te}=V_e$ with $|V_e-1|<1/16$, in the
Euclidean norm of quaternions. Put $A_e=s_e V_e$ and $B_e=z_e A_e$.
Then $B_e=A_{te}$. The two magnetic actions agree by translation.
Equation (5) gives every equality in item 1.

One may choose $V$ so that all the determinants are nonzero. On the
torus with the first period halved, the three elementary petals of
any specified test still have separate private edges for large $n$.
In any open box of the link choices, varying the three private edges
varies the three holonomies over an open product of sets, by group
translation and inversion. For the $V$ variables all these holonomies
are within $1/4$ of 1 by the product triangle inequality. Their three
imaginary parts range over open sets of $\mathbb R^3$ there, since the
positive real part is determined by the imaginary part. Choose a
nonzero first vector, a second off its line and a third off their
plane. Thus the nonzero set for each test is open and dense. The
intersection for the finite list of placements and orientations is
dense by successive restriction to a nonempty open set. Multiplying
by the $s_e$ changes only signs. For these fields $d^2>0$ on each
patch, every exponential in a success is positive and every failure
factor is positive by row 1971 C1. The untwisted term in the integral
then proves the asserted positive masses.

**The crossed integral.** Write $D(U,V)=K(U,V)/(M(U)M(V))$ using the
electric weight $e^{-\beta(1-X_e)}$ per link. A common change of scalar
convention cancels in (4). For any neutral centre twist $\xi$ and
vertex gauges $g$, put $C=g\cdot(\xi B)$. On such a plaquette $p$ based
at $x$, $C_p=-g_x A_p g_x^{-1}$. Here $\xi$ is flat around $p$.
Writing $s_p$ for the product of the $s_e$ around $p$, one has
$|A_p-s_p|\le1/4$. Thus $|C_p-A_p|\ge 2-2/4\ge1$. The distance between
two products of unit quaternions is at most the sum of their factor
distances, by telescoping and norm preservation. Inversion preserves
distance. Cauchy–Schwarz on the four edges gives

$$
 \sum_{e\in\partial p}\bigl(1-\tfrac12\operatorname{tr}(C_e A_e^{-1})\bigr)
 =\tfrac12\sum_{e\in\partial p}|C_e-A_e|^2\ \ge\ 1/8 .
$$

Take squares of this orientation based at even $x_1,x_2$ and arbitrary $x_3$.
There are $N/4$ such squares and they share no edges. Integration of
this uniform action bound gives $D(A,B)\le e^{-\beta N/32}$. For the
diagonal integral retain the untwisted term and choose
$|g_x-1|<1/32$ at all $N$ vertices. Let $v_0>0$ be the normalized
Haar mass of this ball. Positivity follows because finitely many of
its translates cover the compact group. Each link distance is then
at most $2/32$. The total action before multiplication by $\beta$ is
at most $6N/32^2\le N/128$. Hence

$$
 D(A,A)\ge \tfrac18 v_0^N e^{-\beta N/128},\qquad
 \frac{D(A,B)}{D(A,A)}
 \le 8v_0^{-N}e^{-3\beta N/128}\le e^{-\beta N/64}
$$

for $\beta\ge\beta_0=128\log(8/v_0)$. Symmetry and (5) give (4).
Only the two seams change upon joining. The bound applies along every
calibrated sequence above because $\beta\to\infty$.

**Almost-sure reading.** At arbitrary split histories $x$, let
$R(x)$ be the product of the two crossed unmarked kernels divided by
the product of the two original seam kernels. They are strictly
positive continuous functions. Direct substitution in the path
integral gives $\mathbb E_{\rm split} R=P$. Let $\Phi$ multiply every
spatial slice of the second history by $z$. The collection of all
conditional distributions of the split flags given the spatial fields
is identical at $x$ and $\Phi x$, by (5) at each cut. On an open
neighbourhood of the constant $(A,A)$ histories, $R(x)>1/2$ and
$R(\Phi x)<2e^{-\beta N/32}$, by (4) and continuity. For large $n$
these two intervals are disjoint. The split law has a strictly
positive density with respect to product Haar, which $\Phi$ preserves.
If $R$ were measurable with respect to these conditional flag readings
up to null sets, then $R(x)=R(\Phi x)$ almost everywhere. The open
neighbourhood has positive Haar measure, a contradiction. This is a
loss of field information inside the actual neutral Wilson integral.
The neighbourhood has no proved mass uniform in the cutoff. Inequality
(4) therefore refutes a pointwise use of the marks, without estimating
the thermal mean of $R$.

## 4. Exact support of a four-link outcome

**PROVED.** At $\beta\ge1$, on the neutral physical slice let $K_f$ specify an
exact pattern, $F$ its successes and $J\setminus F$ its failures. Use
the disjoint four-link patches of row 1968. Its fibre projections are
$\Pi_j$. Then

$$
 \overline{\operatorname{ran}K_f}
    =\bigcap_{j\in F}\operatorname{ran}\Pi_j .                   \tag{6}
$$

For $F$ empty the intersection is the whole neutral physical space.
In particular, the closures of the ranges are already determined by
the successful patches. The failure factors impose no further exact
constraint. The right side is infinite-dimensional even when every
patch succeeds.

**Failure factors.** Denote by $S_F$ the cut that requires all of $F$
and sums out the rest. On the diagram space a success uses $P_j=J_jJ_j^*$.
In the notation of row 1968 (8),
$\|P_j\|\le b=e^{-61}/32^2<1$. Indeed its squared column factor is at
most
$e^{-61}\rho^H(H+14)^{48}/[32^2(64t)^{48}]\le b$.
Erasure restricts the base diagrams and multiplies that factor by at
most one. The column families have disjoint support. The patch
operators commute. Multiplying
$(1-b)I\preceq I-P_j\preceq I$ inside the common diagram factorization
and applying $V(\cdot)V^*$ gives

$$
 (1-b)^{|J\setminus F|}S_F\ \preceq\ K_f\ \preceq\ S_F .
$$

The positive scalar can be small. For the support statement, strict
positivity suffices. These two operators have the same null space by
their nonnegative quadratic forms.

**Retained links.** Let $t$ be the retained links and $x$ the erased
ones. Set $W(x,t)=M(x,t)\prod_{j\in F}d_j(x,t)^2$. Define the bounded
map $U$ from neutral, gauge-invariant functions of $t$ by
$(Ug)(x,t)=W(x,t)g(t)$. Its adjoint integrates $W\psi$ over $x$.
Invariance passes through that Haar integral. From (9), (11), on the
physical space

$$
 S_F=c_F U C_t U^*,\qquad c_F>0 .
$$

Here $C_t$ is product electric convolution on the retained links,
with a strictly positive coupling $\gamma_e$ at each one. In the
success integral the erased links occur only in the endpoint factors
$W$. The remaining vertex and centre averages act as the identity on
the invariant functions $U^*\psi$. This proves the factorization,
including when retained edges touch an erased edge.

For clarity, $C_t$ is strictly positive in quadratic form on every
nonzero function. In real quaternion coordinates each retained factor
is proportional to $\exp(\gamma_e q_e\cdot q'_e)$. Expand each of its
four scalar exponentials. The form is a sum of squares of all monomial
moments of the function, each with a positive coefficient. Absolute
convergence follows from the product bound $\exp(4\sum_e\gamma_e)$
on the absolute scalar series and the finite Haar measure. If all the
moments vanish, the function is orthogonal to the coordinate polynomials.
They include the constants, are closed under conjugation and separate
points of the compact product of spheres. Stone–Weierstrass and density
of continuous functions in Haar $L^2$ give zero. This also follows
from the positive multipliers in the account's GL3.

It follows that $\ker S_F=\ker U^*$. The closure of the range of
$S_F$ is therefore $\overline{\operatorname{ran}U}$. To identify it, fix $t$.
No magnetic plaquette meets two erased sets. Thus $M$ is a positive
factor in $t$ times one factor per erased set. Each $d_j$ also uses
only its own erased links and $t$. The product of the commuting
one-set projections has fibre the line through $W(\cdot,t)$, or zero
when that fibre vanishes. Its range consists of $W g(t)$ with
$\int |g(t)|^2\|W(\cdot,t)\|^2\,dt<\infty$. Truncating $g$ at finite
modulus gives the closure of the range from unweighted $L^2(dt)$.
Gauge and centre averaging commute with this description, since $W$
is invariant. This proves (6).

Choose a retained plaquette $p$. For $F$ nonempty one can use another
petal of one successful patch. Its edges are disjoint from the erased
petal and from the other patches. For $F$ empty take any plaquette.
Write $w_p=\tfrac12\operatorname{tr}U_p$. All functions
$W,w_p W,w_p^2 W,\ldots$ belong to (6), including the neutral centre
condition. They are linearly independent. There is an open set with
$W>0$ by the private-edge argument in §3. On this set, varying one
link of $p$ makes $w_p$ range over an interval of positive length.
A polynomial in $w_p$ with $W$ times that polynomial zero in $L^2$
vanishes there by continuity and Haar support. A polynomial that
vanishes on such an interval is zero.

**PROVED (many placements at once).** Even the intersection of the
allowed spaces in (13b) for every offset of the spacing-eight grid
and every fixed orientation of the patch has infinite rank at all
sufficiently late calibrated cutoffs. These spaces need not commute
across different grids.

Here are the packing details. The number $k$ of grid-offset and
orientation pairs is finite and independent of $n$. Tile as much of
the cube as possible by cubes of side $D=32(k+2)$, starting at the
origin and dropping the terminal strip on each axis. Inside each such
cube, for type $i=1,\ldots,k$, choose a centre of the prescribed residue
modulo eight within the eight-site box starting at $(32i,8,8)$ in
local coordinates. Every type gets one centre. The selected patches
are separated even across cube boundaries. If a grid is trimmed at the
torus seam, omit centres in its fixed marginal strip. For side
$b_n=\lfloor n^\sigma\rfloor$ as in (13b), each translated $b_n$-cube
contains at least $c b_n^3$ complete selected patches of each type for
all late $n$, with $c>0$ depending only on $D$. Indeed each coordinate
interval has a nonwrapping piece of length at least $b_n/2$. Removing
two incomplete end cells and the bounded seam margins leaves at least
$b_n/(8D)$ full cell intervals there for large $n$. Their Cartesian
product supplies the count. The number $m_C$ of any one grid's
complete patches in this cube is at most $b_n^3$. Since
$p_{\beta,4}=e^{-8\beta}p_\beta\to0$, the selected count exceeds
$m_Cp_{\beta,4}/2$ for every such cube eventually.

Use $W$ as above for the union of **selected** patches from all types.
The same independent functions $Ww_p^m$ lie in each selected fibre.
On one grid its projections commute. Within the intersection of the
selected ranges in $C$, their sum over the complete grid in $C$ is
at least the selected count times the identity because the other summands
are positive and preserve that intersection. Thus every $Ww_p^m$
lies in the required spectral projection of that sum. This holds for
each cube and type, proving the claim. In particular there is no
finite state count in these support constraints. The construction
only fixes the supports. The eigenvalue weights on those supports
require further physical information.

## 5. A bound on what pointwise estimates can pay in the Wilson mean

**PROVED.** Keep both full spatial histories. Give an estimator every
conditional split-pattern probability at those histories, for every
allowed mark, orientation, subset of erased links and cut. Let $b$
be any integrable real function of these readings, or more generally
any function invariant under flipping the second history by the fixed
$z$ of §3. If $b\le R$ almost surely for the split Wilson law, then
for all sufficiently large $\beta$, uniformly in the release cubes,

$$
 \mathbb E_{\rm split} b
 \ \le\ P\bigl[6144 A(\beta)+e^{-\beta n^3/128}\bigr],
 \qquad A(\beta)\longrightarrow0 .                            \tag{7}
$$

In particular no such lower bound can pay even a fixed positive
fraction of the true purity at late calibrated cutoffs. The function
may depend on $K$, may be signed, and may use the known normalized
joined pattern law as additional fixed data. The inequality it supplies
must be a pointwise lower bound on the unnormalized seam ratio. The
proof below also gives the same result for a randomized bound obtained
from the flags.

**Proof, change of measure.** Denote the split and joined probability
measures on the same $2u$ spatial slices by $\mu$ and $\nu$.
Then $d\nu/d\mu=R/P$ by the seam identity of §3. Both measures have
strictly positive continuous densities. Since $\Phi$ preserves Haar
null sets and $b\circ\Phi=b$, also $b\le R\circ\Phi$ almost everywhere.
It follows that

$$
 \frac{\mathbb E_\mu b}{P}
 \le \mathbb E_\nu\min\{1,(R\circ\Phi)/R\}.                     \tag{8}
$$

The fraction inside the minimum is the product of two electric-kernel
ratios $D(U,zV)/D(U,V)$ on the **joined** seams. Indeed the two split
electric kernels in the denominator of $R$ are invariant under
simultaneous link signs. On a crossed seam with the signs on the first
end, $D(zU,V)=D(U,zV)$ by (5). Magnetic half-weights cancel in $R$.
Equation (8) measures exceptional fields under the joined law at a cost
of at most one.

**The mean action used in (8).** Use the explicit bound from row 1689
(11), checked in row 1704, following row 1656. In its units take

$$
 A(\beta)=\frac{48+4\log(6\pi)+6\log\beta+\log 8}{\beta},
 \qquad \beta\ge1 .
$$

For the joined period $t=2u$, resolve the vertex gauges and introduce
a uniform centre cut at every time. This has the same spatial marginal
as $\nu$ because the centre projection is idempotent and commutes with
the transfer. The augmented law is invariant under time translation.
Let $S$ denote its total signed Wilson action without the factor
$\beta$. Each deficit in $S$ is nonnegative, including with the cut
sign in a temporal plaquette. The cited mean bound is
$\mathbb E S\le Nt A(\beta)$. To check the normalization in this
representation, restrict all cuts to the identity and all $4Nt$
link quaternions to angle at most $\beta^{-1/2}$. The Haar mass per
link is at least $\beta^{-3/2}/(6\pi)$ by integration of
$(2/\pi)\sin^2\theta$ and $\sin\theta\ge\theta/2$ on $[0,1]$.
The $6Nt$ plaquettes each have deficit at most $8/\beta$ by
telescoping. The cost of choosing the trivial cuts is $t\log 8$ in
the negative logarithm. This gives $-\log Z(\beta)\le\beta Nt A(\beta)$
for the shifted action with $Z(0)=1$. Convexity of $\log Z$ (its
second derivative is the action variance) gives
$\beta\mathbb E S\le-\log Z(\beta)$. This is the cited small-action
bound applied to the joined rectangle. [Row 1656, small-area proof](gap-newmath-astra62-max.md) ·
[Row 1689, (11)](gap-purity-rh-strategy-astra62.md) ·
[Check 1704](gap-purity-rh-strategy-astra62-check-opus.md)

Let $S_\partial$ be the sum of all spatial deficits on the four ends
of the two crossed seams and the temporal deficits on those two seams,
with the sampled vertex gauges and cut signs. By time translation and
nonnegativity each of its six sums has mean at most $NA(\beta)$.
Thus
$\Pr_\nu(S_\partial>N/1024)\le6144 A(\beta)$ in the augmented law.
It suffices to bound both kernel ratios when $S_\partial\le N/1024$.

**An arbitrary crossed pair on this event.** Use the $N/4$ disjoint
squares from §3. At a given end, $|U_p-1|>1/2$ costs more
than $1/8$ in its spatial action. Hence at most $8S_\partial\le N/128$
of these squares violate the chord test at either end of a given
seam. In particular at least $N/8$ pass at both ends. On a passing
square $|U_p-1|,|V_p-1|\le1/2$. After changing one end by $z$, its
plaquette holonomy is $-V_p$, up to gauge conjugation, for every
neutral twist. The distance to $U_p$ is at least $2-1/2-1/2=1$.
The four-edge bound of §3 costs at least $1/8$ in temporal action.
Summing over the passing squares gives
$D(U,zV)\le e^{-\beta N/64}$.

For $D(U,V)$ keep the sampled twist and integrate gauges within chord
$1/64$ of each of the sampled vertex gauges. Denote by $v_1>0$ the
Haar mass of this ball at one vertex. Each link distance increases
by at most $2/64$. If it was $a$, its new deficit is at most
$(a+2/64)^2/2\le a^2+4/64^2$. There are $3N$ links. The temporal
action on this entire set is at most
$2S_\partial+12N/64^2\le5N/1024\le N/128$. Therefore

$$
 D(U,V)\ge \tfrac18 v_1^N e^{-\beta N/128},\qquad
 \frac{D(U,zV)}{D(U,V)}
    \le 8 v_1^{-N}e^{-\beta N/128}\le e^{-\beta N/256}
$$

whenever $\beta\ge256\log(8/v_1)$. This bound holds for each of the
two seams on the same event. The left side is already averaged over
all gauges and centre twists, even though the sampled gauges witnessed
the lower bound. Their product is at most $e^{-\beta N/128}$. On the
complement use the cap of one in (8). This proves (7). For a randomized
readout satisfying the pointwise bound, condition first on the split
spatial fields. Its conditional mean is invariant by (5) and obeys
the same bound. This includes every function of the realized split
flags with this pointwise property.

The bound in (8) is sharp for the larger class of all $\Phi$-invariant
minorants. It is attained by $\min(R,R\circ\Phi)$ since $\Phi^2=I$.
In particular let $\eta_K=6144A(\beta_K)+e^{-\beta_K N/128}$. If a
minorant has positive mean, its log cost is at least $-\log\eta_K$,
since $P\le1$. Eventually $\eta_K<1/2$, and $\log 2>\log(625/457)$.
Thus even an estimate optimized over these invariant functions misses
the card's budget. An argument that first takes a conditional **mean**
of $R$ has to find the weights of the different sign representatives
in that mean. Inequality (7) specifies the failure of replacing that
calculation by a pointwise positive payment.

## 6. Scope of the obstruction

**PROVED (dimension and coupling tests).** The extensive sign change in
(7) uses two spatial axes with nonzero plaquette curl. It also works
on a four-dimensional spatial slice. In that case $N=n^4$, there are
$4N$ spatial links, $10Nt$ plaquettes and sixteen neutral cut choices.
The small-action proof gives
$A_5(\beta)=[80+5\log(6\pi)+(15/2)\log\beta+\log16]/\beta$.
The disjoint squares in the first two axes still number $N/4$. The gauge-ball action
in §5 is now at most $2N/1024+16N/64^2\le N/128$. Use
$256\log(16/v_1)$ as the lower threshold for $\beta$. These substitutions
prove (7) with $A_5$ on an isotropic five-dimensional cube of the same
aspect. No assumption on its spectrum is needed. The estimate is an
obstruction to a proof method in both dimensions.

At $\beta=0$ the transfer is the constant rank-one kernel in both
groups and the purity is one. The mark is zero there. At strictly
positive strong coupling the circle still gives zero on every field.
For SU(2) the finite-volume success integral from (9) is positive
for every $\beta>0$. Its prefactor is positive, and §3 supplies a
nonempty open set. The elementary upper bound on the Bernoulli
parameter also holds there since $\beta(1-\rho)<1$ and
$\kappa\le e^{-61}$. This coupling test concerns the sign of a
success. The pricing and projection results imported from row 1968
are used only in their proved ranges.

**PROVED (what counts as extra data).** Any calculation with the
operator-valued resolution can be compared with the same calculation
after all kernels are summed into the all-failure label. On *each* of
the two abelian models these two operator families are identical,
including all unnormalized products and traces. The change due to
resolving outcomes is therefore identically zero, or is void if the
calculation conditions on a success. A sign that survives in this
comparison already comes from the unmarked law or the reference.
This is the operator version of the Q3 obstruction in §1.

The full kernels with freely chosen endpoint fields carry more
information than observations of the positive outcomes. Their sum
is exactly $T$. For an explicit local example, fix the vertex gauges
and take $h_\varnothing>0$ in (9). For a designated edge $e$ of the
erased plaquette, (11) gives

$$
 \frac{h_{\{e\}}}{h_\varnothing}
       =e^{-\beta-\rho\beta X_e}.
$$

In the ratio the common endpoint factors cancel. The electric
attenuation on $e$ changes from $1-\rho$ to one and the prefactor
acquires $e^{-\beta}$. Hence evaluating both intensities at a *new
crossed pair of fields* reads that pair's actual temporal half-trace.
A Wilson proof using the distribution of crossed endpoint fields, or
the spectrum of $T$ tested against the projections in (6), can thus
use the resolution. It
would bring in an estimate of the unmarked dynamics. A no-go for
arbitrary functions of the explicit $K_f$ would in particular be a
no-go for arbitrary functions of their sum. The outcome obstruction
established here has a precisely specified scope.

## Summary

**PROVED by hand.** In the spectator comparison class, all normalized
joined and split flag records leave one absolute gluing factor
undetermined. Any response supplied solely
by the marks fails the three- versus four-dimensional abelian test.
On the actual Wilson measure, (7) shows that even complete
split-outcome probabilities at fixed spatial fields give a vanishing
fraction of the purity through pointwise lower bounds. The closed
support in (6) retains infinitely many neutral directions. The spectator test
puts an arbitrarily large cost in the missing factor while preserving
the proved projection bounds.

**Status.** The fixed-observable Lean consumer is the one in
`Offset.lean` at line 701. Its reported kernel axioms are
`propext`, `Classical.choice` and `Quot.sound`. Row 1971 C2 points to
the separate eight-lemma receipt for row 1968. This note uses written
arguments throughout. No computed result or new Lean run enters them.
The Wilson purity, the mass gap, and the band endpoints have the same
standing as before this row. [Consumer](../lean/gapchain/GapChain/Offset.lean) ·
[Consumer receipt](../lean/gapchain/RECEIPT-offset.md) · [Mark receipt](../ym4d-direction-astra/RECEIPT-MarkedCut.md)

RESULT: The proved positive outcomes alone fail the purity card's Q3 test. On the actual neutral Wilson cube, every pointwise lower bound from the split mark readings captures at most the fraction in (7), which tends to zero. (PUR-io) remains open.
