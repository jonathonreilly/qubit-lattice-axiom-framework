# refD: size of every error term in Lemmas 4.3, 4.4 and Prop. 4.5 on the base box, as a power of eps (constants C set to 1, r=1,2)
# and the resulting lower bound log(1/(K Phi))/w for the rate in direction 2.
import math
th=0.26
def terms(L10,r,A,a1,a2,aal,delta,opt):   # eps=10^-L10
    le=L10*math.log(10); eps_log=-le
    k=math.ceil(math.log(A*le,2)); tk=2.0**k; w=tk*a2; v=(tk*aal)**r; ell=w*v; t=tk  # smallest t
    ln=math.log(t)-eps_log-math.log(w)          # log n
    lq=tk/2*math.log(th); ld=tk*a1*math.log(1-delta); lvar=2*math.log(tk)+max(lq,ld)
    cross=(eps_log+4*math.log(ell)+ln+eps_log) if opt else (1.5*eps_log+4*math.log(ell)+ln)
    T={'n q_k':ln+lq,'t v varpi_k':math.log(t*v)+lvar,'n eps^2 ell^2':ln+2*eps_log+2*math.log(ell),'cross term':cross,'v e^{-0.42t}':math.log(v)-0.42*t}
    return T,w,le
for opt,name in ((False,'weight eps^(1/2) as in the text'),(True,'weight 1/2 in the same Cauchy-Schwarz step')):
    print('---',name)
    for r in (1,2):
        A=6.0; a1=1; a2=1; aal=2; delta=(1-th**0.5)/2
        A=max(2*2/-math.log(th), 2/(-a1*math.log(1-delta)))*1.01
        print(' r=%d A=%.2f delta=%.3f'%(r,A,delta))
        for L10 in (10,20,40,80,160,320):
            T,w,le=terms(L10,r,A,a1,a2,aal,delta,opt)
            m=max(T.values())
            print('  eps=1e-%d  log_eps(term): '%L10+', '.join('%s %.2f'%(n,-x/le) for n,x in T.items())+'  | (1/w) log(1/sum) = %.4f'%(-m/w))
