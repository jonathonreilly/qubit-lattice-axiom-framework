from FlipForce import *
def showCases():
 for h,fi,p,q,z in [(1,1,15,16,2),(2,0,4,5,7)]:
  T=hf(h)[fi]*(1 if h==1 else 1j)
  print('case',h,fi,pair[p],pair[q],divmod(z,3),'nonzero',np.sum(abs(T)>1.e-8))
  for ii,i in enumerate([p,q]):
   j=q if i==p else p
   for a,b in [pair[i],pair[i][::-1]]:
    for c,d in [pair[j],pair[j][::-1]]:
     if a<3:continue
     for k in ([] if False else range(6)):
      t1=out([b,d,k])[z];t2=out([b,k,d])[z]
      if abs(t1)+abs(t2)<1.e-6:continue
      A,B=integral4(h)
      print('term',ii,a,b,c,d,k,t1,t2,A[fi,k,a,c],B[fi,k,a,c])
 print('F powers')
 print({i:np.sum(abs(F[:,:,i])>1.e-7) for i in range(4)})
if __name__=='__main__':showCases()
