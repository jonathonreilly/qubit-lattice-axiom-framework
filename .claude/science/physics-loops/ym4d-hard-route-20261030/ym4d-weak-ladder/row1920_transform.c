/* Six midpoint symbols of the two normalized Wilson block rows.
   All nonelementary input consists of rounded dyadic roots of unity;
   the Python caller bounds their error by one dyadic unit. */
#include <limits.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

typedef __int128 Wide;
typedef struct { int64_t r, i; } Pair;
enum { BITS = 50 };
#define UNIT (INT64_C(1)<<BITS)

static int wrapped(int j,int n) {
    int x=j%n;
    return x<0?x+n:x;
}

static int narrow(Wide x,int64_t *result) {
    if (x<INT64_MIN || x>INT64_MAX) return 1;
    *result=(int64_t)x;
    return 0;
}

/* bases contain doubled input-minus-output positions and a folded site
   index. Coefficients are true integers in units of 1/den. rot=1 for a
   first Fourier derivative, whose real part is minus the imaginary part. */
int row_symbol(int n,int period,const int32_t *k,const int64_t *phase,
               int count,const int32_t *bases,const int64_t *coeff,
               int64_t den,int input_axis,int rot,int64_t *out,
               int64_t *imag_bound) {
    if ((n!=3 && n!=9) || period<4*n || period%(4*n) || den<=0 ||
        count<0 || input_axis< -1 || input_axis>=4 || rot< -1 || rot>1) return 1;
    int vol=n*n*n*n,err=0;
    Wide *sum=calloc((size_t)(2*vol),sizeof(Wide));
    Pair *src=calloc((size_t)vol,sizeof(Pair)), *dest=calloc((size_t)vol,sizeof(Pair));
    if (!sum || !src || !dest) {err=2; goto done;}
    for (int t=0;t<count;t++) {
        const int32_t *pos=bases+5*t;
        int h=0;
        for (int j=0;j<4;j++) h+=k[j]*pos[j];
        h=wrapped(h,period);
        int z=pos[4];
        if (z<0 || z>=vol) {err=1;goto done;}
        sum[2*z]+=(Wide)coeff[t]*phase[2*h];
        sum[2*z+1]+=(Wide)coeff[t]*phase[2*h+1];
    }
    for (int j=0;j<vol;j++)
        if (narrow(sum[2*j]/den,&src[j].r) ||
            narrow(sum[2*j+1]/den,&src[j].i)) {err=3;goto done;}
    Pair dft[9][9];
    for (int h=0;h<n;h++) for (int z=0;z<n;z++) {
        int p=(h*z%n)*(period/n);
        dft[h][z]=(Pair){phase[2*p],phase[2*p+1]};
    }
    int stride=1;
    for (int ax=3;ax>=0;ax--) {
        for (int start=0;start<vol;start+=stride*n) for (int t=0;t<stride;t++) {
            for (int h=0;h<n;h++) {
                Wide re=0,im=0;
                for (int z=0;z<n;z++) {
                    Pair u=src[start+t+stride*z], w=dft[h][z];
                    re+=(Wide)u.r*w.r-(Wide)u.i*w.i;
                    im+=(Wide)u.r*w.i+(Wide)u.i*w.r;
                }
                Pair *v=dest+start+t+stride*h;
                if (narrow(re/UNIT,&v->r) || narrow(im/UNIT,&v->i)) {
                    err=3;goto done;
                }
            }
        }
        Pair *swap=src;src=dest;dest=swap;
        stride*=n;
    }
    int step=1;
    for (int j=3;j>input_axis;j--) step*=n;
    *imag_bound=0;
    for (int j=0;j<vol;j++) {
        int a=input_axis<0?0:j/step%n, p=a*(period/(2*n));
        Wide re=((Wide)src[j].r*phase[2*p]-(Wide)src[j].i*phase[2*p+1])/UNIT;
        Wide im=((Wide)src[j].r*phase[2*p+1]+(Wide)src[j].i*phase[2*p])/UNIT;
        if (rot) {Wide tmp=re;re=-rot*im;im=rot*tmp;}
        if (im<0) im=-im;
        if (narrow(re,out+j) || im>INT64_MAX) {err=3;goto done;}
        if (im>*imag_bound) *imag_bound=(int64_t)im;
    }
done:
    free(sum);free(src);free(dest);
    return err;
}
