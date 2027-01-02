# Same test as r4_vortex.py, but inside the hypothesis rho^2 * eta <= 1 of Lemma T4/T5 (smaller amplitude), and m = 3 rho.
import r4_vortex as R, sys
print(' n rho   m | rho^2*eta  rho*max|b|  rho^2*maxplaq(F^v)  |V-U| outside')
for n,rhos in ((2,(12,24,48)),(3,(12,24,36))):
    for rho in rhos:
        m,o=R.run(n,rho,3.0,0.16,4,0.2/rho,21)
        print('%2d %3d %4d | %8.3f  %9.3f  %12.2f  %12.1e'%(n,rho,m,rho**2*o['eta'],rho*o['bmax'],rho**2*o['Fv'],o['VeqU'])); sys.stdout.flush()
