p='work/pass2/R18.md'
s=open(p,encoding='utf-8').read()
assert '## Table check' not in s
t='''
## Table check

`review.md`, section 3, opened only after the sections above were written. Its line numbers are those of the evening of 2026-12-23; the file is still being edited, so go by the row numbers.
**No verdict in the table changes.** Two descriptions are wrong (1, 2), one is too weak (3), the others miss something. Items 2, 7, 8 and 9 concern rows that are not mine but rest on an inventory entry of this batch.

1. **"2020-2026, 2030, 2031, 2036" (L690): "(TN-free) was reopened by check 2020 and closed by the guide 2027". WRONG.** A guide closes nothing. The guide says so: "All intervals and decisions are GUIDE only." (`gap-tnfree-guide-astra62.md` L25), "The fate of the criterion for all sufficiently large tori
remains open" (L109). The log only sets a priority: "this GUIDE deprioritises a TN-free proof row at 51/50" (F:2112). The table contradicts itself here, since its row for 1992-2027 (L685) says "its large-torus fate is open". Better: "reopened by check 2020, set down in priority after the guide 2027, not decided". Fixed coupling, so nothing follows for the gap.
Missing in the same row:
   - "scopes narrowed where needed" is true for the live steering text only (60 edits, row 2036, F:2121). The inventory file still has every old cell (`gap-citation-pass-opus.md` L144 "inventory L72: not editable"), and the log rows were left as they are. Whoever cites the inventory needs the table in my section on row 2021.
   - "Finished" is true for the checks, not for what they reopened. The entries of checks 2025 and 2026 never got into a registry, though `test-registry-check.md` L95 says "These need registry entries and redo rows under rule 14(d)." No redo row exists for S10, W2, W3, W7, K5, K6, G2, G4, G5, G8, L1, L2, L8, L10. The same gap belongs in the
   row on the registries (L775). My reading is that nothing is lost for the limit (section on row 2021, "Were the reopened entries redone?").
   - Row 2021 is the list itself, not a re-check of it; row 2030 checks one formula of row 1868; row 2031 replays the lost Lean files of row 2022.

2. **"1984/1991, 1986" (L684): "Quenched form fails at every beta > 1 (check 1983)". WRONG.** This is the over-broad use of entry L1 that check 2025 corrects. What fails at every beta > 1, on large cubes and for every exterior, is one certificate, the number 3 - beta sigma(R). "The true quenched gap of mu_R at any exterior. L1 is about a lower bound, not about the
gap." (`gap-obscheck-openai-b-opus.md` L39). A quenched gap uniform over ALL exteriors fails above 4 G_3 (about 1.0109), through the flat exterior and a cited infrared bound (same line). For a single exterior row 1984 itself says that the quenched part "is open at every beta >= 1 for every single background" (`gap-dia-fable.md` L272).
"Rightly stopped" stays: fixed coupling.

3. **"1992/1993 ... 2027" (L685).** (a) "almost no room" is too weak for the guide. The numbers 1.008 to 1.035 are the lower five-SE ends of a LOWER test whose threshold is 1, for one fixed frame (L101-L107); the guide's verdict is "NO ROOM" on every tested cube, and the frames found by its search give 1.143 to 1.153 at 51/50 (L51-L53, L65-L67).
(b) "Box form dead on numbers" needs its status: 0.472 is a guide number, sides above 16 "remain untested" (`gap-boxgap-guide-astra62.md` L108), sides at most 8 are excluded by proof (row 1999). Check 2025: "Listing it under "Ruled out" is not justified by rule 12 (g)" (L111); a heat-bath gap together with a separate variance bound for the linear sources stays open (L92, L111).
Verdict unchanged: one bare coupling near 1.

4. **"2005/2007, 2008-2015, 2028, 2040" (L686).** The three polymer criteria and the one-spectator certificate come from row 2040, which nobody checked: "unchecked, they steer nothing until checked" (F:2125). Row 2014's own two obstructions, checked in row 2020, are narrower: pointwise curvature on invariant tests, and one Kotecky-Preiss sum with six-cycle activities. Verdict unchanged.

5. **"2016-2018" (L688).** The row describes only Section 6 of the crux note. Missing: (a) the note claims to refute row 834's nonlinear diamagnetic inequality, and that claim falls: "FAILS as printed" (`gap-crux-carbon3-check-b-astra62.md` L25), and even a repaired version "would leave an inequality restricted to those cubic slabs to check" (L33). So row 834's inequality on 3D cubic slabs is
not refuted. (b) The four-colouring of the links (Theorem 8.1(1), checked) is the part that later work used: rows 2105, 2116-2119, 2121, 2127, 2128, 2133, 2135, 2138. (c) The twin that copies the marks of row 1968, in its corrected form (L53). (d) Pieces of (BN') to 28/25, checked, used by nobody. Verdict right.

6. **"2019" (L689).** (a) Only the first half of the second proposal was done in row 2061, and for the release's own coupling (`gap-scalelock-astra62.md` L254; the review says so itself in N3). The second half, a repair of (WRAP-H) by a changed region price (`gap-approach-eval-neon.md` L255; (POS), (REP) at L232), was not done; it is the parked item of the row "1933-1936, 1938/1939".
(b) (FU-B) is not a doubling step. It compares the twist ratio of one torus with that of a flat-wall slab at the same coupling (`cmteh-fluxbridge-opus.md` L195-L198). The doubling map of row 2431 is rightly described; my own table had missed it and is corrected. (c) Missing: the alternative "Rank 3b", an explicit small-stride block step (L202-L206, L261), turned down in
`gap-crux-skeleton-combined.md` L975; ultraviolet. (d) Missing: the note is by a weaker model and no row checked it. (e) "was never done" is right for the record; the review has since re-derived the theorem of row 2055 itself (its Item 4 and test T7), so the first proposal is settled.

7. **"1968/1971, 1974, 1975/1977" (L681).** Verdict stands. But the row names averages as the only way out. Check 1977 leaves more: "full kernels K_f(U,V) evaluated at new crossed endpoint pairs", "the spectrum of T tested against the projections (6)", "arguments that use Wilson structure absent from T (x) S", and "anything aimed at the second plug-in ExpClusters"
(`gap-purity-mark-astra62-check-opus.md` L104). No inequality is written for any of them, here or later. This is the one stop in my table of stops where a PROVED tool on the calibrated trajectory at physical size was left lying, so it deserves the longer sentence.

8. **"1926" (L664): "Rightly stopped (fails its own test)".** Missing: "**A conditional floor remains live.**" (`gap-obscheck-weak-astra62.md` L48). The later row on 2029-2191 (L693) says that W6 "was tested later ... where its uniform form fails"; the check of that test limits it to "this zero-centred equal-radius window on this one fibre"
(`redo-2022-3-check.md` L87). Ultraviolet, verdict unchanged.

9. **Section 1.4 (stops that were wrong in form).** Seven stops of the same range rest on an inventory entry used beyond its scope and are not listed there. All are harmless: row 1949 (brief: a kill test of STEP-1 that does not exist, F:2034), 1974 (stopped after nine minutes because "a stronger target is worse", F:2059), 1990 ("leaves only", F:2075), 1995 (cut-off 1.19, F:2080), 2001/2002
("dead at GUIDE level", F:2086, F:2087), 2033 ((TN-free) "can refute", `gap-direction-1201-fable.md` L38), 2189-2192 (briefs, "Must avoid" without the readout, F:2278-F:2281). Details in the table of stops above, items 5, 16, 12, 8, 9, 10, 20.

**Rows I agree with, after comparison:** 1927/1929 (K2-TWIN used within its scope), 1947-1952, 1953-1960 (the list of exceptions is the one of check 2023, W10), 1967-1990, 2029-2191 apart from point 8, 2033-2056, 2392/2407 and 2393/2412, 2396/2415 and 2397/2416.
'''
s=s.rstrip('\n')+'\n'+t
open(p,'w',encoding='utf-8').write(s)
print(len(s.splitlines()))
