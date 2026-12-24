# round 16, second part: repairs of Appendix B after referee N. Run once.
import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
f=os.path.join(base,'appB.md')
s=open(f).read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
# 1: cells
rep("*Signs.* Here the cells of level zero are z + [-1/2,1/2)^4, z in Z^4, while Section 5 uses z + [0,1)^4. This makes no difference there: the signs in the boundary conditions of a twisted box then sit on the links that cross a hyperplane y_j in l_j Z - 1/2 instead of l_j Z, which is a change by a central gauge transformation, and the flips do the same. A central gauge transformation si",
"*Signs.* Here the cells of level zero are z + [-1/2,1/2)^4, z in Z^4, while Section 5 uses x + [0,1)^4. A translation of the fine lattice turns one convention into the other. Let al = (d - 1)/(2d), d = d_N, and a = (al,al,al,al). As d is odd, a is a vector of the fine lattice, and z + a runs through x + [0,1)^4 when z runs through x + [-1/2,1/2)^4 (fine sites). So the maps u, zeta of Section 5.2 are the ones constructed here, applied to the translated field U(. + a); the radius grows by less than 1. A field with a twist in the convention of Section 5 goes over into one whose signs are constant on the cells used here, and a central gauge transformation that is constant on the cells x + [0,1)^4 goes over into one that is constant on the cells z + [-1/2,1/2)^4, with the same values at the points of Z^4. (Without the translation the clause on signs in (S1) would fail as it stands, because the variables h of rule 4, at the sites of a block that is cut by the boundary of a cell x + [0,1)^4, would change. Found by referee N; an earlier version said that the difference does not matter.)\n A central gauge transformation si")
# 3: e_A
rep("In 2. the conditional probability is prod_{x in A} a(t_x | U~) e_A with a function 0 < e_A < infinity (the rest of the density is an integral of positive functions).",
"In 2. the conditional probability is prod_{x in A} a(t_x | U~) e_A with a function 0 < e_A < infinity (the rest of the density is an integral of positive functions); where one of the a(t_x | U~) vanishes, e_A is not defined and not needed, because such histories have probability 0 under all laws considered here.")
# 4: spanning tree
rep("for instance Re V_e > 0 on the links e of a spanning tree of N(A) (with a rule for Re V_e = 0).",
"for instance Re V_e > 0 on the links e of a spanning tree of the graph that consists of all links belonging to N(A), the end points x + mu outside N(A) included (with a rule for Re V_e = 0).")
# 6: erasing
rep(" Erase all clusters except C. This does not change a_C. In the new field all flags are in C,",
" Erase all clusters except C. This does not change a_C, which depends only on the flags in C and on U at distance <= D/5 from C. (There may be new bad points near the erased clusters, with eta < |1 - U_p| < tau; they are not flags and play no role here.) In the new field all flags are in C,")
# 8: marks
rep(" For x in N(A) at distance >= 1 from its complement let the *mark* of x",
" For x in N(A) at distance >= 2 from its complement (so that the V_e in the plaquettes with lowest corner x belong to N(A)) let the *mark* of x")
# 10: units
rep("The same holds if some of the variables are held fixed at values with |y_e| <= 2 rho.\n",
"The same holds if some of the variables are held fixed at values with |y_e| <= 2 rho. (Here and below distances are in units of T_m. The number r_1 in the definition of F' is in units of T_n, which are smaller, so there is room to spare.)\n")
open(f,'w').write(s)
print('ok',len(s))
