# adds to log18.md: lines (h), (i) of the list of dropped lines, and the bullet on referee 9
import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(base, 'log18.md')
s = open(p, encoding='utf-8').read()
marker = "- **Version 5 to version 6: the area law from the box test (Theorem 6, Appendix C).**"
assert s.count(marker) == 1
assert "(h) Uniform constants" not in s
new = """  (h) Uniform constants in Theorem 3 through OpenAI's O(4) paper. Its Section 3 gives a stiffness that drops by (log l)/pi per factor l, but only counted from a length exp(pi beta + C (1+beta)^(1/2) log(2+beta)), which is larger than r(beta) by an unbounded factor. The sharp statement is in its renormalization group part (Sections 5 to 9). To use it here one would have to redo that part with twisted boundary conditions and in a weak random background field. Not attempted.
  (i) Three dimensions, one inequality away from confinement at every coupling (conditional; the inequality is not proved, and I know no proof of its kind for a non-abelian group). Suppose that in d = 3, in finite boxes with free boundary, <(1/2) tr U_C> does not decrease when the single coupling beta_L grows from beta to infinity, C a T x R loop with T in direction 0 and R in direction 2. At beta_L = infinity the layers are flat, the transverse links are independent O(4) models, and by their SU(2) x SU(2) symmetry <(1/2) tr U_C> = G(T)^R, G the O(4) spin two-point function at the coupling beta. By Theorem A (or OpenAI's theorem) G(T) decays exponentially at every beta. So the isotropic three-dimensional SU(2) theory would have an area law at every beta, with a tension at least the mass of the O(4) model.
  There is much room: the expected tension falls like a power of 1/beta, the bound like exp(-pi beta). The inequality for a fixed longitudinal background is false (see (d)); it would have to use the average over the background. In d = 4 this does not work: the transverse plaquettes would have to be raised or kept too, and then no area law is known on the face. The record has the corresponding question for the mass gap in d = 4 ((MON-L), `gap-bridge-exercise-opus.md`), where it finds small boxes with the wrong sign.
"""
s = s.replace(marker, new + marker)
m2 = "  - My own scripts for Appendix B: `check_appB.py`, `check_chess.py`, `check_step5.py`: all pass."
assert s.count(m2) == 1
new2 = """  - Section B.9 (Proposition B.5) and the changed parts of B.8: a further fresh referee (work/referee9). No fatal error, no gap; 10 minor points, all taken in. One of them led to a stronger trace bound (the exponent n_0/s in place of the smaller of the two sides). Its own tests: the combinatorics of winding chains, Z(a) <= Z(1) for all 1393 classes of fields a in a small theory with the group S_3 and for Z_4, the operator T built independently, the expansion against a direct sum (10^(-11)), the third derivatives in the binary icosahedral group.
"""
s = s.replace(m2, new2 + m2)
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.encode('utf-8')))
