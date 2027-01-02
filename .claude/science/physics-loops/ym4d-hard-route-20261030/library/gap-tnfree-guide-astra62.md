# Repo search

FINISH 2027, pinned at e63c99e0b. GUIDE research only. The lead's brief identifies row 1995 as the source of the free kernel definition and the one-draw Fourier test. Row 2006 supplies a stronger local test in a pinned outer law. Row 2020 B.4 locates the gap between that law and the cylinder hypothesis. The dated repository search covers earlier targets. The row-specific prior file is absent. The open registry has no TN-free or TNFREE match.

The closest off-lane hit in the November 8 digest is PR 10114, MASS_GAP_LOCAL_BLOCK_ASTRA.md, lines 106–149 (also listed on PR 10133). I fetched the PR head and checked that passage. It supplies the single-link Bessel ratio used in the null control and a one-step Wilson-loop correlation test. Its operator acts on a different observable and does not estimate the free-end influence matrix.

Plan: check the source of the local test, specify a free slab and a separate base-law test, freeze controls and thresholds, then run and record the finite-volume measurements.

The full-read outline index (chunk 02, rows for 2197–2208 and 2315–2328), its obligations and the CA index have no match for the named free-end criterion. The outline defines the one-bond convolution and the layer transfer operator in those ranges. Credit for that setting goes to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text (31a47c543775). Row 1995 supplies the free-end criterion and its implication TN-M1r (1). Row 1995 A0 and A1 already tested single outer draws at 1.02 with linear modes. The following measurements use the trace of the direct link and four staples from row 2006, equations (4) and (8). They need neither mode selection nor spatial self-averaging. The search brief names no additional main or PR file for this target.

## Estimator and decisions fixed before production

Fix the test pin x and the left end y. For n = 1 draw v from the 3D Wilson law with field βy. For n = 2 evolve two slices (v,t) jointly with exponent β[S(v)+S(t)+〈y,v〉+〈v,t〉]. Keep v. The last slice has no pin. For (a), freeze v and take two independent replicas U,U′ of the inner law with field β(x+v). For (b), omit the entire outer experiment and use the inner field βx. In all cases the inner plaquette coupling is β.

Let T(U) be the sum of the four directed staples at each link. Average dots over all positively oriented links. Measure H = U·U′, p = [U·T(U)+U′·T(U′)]/8 and J = [U·T(U′)+U′·T(U)]/8. Set B = β[1-H+4(p-J)]/(2√3). Its **population mean** is a lower test for α = ‖ā‖ in (a), and for b₀ = ‖b̄‖ in (b). To see the direction, sum row 2006 (4) over five edge-disjoint paths for each source link. Cross replicas give the products of conditional means at fixed field. For (a), an entry's outer mean is at most its root mean square under this specific free kernel. For (b), it is at most the entry supremum at fields βx. Test the resulting matrix on the constant unit vectors on both sides. This averages over links and needs no symmetry of x or y. Report 4 max(0,E B)² for (a), and max(0,E B) for (b). The factor four and square apply after the outer expectation.

End menu, fixed per size. Baselines are x=y=1 (flat), x=1 with y flipping direction 3 (pattern a), and two fixed independent link-Haar fields (rough). For (b) use the flat, pattern-a and first rough fields separately. Search a finite menu of additional directions: all-centre opposition, frustrated quaternion axes with opposite ends, opposite rough ends, opposite centre bands, and a fixed perturbed opposite rough pair. Use the largest training mean within the added menu for each size, coupling and depth, and separately for (b). Test that winner and all three baselines on fresh random streams. The far end stays free even when the test pin and the left end oppose each other.

Use 16 independent blocks per candidate in the training half and 16 new blocks per tested candidate in the held-out half. Alternate hot (independent Haar links) and cold (identity) initial states for the entire block including both replicas. Each block gets a fresh outer chain, 64 outer slab sweeps, 64 inner burn sweeps, then 32 measurements two sweeps apart. Check a direct plaquette against the staple formula. For each held-out cell take mean B ± five ordinary block SE, then transform both endpoints monotonically as above. Check the hot/cold difference and the paired early/late difference (first versus last 16 reads) against five SE of that difference, with a 0.005 absolute tolerance on B added for these diagnostics only. SE uses independent blocks, never links or sweeps. Estimates at distinct cells have pointwise, approximate intervals.

Null control at each size: remove the spatial plaquette interaction only, use flat x=y, n=1, hopping β=1.02. Then v has the single-link tilt β, and each inner link given v has tilt k=β|1+v|. Products on the three other links are independent of the tested link, so E(p-J)=0. E H is the outer average of [I₂(k)/I₁(k)]². Compare the unsquared B with this reference within five block SE on fresh blocks. For a second check compare the average real component of v with I₂(β)/I₁(β) within five SE. Subtracting a second replica at a different field would spoil the first check.

For each coupling, NO ROOM if any valid held-out (a) lower endpoint exceeds 1. ROOM requires every tested (a) upper endpoint below 0.8, passing controls and complete required coverage. Otherwise UNRESOLVED. A failed null invalidates its size. A failed split invalidates its cell. For (b), the actual threshold κ₊(α)=(1+√(1−4α²))/(2α) exists for 0<α<1/2 and exceeds 1. Report the measured lower tests for b₀ separately. Even an upper endpoint below 1 for a lower test cannot establish (b). If a valid lower test already excludes (a) at GUIDE level, there is no joint admissible threshold at that witness. Finite-box verdicts concern the tested boxes only; an arbitrary lower size cutoff n₀ in TN-free needs a large-size argument.

Run order: 4, 6, then 8 if timing permits. For 8, use the 6-side timing scaled by (8/6)³ per coupling and enforce 20 minutes per size/coupling batch, including its selection. One nice, single-thread numerical process under the machine lock. Require 50% free before launch, stop below 40% free or at 2 GB RSS. All intervals and decisions are GUIDE only.

## Run record

The first acquisition returned code 2. The machine lock named a different holder doing a kernel replay. No numerical block ran on that attempt. The launcher waits and retries. Row 2008's compiled unit-quaternion sampler, periodic box and four staples are reused. Row 2006 supplies the conditional replica observable. The run uses a serial swept-link heat bath.

Source check for the slab: outline GL13–GL14 (2456–2498) gives the transported spatial link and the two conditional hopping factors. CA-I 559–577 gives Wilson gauge invariance, and 2704–2712 specifies the limits of the account's claims. These sources set the model. The numerical test and the cylinder implication have the lane provenance above.

The machine granted this job its own lock at 13:30:24 UTC. The side-4 null passed. With n=2 and all-centre opposition, the side-4 held-out five-SE lower endpoints were 1.124, 1.369 and 1.722 in order of increasing coupling. Side 6 followed; its first coupling took 8.87 seconds.

All nine size/coupling batches finished. On side 6 they took 8.87–9.23 seconds each. The side-8 projections were below 22 seconds and the observed times were 20.86, 21.33 and 21.92 seconds. The lowest sampled free memory was 65% and peak RSS was 31,965,184 bytes. The launcher released its own lock. All three nulls and all 108 held-out hot/cold and early/late checks passed. The largest absolute split on B was 0.00840 between starts and 0.01044 between time halves. The direct plaquette check passed in every block.

The raw data include both halves and the null. The checker reconstructed every mean and interval from H, p and J, found 5,232 distinct block seeds in 327 cells, and matched every search winner to its training half. Each cell estimates an equilibrium quantity after finite warm-up. These checks do not bound residual mixing bias. The five-SE intervals are pointwise sampling diagnostics.

[Block data](../ym4d-tnfree-guide/blocks.csv) · [Cell statistics](../ym4d-tnfree-guide/cells.jsonl) · [Lock and timing log](../ym4d-tnfree-guide/run.log) · [Launcher](../ym4d-tnfree-guide/run.sh) · [Sampler](../ym4d-tnfree-guide/sample.cpp) · [Design and analysis](../ym4d-tnfree-guide/run.py) · [Raw-data check](../ym4d-tnfree-guide/check.py)

To replay, set TNFREE_DATA to the absolute path of a new empty directory and run `bash ym4d-tnfree-guide/run.sh` from the lane folder. With the same environment, `python3 ym4d-tnfree-guide/check.py` checks the new data. With TNFREE_DATA unset, the checker and table script read the saved production data. The optional output-directory setting was added after production.

## Held-out measurements

Each entry is the test mean on its stated scale, followed by the transformed five-SE interval. Columns flat, pattern a and rough were fixed in advance. Only the last column used training data to choose an end. An asterisk marks a failed split. The JSON lines preserve the unsquared B, its SE and both split diagnostics.

### TN-a, free depth 1, lower test for 4α²

| β | Side | Flat | Pattern a | Rough | Search winner | Winner on held-out data |
|---:|---:|---|---|---|---|---|
| 1.02 | 4 | 1.002 [0.973, 1.031] | 1.048 [1.008, 1.089] | 1.078 [1.044, 1.112] | axes | 1.148 [1.104, 1.194] |
| 1.02 | 6 | 0.995 [0.970, 1.020] | 1.041 [1.026, 1.055] | 1.086 [1.070, 1.103] | all-opposed | 1.143 [1.127, 1.159] |
| 1.02 | 8 | 0.995 [0.978, 1.012] | 1.046 [1.035, 1.056] | 1.086 [1.074, 1.098] | all-opposed | 1.149 [1.133, 1.165] |
| 1.10 | 4 | 1.150 [1.104, 1.197] | 1.259 [1.220, 1.298] | 1.311 [1.276, 1.346] | axes | 1.388 [1.342, 1.435] |
| 1.10 | 6 | 1.170 [1.147, 1.194] | 1.243 [1.221, 1.265] | 1.309 [1.278, 1.340] | axes | 1.400 [1.380, 1.420] |
| 1.10 | 8 | 1.165 [1.150, 1.181] | 1.252 [1.239, 1.265] | 1.310 [1.293, 1.327] | axes | 1.405 [1.390, 1.419] |
| 1.20 | 4 | 1.394 [1.350, 1.438] | 1.519 [1.470, 1.569] | 1.632 [1.588, 1.676] | axes | 1.762 [1.706, 1.818] |
| 1.20 | 6 | 1.365 [1.340, 1.390] | 1.536 [1.512, 1.561] | 1.627 [1.603, 1.651] | all-opposed | 1.771 [1.736, 1.806] |
| 1.20 | 8 | 1.380 [1.358, 1.403] | 1.521 [1.504, 1.537] | 1.626 [1.611, 1.641] | all-opposed | 1.769 [1.751, 1.786] |

### TN-a, free depth 2, lower test for 4α²

| β | Side | Flat | Pattern a | Rough | Search winner | Winner on held-out data |
|---:|---:|---|---|---|---|---|
| 1.02 | 4 | 0.999 [0.961, 1.038] | 1.059 [1.020, 1.098] | 1.097 [1.065, 1.128] | all-opposed | 1.153 [1.124, 1.182] |
| 1.02 | 6 | 0.985 [0.966, 1.005] | 1.041 [1.026, 1.056] | 1.086 [1.071, 1.101] | rough-opposed | 1.148 [1.129, 1.167] |
| 1.02 | 8 | 0.995 [0.984, 1.006] | 1.046 [1.034, 1.057] | 1.081 [1.066, 1.095] | bands | 1.147 [1.137, 1.157] |
| 1.10 | 4 | 1.152 [1.113, 1.193] | 1.248 [1.216, 1.282] | 1.318 [1.285, 1.351] | all-opposed | 1.411 [1.369, 1.454] |
| 1.10 | 6 | 1.165 [1.135, 1.196] | 1.254 [1.237, 1.272] | 1.307 [1.283, 1.331] | all-opposed | 1.400 [1.375, 1.425] |
| 1.10 | 8 | 1.162 [1.146, 1.179] | 1.252 [1.241, 1.264] | 1.310 [1.302, 1.318] | all-opposed | 1.396 [1.379, 1.413] |
| 1.20 | 4 | 1.348 [1.279, 1.420] | 1.524 [1.474, 1.575] | 1.642 [1.584, 1.701] | all-opposed | 1.790 [1.722, 1.859] |
| 1.20 | 6 | 1.369 [1.336, 1.402] | 1.521 [1.501, 1.542] | 1.616 [1.580, 1.652] | all-opposed | 1.774 [1.744, 1.805] |
| 1.20 | 8 | 1.367 [1.353, 1.382] | 1.527 [1.507, 1.547] | 1.632 [1.608, 1.656] | bands | 1.767 [1.750, 1.784] |

### TN-b, base law, lower test for b₀

| β | Side | Flat | Pattern a | Rough | Search winner | Winner on held-out data |
|---:|---:|---|---|---|---|---|
| 1.02 | 4 | 0.546 [0.539, 0.554] | 0.544 [0.536, 0.551] | 0.550 [0.540, 0.559] | axes | 0.552 [0.543, 0.561] |
| 1.02 | 6 | 0.547 [0.542, 0.552] | 0.545 [0.538, 0.551] | 0.548 [0.544, 0.553] | axes | 0.553 [0.547, 0.558] |
| 1.02 | 8 | 0.546 [0.543, 0.548] | 0.546 [0.543, 0.549] | 0.550 [0.547, 0.553] | axes | 0.554 [0.551, 0.557] |
| 1.10 | 4 | 0.600 [0.591, 0.609] | 0.602 [0.593, 0.612] | 0.610 [0.603, 0.617] | axes | 0.614 [0.604, 0.623] |
| 1.10 | 6 | 0.601 [0.595, 0.606] | 0.600 [0.595, 0.605] | 0.608 [0.602, 0.613] | axes | 0.614 [0.609, 0.618] |
| 1.10 | 8 | 0.601 [0.597, 0.604] | 0.601 [0.597, 0.605] | 0.608 [0.605, 0.611] | axes | 0.613 [0.609, 0.616] |
| 1.20 | 4 | 0.672 [0.666, 0.679] | 0.670 [0.661, 0.680] | 0.686 [0.674, 0.698] | axes | 0.692 [0.682, 0.702] |
| 1.20 | 6 | 0.673 [0.667, 0.678] | 0.672 [0.667, 0.677] | 0.686 [0.681, 0.692] | axes | 0.691 [0.686, 0.696] |
| 1.20 | 8 | 0.671 [0.667, 0.676] | 0.672 [0.669, 0.676] | 0.684 [0.680, 0.687] | axes | 0.692 [0.689, 0.696] |

### Independent-link null

| Side | B, estimated | B, reference | Five SE | Outer mean | Outer reference | Five SE | Check |
|---:|---:|---:|---:|---:|---:|---:|---|
| 4 | 0.25542 | 0.25609 | 0.00616 | 0.26273 | 0.24462 | 0.03606 | pass |
| 6 | 0.25452 | 0.25609 | 0.00414 | 0.24630 | 0.24462 | 0.01245 | pass |
| 8 | 0.25610 | 0.25609 | 0.00272 | 0.24236 | 0.24462 | 0.01102 | pass |

## Verdicts

At 51/50 the choice of frame matters even with a free end. On side 8 at depth 1, flat ends gave 0.995 [0.978, 1.012]. Flipping direction 3 gave 1.046 [1.035, 1.056]. The fixed rough pair gave 1.086 [1.074, 1.098]. With all links opposed the overlap H fell from the flat value 0.14554 to 0.08289, and the connected staple term p−J rose from 0.20980 to 0.22579. Both changes raise the five-path test. A single drawn neighbour and linear Fourier modes in row 1995 measured a different, weaker lower test.

| β | Verdict on the tested cubes | Fixed pattern-a witness at free depth 1: five-SE lower endpoint for 4α² on sides 4, 6, 8 | Side-8 TN-b test on frustrated axes |
|---:|---|---|---|
| 51/50 | **NO ROOM** | 1.008, 1.026, 1.035 | 0.554 [0.551, 0.557] |
| 1.10 | **NO ROOM** | 1.220, 1.221, 1.239 | 0.613 [0.609, 0.616] |
| 1.20 | **NO ROOM** | 1.470, 1.512, 1.504 | 0.692 [0.689, 0.696] |

The same preassigned depth and pattern cross the TN-a threshold in all nine boxes. The rough baseline also crosses throughout. No adversarial selection is needed for any verdict. No TN-b test reaches 1, so these data give no separate exclusion of the base condition. Since TN-a already crosses on each tested box, inserting its estimated α into the real-valued κ₊ formula would be invalid.

TN-free permits a lower size cutoff n₀. These measurements stop at side 8. The fate of the criterion for all sufficiently large tori remains open, as does cylinder decay by other means. There is no Lean computation or proof step here.

RESULT: GUIDE NO ROOM for the TN-free matrix hypothesis on each tested cube at 51/50, 1.10 and 1.20. Free depth 1 and fixed pattern a suffice in all nine cases. TN-b has lower tests only. The asymptotic hypothesis and the cylinder conclusion remain open.
