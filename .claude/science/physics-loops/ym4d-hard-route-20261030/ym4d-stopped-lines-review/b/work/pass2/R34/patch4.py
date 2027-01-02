import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''  Bassalygo-Dobrushin 1986, von Dreifus-Klein-Perez 1995). That correction was used for beta near 1 only (rows 2127 ff).''',
'''  Bassalygo-Dobrushin 1986, von Dreifus-Klein-Perez 1995). Those texts were then read in row 2131 (`library/gap-random-env-lit-luna.md:89`: no
  theorem for disorder that is internal to the same Gibbs measure). All of this was for beta near 1.''')
a=t.index('  * repeated visits: exact node weights 1/(n+1)! are Lemma W'); b=t.index('  * directly between the two volumes: same references as for 2108.')
t=t[:a]+'''  * repeated visits (exact node weights 1/(n+1)!, Lemma W of `library/gap-crux-fable-2127.md:15`): DONE in row 2133 and killed for bounds uniform
    in the other links, from beta = 0.931 on (`library/gap-nodeweights-fable-2133.md:14`, `:146`; holds after correction,
    `library/gap-nodeweights-check-astra62.md:104`). The Haar-averaged form was left undecided there (`:127`). The Gibbs-averaged step is row
    2135 (stops at 9/10, `library/gap-annealed-fable-2135.md:148`), its consumer rows 2137-2139. Fixed coupling throughout.
'''+t[b:]
r('''  Carlo guide for the question behind F2b is in `library/gap-exercise-fable-2128.md:51` (flat exterior looks ordered at 0.9 and 1).''',
'''  Carlo guide for the question behind F2b is in `library/gap-exercise-fable-2128.md:51` (flat exterior looks ordered at 0.9 and 1), and row 2133
  settles it for rooted sums: any bound uniform in U fails from 0.931 on (`library/gap-nodeweights-fable-2133.md:14`).''')
r('''  `ym4d-method-transfer-astra63/transfer.md:24118`. A sum over neighbouring sites jointly, at beta = 1: not found.''',
'''  `ym4d-method-transfer-astra63/transfer.md:24118`. A sum over neighbouring sites jointly, in this site representation, at beta = 1: not found.''')
r('''- 2122: closed on a necessary test missed by 0.4 percent; the repair the log calls eligible was never run as such.''',
'''- 2122: closed on a necessary test missed by 0.4 percent; the repair the log calls eligible was never run in the site representation (rows 2127 and
  2135 to 2139 took other representations).''')
io.open(p,'w',encoding='utf-8').write(t)
