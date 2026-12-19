from ZilchTrial import *
b=[np.array([1,1j,0])/np.sqrt(2),np.array([1,-1j,0])/np.sqrt(2),np.array([0,0,1])]
sym=lambda i,j:(np.outer(b[i],b[j])+np.outer(b[j],b[i]))/2
h=[sym(0,0),sym(0,2),sym(0,1),sym(2,2),sym(1,2),sym(1,1)]
if __name__=='__main__':
 for t in [0,.4,2.5]:
  x=np.array([[0,0,0,0],[1,0,0,1],[t,0,0,1]])
  G,Y=differentiate(x)
  n=np.prod([np.linalg.norm(x[i]-x[i-1])**4 for i in range(3)])
  print(t)
  for i,j in [(0,5),(1,4),(2,2),(2,3),(3,3)]:
   print(i,j,[np.round(n*np.einsum('ab,cd,ef,abcdef',h[i],h[j],h[k],G),4) for k in [2,3]])
