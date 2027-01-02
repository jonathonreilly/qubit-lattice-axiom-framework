# The identities tested in exact_identities.py: print the left sides themselves, to be sure that 0 = 0 was not tested.
import re,sys,io,contextlib
src=open('check-2568/own/exact_identities.py').read()
buf=io.StringIO()
with contextlib.redirect_stdout(buf): exec(compile(src,'x','exec'),globals())
nz=lambda v: ['nonzero' if t else 0 for t in v]
print('Bochner form      ',nz(integ(form_beta_Q(w,e))))
print('(3)  <u,F>        ',nz(integ({0:dot(u,F)})))
print('(3)  curl term    ',nz(integ({0:(X(0,1,u[0])-X(1,1,vv[0]))*A[0][0]*q})))
print('(4)  <Au,G>       ',nz(integ({1:dot([dot(Apt[a],ut) for a in range(3)],[G[k] for k in (1,2,3)])})))
print('(4)  <w_s,L_sp G> ',nz(integ(sadd(*[smul(b0[k],w[(0,k)]) for k in (1,2,3)]))))
print('(20) left side    ',nz(integ({0:(const(1)-4*a0*a0)*uu})))
