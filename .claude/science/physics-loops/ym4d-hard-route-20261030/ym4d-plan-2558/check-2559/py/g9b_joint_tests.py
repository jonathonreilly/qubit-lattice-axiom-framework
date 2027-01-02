"""G9b. More digits for the low temperature line of G9. (18) is an UPPER bound int|h|; with a phase label readable by H it is attained,
so the invariant supremum should approach 2 c m / Y (Y the actual two-point reading), not the factorised value printed in G9."""
import numpy as np, importlib.util, sys, io, contextlib
s=importlib.util.spec_from_file_location('g9','./g9_joint_tests.py'); g=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(g)
J=0.65;c=.5;m=(1-np.sinh(2*J)**-4)**0.125
for N in (6,8,10):
    D,_,Y=g.strip(N,J,c); print('N %2d  D %.6f   2cm/Y %.6f'%(N,D,2*c*m/Y))
