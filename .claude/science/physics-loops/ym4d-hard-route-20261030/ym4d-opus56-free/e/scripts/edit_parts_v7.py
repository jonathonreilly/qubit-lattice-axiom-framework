import io,sys
def edit(p,pairs):
    s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        n=s.count(old)
        if n!=1: sys.exit('%s: found %d times: %r'%(p,n,old[:100]))
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8').write(s)

edit('work/section3-v7.md',[
('''Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. It has two
costs. The threshold is far too small for any numerical check: the proof gives about exp(-C K^3 log K), where K is the constant 2C_L of Lemma 6, which I did not compute. And it needs the continuum theory as input.
''','''Compared with the crux in the brief: it asks nothing about the number of states in a box, it keeps the separation in time, no vacuum sector has to be selected, and it lives in the continuum, so the cutoff is gone. It has three
costs. It needs the two-point function for all large volumes, where Phi needs one box. The threshold is far too small for any numerical check: the proof gives about exp(-C K^3 log K), where K is the constant 2C_L of Lemma 6, which I did
not compute. And it needs the continuum theory as input.
'''),
])

edit('work/v6-part1.md',[
('''| 3 | Theorem VT. In a relativistic theory with a stress tensor and polynomial energy bounds, let S(t) be the vacuum two-point function of the momentum density at distance t. There is a gap if and only if t^8 S(t) -> 0. Smallness in one window of scales is enough | PROVED from the hypotheses in 3.1. **The result is the record's** (Theorem AQ of run 2467, never refereed and not mentioned in FINISH.md); the method is Kai Xu's. Mine: the check, a shorter proof, a factor 2, a stability corollary | It replaces the crux by a power law for one correlation function. That is the weakest input I know of for the continuum theory. The input itself is not proved, and by the theorem it is equivalent to the gap |
''','''| 3 | Theorem VT. In a relativistic theory with a stress tensor and polynomial energy bounds, let S(t) be the vacuum two-point function of the momentum density at distance t. There is a gap if and only if t^8 S(t) -> 0, and smallness at **one** distance is enough. The Yang-Mills theory constructed in November satisfies the hypotheses | PROVED from the hypotheses in 3.1. The hypotheses for Yang-Mills: read in the statements of the Lean release, not compiled (3.5). **The theorem is the record's** (Theorem AQ of run 2467, never refereed and not mentioned in FINISH.md); the method is Kai Xu's. Mine: the check, a shorter proof, a factor 2, the form with one distance, a stability corollary | It replaces the crux by one inequality for one number, a two-point function at one distance. That is the weakest input I know of for the continuum theory. The input itself is not proved, and by the theorem it is equivalent to the gap |
'''),
])

edit('work/v6-part6-9.md',[
('''  simple group, along chosen lattice families, a volume subsequence and a phase. It lists the gap as not claimed. I read the assessment, not the construction.
''','''  simple group, along chosen lattice families, a volume subsequence and a phase. It lists the gap as not claimed. I read the assessment and, in the release of 4 November, the statements listed in 3.5. I did not compile it.
'''),
('''**The big build files:** ym4d-fresh-attack-b-astra63/build.md (15,104 lines), sections A-C, E, I, J, N.1, W, X, AL to AU and the headings of the rest;
''','''**The big build files:** ym4d-fresh-attack-b-astra63/build.md (15,104 lines), sections A-C, E, I, J, N.1, W, X, AL to AU, BC, BD, the end of GC and GD, the headings of the rest, and CHECKPOINT.md of the same run;
'''),
('''Not read: most of these big files, most of _astra-thread and _releases. So more
duplicates are possible, and more unreported results as well.
''','''In _releases/OpenAI-YM-20261104: README, NOTES, the files in lean/YangMills
that state the public theorem, and the internal files named in 3.5. Not read: most of these big files, most of _astra-thread and _releases. So more
duplicates are possible, and more unreported results as well.
'''),
])
print('ok')
