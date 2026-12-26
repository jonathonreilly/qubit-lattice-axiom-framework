# Repo search

Row 2108. Research at `deb97c94ffe8`. The target-specific prior note was absent.
I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`),
`pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`).
The terms were `cubicDefect`, `neutralPhysicalSeed_of_cubic`, “neutral physical seed”,
“cubic seed”, “cubic defect” and the row name. Method terms paired “Walsh” or
“Fourier algebra” with “staple”, “plaquette”, “Wilson” or “heat bath”.
A second pass used the thermal threshold 5041 and the Bessel ratio $I_2/I_1$.

- **CITED.** On main, `research/mass-gap/library/gap-crux-restate.md`, §3.4, propagates
  $S(a;(2a)^3)<1/5041$ to a positive transfer gap on dyadic cubes. Row 699 gives the
  corrected enlargement to intermediate sides. `gap-seed-limit.md`, §5, needs a seed
  at physical scale along the cutoffs. The leading wrapping-tube term in
  `gap-crux-fp.md`, line 62, is a guide. Its check distinguishes the dyadic
  threshold $1/5041$ from the SH threshold $1/1650$. The hits in `ROWS.md`,
  `gap-form-exercise.md`, `gap-seed-check-astra.md` and `prior/gap-fullread-2.md`
  trace these implications back to the same seed.
- **CITED.** On PRs 10114 and 10133,
  `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`,
  lines 106–149, gives the fundamental one-link multiplier $I_2/I_1$ and a positive
  one-step centered plaquette witness. We use the multiplier. The “cubic seed” in
  `checks/review_mixed_cap_chart_source_first_findings.md`, line 156, is a Gaussian
  moment price. The proper-cubic orbit and covariance notes on all five refs are
  different objects. The Walsh/staple search had no hits on the five refs.
- **CITED.** In this lane, row 754, Proposition CR, gives $2\beta$ for the absolute
  one-passage Ward update. Row 867 gives the quaternion staple conditional law.
  Rows 1930/1932 supply the cubic implication quoted below. The new test sums the
  link exactly *before* taking absolute values. The November 8 digest points to the
  one-step witness. The registry assigns TWO-PER and VIR-DOWN to moving-coupling
  transport. I found no other owner of the fixed-$1$ estimate or this method.
  [Row 754](gap-loop-eq-opus.md) · [Row 867](gap-sep-opus.md) ·
  [Prior digest](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the one-bond
  formula and recurrence in the outline, lines 2195–2239 (GL3–GL4). At lines 3712–3720
  they say “No spectral gap above the invariant subspace has been proved”.
  CA-III, Proposition 10.7:prop-clustering-mass-gap(b), *assumes* a positive gap to
  bound a reflected covariance. It supplies no cubic test. Bałaban's cited results
  concern the ultraviolet construction. The source pin supplied for the account is
  `31a47c543775`. [Outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2195-L2239) ·
  [Plateau](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L3712-L3720) ·
  [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L108223-L108267) · [Bałaban quotations](lit-balaban.md)

## Target

At Wilson coupling 1, find an integer $q\ge256$ and an even $n\ge4$ with
$q^4\log Z(n^4)-\log Z((qn)^4)\le(q-1)/81$.
The two terms use normalized Haar measure and periodic boundary conditions.
With $x_p=\operatorname{tr}U_p/2$, differentiation under the finite integral gives
$$
 \Phi_q'(n;\beta)=6(qn)^4\big(\langle x_p\rangle_{n,\beta}
                 -\langle x_p\rangle_{qn,\beta}\big),\qquad \Phi_q(n;0)=0 .
$$
The constant plaquette energy cancels exactly. Translation and axis symmetry allow
one fixed $p$ in each mean. These are expectations under each torus's own Wilson law.
Integrating the conditional mean $H_e x_p$ in either law gives its original mean.
The prefactor shows why a fixed error on a local mean cannot give the seed.

## What the checked consumers give

**CITED.** The fixed-coupling theorem is quoted through its conclusion.
[Row 1930, CubicSeed.lean, line 154](../ym4d-term/GapChain/CubicSeed.lean#L154)

```lean
theorem neutralPhysicalSeed_of_cubic (Γ : CubicPeriodSublattice) {β : ℝ} (hβ : 0 < β)
    {q n : ℕ} (hq : 256 ≤ q) (hn : 3 ≤ n) (hn2 : 2 ∣ n) (hside : Γ.side = 2 * (q * n))
    (h : cubicDefect β q n ≤ ((q : ℝ) - 1) / 81) : NeutralPhysicalSeed Γ β
```

1. **One cube at one coupling.** On side $s=2qn$ the proof gives the witness $u=n$.
   More generally, `NeutralPhysicalSeed` gives $u\ge3$, $512u\le s$, $\|T\|>0$,
   Peter–Weyl trace summability, and
   $\operatorname{Re}\operatorname{tr}_{PW}(P_0T^u)/\|T\|^u-1\le1/2$.
   The subtraction is the periodic vacuum in units of the top transfer value.
   For example, each nonvacuum neutral level counted in this trace has normalized
   value at most $2^{-1/u}$. When $4\mid s$ and $s\ge2^{70}$, the implemented
   Stage 4 theorem gives the Pfaffian seed at time $s/2$, strictly below $2^{-18}$
   after the same normalization and subtraction. The lower bound on $s$ is extra
   at a single coupling. [Definition](../lean/gapchain/GapChain/Stage0.lean#L86) ·
   [Finite transfer theorem](../lean/gapchain/GapChain/Stage4.lean#L1372)
2. **Fixed-coupling lattice gap from the cubic hypothesis.** The proof also gives the
   stronger *full* excited sum $\theta(n;(2qn)^3)\le1/2$ (CS). With $a=qn$ on this
   same spatial cube, submultiplication gives $\theta(a;(2a)^3)\le2^{-q}<1/1650$.
   The fixed-coupling consequence used in row 836 is then
   $m(H^3;\beta)\ge3/(50a)$ for every integer spatial side $H\ge64a$, in lattice units.
   This inference uses CS before the neutral projection. Row 836's own proof of a seed
   by star updates has a smaller range of couplings.
   [CS](../ym4d-term/GapChain/CubicDefect.lean#L112) ·
   [Trace product inequality](../lean/gapchain/GapChain/TheoremS.lean#L348) ·
   [Row 836, §5](gap-blockcrit-opus.md#L222) · [SH constants](gap-vmf-lip.md#L549)
3. **Continuum witnesses.** Rows 1930/1932 use a *fixed* positive even $n_0$ and
   $q\ge256$. The cubic inequality must hold infinitely often at
   $n=n_0L^{K_j}$ and $\beta=\mathrm{betaAt}(L,M,K_j,g_0)$ on the chosen witnesses.
   For admissible $L$ with the release inputs, the cube supplies `KappaSeedAlong`.
   Stage 3b gives `ExpClusters` and Stage 2 gives the semigroup gap on the centered
   fixed-observable OS space and a unique vacuum. The rate is
   $(2/\ell)\log(2^{18}/5041)$ with $\ell=2qn_0$. The fixed-observable export
   chooses $K,v,\nu,S,X_2,X_4$ before testing $n_0,q$.
   [Cubic chain](../ym4d-term/GapChain/CubicSeed.lean#L169) · [Check 1932](gap-term-repair-fable-check-astra62.md#L27)
4. **Purity has different quantifiers.** Row 1679 takes $\ell>0$, $1024\mid\ell$
   and an infinite set of passing calibrated cutoffs at its own $L,M,g_0$.
   It requires purity at least $457/625$ at time $s/512$ on every prescribed cube.
   It chooses witnesses inside that set and obtains the same form of gap and vacuum
   conclusion. Row 1681 checked faithfulness. Row 1691 reproduced the compiled
   consumer with `propext`, `Classical.choice` and `Quot.sound`. Row 1932 read the
   cubic extension against its author's separate kernel receipt. One fixed coupling
   supplies neither infinite-cutoff premise.
   [Purity test](../lean/gapchain/GapChain/PurIo.lean#L24) ·
   [Offset theorem](../lean/gapchain/GapChain/Offset.lean#L701) ·
   [Check 1681](lean-gap-chain-purio-check-opus.md#L62) · [Replay 1691](lean-gap-chain-purio-repro-opus.md#L163)

## Falsifier fixed before evaluation

**GUESSED method.** Compare the mean of a marked plaquette on the two covers.
Their difference is the derivative of the cubic defect, up to the known volume factor.
Integrate one link exactly under the full Wilson law. Expand the resulting conditional
mean in products of normalized closed Wilson traces. Remove the constant and collect
equal terms before taking absolute values. Try to contract the remaining coefficient
mass each time the support grows toward a wrap. This uses the neutral plaquette itself.
The new question is whether the *exact* link integral, including all six staples and
the best mixture of the four choices of link, can give this contraction.

**Decision.** Fix a plaquette $p$ and let $H_e$ integrate its edge $e$ conditional on
all other links. On central link assignments $U_b=s_b I$, expand
$\sum_{e\in\partial p}w_e H_e(\operatorname{tr}U_p/2)$ in the characters
$\prod_{b\in B}s_b$. Let $K_N(\beta)$ be the minimum over constant convex weights
$w_e$ of the sum of absolute coefficients with $B\ne\varnothing$ on the periodic
$N^4$ lattice. Fourier characters here are functions of the actual links.
A relation among plaquette signs must be applied before taking absolute values.
Every product of normalized Wilson traces restricts to one character, so this is
a necessary test for a strict absolute contraction of the marked observable.
The target uses a difference of *normalized* means. Any constant in the update cancels.

Use $N=2$, the first period with four distinct links around a plaquette.
At $N=1$ the plaquette is a commutator and the linear six-staple integral does not apply.
Also check $N=4$, the first admissible side in the named inequality, to test whether
a period-two coincidence affects the coefficient sum. Use the same test and
weights at $\beta=1/2,4/5,1$. A pass means $K_N(\beta)<1$.
The test must pass at $1/2$. If $K_2(1)\ge1$, stop the method and locate its
endpoint on $[0,1]$. Equality kills strict contraction. If it passes, the
unrestricted group coefficients and propagation through larger loops still need proof.

## The exact local calculation

**PROVED by hand.** Write $b_f=\prod_{l\in\partial f}s_l$ for the central sign of a face.
Put $R(t)=I_2(t)/I_1(t)$ for $t>0$, extend it by oddness, and put $R(0)=0$.
At a central exterior the six staples at $e$ have signs $s_e b_f$.
The full conditional Wilson density for the new link $V$ is proportional to
$\exp(\beta s_e\sum_{f\ni e}b_f\,\operatorname{tr}V/2)$ with normalized Haar measure.
Its mean half-trace is $R$ at that argument. The other three links of $p$ contribute
$s_e b_p$. Thus
$$
 H_e x_p=b_p R\!\left(\beta\sum_{f\ni e}b_f\right),\qquad x_p=\tfrac12\operatorname{tr}U_p .
$$
The displayed $s_e$ is a reference sign. It cancels in the conditional mean.
This is the exact continuous-group integral at the specified exteriors. The marked
spatial plaquette is invariant under gauge transformations and flat electric center
twists. It therefore tests a neutral observable.

Treat the six face signs as independent for a moment. Number the marked face zero.
Put $A=R(2\beta)$, $B=R(4\beta)$, $C=R(6\beta)$.
In $R(\beta\sum_{i=0}^5 s_i)$ all even Walsh coefficients vanish.
The coefficients at levels $1,3,5$, respectively, are
$$
 a=(C+4B+5A)/32,\qquad b=(C-3A)/32,\qquad c=(C-4B+5A)/32.
$$
For a set of size $j$, count configurations with zero, one or two minus signs.
Their signed counts are the first three coefficients of $(1-z)^j(1+z)^{6-j}$.
Opposite configurations contribute equally. The middle level has $R(0)=0$.
Multiplication by $s_0$ sends exactly one singleton to the constant.
The other five survive, as do all twenty triples and six quintuples.

**PROVED by hand.** On every even torus $N\ge2$, every choice of convex weights has the
same nonconstant coefficient norm,
$$
 K_N(\beta)=5|a|+20|b|+6|c|.                                           \tag{1}
$$
For the upper bound, substituting link products for independent face signs only
collects coefficients. Convex averaging cannot increase this bound.
For the reverse inequality take $p$ at the origin in plane $12$.
Realize independent signs $u,v,h_{3+},h_{3-},h_{4+},h_{4-}$ as follows.
Repeat a pattern of period two in coordinates $x,y$ along axes 1 and 2.

* On 1-links use sign 1 for $y$ even. For $y$ odd use $u$ at even $x$ and $v$ at odd $x$.
* On 2-links use sign $uv$ when $x,y$ are both odd, and 1 elsewhere.
  These first two link fields are independent of coordinates 3 and 4.
* For $j=3,4$ the $j$-link at height $x_j=0$ has sign $h_{j+}^{(x+y)\bmod2}$.
  At height $N-1$ use $h_{j-}^{(x+y)\bmod2}$. Use 1 at other heights.

The in-plane face at $(x,y)$ has sign $u$ at even $x+y$ and $v$ at odd $x+y$.
At each of the four edges of $p$, the six face signs are exactly the six independent
signs above, with $u$ on $p$. Even periodicity ensures the transverse parity flips
at every edge. This includes $N=2$, where the positive and negative transverse
links have different base sites. All four updates restrict to the *same* function.
The assignment is a group homomorphism on signs. Restriction sends each character
to a character and each constant to a constant. Its nonconstant norm can only fall.
On the six signs that norm is the right side of (1). This proves equality
and accounts for all periodic face relations.

Every normalized fundamental Wilson word, and every product of such words, restricts
to one link character. Hence (1) is a lower bound on the nonconstant absolute coefficient
cost of *any* such exact local expansion on $SU(2)$. An absolutely summable expansion
is continuous. Equality almost everywhere for the finite Wilson law therefore suffices,
since that law has full support. The argument also allows any constant vacuum subtraction.

## Decision at the three couplings

For $t>0$, $R(t)/t$ is decreasing and convex **as a function of $t^2$**.
The proof is below. It gives $b\le0$. Since
$4=(5/8)\cdot1+(3/8)\cdot9$, convexity gives $c\ge0$. Thus the *exact*
value on both test tori is
$$
 K(\beta)=\{115R(2\beta)-4R(4\beta)-9R(6\beta)\}/32 .                 \tag{2}
$$
The following bounds decide the test by hand. For $t>0$ use $0<R(t)<1$ and
$$
 \frac{6t}{24+t^2}\le R(t)\le
 \frac{t(48+t^2)}{12(16+t^2)},\qquad R(t)\le t/4.                    \tag{3}
$$
These follow by applying the positive Bessel recurrence (GL4) twice.

| Coupling | Hand bound on $K_2=K_4$ | Decision |
|---|---|---|
| $1/2$ | $K<115/128$, using $R(1)\le1/4$ | Pass |
| $4/5$ | $K>647/640$ | Fail |
| $1$ | $K>127/112$ | Fail |

At $4/5$, (3) gives $R(8/5)\ge30/83$, $R(16/5)<3/5$, $R(24/5)<3/4$.
Since $115(30/83)>83/2$, the numerator of (2) exceeds
$83/2-12/5-27/4=647/20$. At 1, $R(2)\ge3/7$ and both subtracted ratios
are below 1. Thus $32K>345/7-13$. The same lower bound holds for every
$\beta\ge1$, since $R$ increases. This kills the marked-plaquette update
even after the common constant cancels. The volume dependence of each Wilson
mean, including the transfer vacuum, still enters the physical defect.

## Where strict contraction ends

**PROVED by hand.** Put $F_j(z)=I_{j+1}(\sqrt z)/(\sqrt z\,I_j(\sqrt z))$
for $j\ge1$, with its limiting value at zero. GL4 gives
$$
 F_j(z)=\frac{1}{2(j+1)+zF_{j+1}(z)},\qquad 0<F_j(z)\le\frac1{2(j+1)} .
$$
Each $F_j$ is decreasing in the weak sense and convex on $[0,\infty)$.
Here is a proof of the two signs used in (2). Truncate the recurrence by setting a
distant tail to zero. Each resulting function has the form
$d+\sum_i b_i/(z+a_i)$, with $d\ge0$, $a_i,b_i>0$.
Indeed, if $f$ has this form, $h(x)=c+xf(x)$ for $c>0$ has derivative
$d+\sum_i b_i a_i/(x+a_i)^2$. Its poles have negative residues.
There is one negative zero between each pair of poles and one between the last
pole and zero. There is one more to the left of all poles exactly when $d>0$.
These exhaust the numerator degree. Thus $1/h$ has positive residues and a
nonnegative constant at infinity. A constant $f$, including zero, gives the same
claim directly. This proves the form by induction.

The truncated functions are nonincreasing in $z$ and convex. At fixed $z$ the
backward error satisfies
$|F_j-\widetilde F_j|\le z|F_{j+1}-\widetilde F_{j+1}|/[2(j+1)]^2$.
The product tends to zero as the tail moves out. The pointwise limit preserves
both properties. Applying them to $R(t)=t F_1(t^2)$ proves the signs in (2).

For strict increase of (2) through $\beta=1$, let $X$ be the first coordinate
of Haar measure on $S^3$ and $Z_1(t)=\mathbb E e^{tX}$. Then $R=(\log Z_1)'$.
This follows from $Z_1(t)=2I_1(t)/t$ and the power series in GL3.
$R'$ is the tilted variance. Monotonicity of $F_1$ gives $R'(t)\le F_1(0)=1/4$.
For independent copies $X,Y$, simultaneous sign reversal gives
$$
 Z_1(t)^2 R'(t)=\tfrac12\mathbb E[(X-Y)^2\cosh(t(X+Y))]\ge1/4 .
$$
For $0\le t\le2$, the series for $Z_1(t)$ is bounded termwise by
$\sum_{k\ge0}1/[k!(k+1)!]\le1+1/2+2/12=5/3$.
The ratio after the second-order term in this last sum is at most $1/2$.
So $R'(t)\ge9/100$ on this interval. With $t=2\beta$ the derivative of
$32 K(t/2)$ is at least $115(9/100)-(8+27)/4>0$.
Together with $K(0)=0$ and the bound for all $\beta\ge1$, this proves that
the test passes exactly for $0\le\beta<\beta_*$, where $\beta_*$ is the unique
positive solution of
$$
 115R(2\beta_*)-4R(4\beta_*)-9R(6\beta_*)=32.                          \tag{4}
$$
Equality at the supremum fails the strict test. A hand bracket is
$3/4<\beta_*<4/5$. For the lower endpoint, (3) bounds the numerator of (2) by
$115(201/584)-4(6/11)-9(36/59)<32$.
Among the three prescribed couplings the largest pass is $1/2$.

### Full-group control at $1/2$

**PROVED by hand.** The first plaquette update also passes at $1/2$ on unrestricted
$SU(2)$ links. Orient the six unit-quaternion staples $S_i$ in the same direction,
with $S_0$ from $p$. Each $v_{ij}=\tfrac12\operatorname{tr}(S_i^*S_j)$ is a closed
Wilson word. The conditional mean aligns with $\sum_i S_i$ by Haar invariance. Thus
$$
 H_e x_p=\tfrac12(1+\sum_{j>0}v_{0j})F_1(3/2+w),\qquad
 w=\tfrac12\sum_{i<j}v_{ij}.
$$
The absolute coefficient sums in these two factors, before $F_1$ is applied,
are $3$ for the prefactor and $15/2$ for $w$.

Write $f$ for a finite truncation of $F_1$ as above, with at least one backward step.
On $[-7,0]$ every denominator stays positive. Backward induction bounds the tails
of orders $j\ge3$ by $1/6$, the order-two tail by $1/4$, and $f$ by 1.
At $-6$ the order-two tail is at most $1/5$, so $f(-6)\le5/14$.
At $3/2$ it is at most $1/6$, so $f(3/2)\ge4/17$.
All poles of $f$ lie to the left of $-7$. Its positive partial fractions show
that the absolute Taylor sum around $3/2$ at radius $r\le17/2$ is $f(3/2-r)$.
At $r=15/2$ the expanded update therefore has nonconstant coefficient sum at most
$$
 3 f(-6)-\tfrac12 f(3/2)\le 15/14-2/17=227/238<1 .
$$
The removed term is the constant from the two constant factors. The estimate
passes to $F_1$. Indeed the sums at radius $17/2$ are uniformly bounded by 1
for $f$, so their tails beyond degree $m$ at radius $15/2$ are bounded by
$(15/17)^{m+1}$. Take a diagonal subsequence of the bounded Taylor coefficients.
The uniform tail bound and pointwise convergence identify its series with $F_1$
on the physical interval and preserve the estimate. This checks the first update
at the control coupling. Later updates are outside this control.

## Arithmetic and scope

The exact-rational script collected link characters on each torus. It enclosed the
Haar mean from the positive series for $Z_1$ and $Z_1'$. It also used GL4 to enclose
(2) directly. Both calculations put $K$ between the following consecutive millionths.

| $\beta$ | Lower numerator | Upper numerator |
|---|---:|---:|
| $1/2$ | 649326 | 649327 |
| $4/5$ | 1032163 | 1032164 |
| $1$ | 1259779 | 1259780 |

The script locates the root of (4) between $773430/10^6$ and $773431/10^6$.
These finer digits are supplied for replay. Equations (1)–(4), the three pass/fail
decisions and the hand bracket use the written proofs. For the series enclosure,
write $a_k=(t^2/4)^k/[k!(k+1)!]$. Then
$Z_1'= (t/2)\sum_k a_k/(k+2)$. After order $m=16$, the mass tail is at most
$a_m r/(1-r)$ with $r=t^2/[4(m+1)(m+2)]<1$. The derivative tail costs at most
$t/[2(m+3)]$ times that bound. [Exact script](../ym4d-seed1/plaquette_test.py) · [Scalar output](../ym4d-seed1/results.txt)

The Init-only Lean file specifies five closed arithmetic theorems. They test the
three displayed intervals and the two endpoint signs by integer cross multiplication.
Its continued fraction starts at order twelve with GL4's bounds. It uses
`decide +kernel`. Its intended trusted base is the Lean 4.36.0 kernel and Init.
The analytic identities, torus sign construction and Wilson inequality are outside
those five statements. Lean 4.36.0 was unavailable on this laptop, so the kernel
replay and axiom printouts are pending. The Python run took under one second with
one numerical thread. The sandbox declined a priority change for the initial run.
The saved run used normal priority. [Lean source](../ym4d-seed1/PlaquetteBounds.lean)

**ARGUED scope.** The failure occurs when the proof bounds a *marked* conditional
plaquette by the absolute coefficients of its nonconstant loop words, in one
update. The norm of the input word is one. The exact lower bound on the output
exceeds one at the requested coupling. This leaves open cancellations after
spatial averaging, between successive updates, and between the two Wilson laws.
A passing local test would still require control of the other loop words and of
winding. No witness $(q,n)$ and no lower bound violating the target were obtained.

**CITED yardstick.** Rows 2016/2017 reach $123/250$ on the wide family and $1/2$
with two planar periods at least 14. Rows 2096/2097, checked in 2099/2101, bound
electric components on one cut at $4/5$. The present $2^4$ control at $1/2$
comes from (3). The weak endpoint is existential, $y_F>2^{2800}$ (1464/1467).
There is still no gap lemma inside the band. The binding neutral-spectator example
in 0b S2 allows a positive cubic defect at zero wall response. The calculation
here uses the Wilson plaquette law directly. This is an author result for row 2108.
It has had no cross-provider check and grants no status.
[Strong endpoint](gap-crux-carbon3-check-a-astra62.md#L513) ·
[Band ledger](gap-band-ledger-opus.md#L136) · [Neutral spectator](gap-crux-skeleton-combined.md#L153)

RESULT: The kill rule stops this method at beta = 1 on the smallest torus. The named cubic inequality at beta = 1 remains unproved and unrefuted. The strict local test has supremum given by (4), between 3/4 and 4/5. Its largest passing prescribed coupling is 1/2.
