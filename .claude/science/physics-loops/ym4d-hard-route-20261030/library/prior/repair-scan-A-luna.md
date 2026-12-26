# Repair scan A — pre-2026-12-02 candidates

Research text by Codex gpt-6.2-luna high at checkout `408df57f5503c3a15886826876bdd2015c454233`; not an audit. No proof attempted; no existing file edited. The only created helper is `ym4d-repair-scan/screen-A.py`.

## Repo search

**Terms:** `Yang-Mills`, `mass gap`, `Wilson SU(2)`, `Kotecky`, `hard constraint`, `strong endpoint`, `repair round`; then targeted `gap-unit`, `gap-hcphys`, `gap-crux-exercise3`, `PHYS-SEED`, `CUB-SEED`, `SLAB-EC`. **Refs:** `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`, using `git grep -n -i -E ... -- '*.md' '*.tex' | head` as instructed; then per-ref `git grep -l PHYS-SEED ... | head`.

**Relevant hits and closeness (CITED):**

- `origin/main:research/mass-gap/ROWS.md:52` records row 712's crux: the thermal seed is established only in weak coupling (below `1/12800` in the lane record), while the order-one coupling seed remains open. This is the closest hit: it is the same pre-cutoff route/history, now present in the main snapshot, not an independent result. `PHYS-SEED` hits in `origin/main` are `research/mass-gap/README.md`, `ROWS.md`, `library/gap-crux-fp.md`, `gap-phys-seed.md`, `gap-phys-seed-check.md`, `gap-skeleton-final.md`, and associated prior scans; no `PHYS-SEED` hit was returned under `research/mass-gap/**` on the four PR refs.
- `origin/main:research/mass-gap/library/gap-phys-seed.md:313-314,384,426` gives the seed forms and states that the order-one seed remains open. `gap-phys-seed-check.md:94,102` records a corrected missing premise and identifies part of the seed reduction as duplicate earlier work. These are useful prior-work records, not new evidence for a repair.
- The broad search's capped results also contained unrelated generic “mass gap” and “Kotecky” uses; I did not treat them as relevant hits. No existing `repair-scan-A-luna` report was found in the searched refs.

## Screening and source checks

The script screened all **921** numbered FINISH entries with IDs 1–999. Its broad failure-language regex returned **563** rows, including many false positives from queued briefs that merely ask for a counterexample or a test. I narrowed review to completed/reviewed mass-gap results; six rows were read in detail: 812, 815, 982, 984, 988 and 991. I read the associated failure passages in `library/gap-hcphys-max.md` and `library/gap-unit-check-astra.md`, and the relevant later check result in `library/gap-unit-check-opus.md`.

For orientation, the SA index was consulted first: `library/sa-index/README.md`, the neighbouring rows in `chunk-04.md` (4629–4643 locator) and `chunk-08.md` (8383–8411; 8705–8770), plus `obligations.md` search results for “mass gap” / “spectral gap.” The bounded source read `YM4_sketch_500.tex:4629–4643` says a mass-gap conclusion needs a **separate spectral estimate**; it does not supply one. No rejected lattice-band method below is an outline proof of that estimate.

Current value filter: `library/gap-crux-skeleton-combined.md` sections 0a/0b put the present gap work at M2a scale lock and the alternative band/crux inputs, with the neutral-sector/vacuum-subtraction issue retained; the only outcome-bearing row targets are the updated yardstick in FINISH. Open-registry R11 explicitly owns the one-order-one-coupling `VIR-log` trigger associated with row 708 (`library/open-registry.md:1018`, output `gap-r11-tool-design-fable`, row 1517). That trigger is therefore not a free repair target.

## Ranked shortlist

**No candidate qualifies for the shortlist.** No pre-2026-12-02 rejected line was found whose repair both passes the stated yardstick-value test and avoids an already-owned or already-corrected result.

### Near miss: row 982 `gap-hcphys-max` (CITED row 982; ARGUED assessment)

- **Failure / kind:** The unit-scale inequality `(UNIT)` was attacked by three proof styles (fine metric, metric-free log-Sobolev, state count), each stopping at the thermal sum between the hot and cold ranges; the row says no counterexample was found (`library/gap-hcphys-max.md:227–228`). The cross-provider check says no lemma in row 982 failed, and leaves `(UNIT)`, `(HC-phys)`, `(U1)/(U2)` open (`FINISH.md` row 984). **K3** is the appropriate kind for the failed approaches: the target remains open and the methods did not establish it.
- **Later status / not moot:** The row 984 check does not close the target. The later `gap-unit` route also leaves the relevant unit inputs open (row 991). The local registry check says no entry for `HC-phys` itself was present (`library/gap-hcphys-check-astra.md:9`).
- **Value:** Not established under the current yardstick. `(UNIT)` is described as an order-one running-coupling statement, but the reviewed record does not identify its coupling with bare Wilson `beta` in the current band, nor derive one of the named 0a/0b inputs. Counting it as a band lemma or critical-path input would overstate the evidence.
- **Repair / first falsifier (ARGUED, unproved):** A different route could try to express the unit inequality directly as a neutral-sector cubic-defect estimate with the vacuum contribution subtracted, then connect that estimate to a current 0a/0b input. The first falsifier is a literal implication check with the trajectory, cutoff, and vacuum subtraction fixed: if `(UNIT)` does not imply the named current input, the repair has no yardstick value and should stop.
- **Confidence:** Medium that the K3 label is right; low that a repair would add current value.

### Excluded as K1 / already repaired: row 988 `gap-unit-max` (CITED rows 988, 991; ARGUED assessment)

- **Failure / kind:** The checker gives counterexamples to the proposed real-time analytic extension and to carrying a restricted-sector seed to the full spectrum; the first exact failure is “At `t=9/8` an analytic function cannot have these bounds” (`library/gap-unit-check-astra.md:236`, quote 10 words). Because those method inputs are refuted by counterexamples, these subclaims are **K1**, not repairable proof slips. The check itself changes the route to integer time and full-trace statements.
- **Later status / moot:** Row 991 verifies the corrected integer-time implication and records no failing item; its consequence is only a fixed-coupling seed under a common zero-free-domain hypothesis, with cutoff-uniform seed, `(U1)` and `(U2)` still open. The authoring lane records that the two failed subclaims “bear on no consumer now on record” (FINISH row 988). Repeating them is moot.
- **Value / repair / falsifier:** No yardstick movement. The proposed correction (integer-time, full trace) is already in the checked result; its first falsifier was the analytic-order contradiction and the explicit three-eigenvalue sector example, both already recorded in `gap-unit-check-astra.md:236–270`.
- **Confidence:** High.

### Excluded: row 708 `gap-mid-max` (CITED FINISH row 708; ARGUED assessment)

This is not a rejected line: it contains an exact one-box identity but no box-uniform bound. Its `VIR-log` trigger is now explicitly owned by R11 in `library/open-registry.md:1018` (row 1517). Stop any repair of that trigger here and do not queue duplicate work.

## Count

Rows screened: **921**; rows read in detail: **6**; rows judged K1 or moot: **2** (row 988's refuted method inputs; row 708's already-owned trigger). Row 982 is K3 but fails the present value test; it is the sole near miss, not a qualifying candidate.

RESULT: No pre-2026-12-02 rejected line was found whose one repair round is both eligible and demonstrably valuable to the current mass-gap yardstick. Row 982 is an open K3 route worth reconsidering only after its order-one coupling is mapped to a named 0a/0b input; row 988's counterexample failures are already corrected and have no current consumer.
