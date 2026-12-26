# Replaces the draft entry on static charges in log18.md by a corrected one (credit to Liu). Run once from work/.
import io
p='log18.md'
s=io.open(p,encoding='utf-8').read().rstrip('\n')
k=s.index("- **Draft, NOT YET REFEREED: static charges at every beta_T")
s=s[:k]+"""- **Static charges at every beta_T (work/anchor3/r1.md, Theorems B and 4; being integrated as Appendix B).** On the face beta_L = infinity, all states that are not invariant under the transverse gauge rotations (states with static charges) have energy at least (log 4)/s(beta_M) with log s(beta_M) <= C(1+beta_M)^2, uniformly in the volume, in the transverse torus and in beta_T, including beta_T = infinity.
  It is a case of a general two-dimensional theorem (Theorem B): twist estimate of Appendix A with arbitrary boundary values, chessboard estimate, expansion with positive terms. It says nothing about gauge invariant states. A fourth hostile referee (fresh agent) re-derived every step of an earlier version of it and found no error, nine minor points.
- **PRIORITY: the two-dimensional theorem is not new.** While that referee worked, a literature search turned up D. Z. Liu, "Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry" (Zenodo 23849842, dated 1 October 2026, unrefereed). He proves exponential decay of charged correlations for every compact connected semisimple symmetry group, couplings of either sign, any graph in Z^2 and any boundary values, with correlation length at most exp(4 pi kappa_2 beta/Gamma_K + o(beta)).
  That is more general than Theorem B and has a better rate, and Theorem 4 follows from it. I found my proof without knowing his; it is shorter and different in its second half, but it needs reflection positivity. The credit is his.
"""
io.open(p,'w',encoding='utf-8').write(s)
print(len(s))
