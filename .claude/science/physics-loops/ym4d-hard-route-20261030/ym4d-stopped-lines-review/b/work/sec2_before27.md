## 2. First cheap tests

All numbers here are GUIDE (floating point, one process, code written for this review). Code and raw output
are in `work/t1/`, `work/t2/` and `work/t4/`.

### T1. Spectral coherence with the corrected threshold (rows 2143, 2145, 2155): dropped

*The error in the record.* The line asked that the top eigenvalue lambda of the reflection double of a tile be
below 5, except with small probability. It stopped because typical fields give 5.02 to 5.14
(`gap-o4-repair-fable.md` L98). But the walk test that uses the event needs only lambda < 1/r + 5r with
r = I_2(beta)/I_1(beta), which is 5.364 at beta = 1. The note says so itself (`gap-o4-repair-fable.md`, "Remarks
on scope", (c)), yet the row was closed as killed. So the recorded reason does not kill the line at the right
threshold.

*The test.* The proof on file prices the bad event by the flat field: it works only if every field with lambda
above the threshold costs more relative entropy than 1296 (f_0 - f_W) + 5.4, where f_0 and f_W are the pressures
with flat and with free complementary links. I computed the price on 8^4 and the cost of coherent corners.

| beta | 0.80 | 0.85 | 0.90 | 0.95 | 1.00 |
|---|---|---|---|---|---|
| price 1296 (f_0 - f_W) | 18.7 | 27.7 | 50.2 | 91.6 | 147.3 |

A corner of side 2 (29 free chords) reaches lambda = 5.368 at cost 73.1. That is above the threshold at beta = 1
and far below the needed 152.7. So the flat price fails at beta = 1 at the right threshold too.

*Checks on the code.* Plaquette 0.2432 at beta = 1; top eigenvalue exactly 6 on the flat field; 5.03 to 5.11 on
Haar fields.

*Outcome.* Below about 0.95 the flat price would do, but a proof needs rigorous flat-exterior pressure bounds
that are not on file. At beta = 1 only a local price (pin the coherent corner, not the whole field) could work,
and nobody has tried one. Either way the result would be a gap at one fixed bare coupling. **Dropped for the
gap; listed in 1.3.**

### T2. The integrated flux inequality (FU-B) for SU(2) (rows 2257, 2264, 2277, 2292)

*The question.* Is Z(one electric twist)/Z(no twist) on the torus P^4 ever smaller than on the slab with flat
walls, height P and cross-section P^3? One clear case would kill Item 1 in its strongest form. The record has a two-dimensional guide and
the limits beta -> 0 and beta -> infinity, and no four-dimensional number in between.

*Method.* The twist is switched on one plaquette at a time. Each ratio is measured forwards and backwards, and
the two must agree. The code reproduces exact two-dimensional values (`work/t2/exact2d.py`), for example at
P = 2, beta = 4: torus -0.3752 exact, -0.373 and -0.377 measured; slab -1.6364 exact, -1.622 and -1.638 measured.

TTT2TABLE

### T3. The held repair of the weak-coupling construction (row 2192, held in row 2196): dropped

*The step on hold.* Row 2192 needs input (S0): beta E|v_p|^2 = 3/2 up to kappa/beta, uniformly in the torus, where v_p is
the vector part of a plaquette. Its consumer uses exactly that rate, a relative error 1/beta
(`gap-weak-construct-fable.md` L36). The named repair is a second integration by parts on the cubic remainder, with
the lattice Green function cut at a radius R and the common-frame bound of Theorem TG as the tool (same note, section 6;
`gap-gdt-fable.md` L531–553).

*The count (ARGUED).* In four dimensions, cutting the lattice Green function at radius R leaves a tail worth at most
beta^-1 R^-2. This already assumes the common-frame bound of Theorem TG in every direction, while TG is proved along one
time axis in the ground state, and on tori only as a limit superior. After n extra integrations by parts, the remainder that is kept
costs beta^-1 (beta^-1/2 R)^(n+1) when bounded by absolute values. The best radius is R = beta^((n+1)/(2(n+3))), and
the relative error is then beta^-(n+1)/(n+3):

| extra integrations n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| power of 1/beta reached | 1/3 | 1/2 | 3/5 | 2/3 | 5/7 |

The target needs power 1, which means R of order beta^(1/2). There the expansion parameter beta^-1/2 R equals 1, so no
finite number of integrations gets there. I checked the two lattice sums used: the sum of |x|^-3 over
0 < |x| <= R, divided by R, is 16.0, 17.3, 17.8, 18.2 at R = 4, 6, 8, 10; the tail of the sum of |x|^-8 falls by 16.5 from
radius 3 to radius 6, where R^-4 predicts 16.

*Outcome.* **Dropped.** The held repair reaches beta^-1/2 at best. Reaching 1/beta needs decay of
common-frame correlations up to distance beta^(1/2), which is the open input already recorded in rows 1955 and 1962
(`gap-weak-construct-fable.md` L106).

### T4. Domain monotonicity where several faces meet along a seam (rows 2127 and 2140, input (DM)): passes, fixed coupling only

*The question.* The even-site gas of row 2127 needs its densities to grow with the domain. The proof on file covers two cubes. It uses that three labels
can join along a seam in at most one way, and it stops where four or more faces meet (`gap-ineq-search-astra62.md` L93).
The smallest such cell in four dimensions is one face with all four of its cubes.

*The test.* The weight of this cell is a sum over five labels, one for the face (area a = 1) and one for each cap of five faces (a = 5): the product of
d_n r_n^a times N^2, where N counts the ways in which the labels join to a singlet. I compared the density of each disk before and after adding each other disk,
for every subdomain, at beta = 0.7, 1, 1.85, 2.5, 3, 4 and 6. The density never falls. The smallest relative gain is 2.3 x 10^-6 at beta = 1 and 3.4 x 10^-4 at
beta = 1.85, where the note needs the density. Both are far above the rounding error. The code (`work/t4/`) reproduces the single cube and the three-disk formula of the note.

*Outcome.* No counterexample. The item stays open for arbitrary subdomains. There it is a second Griffiths inequality for unit vectors in R^4, and the
usual tool for such inequalities fails on some graphs (`prior/gap-lit-assoc.md` L201–216). It concerns beta = 1 only, so nothing changes in section 1.1.

### N1. A remark on the Fisher-zero route (rows 2142, 2152, 2154): ARGUED

The proposal was to continue a strong-coupling bound along a zero-free neighbourhood of the real axis. On the
calibrated family the side is D = r exp(kappa beta) with kappa = 1/g_1 = 3 pi^2/11 = 2.692. In a zero-free strip
of half-width w the two-constants bound loses a factor exp(-pi beta/(2w)) in the exponent, while the
strong-coupling exponent is of order D. So one needs w >= pi/(2 kappa) = 11/(6 pi) = 0.584 at every large real
part. A wider strip is impossible, because it would send Phi_2 to zero at every fixed physical size, small ones
included. So the route needs exactly the largest strip that can exist, with no room to spare. That is a sharp
form of the gap, not a step towards it.

### N2. Searches of the record for attempts already made

I searched in three steps: the log and `library/` for each idea; then every text file outside `library/` for each citation of
the 503 notes named in my rows (`work/citeall.py`, output in `work/citeall.out`); then the large run folders by topic, because a run can settle a question without
citing the note that asked it. The last two steps removed two of my own candidates.

| Idea that looked new | Found in the record |
|---|---|
| A new choice of the table so that the floor clauses of rows 2349/2351 hold | Done in row 2456, T56 L4695–4930. My first search missed it, because it covered only the log and `library/` |
| The variance of the wall current on very wide slabs, (15) of row 2314 | Done in rows 2453 and 2456 (section 1.2). Missed by the first search for the same reason |
| Item 1, the inequality (FU-B) | Not tried after row 2292. No later file cites the three notes on it. Row 2456 bounds the cost of a twist by an area (T56 L13849–13856), which is a different statement |
| Item 2, the second induced law | Not tried. No later row or run cites the two notes, except the committee report that advised against it (section 1.1) |
| Item 3, wall running beyond a power of beta | Not tried at that height. The range up to a power of beta was sharpened in row 2453 (section 1.1) |
| Continue the seed in the coupling and choose the branch by continuity | `gap-solve9-astra62.md` L335–339; `gap-mini-branch-fable.md` L568 |
| Bound the twist ratio Z_12/Z from below to get the electric half of (31) in row 2437 | Tried in row 2482 (`cmtey-crux-fable.md` L616 on): holds only on weakly coupled cubes, where the neutral half fails |
| One explicit test field for the one-wall stiffness (row 2085) | Tried in row 2090, fails at beta = 2 |
| A weighted metric with averaged end slices in place of the sup over ends (row 2033) | Tried in rows 2038, 2039, 2050, 2055; the calibrated form is the crux |
| Coupling of sibling conditional laws in the first spatial refinement (`cmtej-neutral-resolution.md`, "alternative") | Not tried. It bounds only the fine (ultraviolet) loss; the coarse table that remains is the seed (`cmtei-neutralslice-opus.md`, RESULT line) |
| Exact decimation of stars at fixed coupling (row 1978) | Run in the same note; the scheme stops at beta = 0.3203 (`gap-crux-exercise-agy.md` L637, L729) |
| General Ginibre inequality for the SU(2) cone | Fails for three-sphere spins on some graphs (Sylvester 1980, read in `prior/gap-lit-assoc.md` L201–216) and on the 4^4 torus (`cmtej-flux-average.md` L209) |

### N3. Every open leaf of the merged skeleton (row 2048) against the later rows

The merged skeleton (`gap-crux-skeleton-combined.md` L715–876) lists all open sub-statements of five independent plans.
I used it as a completeness check.

| Leaf | Later rows | State |
|---|---|---|
| M2a, scale lock | 2061 | Proved for the release's own running coupling. The link to a length measured from Wilson partition functions was open (`gap-scalelock-astra62.md` L254) and is claimed in row 2456, (483), author only |
| M2b, two-cutoff rate | 2065, 2070, 2075, 2079, 2081, 2193, 2220, 2233 | Open at (J) or (10). Row 2456 claims the limit at each fixed side, (483), without a rate |
| M2d, weak signed step | 2191 | Each input is strictly stronger than what it implies |
| M3-A, one lossy infrared estimate | none proves a part of it | Needs an engine that keeps more than two thirds of the one-loop rate through the crossover. The Gaussian screen passes (2060, 2064); the interacting gain is proved only near the ultraviolet end (2312) |
| M3-B, crossing in a bounded number of steps | 2080, 2350 | The crux without a cutoff. Under (483) it is the seed at another box size |
| M3-C1, sign of the coupling derivative of Phi on the calibrated window | **none**; one paragraph in 2431 (`cmtew-crux-fable-5-2.md`, 5.2 (c)): "GUESSED true; not pursued", no consumer | Weaker than the seed. With the anchor of row 2299 it would bound Phi at all larger sides, uniformly in the cutoff. That is not smallness: a scale-invariant limit also has bounded Phi. Under (483) it says that the limiting function Psi does not increase with the box size. No proof step is named |
| M3-C2, no critical element | none in this part | Given the sign, a restatement of the target (L786–790) |
| M3-L1 to L3, one-cell factorization | 2066, 2069, 2073, 2244 to 2293 | See the table |
| M3-F1, slab flux (F) | 2055, 2056 | See the table |
| M3-F2, doubling step for slab flux bounds | **none** | "Not yet stated exactly" (L822–824). It is not a step until somebody writes it down |
| M4, exit from a stiffness | 2072, 2083, 2241, 2254 | See Item 1 |
| M5-P, dressed stiffness engine | 2060, 2064, 2067, 2071, 2077, 2198 to 2317 | See Item 3 |
| M5-Sigma, stiffness of block holonomies | **none** | The one-loop decrement down to a fixed coupling, for every law in a class. Fixed classes of this kind meet the counterexamples of rows 1953 and 1963. For the Wilson law alone it is the same question as Item 3 |
| M5-SF, Schroedinger-functional stiffness | 2067 to 2091, 2198 to 2317 | The slab form of it is Item 3 |

Three leaves were never attacked. None of them comes with a proof step, so none goes into section 1.
