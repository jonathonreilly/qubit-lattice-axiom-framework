import io
p='work/v9-part4-5.md'
s=io.open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90])
    s=s.replace(o,n)
def cut(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i)
    s=s[:i]+new+s[j:]
rep('| Q_8, 2T, 2O, 2I | see 5.3 | see 5.3 | 0.98 to 1.07 (GUIDE) |','| non-abelian closed subgroups of SU(2) other than SU(2) | see 5.3 | see 5.3 | 0.98 to 1.03 (GUIDE) |')
rep('A quantitative form is sigma(beta) >= const m_2D(c beta)^2, in lattice units.','A quantitative form is sigma(beta) >= const m_2D(c beta)^2, in lattice units, for beta >= beta_0. (For small beta it is false: there sigma = log(4/beta) and m_2D^2 is about log^2(4/(c beta)).)')
cut('### 5.3 A test on finite subgroups','### 5.4 Two tests with other weights','''### 5.3 A test on finite subgroups of SU(2) (GUIDE; pre-registered, then repeated by the referee)

Comparing at equal coupling could still fail badly for some non-abelian group. The finite subgroups of SU(2) test this cheaply, because both models freeze at a finite coupling. The rule was written down before any run
(work/subgroups/PREREG.md): a ratio above 1.30 for any of them kills the route at tolerance 3/2, a ratio above 1.72 kills it at tolerance 2, and a pass proves nothing.

*My runs* (work/subgroups/sub.c, heat bath over all group elements): in 4D a start half ordered and half random, to see which phase wins, at L = 6 and 8; in 2D the peak of the specific heat at L = 32 and 64. *The referee's runs* (its own programs refB_freeze.c and refB_integrate.py,
output refB_runs.txt): in 2D the second-moment correlation length over L at L = 32, 64, 128; in 4D the point where the free energies of the two branches are equal. Its errors are grid spacings, not statistical errors.

| Group | 2D, mine | 2D, referee | 4D, mine (L = 8) | 4D, referee | published 4D values (arXiv:2201.09625; arXiv:1906.11213) | ratio 2D/4D (referee) |
|---|---|---|---|---|---|---|
| Q_8 | 1.24 | 1.245(5) | 1.22-1.26 | 1.238(3) | 1.15(15); none | 1.01(1) |
| 2T | 2.22 | 2.22(1) | 2.18-2.20 | 2.155(5) | 2.15(15); 2.24(8) | 1.03(1) |
| 2O | 3.30 | 3.25(1) | 3.24-3.28 | 3.186(5) | 3.20(10); 3.26(8) | 1.02(1) |
| 2I | 5.9-6.2 (broad) | 5.77(3) | 5.80-5.85 | 5.66(1) | 5.70(20); 5.82(8) | 1.02(1) |
| binary dihedral, order 12 | not run | 1.47(1) | not run | 1.49(1) | | 0.99(1) |
| binary dihedral, orders 16 to 128 | not run | 1.485(10) | not run | 1.51(1) | | 0.98(1) |
| Z_5, Z_6, Z_8 | not run | 1.05, 1.11, 1.12 (recalled; its runs agree) | not run | 0.99(1), 1.005(5), 1.005(5) | | 1.06, 1.10, 1.11 |

**Outcome: no obstruction.** Every type of non-abelian closed subgroup lies between 0.98 and 1.03. The largest ratios are those of the cyclic groups, and they tend to the value of U(1). So the binding condition is c >= 1.108.

*What was weak in my own part, according to the referee.* (a) The peak of the specific heat is not the end of the disordered phase. For U(1) it would give a ratio of 0.96 instead of 1.108, so my test could not have seen the one violation of c = 1 that is known, and its pass said little. (b) My 4D values for
2T, 2O and 2I are 2 to 3% too high, because the half-and-half start drifts down with L. (c) I left out the dihedral groups, and I did not run the check with Z_2 in 2D that the rule had promised. The referee ran both; the check passes. (d) My logs do not record sweeps, seeds and errors.

''')
rep('### 5.4 Two tests with other weights for U(1) (GUIDE; the second pre-registered)','### 5.4 Two tests with other weights for U(1) (GUIDE; the second pre-registered; not refereed)')
io.open(p,'w',encoding='utf-8').write(s)
i=s.index('### 5.2'); j=s.index('### 5.4'); print(s[i:j])
