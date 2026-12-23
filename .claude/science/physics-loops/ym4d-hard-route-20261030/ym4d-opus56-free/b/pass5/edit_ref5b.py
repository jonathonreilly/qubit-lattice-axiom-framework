import io
def edit(path, reps):
    t=io.open(path,encoding='utf-8').read()
    for a,b in reps:
        assert t.count(a)==1,(path,t.count(a),a[:80])
        t=t.replace(a,b)
    io.open(path,'w',encoding='utf-8').write(t)

# --- summary table
edit('../pass4/s00.md',[
 ("(read by me, parts by others and by referee 4; no failing step found; not checked in Lean)",
  "(read by me and by two fresh referees; no failing step found; not checked in Lean)"),
 ("they hold, or no failing step was found; one bound in critic142.md is not proved by its text |",
  "they hold, or no failing step was found; for row 2453 two fresh referees found the same (sections 609-659 and 713-724); one bound in critic142.md is not proved by its text |"),
 ("Each of the four referees found a missed credit or an overstatement in the version it was given; all are corrected.",
  "Each of the first four referees found a missed credit or an overstatement in the version it was given; all are corrected. The fifth checked the part of row 2453 on which section 12 rests, and found no step that fails."),
])

# --- section 11, item 5
edit('../pass4/s11.md',[
 ("This is one reading by one reader; no step was recomputed by machine. It deserves an independent check from the\n   bottom up, since section 12 rests on it.",
  """No step was recomputed by machine.
   *Independent check of sections 609 to 659.* Referee 5, a fresh reader who was not shown my reading, went through these sections and the earlier lemmas they use and re-derived the main estimates (work/ref5/report.md). It found no step that fails: given the statements quoted from the Lean release, Theorem 1112,
   Lemmas 1128 and 1129, Theorem 1130 and Lemmas 1072, 1103, 1104 hold. Two findings. Eight lemmas (1072, 1075, 1083, 1086, 1087, 1094, 1103, 1126) use more of the Lean construction than the statements quoted in the note say; it went to the cited files or proofs and found each use justified, by reading.
   And the gap needs the untwisted asymptotics only up to a power of B, so the sharp zero-mode integral of sections 640 to 645 is not needed for it. It tested the leading coefficient of (2393) on an actual integral, SU(2) on one site with the twist: 1.016(2) times the prediction at beta = 80, the deviation falling like
   1/beta. (I reran this script: 1.0155(19).) Sections 713 to 724 were read in full by referee 4, with the same outcome.
   *Still missing:* a Lean replay of the edits behind Lemmas 198, 410, 1072 and 1103, and a check of the public construction itself."""),
])

# --- section 12, status and inputs
edit('secS_1.md',[
 ("Sections 609 to 664 and 713 to 724, on which this section rests most directly: only by me,\nline by line, and 713 to 724 also by referee 4. No failing step was found (section 11, item 5, says what was not followed).",
  "The parts on which this section rests most directly: sections 609 to 659 by me and by referee 5,\nsections 713 to 724 by me and by referee 4, both fresh readers. No failing step was found (section 11, item 5, says what was not followed)."),
 ("Lemmas 1072, 1103 and 1104 were read by me. Nobody has compiled the edits:",
  "Lemmas 1072, 1103 and 1104 were read, with the Lean files they cite, by me and by referee 5, who found no failing step. Nobody has compiled the edits:"),
])

# --- section 12, what is weak
edit('secS_3.md',[
 ("The parts on which Theorem S rests most directly (sections 609 to 664 and 713 to 724 of row 2453) were read only by me, 713 to 724 also by referee 4; if a statement there is wrong, Theorem S may fall with it.",
  "The parts on which Theorem S rests most directly (sections 609 to 659 and 713 to 724 of row 2453) were each read by me and by one fresh referee, not by an expert; if a statement there is wrong, Theorem S may fall with it."),
 (" 4. sigma_*(B) is far from sharp, see above.",
  """ 4. sigma_*(B) is far from sharp, see above.
 5. No threshold on B is explicit. The proof needs high powers of log B to be below B^{1/4}, and (2396) needs a power of 1/log B to be below e^{-64 pi/n}. So B is astronomically large, and the sizes a_v, though they stay fixed when the cutoff is removed, are far below any scale of physical interest."""),
])

# --- section 8, credits
edit('../pass4/build_s08.py',[
 ("(labelled PROVED there; no check on file; I read the chain, see section 11): the trace G_+ below",
  "(labelled PROVED there; sections 653-659 read by me and by referee 5, no failing step found, see section 11): the trace G_+ below"),
 ("I read its proof and found no failing step (section 11).",
  "Referee 5 and I read its proof and found no failing step (section 11)."),
])

# --- referee log
t=io.open('../pass4/s12.md',encoding='utf-8').read().rstrip('\n')
t+="""

- **Referee 5** (fresh subagent, not for my text but for the inputs of section 12: row 2453, sections 609 to 659, with the earlier lemmas they use). It was told not to read this file. Report: work/ref5/report.md, scripts in work/ref5/scripts.
  - *Result:* no step that fails. Theorem 1112, Lemmas 1128, 1129, Theorem 1130 and Lemmas 1072, 1103, 1104 hold, given the statements quoted from the Lean release. Eight lemmas use more of the Lean construction than those statements say; it followed the cited files and found each use justified, by reading.
  - *Not checked by it:* the Lean theorems themselves, Lemmas 174 to 180 in full (behind (504) and (506)), Lemmas 1077 and 1119 to 1122 (not used here), everything after section 659; no Lean run.
"""
io.open('../pass4/s12.md','w',encoding='utf-8').write(t)
print('ok')
