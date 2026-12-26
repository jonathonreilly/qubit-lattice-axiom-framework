# builds sweepH.md from data1.py, data2.py and rest.md ; checks quotations
import sys,os,re
os.chdir("(SSD)/Mac Storage/Work/Codex/ym4d/review-a/work/sweepH"); sys.path.insert(0,'.')
import lib, data1, data2, data3, verd
E=data1.E+data2.E+data3.E
num={x['key']:i for i,x in enumerate(E,1)}
def res(s): return re.sub('«([a-z0-9]+)»',lambda m:str(num[m.group(1)]),s)
out=[]
head=open('head.md').read()
out.append(head)
out.append("## 1. and 2. The sub-lines (%d of them)\n"%len(E))
out.append(res(open('sum12.md').read()))
out.append(verd.table(E))
for i,x in enumerate(E,1):
    out.append("### %d. %s\n"%(i,x['title']))
    out.append("- **Aim.** %s\n- **Where.** %s\n- **Left.** %s\n- **Next step named.** %s\n- **Done later?** %s\n- **Photons?** %s\n- **Reason for leaving.** %s\n"%tuple(res(x[k]) for k in('aim','where','left','nxt','done','photon','reason')))
rest=open('rest.md').read()
def rq(m):
    k,l,t=m.group(1),m.group(2),m.group(3)
    lib.q(k,l,t); return '"%s" (%s:%s)'%(t,k,l)
# quotations in rest.md are written as {{KEY|LINE|text}}
rest=re.sub(r'\{\{([^|{}]+)\|([^|{}]+)\|(.*?)\}\}',rq,rest,flags=re.S)
out.append(res(rest))
open('sweepH.md','w').write('\n'.join(out))
print(lib.count[0],'quotations checked;',len(lib.bad),'not found')
for b in lib.bad: print('BAD',b)
print(len(E),'entries;',sum(len(l) for l in out),'chars')
