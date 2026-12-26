t=open('attack_before_pass4.md').read().split('\n')
def old(a,b): return '\n'.join(t[a:b]).rstrip('\n')+'\n\n'
s2=old(35,179); s3=old(179,223); s4=old(223,345)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
s2=rep(s2,"exactly on random data in work/algebra.py). Referee history in section 11.","exactly on random data in work/algebra.py). Referee history in section 13. A better trace is in 2.9.")
s2=s2.rstrip('\n')+'\n\n'+open('s02_9.md').read()
out=open('s00.md').read()+s2+'\n'+s3+'\n'+s4+'\n'+open('s05.md').read()+'\n'+open('s06.md').read()+'\n'+open('s07.md').read()+open('s07c.md').read()+'\n'+open('s08.md').read()+'\n'+open('s09.md').read()+'\n'+open('s10.md').read()+'\n'+open('s11.md').read()+'\n'+''.join(open('../pass5/secS_%d.md'%i).read() for i in (1,2,3))+'\n\n'+open('s12.md').read()+'\n'+open('s14.md').read()
import re
out=re.sub(r'\n{4,}','\n\n\n',out)
open('attack_new.md','w').write(out)
print(len(out.split('\n')),'lines',len(out),'chars')
for l in out.split('\n'):
    if l.startswith('## ') or l.startswith('### '): print(l[:110])
