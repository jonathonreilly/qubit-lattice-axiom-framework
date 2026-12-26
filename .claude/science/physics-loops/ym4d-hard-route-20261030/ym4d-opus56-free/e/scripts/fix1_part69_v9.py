import io
p='work/v9-part6-9.md'
s=io.open(p,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90])
    s=s.replace(o,n)
rep('''so t^3 f(t) is the integral over M of the change of the gluino condensate with the length t of the periodic direction. A bound on this integral at one t would be the missing input.''',
'''so the f(t) of 3.6 is t times the integral over M of the change of the gluino condensate that is caused by the finite length t of the periodic direction. A bound on this integral at one t would be the missing input.''')
io.open(p,'w',encoding='utf-8').write(s)
a=io.open('work/v6-appA.md',encoding='utf-8').read()
o='''This was my first theorem. A referee found the proof correct. It avoids rotations and boosts, and pays with the energy bound (EB) below, which is a second unproved
input for interacting theories (it is not known in general: even one-sided quantum energy inequalities are not).'''
assert a.count(o)==1
a=a.replace(o,'''This was my first theorem. A referee found the proof correct. The iteration with the translation charge alone is Xu's; mine is only the energy bound (EB) below in the place of his supersymmetric input. The version avoids rotations and boosts, and pays with (EB), which is a second unproved
input for interacting theories (it is not known in general: even one-sided quantum energy inequalities are not).''')
io.open('work/v9-appA.md','w',encoding='utf-8').write(a)
print('ok')
