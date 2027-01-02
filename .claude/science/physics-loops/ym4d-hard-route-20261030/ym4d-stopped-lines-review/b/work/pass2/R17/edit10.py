import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a))
    s = s.replace(a, b)
rep('"Nothing yet identifies a value of $\\Psi$ below the small entrance threshold."',
    '"Nothing yet identifies a value of \\(\\Psi\\) below the small entrance threshold."')
rep('build.md:23165, (2970) at line 45514; second search)', 'build.md:23164, (2970) at line 45517; second search)')
rep('So Φ₂ drops by about 22.5·log(u/u′) between two weak boxes with u > u′ at every late cutoff.',
    'So between two small enough boxes, the smaller one with u and the larger one with u′ < u, Φ₂ drops by about 22.5·log(u/u′) at every late cutoff (my reading of (66)).')
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
