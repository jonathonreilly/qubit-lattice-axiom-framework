# Repo search

Row 2041. Research GUIDE at `fc5a83f78`. The lead's November 8 search covered main and PRs 10114, 10133, 10134 and 10141. It predates CUB. Row 2035 reports a later search for the matched estimate. Main's twist port, lines 73–75 and 103–109, concerns wrapping on twisted tori. It gives no susceptibility for these periodic cubes. The target-specific prior is absent. The pinned open registry has no susceptibility or CUB-SEED entry. Row 2032 supplies the four-box signs and row 2035 supplies the susceptibility test and the free subtraction. I use both. The question here is the size of the remaining interacting term.

The four-box measurement leaves the comparison unresolved. Its five-SE error is 12 to 22 budgets. The finite tests below have no proof weight.

A phrase search outside this lane on main (`8b11ae2bb`) and the four local PR refs found no named interacting susceptibility comparison, matched four-box estimate or row-2041 guide. The soft-route return note (PRs 10114 and 10133, identical blob, lines 515–518) asks for all-order trace estimates. PR 10134's upper chain, lines 343–348, allows a physical-volume error. PR 10141's IN1, lines 157–159 and 205–216, names missing genealogy and label bounds. None gives this measurement. The November digest's free covariance concerns a block projection. The free subtraction needed here is already in [row 2035, (5)](gap-cub6-astra62.md#which-two-plaquette-terms-still-need-comparison). [Row 2034](gap-step1-cub-check-opus.md) checks the box signs and coupling units of [row 2032, (1) and (6)](gap-step1-cub-astra62.md). It distinguishes fixed boxes from the calibrated limit.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the torus and shifted Haar density in CA-I 405–421, 452–480. The outline at 384–392 identifies the constant source with a bare coupling shift. Lines 1733–1763 and 2019–2035 give the free projection and the Gaussian contraction. CA-I 56343–56368 states the hypotheses of the running estimate and flags an incomplete input. Sources are at revision `31a47c543775`.

## What four boxes measure

Write $V_b(B)=\mathrm{Var}_{b,B}(A)$ for the **total** action variance. Use $C f=f(LN)-f(N)-[f(qLN)-f(qN)]/Q$, $Q=q^4$. The two row-2035 comparisons have the same auxiliary pair. Its coefficient cancels in $C$ since $(qN/M)^4/Q=(N/M)^4$. So do all terms affine in $b^4$, including the full oscillator variance $9(b^4-1)/(2B^2)$. Thus $CV$ measures a signed combination of the retained interacting covariances including all separations. No assumption that a small cube approximates the bulk is needed. No boundary selection is made.

Set $d=11\log L/(3\pi^2)$, $P_u(y)=3d/(u+y)^3$, $a(u)=3d/(2u)$, $u_t=4/x_t$. The two bounds (S), by the triangle inequality, require
$$
 \int_0^\infty y\left|CV(\beta+y)+P_{u_s}(y)-P_{u_{qs}}(y)/Q\right|dy
 \le H=[a(u_s)+a(u_{qs})/Q]/8 .
$$
Each test below is a **lower** bound on the left. A violation at an admitted calibration would reject at least one of the two comparisons there. The four boxes cannot distinguish which one. A pass cannot establish either bound.

## Design fixed before production

Use $N=L=2$, $q=3$, $Q=81$. The four sides are 2, 4, 6 and 12. This gives four distinct periodic Wilson measures with at most 82,944 links. The original problem requires odd $L>11$, $q=L^i\ge256$, $N=2L^{m+K}$, $m\ge1$. Even the crude lower bound $qLN\ge256\cdot13\cdot26$ makes one explicit field infeasible. Use baseline $\beta=4,6,8$ and trial $u_s=\beta$, $u_{qs}=\beta-11\log(q)/(3\pi^2)$. This is a specified one-loop shift across the box sizes. Both coordinates are positive and obey $x_{qs}\le2x_s$. They do not measure a renormalized coupling or trace a physical fixed-$x_t$ cutoff sequence.

1. Integrate on $I_1=[\beta/2,\beta]$, $I_2=[\beta,3\beta]$ with constant weights $c_1=\beta/2$, $c_2=\beta$. For endpoints $l,r$ in shift units the retained integral is $J_i=c_i C[\langle A\rangle_{\beta+l}-\langle A\rangle_{\beta+r}]$, since $-\partial_B\langle A\rangle=V$. This has no source-grid integration bias. Add the integrated reference $p_i=c_i(3d/2)[(u+l)^{-2}-(u+r)^{-2}]$ at $u_s$, less the same at $u_{qs}$ divided by $Q$. Write $R_i=J_i+p_i$ with $p_i$ henceforth the combined reference. The infinite norm is at least $|R_1|+|R_2|$ since $c_i\le y$. Also record point susceptibilities from the stored total actions. Point values have no decision weight.
2. Run independent Haar-hot and identity-cold heat-bath chains with one over-relaxation sweep per cycle. Discard warmup. Use deterministic, distinct seeds by box, source and start. Split each trajectory in time. Use half 1 to select the two signs of $R_i$ from the pooled starts. Apply those signs unchanged to half 2. For the trend use the same fixed positive weight in both bins at every coupling. Its margin is $H-|R_1+R_2|$. An increase or decrease requires a five-SE interval for the change that excludes zero, allowing for shared endpoints and the absolute value. Otherwise report unresolved.
3. For error bars take the larger standard error from 8 and 16 contiguous batches per half of each independent chain. Combine linear coefficients at every shared endpoint before computing errors. Combine independent streams in quadrature. Report estimate plus or minus five standard errors (SE). Compare starts and halves for integrated contrasts. Also check mean action and squared winding-loop means per stream to detect hot-start trapping. A difference beyond five combined SE flags the affected grid. For the null control, independent Haar links at $B=0$ give $E A=6b^4$, $V=6b^4/4$. Test the action and variance against these values and their four-box cancellation. A failed control or consistency check makes a decision unresolved.
4. Reject the **finite trial** only if the selected projection exceeds $H$ by five SE on half 2, separately for both starts, with consistent halves and passing controls. If all checks pass and no such excess occurs, report “not refuted by the tested directions.” An interval crossing the budget leaves the size of the margin unresolved. No upper bound on the full norm is measured. A finite-trial rejection cannot refute the late-cutoff statement.

Production counts and time limits will be set from timing only. The block data, scripts and run records for this guide are under `ym4d-suscept-guide/`.

The timing-only pilot discarded its configurations and observations. Nine cycles on side 12 took 0.112 s. The memory gauge and kernel interface both reported 65% free. Each start will use 128 equal blocks. Use 1,048,576 measured cycles on sides 2 and 4 and 16,384 on sides 6 and 12 per positive source. The large-box coefficients are 1/81. Discard 4,096 cycles on each box. Hot starts at high $B$ can retain slow winding modes. Record the action at every cycle and the mean squared winding trace every eight cycles. The Haar null uses 4,096 independent fields per start and size. Each field gives all six plaquette orientations. At $B=0$ distinct plaquettes have a link that occurs only once in their product, even on side 2. A normalized SU(2) trace has second Haar moment 1/4. This gives the null variance above.

## Run record

The sparse checkout omitted the lock helper. The runner reads the helper from the pinned git blob into scratch and uses the shared machine lock. Both the timing pilot and production acquired that lock. Production began 2026-12-01 at 15:46 UTC. The sampler reuses the periodic SU(2) update from `runs/gap-descent-mc-astra/su2_guarded.cpp`. It sums $1-\mathrm{Re}\,\mathrm{tr}(U_p)$ directly. The coefficient $B$ is absent from the measured action. Each positive-source cycle uses a heat-bath sweep and a reflection about the local staple. The sampler checks system free memory and peak RSS at least every eight cycles and stops before 20 minutes. It saves 128 block means for the action, its square, and squared winding traces. The protocol uses the full covariance in (S). The good-boundary indicator later in row 2035 requires embedded collars that the small cubes cannot hold.

For an implementation check after production, compare one link change to its staple and check conservation of the total action under a reflection sweep, including on side 2. Test the heat-bath mean at staple forces 0.5, 6, 32 and 150 against the one-dimensional tilted Haar integral at five SE. This checks the positive-coupling update separately from the independent-field null. For the trend, the reported projected margin is an **upper** bound on the actual available margin. Its sampling interval describes the chosen projection only.

The fixed positive direction has a simple sensitivity check. For the small-box pole alone its bins collect $7a(u_s)/72$ and $3a(u_s)/16$, or $41a(u_s)/144$ in total. The allowance for that box is $a(u_s)/8$. Thus this short source window could detect a missing pole if the sampling error were small enough. Write $J=J_1+J_2$ and $p=p_1+p_2$. The interval for the retained covariance integral predicted by the two comparisons is $[-p-H,-p+H]$. The table below compares $J$ to this interval in absolute action units.

At fixed $u_s=\beta$, the entire allowed range $u_{qs}\ge\beta/2$ makes only a small change to this test. Its pole integral decreases with $u_{qs}$. At $u_{qs}=\beta/2$ the two bins collect $(5/18+160/441)a(u_s)$ before the factor $1/81$. The allowance changes by at most $2a(u_s)/(8\cdot81)$. Hence changing the large-box coordinate anywhere in the allowed range moves the positive-direction margin by less than $0.089$ times the small-box allowance $a(u_s)/8$. This does not calibrate $u_s$ itself.

At 16:16 UTC all eight null chains and all hot/cold pairs at $B=6,8,9$ had finished. The two side-12 chains at $B=9$ took about 164 s each. The remaining positive sources at that checkpoint were $12,16,24,32$. The pilot timing fixed the counts. Production data did not change them.

## Reproduction

Run from the pinned checkout root on macOS. The first command below rebuilds all tables from the retained block moments in a fresh directory. The last two lines repeat production with the recorded seeds in a fresh directory. Each entry point takes the shared numeric lock.

```sh
g=.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-suscept-guide
sh "$g/analyze.sh" "$g/data" "$(mktemp -d /tmp/suscept-tables.XXXXXX)"
scratch=$(mktemp -d /tmp/suscept-repeat.XXXXXX)
DATA_DIR="$scratch/data" sh "$g/run.sh" "$scratch"
```

The block CSVs contain the number of measurements and means of $A$, $A^2$ and squared winding trace. There is no need to rebuild the lattice fields for the tables. For the point estimates on the held-out half, subtract the product of the two independent starts' mean actions from their pooled second moment. This avoids subtracting a noisy mean squared from the same chain. Linearize this product about the two sample means for its SE. For the Haar null, center on the known mean. An independent arithmetic replay reads the decimal block means as fractions and reconstructs each bin with the unscaled $Q$ of row 2032.

## Measurements

Production ended at 16:53 UTC. All 64 chains finished, with 29,818,880 positive-source measurements and 32,768 independent Haar fields. The longest chain took 165.5 s. The lowest free-memory reading at a chain end was 64%. The sampler did not trigger a memory stop. The following values use half 2 only. The starts are pooled unless shown separately.

| Baseline $\beta$ | Trial $x_s$ | Measured retained integral $J$ ± 5 SE | Required interval for $J$ | Budget $H$ | Five-SE width on one side, in budgets |
|---:|---:|---:|---:|---:|---:|
| 4 | 1 | −0.00990 ± 0.14657 | [−0.03934, −0.01487] | 0.01224 | 12.0 |
| 6 | 2/3 | +0.00640 ± 0.13789 | [−0.02623, −0.00993] | 0.00815 | 16.9 |
| 8 | 1/2 | +0.01254 ± 0.13363 | [−0.01968, −0.00745] | 0.00611 | 21.9 |

Each measured interval contains the entire required interval. Even the sign of $J$ is unresolved. As a check on the readout, the direct held-out point contrast $CV(B)$ was $-0.05975\pm1.25398$ at $B=8$ and $-0.00391\pm0.06683$ at $B=32$ (five SE). Each individual variance is positive. The contrast subtracts extensive terms and can have either sign. The endpoint estimator above integrates the same covariance over an interval. [Point estimates on each cube](../ym4d-suscept-guide/summary/points.csv) · [Both source bins](../ym4d-suscept-guide/summary/bins.csv)

The next table gives the actual decision test. Half 1 chose the displayed signs. Each lower endpoint on half 2 must exceed $H$ to reject. Neither start cleared it at any coupling.

| $\beta$ | Bin signs | Cold projection [five-SE interval] | Hot projection [five-SE interval] |
|---:|:---:|---:|---:|
| 4 | +,+ | +0.0380 [−0.1926, +0.2685] | −0.0036 [−0.1846, +0.1774] |
| 6 | +,+ | +0.0316 [−0.1533, +0.2165] | +0.0174 [−0.1872, +0.2219] |
| 8 | +,− | +0.0554 [−0.3026, +0.4134] | −0.0379 [−0.3621, +0.2864] |

The largest absolute deviation among the 40 Haar checks was 2.32 SE. The largest discrepancy among the 256 action and winding comparisons was 2.86 SE. The 36 tests of starts and halves for the projected integrals reached 1.85 SE. The link-change and reflection tests agreed within $3.8\times10^{-12}$. All four tilted Haar means agreed within 1.56 SE. These diagnostics concern mixing and normalization of the measured observables. The batch intervals are sampling-error estimates. [Diagnostics](../ym4d-suscept-guide/summary/checks.csv) · [Decision projections](../ym4d-suscept-guide/summary/projections.csv) · [Sampler checks](../ym4d-suscept-guide/summary/sampler.txt)

The separate arithmetic replay first stopped on a variable-name collision in the checker. After the correction, it reproduced all 12 bin estimates (three couplings, two bins, both halves) from the saved blocks within $7.5\times10^{-14}$. No chain was rerun or discarded. [Replay result](../ym4d-suscept-guide/summary/crosscheck.txt) · [Chain counts, seeds and times](../ym4d-suscept-guide/data/timing.log)

## Margin toward weaker coupling

| $\beta$ | Fixed-direction margin $H-\lvert J+p\rvert$ | Five-SE range for this margin |
|---:|---:|---:|
| 4 | −0.00496 | [−0.15153, +0.01224] |
| 6 | −0.01633 | [−0.15422, +0.00815] |
| 8 | −0.02000 | [−0.15363, +0.00611] |

Doubling $\beta$ nearly halved the prescribed budget, from 0.01224 to 0.00611. The estimated margin changed by −0.01503. Its five-SE range for the change, including the shared $B=16$ endpoint, is [−0.16587, +0.15764]. Both adjacent changes also span zero. The measured noise stays nearly constant in action units as the budget shrinks. No slope or power law for the interacting margin is resolved. The absolute value in the margin can itself make a noisy estimate look negative. [Changes with shared-source errors](../ym4d-suscept-guide/summary/trend.csv)

## Verdict

**Not refuted by the tested directions.** The uncertainty exceeds the budget at every trial coupling. The data also permit a retained covariance outside the budget. They give no upper bound on the full source norm. The separate calibrated comparisons, the cutoff-uniform step (6) and CUB-SEED remain open. This is numerical research with no proof weight.

RESULT: The four-box Wilson GUIDE is unresolved. Neither the trained source directions nor the fixed direction resolve a budget violation. The change in the projected margin from $\beta=4$ to 8 is −0.01503 with five-SE range [−0.16587, +0.15764]. No calibrated margin trend or proof status follows.
