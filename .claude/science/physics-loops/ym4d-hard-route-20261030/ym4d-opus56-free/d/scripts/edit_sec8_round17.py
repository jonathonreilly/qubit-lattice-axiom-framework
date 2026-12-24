import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
p=os.path.join(base,'sec8.md'); s=open(p).read().rstrip('\n')
if '(F32)' in s: print('done already'); sys.exit(0)
s+="""
- **(F32)** The thin torus without the twist, as a seed. For small s the holonomies in the thin directions are massless at tree level. Integrating out the other modes leaves a two-dimensional SU(2) theory with two adjoint scalars, whose own mass scale is g(s)/s and which is strongly coupled at that scale (ARGUED). So there is no explicit model to compare with, and the seed itself would be a nonperturbative problem.
- **(F33)** Uniqueness of the continuum limit in Corollary 8.2. What fails: (i) one level at a time: the crude bounds for the density of U_M are exp(C b_M |T_M|), far larger than the inverse of the error exp(-b_M^2) of the reverse rules; so a set of small probability that is invariant under all local moves cannot be excluded in this way.
  (ii) The softness of the kernels alone, for the same reason. (iii) An argument through the transfer operators: the limit laws on the cube X determine them up to a unitary map only if no part of the trace at length s escapes to infinite energy (Remark 5 in B.11).
  (iv) Reading the running coupling off the blocked fields of two periods at the same bare coupling: the noise in the kernels depends on the running coupling itself, so the two sets of blocked fields are defined differently, and the comparison becomes a stability statement for the whole flow. I believe it is true, but did not find a short proof.
- **(F34)** A string tension on the thin twisted torus, uniform in the cutoff (IDEA, not carried out). For a base region B with fixed fields on its boundary let r_B = Z_B(-)/Z_B(+), the second number with a flux -1 through B, and t_B = (1 - r_B)/(1 + r_B). By averaging over signs as in Step 5 of Section 2.2 one gets |E W(C)| <= E prod |t_B| over disjoint boxes B inside C.
  So it is enough that r_B >= c_0 with probability >= 7/8 for boxes of one physical size, uniformly in the cutoff. For this one has to spread a flux over a box at a bounded cost, at all levels down to a block size B^{-1/4}, in a gauge that is constructed level by level. This would be confinement in the two large directions; it says nothing about large s.
"""
open(p,'w').write(s)
print('ok')
