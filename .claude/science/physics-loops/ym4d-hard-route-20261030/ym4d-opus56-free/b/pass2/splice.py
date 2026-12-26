p='../../attack.md'
t=open(p).read()
def rep(old,new,n=1):
    global t
    assert t.count(old)==n,(t.count(old),old[:80]); t=t.replace(old,new)
# ---- section 0
i=t.index('## 0. Bottom line (kept current)'); j=t.index('## 1. What I read first')
sec0='''## 0. Bottom line (kept current)

**The mass gap on R^4 is NOT proved here, and the crux is not moved.** Nothing below shows that any defect is small at
order-one coupling at a fixed physical size.

What is proved, in order of interest:

1. **Theorem W (section 8): an infinite-volume mass gap at weak coupling in a thinner geometry.** SU(2) Wilson theory on
   (Z/n)^2 x Z^2 with a 't Hooft twist in the thin plane has, for beta >= beta_0(n), a gap that is uniform in the size of the two
   long directions and close to the tree-level gluon mass (about pi/n), with a positive string tension and exponential clustering.
   Row 862 had this only up to a finite base size, and listed the rest as open. The proof is short: double only the two long directions,
   using a trace that is symmetric in them, and compute one finite box by the Laplace method. It fails for U(1) at a named step.
   *Limits:* the thin side is n lattice spacings with n fixed, so it shrinks to zero in physical units as the cutoff is removed. It
   does not count at a fixed physical size (test 2), and it is not R^4. For a thin torus of fixed small physical size, Corollary W4 reduces
   the continuum gap to a statement about one small box without zero modes, which I have not derived.
2. **Theorems N and D (sections 2-4), Proposition 10:** the doubling step holds for the electrically neutral trace alone, with constant
   1/300 where 1e-7 was on file, and one number decides whether all fluxes are light or all are heavy. Up to constants and a change of
   box this is row 737's criterion, so it is a sharpening, not a new kind of input.
3. **Theorem E (section 9):** the original criterion can be started from a box of time 2u and space 3u with loss at most 1/120. The largest
   box needed shrinks by a factor of about 1.3 against row 2431 and 1.9 against Phi <= 1/100 (GUIDE). A gain in constants only.

Sections 7, 7a, 7b list the approaches to the crux that failed, with reasons. Section 11 is the referee history; the first version of
this file overstated the novelty of item 2.

'''
t=t[:i]+sec0+t[j:]
# ---- headings / references
rep('## 8. Referee log','## 11. Referee log')
rep('exactly on random data in work/algebra.py). Referee history in section 8.','exactly on random data in work/algebra.py). Referee history in section 11.')
# ---- 5.4 hidden field
rep('''A proof of the hypothesis must use, quantitatively, that no other field is present. I looked for a way to do that and
found none.
''','''A proof of the hypothesis must use, quantitatively, that no other field is present. I looked for a way to do that and
found none.

*The extra field can be hidden in link variables* (elementary; no hit for it in a text search of the record). Give every site of Z^4 one
extra loop link W_x, coupled by the plaquettes tr(W_x U_mu(x) W_{x+mu}^{-1} U_mu(x)^{-1}), and one extra face attached along the loop
twice, with the central sign -1, that is an on-site weight exp(-kappa' tr W_x^2). For kappa' -> infinity W_x^2 = -1, so W_x = i phi_x . sigma with a unit
vector phi_x, and the mixed plaquettes become the coupling phi_x . Ad(U) phi_{x+mu} above. So "only SU(2) link variables, only
plaquette terms, reflection positivity, centre symmetry" does not exclude a Coulomb phase either. A proof has to use that the links and
plaquettes are exactly those of Z^4 with one coupling, or an equivalent quantitative fact.
''')
# ---- section 6 additions
rep('''*New here, as far as a text search of library/ shows* (the referee's search agrees):''','''- *For section 8:* row 669 (gap-skeleton-max.md, the plan with the twisted thin torus, after Tanizaki and Unsal, arXiv:2201.06166; its Facts 1-3 are
  Steps 1 and 2 of Lemma W3), row 678 (gap-ac-lat.md; Lemma G shows why no soft argument can let the thin side grow), rows 679/695 (gauge chart),
  row 842/856 (Theorem BAD, the U(1) check), row 862/880 (Theorem A: gap at least 1/(12.4 n) for even base sides up to M_1(n, beta), with explicit
  beta_0(n); its section 7.3 states the open items closed in section 8). Lemmas W1 and W2 are the two-axis form of rows 697, 699, 1592, 2431.
- *For section 9:* rows 705/707 and 2431, and Grover's identity.

*New here, as far as a text search of library/ shows* (the referee's search agrees for the first three):''')
rep('''max_j log N_j; the constants 1/300 and 270 where 1e-7 stood; the O(Phi_ev) bounds on all 63 twist ratios.''','''max_j log N_j; the constants 1/300 and 270 where 1e-7 stood; the O(Phi_ev) bounds on all 63 twist ratios. From the second pass:
the symmetric centre-projected trace G(x,y) on the twisted thin torus and Theorem W; the threshold 1/180 at shape 3/2.''')
# ---- section 7b
k=t.index('## 11. Referee log')
sec7b='''### 7b. From the second pass

- *Growing the thin side in Theorem W.* The doubling cannot be used in a twisted direction (signed traces, 7a). Lemma G of row 678 is the general reason: free
  fields with the twisted periodicities satisfy everything used in 8.2, 8.3 at every thin size n, with s(3n;6n) about constant, and their gap pi/n goes to zero. So a
  step from n to 2n or 3n must use the interaction, with the right sign of the beta function. I found no inequality that does.
- *Porting the 2D stiffness flow, or the loop-soup form of it, to gauge fields* (second attempt). The expansion of (1/2) tr U_p in the phases of the two complex
  entries of each link has two negative terms out of eight, and no change of signs removes them, so the ferromagnetic inequalities used in 2D are missing. A covariant
  twist direction (any adjoint field built from the links) has covariant gradient of order g in lattice units, so its direct cost is again of order one per
  plaquette, as in section 7.
- *Flux-resolved entrance for the full trace.* Averaging over all 64 twists is symmetric in all axes, but it mixes eight nearly degenerate magnetic sectors, and the
  factor this costs in the contraction cancels the gain. One clean fact came out (PROVED): let Z^(S) = (1/64) sum_e (-1)^{S.e} Z^e for a set S of coordinate planes.
  Then |Z^(S)| <= Z^({P}) for every plane P in S. Proof: in frame a, Z^(S) is (1/8) sum_B +- Tr(P_chi T_B^t) with chi given by the planes of S that contain a, so it is at
  most the same sum without signs, which is Z^ of those planes. Do this for the two axes of P. QED So the six single-plane classes dominate all 63.
- *Pressure at one temperature.* Smallness of the infinite-volume pressure at one temperature does not exclude light states that occur only in larger boxes.
- *Variational form.* log Z(D) - f D^4 = sum_k 16^{-k-1} Phi(2^k D), f the free energy per site, so it would be enough to have log Z(D) - f D^4 <= 1/1500 at one D. Since f is a
  supremum over trial states, this asks only for one good trial state in infinite volume. But the state must be accurate to 1/1500 per physical box, with all short-distance
  structure right, and I have no candidate. It is a restatement.
- *Finite-size criteria for the heat-bath dynamics* need all boundary values, where rough pins fail (row 1139). *Tomboulis-type interpolation* carries no information on
  finite-size terms. *Loop-equation bounds* have errors of order 1e-3 where at least 1e-6 per site is needed.

'''
W=open('sec_W.md').read(); E=open('sec_E.md').read()
# 7b goes before section 8 (end of 7a), then W, E, then referee log
t=t[:k].rstrip('\n')+'\n\n'+sec7b+'\n'+W.rstrip('\n')+'\n\n\n'+E.rstrip('\n')+'\n\n\n'+t[k:]
# ---- referee log
t=t.rstrip('\n')+'''
- **Second pass.** Sections 5.4 (last paragraph), 7b, 8, 9, 10 are new since referee 1 and are being refereed separately; see below.
'''
open(p,'w').write(t)
