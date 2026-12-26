# targeted negative control for Lemma B.1: antiferromagnetic (not psd) weight on the odd ring direction, twist -1 on all edges of direction 1
exec(open('t4_diamag.py').read().split("def rand_u")[0])
for c2 in (.6,-.6,-1.0):
    wt=weight({'1':2.5,'i':0,'j':0,'k':0,'2':c2})
    u0={(i,j):0 for i in range(2) for j in range(3)}; one1=dict(u0); tw={k:1 for k in u0}   # element 1 = -1
    print('chi_2 coefficient %5.2f : Z(twist -1 in direction 1)/Z(1) = %.5f'%(c2,Z(wt,2,3,u0,tw)/Z(wt,2,3,u0,one1)))
