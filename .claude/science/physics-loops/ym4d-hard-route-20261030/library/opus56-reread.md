> Row 2636. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T13:14:32Z (false alarm). UNFINISHED and NOT CHECKED by another model. The notes of its eight readers are in ym4d-opus56-free/reread/.

# Re-reading the stopped lines with the 3/2 test, and work on the best survivor

Author: Claude Opus 5.6. Started 2026-12-24 07:30 EST. Working file, updated as I go.
Labels: PROVED (complete argument here), CITED (record/external, not re-proved), ARGUED (heuristic), GUIDE (numbers only), GUESS, OPEN, FAILED.

## 0. Status (updated last)

Just started. Nothing claimed yet.

## Session record (interruptions)

- 2026-12-24: one response of mine was stopped by a safety classifier. It came right after I had read
  record/library/gap-vir-down-fable.md and record/library/gap-band-mid-fable.md. The withheld part is not in this file and I did not redo it.

- 2026-12-24, second stop: another response of mine was stopped by a safety classifier. It came right after I had read reader 5's entries E1 to E3
  (work/notes/reader5.md l.72-153) and looked up the source notes of rows 1258, 1277, 1298 and 1315. The withheld part is not in this file and I did not redo it.
  So S11, S12 and the transport line S1 are listed below as the readers reported them, and I do not develop them.

- 2026-12-24, third stop: a response of mine was stopped by a safety classifier right after I had read reader 8's entries (scale-3 block step and others)
  and the statement lines of record/library/opus56-attempt.md (decimation line S4). I had announced exact tests of S4 on solvable models as the next piece of work.
  The withheld part is not in this file and I did not redo it. I leave those tests out and go on with the table and with a different line.

## Read so far (by me, whole files unless a range is given)

BRIEF.txt; drafts/weaker-target.md; drafts/run-losslist.md; drafts/check-2619.md l.145-298; drafts/stopped-review-a.md;
drafts/stopped-review-b.md l.1-365; library/stopped-lines-review-c.md; library/opus56-attempt.md; library/opus56-exercise-2537.md;
library/gap-shrink-box-fable.md l.100-259; library/gap-vir-down-fable.md; library/gap-band-mid-fable.md.

## 1. Second reading of the loss list (in progress)

### 1.1 Reference exponents, recomputed here (work/scan/exponents.py)

Length = exp(c beta), SU(2), beta = 4/g^2.
- Truth 3 pi^2/11 = 2.6917. Allowed: c < 4.0376 (with the printed contraction only: c < 3.3646).
- Migdal-Kadanoff step by b. Own derivation (ARGUED, one loop): on the geodesic weight exp(-B phi^2/2) the factor phi/sin(phi) = 1 + phi^2/6 + ...
  makes it a heat kernel of time s with 1/s = B + 1/3. Take B = b^2 beta, convolve b^2 times, read back:
  beta' = 1/(b^2 s) - 1/3 = beta - (b^2 - 1)/(3 b^2). So c_2 = 2.773, c_3 = 3.708, c_4 = 4.436, c_5 = 5.029. This confirms S4.
- O(4) sheets at the same coupling: c = pi (S5 confirmed). Sheets at coupling s*beta: allowed for s < 1.285.
- Zero-free strip of half-width W: c = pi/(2W), so W > 0.389 (S7 confirmed).
- Room beyond the physical scale: 1.94 beta doublings (S6 confirmed).

### 1.2 Method for rows 656 to 1923

A keyword filter over the full text of the rows for loss-type wording (work/scan/loss-hits.md: 572 of 1267 rows have a hit); I then read the hits.

### 1.3 Findings of the sweep so far (rows 656 to 1923; my reading of the log rows, sources being opened now)

Rows whose recorded stop is, in whole or in part, a loss in the LENGTH:
- 1025 (Migdal-Kadanoff, Tomboulis): "its length is not physical". Void for b = 2, 3. = S4.
- 1108, 1542, 1550 (sheets / Way B): "pi exceeds 3 pi^2/11". Void. = S5.
- 677, 680, 685, 696 (zero-free strip): half-width 0.584 asked, 0.389 is enough. = S7.
- 708, 1281 (transport in the coupling): any mean rate below 4.03 will do. = S1.
- 1305 (tilings): loses a factor 1/2 per doubling in (side x gap). That is a power loss at every scale, so the box never gets cold. NOT rescued.
- NOT in the loss list: 931, 940, 974, 978, 982 (hypercontractivity, Proposition HC). Row 978 (R2) stops because the size test grows like
  3 log(1/a) + log beta in physical units. The new test allows a^(-1/2), so this reason is void. To be read at the source.
- NOT in the loss list with its right exponent: gaps of the local dynamics (Langevin, heat bath). The list has "about 5.03 to 5.38, outside". To be recomputed.

Opened at the source:
- **S9 (new entry): hypercontractivity / log-Sobolev of the slice chain.** Rows 931, 940, 947 (Theorem BR), 974, 978, 982. Source gap-ladder-max.md l.59, l.73-75.
  Objection (R2), "the size test grows like 3 log(1/a) + log beta in physical units", is VOID now: a rate alpha(beta) >= exp(-c beta) gives a cold box of side
  about (3/alpha) log(1/alpha), so length = exp(c beta) up to powers of beta, and any c < 4.0376 is enough (truth 2.692).
  The remark A5 there, "a non-sharp one-loop coefficient loses a power of log(1/a), so every step must be exact at one loop", is VOID too:
  powers of log(1/a) are free now, and a two-scale ladder may even lose a factor just below L^(1/2) per scale factor L.
  First unproved step apart from the loss: the log-Sobolev inequality for the bridge laws between two slices, at scales where the coupling is of order one.
  U(1): the rate is about 2 pi/n on a box of side n, against the needed (3 log n + C)/n, so it fails there, by a logarithm only.
- **Local dynamics (Langevin, heat bath, curvature, Knabe-type local gaps).** List 1b says 5.03 to 5.38. My count (ARGUED):
  the heat-bath generator sum_e (1 - E_e) is a frustration-free sum of projections, so correlation length <= C/sqrt(gap) (Gosset and Huang 2016, CITED from memory, to be checked),
  and a gap of order a^2 would give the true exponent 2.692, not 5.38. But the topological charge relaxes through lattice-size instantons:
  weight exp(-2 pi^2 beta) = a^(22/3), per physical volume a^(22/3-4) = a^(10/3). So gap ~ a^(10/3), length ~ a^(-5/3), c = (5/3) 2.692 = 4.486.
  Outside 4.0376 for the Wilson action (inside the 5.383 that an improved action would allow). So the line stays out, with another number and another reason.

### 1.4 Full pass over rows 656 to 1923 (started after 1.3)

The keyword filter of 1.2 is not a complete reading. So I cut the 1267 rows (assignment head + whole RESULT text, 2.6 million characters) into eight digests
(work/scan/chunks/chunk1.md ... chunk8.md, script work/scan/make_chunks.py) and give one to each of eight fresh readers with the new limit explained (work/notes/READER-BRIEF.md).
Their notes: work/notes/reader1.md ... reader8.md. Two readers of an earlier session were stopped by a safeguard on these rows; if that happens again it is recorded here and not repeated.

Readers 5, 6, 7 are back (none was stopped; every row of 1249 to 1704 read). New entries they report, on top of S1 to S9 (their labels READ / WORKED OUT / ARGUED are in the notes):
- **S10, finite-cube influence test up to a local gauge** (row 1511, check 1514; reader 6 entry B): c = 2.692 times powers of beta. Recorded obstruction "diverges for every fixed physical side" is void.
  First unproved step: C_i(t) < N_R + b_i on a cube of side R(t), for every coupling t in [0, beta] and every exterior value. U(1): fails exactly there.
- **S11, slab loss of memory "SL"** (rows 1258, 1265, 1277; reader 5 entry E2): the middle slice of a slab forgets a boundary slice, for all boundary values. c = 2.692 times one power of beta.
  Recorded objection "a logarithmic loss in physical units" is void. First unproved step: SL at weak coupling for the worst boundary values. U(1): fails at long waves.
- **S12, redrawing links of one time slice** (rows 1298, 1300, 1307, 1315, 1316; reader 5 entry E1): the obstruction on file only shows c >= 4 - pi^2/8 = 2.766, which was "2.8 per cent" too much then and is allowed now.
  First unproved step: a lower bound on the gap of that chain for collective gauge-invariant readings. U(1): fails there.
- **S13, lowering beta on a fixed lattice** (rows 1610 to 1649; reader 7 entry A): reported by the reader as inside. Its source notes are the ones after which a response of mine was stopped, so I list the reader's entry and do not work on this line.
- Extra on S5: the version for the isotropic theory with full mixed coupling ("face") has a guide exponent of about 8.5, outside (reader 6, entry A). Only the free sheets have c = pi.

Readers 4 and 8 are back (rows 1109 to 1248 and 1705 to 1923 read in full, none stopped). New or sharpened entries (as reported by them):
- **S14, exact scale-3 block step with a coupling drop per step** (rows 1860, 1868, 1880, 1883, 1900, 1903 and successors; reader 8): c = 3.18 at the edge of the window, 2.69 in the limit.
  Two recorded failures are void: the first drop (about 0.774) lay outside a two-sided window of 1/16 around 0.408, but only an average drop above 0.272 per tripling is needed; and the exact depth is no longer asked.
  First unproved step: the interacting remainder at every depth, then the exit into the strong-coupling ball beta <= 0.44. U(1): no drop, fails.
- **S15, coupling read from the thermal purity of the bare Wilson law at two sizes** (rows 1859 to 1875; reader 8): relative loss 12.7/log(beta), below 1/3 only when log(beta) > 38. First unproved step: the thermal cost uniformly in the cutoff. U(1): no gain, fails.
- **S16, commutator (Haar) part of the slab law** (rows 1132 to 1138; reader 4): c = 2.692 times powers of beta. First unproved step: a sign lemma for the full Wilson slab beyond 18 beta < 1. U(1): the commutator is trivial, fails.
- **Local dynamics again** (rows 1220 to 1240; reader 4): with the 10/3 count above, blocks of side a^(-theta) in lattice units would give c = 2.692 (5/3 - 2 theta/3), inside for theta >= 1/4. First unproved step: a relaxation gap uniform in the volume.
- **S17, from small spatial coupling to the isotropic point** (rows 1145 to 1147; reader 4): inside; needs a bound on -d log(gap)/ds along the path. Same kind of step as S1.

Reader 2 is back (rows 834 to 1011 read in full, not stopped):
- It confirms S9 as inside (true exponent; the rate must be proved), and finds next to it **S18, small-field convexity of each renormalization step** (rows 982, 984, 1000):
  recorded loss "short by beta_K/beta_0, one power of log(1/a)", void now, c = 2.692. First unproved step: a log-Sobolev constant at order-one coupling that does not depend on the volume;
  before it, dependent levels and large fields. U(1): never reaches order one, fails. Full trace.
- Rows 913 to 935: transport of the thermal trace in beta, same as S1.
- Rows 922 to 937: flux half from odd gaps, inside, flux only.
- Outside: 968 to 980 (Polchinski flow with a supremum over all tilts, c >= 16), 975/978/982 (four-dimensional log-Sobolev inequality restricted to a slice, 5.383), 838 (fixed rate per lattice step, 5.383).
