from WHForce import *
def trial():
 V=forces();a=next(x for x in json.loads((FROOT/'WardBlocks.json').read_text())[1] if x['t']==51 and x['b']==1)
 sigs,U,X,J=equations(51,1)
 T=np.rint(np.einsum('ij,j->i',X[:,ci(0,3),:,0],P[0])).astype(int)
 vec=sp.Matrix(a['M']).inv().T@sp.Matrix(T)
 print('target',T,'lin',list(vec))
 for k in ['q0','q3']:
  print(k,'shift',np.linalg.norm(V[k][1]),'outer',np.linalg.norm(V[k][0]))
 for i,(k,*z) in enumerate(a['rows']):
  if not vec[i]:continue
  if k[0]=='q':
   print(i,k,z,vec[i],'outer',list(map(rat,V[k][(0,slice(None))+tuple(z)]*108)),'vol',list(map(rat,V[k][(2,slice(None))+tuple(z)]*108)))
  else:print(i,k,z,vec[i])
if __name__=='__main__':trial()
