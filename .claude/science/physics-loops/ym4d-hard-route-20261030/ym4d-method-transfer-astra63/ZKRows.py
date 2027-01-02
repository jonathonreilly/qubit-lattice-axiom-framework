from ZKGen import *
def pat():
 s='def X (i : Nat) : Int := 2^(64*i)\n'
 for j,k in enumerate(data):
  i=0
  for key,pp in k['basis'].items():
   big=key[0]=='K'
   labels=['u.1','u.2.1','u.2.2'] if big else ['u.1','u.2']
   labels+=['v.1','v.2','w.1','w.2']
   s+=f"def f{key} (u : {'Triple' if big else 'C'}) (v w : C) : Int :=\n   "
   parts=[]
   for p in pp:
    assert sorted(int(x) for x in p)==list(range(len(labels)))
    ts=[labels[int(x)] for x in p];f=[f'X {i}']
    if big:f+=['eps '+' '.join(ts[:3])];ts=ts[3:]
    f+=[f'd {a} {b}' for a,b in zip(ts[::2],ts[1::2])]
    parts.append('*'.join(f));i+=1
   s+=' +\n   '.join(parts)+'\n'
  assert i==len(k['rows'])-2
 return s
def pos(k):return (k//3+1,k%3+1)
def lin(L,x):
 return ' + '.join(f'({a})*{x(i)}' for i,a in enumerate(L) if a) or '0'
def left(t):
 if t['ip'][0]:
  _,i,j,k,l=t['ip'];return f'divOp {i} {j} {pair[k]} {pos(l)}'
 _,i,j,k=t['ip']
 return f'wardOp {pair[i]} {pair[j]} {pos(k)} q{i} q{j} a{i}x{j}'
def blue(stem,sample=False):
 for t in data[0]['rows']:t['coef'][-1]*=3
 data[0]['inv'][-1][0]*=3
 Q,A=common()
 s=defns(stem)+tab(Q,A)+pat()+chunk('Left')
 for j,k in enumerate(data):
  b=block(j)
  for i,t in enumerate(k['rows']):
   assert max(abs(x) for x in t['coef'])<1000
   s+=f'def {b}row{i} : Int := '+lin(t['coef'],lambda l:f'X {l}')+'\n'
   if not sample or i in [0,3,5,10,12,20,21]:s+=check(f'{b}check{i}',left(t)+f' = {b}row{i}')
  for i,(d,weights) in enumerate(k['inv']):
   assert 0<d<=1000000 and max(abs(x) for x in weights)<1000000
   s+=check(f'{b}inv{i}',lin(weights,lambda l:f'{b}row{l}')+f' = {d}*X {i}')
 emit(stem,s)
if __name__=='__main__':blue(sys.argv[1],len(sys.argv)>2)
