# one-time edit of log18.md: Lean check of C.2-C.4, shorter proof of C.4, exact 2D test in finite volume, two lines found on file
p='log18.md'
s=open(p,encoding='utf-8').read()
old="`check_remark16.py`: Remark 1.6 and the example in C.0 on exactly solvable models (two-dimensional SU(2) theory, Ising model on tori), 181 cases, no violation (a first run flagged one case, which was an underflow of eps below 10^(-308); repeated with logarithms).\n"
assert s.count(old)==1
new=old.rstrip("\n")+""" `check_finite_volume_2d.py`: the finite volume statements of Theorem 6 (loops, twist cost, lines at positive temperature) on the two-dimensional SU(2) theory times transverse copies, which is exactly solvable: 68,888 cases, no violation; largest ratio of value to bound 0.33 for loops, 0.09 for the lines, 0.002 for the twist (a first run stopped with an underflow of the bound; repeated with logarithms).
  *Lean, and a shorter proof of C.4.* `lean/AreaLawInduction.lean` (d = 4) and `lean/AreaLawInduction3.lean` (d = 3) contain the inductions of Lemma C.2, Lemma C.3 and Proposition C.4 and the iteration of Theorem 1, for functions with values in any linearly ordered field; the hypotheses are Lemma 1.2 and Lemma C.1. Both compile with the standard axioms only. Writing this showed that the case distinction in the second half of the proof of C.4 (the "Step 2" that the referee of version 8 read) is not needed: if the claim is proved by induction on k+m for all p at the same time, the box [k,m;p,p] with p <= k+m comes from [k,m-1;p,p] by one doubling. The text now has this shorter proof. The statement and all constants are unchanged.
"""
s=s.replace(old,new,1)
old2="Not written out.\n- **Versions 6 and 7: the area law from the box test"
assert s.count(old2)==1
new2="""Not written out.
  (l) Two more ideas that turned out to be on file in the record. First, "no zeros of the partition function on tori in a complex neighbourhood of [0,beta] implies the box test, hence a gap and now also an area law". This is Route Z of the record (`gap-zero-transport.md`, `gap-zf-box-s.md`); it is there with the right scaling: on periodic tori the winding flux sheets limit the zero-free strip to half the width that would give the physical scale. New is only that the area law follows as well, by Theorem 6. The absence of zeros is not known beyond strong coupling. Second, SU(2) on R^2 times a small torus with 't Hooft flux, where weak coupling, a gap and confinement by fractional instantons go together, and then growing the torus. This is `gap-s1-opus.md` and the ideas I6, G7, (MON') of the record; the continuation in the size of the torus is the same crossing at intermediate coupling, and nothing monotone is known there.
- **Versions 6 and 7: the area law from the box test"""
s=s.replace(old2,new2,1)
open(p,'w',encoding='utf-8').write(s)
print(len(s))
