# Repo search

At `e299763f7`, the target-specific prior digest was absent. The first
search on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and
`pr/10141` found no Markdown or TeX hit for the target filenames,
“fixed-side two-cutoff”, “adjoint pressure comparison”, “adjoint partition
defect” or “exit-to-CUB”. The local starting points are FINISH rows 1930,
2032, 2061, 2065, 2070, 2075, 2079 and 2081.

The five refs, in the order above, were `8b11ae2bb`, `f76f6c649`,
`89faef229`, `1e70c7211` and `c73ad7b17`. Follow-ups used pressure
excess, Mack–Petkova, conditional staples, winding holonomies, positive
type and periodic Gaussian pressure. The relevant hits were as follows.

- On main, `research/mass-gap/library/gap-phys-seed.md` (Z3) bounds
  the cubic excess by $1024(5041s)^{2^i}/5041$ above a thermal seed
  $s<1/5041$. BASE-Phi there asks for a spacing-uniform defect at
  one physical side. The present estimate starts at a side in lattice units.
  [Z3](gap-phys-seed.md#L281)
- On main, `research/mass-gap/library/gap-transfer.md` and its check
  put the ordered product of temporal links in the closing gauge rotation,
  with $Z=\operatorname{Tr}(T^rP)$. This supplies the representation
  for the four winding constraints below. The Mack–Petkova hits give the
  conditional sign representation on one adjoint field.
  [Transfer](gap-transfer.md#L138) · [Centre split](gap-crux-restate.md#L288)
- On PRs 10114 and 10133, `CODEX_REVIEW_OSLEAF.md` F4, line 65, in the
  `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` directory
  proves conditional independence for direction-one links based on the
  even sublattice and finds clover coefficient $2f(x)+O_f(a)$.
  We use that independence in (9). `CODEX_REVIEW_LARGE.md`, line 181,
  writes an effective one-link conditional as a mixture with $\|M\|\le1$,
  compared with staple norm at most six for the bare law used here.
- Inside this checkout rows 1145/1146 give $\det(J^*d_1^*d_1J)=P_r^2/r^4$
  and $\log P_r=c_\Delta r^4+2\log r+O(1)$. Rows 2032/2034 give the
  ordered fixed-box Wilson saddle. Row 2065 gives the four-coordinate
  pressure interpolation used below. Row 2070 replaces full Wilson
  masses by finite adjoint sums and period tests. Row 2075 reaches
  $m\ge h^5a_K$ by cutting spatial boxes. Row 2061 bounds the running
  coupling at fixed stops. It leaves the vacuum mass undetermined.
  Rows 2079 and 2081 require an estimate at a fixed physical radius on
  later cutoffs. Searches for a joint winding cap, a growing periodic
  Gaussian cube and the $3/14$ pressure power found no matching proof.
  [Determinant](gap-solve2-astra62.md#L54) · [Interpolation](gap-uvrate-astra62.md#L637) · [Scale lock](gap-scalelock-astra62.md#L65)
  · [Row 2075](gap-adjoint-astra62.md#L289) · [Row 2081](gap-pressure-level-astra62.md#L663)
- The five-ref search for translated winding caps and near-commuting
  holonomies returned no hit. Local notes use the Haar geometry of
  quaternion axes and count near-commuting winding frames. Row 1145
  bounds the joint winding density by $(1\pm\eta)^4$ on long straight
  circuits. These facts enter the commutator estimate and its
  fixed-side limitation below.
  [Axis geometry](gap-mech-selective-fact-astra62.md#L60) ·
  [Winding masks](gap-newmath-astra62-max-check-opus.md#L100) ·
  [Long-circuit estimate](gap-solve2-astra62.md#L33)

The November 8 inventory, §13, treats equality of a signed vacuum entry
under healing. The registry assigns CA-III's local two-run remainders.
Neither supplies the independently integrated four masses here. The
fixed-coupling decrement and CUB seed belong to row 2191.
[Prior search](prior/repo-search-2026-11-08.md#L423) · [Registry](open-registry.md)

## Scope of the published work

Ethan Sussman and Levent Alpoge wrote the outline and complete account
with Claude and Codex. Tadeusz Bałaban's CMP 122b Theorem 1 controls a
single weak run whose running couplings stay in $(0,\gamma]$. Jonathan
Dimock's work is part of the
background of the multiscale construction. The periodic transfer is GL3/GL8
in the outline. ET8 starts “Suppose the vacuum constant has the form”.
ET9–ET10 estimate its wrapping tail with common nonwrapping companions.
E3 requires summable **marked** comparisons at matched coupling. CA-III
labels its local field-independent two-run remainder “Proof outstanding”,
and CA-II gives the same status to live-component removal. The outline's
holonomy image bounds at lines 9558–9566 and 12739–12751 assume a flat
connection and commuting deck transformations. Here the windings are
random under the interacting Wilson integral.
[Outline index](sa-index/chunk-24.md#L118) · [Obligations](sa-index/obligations.md#L1359)
· [E2–E4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L4207-L4248)
· [ET8–ET10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26875-L26932)
· [Flat-holonomy scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L12739-L12751)
· [Bałaban quotation](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4240)
· [Quoted statements and hypotheses](lit-balaban.md#L147)
· [CA-II](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L105368-L105386)
· [CA-III](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L43702-L43732)

## Question and falsifier criteria

Row 2193 asks whether the change in the periodic adjoint pressure obeys
(J) at the calibrated roots, down to the smallest admitted terminal sides.
First check the
normalization and the window against the exact definitions of the two
partition functions. Test the leading cutoff dependence on the same
periodic boxes and take the compact U(1) twin with that normalization.
A surviving term larger than the proposed budget in the actual SU(2)
quantity refutes (J). Such a term in a comparison model tests only that
method. A bound on an unsigned contribution is sufficient only if it fits
the budget. Then try to bound the signed change, as read by the exit
argument. Record the first uncontrolled term and its value if the
estimate fails. This is research text.

## The fixed-box test

The fixed-box saddle is an immediate test of using the same bare coupling
on both meshes. Its SU(2) scalar includes
`(Q-1)[(3/2) log b + log log b]`. This cancels at equal couplings.
At the two release roots the scalar has a difference. Its sum over
cutoffs diverges since the roots tend to infinity. The U(1) normal
Gaussian has the first term and lacks the second. This falsifies the
unmodified saddle substitution as a proof of (J). The saddle expansion
is ordered and the test gives no Wilson counterexample.
[Cubic saddle and its normalization](gap-step1-cub-astra62.md#L139)

The diagnostic can be made on the interval from $K$ to $K^2$. The
calibration $b_K/(K\log L)\to11/(3\pi^2)$ gives
$\log b_{K^2}/\log b_K\to2$. Subtract the common term
$\tfrac32(Q-1)\log(b_{K^2}/b_K)$ from the change of the two *ordered
saddle expressions*. Their remaining changes tend to $(Q-1)\log2$ for
SU(2) and zero for U(1). The finite-volume determinant shape has a
limit on cubes. Summing (J) and the adjoint comparison (7) on a fixed admitted
side from $K$ to $K^2$ would make the change in the *actual* contrast
tend to zero, since $\sum_{k\ge K} L^{-2(k-k_T)}\to0$. Thus the missing
remainder would have to cancel even the nonabelian term. No interchange
of the large-$b$ and large-side limits is justified by the ordered
expansion. The analogous rectangular remainder issue was identified
in the earlier APR test. [Fixed-box saddle](gap-step1-cub-astra62.md#L139)
· [APR test](gap-step1-uniform-astra62.md#L159)
· [Root calibration](sa-ym4-lean-trajectory-check-astra62.md#L32)

## A subrange of (J) at the actual roots

Fix the release witnesses, $L,k_T,g_0$ and $q\ge2$ of the named rows.
Set $Q=q^4$, $h=L^{K-k_T}$, $b_K=\mathrm{betaAt}(L,M,K,g_0)$,
$a_K=\max_{i=0,1} b_{K+i}^{-3/16}$, and put

$$
 d(b)=b^{-3/14}(\log b)^{17/14},\qquad
 d_K=\max_{i=0,1}d(b_{K+i}).
$$

Use row 2070's common cubature for the pair $K,K+1$. Write
$\mathcal P^{[K]}_{b,H}(m)=Q\log\mathcal Z^{[K]}_{b,mH}
-\log\mathcal Z^{[K]}_{b,qmH}$, with each torus summing its own adjoint
backgrounds and testing its periods. The change is
$\Delta\mathcal P^{[K]}=\mathcal P^{[K]}_{b_{K+1},Lh}
-\mathcal P^{[K]}_{b_K,h}$.
[Adjoint sums](gap-onecell-astra62.md#L609)

For all sufficiently late $K$, every integer $m$ with admitted length
$mL^{-k_T}$ in the following interval satisfies the original inequality
for the full, separately integrated adjoint sums.

$$
 h^5d_K\le m<h^5a_K
 \quad\Longrightarrow\quad
 |\Delta\mathcal P^{[K]}(m)|\le Q C_{\rm ad}m^4h^{-2},\qquad
 C_{\rm ad}=2^{35}L^3+\tfrac72(1+L^{-32}).                         \tag{3}
$$

In fact $d_K/a_K\to0$, by
$d(b)/b^{-3/16}=b^{-3/112}(\log b)^{17/14}\to0$ at both roots.
Thus the lower end moves by an unbounded factor relative to the
previous $h^5a_K$ cutoff. The tail threshold may depend on the fixed
witnesses and the determinant shape constant. The constant in (3) is
also below the one in row 2075 (G).
[Original (J) and older range](gap-adjoint-astra62.md#L289)

Here is a finite-coupling estimate underlying (3). Let $F_b(r)$ be the
full periodic SU(2) Wilson log mass with Haar probability and action
$b\sum_p(1-\operatorname{tr}(U_p)/2)$. For $V=r^4$, $D=3(V-1)$,
$P_r=\det{}'\Delta_r$ and $h_0=1/(2\pi^2)$ put

$$
 G_b(r)= h_0^D(2\pi/b)^{3D/2}\,V^{3/2}P_r^{-3}.
$$

Then

$$
 -7\log b\le F_b(r)-\log G_b(r)\le-\tfrac9{16}\log b,\qquad
 b\ge 2^{256},\quad 4\le r\le2^{-7}(b/\log b)^{1/14}.             \tag{4}
$$

In particular (4) holds on the $512^4$ and $1024^4$ periodic tori at
$b=2^{256}$. This is an estimate for the interacting integral, with all
four winding holonomies integrated. To obtain it, cyclic transfer and
a positive convolution give simultaneous winding caps of probability at
least $|B_{\rho/2}|^4$, uniformly in $b,r$. One-plaquette exponential
tails then allow a tree gauge with small logarithms on the whole
intermediate cube. There are at most $12r^3$ plaquettes incident to a
wrapping edge. Keeping this count in the nonlinear action error yields
the exponent $1/14$. For the signed upper bound, the first two winding
holonomies obey $|1-[H_1,H_2]|\le r^2\delta$ on the small-plaquette
event, with $\delta=16\sqrt{\log b/b}$. Positive transfer maximizes
the joint smoothed probability of translated caps at the identity.
A tube $|1-[g_1,g_2]|\le\epsilon$ has product-Haar volume at most
$\epsilon^2$. Averaging the translated tests on it improves the
probability of pinning four windings by a factor of at least
$b/(2^{24}r^4\log b)$ relative to the four Haar caps, even with the
plaquette restriction. The anchor integrals in the upper mass retain
those same four Haar caps. The anchored linear curl determinant is the
one computed in row 1145. The ordered saddle gives a factor proportional
to $b^{-3}\log b$ at each fixed side. Estimate (4) gives one pair of
bounds simultaneously on the growing cubes.
[Both bounds in (4)](../ym4d-weak-j/PeriodicCube.md)

### From two intermediate cubes to arbitrary larger cubes

Write $p(n_1,n_2,n_3,n_4)=\log Z/\prod_i n_i$ for rectangular
periodic pressure at one bare $b$. In a direction of length $t$ and
transverse volume $V_\perp$, normalized trace gives

$$
 p(t)=\frac{\log\lambda_0}{V_\perp}
       +\frac{1}{tV_\perp}\log\sum_j(\lambda_j/\lambda_0)^t ,
$$

where the largest invariant transfer eigenvalue is $\lambda_0>0$.
The second logarithm is nonnegative and decreasing. Thus for integers
$t\ge s\ge 3$,

$$
 p(\infty)\le p(t)\le(1-s/t)p(\infty)+(s/t)p(s).
$$

Pressure decreases separately in each length and is bounded below by
$-12b$ since there are six faces per site and $a_p\le2$. The iterated
infinite-length limits commute by monotonicity. Write $f_b$ for the
infimum and $p_b(s)$ for the cubic pressure. Interpolating successively
in the four coordinates bounds $p_b(t)$ by a convex combination of
rectangles with lengths $s$ or $\infty$. The all-infinite term is $f_b$
and every other term is at most $p_b(s)$. Hence

$$
 0\le p_b(t)-f_b\le[1-(1-s/t)^4]\,[p_b(s)-f_b].
$$

At $t=2s$ this gives
$s^4[p_b(s)-f_b]\le16F_b(s)-F_b(2s)$. Since pressure decreases in
every coordinate, for all $q\ge2$ and $t\ge s$ it follows that

$$
 \begin{aligned}
 0&\le F_b(t)-t^4 f_b
       \le4(t/s)^3[16F_b(s)-F_b(2s)],\\
 0&\le QF_b(t)-F_b(qt)\le Q[F_b(t)-t^4 f_b].
 \end{aligned}                                                     \tag{5}
$$

This rederives the pressure interpolation used in row 2065 directly
from the positive periodic transfer. [Row 2065](gap-uvrate-astra62.md#L637)

Take $s=\lfloor2^{-8}(b/\log b)^{1/14}\rfloor$. For $b\ge 2^{256}$
both $s$ and $2s$ obey (4). The argument of the floor is at least
four, so $s\ge3\cdot2^{-10}(b/\log b)^{1/14}$.
For the Brillouin-zone mean $c_\Delta$ of the log scalar symbol set
$C_\Delta=\sup_{r\ge4}|\log P_r-c_\Delta r^4-2\log r|$. This is finite
by the checked periodic determinant asymptotic. The factor $V^{3/2}$
in $G_b$ cancels $3(2\log r)$ exactly. With
$g_b=3\log h_0+\tfrac92\log(2\pi/b)$, one has
$|g_b|\le6\log b$. Write $e_r=\log P_r-c_\Delta r^4-2\log r$.
The Gaussian contribution to $16F_b(s)-F_b(2s)$ is
$-15g_b-48e_s+3e_{2s}$. The upper mass error on the smaller cube and
lower error on the larger cube in (4) add at most
$[16(-9/16)+7]\log b=-2\log b$. Thus for $\log b\ge C_\Delta$ the
doubling defect is at most $139\log b$. Equation (5) gives

$$
 0\le Q F_b(t)-F_b(qt)\le 2^{35}Q\,t^3d(b)\qquad(t\ge s).           \tag{6}
$$

Here $4\cdot139(2^{10}/3)^3<2^{35}$ since $556<27\cdot32$. Equation (6) concerns
the true SU(2) mass and is uniform in the large side and $q$.
[Determinant shape](gap-solve2-check-opus.md#L365)

At the adjacent bare roots use $t=mh$ and $t=Lmh$ respectively.
The calibrated slope implies $h/s(b_{K+i})\to\infty$. Both raw
contrasts $\Phi_K(m)=QF_{b_K}(mh)-F_{b_K}(qmh)$ and
$\Phi_{K+1}(m)$ are nonnegative. Their absolute difference is bounded
by the larger upper bound, namely $2^{35}QL^3m^3h^3d_K$. On the
interval in (3) this is at most $2^{35}QL^3m^4h^{-2}$.
For the actual row-2070 adjoint sums the conversion at these four
volumes is

$$
 \left|(\Phi_{K+1}-\Phi_K)(m)-\Delta\mathcal P^{[K]}(m)\right|
 \le \tfrac72(1+L^{-32})Qm^4h^{-32}.                              \tag{7}
$$

The common sign-rank term at either mesh is $3(Q-1)\log2$ and cancels.
The derivation in the companion note verifies the quadrature on both
meshes, bounds the discarded backgrounds under their own measures,
and keeps the six periods in the sign gas. Combining (6) and (7) gives
(3). [Derivation of (7)](../ym4d-weak-j/AdjointComparison.md)

## What the exit reads

In row 2079 take $q=L^3$ and set $p_K(v)=F_{b_K}(vh)/v^4$ in terminal-cell units. Let
$R_K(u)\ge q^2u$ be its reference side. After one exit at
$n_*=m_*L^{-k_T}$, its proof freezes $u=qm_*$ and tests
$Y_K(u)=(qu)^4[p_K(qu)-p_K(R_K(u))]$ on later witnesses.
Indeed, just by the pressure monotonicity proved above,

$$
 \Phi_K(qu)=Q(qu)^4[p_K(qu)-p_K(q^2u)]\le QY_K(u).                 \tag{8}
$$

Consequently $Y_K(u)\le(q-1)/(81Q)$ on infinitely many of
these witnesses supplies the required defect at $n_0=q^2n_*$. This
checks where a bound would be read. Row 2079 obtains its later
outer-side bound conditionally from (10). Equation (3) does not
reach that test. In fact $h^5d_K/h^\gamma\to\infty$ for every
$\gamma<1/2$ by the calibrated slope, whereas its first exit requires
$u\le h^\gamma$ and the later physical $u$ is fixed. Even the
unsubtracted bound (6) on $\Phi_K(qu)$ grows as $h^3d_K$ there.
[Theorem CUB](gap-term-repair-fable.md#L75) · [One-exit passage](gap-uvfix-astra62.md)
· [Fixed-side readout](gap-pressure-level-astra62.md#L663)

There is no seed or (W) in the hypotheses of (3)–(6). The information
in a cutoff *difference* is distinct even at the level of positive
periodic transfers. As an elementary check, a nearest-neighbor model
with two labels and each bond enforcing equality has $Z=2$ on every
connected periodic cube at either cutoff. Every change of its cubic
contrast is zero, while the contrast is $(Q-1)\log2>(q-1)/81$. This
example separates the two statements for transfer data. It makes no
inference about the truth of the Wilson seed.

## Compact U(1) with the same normalization

Use Haar probability $d\theta/(2\pi)$ and $a_p=1-\cos\theta_p$ on
the same tori at the same bare $b$. The winding-cap insertion and
the independent large and small cubes are exactly the operations
used above. The transfer multipliers divided by their trivial one
are $I_{|j|}(b)/I_0(b)$, increasing in $b$ by the same successive
ratio argument. The one-plaquette halving costs at most two. For
$0\le\theta\le\pi$ one has $(1-\cos\theta)/2\ge1-\cos(\theta/2)$
and the integral after changing angle is bounded by twice the full
one. Thus the chord tail with the same $\delta=16\sqrt{\log b/b}$
and the four winding caps of radius $b^{-1/2}$ again cost
$O(\log b)$ in the logarithm. Haar probability of a small U(1)
geodesic cap of radius $v$ is $v/\pi$.

For U(1) multiply every wrapping edge in axis $i$ by a fixed phase
$z_i$. This preserves each plaquette and Haar measure, and multiplies
$H_i$ by $z_i$ without changing the other windings. Their joint law
is exactly product Haar at every $b,r$. The SU(2) gain in the ratio
of joint cap probability to four Haar volumes has value one in this
twin before restriction, and at most one after restriction. The
commutator tube has full abelian Haar volume.

In fact this twin allows $4\le r\le2^{-7}(b/\log b)^{1/4}$.
The tree swaps give $|X_e|\le16r^2\delta\le2^{-6}$, so a signed
plaquette sum does not cross the principal cut. On the Wilson event
$|1-e^{i(d_1X)_p}|\le\delta$ it follows that $|(d_1X)_p|\le2\delta$.
On the Gaussian event use $|(d_1X)_p|\le\delta$. The action error
in either integral is at most a constant times
$b r^4\delta^4\le C\log b$ by Taylor's inequality.
The Euclidean Haar Jacobian is constant. The same anchored Gaussian
integration now gives
$G^\circ_b(r)=(2\pi)^{-D}(2\pi/b)^{D/2}\sqrt V/P_r$
with $D=3(V-1)$. In fact $Z^\circ_b(r)/G^\circ_b(r)\ge1/2$.
The seam symmetry lets us fix all four anchor angles to zero at unit
cost in the integral. At least half the anchored Gaussian mass has
all curls at most $\delta$, using variance at most $1/b$ per face
and the same Gaussian tail bound. These fields are in the injective
chart, where the constant Haar Jacobian and $1-\cos x\le x^2/2$
give the stated lower bound. Thus the signed upper suppression
$Z_b/G_b\le b^{-9/16}$ in (4) is specific to SU(2) in this test.
In the determinant the factor
$\sqrt V=r^2$ cancels the $2\log r$ term. Using (5) at
$s=\lfloor2^{-8}(b/\log b)^{1/4}\rfloor$ therefore gives the
upper bound $C Q t^3 b^{-3/4}(\log b)^{7/4}$ for the abelian
cubic defect at $t\ge s$ and $b$ large. Thus the unsigned surface
estimate also improves in the abelian theory. The measured selective
effect is the signed mass suppression on the intermediate cubes.

## Why the single-chart proof stops

There is a quantitative obstruction to imposing the sufficient chart
test $16n^2\max_p|1-U_p|\le1$ on the actual torus $n=mh$.
Choose direction-one links at vertices all of whose coordinates
belong to $\{0,2,\ldots,2\lfloor n/2\rfloor-2\}$. There are
$M_n=\lfloor n/2\rfloor^4$ such links. No plaquette contains two of
them. Condition on all other links. The selected links are then
independent, each with a density proportional to
$\exp(c\operatorname{Re}(gU))$ for some $g\in\mathrm{SU}(2)$ and
$0\le c\le6b$, by adding the six quaternion staples. At its maximum
the relative integrand on a geodesic ball of radius $(1+c)^{-1/2}$
is at least $e^{-1/2}$ using $1-\cos t\le t^2/2$. The Haar cap
bound in the periodic proof gives a conditional density supremum
at most $2^6(1+6b)^{3/2}$. Use the $(1,2)$-plaquette starting at
each selected vertex. Its chord cap of radius $t\le1$ has Haar
volume at most $(2t)^3$, since its angle is at most $2t$.
The product bound gives the following for the actual Wilson measure:

$$
 \Pr_b\!\left(\max_p |1-U_p|\le\frac{1}{16n^2}\right)
 \le\left[\min\left(1,\frac{(1+6b)^{3/2}}{8 n^6}\right)\right]^{M_n}.
                                                                    \tag{9}
$$

Already at $b=2^{256}$ and $n=2^{130}$ the base in (9) is at most
$2^{-394}$, using $1+6b<2^{259}$. At an admitted fixed terminal
side and the actual $b=b_K=O(\log h)$ the base is at most $n^{-5}$
eventually. Dividing by this event would therefore cost at least
$5M_n\log n$ in the log integral. This is the precise failed step
in extending (4) by the same sufficient chart test. It gives a K3
for that route. It does not bound the probability of every possible
gauge chart or the signed difference of the unrestricted masses.

The same scale distinction can be seen just from the *observable*.
By the checked row 1145 straight-link estimate, the joint density
of the four $H_i$ relative to product Haar is between $(1-\eta)^4$
and $(1+\eta)^4$, where
$\eta=\sum_{j\ge2}j^2\exp[-(j-1)(n-2)/(1+6b_K)]$ when $\eta<1$.
At fixed admitted $m$ and $n=mh$ this tends uniformly to density one.
Even if the tested caps shrink with $K$, the actual ratio to their Haar
mass therefore tends to one. The enhancement in (4) belongs to the
intermediate cube. [Row 1145](gap-solve2-astra62.md#L33) ·
[Check](gap-solve2-check-opus.md#L310)

The strong endpoint in the pinned FINISH yardstick is
$816009490/10^9$ after rows 2186/2187. On the weak side the
yardstick still gives an existential $y_F>2^{2800}$ without an
explicit value. Both yardstick values stand.
[FINISH yardstick](../FINISH.md#L72) · [Weak-floor ladder](ladders/FLOOR.md)

The two supporting files contain written proofs. No numerical
evaluation supplies a premise. The SSH connection to `bridger` was
denied before the memory query could run, so no Lean job started and
there is no kernel or second-provider verification of this note.

RESULT: At bare SU(2) coupling $b=2^{256}$ the full periodic mass on
sides $512$ and $1024$ obeys $b^{-7}\le Z_b/G_b\le b^{-9/16}$, while
the normalized U(1) twin has $Z^\circ_b/G^\circ_b\ge1/2$. At the
actual adjacent roots, (J) holds for
$h^5d_K\le m<h^5a_K$ by (3). The first unproved step is the signed
two-cutoff estimate for $1\le m<h^5d_K$, in particular at a fixed
admitted side used by (8). K3 for extending the single chart is (9).
