import io
p='work/section3-v9.md'
s=io.open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:80])
    s=s.replace(o,n)
rep('''the known values for a free vector, a Dirac fermion and a scalar, that is, the limits of the collider bounds.''',
'''the known values for a free vector, a Dirac fermion and a scalar (the first and the last are the limits of the collider bounds).''')
io.open(p,'w',encoding='utf-8').write(s)
