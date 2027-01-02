# plaquette weight w = g*g (convolution on SU(2)), g = exp(-beta[(1-c)+(4r/3)(1-c^2)]), c = cos(phi). Characters of w: g_j^2/d_j >= 0. w > 0 because g > 0 (a sum of characters cannot show this where w is below the rounding level, about e^{-2 beta s(phi/2)}). Check: quartic coefficient zeta_w = zeta_g/4.
import mpmath as mp, sys
mp.mp.dps=80
def chars(beta,r,nmax,M):
    ph=[mp.pi*k/M for k in range(M+1)]
    w=[mp.e**(-beta*((1-mp.cos(p))+mp.mpf(4)*r/3*(1-mp.cos(p)**2))) for p in ph]; sn=[mp.sin(p) for p in ph]
    return [sum(w[k]*sn[k]*mp.sin(n*ph[k]) for k in range(1,M))*2/M for n in range(1,nmax+1)]     # g_j = int g chi_j dU, n = 2j+1
def table(beta,r,nmax=None,M=600):
    nmax=nmax or int(6*mp.sqrt(beta)+150); g=chars(mp.mpf(beta),mp.mpf(r),nmax,M)
    return [x*x/n for n,x in enumerate(g,1)]
def logw(a,phi):
    s=mp.sin(phi); return mp.log(sum(x*(mp.sin(n*phi)/s) for n,x in enumerate(a,1))) if s!=0 else mp.log(sum(x*n*(1 if phi==0 else (-1)**(n-1)) for n,x in enumerate(a,1)))
if __name__=='__main__':
    r=mp.mpf(sys.argv[1]); zg=(3+32*r)/(3+8*r); print('r',r,' zeta_g',mp.nstr(zg,8),' predicted zeta_w',mp.nstr(zg/4,8))
    for beta in (200,800,3200):
        b=beta*(1+8*r/3)/2; a=table(beta,r,M=900 if beta<3000 else 1400)
        # fit -log w(phi)+log w(0) = A phi^2/2 - B phi^4/24 at phi = h, 2h, 3h ; A = b + O(1), B/A -> zeta_w
        h=mp.mpf('0.02'); L0=logw(a,mp.mpf(0)); y=[L0-logw(a,k*h) for k in (1,2,3)]
        M=mp.matrix(3,3); 
        for i,k in enumerate((1,2,3)):
            x=k*h; M[i,0]=x**2/2; M[i,1]=-x**4/24; M[i,2]=x**6
        sol=mp.lu_solve(M,mp.matrix([mp.re(z) for z in y]))
        print('beta',beta,' b',mp.nstr(b,7),' A/b',mp.nstr(sol[0]/b,8),' B/b',mp.nstr(sol[1]/b,8),' all characters >= 0:',all(x>=0 for x in a))
