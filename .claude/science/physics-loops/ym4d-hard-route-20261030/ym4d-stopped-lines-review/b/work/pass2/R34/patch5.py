import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''  Reason (ii) is right for this scheme at beta = 1: stage 1 is not uniformly convergent in U above 0.8222. The lesson drawn from it was too
  strong and was corrected in `library/gap-exercise-fable-2128.md:57` (0.8222 is the tree value of one relaxed series).''',
'''  Reason (ii) is right for this scheme at beta = 1, where no rooted bound uniform in U exists (row 2133, below). The lesson as first worded, "can
  pass 0.8222", was too strong and was corrected in `library/gap-exercise-fable-2128.md:57` (0.8222 is the tree value of one relaxed series).''')
io.open(p,'w',encoding='utf-8').write(t)
