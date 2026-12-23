# the challenger's formula at the same values of u, for comparison with planes.py (his C's are taken relative to the isotropic ones)
import importlib.util,numpy as np
spec=importlib.util.spec_from_file_location("ol","work/agents/challenge-c/oneloop.py"); ol=importlib.util.module_from_spec(spec); spec.loader.exec_module(ol)
c=ol.Cs(1.0); K=3*np.pi**2/11
for u in (0.0,0.25,0.5,0.81,1.0,1.39,1.5,2.0,2.5,3.0,3.5,4.0,4.5,5.0,8.0):
    a,b,m=ol.Cs(np.exp(u/2)); s=(a+b+4*m)/6-c[0]
    print("u %.2f  c01 %.5f c23 %.5f cm %.5f  average %.5f | mixed only +u/4: %.4f   average +u/4: %.4f"%(u,a-c[0],b-c[0],m-c[0],s,K*(m-c[0])+u/4,K*s+u/4))
