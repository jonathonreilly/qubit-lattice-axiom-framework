# largest slope of p times the distance of the lowest complex zero of the (2r)^4 box; writes the paragraph of 8.5 with "write"
import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'scratch')
import numpy as np
from final83 import boot
eta={(1,2):(.0259,.0001),(1,4):(.00306,.00002),(2,2):(.150,.005),(2,3):(.125,.004)}   # arXiv:1202.2109 Table V; arXiv:1112.2734 Fig. 3
M={}
for G,r,b0,p0,dp0 in ((1,2,None,0,0),(1,4,None,0,0),(2,2,None,0,0),(2,3,None,0,0),(2,4,None,0,0),(2,6,2.30,.1,.1)):
    F=boot(G,r,b0,p0,dp0)[5]; m=F.max(1); M[(G,r)]=(m[0],m[1:].std())
C={k:(M[k][0]*eta[k][0],M[k][0]*eta[k][0]*np.hypot(M[k][1]/M[k][0],eta[k][1]/eta[k][0])) for k in eta}
c=(C[(2,2)][0]+C[(2,3)][0])/2; dc=abs(C[(2,2)][0]-C[(2,3)][0])/2
D={r:(c/M[(2,r)][0],c/M[(2,r)][0]*np.hypot(dc/c,M[(2,r)][1]/M[(2,r)][0])) for r in (4,6)}
pin=c/.092; dpin=dc/.092
txt='''*My own runs on 8^4 and 12^4 (GUIDE, rough; scratch/slope_distance.py).* I could not extract the zeros from them directly: the fit of the density of states does not converge with my errors, and on 6^4 it gives .19(2) instead of .125 (scratch/own_zeros.py, FAILED). But a zero at the distance eta adds terms of order 1/eta to dp/dbeta, so the largest slope times eta should be about constant. In U(1) it is: %.0f x .0259 = %.1f for r = 2 and %.0f(%.0f) x .00306 = %.1f(%.1f) for r = 4, although eta changes by a factor 8.5 (distances from arXiv:1202.2109, Table V). In SU(2) it is %.1f(%.1f) for r = 2 and %.1f(%.1f) for r = 3. With the mean %.1f the slopes %.1f(%.1f) for r = 4 and %.1f(%.1f) for r = 6 give the distances %.3f(%.3f) on 8^4 and %.3f(%.3f) on 12^4. On the way to a transition (.092 on 12^4) the slope for r = 6 would be about %.0f(%.0f). So up to 12^4 the distance has stopped falling, as it must in a world with one scale.
'''%(M[(1,2)][0],C[(1,2)][0],M[(1,4)][0],M[(1,4)][1],C[(1,4)][0],C[(1,4)][1],C[(2,2)][0],C[(2,2)][1],C[(2,3)][0],C[(2,3)][1],c,M[(2,4)][0],M[(2,4)][1],M[(2,6)][0],M[(2,6)][1],D[4][0],D[4][1],D[6][0],D[6][1],pin,dpin)
print(txt)
if 'write' in sys.argv:
    s=open('attack.md').read(); a='<!--SD-->'
    end='The first lattice on which the two answers differ clearly is 12^4.'
    i=s.find('*My own runs on 8^4 and 12^4')
    if i>=0:
        j=s.index('\n',i)+1; s=s[:i]+txt+s[j:]
    else:
        assert s.count(end)==1; i=s.index(end); s=s[:i]+txt+'\n'+s[i:]
    open('attack.md','w').write(s); print('written')
