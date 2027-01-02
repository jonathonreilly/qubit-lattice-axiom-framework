# Limit test on a genuine nonabelian Wilson law with a physical scale: SU(2) on a two-dimensional torus (outside the claimed
# class: no spatial plaquettes). All n_s links of a row share one holonomy, so different-link forces are fully coherent.
# Row law from characters: Phi_M = sum_j a_j^M chi_j chi_j. Matched trajectory beta = 1/(e^2 a^2), e^2 = 1.
# D_radial = 1+2 beta+(log p)''   (P's (2) with two incident plaquettes instead of six);
# M_il (i != l) = (log p)''  in the common radial direction, so k_j = n_s(n_s-1) E[(u'/D)^2 (log p)''].
import numpy as np
from scipy.special import ive
from scipy.linalg import solveh_banded
ell,P,t,T,rho=1.0,6.0,0.5,1.0,1.0
G,NR=500,40
ph=(np.arange(G)+0.5)*np.pi/G; hR=(np.arange(NR)+0.5)*np.pi/NR; h=np.pi/G; face=np.arange(1,G)*h
def run(inv):
    a=1.0/inv; ns=int(round(ell/a)); beta=1/a**2; L=int(round(P/a/2)); n=int(T/a+1e-9); h0=max(1,int(round(t/2/a)))
    j=np.arange(60); lj=np.log(ive(j+1,beta)/ive(1,beta)); d=j+1
    X=np.sin(np.outer(ph,d))/np.sin(ph)[:,None]; XR=np.sin(np.outer(hR,d))/np.sin(hR)[:,None]
    def chiF(x,k):
        s=np.sin(x)[:,None]; c=np.cos(x)[:,None]; S=np.sin(np.outer(x,d)); C=np.cos(np.outer(x,d))
        return (d*C*s-S*c)/s**2 if k==1 else -(d**2)*S/s-2*d*C*c/s**2+S*(1+c**2)/s**3
    X0f=np.sin(np.outer(face,d))/np.sin(face)[:,None]; X1f,X2f=chiF(face,1),chiF(face,2)
    X2c=chiF(ph,2); X1c=chiF(ph,1)
    hw=np.sin(ph)**2*2/np.pi*h; hwR=np.sin(hR)**2*2/np.pi*(np.pi/NR)
    pR=(XR**2)@np.exp(2*L*ns*lj); pR=pR*hwR; pR/=pR.sum()
    # mark: adjoint character of the row at height h0, matrix elements in characters
    chi=np.sin(3*ph)/np.sin(ph); Qm=(X*(hw*chi)[:,None]).T@X
    c=rho*a; Sum=dict(S=[],r=[],k=[],diag=[],resv=[],W=[])
    for jr in range(n+1):
        Ma,Mb,Mc=(jr+h0)*ns,(L-h0)*ns,(L-jr)*ns
        num=(X*np.exp(Ma*lj))@Qm@(XR*np.exp(Mb*lj)).T; A1=(X*np.exp((Ma+Mb)*lj))@XR.T; A2=(X*np.exp(Mc*lj))@XR.T
        f=num/A1; w=A1*A2*hw[:,None]; w/=w.sum(0); S=((f**2*w).sum(0)*pR).sum(); r=k=dg=0; res=1e9
        if jr<n:
          def lg(M):
            e=np.exp(M*lj); g0=(X0f*e)@XR.T; g1=(X1f*e)@XR.T; g2=(X2f*e)@XR.T; return g0,g2/g0-(g1/g0)**2
          b1,H1=lg((L+jr)*ns); b2,H2=lg(Mc); H=H1+H2; D=1+2*beta+H; wf=b1*b2*(np.sin(face)**2*2/np.pi*h)[:,None]
          wf=wf/((A1*A2*hw[:,None]).sum(0))
          res=min((H1.min()+beta/2),(H2.min()+beta/2))/beta
          for i in range(NR):
            kf=ns*wf[:,i]/D[:,i]/h**2; dia=c*w[:,i].copy(); dia[:-1]+=kf; dia[1:]+=kf
            ab=np.zeros((2,G)); ab[1]=dia; ab[0,1:]=-kf
            u=solveh_banded(ab,w[:,i]*f[:,i]); v=np.diff(u)/h/D[:,i]
            r+=pR[i]*(w[:,i]*f[:,i]*(f[:,i]-c*u)).sum(); k+=pR[i]*ns*(ns-1)*(wf[:,i]*v**2*H[:,i]).sum(); dg+=pR[i]*ns*(wf[:,i]*v**2*D[:,i]).sum()
        for key,val in zip(("S","r","k","diag","resv"),(S,r,k,dg,res)): Sum[key].append(val)
    S=np.array(Sum["S"]); r=np.array(Sum["r"][:n]); k=np.array(Sum["k"][:n]); dg=np.array(Sum["diag"][:n])
    B=r.sum()/(n*S[0]); K=a*max(k.sum(),0)/(n*S[0]); Ks=a*k.sum()/(n*S[0]); lhs=n*a*B*B; rhs=(1-S[n]/S[0])*((a+1/rho)*B+K)
    return "  a=1/%-3d n_s=%-3d beta=%-6.0f V ratio=%.4f  S_n/S_0=%.4f  B=%.4f  signed price a*sum k/(n S_0)=%+.3e  (times 1/a: %+.4f)  degree bound (n_s-1)B/rho=%.1f | c*diag<=r: %s | (5): %.4f<=%.4f %s | reserve margin/beta=%.3f"%(inv,ns,beta,r.sum()/S[:n].sum(),S[n]/S[0],B,Ks,Ks/a,(ns-1)*B/rho,bool((c*dg<=r*(1+1e-6)).all()),lhs,rhs,lhs<=rhs,min(Sum["resv"][:n]))
for inv in (4,8,16,32): print(run(inv),flush=True)
