from ZilchTrial import *
P=np.diag([1.,-1.,0])
Q=np.diag([1.,1.,-2.])
for u,t,w in [(1,0,2),(0,1,0),(1,1,2),(1,-1,2),(1,0,-1),(1,2,2)]:
 x=np.array([[0,0,0,0],[t,0,0,u],[2*t,0,0,w]])
 G,Y=differentiate(x)
 n=np.prod([np.linalg.norm(x[i]-x[i-1])**4 for i in range(3)])
 print(u,t,w,np.einsum('ab,cd,ef,abcdef',P,P,Q,G)*n)
