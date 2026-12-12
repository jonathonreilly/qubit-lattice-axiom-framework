exec(open('mix2060.py').read().split("for r in (0,1):")[0])
# chart derivative of flat cross term C = -sum <grad z, u(1)-u(0)>
gz=np.zeros((2,N,3))
for x in range(N):
    a0,b0=divmod(x,ny); gz[0,x]=z[idx(a0+1,b0)]-z[x]; gz[1,x]=z[idx(a0,b0+1)]-z[x]
def C(eps):
    u=[iso(eps*bt[t],1)@uf[t] for t in range(2)]
    return -np.sum(gz.reshape(-1)*(u[1]-u[0]))
h=1e-4; num=(C(h)-C(-h))/(2*h)
ana=0
for x in range(N):
    a0,b0=divmod(x,ny); xs=idx(a0+1,b0); zb=(z[x]+z[xs])/2; Jz=Jm@zb
    up=uf[1].reshape(2,N,3)[0,x]; um=uf[0].reshape(2,N,3)[0,x]
    ana+=D*ip(Jz,(up+um)/2)+bbar*ip(Jz,up-um)
print("chart: numeric",num," analytic r(D<Jz,ubar>+bbar<Jz,du>)",ana)
# check orthogonality of moved u to D_b xi
G=grad(0.3,1); W=iso(0.3,1); print("orth check",np.abs(G.T@W@uf[0]).max())
# check transverse at eps=0 vs flat gradient incl k=0? 
G0=grad(0,1); print("flat orth",np.abs(G0.T@uf[0]).max())
