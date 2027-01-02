# T18. Do the October proofs of row 2456 also cover the November family?

Question. MT (2405), (2411), (2446) are proved for the October release. The later plans (2498 to 2583) use the November release. Two places in the record treat the families as unrelated.
Checked by me on 23 December, by reading the two releases. I did not build them.

1. Which inputs row 2456 uses. MT 14421-14460 (experiment CXII.4) and MT 16560-16590 (CXXXIV.1): one refinement with one table S, the records Final F and Almanac L, Reconstruction, TraceExclusions, and the stronger trace result of `YM/TraceExtension/Endpoint.lean` with its
   comparison maps at every sequence of short scales.
2. Same code. `inputs.py`, `inputs.log`: of the 29 modules named there 28 have the same code in both releases, after removing comments, imports, options and #print lines. The one that differs, `YM/Pert/Position/Four.lean`, only splits one theorem into two.
   `YM/TraceExtension/Atlas`, `.../Prom/Zoom` and `YM/Push/STRESS_FLUX` are the same file by file (27, 4 and 40 files). Over all of YM/: 9,089 of 9,457 October files have the same code (`countsame.py`), the same count as the attacker of item 1.4.
3. Same records on the November run. `YM/R2I/Campaign/Accepted.lean` lines 114-133, structure `Broad`: for every order there is a refinement with a table S, a final record F, a scaling X with `Pert.FirstExtension F X`, an almanac L with `EveryPhase.Completed F L`,
   and `Trace.Target.Result F h`. That last one is the structure of the October theorem `Endpoint.main`. The November existence proof takes its data from there (`Comparators/Existence/Solution.lean` lines 32-46).
   And field `trace` of `Broad` gives the trace result for every final table on the run's family.
4. What I did not check. That the re-selected couplings of row 2453 keep all this (FA says so; row 2469 checked four of the lemmas), and the pressure statements (2406), (2410), which also need Sussman-Alpoge inputs with matched units.

Conclusion. The hypotheses of (2405), (2411) and (2446) hold for the November family in the same form as for October. So these proofs, if they are right, cover November without a new argument. No note in the record says this.
The family-to-family remark of row 2260 stays true: a value measured in one family is not a value in the other. What carries over is the proof, not the number.
