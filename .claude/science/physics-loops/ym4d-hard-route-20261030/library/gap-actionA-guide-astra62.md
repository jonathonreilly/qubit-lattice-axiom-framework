# Repo search

Row 2051 at `5518722dc`. The target-specific prior note is absent.
The lead's November 8 search covered main and PRs 10114, 10133, 10134
and 10141. Row 2041 sampled the Wilson action susceptibility. Its saved
block means and second moments do not give action threshold marks.
Row 2049 gives the cumulative test and the cancellation of small Haar
supports in (8). This guide measures the signed sum left by that
cancellation. The pinned open registry has no separate owner of this
measurement. Numerical research only, with no proof or audit weight.

Plan: fix the four slots, pole inputs, energy cuts, error checks and
decision rule before sampling. Save the signed mark and both terms of
the comparison by size, coupling and cut. Compare with the allowance
in (A) and state which quantified cases the run reaches.

I checked the finite-clock Villain note on main at 79–94, the
noncompact Dirichlet Maxwell note at 120–145, and the twist port at
73–75 and 103–109 (main `8b11ae2bb`). They treat a different group,
boundary law, or twist. The November search predates (A). No target
specific "Repo prior work" lines appear in the brief. The pinned lane
search also found a drift bin and an unrelated skeleton argument.
The nearest source is [row 2049, (A) and (8)](gap-suscept-astra62.md#one-remaining-input).
[Row 2032](gap-step1-cub-astra62.md) gives the four-box signs and
[row 2035](gap-cub6-astra62.md) gives the susceptibility consumer.
I use the heat bath and loop readout from [row 2041](gap-suscept-guide-astra62.md).

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of
their text, specify the action and Haar tilt in outline 240–271 and the
constant source shift at 384–392. Outline 3778–3781 requires a coupling
law. CA-I 56343–56368 gives a conditional flow estimate. I checked the
cited lines at `31a47c543775` using the [outline index](sa-index/README.md),
[obligations](sa-index/obligations.md) and [CA index](sa-index/ca-4.12-4.19/README.md).
No running coupling is inferred from that estimate here.
[Outline, finite Wilson law](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L240-L271) ·
[CA-I, flow hypotheses](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L56343-L56368)

**Finding.** On sides $(4,2,6,3)$ at $\beta=2.2$, the new held-out
middle-band mark is $+49.61\pm15.24$ (five SE). The pole adds $0.0435$
and the allowed total is $0.000358$. Both starts reject this finite
surrogate. The weak-coupling tests and calibrated (A) remain unresolved.
[Replication](#independent-sampling-replication) · [Verdict](#verdict)

## Protocol fixed before production

Use periodic isotropic SU(2) with action $A_b=\sum_p(1-\frac12\mathrm{Re}\,\mathrm{Tr}\,U_p)$
and density proportional to $e^{-\beta A_b}$ relative to product Haar.
Use $L=2$, $(n,M)=(2,3),(3,4)$, at $\beta=2.2,4,8$. The first coupling
probes larger fluctuations. The last two match bare couplings used by
GUIDE 2041. Set $u=\beta$ in each trial, $d=11\log 2/(3\pi^2)$,
$a=3d/(2u)$. These sizes allow separate equilibrated fields in all eight
slots. The true input uses odd $L>11$, $t=s,qs$, $q\ge256$, $n=tL^K$,
$M=2L^{6K+r_K}$ and fixed physical $u=4/\bar g(t)^2$ along the
calibration. Already $n\ge26$ and $Ln\ge338$ at the first physical side. Four links
per site at 32 bytes per link need at least 1.67 TB on the $Ln$ box alone. The larger simulated geometry
also changes $M/n$. Size comparisons below have that qualification.

1. Use two independent copies per side $b=(2n,n,2M,M)$, with
   $c=(1,-1,-w,w)$, $w=(n/M)^4$. Form $S=\sum(A_b+A'_b)$ and
   $Q=\sum c_b(A_b-A'_b)^2/2$. Put $X(E)=\langle Q1_{S\le E}\rangle$,
   $P(E)=\langle\int_0^{(E-S)_+}h\rangle$ and
   $B(E)=(a/16)\langle\int_0^{(E-S)_+}g\rangle$ with the exact
   row-2049 kernels. Measure $H=X+P$ and the slack $B-|H|$. In (8)
   the embedded connected Haar tuples cancel at each polynomial degree.
   The common tilt and threshold are functions of $S$ alone, so the
   signed mark measures the net remainder, without assigning a support
   to any individual Wilson field. The pole term $P$ is accounted for
   separately. Also measure the mark on the middle band by differencing
   its two endpoints on the same draws.
2. For each side, coupling and copy use *fresh* hot (Haar) and cold
   (identity) runs for both training and held-out halves. Use independent
   seeds, 1024 heat-bath plus microcanonical warm-up cycles, then save
   action every cycle. Save squared winding every 16 cycles. Each half
   has 32 contiguous blocks. Use 16384 cycles per half for sides 2,3,4,
   4096 for side 6, and 2048 for side 8. Shared side data enter both
   geometries. Split by independent runs to keep the test cuts independent
   of all validation data. A failed chain stays logged and cannot enter.
3. Within each matching block draw 32768 joint tuples with replacement
   from the eight independent streams, using independent slot indices.
   Set cuts to pooled training 20th, 50th and 80th percentiles of $S$,
   at each geometry and coupling. Freeze all three without inspecting
   held-out marks. Check $e^{-2}<E<T$ using row 2049's explicit $C,D,T$.
   This places the cuts above any $E_-=e^{-m_0}$ with $m_0\ge2$.
   These cuts test necessary point conditions only. The measured band
   also tests $|H(E_{80})-H(E_{20})|\le B(E_{20})+B(E_{80})$.
4. Average block estimates. Take the larger standard error (SE) from 32
   blocks or 16 adjacent pairs, for each linear observable and start.
   Keep kernels, thresholds and slot signs together when computing errors.
   Pool starts with equal weights and independent-start errors in quadrature.
   Use five-SE intervals. Check hot against cold, and halves at common cuts,
   for action and squared winding on each stream and for signed threshold
   marks. Use the antisymmetric null $\langle(A_{2n}-A'_{2n})1_{S\le E}\rangle=0$
   at all three held-out cuts for each start. Exchange of the two copies
   gives this null for any $\beta$. Also test the action readout on
   independent Haar fields against mean $6b^4$ and variance $6b^4/4$.
   Require every applicable discrepancy within five combined SE. A failure
   leaves that cell unresolved. Report counts and maxima. Batch errors
   describe sampling uncertainty and are approximate.
5. Reject the finite surrogate at a cut if the same signed excess
   $H-B$ or $-H-B$ has a positive lower five-SE endpoint in both starts.
   For the middle band use the bound in step 3. Call the sampled cuts
   supportive only if both excesses have negative upper endpoints in
   both starts at all three cuts and checks pass. Otherwise report
   unresolved. A positive excess lower endpoint is evidence *against*
   the bound. Even the maximum over these cuts gives only a lower bound
   on the worst excess on the full interval. Neither the raw mark nor
   its middle-band increment by itself bounds $|H|$. Report pooled
   margins and trends at the median, plus all cuts in the data.
   Use differences of margin interval endpoints for conservative trend
   ranges, including when sides are shared.
6. Take the machine numeric lock. Run one numerical worker at niceness
   +10, one BLAS thread, with a 1090-second job stop, a 2 GB RSS stop and
   the Mac memory gate (50% to start, stop below 40%). Store raw actions,
   diagnostics and estimates under `ym4d-actionA-guide/`.

### Source checks and first checkpoint

The numeric lock was acquired before the first Haar field. Each start,
copy and half has its own seed. The two geometries share single-side
streams only across comparisons. The raw files retain individual total
actions and winding checks. All three energy cuts will be written to
`summary/cuts.csv` using training data alone.

I also checked PRs 10114 and 10133 in
`PROBABILITY_SENSITIVE_RETURN_ASTRA.md`, 515–518 (an all-order trace
estimate is requested), PR 10134 in `parts/upper-chain.md`, 343–348
(a physical-volume allowance), and PR 10141 in `research/ym4d/library/in1.md`,
205–216 (a loaded-label hypothesis). None supplies the measured mark.

## What the two signed measurements mean

Row 2049 uses $h(r)=(3d/2)r^2e^{-ur}$ for $r>0$ and
$g(r)=r/[2(1+\log(1/(ur)))^{3/2}]$ for $0<r<1/u$, zero elsewhere.
Its test is $|X(E)+P(E)|\le B(E)$ for every $E$ in $[E_-,T]$ on
each physical side at every sufficiently late cutoff.

At a cut, (A) asks for the mark $X(E)$ to lie in
$[-P(E)-B(E),-P(E)+B(E)]$. The pole requires a *negative* mark to
cancel it. The two sample estimates $H-B$ and $-H-B$ are signed excesses.
Their maximum at one cut is the local excess. A five-SE lower endpoint
for either direction can detect failure. To support a sampled cut,
both upper endpoints must be below zero. This keeps errors on the mark
and its allowance paired. Taking the absolute value of a noisy mark first
would tend to overstate failure.

For the central 60% of the sum law, the signed mark is
$X_{\rm band}=\langle Q1_{E_{20}<S\le E_{80}}\rangle$. Its pole is
$P_{80}-P_{20}$. The allowance on their sum is $B_{20}+B_{80}$, since
the two endpoint residuals may have opposite signs. This weaker band
test follows from (A). Passing it cannot recover either endpoint bound.

The interpretation in terms of supports uses row 2049's Haar identity
(8). At each polynomial degree, the same rooted tuple that embeds on
every box has coefficient proportional to $\sum c_b b^4=0$. Multiplying
by a polynomial of $S$ and summing the marked moments leaves the other
tuples with their signs. At fixed boxes the total energy has compact
support. Continuous ramps approach the cut in the action law, and
polynomials approximate the ramp times $e^{-\beta S}$ uniformly.
Dividing by the common eight-copy normalization gives $X(E)$. Thus
the measured net includes all remaining supports in this representation.
The data do not resolve them by diameter or count. The band isolates
where in total energy that net mark occurs.

For replay, put $r=(E-S)_+$, $z=ur$, $t=\min(1,z)$, and
$v=1-\log t$ for $t>0$. The pole primitive is
$(3d/u^3)[1-e^{-z}(1+z+z^2/2)]$. The envelope primitive is
$(t/u)^2[v^{-1/2}-\sqrt{2\pi}\,\mathrm{erfcx}(\sqrt{2v})]$, with
value zero at $t=0$. The latter follows by substituting $v$ in the
integral of $g$ and integrating by parts. The code uses the regularized
incomplete gamma function for the pole near zero. It averages each
primitive on each joint draw. The block size for errors counts the
original Markov data. The 32768 draws per block share those data.

### Completed sample

All 120 positive-coupling chains finished. They returned 1,327,104
individual actions. Five separate Haar runs returned another 10,240.
All 125 seeds differ. The slowest sampler run took 4.93 s. The minimum
sampled memory level was 65%. The first analysis pass froze the cuts,
then stopped on an argument-name collision in the Haar check. I corrected
the argument name before any held-out mark was read. No chain was dropped
or repeated. [Timing and seeds](../ym4d-actionA-guide/data/timing.csv)

### Primary decision and separate replication protocol

All diagnostics passed. None of the 18 primary cuts or six bands met
the two-start rejection rule. The smaller geometry at $\beta=2.2$
gave a pooled median $H=37.883$ against $B=0.000186$. The lower
five-SE endpoints for $H-B$ were $-5.99$ (cold) and $-0.28$ (hot).
The primary verdict stays unresolved. The cut file had the same
SHA-256 before and after the analysis repair. A separate numerical
path replayed the first held-out block per start and cell. It used
direct band masks and numerical integration of both kernels.

**Replication protocol, set after the primary analysis and before new
chains.** Test only the smaller geometry at $\beta=2.2$, where the
pooled sign calls for an independent check. Keep the original estimators,
hot and cold tests, 32/16 block errors, diagnostics, cut-selection rule
and decision rule. Increase the number of saved cycles per stream by
eight and use new seeds for chains and tuple assembly. Run the Haar
control again on the four sides. Use new independent training halves
to fix the three energy cuts. The replication uses only its own held-out
halves. Run it once, regardless of outcome. Keep its verdict separate
from the six-cell primary survey. No inferred physical coupling or
calibrated box changes.

## Primary measurements

All entries use held-out data. Errors after ± are five SE. The column
$B$ is the necessary allowance at that cut or for that band. Its sampling
error is included in the signed-excess tests. The pooled columns show
precision. The decision uses both starts separately.

| $\beta$ | $(n,M)$ | Median energy | Signed mark $X$ ± 5 SE | Pole $P$ | Total $H$ ± 5 SE | Allowance $B$ |
|---:|:---:|---:|---:|---:|---:|---:|
| 2.2 | (2,3) | 8479.44 | +37.845 ± 29.01 | 0.03746 | +37.883 ± 29.01 | 0.0001858 |
| 2.2 | (3,4) | 29579.46 | +43.835 ± 202.3 | 0.03554 | +43.871 ± 202.3 | 0.0001756 |
| 4 | (2,3) | 3958.45 | −0.7444 ± 3.847 | 0.005824 | −0.7386 ± 3.847 | 0.00002903 |
| 4 | (3,4) | 13766.95 | +3.500 ± 30.80 | 0.005980 | +3.506 ± 30.80 | 0.00002960 |
| 8 | (2,3) | 1906.10 | −0.04389 ± 0.7209 | 0.0007331 | −0.04315 ± 0.7209 | 0.000003655 |
| 8 | (3,4) | 6628.66 | −0.4623 ± 6.935 | 0.0007608 | −0.4615 ± 6.935 | 0.000003767 |

| $\beta$ | $(n,M)$ | Central-band mark $X_{\rm band}$ ± 5 SE | Band pole | Band total ± 5 SE | Endpoint allowance sum |
|---:|:---:|---:|---:|---:|---:|
| 2.2 | (2,3) | +40.008 ± 36.74 | 0.04336 | +40.052 ± 36.74 | 0.0003672 |
| 2.2 | (3,4) | +23.015 ± 238.2 | 0.04373 | +23.059 ± 238.2 | 0.0003526 |
| 4 | (2,3) | +0.1855 ± 3.607 | 0.007237 | +0.1927 ± 3.607 | 0.00005844 |
| 4 | (3,4) | +4.709 ± 31.97 | 0.007215 | +4.716 ± 31.97 | 0.00005928 |
| 8 | (2,3) | +0.05256 ± 0.8338 | 0.0009043 | +0.05346 ± 0.8338 | 0.000007339 |
| 8 | (3,4) | −0.2245 ± 6.942 | 0.0009059 | −0.2236 ± 6.942 | 0.000007505 |

The held-out band masses range from 0.597 to 0.603. All energies lie
above $e^{-2}$ and below the stated $T$. On side 2 the positively
oriented links based at adjacent sites remain distinct even when they
join the same two sites. The simulation sums all $6b^4$ faces. Row
2049's small-energy density argument assumes $b\ge3$. The endpoint
check on this proxy uses the numerical range only. [Frozen cuts and
$T$](../ym4d-actionA-guide/summary/cuts.csv) · [All point and band
estimates](../ym4d-actionA-guide/summary/decision.csv)

### How the margin changes

At the median, the smaller geometry gives pooled slacks of −37.883,
−0.7386 and −0.04315 at $\beta=2.2,4,8$. In action units the increase
from 2.2 to 4 is +37.14 with five-SE endpoint range [4.29, 66.89].
From 4 to 8 it is +0.695 with range [−0.764, 4.59]. The first change
is resolved by the pooled trend estimate. The change over the two weak
trial couplings is unresolved. These comparisons follow $u=\beta$
with a new median at each coupling.

For the larger geometry the three median slacks are −43.87, −3.506
and −0.4615. All its coupling-change ranges contain zero. At fixed
$\beta=2.2,4,8$ the larger-minus-smaller changes are −5.99, −2.77
and −0.418. Their ranges are [−237.27, 66.89], [−34.31, 4.59] and
[−7.40, 0.765]. Thus the data resolve no physical size trend. Increasing
the geometry raises the median five-SE width at fixed coupling by a
factor of about 7–10. On the smaller geometry from 4 to 8 the budget
shrinks almost eightfold, while the error on $H$ shrinks only about
fivefold. At $\beta=8$ that error is still about 197,000 allowances
on the smaller geometry. [Changes and shared-side ranges](../ym4d-actionA-guide/summary/trend.csv)

### Checks

All ten distinct Haar moment comparisons pass (largest 1.66 SE). Each
uses the known Haar mean for the variance readout. The 36 held-out
exchange-null tests reach 1.87 SE. For the mark, the 48 start comparisons
and 48 half comparisons reach 1.95 and 2.46 SE. The largest action
or squared-winding discrepancy is 3.14 SE. Some single-side checks
appear under both geometries. The code resamples only within a block,
forms both signed excesses there, and uses the larger batch error.
The number of resampled tuples is never the number of independent
fields used in an error bar. [Diagnostic counts](../ym4d-actionA-guide/summary/diagnostics.csv)

The separate readout used the same block data and independent formulas.
Across 48 replay entries the largest discrepancies for $X,P,B$ were
$1.14\times10^{-13}$, $6.94\times10^{-17}$ and $5.53\times10^{-15}$.
This checks the calculation after sampling. Hot/cold and winding tests
probe equilibration only for the observables measured. [Numerical replay](../ym4d-actionA-guide/summary/replay.csv)

The [sampler](../ym4d-actionA-guide/sample.cpp) writes one raw action per
cycle. In the filenames, the integer after B is ten times the bare coupling,
s0/s1 are cold/hot, h0/h1 are training/held-out and c0/c1 select the two
independent copies. From the checkout root, use a fresh scratch directory. The
[analysis runner](../ym4d-actionA-guide/analysis.sh) regenerates the cuts,
per-start errors, decisions and replay from the saved gzip files.

```sh
job=.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-actionA-guide
scratch=$(mktemp -d /tmp/sa-gap-actionA-replay.XXXXXX)
sh "$job/analysis.sh" "$scratch"
sh "$job/analysis.sh" "$scratch" replication
```

## Independent sampling replication

The 32 new Wilson chains returned 3,407,872 actions. The four new
Haar controls returned 8,192. The slowest run took 17.54 s. The lowest
memory reading during sampling was 61%. The largest null discrepancy
was 1.99 SE, the largest Haar discrepancy 2.38 SE, and the largest
start or half discrepancy 2.94 SE. The two starts alone clear the
positive-excess rule at every cut and on the band. Each uses only its
own new held-out marks. [New chains](../ym4d-actionA-guide/replication/data/timing.csv) ·
[New checks](../ym4d-actionA-guide/replication/summary/diagnostics.csv)

| Cut or band | Signed mark $X$ ± 5 SE | Pole $P$ | Total $H$ ± 5 SE | Allowance $B$ | Cold lower endpoint of $H-B$ | Hot lower endpoint of $H-B$ |
|:---|---:|---:|---:|---:|---:|---:|
| $E_{20}=8409.31$ | +13.215 ± 6.150 | 0.01441 | +13.230 ± 6.150 | 0.00007206 | +2.717 | +6.475 |
| $E_{50}=8479.44$ | +37.151 ± 12.760 | 0.03608 | +37.188 ± 12.760 | 0.0001791 | +16.557 | +21.874 |
| $E_{80}=8549.71$ | +62.824 ± 18.609 | 0.05792 | +62.882 ± 18.610 | 0.0002859 | +34.011 | +39.620 |
| $(E_{20},E_{80}]$ | +49.608 ± 15.243 | 0.04351 | +49.652 ± 15.243 | 0.0003579 | +27.105 | +29.459 |

The new central band contains 59.97% of the held-out sum law. Its
signed mark has the same sign as the pole. At the median the required
mark interval is about [−0.036262, −0.035904]. The measured five-SE
interval is [+24.39, +49.91]. The pooled median slack is −37.1873
with five-SE range [−49.95, −24.43]. The band slack has range
[−64.89, −34.41]. These are finite action-unit deficits.
[Replication decisions](../ym4d-actionA-guide/replication/summary/decision.csv) ·
[Per-start errors](../ym4d-actionA-guide/replication/summary/estimates_22_2.csv) ·
[Arithmetic replay](../ym4d-actionA-guide/replication/summary/replay.csv)

## Verdict

**The finite surrogate fails at $\beta=2.2$ on $(n,M)=(2,3)$ with
$u=\beta$.** Fresh hot and cold chains locate the excess inside the
populated middle energies. It survives differencing the outer cuts,
so the middle band itself contributes to the failure. The primary
survey leaves the larger geometry and both weak trial couplings
unresolved. Only the smaller geometry's change from 2.2 to 4 is
resolved among adjacent coupling changes. No size trend is resolved.

**The calibrated input (A) remains unresolved.** The failed finite
case uses $L=2$, a trial pole and four small boxes. Its violation does
not reach either required physical side at a late cutoff. There is no
upper bound from the sampled cuts on the rest of an interval. Nothing
here discharges or refutes the weak-side cubic step. All arithmetic
and sampling have GUIDE weight only.

RESULT: At $\beta=2.2$ on sides $(4,2,6,3)$ the signed central-band mark is $+49.61\pm15.24$ (five SE). With the pole included the necessary allowance is 0.000358, and both starts exceed it. The weaker couplings, the size trend and row 2049's calibrated (A) remain unresolved.
