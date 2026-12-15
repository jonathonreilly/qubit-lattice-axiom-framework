from ZilchTrial import *
for a in (0,1,2):
 for t in [.7,.2,.1,.01,.001]:
  x=np.roll(np.array([[0,0,0,0],[1,0,0,1],[t,0,0,t*.3]]),a,axis=0)
  G,Y=differentiate(x)
  n=np.prod([np.linalg.norm(x[i]-x[i-1])**4 for i in range(3)])
  print(a,t,np.max(abs(G))*n, G[0,0,0,0,0,0]*n)
