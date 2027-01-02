# Independent check of the per-step drop of the SU(2) Migdal-Kadanoff map in d = 4, on the asymptotic flow.
# f -> R_b f: weight w = exp(f); characters of w^(b^2), then normalized coefficients to the power b^2.
import numpy as np
def run(b,beta,steps,M=4000,J=400):
    th=(np.arange(M)+0.5)*np.pi/M            # class angle, U = exp(i th sigma)
    meas=(2/np.pi)*np.sin(th)**2*(np.pi/M)
    n=np.arange(1,J+1)                       # dimension
    chi=np.sin(np.outer(n,th))/np.sin(th)    # chi_n(th)
    logw=beta*(np.cos(th)-1)
    B=[]; 
    for k in range(steps+1):
        w=np.exp(b*b*(logw-logw.max()))
        c=(chi*meas*w).sum(1)/n              # coefficient / dimension
        c=c/c[0]
        up=np.where(c>1e-16,c,0.0)**(b*b)
        # intrinsic coupling from the fundamental coefficient of the image
        B.append(1.5/(-np.log(up[1])))
        neww=((n*n*up/n)[:,None]*chi).sum(0) # sum d * u * chi
        neww=np.maximum(neww,1e-300)
        logw=np.log(neww); logw-=logw.max()
    return np.array(B)
for b in (2,3,4):
    for beta in (40.,20.):
        B=run(b,beta,8)
        print("b",b,"start",beta,"B:",np.round(B,4),"drops:",np.round(-np.diff(B),4),"claim",round((b*b-1)/(3*b*b),4))
