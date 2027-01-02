from ZKRows import *
def term(t):
 if t['ip'][0]:
  _,i,j,k,l=t['ip']
  return f'sourceDiv {i} {j} {pair[k]} {pos(l)}'
 _,i,j,k=t['ip']
 return f'sourceOp {pair[i]} {pair[j]} {pos(k)} a{i}x{j}'
def emitSrc(stem):
 Q,A=common()
 s=defns(stem)+tab({},A)+chunk("Source")
 for i,t in enumerate(data[1]['rows']):
  s+=f'def srow{i} : Int := '+str(t['f']*(1 if t['ip'][0] else 12))+'\n'
  s+=check('rhs'+str(i),term(t)+f' = srow{i}')
 d,u=data[1]['inv'][-2]
 s+=check('pair',lin(u,lambda i:f'srow{i}')+f' * 1 = {d}*8')
 s+=check('proj',f'2*6*({d}*8) = {d}*(96:Int)')
 s+=check('mom', '(30*2*2*8=960 ∧ 30*2*4=240 ∧ 48*20=960 ∧ 8*30=240 ∧ 4*6=24 ∧ 2*12=24 ∧ 4*24=96 ∧ 48*24=96*12 ∧ 36*32=96*12 ∧ 48*2=96)')
 emit(stem,s)
if __name__=='__main__':emitSrc(sys.argv[1])
