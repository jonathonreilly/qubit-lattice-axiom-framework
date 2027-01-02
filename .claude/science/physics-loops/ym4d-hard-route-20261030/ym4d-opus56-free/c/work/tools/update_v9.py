# one-time update of brief_section.md, log18.md, build/fill.txt and tools/assemble.py for version 9 of Appendix C
import os,shutil
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
B='backup/before-update-v9'
os.makedirs(B,exist_ok=False)
for p in ('brief_section.md','log18.md','build/fill.txt','tools/assemble.py','anchor3/s1.md','anchor3/q0.md'):
    shutil.copy2(p,os.path.join(B,os.path.basename(p)))
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a)
    return s.replace(a,b)
# --- brief
b=rd('brief_section.md')
b=rep(b,"then the periodic states have one limit when all sides grow with bounded ratios (the same limit for every box that passes)",
        "then the periodic states have one limit when all sides go to infinity, in whatever way (the same limit for every box that passes)")
b=rep(b,"The test also gives confinement at the temperatures 1/(2^k D), k >= 1, with the same sigma, and the same proof works",
        "The test also gives confinement of static charges at every temperature 1/L, L >= 2D an integer, with the same sigma, and the same proof works")
wr('brief_section.md',b)
# --- log
l=rd('log18.md')
l=rep(l,"and (c) now holds for all shapes with bounded ratios of the other sides.","and (c) now holds for all shapes with bounded ratios of the other sides (version 9 removes this condition).")
new="""- **Version 9: no condition on the ratios of the sides, and every temperature.** The referee of version 8 found no error, but showed that the same lemmas prove more. Two of his four additions are now in the text, with proofs of my own:
  (i) The torus states converge when all sides go to infinity in whatever way (before: with bounded ratios). This is Lemma C.6 (b): start from a box that passes, double until the shortest side is reached, fix that side, and go on with the remaining directions; fixing one side changes the number u of Lemma C.2 by a factor of at most 4 (inequality (Cc)).
  (ii) Confinement at every temperature 1/L with an integer L >= 2n_mu, with the same tension (before: L = 2^k n_mu, k >= 1). The new parts are Step 1 of C.7 (c) (Lemma C.3 for a side L that is not a multiple of n_0), the convexity in L of the logarithm of the odd part, which gives the start of the induction, and a slightly longer transverse side.
  A remark at the end of C.7 adds an area law for spatial Wilson loops at these temperatures, by regarding the theory with one fixed side as a theory in d-1 directions; its constant is not optimal. The better constant 30 in place of 50 inside the logarithm (third addition) is only mentioned in C.9, and not written out.
  Tests: `check_area_v5.py` replays the new inductions on a grid of real L in [2n_0, 64n_0) for d = 3 and 4 (385,764 checks of (Ce), C.7 (c) Steps 1, 2 and the constants in C.6 (b); no violation). `check_limit_ising.py`: C.6 (b) on the two-dimensional Ising model on tori with arbitrary sides up to 400, by Kaufman's exact formula (checked against brute force on 2x3, 3x3 and 3x4): 4,966 cases, no violation. The bound is very generous there (largest ratio of difference to bound 2.7*10^(-5)); a control with sides 5 and 10 shows that the finite size effects are visible in this test (0.034 and 0.00098).
  Referees: @@REFEREE15@@ @@REFEREE16@@
"""
i=l.index("- **A gap on the face extends to finite beta_L (Theorem 7, Section 7.4).**")
l=l[:i]+new+l[i:]
wr('log18.md',l)
# --- fill blocks
f=rd('build/fill.txt')
f=rep(f,"STATUS (23 December 2026, version 8)","STATUS (23 December 2026, version 9)")
f=rep(f,"and confinement at the temperatures 1/(2^k D), k >= 1 (Theorem 6, Appendix C).","and confinement of static charges at every temperature 1/L, L >= 2D an integer (Theorem 6, Appendix C).")
f=rep(f,"Appendix C by two (versions 6 and 7). None found a fatal error or a gap, and all their points are taken in. The step added to Appendix C after that (version 8, Step 2 of C.4) is with a further referee at the time of writing. No human expert has read any of it.",
        "Appendix C by three (versions 6, 7 and 8). None found a fatal error or a gap, and all their points are taken in. Version 9 of Appendix C (no condition on the ratios of the sides, all temperatures 1/L) is with a further referee at the time of writing. No human expert has read any of it.")
f=rep(f,"Appendix C twice (versions 6 and 7). None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). The step added to Appendix C after that (version 8) is with a further referee at the time of writing.",
        "Appendix C three times (versions 6, 7 and 8). None found a fatal error or a gap; all their minor points are taken in (list at the end of section 18). Version 9 of Appendix C is with a further referee at the time of writing.")
i=f.index("@@@REFEREE14")
f=f[:i]+"""@@@REFEREE14
Version 8 was read by a fresh referee (work/referee14): proved as written, no fatal error, no gap, seven minor points (all taken in), and four stronger statements that follow with the same lemmas (see version 9). Its own tests: 1.15 million doublings along the path of the proof, the exact theories with the groups Z_2, Z_3, Z_4, Q_8, D_4 on small tori in d = 3 and Z_2 on 2^4, C.4 on 41,678 boxes of exact Z_2 theories that pass the test (largest ratio of the odd part to the bound 0.010), 8,000 cases of 1.2, 1.3, (Cb), (Cc), 5,040 of C.6 (a), the solvable SU(2) case, and an attempt to refute the theorem with deconfined Z_2 theories (there eps never fell below log 4 in d = 3 and log 8 in d = 4).
@@@REFEREE15
The new proof of Proposition C.4 (version 8, together with C.1 to C.3) is also with a separate referee (work/referee15) at the time of writing.
@@@REFEREE16
Version 9 is with a fresh referee (work/referee16) at the time of writing.
"""
wr('build/fill.txt',f)
# --- assemble script
a=rd('tools/assemble.py')
a=rep(a,'"REFEREE13","REFEREE14"','"REFEREE13","REFEREE14","REFEREE15","REFEREE16"')
assert a.count('anchor-gap-v8.md')==2
a=a.replace('anchor-gap-v8.md','anchor-gap-v9.md')
wr('tools/assemble.py',a)
print("ok")
