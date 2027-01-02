# round 25: last three points of referee 21 (section 6 of its report); exact matches, asserted
def sub(path, pairs):
    s = open(path, encoding="utf-8").read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, s.count(old), old[:70])
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)

sub("log18.md", [
 # 1. the new control run
 ("  | 64 * | 64 x 64 x 16 x 16 | 1.065 | 0.445 | 0.449 |\n",
  "  | 64 * | 32 x 32 x 16 x 16 | 1.07 | 0.467 | 0.524 |\n"
  "  | 64 * | 64 x 64 x 16 x 16 | 1.065 | 0.445 | 0.449 |\n"),
 # 2. the missing assumption
 ("  *What follows.* If the transition at beta_T = infinity is real, \"the gauge invariant states on the face have a gap for all beta_M and beta_T\" is not a theorem that waits for a proof. Where two phases coexist",
  "  *What follows.* Suppose that the transition at beta_T = infinity is real and survives at some large finite beta_T (the second part is only ARGUED, see above). Then \"the gauge invariant states on the face have a gap for all beta_M and all finite beta_T\" is not a theorem that waits for a proof. Where two phases coexist"),
 ("Then no argument can settle the gauge invariant states that treats all couplings alike, or that carries a gap monotonically from one coupling to another. And such a transition then needs no adjoint term and no large N: the plain SU(2) Wilson weight in four planes is enough, with the other two frozen, with positive couplings and reflection positivity in all directions. For six finite couplings this is not shown.\n",
  "So, under the same assumption, no argument can settle the gauge invariant states that treats all couplings alike, or that carries a gap monotonically from one coupling to another. If the jump exists at beta_T = infinity alone, there may be a gap at every finite beta_T, but not uniformly in beta_T.\n"
  "  The transition at beta_T = infinity, if it is real, needs no adjoint term and no large N: the plain SU(2) Wilson weight in four planes is enough, with the other two frozen, with positive couplings and reflection positivity in all directions. For six finite couplings nothing of this kind is shown.\n"),
 # 3. who checked what
 ("(`referee20/report.md`, `referee21/report.md`).* The proof below and the argued parts are correct. The first one corrected an early version,",
  "(`referee20/report.md`, `referee21/report.md`).* The first one read the whole entry and found the proof below and the argued parts correct; the second one read only the part on simulations. The first one also corrected an early version,"),
 ("is not there in a larger box at beta_T = 32 and 64. The text above is the corrected one.",
  "is not there in a larger box at beta_T = 32 and 64. It then read the corrected text and asked for three more changes: one more run in the table, the assumption at the start of \"What follows\", and this distinction between the two referees. The text above is the corrected one."),
])
sub("build/fill.txt", [
 ("Two later referees read the entries (o) and (p) of section 18. They corrected statements about simulations and one about the record, and found no error in the proofs there.",
  "Two later referees read the entries (o) and (p) of section 18 and corrected statements about simulations and one about the record. The first found no error in the short proof in (o), the second none in the lemma in (p)."),
])
sub("stop_draft.md", [
 ("- At beta_T = 32 two states appear in smaller boxes and become one in the largest box. So for couplings of this size nothing is decided.\n",
  "- At beta_T = 32 and 64 two states appear in smaller boxes and become one in the largest box. So for couplings of this size nothing is decided.\n"),
 ("If this is a true transition, the statement is false there and for very large finite beta_T.",
  "If this is a true transition, the statement is false there, and probably also for very large finite beta_T."),
 ("- A third one read the last additions, the entries (o) and (p) and the summary.",
  "- A third one read the last additions to (o), the new entry (p) and the summary."),
])
print("ok")
