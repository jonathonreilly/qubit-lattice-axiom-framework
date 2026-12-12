# Repo search

Row 2076 checks `library/gap-exit-astra62.md` (row 2072) at `1f38a96c6`.
Both author and checker are Codex.
This is a targeted hand check. It grants no status. FINISH rule 12(g) still
requires a different provider before the obstruction can steer work.

**CITED.** I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`),
`pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`),
`pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`).
Terms included *nonsinglet wall*, *six-orientation exit*, *slab stiffness*,
*GapChain.CubicSeed*, *paired endpoint*, *Casimir moment*, *cubic defect*,
*Schrödinger functional*, *neutral spectator*, *four mixed orientations*
and *one-link boundary*. The narrow search found no
version of the four-part check. The paired-endpoint hits in the two soft-route
PRs include `MATCHA_LOG.md` and `REVIEW_MATCHA.md` on rough reference estimates.

- On main, row 720, `research/mass-gap/library/gap-phys-seed.md` §2, Q5–Q6,
  describes a fixed-wall matrix element and a tensor factor invisible to a
  normalized twist. The paper labels the flux reading of Q6 GUIDE.
  `gap-flux-exercise.md`, `gap-form-exercise.md` and `gap-skeleton-final.md`
  in that library summarize this distinction. Row 714,
  `research/mass-gap/library/prior/gap-fullread-1.md` §8, records the
  theorem of Lüscher, Narayanan, Weisz and Wolff. Under their angle and
  box hypotheses, the Abelian background minimizes the action up to gauge.
  These results leave the
  two-volume untwisted bound open.
- On main, row 691, `research/mass-gap/library/gap-ds-gauge.md` §3 proves local
  clustering from a weighted block coupling for one changed exterior
  link. Row 1912, `library/gap-irx-dobrushin-astra62.md` (8)–(10),
  gives the weighted update argument used below. Rows 1912/1916 and
  2016/2017 bound fixed-coupling families. Their respective endpoints
  include $11/25$ and $123/250$, with $1/2$ on the specified family
  at planar periods at least 14. Their hypotheses do not cover the
  calibrated isotropic end of the interpolation.
- On main, rows 708/709, `research/mass-gap/library/gap-mid-max.md`
  §8, Proposition MIX, already
  bound $2F(a,B)-F(2a,B)$ by $12a|B|\beta\epsilon(a)$ from plaquette
  mean differences at distance $\lfloor a/2\rfloor-1$ from a cut.
  This is the locality argument behind (12) for a doubling in one axis.
  Row 2072 varies only four couplings on two cubes and takes a supremum
  over all pins in (11).
- On PRs 10114/10133, item 6 of
  `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/checks/massgap_block_criteria.md`
  asks for invariance of a local witness under a spectator factor.
  Rows 1553/1556 and 1566/1570 give the normalized-trace argument used in item 2.
- In this lane, rows 899/901, `library/gap-wall-assume-max.md` §8.1,
  give $1-Z_{\rm anti}/Z_{\rm per}=2w_{\rm odd}$ from one wall centre
  flip. Rows 2064/2067 specify the opposite flat-wall move and the
  released parent. Row 2067 (4) has zero mean over its own midpoint
  law. Row 1145 gives the one-plaquette multiplier bound.
  Rows 1930/1932 give the isotropic cubic consumer. Row 2072 supplies
  the continuous two-wall identity and the mixed-coupling estimates reviewed here.

The row-specific prior file was absent. The rooted address count in
`library/prior/repo-search-2026-11-08.md` §5 is relevant to (9).
The oscillation in its §10 concerns a created history. The M4 in
`library/open-registry.md` concerns a marked source. I found no other
owner for this check. The M4 here is the exit in
`library/gap-crux-skeleton-combined.md` §4.6, subject to §0a, C6/C12/C15.

**CITED.** The outline index points to `YM4_sketch_500.tex` 2195–2243
(GL3, one-link convolution), 2313–2335 (GL8, the periodic transfer trace)
and 32486–32490 (the gap remains separate). See `library/sa-index/chunk-02.md`,
`chunk-30.md` and `obligations.md` there. Ethan Sussman and Levent Alpoge,
with Claude and Codex, supply the outline and account at `31a47c543775`.
Their `theorem_0_complete_account_raw_III.tex` 108223–108249 lists infrared
inputs. Their `theorem_0_complete_account_raw_I.tex` 4210–4233 quotes
Tadeusz Bałaban's ultraviolet stability theorem under its small-effective-coupling
hypothesis (CMP 122b, Theorem 1). I used the quotations and
`library/lit-balaban.md` §3 for his papers. None of these inputs identifies
a pinned wall trace with the periodic cubic defect.

## 1. Nonsinglet wall fraction — HOLDS on the cube

**PROVED.** Use the homogeneous SU(2) Wilson weight
$\exp(\beta\,\mathrm{Re}\,U_p)$ with $\mathrm{Re}\,U=\tfrac12\mathrm{tr}\,U$,
normalized Haar measure and $0\le\beta<\infty$. The constant per face
cancels. Use an ordinary slab with at least two height steps and three
steps in each periodic spatial direction. Write $a$ for the spacing,
$T$ for the height, $S$ for the electric circumference and $A$ for the
physical transverse area. On the walls pin the electric links to
$\exp(\mp aTE\,i/2)$, with unit quaternion $i$. Pin the other tangential
links to one. Integrate all interior links with their Wilson weights.
Set $b=ST/2$, $V=STA$ and $H=-V^{-1}\partial_E^2\log Z_{\rm wall}(0)$.

Take the transfer in the electric direction, with $s=S/a$. Let $T_e$ be
the positive transfer after gauge averaging at the interior vertices of
its slice. Let $P_{lm}$ be the projector for spins $(l/2,m/2)$ of the
**two independent wall rotations**, with $l,m$ nonnegative integers.
The trace fractions include both representation dimensions and all multiplicities.

$$
p_{lm}=\frac{\operatorname{Tr}(P_{lm}T_e^s)}
                  {\operatorname{Tr}(T_e^s)},\qquad p_\partial=1-p_{00}.
$$

The trace is on the slab with identity wall holonomies. To check the
insertion, integrate the interior electric links at each step. This
inserts the interior Haar projector. The two wall electric links act
by their fixed rotations. Both commute with the slice weight and
the central one-link convolution. Splitting the slice weight equally
between steps gives a positive trace-class transfer by GL3. At zero
coupling the convolution projects onto constants. Thus each sector in
the normalized trace gets the product of its two normalized characters.
The accumulated angles are $-bE,+bE$. A common central $-1$ fixes
every link after interior gauge projection. Hence $p_{lm}=0$ for odd $l+m$.

The normalized spin-$l/2$ character averages the frequencies
$-l,-l+2,\ldots,l$. Their mean is zero and their second moment is
$c_l=l(l+2)/3$. The product character adds the two second moments.
This differentiation also works for the infinite trace. The finite
Wilson integral is smooth. Fatou's lemma on its nonnegative cosine
difference quotients gives a finite second moment. The squared frequency
then dominates the same quotients. The zero first derivative gives

$$
\frac{V}{b^2}H=\sum_{lm}p_{lm}(c_l+c_m)\ \ge\ 2p_\partial.
$$

Two odd labels cost at least $2c_1=2$. A nonzero even label costs at
least $c_2=8/3$. On a cube $V/b^2=4$, so $p_\partial\le2H$.
In particular $H\le1/8$ implies $p_{00}\ge3/4$. At $\beta=0$,
$p_\partial=H=0$. For a rectangular slab the same argument gives
$p_\partial\le 2A H/(ST)$. Equal plaquette couplings alone do not fix
this shape factor. A dressed ceiling from rows 2064/2067 must cover
this released parent and this normalization to use the result.

## 2. What zero wall Casimir implies — HOLDS WITH CORRECTION

**PROVED.** Both wall groups act as the identity on the range of $P_{00}$.
Every wall generator vanishes there.
This holds for each transfer eigenvalue in that space. It includes any
excited singlets. In particular, $p_{00}\ge1-2H$ bounds their sector's
*total* fraction from below. It gives no division of that fraction between
the leading eigenstate and the other eigenstates. A singlet under only
the diagonal subgroup need not belong to $P_{00}$. The periodic neutral
electric-flux sector in `CubicSeed.lean` uses a different projection.

At $\beta>0$ the ordinary slab has excited wall singlets.
The characters of an interior transverse plaquette are interior gauge
invariant and wall invariant. They are orthonormal because its holonomy
has Haar law under product Haar. GL3 makes the
convolution injective, and the slice weight is strictly positive.
Thus $T_e$ is injective on the interior-gauge-invariant singlet space.
Its compact positive restriction has infinitely many positive eigenvalues,
counting multiplicity. At $\beta=0$ only the constant contributes to the trace.

**CITED, PROVED at this scope.** Rows 1553/1556 and 1566/1570 already
give the scope test by adjoining an independent neutral factor. See
`library/gap-mech-direction4-check-astra62.md` and
`library/gap-band-cut-covariance-fable-check-astra62.md`, “Purity, the
full seed and selectivity.”
In (3) a wall-trivial tensor factor multiplies numerator and denominator
by the same trace. All flat-holonomy ratios, their derivatives and the
probabilities $p_{lm}$ stay fixed. Within $P_{00}$ the ground-state
fraction is multiplied by the spectator's ground-state fraction.
On periodic cubes of sides $D$ and $qD$, the spectator adds
$q^4\log Z_s(D)-\log Z_s(qD)$ to the defect, where $Z_s$ is its partition function.
For example, take row 2072's neutral binary planes from item 4 below.
Choose $(\tanh v)^{D^2}=1/2$. Their contribution is at least
$(q^4-q^2)D^2\log(3/2)$, since the large plane has area $q^2D^2$.
This can occur at $H=0$, with $q=256$. This example compares product models.

**ARGUED.** The correction concerns the inference to M4. An upper bound
on a normalized flat-wall response, even at several scales, cannot give
a universal cubic exit by wall representation theory alone. The same
test applies to monotones determined entirely by those data, on a class
closed under such factors. A proof for pure isotropic Wilson can use
relations among the neutral and charged weights, or a comparison when
the walls are removed. Such a relation could follow from the same action.
It need not be a second assumption or a second running monotone.
The argument leaves open those Wilson exits and stiffnesses that measure
neutral data. A monotone equal to the cubic defect bypasses M4. Row 2072's
small-mixed-coupling exit uses just such extra information about the action.

## 3. Six orientations and the consumer — HOLDS on the stated coupling intervals

**PROVED.** Fix $\beta,\gamma\ge0$. Give $(t,s)$ and $(y,z)$ coupling
$\beta$ and the four cross-pair orientations coupling $\gamma$. The input
is the flat pinned cube of item 1 with $n\ge4$ steps per side. The output
uses ordinary periodic cubes of sides $D=4n$ and $qD$, with $q=256$.
All three integrals use the same two couplings. Write
$\Phi_\gamma(D;q)=q^4\log Z_{\beta,\gamma}(D)-\log Z_{\beta,\gamma}(qD)$.
Row 2072 (9) gives

$$
H_\gamma(n)\le1/8,\quad n\gamma\le2^{-19}
\quad\Longrightarrow\quad \Phi_\gamma(D;q)\le1/8+2^{-55}.
$$

Two comparisons matter for this bound.

1. Normalize each mixed weight by its Haar integral. The periodic
   normalization cancels between volumes. Under the relative Haar
   rotations, integrating a corner used by only one centered face kills
   the term. Two distinct squares cannot exhaust each other's free
   corners. For a truncated square the free edge and adjacent wall fix
   that square. For three full squares to survive, each must share
   opposite edges with the other two. This would give a triangle in
   the perpendicular grid, impossible at periods at least four.
   Thus triples cost boundary area and the bulk starts at four faces.
   With $\eta=512\gamma$, degree at most 60 and at most $256^{j-1}$
   connected $j$-sets per root, the sum of absolute connected weights
   is at most $(4d^{k-1}\eta^3+8d^k\eta^4)/256$ in dimension $k$.
   The torus has no boundary term. The expansion gives at most twice
   this bound for the absolute log ratio when the sum is at most $1/4$.
   In particular $z=n\eta\le2^{-10}$ and $4qz\le1$ suffice at both output sides.
2. The wall log error is at most $e_w=z^3/32+z^4/16$. At fixed height
   links on one electric slice it is at most $e_w/n$. Compress the
   positive transfer, in convolution-square-root order, to functions
   constant in the transverse links. This subspace contains the paired
   transfer's positive eigenspaces. The normalized transverse convolution
   acts there as identity. The slice comparison gives a quadratic-form
   lower bound $e^{-e_w/n}$ times the paired form on this subspace.
   Min–max in each wall sector and the $n$th power give a factor
   $e^{-e_w}$ in its trace. The full wall denominator costs at most
   $e^{e_w}$. Hence $H_0\le e^{2e_w}H_\gamma\le1/4$.
   This step compares charged numerators before division.

At zero mixed coupling the two families of planes are independent.
Let $r_l$ be the normalized single-face multiplier and
$A_n=\sum_{l\ge1}(l+1)^2r_l^{n^2}$. From the cylinder formula (5),
$A_n/(1+A_n)\le 2H_0/n^2\le1/(2n^2)$. Thus
$\sum_{l\ge1}r_l^{n^2}\le1/(4n^2)$. Enlarging the side by four raises
each multiplier to power 16. Both families together cost at most
$2q^4(4n)^2(4n^2)^{-16}=32n^{-30}\le2^{-55}$.
The absolute periodic log errors cost at most $(4qz)^4/8\le1/8$ in
$\Phi$. This last comparison is independent of the slab premise.

**PROVED.** The extension (13)–(15) has a different premise. Put

$$
t=\lceil1+\beta\rceil,\quad u=\lceil\log_2(2t)\rceil,\quad
h=32tu,\quad b_s=64h,\quad v_*=2^{-13}/b_s^2,\quad
\sigma=\lceil\log_2(2n)\rceil .
$$

Here $b_s$ is the square side called $b$ in (13). If
$n\ge4b_s(64+12\sigma)$, the bound holds for all $0\le\gamma\le v_*$
without a stiffness assumption. The strip convolution at depth $h$
differs from one by at most $\epsilon_h=8\,2^{-32u}$, by row 1145.
The $h-1$ integrated strip links meet at most $4h$ mixed faces. Their
weights tilt the strip integral by factors between $e^{-4hv}$ and
$e^{4hv}$. After normalization, the density ratio to the common
complement law is at most $e^{8hv}(1+\epsilon_h)/(1-\epsilon_h)$.
Changing a perimeter link costs at most $h+m(8\epsilon_h+32hv)$ expected disagreements,
where $m=2b_s(b_s-1)$. The first term allows the strip links to disagree.
The second pays for the probability that the common complement coupling fails.
A change entering only through mixed faces costs at most $32mv$.

Each link lies inside $c=b_s(b_s-1)$ updates, on $2b_s$ perimeters,
and can affect at most $12c$ further updates through mixed faces.
Dividing the total exterior cost by $c$ gives the four terms in (14),
bounded by $2/63+2^{-13}+770/8192<1/4$. The distance weight changes
by at most a factor of two across an affected square. Thus each step contracts the
weighted oscillations by $1-c/(2M)$ with $M=2D^4$. Updates within the
free box preserve its pinned law. All other updates lie at distance
at least $n/2$ from the central face. Summing the contraction series
for both pins gives $32D^4\,2^{-n/(4b_s)}$ in (13). Four orientations,
an interval of length at most one, and the volume factor give the cost
$128q^4D^8\,2^{-n/(4b_s)}\le2^{-9}$ in (15). The side condition also
implies $\beta\le n-1$. Adding the paired bound from item 4 gives
$\Phi_\gamma(D;q)\le2^{-22}+2^{-9}$. The square interval exceeds the
interval of (9) when $n>b_s^2/64$. It does so eventually on the specified
trajectory. There $\beta_j=O(\log n_j)$, so $b_s=O(\log n_j\log\log n_j)$.
Both side inequalities then hold for all sufficiently large $j$.

**CITED, consumer check.** Fix the release witnesses and an even integer
$r\ge4$ in advance. Take physical input side $R=r$ in release units.
At cutoff $K_j$, $n_j=rL^{K_j}$ and $D_j=(4r)L^{K_j}$. Thus the
consumer takes $n_0=4r$ and tests $D_j,qD_j$. Its downstream neutral
seed has side $2qD_j$. The Lean definition permits $q=256$ independently
of $L$. Choose $\delta=2$ in advance. A reference defect at most one
and a carry increase at most one fit strictly below $255/81$.
These are the C12 size and tolerance at $N_*=(4r)L^{K_*}$.

There are two more hypotheses. The partition function in `CubicSeedAlong`
uses a **single** positive $\beta_j=\mathrm{betaAt}(L,M,K_j,g_0)$ in
all six orientations. It requires the inequality for arbitrarily late
$j$ on that same $K$. Equations (9) and (13)–(15) meet the size and
budget tests. They supply the actual cubic datum at an index where
$\gamma=\beta_j$ and their premises hold. Neither small-coupling range
reaches the eventual isotropic endpoint on the release trajectory.
One reference success still needs a carry to frequent indices.
A direct isotropic estimate on frequent indices suffices by itself.
See rows 1930/1932, `ym4d-term/GapChain/CubicSeed.lean` 134–172, 203–225,
and `lean/gapchain/GapChain/Wilson.lean` 123–161 for the action normalization.

## 4. Interpolation and its strength — HOLDS as a sufficient condition

**PROVED.** At the paired endpoint, row 1145,
`library/gap-solve2-astra62.md` §1 (1), bounds the adjacent Bessel
ratios at argument $s$ by $\exp[-1/(1+s)]$. Take $s=\beta$ in its
proof for a single Wilson face. Thus $r_l\le\exp[-l/(1+\beta)]$,
including the Haar case by continuity. For $n\ge4$ and $\beta\le n-1$,
the sum of the nonconstant multipliers at area $16n^2$ is at most
$\sum_{l\ge1}e^{-16nl}\le2\,2^{-16n}$. Both families have $D^2$
planes each. The larger torus has nonnegative normalized plane logs.
Hence

$$
\Phi_0(D;256)\le 2^{38}n^2\,2^{-16n}\le2^{38-15n}\le2^{-22}.
$$

Here $n^2\le2^n$ for $n\ge4$. The condition $\beta_j\le n_j-1$ holds
eventually on the *actual* fixed-observable witnesses. Their definition
contains both strict increase of $K$ and the limit
$\beta_j/(K_j\log L)\to11/(3\pi^2)$. See
`lean/gapchain/GapChain/Stage0.lean` 298–312. The fixed-offset result in
`lean/gapchain/GapChain/PurIo.lean` 348–356, 391–405 is consistent with
this. There is no need to exchange witness sequences.

Put $v_0=\min(\beta,2^{-19}/n)$. Use $v_{\rm paid}=v_0$ unless the
square side condition holds. There take
$v_{\rm paid}=\max(v_0,\min(\beta,v_*))$. The periodic comparison in
(9) costs at most $1/8$ up to $v_0$ even without $H$. Equation (15)
costs at most $2^{-9}$ from zero to $\min(\beta,v_*)$ when available.
Taking the larger endpoint therefore gives
$\Phi_{v_{\rm paid}}(D;q)\le2^{-22}+1/8$.

For a mixed orientation $i$, let $f_i(v,\xi)$ be the mean half-trace
of its unit plaquette at the origin in $[-n,n]^4$. Freeze precisely
the links contained in boundary hyperfaces to $\xi$. Both periodic
cubes contain this box without identification. Every plaquette touching
a free link stays in the box. Thus each torus mean is an average of
$f_i(v,\cdot)$ over its own induced pins. Their difference is bounded
in absolute value by $\operatorname{osc}_\xi f_i(v,\xi)$. Compactness
permits differentiation of each finite Wilson integral. Translation
invariance gives $D^4$ plaquettes per orientation, so (12) reads

$$
\Phi_\beta-\Phi_{v_{\rm paid}}
=q^4D^4\int_{v_{\rm paid}}^\beta
\sum_{i\ {\rm mixed}}\bigl(\langle\mathrm{Re}\,U_{p_i}\rangle_{D,v}
                   -\langle\mathrm{Re}\,U_{p_i}\rangle_{qD,v}\bigr)\,dv .
$$

The hypothesis in (11) is

$$
\sum_{i\ {\rm mixed}}\int_{v_{\rm paid}}^\beta
\operatorname{osc}_\xi f_i(v,\xi)\,dv\le\frac{1}{2q^4D^4}.
$$

It adds at most $1/2$ in (12) and gives
$\Phi_\beta(D;q)\le5/8+2^{-22}<1$. This is the consumer's defect
for two **isotropic** partition functions at the same index. If good stiffness
indices are frequent and (11) holds on their tail, removing the finite
prefix preserves frequency. Neither the endpoint estimate nor (12)
supplies either premise.

**PROVED, comparison example.** Row 2072 uses one active orientation
of independent $\mathbb Z_2$ gauge planes. The electric wall move acts
on unused SU(2) Haar links, so $H=0$. Write $a_v=\tanh v$ and
$m=(2n)^2$. In a plane disk the product of the face signs equals
the perimeter sign $b=\pm1$. Each legal face assignment has the same
number of link preimages, by pairing signs along a dual tree. Conditioning
independent mean-$a_v$ signs on this parity gives the central mean
$(a_v+b a_v^{m-1})/(1+b a_v^m)$. The two perimeter signs can both be
imposed. Integrating their difference from zero to $v$ gives
$m^{-1}\log[(1+a_v^m)/(1-a_v^m)]$, since $da_v/dv=1-a_v^2$.

Choose $a_\beta^m=1/n$. The full integral is at least $2/(mn)$.
Both definitions of $v_{\rm paid}$ give $v_{\rm paid}\le1/2$.
The removed part is at most $1/(mn^2)$,
using $a_{v_{\rm paid}}^m\le2^{-m}\le1/(4n^2)$. The remainder exceeds
$1/(2q^4D^4)$. Meanwhile each periodic plane has normalized sum
$1+a_\beta^{D^2}$ and $D^2=4m$. The defect is at most
$q^4D^2 n^{-4}=16q^4/n^2\to0$. Thus a seed can hold along a sequence
which violates (11). This separates the tests on the comparison class.
It establishes no converse or strict separation within calibrated pure SU(2).

**GUESSED** is the status of (11) for that SU(2) family.
**ARGUED.** Its locality concerns the *observable*. Its smallness is
a mixing requirement over physical distance $R$. In release units
$a_j=L^{-K_j}$ and $n=R/a_j$. On every sufficiently late good index
the allowed sum of four integrated, worst-pin oscillations is
$2^{-41}(a_j/R)^4$. The remaining coupling interval has length of order
$\log n$ on these witnesses. Its coupling average must therefore
be at most $2^{-41}n^{-4}/(\beta-v_{\rm paid})=O(n^{-4}/\log n)$. Equation (12)
only needs a signed difference of two particular pin averages. Equation
(11) discards cancellations in the pins, the orientations and the integral.

The test concerns four plaquette means, one prescribed radius at a time,
and an integral in the coupling. It imposes no pointwise tolerance at
the isotropic endpoint. An independent sector can factor out of every
$f_i$ while changing the decay of other observables. The paired bound
for the full product must then be checked again.
A bulk gap at that endpoint alone would also leave arbitrary pins and
the intervening anisotropic laws to control. In the frozen tree's terms,
this is **R1**, a sufficient physical-scale estimate of comparable difficulty.
R2 would require a proved equivalence. The binary example rules out a
general converse from the seed. Calling (11) a genuinely easier input
for isotropic Wilson would require further evidence.

**CITED, verification scope.** The lead reports a Lean 4.36.0 replay
of `ym4d-exit/ExitBounds.lean`, seven theorems with axioms at most
`propext` and `Quot.sound`. The file imports `Init` and uses kernel
reduction for its finite checks. It checks label costs and arithmetic
budgets among other scalars. The transfer, compression, coupling and
interpolation steps above use hand proofs. There was no local Lean
replay in this check.

RESULT: 1 HOLDS on the ordinary SU(2) cube. 2 HOLDS WITH CORRECTION for exits using only normalized wall-response data. 3 HOLDS on the stated anisotropic intervals with C12-compatible sides and tolerance. 4 HOLDS as a sufficiency result. The physical-scale mixing estimate (11) remains open for calibrated isotropic SU(2).
