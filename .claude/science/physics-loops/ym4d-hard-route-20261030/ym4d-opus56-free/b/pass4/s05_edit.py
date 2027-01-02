# edits to section 5 (taken from the old file)
t=open('attack_before_pass4.md').read().split('\n')
sec5='\n'.join(t[345:396])
old1='''size bounded uniformly in kappa. (That it fails at every size for one large finite kappa is a belief, not a theorem.)'''
assert old1 in sec5
old2='''vector phi_x, and the mixed plaquettes become the coupling phi_x . Ad(U) phi_{x+mu} above. So "only SU(2) link variables, only
plaquette terms, reflection positivity, centre symmetry" does not exclude a Coulomb phase either. A proof has to use that the links and
plaquettes are exactly those of Z^4 with one coupling, or an equivalent quantitative fact.'''
assert old2 in sec5
new2='''vector phi_x, and the mixed plaquettes become the coupling phi_x . Ad(U) phi_{x+mu} above. So "only SU(2) link variables, only
plaquette terms, reflection positivity, centre symmetry" cannot give the hypothesis at a size bounded uniformly in kappa and kappa' either. (Corrected after referee 2: that the
model has a Coulomb phase at some finite kappa, kappa' is a belief, so I do not say that these facts "allow a Coulomb phase".) A proof has to use that the links and
plaquettes are exactly those of Z^4 with one coupling, or an equivalent quantitative fact.

### 5.5 A test for arguments that start from the thin torus

See 8.9: with the same group, action and twist, the gap of Theorem W is lost when one thin side is much longer than the other. An argument that enlarges the thin torus must fail there, and one
should be able to say at which step.
'''
sec5=sec5.replace(old2,new2)
old3='''- *Against Theorem OF of row 2431: worse in size* (GUIDE). Its one-fold condition 2 log Z(D,2D,2D,2D) - log Z(2D) <= 1/100 is reached at
  D sqrt(sigma) of about 2.25.'''
assert old3 in sec5
new3='''- *Against Theorem OF of row 2431: worse in size* (GUIDE). Its one-fold condition 2 log Z(D,2D,2D,2D) - log Z(2D) <= 1/100 is reached at
  D sqrt(sigma) of about 2.25. The table in section 0 has the smaller boxes known now.'''
sec5=sec5.replace(old3,new3)
open('s05.md','w').write(sec5.rstrip('\n')+'\n\n')
print(sec5[-2600:])
