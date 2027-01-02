# one-time: referee 16 into the fill blocks and the log
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
f=rd('build/fill.txt')
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
f=rep(f,"Appendix C by three (versions 6, 7 and 8). None found a fatal error or a gap, and all their points are taken in. Version 9 of Appendix C (no condition on the ratios of the sides, all temperatures 1/L) is with a further referee at the time of writing. No human expert has read any of it.",
  "Appendix C by four (versions 6, 7, 8 and 9) and its central proposition C.4 by a fifth. None found a fatal error or a gap, and all their points are taken in. The few passages of Appendix C that were added or shortened after the last full reading (listed in section 18, version 9) are with a further referee at the time of writing. No human expert has read any of it.")
f=rep(f,"Appendix C three times (versions 6, 7 and 8). None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). Version 9 of Appendix C is with a further referee at the time of writing.",
  "Appendix C four times (versions 6, 7, 8 and 9), its central proposition C.4 once more on its own. None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). The few passages of Appendix C that were added or shortened after the last full reading are with a further referee at the time of writing.")
i=f.index("@@@REFEREE16")
f=f[:i]+"""@@@REFEREE16
Version 9 was read by a fresh referee (work/referee16): proved as written, no fatal error, no gap, nine minor points, taken in, and two small additions (temporal loops at positive temperature in (c); long transverse sides, C.9). Its own tests: 62 numerical inequalities recomputed; the best bounds that follow from the lemmas alone on all boxes with exponents up to 9 (no claim exceeded; the closest are C.3 (c) with 0.954 and (Ce) with 0.939 of the claim); exactly solvable SU(2) and U(1) theories with odd and unequal sides (198,900 loops, largest ratio to the bound 0.934 in infinite volume); 253 theories with seven finite groups on small three-dimensional tori ((Cc) in 80,868 cases, C.6 (a) in 481,160, C.5 in about 20,000; some of these bounds are attained); interacting Z_2 theories in d = 3 (C.6 (b) in 3,522 cases with odd and unequal sides, largest ratio 0.005) and in d = 4 with six independent couplings (C.1 (d), (Cc)); and an attempt to refute the theorem with deconfined Z_2 theories, in which eps(n) never fell below 2 log 2. No violation.
"""
wr('build/fill.txt',f)
l=rd('log18.md')
l=rep(l,"and the bound sigma * length for the energy of the states with electric flux on a periodic slice in (b), which is one line from Proposition C.4.\n",
 "the bound sigma * length for the energy of the states with electric flux on a periodic slice in (b), which is one line from Proposition C.4, and, from the report of that referee, temporal loops at positive temperature in (c) (Lemma C.5 (b) on the boxes of (Cf)) and the remark on long transverse sides in C.9.\n")
wr('log18.md',l)
print('ok')
