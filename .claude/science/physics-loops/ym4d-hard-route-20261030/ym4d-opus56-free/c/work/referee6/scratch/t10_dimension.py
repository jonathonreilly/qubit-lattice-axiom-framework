# "Does the proof prove too much?"  Best ratio |T|^2/lambda^2 for families f_p = |p|^-a phi(x/N) e^{i kappa_p x} in dimension D: N^{D-2}.../sum_{|p|<=N}|p|^-2 (Cauchy-Schwarz)
import math
for D in (2,3):
    for N in (8,16,32,64,128):
        S=0.0
        for r in range(1,N+1): S+=((2*r+1)**D-(2*r-1)**D)*r**-2.0
        # |T|^2/lambda^2 ~ N^(2(D-2)) / S (units: |df_p|^2 ~ |p|^2 N^(D-2) c_p, Q_e = lambda/N with lambda=sum c_p |p|)
        print('D=%d N=%4d  N^(2D-4)/sum|p|^-2 = %8.4f   (trivial bound on R: N^(D-2) = %d)'%(D,N,N**(2*D-4)/S,N**(D-2)))
