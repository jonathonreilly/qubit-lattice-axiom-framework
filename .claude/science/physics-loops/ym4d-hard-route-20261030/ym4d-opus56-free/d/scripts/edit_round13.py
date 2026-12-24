import os
base=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
new=os.path.join(base,'work','new')
def rep(f,a,b):
    p=os.path.join(new,f); t=open(p).read()
    assert t.count(a)==1,(f,a[:80],t.count(a))
    open(p,'w').write(t.replace(a,b))

# --- sec5: clarifications
rep('sec5.md','## 5. Route T: two large directions at one fixed physical size, from data on small periodic cubes','## 5. Route T: two large directions at one fixed physical size, from data on one small periodic cube')
rep('sec5.md','a move changes only the phi_x at distance <= r + 1 from its place, and it uses only the f_x at such distances. The box Lam','a move changes only the phi_x at distance <= r + 1 from its place, and it uses only the f_x at such distances. (The hyperplanes at which the signs of a twist sit can be moved away from the cube by a central gauge transformation, and A does not change under these.) The box Lam')
rep('sec5.md','It holds to 10^{-12} on 8 twisted boxes up to 4^4, for every colour, with W = 1 and W != 1','It holds to 10^{-12} in 8 cases (7 shapes of twisted boxes up to 4^4), for every colour, with W = 1 and W != 1')

# --- sec0
rep('sec0.md','plus one estimate; the estimate concerns periodic cubes of two sizes only, without twist and without a long direction | PROVED as an implication. Statement and main ideas are due to a draft in your record (row 2453, Theorem 1130), which had no check on file; proof and hypotheses are given here in a form of their own. That the public construction delivers the cube data is claimed in that draft and is CITED here; an audit of that part found no failing step, but the draft has to run the release\'s proof again with other parameters. See Section 5.4 |',
 'plus one estimate; the estimate concerns one periodic cube only, without twist and without a long direction | PROVED as an implication. The statement and several tools are due to a draft in your record (row 2453, Theorem 1130), which had no check on file. The hypotheses are put in a form of their own here, and the proof is new and much shorter (one cube instead of two, no mixed differences). That the public construction delivers the cube data is claimed in that draft and is CITED here; an audit of that part found no failing step. See Section 5.4 |')
rep('sec0.md','Theorem 7 replaces that inequality by an exact local identity and one estimate on small periodic cubes, an ultraviolet input without twist and without a long direction.','Theorem 7 replaces that inequality by an exact local identity and one estimate on one small periodic cube, an ultraviolet input without twist and without a long direction.')

# --- sec8
rep('sec8.md','Theorem 7 shows that such an analysis on small periodic cubes is enough.','Theorem 7 shows that such an analysis on one small periodic cube is enough.')
rep('sec8.md','Theorem 7 is the way around this: it needs cubes of two fixed sizes only.','Theorem 7 is the way around this: it needs one cube of a fixed size only.')

# --- sec9
rep('sec9.md','The part that matters was audited in round 8 (no failing step, one small gap, closed), but only by language models, and it is not a formal consequence of the release\'s theorems: the proof has to be run again with other parameters. Section 5.4 says what was looked at.',
 'The part that matters was audited in round 8 (no failing step, one small gap, closed), but only by language models, and it is spread over many sections of the draft. Section 5.4 says what was looked at.')
rep('sec9.md','What is missing is a complete written proof from the release\'s statements, and the re-run of the release with long first plateau and periods polylogarithmic in B, best done in Lean, because everything there is a choice of parameters in existing theorems. With them Corollary 7.1 is a gap',
 'What is missing is a complete written proof from the release\'s statements, in one place; with the calendar lemma of Section 5.4 it is no longer necessary to go into the proofs of the release. With it Corollary 7.1 is a gap')

# --- sec7
rep('sec7.md','I checked two points of this again myself: the function that fixes the least period (`Wait.engine`) and all places where a least length is assigned.',
 'I checked two points of this again myself: the function that fixes the least period (`Wait.engine`) and all places where a least length is assigned.\n   (Later I read the statement once more. It is universal in B and in the calendar, so nothing has to be run again; what is needed is a calendar with the right periods, and that is the lemma in Section 5.4, item 1.)')
t=open(os.path.join(new,'sec7.md')).read().rstrip('\n')
t+="""

*Referee L* (files in `work/refL/`), a fresh subagent, read Section 5 as it stood in round 12, with cube data for two sides. Verdict: no failing step in 5.1 and in the proof of Theorem 7; the theorem follows from its hypotheses. He found no dependence on d, no circular step and no hidden conclusion: the trivial data (phi = 0, f = the density of Wilson's action) satisfy the hypotheses at d = 1, also for U(1), where the conclusion is false; so the group must enter in the proof, and it does so first in Step 2 (b). His points, all accepted:
1. The last sentence of Corollary 7.1 claimed too much for base sides between 8 s and 2 s m(eta).
2. The equivariance in (S1) was demanded for all sign functions on the fine lattice; only those that are constant on the cells of level zero are used, and only for those can it be expected.
3. That W(0) is a multiple of the identity is essential in Step 2 (a) (for a non-scalar W(0) the sums over shifted grids differ by 1.37 at s = 24, for a scalar one by 0.009).
4. The constant in the cut of large actions has to exceed 9/2; the bound q_x <= C_2; a sup norm that was not named as such; one use of z = z^{-1} that holds only for SU(2); two citations (sections 625 and 631 of the draft).
His tests: (5.5) with random phases and random matrices W on sides 2 to 5, to 2e-11; log det H - 2 v I between -4.7 and 2.6 on sides 2 to 5; the sums over grids on sides 4 to 64; the formula for Z* on a one-site twisted box by simulation, log-ratios -0.049(11), -0.020(13), -0.000(17), -0.013(18) at beta = 20, 40, 80, 160; Phi_G(4n') from 0.00291 at n' = 2 to 0.00033 at n' = 64.
Not checked by him: that cube data exist for d > 1, and the theorem end to end for d > 1.

**Round 9, on the new proof of Theorem 7.**

After referee L's report I found a shorter proof of Theorem 7, which needs the data on one cube only; it is the one in Section 5 now. The old text with four bridges, a mixed difference and a second cube is kept as `work/bak/round13/sec5.md`. What referee L checked and what is unchanged: 5.1, Step 2 (a) to (e), the path in Step 3, Step 4, Step 6. New: Lemma 7.2 in place of the four bridges, Step 2 (f) with Lemma 7.3, and Step 5.
"""
open(os.path.join(new,'sec7.md'),'w').write(t)
