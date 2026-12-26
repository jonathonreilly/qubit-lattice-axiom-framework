
## 4. Not reached

- **What was read.** The range has 515 log rows with 491 different note files (18 million characters). After the second pass every note has been opened, and most
  were read whole, by a fresh helper or by me. `work/pass2/COVERAGE.md` lists who read which row. These parts were not read whole:
  - 75 notes that only I have read, all in the first pass ("first pass" in that list): read whole or in large part, and I did not note which lines I left out;
  - rows 2159, 2165, 2169, 2174, 2175: long proofs and Lean code for beta < 0.82. I read the closing parts and searched the rest for open steps;
  - the contract texts of rows 2379 to 2402 (versions r4 to r7) and their checks: searched only. Of the last version (row 2403) I read L1–231;
  - the test reports inside the checks of rows 2428 and 2439, the proofs in rows 2185 and 2186, two proofs in row 1937, row 1926 after its item 5, and the 761
    paper titles of row 1989, which I filtered by topic;
  - row 2425 (`cmtew-block-sign.md`, 7,131 lines): most of it is an embedded archive of code and output, which I did not read.
  Code, number tables and Lean output were skimmed everywhere.
- **What the reading brought.** No new candidate. Every reader had to list each step that a note names and does not carry out, and to look for it in the later record. The lists are in
  `work/pass2/R01.md` to `work/pass2/R34.md`. The steps that came close all fail for one of the four reasons of section 1. The reading did correct many descriptions in the table.
- **Helpers.** In both passes fresh helpers that had not seen my reasoning tried to break Items 1 to 4, M3-C1, the table, the checks of section 1.5 and
  test T7. I confirmed each correction at its source before I used it. All helpers were Claude models, as I am, so an error that such models share would not have shown up.
- **Nothing was checked in Lean.** Where the table says "proved and checked", that is the record's own status.
- **The proofs in the notes were not re-derived**, except the few steps that sections 1 and 2 use. The theorem of row 2055, which nobody had checked, was re-derived by me and by a helper.
- **The large run folders of rows 2453, 2456, 2463 and 2467 were not read whole.** They hold more than 100,000 lines. I compared all their theorem titles and headings, and every passage
  that cites a note of my rows, with the inputs that my rows left open. A step that such a run settled without citing the note
  and under a title that does not show it could still be missing from section 1.2. I read statements and stated inputs there. I read proofs only for the two checks of section 1.5, and there I say how far.
- **`_astra-thread/`**: I read its latest log titles and its overview (`_astra-thread/research/mass-gap/ym4d-20261215/README.md`), not its 1,900 follow-up notes. It works at a fixed cutoff and
  says itself that the gap is open. What touches this part is one more consumer of a neutral seed (section 1.2). I found no input there that a line of this part was waiting for.
- **`_releases/`**: I read only the declarations that check A of section 1.5 names.
- **Web.** Three searches. Two unrefereed public claims of a mass-gap proof turned up. I did not check them and they play no role here:
  https://zenodo.org/records/18923847 and https://www.preprints.org/manuscript/202611.1282/v4 .
- **Test T2** covers small boxes (P up to 6) and one twist direction. It cannot prove (FU-B).
- **Test T7** has no run for SU(2) at a physical thickness. There the conclusion rests on a count of powers and on the O(4) model.
- **Three pointers outside this part.**
  (1) Row 2471, the compile of the November release, stopped at a usage limit with 26,012 of 37,657 modules done and no failure left open. Nobody resumed it
  (`../ym4d-lean-replay-astra63/checkpoint.md`). The live line and check A of section 1.5 both rest on that release.
  (2) The live line of rows 2583 to 2589 needs a bound (R) on how fast the occupied levels move with the coupling, uniform in the
  box. For boxes of bounded physical size, T56 L8512–8595 (460) and L7816–7852 (417) seem to give one, author only; no note of that line cites them. This does
  not supply (R): if the crossing happens at bounded physical size, the seed already holds there, and the case that is needed is the other one.
  (3) The run on X of the same line (row 2587) looks for a power rate between two resolutions. Rows 2065 to 2233 of this part looked for such a rate for the
  pressure and did not find one; neither the plan nor the brief cites them. One result there may save the run time (ARGUED in the note): an argument that knows
  the two couplings only up to a bounded shift cannot give any decaying rate at a fixed physical size, so the rate must come from the exact calibration
  (`cmte-carry-opus.md` L171–179).
- **Not tested:** the four-link expansion of row 2110, (DM) of row 2127 beyond the cell of test T4, and the fixed-width column step of row 2236. The first two would
  give results at one fixed bare coupling only, the third says nothing about the torus.
