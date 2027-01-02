import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
a=t.index('  * 38: the Martinelli-Olivieri finite-box test'); b=t.index("  * 50: Chatterjee's SU(2) Yang-Mills-Higgs scaling limit")
t=t[:a]+'''  * 34-38: the Martinelli-Olivieri finite-box test, exp(4 beta ||H||_l) l phi(l) <= eps_0, phi(l) the largest covariance of single-flip ratios at distance
    l/4 over ALL boundary conditions of a box of side l (stated there for +-1 spins in two dimensions). The form does not need a small beta. But at
    beta_K -> infinity the factor exp(c beta) is a power of the inverse lattice spacing (my estimate; the note does not define ||H||_l), so even with a gap the
    box would need a physical side growing like log(1/a), and the hypothesis is decay itself. On file: mixing uniform over all volumes and
    boundaries is FALSE at every coupling above about 1 (`library/gap-bridge-exercise-opus.md:337`, Proposition CA-FAIL); for fat cubes it is open and "does not give a
    tool" (`library/gap-band-mid-fable.md:64`); on fixed physical boxes the hypothesis is "seed-type" (`library/cmte-posscreen-opus.md:178`).
'''+t[b:]
r('''5. **Finite-box test with a uniform boundary supremum** (2113:36-38, Martinelli-Olivieri). Fails: it needs the decay as input in a box larger
   than beta l^3 allows.''',
'''5. **Finite-box mixing test, uniform in the boundary** (2113:34-38, Martinelli-Olivieri). Fails: "not tried" and "not the seed under another name". With arbitrary
   volumes it is refuted (`library/gap-bridge-exercise-opus.md:337`); on fat cubes at a physical size its hypothesis is at least the seed
   (`library/cmte-posscreen-opus.md:178`, `library/gap-band-mid-fable.md:64`).''')
r('''(c) The author puts the loss in the contact count and gives a recount that passes the same necessary test, 0.2107 < 0.231, left out as "outside the
   briefed repair" (L173-175). So this one variant was stopped by the brief, not by mathematics.''',
'''(c) The author puts the loss in the contact count and gives a recount that passes the same necessary test, 0.2107 < 0.231, left out as "outside the
   briefed repair" (L173-175); another cap would still need a discount (L175-176). So this one variant was stopped by the brief, not by mathematics.''')
r('''"The same day" is loose too: 2111 ended 2 December 20:05Z, 2116 on 3 December 02:26Z (`FINISH.md` L2196, L2201).''',
'''"The same day" is loose too: 2111 ended 2 December 20:05Z, 2116 on 3 December 02:26Z (`FINISH.md` L2196, L2201). The rest of the row is right, and the note had
   already named the repair that worked (`gap-sfsheet2-astra62.md` L366-372).''')
r('"anisotropic path", "row 2080 (9)".','"anisotropic path", "row 2080 (9)", "martinelli".')
io.open(p,'w',encoding='utf-8').write(t)
