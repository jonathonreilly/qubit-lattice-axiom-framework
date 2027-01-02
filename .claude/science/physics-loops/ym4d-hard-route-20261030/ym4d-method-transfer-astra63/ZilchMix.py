from ZilchHelicity import *
def Tmix(x,i,U,V,W):
 # U,V are both plus, except at i slot replace one plus leg by minus with indicated coefficients
 if i==1:
  return Tmix(x[[1,0,2]],0,V,U,W)
 m=evt(x[0]-x[1],-1,'free')
 n=evt(x[1]-x[2],1,'free')
 p=evt(x[2]-x[0],-1,'free')
 return np.einsum('ab,cd,ef,bc,de,fa',U,V,W,m,n,p)
if __name__=='__main__':
 for t in [0,.4,2.5]:
  x=np.array([[0,0,0,0],[1,0,0,1],[t,0,0,1]])
  G,Y=differentiate(x)
  n=np.prod([np.linalg.norm(x[i]-x[i-1])**4 for i in range(3)])
  print(t)
  for i,j in [(0,5),(1,4)]:
   for k in [2,3]:
    print(i,j,k,complex(np.round(n*np.einsum('ab,cd,ef,abcdef',h[i],h[j],h[k],G),4)),[complex(np.round(n*Tmix(x,z,h[i],h[j],h[k]),4)) for z in [0,1]])
