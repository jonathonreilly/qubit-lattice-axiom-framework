/* Box bounds for the high-alias moments b,e on a single complex contour.
   Build with -ffp-model=strict -ffp-contract=off. This file reuses the
   directed scalar endpoints of the fine-vertex calculation. */
#include "row1920_fine.c"
typedef struct { Box re,im; } Cbox;
static Cbox cmul(Cbox a,Cbox b) {
    return (Cbox){sub(times(a.re,b.re),times(a.im,b.im)),
                  plus(times(a.re,b.im),times(a.im,b.re))};
}
static Cbox cadd(Cbox a,Cbox b) {
    return (Cbox){plus(a.re,b.re),plus(a.im,b.im)};
}
static Cbox cinv(Cbox a) {
    Box z=reciprocal(plus(square(a.re),square(a.im)));
    return (Cbox){times(a.re,z),neg(times(a.im,z))};
}
static Cbox csq(Cbox a) {
    return (Cbox){sub(square(a.re),square(a.im)),times_int(times(a.re,a.im),2)};
}
typedef struct { Cbox x,ratio; } Axis;

/* table format: 2 kinds (real and contour), integer interval slot, alias,
   field (x real/imag, squared ratio real/imag, v real/imag), endpoint.
   The exported function instead receives only the relevant four rows. */
int contour_moments(int n,const double *input,double *output) {
    if (n!=3 && n!=9) return 1;
    int old=fegetround(), err=0;
    if (old<0 || fesetround(FE_UPWARD)!=0) return 2;
    Axis a[4][9];
    for (int i=0;i<4;i++) for (int h=0;h<n;h++) {
        const double *p=input+(i*n+h)*12;
        a[i][h]=(Axis){{{p[0],p[1]},{p[2],p[3]}},{{p[4],p[5]},{p[6],p[7]}}};
    }
    Cbox total[5]={0};
    for (int b=0;b<n;b++) for (int c=0;c<n;c++) for (int d=0;d<n;d++) {
        Box x=plus(a[1][b].x.re,plus(a[2][c].x.re,a[3][d].x.re));
        Box fac=times(a[1][b].ratio.re,times(a[2][c].ratio.re,a[3][d].ratio.re));
        Cbox inner={0},corr={0};
        for (int j=0;j<n;j++) {
            if (!(b||c||d||j)) continue;
            Cbox z=a[0][j].x;
            z.re=plus(z.re,x);
            if (z.re.lo<7.0) z.re.lo=7.0; /* proved high-alias lower bound */
            Cbox term=cmul(a[0][j].ratio,cinv(z));
            inner=cadd(inner,term);
            corr=cadd(corr,cmul(term,a[0][j].ratio));
        }
        Cbox p={times(inner.re,fac),times(inner.im,fac)};
        total[0]=cadd(total[0],p);
        total[1]=cadd(total[1],(Cbox){times(corr.re,fac),times(corr.im,fac)});
        int off[4]={0,b,c,d};
        for (int a1=1;a1<4;a1++) {
            Box f=a[a1][off[a1]].ratio.re;
            total[1+a1]=cadd(total[1+a1],(Cbox){times(p.re,f),times(p.im,f)});
        }
    }
    for (int j=0;j<5;j++) {
        const Cbox p=total[j];
        output[4*j]=p.re.lo; output[4*j+1]=p.re.hi;
        output[4*j+2]=p.im.lo; output[4*j+3]=p.im.hi;
        for (int h=0;h<4;h++) if (!isfinite(output[4*j+h])) err=3;
    }
    if (fesetround(old)!=0) return 2;
    return err;
}

/* Transform one real sin/cos enclosure of q/2 to v'=2N sin(q/2).
   Hyperbolic cos/sin of Im(q)/2 arrive as independently proved intervals. */
int contour_axis(int n,int high,const double *sc,const double *hyp,double *out) {
    if (n!=3 && n!=9) return 1;
    int old=fegetround();
    if (old<0 || fesetround(FE_UPWARD)!=0) return 2;
    Cbox v[9];
    Box ch={hyp[0],hyp[1]},sh={hyp[2],hyp[3]};
    for (int j=0;j<n;j++) {
        Box s={sc[4*j],sc[4*j+1]},c={sc[4*j+2],sc[4*j+3]};
        v[j]=(Cbox){times_int(times(s,ch),2*n),times_int(times(c,sh),2*n)};
    }
    for (int j=0;j<n;j++) {
        Cbox x=csq(v[j]), r={point(1),point(0)};
        if (j) {
            if (high) r=csq(cmul(v[0],cinv(v[j])));
            else r.re=square(divide(v[0].re,v[j].re));
            /* The central sine has smallest modulus on Re k in [0,pi]. */
            r.re.lo=fmax(-1,r.re.lo); r.re.hi=fmin(1,r.re.hi);
            r.im.lo=fmax(-1,r.im.lo); r.im.hi=fmin(1,r.im.hi);
        }
        double t[12]={x.re.lo,x.re.hi,x.im.lo,x.im.hi,r.re.lo,r.re.hi,
            r.im.lo,r.im.hi,v[j].re.lo,v[j].re.hi,v[j].im.lo,v[j].im.hi};
        for (int h=0;h<12;h++) out[j*12+h]=t[h];
    }
    return fesetround(old)!=0?2:0;
}

static Cbox csub(Cbox a,Cbox b) {
    return (Cbox){sub(a.re,b.re),sub(a.im,b.im)};
}
static double modulus_up(Cbox z) {
    return sqrt(plus(square(z.re),square(z.im)).hi);
}
static double modulus_low(Cbox z) {
    double a=plus(square(z.re),square(z.im)).lo;
    if (a<=0) return 0;
    /* sqrt rounds upward under the caller's rounding mode. */
    return nextafter(sqrt(a),0.0);
}
static Cbox readbox(const double *p) {
    return (Cbox){{p[0],p[1]},{p[2],p[3]}};
}
static int populated(Cbox z) {
    return isfinite(z.re.lo)&&isfinite(z.re.hi)&&isfinite(z.im.lo)&&isfinite(z.im.hi);
}
static Cbox tighten(Cbox a,Cbox b) {
    return (Cbox){{fmax(a.re.lo,b.re.lo),fmin(a.re.hi,b.re.hi)},
                  {fmax(a.im.lo,b.im.lo),fmin(a.im.hi,b.im.hi)}};
}

/* Analytic 2x2 block pivots and one scalar Schur complement. Near a
   vanishing intermediate pivot the caller uses the full saddle instead. */
int contour_schur(int n,const double *axis,const double *mom,double *price) {
    if (n!=3 && n!=9) return 1;
    int old=fegetround(),err=0;
    if (old<0 || fesetround(FE_UPWARD)!=0) return 2;
    Cbox one={point(1),point(0)},A={0},v[4],x[4],b=readbox(mom),e[4],q[4];
    for (int i=0;i<4;i++) {
        const double *z=axis+12*n*i;
        x[i]=readbox(z);v[i]=readbox(z+8);
        A=cadd(A,x[i]);e[i]=readbox(mom+4*(i+1));
    }
    Cbox w=cadd(one,cmul(A,b));
    double lw=modulus_low(w);
    if (!(lw>0)) {err=3;goto done;}
    double f=n, eweight=n==9?15:11, rweight=n==9?37:14;
    double rg=n==9?12:5;
    double abA=modulus_up(A), X=0, rank;
    /* Round the lower denominator down before the quotient. */
    double iw=1/lw;
    rank=(rweight*iw)*(rweight*iw);
    double gh=fmax(f*f*modulus_up(b)+f*rg,f*rg+rg*rg*abA)*iw;
    price[1]=((double)(n*n))/7+2*gh;
    Cbox D=one,num={0};
    for (int i=0;i<4;i++) {
        Cbox pivot=cadd(one,cmul(A,e[i]));
        double lp=modulus_low(pivot);
        if (!(lp>0)) {err=3;goto done;}
        q[i]=cinv(pivot);
        if (!populated(q[i])) {err=3;goto done;}
        Cbox rem=cmul(x[i],q[i]);
        D=csub(D,cmul(e[i],rem));
        num=cadd(num,rem);
        double inv=1/lp;
        double direct=fmax(f*f*modulus_up(e[i])+f*eweight,
                           f*eweight+eweight*eweight*abA)*inv;
        X=fmax(X,direct);
        double vr=modulus_up(v[i])*inv;
        double r=f*modulus_up(csub(e[i],b))*vr*iw, s=eweight*vr;
        rank+=r*r+s*s;
    }
    double ld=modulus_low(D);
    if (modulus_low(A)>0) {
        Cbox via=cmul(num,cinv(A));
        if (populated(via)) D=tighten(D,via);
        if (D.re.lo>D.re.hi || D.im.lo>D.im.hi) {err=5;goto done;}
        /* |num| / |A| is another lower bound. */
        double tighter=-((-modulus_low(num))/abA);
        ld=fmax(tighter,modulus_low(D));
    }
    if (!(ld>0)) {err=3;goto done;}
    price[0]=((double)(n*n))/7+2*(X+rank/ld);
done:
    if (fesetround(old)!=0) return 2;
    return err;
}

/* Independently bound a whole box using the three transverse axial rows.
   win[axis] encloses the real central Dirichlet window, extra[0] bounds
   its complex squared modulus on the shifted axis, extra[1] bounds
   |Re(g-2)| there. All constants used below are justified in the note. */
int contour_axial(int n,const double *axis,const double *mom,const double *win,
                  const double *extra,double *price) {
    if (n!=3 && n!=9) return 1;
    int old=fegetround(),err=0;
    if (old<0 || fesetround(FE_UPWARD)!=0) return 2;
    Cbox one={point(1),point(0)},A={0},v[4],b=readbox(mom),e=readbox(mom+4);
    double tr=0,allv=0,vt=0,pmin=1,zperp=1,maxw=0;
    double amin[4],hi[4];
    for (int i=0;i<4;i++) {
        const double *z=axis+12*n*i;
        A=cadd(A,readbox(z));v[i]=readbox(z+8);
        double vv=modulus_up(v[i]);
        allv+=vv*vv;
        if (i) {tr+=z[1];vt+=vv*vv; zperp*=win[2*i+1];maxw=fmax(maxw,win[2*i+1]);}
        pmin=-((-pmin)*win[2*i]);
        amin[i]=INFINITY;hi[i]=INFINITY;
        for (int h=0;h<n;h++) {
            amin[i]=fmin(amin[i],z[12*h]);
            if (h) hi[i]=fmin(hi[i],z[12*h]);
        }
    }
    double high=INFINITY;
    for (int i=0;i<4;i++) {
        double s=hi[i];
        for (int j=0;j<4;j++) if (j!=i) s=-((-s)-amin[j]);
        high=fmin(high,s);
    }
    high=fmax(7,high);
    double Ia=modulus_low(A),Iw=modulus_low(cadd(one,cmul(A,b))),Iv=modulus_low(v[0]);
    if (!(Ia>0 && Iw>0 && Iv>0 && pmin>0)) {err=3;goto done;}
    double ia=1/Ia,iw=1/Iw,iv=1/Iv,ip=1/pmin,ha=fmin(75,2*ip*ip)-1;
    double f=n,nn=f*f,d=nn/high,ih=1/high,topc=0,first=0;
    for (int i=0;i<4;i++) {
        double iw0=ip/win[2*i];
        double z=sqrt(iw0*iw0+nn*ha*ih*ih)+0.0;
        double lift=sqrt(nn*ia*ia+z*z);
        topc=fmax(topc,lift);
        if (!i) first=lift;
    }
    double root=sqrt(ip*ip+nn*ha*(1+3.5/high)/high+nn*allv*ia*ia);
    double proj=sqrt(vt)*iv, pj=sqrt(1+proj*proj);
    double c=modulus_up(A)*iv*iw, cD=modulus_up(cadd(one,cmul(A,e)))*iv*iw;
    double exterior,dist;
    /* Use the exact, slightly smaller rational 4.07 for a lower bound
       and 4.08 above; these decimal literals are separated by .005. */
    dist=-((-4.07)+extra[1]);
    if (!(dist>0)) {err=3;goto done;}
    exterior=4.08/dist;
    double samp=1+(53.0/28)*fmax(2.0,exterior);
    double jensen=n==9?351.0:113.0;
    double cw=zperp*maxw;
    double mb=samp*extra[0]*fmin(jensen*cw*cw,1.5*(tr+4.5));
    mb=fmin(mb,extra[0]*(extra[2]+(samp-1)*extra[3]));
    double lift=topc*pj+root*cD*proj;
    price[0]=d+2*(nn*ia+mb*lift*lift+2*c*first*root+c*cD*root*root);
    double wg=sqrt((ip/f)*(ip/f)+nn*ha*ih*ih);
    price[1]=d+2*iw*fmax(nn*modulus_up(b)+f*wg, f*wg+wg*wg*modulus_up(A));
done:
    if (fesetround(old)!=0) return 2;
    return err;
}

/* Lower price for the three real transverse covariances at g=2 or 3.
   The terms retained are the central and nearest negative copies in each
   direction. All discarded terms are nonnegative at these real samples. */
int contour_sample(int n,const double *axis,double wlow,double *bound) {
    if ((n!=3&&n!=9)||!(wlow>0)) return 1;
    int old=fegetround();
    if (old<0 || fesetround(FE_UPWARD)!=0) return 2;
    double sums[3]={0};
    for (int bits=0;bits<16;bits++) {
        double a=0,r=1,rr[4];
        for (int i=0;i<4;i++) {
            int h=(bits&(1<<i))?n-1:0;
            const double *v=axis+(i*n+h)*12;
            a+=v[1];
            rr[i]=fmax(0,v[4]);
            r=-((-r)*rr[i]);
        }
        if (!(a>0)) {fesetround(old);return 3;}
        for (int i=1;i<4;i++) {
            double t=-((-r)*rr[i]);
            t=-((-t)/a);
            sums[i-1]=-((-sums[i-1])-t);
        }
    }
    double low=fmin(sums[0],fmin(sums[1],sums[2]));
    if (!(low>0)) {fesetround(old);return 3;}
    double iw=1/wlow;
    *bound=iw*iw/low;
    return fesetround(old)!=0?2:0;
}
