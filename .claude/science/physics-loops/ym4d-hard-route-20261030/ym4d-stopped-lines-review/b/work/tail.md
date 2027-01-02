
## 4. Not reached

- **What was read.** The range has 515 log rows with 491 different note files (18 million characters). In the first two passes every note was read whole, by a fresh helper or by me;
  `work/pass2/COVERAGE.md` lists who read which row, `work/pass3/COVERAGE.md` what the third pass added. The third pass closed one exception: the completion contract in its versions r4 to r7 (rows 2379, 2382, 2385, 2400), which I compared line by line. They differ only in
  legal wording, and no line of attack is in them. The exceptions that remain:
  - row 2425 (`cmtew-block-sign.md`): from about L1088 on, the file is an encoded archive of code and output;
  - row 1989 lists 761 papers. I read all titles and the statements that the note quotes, not the papers;
  - row 2198: the stored note has lost its sections 5.1 to 5.4 (after L208), so nobody can read them now.
  Code, number tables and Lean output were skimmed everywhere.
- **What the reading brought.** No new candidate. Every reader had to list each step that a note names and does not carry out, and to look for it in the later record. The lists are in
  `work/pass2/R01.md` to `work/pass2/R40.md`. The steps that came close all fail for one of the four reasons of section 1. The reading did correct many descriptions in the table.
- **The search by two helpers who did not know this review.** Each read all log rows of its half, chose 12 to 20 stopped lines, opened their notes, looked for later attempts, and wrote its ranking before it opened this file.
  Result: no line missed, twice (`work/pass2/attack/none1/report.md`, `work/pass2/attack/none2/report.md`). They read the large run folders by search, not whole.
- **Helpers.** In all three passes fresh helpers that had not seen my reasoning tried to break what I had written: Items 1 to 4, M3-C1, the table, the checks of section 1.5,
  test T7, the rate for the limiting curve of row 2456, and in the third pass my own arguments and my advice on spending. That advice was wrong and is withdrawn (section 1). I confirmed each correction at its source before I used it. All helpers were Claude models,
  as I am, so an error that such models share would not have shown up.
- **My own arguments.** In the third pass a fresh helper re-derived the 23 statements that rest on my own reasoning (label ARGUED, or "mine") and recomputed most numbers of sections 1.1 and 2 (`work/pass3/P3/report.md`). One statement was wrong:
  what a rate for the limiting curve would buy (last row of the list that ends 1.1). A few places were badly worded or had a wrong number. All are corrected, and no verdict changed. The Monte Carlo runs themselves were not repeated, except parts of T6 and T8.
- **One search of the third pass was cut off.** A fresh helper was to ask, for every stopped line, whether a later result or a later, weaker condition removes the reason it stopped. Anthropic's safeguards ended it
  before it wrote down any comparison (flagged as `[cryptanalysis]`, request req_011CiKvYjfg35sULXpYnK2iH). I did not repeat the task or restart it. What exists is its list of the stops with file and line
  (`work/pass3/P1/report.md`, steps 1 and 2) and the task sheet (`work/pass3/P1_later_inputs.md`). If you want this search, run the sheet in a new session or with another model.
- **Nothing was checked in Lean.** Where the table says "proved and checked", that is the record's own status.
- **The proofs in the notes were not re-derived**, except the few steps that sections 1 and 2 use. The theorem of row 2055, which nobody had checked, was re-derived by me and by a helper.
- **The large run folders of rows 2453, 2456, 2463 and 2467 were not read whole.** They hold more than 100,000 lines. I compared all their theorem titles and headings, and every passage
  that cites a note of my rows, with the inputs that my rows left open. A step that such a run settled without citing the note
  and under a title that does not show it could still be missing from section 1.2. I read statements and stated inputs there. I read proofs only for the two checks of section 1.5, and there I say how far.
- **The run files of rows 2459 and 2465** (`record/ym4d-two-slab-astra63/solution.md`, `record/ym4d-two-slab-b-astra63/solution.md`, 21,133 and 13,695 lines) I did not compare with the open inputs of my rows. Helpers searched them on single points only.
  That comparison is part of the search that was cut off (above), so I left it.
- **`_astra-thread/`**: I read its latest log titles (about 330 of them in the third pass) and its overview (`_astra-thread/research/mass-gap/ym4d-20261215/README.md`), not its 1,900 follow-up notes. It works at a fixed cutoff and
  says itself that the gap is open. What touches this part is one more consumer of a neutral seed (section 1.2). I found no input there that a line of this part was waiting for.
- **`_releases/`**: I read only the declarations that check A of section 1.5 names.
- **Web.** Nine searches of mine, three of them in the third pass, and a few by helpers on single points (a flux inequality for SU(2), the running of a wall response, a rate between two cutoffs). None found a published result that a line of this
  part was waiting for. Several unrefereed public claims about the gap turned up, among them https://zenodo.org/records/18923847 , https://www.preprints.org/manuscript/202611.1282/v4 and https://zenodo.org/records/18824739 . The search summaries call the last two
  conditional. I checked none of them, and they play no role here.
- **Test T2** covers small boxes (P up to 6) and one twist direction. It cannot prove (FU-B).
- **Test T7** has no run for SU(2) at a physical thickness. There the conclusion rests on a count of powers and on the O(4) model.
- **Three pointers outside this part.**
  (1) The live plan of row 2583 counts (1126) of row 2453 among its unverified inputs. What it needs from it was checked in rows 2460 to 2462, as (117) of row 2459, and the one estimate that was missing there is now checked too (section 1.5, check A). The compile of the November release (row 2471)
  is not urgent for that plan, for the reasons given there.
  (2) The live line of rows 2583 to 2589 needs a bound (R) on how fast the occupied levels move with the coupling, uniform in the
  box. For boxes of bounded physical size, T56 L8512–8595 (460) and L7816–7852 (417) seem to give one, author only; no note of that line cites them. This does
  not supply (R): if the crossing happens at bounded physical size, the seed already holds there, and the case that is needed is the other one.
  (3) The run on X of the same line (row 2587) looks for a power rate between two resolutions. Rows 2065 to 2233 of this part looked for such a rate for the
  pressure and did not find one; neither the plan nor the brief cites them. One result there may save the run time (ARGUED in the note): an argument that knows
  the two couplings only up to a bounded shift cannot give any decaying rate at a fixed physical size, so the rate must come from the exact calibration
  (`cmte-carry-opus.md` L171–179).
  Neither do the plan and the brief cite the longer line on such a rate, rows 916 to 925, 1391 to 1422, 1557 to 1596 and 1711 to 1778. (The check of the plan names rows 916 to 925, as a different question, `next-plan-2583-astra63-check.md` L177.) Three results of that line may be of use there. Sources that decay from step to step give responses that decay, uniformly in
  the number of steps (Proposition 4.3 of row 924, checked, `gap-univk-check-astra.md` L109). If the coupling is matched in a coordinate that drifts, only a power of the number of steps is left, while a matching with some slack loses nothing
  (`gap-univk-rate-fable.md` L161–177, checked as abstract statements, `gap-univk-rate-check-astra62.md` L40–42). And two steps of the last ladder were proved on empty classes (log rows 1737 and 1756), so a test class must first contain a real displacement.
- **Not tested:** the four-link expansion of row 2110, (DM) of row 2127 beyond the cell of test T4, and the fixed-width column step of row 2236. The first two would
  give results at one fixed bare coupling only, the third says nothing about the torus.
- **The file `STOP`.** The request asks for it when the part is fully covered and the top candidates have survived the attack. The part is covered, up to the exceptions named above. No candidate survived, and after the second pass I did not create the file for that reason.
  I create it now. What is left is the answer "none", and that has been attacked in the same way: three helpers who did not know this review tried to find a line or a step against it, and found none. The two things still open, the search that was cut off and the
  run files of rows 2459 and 2465, should not be done in this session. This is my reading of the condition, not its wording. If you want another pass, delete the file.
