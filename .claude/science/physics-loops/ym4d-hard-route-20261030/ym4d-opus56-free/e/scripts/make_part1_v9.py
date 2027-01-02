import io
s=io.open('work/v6-part1.md',encoding='utf-8').read()
i=s.index('## 0. Bottom line'); j=s.index('## 1. Attacks considered')
new0='''## 0. Bottom line

**The mass gap is not proved here, and neither end of the open range of couplings has moved.** I found no way to control
four-dimensional SU(2) at order-one coupling at a fixed physical size. What the file contains:

| Section | Result | Mark | What it does for the crux |
|---|---|---|---|
| 3.1-3.5 | Theorem VT. In a relativistic theory with a stress tensor and polynomial energy bounds, let S(t) be the vacuum two-point function of the momentum density at distance t. There is a gap if and only if t^8 S(t) -> 0, and a small value at **one** distance is enough. The Yang-Mills theory constructed in November satisfies the hypotheses | PROVED from the hypotheses in 3.1; a fresh referee found no failing step. The hypotheses for Yang-Mills: read in the statements of the Lean release, not compiled (3.5). **The theorem is the record's** (run 2467, and in another form run 2456; both unrefereed there), and the method is Kai Xu's. Mine: the check, a shorter proof, a stability corollary | It replaces the crux by one inequality for one two-point function. The input itself is not proved, and by the theorem it is equivalent to the gap |
| 3.6 | Theorem TP. A small pressure at one low temperature, by a power, gives a gap in more than half of the vacuum sectors | PROVED from two cited results of run 2467; not refereed | A variant with fewer inputs. The record has stronger criteria of this kind (rows 2480, 2453, 2456) |
| 3.7 | A table of all one-scale criteria that I found in the record, with their losses and who checked them | a compilation; what I checked myself is stated there | **Phi <= 1/100 is not the weakest input on record.** The sharpest one asks for one number at one scale and loses nothing, but the two estimates behind it have had no referee, and FINISH.md does not mention it |
| 4 | Proposition W. A free Weyl fermion limits every one-box criterion that uses only torus data | PROVED; a small addition to row 705 | Shows how little better constants can still give |
| 2.2 | Lemma P. Tools that test the purity of a transfer operator may aim at 1/91 on one box shape, instead of about 1/1500 on four | PROVED (short). The idea and the two-line proof are in critic141.md | Constants only |
| 5 | The comparison "4D gauge theory against the 2D chiral model", which is (DF2) of row 669. New tests: U(1) forces a change of coupling c >= 1.108; the finite subgroups of SU(2) show no obstruction; a hard-constraint weight shows that the comparison is false for general weights | GUIDE (pre-registered simulations, partly repeated by a referee) | One of the record's two reasons for setting it aside has gone, since the 2D gap is now a posted theorem. The key inequality still has no proof idea |
| 10 | A version of the bootstrap that uses translations only | PROVED; superseded by section 3 | None beyond section 3 |

**What a proof still needs.** Every form of the crux that I know, in the record or here, asks for the same thing: a reason why the stress tensor of pure SU(2) theory fades at some physical scale, by a fixed factor below its value for free fields. The reason has to
fail for a photon and for a Banks-Zaks theory. No symmetry, positivity or anomaly argument that I tried can supply it (6.15), and I found no dynamical one.

'''
s=s[:i]+new0+s[j:]
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:80])
    s=s.replace(o,n)
rep('''supersymmetry. Answer: the whole bootstrap, and it can be driven by the vacuum two-point function alone. What does not survive is the source of
the smallness. There the attack stops; section 3.5 says exactly where. I first believed that the record had not tried this. That was wrong (3.0).''',
'''supersymmetry. Answer: the whole bootstrap, and it can be driven by the vacuum two-point function alone. What does not survive is the source of
the smallness. There the attack stops; section 3.5 says exactly where. I first believed that the record had not tried this. That was wrong: three runs of December did, and the present plans of the project use criteria of this kind (3.0, 3.7).''')
io.open('work/v9-part1.md','w',encoding='utf-8').write(s)
print(len(s))
