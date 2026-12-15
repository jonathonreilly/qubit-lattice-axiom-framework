import itertools as it,json,sys
from pathlib import Path
D=Path(__file__).parent
data=json.loads((D/'ZRows.json').read_text())
pair=list(it.combinations_with_replacement(range(1,7),2))
zi=[x for x in it.combinations_with_replacement(range(4),3) if x[1]]
def terms(v):
 z=[]
 for idx,w in v:
  if idx<84:q,i,j=(idx//21,)+pair[idx%21]
  else:
   a,i,j=zi[idx-84];q=4+a
  z.append(f'({w},{q},{i},{j})')
 return '['+','.join(z)+']'
def chunk(stem):return (D/('ZK'+stem+'.txt')).read_text()+'\n\n'
def defns(stem):
 res='namespace R2456.'+stem+'\n'+chunk('Common').replace('def next ','def nxt ')
 return res
def check(q,a):return f'theorem {q} : {a} := by decide +kernel\n#print axioms {q}\n'
def emit(stem,s):
 with (D/(stem+'.lean')).open('x') as f:f.write(s+'\nend R2456.'+stem+'\n')
def block(b):return 'm' if b else 'e'
def common():
 Q={}; A={}
 for X in data:
  for t in X['rows']:
   if t['ip'][0]:continue
   _,i,j,k=t['ip']
   for h,z in [(i,'qa'),(j,'qb')]:
    if h in Q:assert Q[h]==t[z]
    Q[h]=t[z]
   if (i,j) in A:assert A[i,j]==t['o']
   A[i,j]=t['o']
 return Q,A
def tab(Q,A):
 s=''
 for i,t in Q.items():s+=f'def q{i} : Terms := {terms(t)}\n'
 for (i,j),t in A.items():s+=f'def a{i}x{j} : Terms := {terms(t)}\n'
 return s
def jets(stem):
 Q,A=common()
 s=defns(stem)+chunk("Jet").replace('next (','nxt (')+tab(Q,A)
 for i in Q:s+=check('qtest'+str(i),f'qok {pair[i]} q{i} = true')
 for i,j in A:s+=check(f'atest{i}x{j}',f'aok {pair[i]} {pair[j]} a{i}x{j} = true')
 emit(stem,s)
if __name__=='__main__' and sys.argv[1]=='jets':jets(sys.argv[2])
