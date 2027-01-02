## Repo search

Terms: `mass gap`, `PUR-io`, `K2-STEP`, `K-II`, `K2-FLOW-DEC`, `beta_E`, `strong/weak endpoint`; refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`. Closest hits: `pr/10114`'s soft-route `APPROACH_REGISTRY.md:214,227` keeps the physical mass gap open and identifies a missing cutoff-uniform physical-scale bridge; `origin/main:research/ym4d/library/t0-tree.md:398` and `ym4-assembly.md:59` place mass gap outside the separate T0 existence route. These are context, not repairs to this lane's neutral seed. The broad search was capped; no absence claim is made from it.

Search record: initial `Clay|Yang-Mills mass gap|mass gap`; targeted follow-ups `mass gap|mass-gap|purity|strong-coupling|gap.*Wilson` in `research/ym4d/**` and `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/**`. `origin/main:research/ym4d/library/ym4-assembly.md:59` repeats the T0 scope boundary. These hits were read as scope/context, not as a supplier. The targeted searches returned no candidate-specific matching repair in the visible bounded output. The older `library/prior/repo-search-2026-11-08.md` was also read; it records different YM4D sourcing and no mass-gap repair for these rows.

# Repair scan B (laptop Codex, 2026-12-03)

Research text only; not an audit and grants no status. Scope: FINISH rows 1000-1599, seeking pre-2026-12-02 K2/K3 lines whose repair could move a stated Clay mass-gap yardstick item. No proof attempt and no existing file edited. Computation rule: exact computations count only with Lean-kernel checking; none is used here.

Yardstick read from `FINISH.md:72`: strong endpoint beta = 0.70 for bare Wilson SU(2) on all-even 4D tori of periods at least 6; weak endpoint remains existential `y_F > 2^2800`; no lemma is proved inside the band. The historical W-era lines are filtered against the later switch at row 1378 and the checked counterexample to W at beta = 23/10, side 4 (rows 1511/1514).

## Screen and method

`ym4d-repair-scan/scan_rows_B.py` scanned FINISH table rows 1000–1599 for rejection language. It found 487 raw keyword hits; most are false positives from a queued test plan, a quoted failure, or a later check correcting an earlier statement. I read the result portions of the band/seed rows 1510–1527 and 1542–1556, then read only the cited failure passages for the two surviving lines. I checked later FINISH rows and `library/` by the line names and outputs below. The later seed rows 1510–1527 are themselves pre-2026-12-02, but their checked results do not make the two open suppliers moot.

The value test is the current lane state, not an assumption that the goal can be reached. The neutral seed remains live: skeleton 0a C7 says (PUR-io) is a live entry/outlet, while 0b requires an engine that reads neutral data or a pure-Wilson relation between neutral and charged weights (`library/gap-crux-skeleton-combined.md:116–118, 153–158`). The open registry independently retains `R11` and `TWO-PER` as crux inputs (`library/open-registry.md:1018, 1020`). A conditional implication alone is not counted as a repair.

## Ranked repair candidates

Labels: **CITED** means a row or note states it. **ARGUED** means my classification or value judgment. No computation or proof was run.

### 1. Replace the false “forced (VIR_K)” inference with TWO-PER

- **CITED source and failure.** FINISH 1515–1516; `library/gap-seed-direction-fable.md:232–264`; check `library/gap-seed-direction-fable-check-astra62.md:14, 49–63`; registry `library/open-registry.md:1020`. The rejected step inferred that an integrated coupling bound forces a pointwise relative rate `(VIR_K)`. The check rejects that inference: an integral upper bound does not give the asserted pointwise comparison, and a two-level transfer example violates the claimed deduction.
- **ARGUED kind: K2.** The proof inference is wrong; the target remains open. Replacing that inference with the separately stated two-period input `(*)` is a corrected proof obligation, not a proof of the old implication.
- **ARGUED not moot.** Rows 1520–1521 and the current registry retain `TWO-PER` as open. The check found it strictly stronger than the target on general transfer data, rather than equivalent; it did not establish or refute the Wilson version. Later work only sharpens its statement and consumer.
- **ARGUED value.** The candidate bounds the coupling response of minus log neutral purity by the difference of mean energies at periods `v` and `2v`, with vacuum cancellation. If proved with the stated budgets along an order-one Wilson trajectory, the recorded consumer gives the live neutral seed (PUR-io), a named crux item under skeleton 0a C7 and registry 1020. This would put a genuine estimate inside the present band; no such estimate is proved.
- **Repair and first falsifier (ARGUED).** Keep the checked two-period formulation and try to derive its signed response inequality directly from the pure-Wilson transfer trace, retaining the vacuum subtraction at each period; do not infer a pointwise rate from an integrated one. First falsifier: seek a Lean-checkable exact trace certificate on a late admissible even-torus sequence and rational coupling that violates the necessary integer-period inequality in `gap-seed-direction-fable-check-astra62.md` (v); a single small box is only a guide unless it refutes the stated uniform quantifiers.
- **Confidence: medium.** It has a named consumer and survives as an open registry item, but the proposed producer remains the crux and may be as hard as the seed.

### 2. Replace the failed generator-characterization style with the checked thermal ABS-band supplier

- **CITED source and failure.** FINISH 1517, 1519, 1522–1523; `library/gap-r11-tool-design-fable.md:265–284, 384`; `library/gap-r11-tool-design-fable-check-astra62.md` §§4–6; `library/gap-r11-thermal-solve-fable.md:278–316, 378`; check `library/gap-r11-thermal-solve-fable-check-astra62.md:43, 111–131`; registry `library/open-registry.md:1018`. The attempted one-box generator characterization failed: its broad converse is false, and a bounded commutator trace cannot furnish the proposed generator-dependent thermal inequality. The check notes that the thermal consumer itself does not depend on a generator.
- **ARGUED kind: K3.** One proof style (generator transport/form bounds) failed; the target stayed open. The replacement is the thermal absolute inequality `(ABS-band)`, not a repair of the failed characterization.
- **ARGUED not moot.** Row 1523 checks only that `(ABS-band)` implies interval `NOCRIT` under its stated uniform hypotheses. It does not supply the Wilson estimate. In the abstract trace class it is strictly stronger; the converse for the fixed bare Wilson action remains open, so no equivalence is established. The registry keeps `R11` as a crux trigger.
- **ARGUED value.** Proving `(ABS-band)` across a finite order-one interval would carry the neutral seed from strong coupling through that interval. It therefore targets the neutral, vacuum-subtracted current crux and could move the weak-side endpoint; the current lane has no such in-band lemma. It is not yet shown to be easier than the seed.
- **Repair and first falsifier (ARGUED).** Abandon generator identities and prove the thermal bound directly for the pure-Wilson measure, first at the low end where the cluster expansion controls the volume term, then seek a uniform continuation across the band. First falsifier: test the claimed output inequality in the weak-coupling 4D compact-U(1) control; if it remains valid there, the proposed estimate has not supplied the required selective mass-gap input. The existing row 1522 only shows that the earlier steps do not fail for U(1); it does not establish failure of `(ABS-band)` itself.
- **Confidence: low-medium.** The conditional consumer is checked, but no method for the Wilson estimate is on file and selectivity is still unproved.

## Screen dispositions

**ARGUED.** No third candidate from the detailed pass survives the value test. Row 1511's claimed seed inequality `(W)` is refuted at the stated point (side 4, beta 23/10), with the check in row 1514; that target failure is K1 and should not be repaired. Rows 1547/1554 contain a corrected KP-F membership step, but the corrected condition is stronger than (PUR-io), and the same row's ground-state counterexample and selectivity failure leave no current critical-path supplier. Rows 1549/1551 and 1552/1555 exclude polynomial/log-cosh Gram-profile classes; the checks show the exclusion is algebraic and not a gap detector. Row 1553's stop recommendation was withdrawn by row 1556, so it is superseded. Other inspected failure language in this range either describes a test plan, a corrected statement, a conditional implication, or a route outside the current neutral seed path; it is not a repair candidate on this yardstick.

## Counts and result

Rows screened: 600 (1000–1599; 487 raw keyword matches). Rows read in detail: 33 result portions (1510–1527 and 1542–1556), plus the two cited failure sections. Ten row entries were judged K1 or moot, covering five claims: `(W)` refuted (1511/1514); the corrected but nonselective KP-F route (1547/1554); two narrow algebraic Gram-profile exclusions (1549/1551 and 1552/1555); and the withdrawn stop recommendation (1553/1556). Two candidate lines remain K2/K3 as ranked above.

RESULT: Two open repair candidates survive this bounded scan: the corrected two-period neutral-purity input (K2) and the thermal ABS-band proof style (K3). Neither is proved; only their consumers and stated implications have checks. The neutral seed and the mass gap remain open. This is research text, not an audit and grants no status.
