# usage (from work/): python3 -I tools/make_referee18.py    : short extract for a reading of (Cg), (Ch), (Ci) and the trivial case
def rd(p): return open(p,encoding='utf-8').read()
s=rd('anchor3/s1.md'); q=rd('anchor3/q1.md'); z=rd('anchor3/q0.md')
def cut(t,a,b):
    i=t.index(a); j=t.index(b,i+1); return t[i:j].rstrip()+"\n\n"
out="""# Text for a short, narrow reading

Setting. d = 3 or 4, group SU(2), lattice gauge theory on a torus with the integer sides n = (n_0,...,n_{d-1}), Haar probability measure on every link, and for every plaquette p in the plane (μ,ν) the weight w_{β_{μν}}(U_p), w_b(U) = exp(-b(1 - ½ tr U)), with arbitrary β_{μν} >= 0. Z(n) is the partition function. In the box test of Theorem 1 below ε(n) := max_i d_i(n_i; 2n_j) (side n_i in direction i, 2n_j in all others).

"""
out+=cut(q,"**1.1 Transfer operators.**","**1.4 Infinite volume.**")
out+="*(Theorem 1: if ε(n) <= 1/100 then 50 ε(2^k n) <= (50 ε(n))^{2^k} for all k >= 0, and there is a volume-uniform gap.)*\n\n"
out+="Notation for the appendix: for a box n with ε(n) <= 1/100 put σ_{μν} := log(1/(50 ε(n)))/(2 n_μ n_ν).\n\n"
out+=cut(s,"**C.1 The twist.**","**C.3 Long boxes.**")
out+=cut(s,"**C.3 Long boxes.**","*Proof.* (a) x_m is the number u of Lemma C.2")
out+="*(The proof of Lemma C.3 is left out here. Take the lemma as given.)*\n\n"
out+=cut(s,"**C.4 Proposition (the odd part).**","*Formal check.*")
a=s.index("If ε(n) > 0 take q = 50 ε(n). If ε(n) = 0"); b=s.index("For T <= N_0/2 the prefactor",a)
out+="**From the proof of Theorem 6 (the trivial case).** (Here q ∈ [50 ε(n),1/2] is the number of C.3.)\n"+s[a:b].rstrip()+"\n\n"
c=s.index("*Remark (long transverse sides;")
out+="**The remark to be checked.**\n"+s[c:].rstrip()+"\n"
import os
os.makedirs('referee18/scratch',exist_ok=True)
open('referee18/text.md','w',encoding='utf-8').write(out); print(len(out.encode()))
