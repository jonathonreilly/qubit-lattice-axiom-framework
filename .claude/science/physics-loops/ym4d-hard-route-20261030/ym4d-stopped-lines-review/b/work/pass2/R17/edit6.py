"""Fourth edit: corrections found while reading review.md, and the section Table check."""
import io
P = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/R17.md"
s = io.open(P, encoding="utf-8").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep(
    "One small arithmetic check was run (`work/pass2/R17/frozen_electric.py`, used in sections 9 and 11).",
    "Two small arithmetic checks were run (`work/pass2/R17/frozen_electric.py`, used in sections 9 and 11; `work/pass2/R17/free_photon_16.py`, used in the Table check). "
    "`review.md` was opened only after the sections Candidates and Near misses were written; what it changed in my text is marked \"after review.md\".",
)
rep(
    "CS:784 asks for \"a refutation-only GUIDE first\"; not run later.",
    "CS:784 asks for \"a refutation-only GUIDE first\"; row 2532 has such numbers on sides 2, 3 and 4 without naming the leaf: \"Phi2 increases with beta at every tested "
    "coupling and side\" (opus56-attempt.md:84; found after review.md).",
)
rep(
    "Weaker than the seed, on the trajectory and at the physical length, no guide run after row 2048. Fails:",
    "On the trajectory and at the physical length; not refuted by the numbers of row 2532; not known to follow from the seed (gap-phys-seed.md:388, after review.md). Fails:",
)
rep(
    "It would show whether the budgets 1/16 are met at all at some b₀.",
    "It would show whether the budgets 1/16 are met at all at some b₀. After review.md: its test T7 argues that one bad end slice breaks (F) at every fixed b₀ on late cutoffs; "
    "if that is right, this run is not worth doing at all.",
)

s = s.rstrip("\n") + """

## Table check

Rows of `review.md`, section 3, that contain notes of this batch, and the places in sections 1 and 2 that speak about them. "Agree" means that I came to the same verdict from the notes.

1. **`review.md:650` (rows 2033–2056, drift condition).** Verdict "not worth a run": agree. To correct:
   - *"Left when neutral purity was retired as a target"* and *"The recorded reason was wrong"* give one of two recorded reasons. The other one was never withdrawn and is sound: (F) "at one b_0 is nearly as strong as the gap (N's own note), and the hierarchical form (CORE-L5) is not yet stated exactly. Wait for GUIDE 2056." (CS:437–440), repeated in CS:1016–1020. The same one-sided reason stands in `review.md:127` and `review.md:184`.
   - *Missing:* what guide 2056 decided. The complete fitted sums break the budgets at b = 1 only (FG:74–79). At b = 2 and 3 only four-link and fixed-axis sums were run (FG:97–110, 118–125). At the lengths used, b√σ of 0.36 to 0.40, (F) must fail anyway (section 9). So the guide is no evidence against (F) at a larger b₀, and none for it.
   - *Missing:* row 2055 is still unchecked in the record by a second provider; the review re-derived it (`review.md:757`).
2. **`review.md:651` (rows 2029–2058, 2191, weak signed step).** "Rightly stopped", "each strictly stronger than the last" (WC:391–399) and "weak end only" (SU:944–947, 967): agree. To add:
   - *The two guides are uninformative, and the log makes one of them look like a refutation.* FINISH.md:2143 calls the result of row 2058 "a pointwise violation of (P)'s inequality on that small geometry". The residual 0.00017847 is the constant H = 3d/u³ = 0.00018861 that enters because the pole was held at u = 16; the measured contrast is zero within its error. The "negative remainder" is the frozen electric value −744 (section 11). Row 2051 "neither supports nor refutes (A) on the tail" (WC:324). None of these numbers may be cited for or against (P), (A) or the sign in (14).
   - *(P) cannot be tested as written:* "finite but not effective" (WC:311).
3. **`review.md:652` (rows 2043–2048, 2059, sketches and merge).** "Not lines of attack": agree. *"the live parts became the rows below"* is too strong. Not taken into the merged tree and tried by no later row: the size of the one-cell norm on a guessed coarse law (AS:299), the trial measure from filled Landau modes (NE:261–264), the covariance as a sum over scales (CB:259–260), and the smaller items of section 13. In the tree but tried by no later row: M2c (CS:741–747), M3-L2, M3-L3 (CS:802–809), M3-F0, M3-F2 (CS:822–829), M5-Sigma (CS:863–867), SLAB-PER (CS:149–150). None of them is a candidate. "Plans, not proofs" leaves out that check 2059 confirms three proofs in them: the centre-free cubic consumer, the positive transfer operator for every group, and the decay on the infinite cylinder.
4. **`review.md:661` (rows 2045, 2066, 2069, 2073, one-cell factorization).** Agree with the stop. *Missing:* all these rows treat the ultraviolet half (7). The half of row 2045 at the physical length, test 3 (AS:151), was never looked at, although the author says it "could be attempted on a proposed coarse law as soon as a basis is specified" (AS:299). Also missing: the criterion is not necessary for a gap (AS:194), so a refutation of product references says nothing about the gap.
5. **`review.md:647` (row 2019).** Agree. *Missing:* the doubling map for one twist ratio, the third proposal, was worked out in row 2431, with its missing input: lower bounds on the neutral purities of the twisted boxes (cmtew-crux-fable-5-2.md:236).
6. **`review.md:564–587` (N3, "Every open leaf").** M2c (CS:741–747) and SLAB-PER (CS:149–150) are not in the list. *"Three leaves were never attacked before this review"* (`review.md:587`): with M2c, SLAB-PER, M3-L2 and M3-L3 it is seven. M3-L2 and M3-L3 are hidden behind "See the table"; the record says of M3-L3 that it "is never reached" (cmteh-windowtool-opus.md:307). The conclusion, no proof step in any of them, stands.
7. **`review.md:400–402` (test T5).** I recomputed its table for free photons (`free_photon_16.py`: 1.155, 0.582, 0.363, 0.262, 0.205, 0.169 for b = 1 to 6): right, and the conclusion that (16) cannot see a gap is right. The sentence *"This also fits the guide of row 2056, where the largest row number falls from 0.035 at b = 1 to 0.001 at b = 2 and 0.0001 at b = 3"* should go. These are lower bounds from four links (FG:100, 103, 106), not row sums; the complete row at b = 1 is 0.073 (FG:76); the note says "A trend in these lower witnesses leaves the trend of the true suprema open." (FG:93); and a fall by 30 and by 400 does not fit a table that falls by 2 and by 3.
8. **`review.md:425–476` (test T7).** Outside my notes; I did not re-derive it. Nothing in rows 2050, 2053 or 2056 contradicts it. It also hits the first open question of check 2053, the velocity bound at β_K (DC:294–301), if that is asked at every pair of pins. The review labels it ARGUED; the table should carry the same word, since "should be false" in `review.md:650` rests on it.
9. **`review.md:200` ("No stop at the crux rests only on a weaker model").** Holds for this batch. Two ideas were dropped on the word of a Gemini note alone, Alt-A and Alt-B: "C flags both itself" (CS:545–546). I looked at both; dropping them was right (2.g, 2.h).
"""
io.open(P, "w", encoding="utf-8").write(s)
print("ok", len(s))
