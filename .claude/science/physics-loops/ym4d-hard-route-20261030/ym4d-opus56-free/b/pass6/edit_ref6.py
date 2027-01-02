import io,re
def edit(path, reps):
    t=io.open(path,encoding='utf-8').read()
    for a,b in reps:
        assert t.count(a)==1,(path,t.count(a),a[:90])
        t=t.replace(a,b)
    io.open(path,'w',encoding='utf-8').write(t)

edit('../pass4/s00.md',[
 ("it uses 8.2 to 8.4 and the inputs listed in 12.2. Sections 2 to 4, 8, 9 and 10 are independent of each other and of the public constructions.",
  "it uses section 8 (8.2 to 8.4 and the arguments of 8.6 (c) and 8.7) and the inputs listed in 12.2. Section 10 uses section 2, and one remark in section 9 uses the argument of Lemma W3; otherwise sections 2 to 4, 8 and 9 are independent of each other. None of sections 2 to 10 uses the public constructions."),
 ("2281 section 6.2, 2432 Theorem 3 (c) | the contraction for the neutral traces N_j themselves; the bounds on all 63 ratios |",
  "2281 section 6.2, 2432 Theorem 3 (c). Two-sided bounds on all twist ratios on another box shape: row 1161 | the contraction for the neutral traces N_j themselves; bounds on all 63 ratios in terms of Phi_ev(D) alone |"),
 ("from flux energy to an area law: Tomboulis and Yaffe, Kanazawa;",
  "from flux energy to an area law: Tomboulis and Yaffe, Kanazawa; the statement as a target, and a sketch of the step from a vortex weight and a uniform gap to a tension: row 669, Lemma 5;"),
 ("Each of the first four referees found a missed credit or an overstatement in the version it was given; all are corrected. The fifth checked the part of row 2453 on which section 12 rests, and found no step that fails.",
  "Referees 1 to 4 and 6 each found a missed credit or an overstatement in the version they were given; those are corrected, one of them (Lemma 5 of row 669) only on the second request. Referee 5 checked the part of row 2453 on which section 12 rests, and found no step that fails. Referee 6 read the whole file and found no step that fails."),
])
edit('../pass4/s05.md',[
 ("Then exactly\n  Phi_ev(a) = 2 delta + 16 log(1+eps) - log(1+eps'), and for Phi_ev(a) <= 1/36",
  "Then exactly\n  Phi_ev(a) = 2 delta + 16 log(1+eps) - log(1+eps') with delta = a (8 log lambda_1 - log lambda_2), and for Phi_ev(a) <= 1/36"),
])
edit('../pass5/secS_1.md',[
 ("- Row 862 lists a lower bound for the tension as open,",
  """- **Rows 669 and 676** (record/library/gap-skeleton-max.md, L289 and nodes N3, N4; gap-skeleton-final.md, T3 (a), T4): the statement itself is a target there, "a mass gap and an area law, at weak coupling, with two infinite directions, uniformly in the cutoff". Lemma 5 of row 669 (L297) also has, as a
  sketch, the step used in (S.2) below: a vortex weight bounded for all long sides, and a gap uniform in the long side, give a tension sigma >= c F_0/L_0^2 with L_0 = C m^{-1} log(1/F_0). The vortex bound used there is the bare one, which depends on the cutoff. I had missed this; referee 6 found it (referee 2 had already asked for it).
- Row 862 lists a lower bound for the tension as open,"""),
 ("twist37.md, and vortex44.md (working notes, no check on file) with Z^{tw}/Z >= c exp(-C D),\n  D = (beta n^2/H^2) log(2H), H = min(n, sqrt(beta)), for SU(2) on n^4 sites.",
  "twist37.md, and vortex44.md with Z^{tw}/Z >= c exp(-C D),\n  D = (beta n^2/H^2) log(2H), H = min(n, sqrt(beta)), for SU(2) on n^4 sites; vortexcheck44.md, a reading by the same model family, finds no further failing step and improves D to beta + n^2 log(2 min(n, sqrt(beta))).\n  The idea that a twist costs less when its flux spreads over the plane across the vortex is in Kovacs and Tomboulis (hep-lat/0002004), without a bound."),
 ("- Neither I nor referee 4 found an earlier statement of the lower bound in (c), in build.md, record/library, FINISH.md, _astra-thread, Misumi's paper or on the web (searches, not a guarantee).",
  "- So the lower bound in (c) was a known target. Neither I nor referees 4 and 6 found an earlier proof of it, or of a vortex weight uniform in the cutoff, in build.md, record/library, FINISH.md, _astra-thread, Misumi's paper or on the web (searches, not a guarantee)."),
 ("**What is new here:** the lower bound in (c). It comes from Proposition T:",
  "**What is new here:** Proposition T, and with it the lower bound in (c):"),
 ("The point of (S.2): the correction 3 g_1 to the linear law decreases like exp(-c Lambda/S),",
  "The point of (S.2), which is the step sketched in Lemma 5 of row 669: the correction 3 g_1 to the linear law decreases like exp(-c Lambda/S),"),
])
# second cutoff renamed
p='../pass5/secS_2.md'; t=io.open(p,encoding='utf-8').read()
i=t.index("*The fluctuations.* Let chi' = 0"); head,tail=t[:i],t[i:]
j=tail.index("*(3), the action.*")
mid,rest=tail[:j],tail[j:]
n=mid.count("chi'")
mid=mid.replace("chi'","psi")
assert "chi'" not in rest
io.open(p,'w',encoding='utf-8').write(head+mid+rest)
print('renamed',n)
edit('../pass4/s14.md',[
 ("They found no failing step of weight in the main theorems, but they found wrong or missing credits in each of the first four versions.",
  "They found no failing step of weight in the main theorems, but they found wrong or missing credits in every version of this file, the last one included."),
 ("The consequence at the end of 12.1 (what is left when the cutoff goes to zero) was added after the last referee.\n",""),
])
t=io.open('../pass4/s12.md',encoding='utf-8').read().rstrip('\n')
t+="""

- **Referee 6** (fresh subagent, for the whole file, told to form its verdicts before opening the earlier reports). Report: work/ref6/report.md; the version it was given: work/ref6/attack_as_given.md.
  - *Mathematics:* no step that fails, in any statement marked PROVED or PROVED GIVEN. It re-derived the estimates that carry weight, tested Lemmas W1 and W2 on 796 random models and the twist algebra with exact fractions, and built its own vortex for SU(2) and SU(3). It did not check the inputs of section 12.
  - *Credits and wording: WRONG in five places, corrected.* The tension bound of Theorem S is a target in rows 669 and 676, and the step (S.2) is a sketch in Lemma 5 of row 669; vortex44.md has a check on file; row 1161 has bounds on all twist ratios; Kovacs and Tomboulis have the idea of spreading the flux; section 0
    called sections 2 to 10 independent, which section 10 is not. Also delta was undefined in 5.3, and one symbol had two meanings in 12.6. I checked rows 669, 676, 1161 and vortexcheck44.md at the source.
"""
io.open('../pass4/s12.md','w',encoding='utf-8').write(t)
print('ok')
