import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new):
    p=os.path.join(base,f); s=open(p).read()
    assert s.count(old)==1,(f,s.count(old),old[:80])
    open(p,'w').write(s.replace(old,new))

rep('sec5.md',"""1. *Status of the hypotheses (CITED, not checked by me).* The draft claims all of them for the public construction (OpenAI's November release), for every compact simple group: Lemma 1094 (section 631) gives (S2) and (C), with exp(-L^H) for any H and the radius L^K, K independent of P_1; Lemma 1126 gives the invariance under central gauge transformations; sections 611 and 635 give (G); section 624 gives the same bare coupling for the two cube sizes. Behind them stand sections 62 to 67, 77, 129, 611 and 621, and theorems of the release. I read these parts only once.
   So the honest status of Corollary 7.1 is: PROVED given cube data; that cube data exist along the release's trajectories is a claim of an unchecked draft.""",
"""1. *Status of the hypotheses (CITED; audited once, no failing step found).* The draft claims all of them for the public construction (OpenAI's November release), for every compact simple group: Lemma 1094 (section 631) gives (S2) and (C), with exp(-L^H) for any H and the radius L^K, K independent of P_1; Lemma 1126 gives the invariance under central gauge transformations; sections 611 and 635 give (G1), (G2); section 624 gives the same bare coupling for the two cube sizes. Behind them stand sections 62 to 67, 73 to 77, 129, 611 and 621, and theorems of the release.
   In round 8 a fresh subagent went through Lemma 1094 and what stands behind it, line by line and against the release, looking for a step that fails; I read the same parts. No step fails. What a reader has to know:
   - The release proves (in Lean, which neither of us ran) for every number N of refinements and every period of its calendar an exact representation of the density on each level, with bounds that do not depend on N, for one choice of its parameters. That the coupling at level zero, B, can be taken arbitrarily large while the period stays below a power of log B is NOT a theorem of the release. The draft gets it by running the release's proof again with other choices (Lemma 1072, (2280), (2302)). The order of the choices in the Lean files allows this: B is chosen after all delays, every larger value is allowed, and the least period only has to exceed bills that are powers of log B.
   - The same holds for the second cube size at the same bare coupling (Lemma 1086): it is a re-run. The comparison (2309) behind it uses (524), (525) and (528) of the draft, which the auditor took on trust.
   - One estimate is used at l. 36215 of the draft and stated nowhere: the locality of one step backwards for the early levels, for large cells, with the error exp(-L^{H+3}). The auditor closed this gap by a few lines from the lemmas that are there; I checked them.
   So the honest status of Corollary 7.1 is: PROVED given cube data; that cube data exist along the release's trajectories (with the parameters chosen as above) is a claim of the draft that has survived one audit, by language models only.""")

rep('sec0.md',"""That the public construction delivers the cube data is claimed in that draft and is CITED here; see Section 5.4 |""",
"""That the public construction delivers the cube data is claimed in that draft and is CITED here; an audit of that part found no failing step, but the draft has to run the release's proof again with other parameters. See Section 5.4 |""")

rep('sec9.md',"""are claimed for the public construction by a draft of more than 50 000 lines in your record that nobody has checked; Section 5.4 says how far I looked.""",
"""are claimed for the public construction by a draft of more than 50 000 lines in your record. The part that matters was audited in round 8 (no failing step, one small gap, closed), but only by language models, and it is not a formal consequence of the release's theorems: the proof has to be run again with other parameters. Section 5.4 says what was looked at.""")
rep('sec9.md',"""- The cube data of Section 5.2 for the public construction: check Lemma 1094 and Lemma 1126 of the draft, and what stands behind them, against the release. With them""",
"""- The cube data of Section 5.2 for the public construction. The audit of round 8 found no failing step in the draft's proof. What is missing is a complete written proof from the release's statements, and the re-run of the release with long first plateau and periods polylogarithmic in B, best done in Lean, because everything there is a choice of parameters in existing theorems. With them""")

p=os.path.join(base,'sec7.md'); s=open(p).read().rstrip('\n')
s+="""

**Round 8, on Section 5.**

*Auditor K* (notes in `work/auditK/`), a fresh subagent that did not see my reasoning, was asked to find the first step that fails in Lemma 1094 of the draft (`record/ym4d-fresh-attack-astra63/build.md`, l. 36185 to 36232), on which the hypotheses of Theorem 7 rest, and to check it against the release. Verdict: no step fails; one gap, closed.
1. The gap: the bound for one step backwards that is needed at l. 36215 (cells up to 60 w, common pins, tags among them, error exp(-L^{H_0+3})) is stated nowhere; section 625 has the pins, but only the error exp(-c L^3). His lines: take two copies of the step, independent given the outputs near the cell and the pins. Except with probability 2 exp(-L^{H_0+5}) neither copy has large plaquettes near the cell, and there the free variables fill a product of balls.
   Pins only delete coordinates, tags are uniform and independent. The interpolated cost is uniformly convex with range at most L^{2H_0+21}, so the covariance bound (243) of the draft across the distance w/3 bounds the difference by B^C exp(-c L^{2H_0+19}).
2. The case "B -> infinity with a period that is a power of log B" is not a theorem of the release (see Section 5.4, item 1). He read the order of the choices in the Lean files and found that it allows the re-run. I checked two points of this again myself: the function that fixes the least period (`Wait.engine`) and all places where a least length is assigned.
3. Wording: l. 36191 "any shift there" is too strong for the theorem quoted; the statement of the lemma does not say "for B >= B_0, uniformly in N"; "(2276) before gauge fixing" has to be read literally, because (2276) itself has the error B^{-1/4+o(1)}, which would not be enough.
On trust remained: the interiors of the release's proofs, Lemma 202 and Theorem 203 in part, (524), (525), (528) behind (2309), Lemma 174, and the outer files of Lemma 410. His numerical test of the flat coercivity gave the lowest eigenvalues 0.024, 0.021, 0.022 for 1, 2, 3 blocks per axis. Among 37 657 Lean files `sorry` occurs only in the two stubs that state the challenge; no axiom and no native_decide.
"""
open(p,'w').write(s)
