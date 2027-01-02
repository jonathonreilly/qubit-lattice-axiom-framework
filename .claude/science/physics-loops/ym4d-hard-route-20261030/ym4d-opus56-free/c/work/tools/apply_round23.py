# usage: python3 -I tools/apply_round23.py   (run from work/, once)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90])
    return s.replace(a,b)
l=rd('log18.md'); b=rd('brief_section.md'); q=rd('anchor3/q7.md'); r=rd('anchor3/r1.md'); t=rd('../attack.md'); f=rd('build/fill.txt')
o=rd('tools/round23_o.txt').rstrip("\n")+"\n"
o=rep(o,"10.9 in the ordered state and about 4.6 in the other one","10.9 in the ordered state and 4.5 to 5.3 in the other one")
# entry (o): numerical part
i=l.index("  *It seems to be false at some couplings (NUMERICAL).*"); j=l.index("  *The longer argument of the O(4) paper for neutral observables")
assert i<j and l[i:j].count("*Report of the referee on this entry")==1
l=l[:i]+o+l[j:]
l=rep(l,"The face has such transitions too (NUMERICAL, entry (o) below).","The face may have such a transition at beta_T = infinity (NUMERICAL, entry (o) below).")
l=rep(l,"(For SU(2) itself there is now numerical evidence for such a line on the face, entry (o).)","(For SU(2) itself there is numerical evidence for a transition on the face at beta_T = infinity, entry (o).)")
l=rep(l,"at beta_M close to 1.05 simulations show a transition, entry (o) below","near beta_M = 1.05 simulations indicate a transition, entry (o) below")
# entry (p)
l=rep(l,"The bound beta <= 0.816 of the record comes from a count of closed surfaces with five choices per plaquette, that is u < 1/5 with u = I_2(beta)/I_1(beta) (rows 2169 and 2176 have better counts for special classes). The number of closed surfaces can be bounded through the Z_2 gauge theory instead.",
 "The bound beta <= 0.816 of the record (rows 2186, 2187) comes from a Kotecky-Preiss sum over closed non-backtracking walks on the plaquettes. They have five continuations at each link, and this stops the method near u = 1/5 (beta = 0.822), with u = I_2(beta)/I_1(beta). For closed surfaces that contain no smaller closed surface the record has better counts (rows 2169 and 2178, rates 25/6 and 100/23 per plaquette). The number of all closed surfaces can be bounded through the Z_2 gauge theory.")
l=rep(l,"M = 0.0112 at u = 0.30. If this value is right, G(0.291) <= 0.0034 (the cubes alone give 4 v^6 = 0.0024). As u(beta) = 0.291 at beta = 1.2, the count itself would allow a convergent expansion well beyond 0.816. For a theorem on SU(2) three things are missing: a proved bound on M(u) near u = 0.3, the surfaces with branch lines and plaquettes of spin 1 and higher, and the factor up to 4 for each closed surface.",
 "M = 0.0112 at u = 0.30. (By Griffiths' second inequality M(u) is the value on the infinite lattice; a torus of side 10 differs from it only through surfaces that wind around it.) The second referee of entry (o) confirmed the lemma by exact enumeration on small sets of plaquettes, and the value of M with a program of its own and with the series from all closed connected sets of at most 18 plaquettes. With this value G(0.291) <= 0.0034 (the cubes alone give 4 v^6 = 0.0024). Since u(beta) = 0.291 at beta = 1.24, the count itself would allow a convergent expansion well beyond 0.816. For a theorem on SU(2) three things are missing: a proved bound on M(u) near u = 0.3; the surfaces with branch lines and plaquettes of spin 1 and higher, which are what limits the method of the record; and the factor up to 4 for each closed surface.")
# summary
b=rep(b,"For them the statement seems to be false at some couplings: two independent simulations show two coexisting states at beta_M close to 1 and large beta_T (numerical, section 18, entry (o)).",
 "For them the statement is doubtful where beta_T is very large: at beta_T = infinity (plane (2,3) frozen too) two independent simulations show two coexisting states near beta_M = 1.05, on tori with sides up to 48 (numerical, section 18, entry (o)).")
b=rep(b,"At beta_T = infinity a one-loop calculation and simulations suggest a gap beyond the line of transitions just mentioned, with a correlation length of about 25 at the line that grows like e^(11 beta_M) (section 18).",
 "At beta_T = infinity and large beta_M a one-loop calculation suggests a gap of order e^(-11 beta_M). The simulations say little on this: beyond beta_M = 1.05 they measured only the correlation length of the transverse links, that is of charged states (about 23 at 1.06, section 18).")
b=rep(b,"at beta_M close to 1 and large beta_T it seems to fail (numerical).","at beta_T = infinity it seems to fail near beta_M = 1.05 (numerical).")
b=rep(b,"- *Theorem 3.* The same for finite beta_L >= K (1+beta_M+log r(beta_M))^10 r(beta_M)^2, K absolute, and the same interval of beta_T.",
 "- *Theorem 3.* A volume-uniform gap also for finite beta_L >= K (1+beta_M+log r(beta_M))^10 r(beta_M)^2, K absolute, and the same interval of beta_T. The box is another one, and the rate in the directions 0 and 1 is only 0.01 beta_L^(-1/2).")
b=rep(b,"The infinite volume limit is then also uniform in the cutoff (explicit rate), so it can be exchanged with the limit a -> 0.",
 "The infinite volume limit is then also uniform in the cutoff (explicit rate). So for bounded observables whose limits a -> 0 exist on the tori the two limits can be exchanged.")
# F2
t=rep(t,"and if one plane is frozen (beta_L = infinity), simulations show two coexisting states also for the plain SU(2) Wilson weight in the other planes (NUMERICAL, section 18, entry (o)).",
 "and if the planes (0,1) and (2,3) are both frozen, simulations show two coexisting states also for the plain SU(2) Wilson weight in the four other planes, on tori with sides up to 48 (NUMERICAL, section 18, entry (o)).")
# section 16-9 and B.7
q=rep(q,"Simulations (NUMERICAL, Section 18, entry (o)) indicate that 𝓕 is not the whole quadrant: at β_T = ∞ there seems to be a first order transition at β_M close to 1.05, and it continues to finite β_T. Where two phases coexist, the test fails in every box. So points with β_M and β_T both large lie beyond this line, seen from the region of Theorem 2. (On the lattices used the line ends between β_T = 8 and β_T = 16, so one can go around it.)",
 "Simulations (NUMERICAL, Section 18, entry (o)) make it doubtful that 𝓕 is the whole quadrant: at β_T = ∞ there seems to be a first order transition at β_M close to 1.05. If it is real, it should continue to very large finite β_T (ARGUED), and where two phases coexist, the test fails in every box. At β_T <= 8, and in the largest box also at β_T = 32 and 64, there is only a steep rise. So a line of such transitions, if there is one, can be passed at smaller β_T on the way from the region of Theorem 2 to points with β_M and β_T both large.")
r=rep(r,"I know of no substitute for β_T > 0, and none can work at all couplings: simulations show two coexisting states on the face, at β_M close to 1 and β_T >= 16 (NUMERICAL, Section 18, entry (o)).",
 "I know of no substitute for β_T > 0, and it is doubtful that one can work at all couplings: at β_T = ∞ simulations show two coexisting states near β_M = 1.05 (NUMERICAL, tori with sides up to 48, Section 18, entry (o)).")
r=rep(r,"At β_M close to 1 this cannot be right, because of the transition just mentioned. Beyond it simulations agree with this rate, with a length of about 25 at β_M = 1.06.",
 "Near β_M = 1.05 this cannot be right if the transition just mentioned is real. Beyond it the correlation length of the transverse links (a charged quantity) agrees with this rate in simulations; it is about 23 at β_M = 1.06.")
# referees
f=rep(f,"That is corrected above.\n@@@REFEREE8","That is corrected above. Two later referees read the entries (o) and (p) of section 18. They corrected statements about simulations, and none about a proof.\n@@@REFEREE8")
wr('log18.md',l); wr('brief_section.md',b); wr('anchor3/q7.md',q); wr('anchor3/r1.md',r); wr('../attack.md',t); wr('build/fill.txt',f)
print("ok")
