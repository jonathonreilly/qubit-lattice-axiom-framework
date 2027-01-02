from ZKGen import *
from ZKGen import chunk as zkchunk
def chunk(x):return (D/(x+'.txt')).read_text()+'\n\n' if x.startswith('WB') else zkchunk(x)
qdata,warddata=json.loads((D/'WardBlocks.json').read_text())
def modified():
 return chunk('Jet').replace('next (','nxt (').replace('qleg (i j : Nat)','qleg (v i j : Nat)').replace('deriv 0 (mate i','deriv v (mate i').replace('def qok (c','def qok (v : Nat) (c').replace('choices c qleg','choices c (qleg v)')
def vtab(v,j):return f'def q{v}z{j} : Terms := {terms(qdata[str(v)][j])}\n'
def jetfile(stem):
 s=defns(stem)+modified()
 for v in [0,3]:
  for j,x in enumerate(pair):s+=vtab(v,j)+check(f'jet{v}z{j}',f'qok {v} {x} q{v}z{j} = true')
 emit(stem,s)
def item(k,t):
 grp,key,mi=k
 ax=['u.1','u.2','v.1','v.2'] if grp[1]!='V' else ['u.1','u.2.1','u.2.2','v.1','v.2']
 slots=len(ax)
 op=[]
 r=len(mi)-slots
 z=['a','b','c'][:r]
 ax.extend(z)
 raw=[]
 if len(mi)%2:
  raw.append(['eps']+[ax[i] for i in mi[:3]])
  mi=mi[3:]
 for i,j in zip(mi[::2],mi[1::2]):raw.append(['d',ax[i],ax[j]])
 for w in z[:]:
  for ind,(f,*L) in enumerate(raw):
   if f!='d' or w not in L:continue
   raw.pop(ind)
   b=next(q for q in L if q!=w)
   z.remove(w)
   ax=[b if q==w else q for q in ax]
   raw=[[b if q==w else q for q in l] for l in raw]
   break
 raw.append(['h'+key.lower(),'z']+ax[slots:]+['0']*(3-r))
 def form(rows,k):
  ops=[l for l in rows if not any(w in l for w in k)]
  rem=[l for l in rows if l not in ops]
  parts=[' '.join(l) for l in ops]
  if k:parts.append('(s3 fun '+k[0]+' => '+form(rem,k[1:])+')')
  return '*'.join(parts)
 return form(raw,z)
def header(stem,h):
 t=h['t'];s=defns(stem)
 le=chunk('Left')
 s+=le[:le.index('def yp')]+le[le.index('def actS'):le.index('def ed (')]
 s+=f'def targ : Nat := {t}\n'+chunk('WBOut')+'''def yp (p : C → C → Int) (a b : C) : Int :=
  p a b+p a (revC b)+p (revC a) b+p (revC a) (revC b)
def X (i : Nat) : Int := 2^(96*i)
'''
 for g in ['EAA','EAL','EAB','EBB','EBL','ELL','JUA','JVA','JUB','JVB','JUL','JVL']:
  L=[(i,k) for i,k in enumerate(h['sigs']) if k[0]==g]
  if not L:
   s+=f'def f{g} (_ : {"Triple" if g[1]=="V" else "C"}) (_ : C) (_ : Tr) : Int := 0\n'
  else:
   s+=f'def f{g} (u : {"Triple" if g[1]=="V" else "C"}) (v : C) (z : Tr) : Int :=\n   '
   s+=' +\n   '.join(f'X {i}*'+item(k,t) for i,k in L)+'\n'
 return s+chunk('WBLhs')
def testlist(t):
 h2=[i for i in it.combinations_with_replacement(range(1,4),2) if i[0]!=3]
 h3=[i for i in it.combinations_with_replacement(range(1,4),3) if i[1]!=3]
 if t==1:return [(i,0,0) for i in range(1,4)]
 if t==3:return h3
 if t==22:return [(i,j,0) for i in range(1,4) for j in range(1,4)]
 if t==42:return [k+(j,) for k in h2 for j in range(1,4)]
 if t==51:return [i+(0,) for i in h2]+h3
def side(row,t):
 k,*x,a=row
 z=testlist(t)[a]
 if k=='jv':return f'jv {x[0]} {zi[x[1]]} {z}',None
 if k=='zv':return f'zv {x[0]} {x[1]} {pair[x[2]]} {z}',None
 if k=='tv':return f'tv {x[0]} {pair[x[1]]} {z}',None
 i,j=x
 return f'ward {pair[i]} {pair[j]} {z} q{k[1]}z{i} q{k[1]}z{j}',f'clean {pair[i]} {pair[j]} = true'
def lin(L,x):
 return ' + '.join(f'({a})*{x(i)}' for i,a in enumerate(L) if a) or '0'
def make(stem,t,b):
 h=next(x for x in warddata if x['t']==t and x['b']==b)
 s=header(stem,h)
 ks=sorted(set((k[1],i) for k,*x in h['rows'] if k[0]=='q' for i in x[:2]))
 for v,j in ks:s+=vtab(v,j)
 assert len(h['inv'])<=50
 for i,(row,coeff) in enumerate(zip(h['rows'],h['M'])):
  assert max(map(abs,coeff))<=10000
  s+=f'def row{i} : Int := '+lin(coeff,lambda l:f'X {l}')+'\n'
  expr,clean=side(row,t)
  s+=check(f'component{i}',(f'{clean} ∧ ' if clean else '')+expr+f' = row{i}')
 for i,(den,w) in enumerate(h['inv']):
  assert 0<den<10**9 and max(map(abs,w))<10**9
  s+=check(f'inverse{i}',lin(w,lambda l:f'row{l}')+f' = {den}*X {i}')
 emit(stem,s)
if __name__=='__main__':
 if sys.argv[1]=='jets':jetfile(sys.argv[2])
 elif sys.argv[1]=='all':
  for h in warddata:
   t=h['t'];b=h['b']
   make(sys.argv[2]+f'{t}x{b}',t,b)
 else:make(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
