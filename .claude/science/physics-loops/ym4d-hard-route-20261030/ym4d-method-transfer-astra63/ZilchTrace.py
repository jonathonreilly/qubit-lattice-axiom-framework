from ZilchTrial import *
def arrange(pts,cs):
 a,b,c=cs
 sel='K' if a==b else 'free'
 m=evt(pts[0]-pts[1],a,sel)
 n=evt(pts[1]-pts[2],b,'K' if b==c else 'free')
 p=evt(pts[2]-pts[0],c,'K' if c==a else 'free')
 return symmetrize(np.einsum('bc,de,fa->abcdef',m,n,p))
for pts in [np.array([[0,0,0,0],[1,0,0,1],[0,0,0,1]]),np.array([[0,0,0,0],[2,0,0,1],[0,0,0,1]]),np.array([[0,0,0,0],[1,0,0,1],[0,0,0,3]])]:
 GX=0
 for cs in product([1,-1],repeat=3):
  if abs(sum(cs))>2:continue
  G=0
  for l in range(3):
   M=[]
   for j in range(4):
    delta=np.zeros(pts.shape,dtype=complex)
    delta[l,j]=1j*1e-6
    M.append(arrange(pts+delta,cs).imag*1e6)
   a,b=2*l,2*l+1
   B=np.tensordot(build(cs[l]),M,axes=([2,3,4],[0,1+a,1+b]))
   G=G+np.moveaxis(B,(0,1),(a,b))
  GX=GX+G
  print(cs,round(np.einsum("aabbcc",G),9),round(np.einsum("aabbcc",G)*cs[1]*cs[2],9))
 print("PPP",np.einsum("aabbcc",GX), "PPW",np.einsum("aabbcd->cd",GX))
