# Repo search

FINISH row 2081, research at `376d7b492`. No status is granted. The
row-specific prior note is absent. I searched the pinned lane and the five
requested refs. They are `origin/main` at `8b11ae2bb95e`, `pr/10114` at
`f76f6c649cff`, `pr/10133` at `89faef229ff6`, `pr/10134` at
`1e70c7211a2c` and `pr/10141` at `c73ad7b177d9`.

- **CITED.** Searches for *inner lower bound*, *outer upper bound*, *two-cutoff
  vacuum*, *common pressure level*, *frozen radius*, *first-passage seed*,
  *pressure excess* and *BASE-Phi* found row 720 on main. Lemma Z3 bounds
  the cube pressure excess in a dyadic band by
  \(1024(5041s)^{2^k}/5041\) after a thermal seed of size \(s<1/5041\).
  BASE-Phi asks for one bounded doubling defect, uniformly in spacing.
  Its monotonicity route also needs APR. These are same-run decay and a
  different uniform hypothesis. The frozen radii in
  `research/ym4d/library/st1-r4.md` and the soft route's
  `CODEX_REVIEW_ALIGN2.md` control analytic domains.
  [Row 720](gap-phys-seed.md#L281) · [Its correction](gap-phys-seed-check.md#L94)
- **CITED.** Searches for *harmonic measure*, *two constants*, *zero-free
  tube* and *propagation of smallness* found
  `research/mass-gap/library/gap-skeleton-max-b.md` and
  `gap-zero-transport-check.md` on main. They propagate a transfer
  estimate from a strong-coupling region through a complex domain with
  zero control. In this lane row 1165, (25), gives a sufficient bound on
  the number of uncancelled thermal poles. Row 2075, (I), removes the
  analytic remainder of a four-cube contrast and keeps a signed zero sum.
  Counting poles or using two constants again gives no new Wilson bound.
  [Zero transport](gap-zero-transport-check.md#L18) ·
  [Row 1165](gap-solve11-astra62.md#L383) · [Row 2075](gap-adjoint-astra62.md#L374)
- **CITED.** Row 2065, (9), bounds the approach of cube pressure to the
  bulk by separate interpolation in the four side lengths. Row 2070, (14),
  controls replacement by the adjoint sums. Row 2075, (F), bounds the
  original cube excess by \(2^{37}x^3b^{-3/16}\) above its size floor.
  At fixed terminal size the surface factor still grows with the cutoff.
  Row 2061 bounds the calibrated running coupling in a compact weak
  interval. Row 2079 proves (11) from one exit and a common choice in
  (10). The registry assigns the local vacuum remainder of CA-III §9.5.
  I found no separate owner for the integrated pressure choice.
  The November 8 search, §13, compares signed vacuum entries in healed
  histories. [Row 2065](gap-uvrate-astra62.md#L629) ·
  [Row 2070](gap-onecell-astra62.md#L609) ·
  [Row 2061](gap-scalelock-astra62.md) · [Row 2079](gap-uvfix-astra62.md) ·
  [Registry](open-registry.md) · [Prior search](prior/repo-search-2026-11-08.md#L423)

- **CITED.** A five-ref search for slab cross-ratios, wall-force covariance
  and weak-wall expansions found this lane's `parts/upper-chain.md` on
  `pr/10134`. Its Lemma 20.2 gives contraction when two slab cross-ratios
  are small. Section 20.6 gives a thin-slab diameter of order \(x\)
  times the face area in that paper's coupling convention.
  Searches for a pairing posterior, triangular discrimination and
  finite-alphabet recurrence found no corresponding Wilson comparison.
  Within the pinned lane, row 1337 gives the crossed affinity and a
  leaf expansion for a noisy gauge orbit. Row 1016, Proposition LG, gives
  the coefficient \(\kappa^4/64\) of the plaquette sum for an axial twist.
  The affinity identity enters the comparison below. [Row 1337](gap-solve44-astra62.md#L47) ·
  [Row 1016](gap-global-reform-max.md#L330)
- **CITED.** A further five-ref search for *first small doubling radius*,
  *first bounded pressure defect*, *pressure-crossing radius* and *first
  seed radius* found no statement of a spread bound for that radius.
  Row 1536 studies the mean response of straight blocking on grids that
  resolve a prescribed seed radius. [Row 1536](gap-mech-carry-astra62.md#L110)

## What the sources supply

**CITED.** Ethan Sussman and Levent Alpoge wrote the outline and account
with Claude and Codex. CA-II §8.22 bounds the partition function after
one axis is enlarged by an integer factor \(k\) by the original mass to
power \(k\), on even mirror cells. CA-III §9.98 compares componentwise
ordered even cell counts. At zero source its pressure drop per unit
reference volume is at most \(((2L-1)/(L-1))^4(\mathsf B+\bar\delta)\).
It uses the lower stability floor and one adjacent pair's vacuum-density
mismatch. Outline E2 requires a bracket and slope on the admitted tuning
interval. E3 asks for summable differences of separated marked correlations
at matched coupling. E4 requires a comparison of calibrations. CA-III
§9.5 calls its estimate on two vacuum remainders outstanding. ET8–ET10
give a bound on the removed vacuum density conditional on matching all
short domains. [Index](sa-index/chunk-04.md#L44) ·
[Obligations](sa-index/obligations.md#L1359) ·
[Outline E1–E4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L4195-L4248) ·
[ET8–ET10](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26875-L26932) ·
[CA-II §8.22](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L140995-L141034) ·
[CA-III §9.98](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L73906-L73963) ·
[CA-III §9.5](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L43702-L43732)

**CITED.** In CA-III §9.5's local continuation, E2 sets the continued
field to its ambient value off the enlarged hull. E3 puts it in the
relaxed class. E4 gives holomorphy in the chart datum at fixed centres.
These clauses control a chart of one history. CA-III §9.9 also names
the outstanding derivative bound for its connected curvature two-point
calibration. **ARGUED.** Neither the chart bound nor the one-run volume
drop compares wall laws at two calibrated roots. The latter is per
reference cell and costs a factor \((qu)^4\) in the units of \(Y_K(u)\).
[CA-III continuation E2–E4](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L50311-L50334) ·
[CA-III calibration scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L59224-L59243)

**CITED.** Tadeusz Bałaban's CMP 122b, Theorem 1, supplies the CMP 119
density representation, with its large-field operations, when the couplings
of the run stay in \((0,\gamma]\). The release's
`free_energy_volume_growth` bounds a one-run volume error by
\(C_v(1+\log x_t)d'^4\) on an admissible table above its floors. Row 1884
records those table hypotheses. The release consumer fixes all six witnesses
before testing a positive even side. It accepts an unbounded set of good
indices on its own sequence. [Bałaban record](lit-balaban.md#L127) ·
[CA-I statement](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L4209-L4240) ·
[Release volume estimate](gap-iaem-carbon-check-opus.md#L213) ·
[Theorem CUB](../ym4d-term/GapChain/CubicSeed.lean#L168)

## From two cubes to a fixed physical side

Fix the six release witnesses as in row 2048, §§0a–0b. Use row 2079's
\(q=L^3\), \(Q=q^4\), \(h_K=L^{K-k_T}\), \(b_K=\mathrm{betaAt}(L,M,K,g_0)\),
\(\tau=(q-1)/81\) and \(\eta=\tau/(8Q)\). Here \(L\ge13\) is odd.
Use its onset, eligible window and even physical sides. For fine side \(x\)
write \(F_b(x)=\log Z_b(x)\), \(p_b(x)=F_b(x)/x^4\) and
\(H_b(x)=F_b(x)-x^4\inf_{z\ge3}p_b(z)\). All masses below are untwisted,
periodic, and use normalized Haar measure. The infimum is over integer cubes.
At \(x=v h_K\), put \(R=R_K(v)\ge q^2v\), the reference side of row
2079, (1). In fine-site units its exact entries are
\[
 X_K(v)=(qx)^4[p_b(x)-p_b(Rh_K)],\qquad
 Y_K(v)=(qx)^4[p_b(qx)-p_b(Rh_K)],\qquad b=b_K .
\]
Their difference is the cubic defect
\(\Phi_K(v)=QF_b(x)-F_b(qx)\). Row 2079 bounds each polynomial log
error \(|\widehat X-X|,|\widehat Y-Y|\) by \(\eta/8\) on the eligible
tail. The inner test is \(\widehat X\ge\log(1+5\eta)\). The outer test
is \(\widehat Y\le\log(1+15\eta/2)\). For a spatial box \(B\), let
\(S(t;B)=\sum_{i\ne0}(\lambda_i(B)/\lambda_0(B))^t\), where the
\(\lambda_i\) are the nonnegative Wilson transfer eigenvalues and
\(\lambda_0>0\) is the top one.
Assume one exit (3) of row 2079 at \(K_*=K_{j_*}\), with terminal side
\(m=L^{k_T}n_*\). Freeze \(u=qm\). The physical side for the original
CUB conclusion is \(q^2n_*\). The short side of a comparison box may vary.

**PROVED from row 2065, (9).** Put
\[
 B_s(x)=F_b(x)-s^{-4}F_b(sx),\qquad D_2(x)=16B_2(x).
\]
For every integer \(s\ge2\),
\[
 (1-1/s)^4H_b(x)\le B_s(x)\le H_b(x).
 \tag{1}
\]
In fact \(B_s(x)=x^4[p_b(x)-p_b(sx)]\). Apply row 2065's
four-coordinate interpolation with small side \(x\) and large side
\(sx\), and subtract from \(H_b(x)\). The upper bound uses the pressure
infimum. Thus a pressure drop from \(x\) to **any** reference side
\(z\ge sx\), in units of \(x^4\), lies between \(B_s(x)\) and
\(B_s(x)/(1-1/s)^4\). In particular \(H_b(x)\le D_2(x)\).
This consequence works at every cutoff, including at fixed physical size.
Only two fixed physical cubes enter the upper bound.

**PROVED.** If \(H_b(x)\le2^{-13}\) at one cutoff and \(x\) is even,
then
\[
 H_b(qx)<1/Q,\qquad QF_b(qx)-F_b(q^2x)<1\le\tau .
 \tag{2}
\]
Here and below the fine sides are at least four. To prove (2), apply
row 1930's cubic transfer inequality with dilation **eight**. The time
change on the last box gives
\[
 7\log(1+S(x;(8x)^3))\le 8^4F_b(x)-F_b(8x)
 \le 8^4H_b(x)\le1/2.
\]
The normalized excited sum at time \(x\) is at most \(1/13\), since
\(e^{1/14}\le(1-1/14)^{-1}\). At time \(4x\) on that same spatial box
it is at most \(s_0=13^{-4}\), by taking fourth powers of a sum of
nonnegative terms. Thus \(5041s_0<1/2\). Apply row 720, Lemma Z3,
with seed time \(4x\). Choose the power of two \(p\) with
\(8px\le qx<16px\). It gives
\[
 H_b(qx)\le(1024/5041)(5041s_0)^p < 2^{-p}.
\]
Since \(q\ge13^3\), \(p\ge128\) and \(q<16p\).
For integers \(p\ge128\), \(2^p\ge2^{16}p^4\).
At 128 this is \(2^{128}\ge2^{44}\), and
\((1+1/p)^4\le(9/8)^4<2\) gives induction. This proves (2) by (1)
and \(\tau\ge1\). The proof also gives a smaller dilation. Let \(p_q\)
be the least power of two such that \(2^{p_q}\ge Q\), and put
\(d_q=8p_q\). The power \(p\) above shows \(d_q\le q\).
For **every** integer \(y\ge d_qx\), the dyadic exponent in Z3 is
at least \(p_q\), whence \(H_b(y)<2^{-p_q}\le1/Q\).
[Cubic transfer](../ym4d-term/GapChain/CubicDefect.lean#L57) ·
[Z3 and its hypotheses](gap-shrink-box-check-astra.md#L23)

At \(x=uh_K\), row 2079 gives \(Y_K(u)\le H_{b_K}(qx)\). Thus (2) even
implies its outer polynomial inequality at this \(u\) once it is eligible,
since \(1/Q\le\eta\) follows from \(q-1\ge648\).
The polynomial log error is at most \(\eta/8\), and
\(\log(1+15\eta/2)\ge59\eta/8\) by row 2079. Consequently
a doubling test at \(u\) with **absolute** tolerance \(2^{-13}\) suffices
for the original dilation, the original frozen side, and these same
indices. Existence of a frequent small doubling defect alone is another
seed test.

## How far the first small doubling radius must move

**PROVED at the actual Wilson roots.** Use row 2079's family
\(\mathcal U\) of admitted terminal sides, closed under multiplication
by \(q\). Let \(\delta=\eta/(2q)\le\eta/8^4\). At each cutoff put
\[
 r_K=\min\{v\in\mathcal U:D_{2,b_K}(v h_K)\le\delta\},
 \qquad \min\varnothing=+\infty .
\]
The minimum uses the full family. Only the tests of row 2079 require
its eligible window \(u\le h_K^\gamma\). At every eligible \(u,K\)
after the polynomial error onset, we obtain
\[
 \begin{aligned}
 u<r_K       &\ \Longrightarrow\ \text{inner lower bound in (10)},\\
 r_K\le qu   &\ \Longrightarrow\ \text{outer upper bound in (10)} .
 \end{aligned}                                                     \tag{R}
\]
Here and in (R), (10) means row 2079's polynomial inequalities. The
overlap in physical radius is a factor of \(q\).

For the first line, \(D_2(u h_K)>\delta\). Row 2079's reference
side is at least \(2u\). By monotonicity of pressure in the side,
\[
 X_K(u)\ge (Q/16)D_2(u h_K)>q^3\eta/32 .
\]
Since \(q\ge13^3\), \(q^3/32>5+1/8\). After the log error
\(\eta/8\), the polynomial inner log still exceeds
\(5\eta\ge\log(1+5\eta)\).

For the second line, \(r_K\) is finite. Take \(x=r_Kh_K\).
Equation (1) gives \(H_{b_K}(x)\le\delta\).
For \(x\le y\le8x\), pressure monotonicity gives
\(H_{b_K}(y)\le(y/x)^4 H_{b_K}(x)\le\eta\).
For \(y\ge8x\), use the dilation-eight cubic transfer inequality at \(x\).
It gives \(7\log(1+S(x;(8x)^3))\le8^4\delta\le\eta\). Hence
\[
 S(x;(8x)^3)\le\eta/(7-\eta)\le\eta/6,\qquad
 S(4x;(8x)^3)\le(\eta/6)^4=:s .
\]
Here \(0<\eta=(q-1)/(648q^4)<1/648\), so \(5041s<1\).
In each dyadic band above \(8x\), Z3 bounds \(H_{b_K}(y)\) by
\(1024(5041s)^p/5041\) with \(p\ge1\). This is at most
\(1024s\le\eta\), since \(1024<6^4\) and \(\eta<1\).
In particular \(Y_K(u)\le H_{b_K}(qu h_K)\le\eta\).
After the polynomial error its outer log is at most \(9\eta/8\),
below \(\log(1+15\eta/2)\ge59\eta/8\). This proves (R).
The proof uses no monotonicity of \(D_2\) in radius or in coupling.

**PROVED for the original uniform choice.** If the choice fails at \(u\)
on a proposed cutoff tail, then there are two eligible cutoffs on that
tail with \(r_{K_i}\le u\) and \(r_{K_j}>qu\). Indeed at \(i\) the
inner test must fail and at \(j\) the outer test must fail. Apply (R)
separately. This adds a physical scale separation to row 2079's
\(Y_{K_j}(u)-X_{K_i}(u)>17\eta/8\). It imposes no temporal order.
In particular, full (10) follows from the common band
\[
 \exists K_B,\ r\in(0,\infty)\quad
 \forall j\ [K_j\ge K_B\ \Longrightarrow\ r\le r_{K_j}\le qr].
                                                               \tag{B}
\]
Increase \(K_B\) to the polynomial onset. For \(u<r\) use the inner
test on the entire eligible tail. For \(u\ge r\) use the outer test
there. An entire tail with \(r_{K_j}=\infty\) gives the inner test at
every radius, by the first line of (R).

**PROVED, a converse with explicit factors.** For the converse consider
two tests at the same eligible \(u\).

1. If \(4r_K\le u\), the inner test fails. Put \(x=r_Kh_K\).
   Cubic transfer with dilation four gives
   \(3\log(1+S(x;(4x)^3))\le256H(x)\le128\eta/q\).
   For \(0\le t\le1\), \(e^{t/3}-1\le t/(3-t)\le t/2\).
   Thus \(S(2x;(4x)^3)\le(64\eta/q)^2=:s\).
   Here \(5041s<1\). Z3 gives \(H(y)\le1024s\) for every \(y\ge4x\).
   Consequently \(X_K(u)\le QH(u h_K)\le2^{22}q^2\eta^2<4\eta\).
   The last inequality uses \(q^2\eta<1/(648q)<2^{-20}\).
   Adding the error gives \(\widehat X<33\eta/8<\log(1+5\eta)\).
   Indeed \(\log(1+5\eta)\ge5\eta/(1+5\eta)>9\eta/2\), since
   \(\eta<1/45\).

2. If the outer test passes, then
   \(D_{2,b_K}(4qu h_K)\le\delta\). The same bound holds at **every**
   fine side \(y\ge8qu h_K\). To prove this, set \(z=qu h_K\).
   We have \(Y_K(u)\le(61/8)\eta\) by the log error. The reference
   side is at least \(qz\) in fine links. Equation (1) and
   \((1-1/q)^4\ge1-4/q\ge63/64\) imply
   \(H(z)\le(64/63)Y_K(u)<8\eta\). In fact the rest of this step
   works whenever \(H(z)\le(4096/511)\eta\). Cubic transfer with
   dilation four gives \(3\log(1+S(z;(4z)^3))\le(2^{20}/511)\eta\).
   The right side is below \(1/16\). The excited sum is at most
   \(2^{24}\eta/(511\cdot47)<700\eta\), since
   \(16777216<16811900=700\cdot511\cdot47\). At time \(2z\) it is at most
   \(s=(700\eta)^2\), with \(5041s<1\). At the first band endpoint
   Z3 gives \(D_2(4z)\le1920s<2^{30}\eta^2\le\delta\).
   Here \(1920\cdot700^2<2000\cdot500000<2^{30}\) and
   \(q\eta<1/(648q^2)<2^{-31}\). For \(y\ge8z\), the dyadic
   exponent is at least two. The bound for general sides gives
   \(D_2(y)\le16\cdot1024\cdot5041s^2<2^{107}\eta^4\le\delta\),
   using \(\eta<2^{-42}\) and the same bound for \(q\eta\).
   [Z3, including the endpoint constants](gap-phys-seed.md#L283)

It follows that \(4r_{K_i}\le u\) and \(r_{K_j}>4qu\) **force**
failure at \(u\) when \(4qu\in\mathcal U\). On any admitted family
the conclusion holds with \(r_{K_j}>q^2u\), by taking \(y=q^2u h_{K_j}\).
Both tests must be eligible at this \(u\). These implications give
a quantitative converse to the separation forced by (R).

In particular, on the full family of even sides let
\(v=\liminf_j r_{K_j}<\infty\). The radii are in a discrete set, so
\(r_{K_i}=v\) at arbitrarily late \(i\), and \(r_{K_j}\ge v\)
eventually. Full (10) forces
\[
                 v\le r_{K_j}\le16qv\qquad\text{eventually}.       \tag{C}
\]
Indeed apply (10) at \(u=4v\), eligible on a full tail. The first
converse excludes a common inner choice. The second then puts every
late radius at most \(4qu=16qv\). On the family known only to be
closed under \(q\), take \(u=qv\) to get the upper bound \(q^3v\).
Thus on the full even family a factor \(q\) suffices in (B), while a
factor \(16q\) is necessary if the lower limit is finite. In particular
finite lower limit and infinite upper limit refute full (10) even though
the bounded subsequence supplies frequent seeds. This is an implication
for Wilson data. Which radii its trajectory realizes remains open.

There is also a test when the radii are unbounded on every tail. On the
full even family, full (10) then forces \(4r_{K_i}>h_{K_i}^{\gamma}\)
at every sufficiently late \(i\). Otherwise choose \(u=4r_{K_i}\)
at an arbitrarily late eligible \(i\). A later \(j\) has \(r_{K_j}>4qu\),
and \(u\) is still eligible. The two converses contradict (10) at \(u\).
On a family closed under \(q\) use \(u=qr_{K_i}\) and \(r_{K_j}>q^2u\)
to get \(qr_{K_i}>h_{K_i}^{\gamma}\). Conversely \(r_K>h_K^\gamma\)
on a tail supplies (10) on that tail by (R).

## What one exit already forces at six times its radius

**PROVED for the full periodic Wilson integral.** Put \(N=mh_{K_*}\).
At the exit \(B_q(N)=\Phi_{K_*}(m)/Q\le8\eta\). By (1) and
\((1-1/q)^4\ge1-4/q\ge511/512\),
\[
           H_{b_*}(N)\le(4096/511)\eta .
\]
Step 2 of the converse gives \(D_{2,b_*}(4N)\le\delta\) and the
same bound at every \(y\ge8N\). Thus \(r_{K_*}\le4m\) when \(4m\)
is admitted, and \(r_{K_*}\le qm\) on every allowed family.

In fact at this exit the inner test **fails** at every eligible
\(u\ge6m\). For dilation six, cubic transfer gives
\[
 5\log(1+S(N;(6N)^3))\le 6^4 H_{b_*}(N)<10400\eta<1/32 .
\]
Use \(e^{t/5}-1\le t/(5-t)\) to get \(S(N;(6N)^3)<2100\eta\),
since \(10400\cdot32<2100\cdot159\). At time \(3N\) the sum is
at most \(s=(2100\eta)^3\), with \(5041s<1\). Z3 gives
\(H_{b_*}(y)\le1024s\) for all \(y\ge6N\). Since
\(Q\eta^2<(648q)^{-2}\),
\[
 QH_{b_*}(y) < \frac{1024\cdot2100^3}{(648q)^2}\eta
       < (19/4)\eta .
\]
For the last inequality use \(648\cdot13^3=1423656>675\cdot2100\)
and \(4\cdot1024\cdot2100=8601600<8656875=19\cdot675^2\).
Now \(X_{K_*}(u)\le QH_{b_*}(u h_{K_*})\). After the log error,
\(\widehat X<39\eta/8<\log(1+5\eta)\), since
\(5/(1+5\eta)>39/8\) for \(\eta<1/195\). Row 2079's single-root
overlap therefore forces the outer test on this whole eligible range.

**PROVED, conditional passage on smaller sides.** Fix any admitted
\(6m\le u\le qm\) before taking later indices. Under (10) the inner
choice has just been excluded at the eligible exit. Thus every later
witness passes the outer test at \(u\). A frequent outer test there
alone gives, at those same original witnesses,
\[
          \Phi_{K_j}(qu)\le QY_{K_j}(u)\le(61/64)\tau .
\]
On the full even family take \(u=6m\), giving CUB at \(6q n_*\).
At each passing cutoff the first small doubling radius is at most \(24qm\).
It also gives CUB at the original \(q^2 n_*\) with defect at most
\(\tau/(16q)\). Indeed \(q^2m\ge8q(6m)\), so step 2 of the
converse gives \(H_{b_{K_j}}(q^2m h_{K_j})\le\delta\) and
\(\Phi_{K_j}(q^2m)\le Q\delta\). On the compatible family of sides
\(2L^v\) use \(u=Lm\). On a family closed only under \(q\), \(u=qm\)
always recovers the original side. No cross-cutoff premise enters
the bound on the exit itself.

If \(r_{K_j}\le q^2m\) for unboundedly many \(j\), the second line
of (R) gives the outer bound at the
original \(u=qm\). It even gives \(\Phi_{K_j}(qu)\le Q\eta=\tau/8\).
The existence of a frequently bounded \(r_K\), when its bound and
the final physical side can both be freely enlarged, is another form
of a seed. Indeed (R)'s proof bounds \(H\) at every larger fine side.
Conversely the same one-run amplification used at the exit above
gives \(D_2\le\delta\) at \(qm\) from a seed at fixed \(m\) with
this \(q\). The bounds (B) and (C) concern the common choice at
every radius. Row 2061's compact coupling interval supplies no bound
on this radius. The next test
gives a criterion on open Wilson slabs for the frequent version.

## A comparison that allows arbitrary changes of each wall marginal

**CITED.** The periodic Wilson slab has the positive symmetric kernel
in row 667, (1a). The two-wall density of an ordinary period of even length
\(x\) is proportional to the square of the kernel for \(x/2\) steps.
Two independent samples and the exchange of their second walls give an
affinity equal to the time-doubling ratio. This identity is on file in
rows 1337 and 1373. We use the full untwisted kernel at both cutoffs.
[Slab kernel](gap-transfer.md#L108) · [Crossed affinity](gap-solve44-astra62.md#L15) ·
[Prior comparison](gap-agy-seed-approaches-neon-check-astra62.md#L134) ·
[Outline GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2336)

For each test index \(j\ge j_*\), choose an even fine side \(x\) with
\[
 N_*=m h_{K_*},\qquad 6N_*\le x,\qquad d_qx\le q^2m h_{K_j}.
                                                                  \tag{S}
\]
The choice can vary with \(j\). It includes the original \(x=qm h_{K_j}\).
Use the **same fine lattice size** at the exit coupling \(b_*=b_{K_*}\)
and the new root \(b_j=b_{K_j}\). At \(b_*\) this is a larger volume of
the original run. Row 2079 used \(S(qN_*/2;(qN_*)^3)\le80^{-\lfloor q/2\rfloor}\)
and proved \(128\cdot80^{-\lfloor q/2\rfloor}\le\tau/(2Q^2)\).
For all \(x\ge qN_*\), Z3 then gives
\[
 H_{b_*}(x)\le1024\cdot80^{-\lfloor q/2\rfloor}\le4\tau/Q^2 .
\]
For all \(x\ge6N_*\) the sixfold estimate above gives
\(H_{b_*}(x)<19\eta/(4Q)=19\tau/(32Q^2)<4\tau/Q^2\).
Thus the same base bound holds everywhere in (S). No identification
of blocked lattice measures enters this comparison.

For \(l=0,1,2,3\) use a spatial box with \(l\) sides \(2x\) and
\(3-l\) sides \(x\). Its time period is \(x\), and its weight is
\(w_l=2^{3-l}\). Write \(k_i(a,b)>0\) for its half-period kernel at
coupling \(b_i\), with \(i=*,j\). In this paragraph \(a,b\) denote spatial link fields.
Write \(P_i\) for the probability with density \(k_i(a,b)^2/Z_i(x)\)
in two copies of slice Haar, where \(Z_i(x)\) here denotes the
rectangular mass at period \(x\). Its two one-wall marginals coincide.
Call their law \(m_i\). All these densities are continuous and positive
on finite compact spaces.

**PROVED.** Compare the two couplings at this size.
Take **any** coupling \(C_l\) of \(m_*\) and \(m_j\) at shape \(l\).
It can differ at each shape and index. A wall value \(A\) now records
a pair \((a_*,a_j)\). Under \(C_l\otimes C_l\) let \(P_i^c\) have density
\[
 p_i(A,B)=\frac{dP_i}{d(m_i\otimes m_i)}(a_i,b_i),\qquad i=*,j .
\]
It projects to \(P_i\) and each of its one-wall marginals is exactly
\(C_l\), by integrating its unused wall. Independently draw \(A',B'\)
from \(C_l\otimes C_l\). For a function \(f\) write
\[
 \square f=f(A,B)-f(A',B)-f(A,B')+f(A',B').
\]
Use the nonnegative cost
\[
 T_l=\sum_{i=*,j}\mathbb E_{P_i^c\otimes C_l\otimes C_l}
       |\square(\log k_j-\log k_*)|^2 .                         \tag{3}
\]
Each kernel reads its own coordinates of the paired walls. The expectation
uses ordinary positive probability laws. A factor depending only on one
wall, or on neither, drops out before the square.

Let \(d=\|\sqrt{p_j}-\sqrt{p_*}\|_2\) in the product reference.
For positive \(a,b\),
\((a-b)\log(a/b)\ge4(\sqrt a-\sqrt b)^2\). To see this, put
\(t=\sqrt{a/b}\ge1\) after exchange. Integrating
\(1/t-4/(t+1)^2=(t-1)^2/[t(t+1)^2]\ge0\) gives
\(\log t\ge2(t-1)/(t+1)\). The integrated left side is the sum of
the two relative entropies. In this integral the common marginal cancels
every one-wall function. Define the signed test
\[
 D=\mathbb E_{A',B'}\square(\log k_j-\log k_*),\qquad
 G_l=\mathbb E_{P_j^c}D-\mathbb E_{P_*^c}D.
\]
The entropy sum equals \(2G_l\), since \(\log p_i\) differs from
\(2\log k_i\) by one-wall terms and a constant. Cauchy–Schwarz on
\((\sqrt{p_j}-\sqrt{p_*})(\sqrt{p_j}+\sqrt{p_*})D\) and conditional
Jensen give \(G_l\le d\sqrt{2T_l}\). Hence
\[
       0\le 2d^2\le G_l\le T_l.                                  \tag{4}
\]
This includes \(d=0\). The weaker test keeps the sign throughout the
wall integrals. No common volume normalization is needed.

Let \(J_i=2\log Z_i(x)-\log Z_i(2x)\) at the given spatial box, and
put \(e_i=1-e^{-J_i}\). The affinity identity gives
\(\sqrt{2e_i}=\|(1-S)\sqrt{p_i^{\otimes2}}\|_2\), where \(S\)
exchanges the second paired walls. Projection to index \(i\) in the
four independent integration variables gives the original affinity.
Indeed the product of four half-period kernels integrates to the trace
at period \(2x\). Further,
\(\|\sqrt{p_j^{\otimes2}}-\sqrt{p_*^{\otimes2}}\|_2^2
=2[1-(1-d^2/2)^2]\le2d^2\). Since \(S\) is an isometry, (4) gives
\[
 \sqrt{e_j}\le\sqrt{e_*}+\sqrt{2G_l}.                            \tag{5}
\]

Apply the triangle inequality in the four weighted coordinates.
Doubling the axes successively gives \(D_2(x)=\sum_l w_lJ_l\).
Write \(S_i'=\sum_l w_l e_i\), so \(S_i'\le D_{2,b_i}(x)\).
At the exit coupling, the larger-volume estimate above gives
\(S_*'\le64\tau/Q^2\le64/q^7\le2^{-18}\). It follows that
\[
 \sum_l w_lG_l\le2^{-16}
 \quad\Longrightarrow\quad
 \sqrt{S_j'}\le 2^{-9}+\sqrt2\,2^{-8}\le 1/128.                  \tag{6}
\]
Use \(\sqrt2\le3/2\). Each \(e_j\le S_j'\le2^{-14}\), and
\(-\log(1-z)\le2z\) for \(0\le z\le1/2\) by integration.
Hence \(H_{b_j}(x)\le D_{2,b_j}(x)\le2S_j'\le2^{-13}\).
Take \(y=q^2m h_{K_j}\ge d_qx\). The strengthened (2) gives
\(H_{b_j}(y)<1/Q\), hence the original outer polynomial bound at \(qm\)
and CUB at this index. The cost in (6) compares normalized wall
dependence. Its tolerance is independent of \(q\).

## One full spatial direction on both walls

**PROVED for the Wilson action.** Choose one spatial axis of each box once.
Keep every temporal plaquette touching an edge of this direction at its
full bare coupling on both walls. The test (6) can use covariances of the
two remaining directions alone. It also omits a positive interval of
their source strengths. The estimates below hold pointwise in both wall
fields and in the adjacent interior fields.

Fix one box and a bare coupling \(b\ge1\).
Write \(B\) for the number of spatial sites and \(d\in\{x,2x\}\) for
the chosen period. Then \(B\le8x^3\) and \(B/d\le4x^2\). Strip the
spatial half-actions off the ends of the slab. Their logarithms depend
on one wall only. Write \(w(U)=\operatorname{tr}U/2\).
Given external wall links \(a_e\) and the adjacent interior slice
\(z_e\), integration over the temporal links (the vertex variables
\(g_v\)) gives the wall factor
\[
 W_{b,s}(a,z)=\int\exp\left[
   b\sum_{e\parallel1} f_e+s\sum_{e\perp1} f_e\right]\prod_v dg_v,
 \qquad f_e=w(a_e^{-1}g_v z_e g_{v'}^{-1}),\quad e=(v,v').
                                                                    \tag{7}
\]
Time reflection gives the same formula at the other end. Wilson's
constants per plaquette are independent of the boundary values.
The two sets of temporal links are disjoint. The remaining positive
interior integral is kept exactly. Denote its logarithm, including
both wall factors with strengths \(s,t\), by \(F_b(s,t;a,y)\).
At \(s=t=b\) its rectangular difference equals that of \(\log k\).

Put \(c_b=\int e^{bw(U)}dU\), \(r=\lceil12(1+b)\rceil\), and
\[
 E_b(x)=176x^2e^{-x/(1+b)},\qquad
 a_b(B)=\frac{2^{-18}}{\sqrt{rB}} .
\]
For \(x\ge r\) and every \(s\ge0\) we have
\[
 \left|\log W_{b,0}-B\log c_b\right|\le E_b(x),\qquad
 0\le \log\frac{W_{b,s}}{W_{b,0}}\le32rB s^2.                  \tag{8}
\]

**The longitudinal chains.** At zero transverse strength each line is
a separate circle of \(d\) spins. Divide each bond weight by \(c_b\).
The normalized SU(2) convolution at length \(k\) has density within
\(22e^{-k/(1+b)}\) of one when \(e^{-k/(1+b)}\le1/2\). Indeed the
multiplier in dimension \(m\) is bounded by \(e^{-(m-1)/(1+b)}\)
by (1) of row 1145. Character inversion bounds the difference by
\(\sum_{j\ge1}(j+1)^2z^j\le22z\) for \(z=e^{-k/(1+b)}\le1/2\).
For the constant, sum \(\sum_{j\ge1}(j+1)^2(1/2)^{j-1}=22\).
Fixed left and right translations along the path preserve the bound
because in each representation they multiply the scalar Fourier factors by
unitaries. This is the path estimate used by row 2065, from the work
of Bhattacharjee, Bhattacharya, Lockwood and Romanov and the lane's
port. On the circle integrate the resulting diagonal kernel over its
anchor frame. Its normalized mass differs from one by at most
\(22e^{-d/(1+b)}\le1/64\), since \(e^{12}>2^{12}>22\cdot64\).
The log error is at most \(44e^{-d/(1+b)}\). Add over the \(B/d\)
circles to get the first part of (8).
[Outline GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197-L2231) ·
[Rows 1145/1146](gap-solve2-check-opus.md#L310) ·
[Row 2065](gap-uvrate-astra62.md#L354)

**Turning on the transverse links.** The two transverse periods are
even. Colour the longitudinal lines by the parity of their transverse
position. Fix all spins on the even lines under the normalized law at
\(s=0\). The odd lines are independent circles. Each transverse bond
meets one odd site. Its total contribution at such a site is a function
\(f(g)\) with \(|f|\le4\) and \(f(-g)=-f(g)\). The mean is zero
because the longitudinal law on a line is invariant under flipping all its spins.

Colour the positions of one circle in at most \(m=2r\) colours, so
two positions of the same colour have cyclic distance at least \(r\).
Greedy colouring works because a position has at most \(2r-2\)
forbidden neighbours. Integrating between points of one colour gives a
cycle of pair weights in \([1-1/64,1+1/64]\), by the path estimate.
This also holds for a single retained spin with a diagonal weight.
The external translations and the length of the circle can vary.

For clarity, on a cycle of \(k\) retained spins, let \(V=\sum_v f_v\)
with \(|f_v|\le4\) and add any real tilt \(tV\). Then
\(\operatorname{Var}_t V\le64k\). To prove this, changing a neighbour
in one pair factor changes a one-site conditional in total variation by
at most \(c=(65/63)^2-1\). Before normalization the density ratio lies
between \(63/65\) and \(65/63\). A parallel second factor costs another
\(c\) by changing one factor at a time. Both the row and column sums of
these influence bounds are at most \(2c<1/2\). Single-site tilts cancel
in the unnormalized comparison.

Pin one spin to either of two values. On the other \(k-1\) sites start
with the two exact conditional Gibbs laws. Update the same uniform
random site in both copies, coupling the conditional densities by their
common minimum and the residuals. This preserves both marginals. If
\(M\) is the expected number of mismatches off the pin, one update gives
\[
 M'\le [1-(1-2c)/(k-1)]M+2c/(k-1).
\]
The column sum bounds the effect of each old mismatch, including the
pin. Iteration gives \(\limsup M\le2c/(1-2c)\). The two conditional
means of \(V\) thus differ by at most \(8/(1-2c)\le16\), including the
pinned term. Each \(|\operatorname{Cov}_t(f_v,V)|\le4\cdot16\) by
conditioning on site \(v\). Summing proves the variance bound.
For \(k=1\) it follows directly from \(|f_v|\le4\).
At zero tilt the mean vanishes by the sign flip. Integrating the
variance twice yields \(\log\mathbb E e^{tV}\le32kt^2\).

Use Hölder with exponent \(m\) on the colours, padding with empty
colours if necessary. Apply the last bound at tilt \(ms\) on each
odd line. There are \(B/2\) odd sites in total, so the conditional log
moment is at most \(16mBs^2\). Jensen gives the lower bound zero.
Averaging over even lines proves the second part of (8).
This is a bound in each fixed background, including a large field.

**The remaining integral.** For the two actual couplings use their own
\(a_i=a_{b_i}(B)\). Under the positive open slab with strengths
\(s,t\) in (7) let \(S_a^\perp,S_y^\perp\) be the sums of the transverse
normalized plaquette traces on the first and last wall. Set
\[
 V_i(a,y)=\int_{a_i}^{b_i}\!\int_{a_i}^{b_i}
   \operatorname{Cov}_{i;s,t;a,y}(S_a^\perp,S_y^\perp)\,ds\,dt .
                                                                    \tag{9}
\]
At every finite volume, differentiation under the integral is justified
by bounded plaquette traces on a compact group. The mixed derivative
of \(F_{b_i}\) is exactly this covariance. Define \(\widetilde G_l\)
by the signed expectation defining \(G_l\), with \(V_j-V_*\) replacing
\(\log k_j-\log k_*\).

Require \(x\ge r_i\), \(b_i\ge a_i\), and \(E_{b_i}(x)\le2^{-30}\)
at both couplings. The fixed choice \(x=qm h_{K_j}\) satisfies these
size tests on a tail because
\(b_*\ge1\) is fixed, \(1\le b_j\le L(K_j+1)\) on row 2079's tail, and
\(x=qmL^{K_j-k_T}\) there. In particular \(x/(1+b_j)\) eventually dominates
\(\log x\) by any fixed factor. Put \(\zeta_i=E_{b_i}(x)+2^{-31}<2^{-29}\).
At strength \(a_i\), (8) bounds the log error of replacing the whole
first wall by \(B\log c_{b_i}\) by \(\zeta_i\), uniformly in the opposite
wall and all interior variables. Multiplication and positive integration
preserve a pointwise two-sided multiplicative bound.

The three edge terms from the fundamental theorem of calculus sum to
\(F(a_i,b_i)+F(b_i,a_i)-F(a_i,a_i)\). In the first, the strong wall
depends only on its own field once the low transverse strength wall is
replaced. The second term has the reversed roles. In the third, replace
both walls at cost \(2\zeta_i\). Taking the four-term difference gives
\[
 |\square\log k_i-\square V_i|\le16\zeta_i,\qquad
 \left|\sum_l w_l(G_l-\widetilde G_l)\right|<2^{-19}.             \tag{10a}
\]
For the last bound there are two expectations, two couplings and weights
summing to 15. Thus the cost is at most \(2\cdot2\cdot16\cdot15\cdot2^{-29}\).
No estimate of a signed large-field remainder was used.

## What remains at the actual roots

**GUESSED, sufficient Wilson lemma.** Fix the release data, including the
six witnesses, before any exit. For every exit (3) of row 2079 after its
onset, take \(u=qm\) from that exit. For every index floor \(J\) there
are one \(j\ge\max(J,j_*)\), one even \(x\) satisfying (S) and the
explicit size tests before (10a), and one coupling \(C_l\) of the
specified ordinary wall marginals for each of the four shapes, such that
\[
                   \sum_{l=0}^3 2^{3-l}\widetilde G_l\le2^{-17}.
                                                                    \tag{11}
\]
The four couplings must use the **same index and fine side**.
It suffices to prove (11) for the particular exit supplied by Form A.
The exit comparison uses \(b_*\), the new run uses \(b_{K_j}\).
The search over \(x\) need not use multiples of \(h_{K_j}\). The
physical side sent to CUB is held fixed. Transverse sources vary over (9).
All interior plaquettes have their own run's full coupling.

**PROVED, conditional implication.** In (11) one can impose any larger
index floor. By the size tests, (10a) gives \(\sum_l w_lG_l<2^{-16}\).
Equations (6), (S) and the strengthened (2)
give the outer inequality of row 2079, (10), at the frozen \(u\).
They also give \(\Phi_{K_j}(q u)<1\) at every selected index.
The physical side \(qu/L^{k_T}=q^2n_*\) is positive and even.
It was fixed before \(J\). Thus these indices give
`CubicSeedAlong` on the original sequence. Under the release's
`Inputs`, Theorem CUB yields its stated gap rate and unique vacuum
for its specified observable family. No other gauge group enters this
implication. [Theorem CUB](../ym4d-term/GapChain/CubicSeed.lean#L205)

**PROVED, limit of the direct variance estimate.** In (9),
\(|S^\perp|\le2B\). At fixed \(t\), integrating
\(\operatorname{Var}_{s,t}S_a^\perp=\partial_s\mathbb E_{s,t}S_a^\perp\)
over \(s\) costs at most \(4B\). Interchanging the two walls gives
the corresponding bound for \(S_y^\perp\). Two applications of
Cauchy–Schwarz give
\[
 \int_{a_i}^{b_i}\!\int_{a_i}^{b_i}
       |\operatorname{Cov}_{i;s,t}(S_a^\perp,S_y^\perp)|\,ds\,dt
       \le 4B(b_i-a_i).
\]
This removes one area factor. It still grows at a fixed physical
radius. The signed expectation in (11) allows cancellation over sources,
boundaries and couplings. Neither this variance bound nor the one-run
pressure bounds in the sources prove that cancellation.

**PROVED, distinction from a seed.** The signed test (6) is a bound on
a symmetrized relative entropy. A passing cubic defect need not bound
it, even on an entire sequence of positive axis-symmetric transfers.
To see this, place four independent binary spins at each site, one for
each axis. Couple each spin only along its own axis by a symmetric
matrix \(W\) of positive entries. The partition function is
\(\prod_\mu(\operatorname{tr}W^{n_\mu})^{\prod_{\nu\ne\mu}n_\nu}\)
by summing each independent chain. At the exit take the all-ones matrix.
Its half-period kernel factors across its ends, including the separate
spatial-chain weights. Every exit defect is zero.

At later cutoff with \(h=h_K\), take
\(W=\left(\begin{smallmatrix}1&v\\v&1/2\end{smallmatrix}\right)\),
\(v=\exp[-\exp(h^2)]\). Its two positive eigenvalues have ratio at most
\(1/2\), by the diagonal Rayleigh quotients and \(v^2<1/2\).
The cube excess at side \(x\) is at most \(4x^3 2^{-x}\) by the trace
formula. Every fixed physical side passes eventually.

At \(t=x/2\) the two faces of one temporal chain have joint probabilities
\((W^t)_{ab}^2/\operatorname{tr}W^{2t}\).
For every fixed \(C>0\) and all \(x\le Ch\), the denominator lies
in \([1,4]\) eventually,
since \(\|W\|_\infty\le1+v\) in the maximum row-sum norm.
The diagonal entries are at least \(1,2^{-t}\). The probability of
unequal endpoints under product marginals is therefore at least
\(4^{-t}/8\). Under the joint law it is at most \(4t^2v^2\) eventually.
Indeed, telescope \(W^t-\operatorname{diag}(1,1/2)^t\) to bound the off-diagonal
entry by \(tv(1+v)^{t-1}\). Recording just this event gives a lower
bound on relative entropy by the log-sum inequality (Jensen on each
of the two parts). The reverse entropy is at least
\((4^{-t}/8)\log[1/(4t^2v^2)]-\log2\). It tends to infinity
uniformly for \(1\le t\le Ch/2\), since \(e^{h^2}4^{-Ch/2}\) does.
Condition (S) has just such an upper bound for fixed \(q,m\).
For every choice of wall coupling the rank-one base law lifts to product
marginals. Thus \(2G_l\) dominates this reverse entropy. This distinguishes
(6) from the seed in the comparison class. The construction does not
test Wilson (11).

**Verification.** The pressure estimates, the wall bounds and the
comparison example above have hand proofs. No computation supplies a
proof step. The optional Lean source records the integer margins, the
common choice on a finite band and the frequent-index implication.
The band declaration uses integer radii. In (B) one may take the
ceiling of the lower endpoint because every finite \(r_K\) is integral.
The source imports only Init and requests the axioms of each declaration. Its
intended trusted base is the Lean 4.36.0 kernel and Init. The replay
script passed shell syntax checking. Local replay exited with code 127
before elaboration because the compiler was unavailable. No Lean result
is claimed for this row. [Lean source](../ym4d-pressure-level/PressureLevel.lean) ·
[Replay script](../ym4d-pressure-level/replay.sh)

## Summary

**PROVED.** A single exit at \(m\) rules out the inner polynomial test
at every eligible \(u\ge6m\) at that cutoff. On the full even-side
family this permits a fixed test at \(6m\). A frequent outer bound there
gives CUB on the original sequence at both \(6qn_*\) and \(q^2n_*\).

**PROVED.** For every calibrated cutoff, let \(r_K\) be the first
admitted radius with doubling defect at most \(\eta/(2q)\).
A common factor-\(q\) band on these radii supplies full (10). If the
lower limit \(v\) is finite, full (10) forces the entire late sequence
into \([v,16qv]\) on the full even family. If the radii are unbounded
on every tail, full (10) forces every late \(r_K\) above \(h_K^\gamma/4\)
on that family. These conclusions include all fields.

**PROVED conditional on (11).** For the original frozen side, the
signed covariance comparison only needs two spatial
directions on each wall and strengths \(s,t\ge2^{-18}/\sqrt{r_iB}\).
One direction stays at the full coupling. The discarded terms cost less
than \(2^{-19}\), including all large fields. It remains to prove the
bound \(2^{-17}\) in (11) for the four boxes at an unbounded set of
calibrated witness indices. Their common fine side may vary within (S).

RESULT: Row 2081 proves the sixfold exit bound and the spread bounds (B)–(C). Full (10), the frequent outer bound at the actual later Wilson roots, and the Clay existence and mass-gap conclusion remain open. Research text only.
