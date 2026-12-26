import io,sys
p='work/section3-v7.md'
s=io.open(p,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: sys.exit('expected %d, found %d: %r'%(cnt,n,old[:100]))
    s=s.replace(old,new)

# 3.0 credits
rep('''  a symmetry to its own density, let the energy band shrink to a positive limit, and turn "small" into "zero".
''','''  a symmetry to its own density, let the energy band shrink to a positive limit, and turn "small" into "zero". The last step, from "the density vanishes below e" to "no
  spectrum below e" on the whole Hilbert space, is also in his Section 7.
''')
rep('''  files, lines 3427-4026 (author gpt-6.3-astra). A usage limit stopped that run on 16 December. The result was not refereed, its row in
  FINISH.md does not mention it, and I found no other file that does. **I think it is the best formulation of the crux in the
  record**, so I checked the chain and wrote the proof out again in one piece.
- *Mine:* the check, the shorter proof, a last step that gives the interval (0, 1/(2R)) on the whole Hilbert space where the record has
  (0, 1/(4R)), the form with one distance (Corollary 2, a small sharpening of the record's (AS.3)), the stability statement (Corollary 4), and the
  version of Appendix A, which uses translations only. The hypotheses for Yang-Mills were located by the record's section AR; I checked them again in the
  release (3.5).
''','''  files, lines 3427-4026 (author gpt-6.3-astra). A usage limit stopped that run on 16 December. The result was not refereed, its row in
  FINISH.md does not mention it, and outside that run I found no file that does (its CHECKPOINT.md does). Sections AT and AU of the same file sharpen it: they need only
  the curl of the momentum density, that is only the spin-two part of the stress tensor. **I think this line of results is the best formulation of the crux in the
  record for the continuum theory**, so I checked the chain up to AQ and wrote the proof out again in one piece.
- *Mine:* the check; a shorter proof, which by using Xu's last step gives the interval (0, 1/(2R)) where the record has (0, 1/(4R)), and which does not use boosts except to get
  clustering (the referee's remark); the form with one distance (Corollary 2, a small sharpening of the record's (AS.3)); the stability statement (Corollary 4); and the
  version of Appendix A, which uses translations only. The hypotheses for Yang-Mills were located by the record's section AR; I checked them again in the
  release (3.5).
''')

# 3.1 setting
rep('''H, with the norms ||(1+H)^k psi||. Omega is a unit vector, the only translation-invariant one up to a factor, and
<phi, U(0,rn) psi> -> <phi,Omega><Omega,psi> as r -> infinity, for all phi, psi and every unit vector n in R^3. There is a unitary
representation of the boosts that acts on U(x) in the usual way. (The clustering follows from the boosts and the uniqueness of Omega:
averaging over boosts shows that n.P has absolutely continuous spectrum on the complement of Omega.)
''','''H, with the norms ||(1+H)^k psi||. Omega is a translation-invariant unit vector, and (clustering)
<phi, U(0,rn) psi> -> <phi,Omega><Omega,psi> as r -> infinity, for all phi, psi and every unit vector n in R^3. (In a relativistic theory clustering follows if Omega is
the only translation-invariant vector up to a factor and there is a strongly continuous unitary representation of the Lorentz group that acts on U(x) in the usual way:
averaging over the group shows that n.P has absolutely continuous spectrum on the complement of Omega. Boosts are not used anywhere else.)
''')

# Lemma 6 constants
rep('''a unit vector xi in the range of P'_1 with ||F xi|| >= 1/2. By Lemma 5 with k > L+3, summed over the unit bands of the output energy, ||H' F xi|| <= C_L, and in the same way ||F Omega|| <= C_L WW/NN. Lemma 4 with K = max(1, 2C_L) gives
1/2 <= ||F xi|| <= C'_L ||F* Omega|| = C'_L ||F Omega|| <= C''_L WW/NN. QED
''','''a unit vector xi in the range of P'_1 with ||F xi|| >= 1/2. By Lemma 5 with k > L+3, summed over the unit bands of the output energy, ||H' F xi|| <= B_L, and in the same way ||F Omega|| <= B_L WW/NN. Lemma 4 with K = max(1, 2B_L) gives
1/2 <= ||F xi|| <= B'_L ||F* Omega|| = B'_L ||F Omega|| <= B'_L B_L WW/NN. So C_L = 2 B'_L B_L will do. QED
''')
rep('''K is the constant 2C_L of Lemma 6''','''K is the constant 2B_L of Lemma 6''')

# last step without boosts
rep('''So P_j psi = 0 for j = 1, 2, 3. If H had spectrum in (0,e), there would be 0 < c_1 < c_2 < e and psi != 0 with energies in [c_1,c_2] and momentum 0. A small boost of psi has energies below e and momentum
different from 0, which is impossible. QED
''','''So P_j psi = 0 for j = 1, 2, 3, that is U(0,x) psi = psi for all x. By clustering <phi,psi> = <phi,Omega><Omega,psi> for all phi, so psi is a multiple of Omega. So for every c < e the range of P_c is spanned by Omega, and H has no
spectrum in (0,e). QED
''')
io.open(p,'w',encoding='utf-8').write(s)
print('ok')
