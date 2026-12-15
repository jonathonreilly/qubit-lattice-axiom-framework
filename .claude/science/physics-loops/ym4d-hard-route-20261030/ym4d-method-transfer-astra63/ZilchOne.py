from ZilchTrial import *
pts=np.array([[0,0,0,0],[1,0,0,1],[0,0,0,1]])
G,Y=differentiate(pts)
print(G[0,0,0,0,0,0])
for l in range(3):
 T=Y[l]
 T=np.moveaxis(T,(2*l+1,2*l+2),(1,2))[:,:,:,0,0,0,0]
 print(np.rint(64*T).astype(int))
 print([round(x*64) for x in (T[1,2,0],T[2,2,1],T[0,0,1],T[3,2,2],T[3,0,0],T[3,1,1])])
print(build()[0,0])
