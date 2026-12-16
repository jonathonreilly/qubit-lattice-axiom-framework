"""MX38. Smallest eigenvalue of a killed birth-death path by Sturm pivots."""
from decimal import Decimal as D, getcontext
getcontext().prec=118


def root(m,n,a,b):
    # The symmetric tridiagonal has squared off-diagonal entries 2.
    diag=[D(2+a)]+[D(3)]*(m-1)+[D(2)]+[D(3)]*(n-1)+[D(2+b)]
    lo,hi=D(0),D(1)
    for _ in range(340):
        v=(lo+hi)/2
        pivot=diag[0]-v
        for d in diag[1:]:
            if pivot<=0:
                break
            pivot=d-v-2/pivot
        if pivot>0:
            lo=v
        else:
            hi=v
    return (lo+hi)/2


def main():
    for m,n in [(8,8),(8,16),(8,64),(8,160),(5,160),(5,240)]:
        x=root(m,n,1,0)
        y=root(m,n,0,1)
        z=root(m,n,1,1)
        ratio=(z-x)/y
        assert x>=y and ratio>1
        scale=ratio.ln()/(x*n)
        assert D('.1')<scale<10
        print('M=%2d N=%3d (E-x)/y=%.7f log ratio/(xN)=%.7f'%(m,n,ratio,scale))


if __name__=='__main__':
    main()
