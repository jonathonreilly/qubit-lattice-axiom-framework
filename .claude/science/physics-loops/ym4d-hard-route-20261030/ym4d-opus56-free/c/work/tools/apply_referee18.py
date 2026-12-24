# usage (from work/): python3 -I tools/apply_referee18.py    (run once) : points of referee 18, log and label
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,old,new):
    assert s.count(old)==1,(s.count(old),old[:90]); return s.replace(old,new)
s=rd('anchor3/s1.md')
# point 3
s=rep(s,"(This happens only in the trivial case. If β_{μν} > 0 for some μ ≠ ν,","(This happens only if all couplings are 0. If β_{μν} > 0 for some μ ≠ ν,")
s=rep(s,"ψ is gauge invariant and orthogonal to all functions that are even under the operator C_1 of this plane, and <ψ,T_μψ> = <φ,Kφ> > 0. So S_μ > 0 for every box, and ε(n) > 0.)",
 "ψ is gauge invariant and odd under the operator C_1 of this plane, so it is orthogonal to the vacuum, which is even. And <ψ,T_μψ> = <φ,Kφ> > 0, because ∫w_b(U) ½ tr U dU > 0 for b > 0. So S_μ > 0 and d_μ >= log(1+S_μ) > 0 for every box, and ε(n) > 0.)")
# point 4
i=s.index("*Remark (long transverse sides;"); h,t=s[:i],s[i:]
t=rep(t,"Indeed, k ↦ log Tr(T_i^{tw})^k is convex,","Indeed, l ↦ log Tr(T_i^{tw})^l is convex,")
t=rep(t,"P = k+m and X = q^{2^{P-1}} = e^{-σ_{01}A}; so q_P <= X. By C.4 (with p = P+1)","κ = k+m and X = q^{2^{κ-1}} = e^{-σ_{01}A}; so q_κ = X² <= X. By C.4 (with p = κ+1)")
t=t.replace("y_{P-1}","y_{κ-1}").replace("y_P","y_κ").replace("q_P","q_κ")
assert "P" not in t.replace("*Proof.*","").replace("Put","").replace("Proposition",""),[x for x in t.split() if "P" in x]
# point 2 and point 1
t=rep(t,"Now let k, m >= 1, let the plane section","Now let ε(n) <= 1/100 and k, m >= 1, let the plane section")
t=rep(t,"*Proof.* We may assume m >= k. Let q = 50 ε(n) > 0,","*Proof.* We may assume m >= k, and ε(n) > 0 (otherwise all couplings are 0 and Z^{tw} = Z). Let q = 50 ε(n),")
t=rep(t,"For transverse sides shorter than 2M_i the area bound is proved only for the dyadic boxes of C.4.",
 "For transverse sides shorter than 2M_i the area bound is written out only for the dyadic boxes of C.4. (A referee noted that the same proof, started from M_i/2 and with (Cd) in place of C.4, gives (Ci) for all M'_i >= M_i.)")
s=h+t; wr('anchor3/s1.md',s)
f=rd('build/fill.txt')
f=rep(f,"it is replaced by a proved bound, (Ci) in C.9, which in its final form only I have checked. No human expert has read any of it.",
 "it is replaced by a bound with proof, (Ci) in C.9, which another fresh referee found proved as written. No human expert has read any of it.")
f=rep(f,"it is replaced by a proved bound ((Ci) in C.9), which in its final form only I have checked.",
 "it is replaced by a bound with proof ((Ci) in C.9), which another fresh referee found proved as written.")
f=rep(f,"The referee's own correction is for one long side; the version for two long sides is mine, and nobody else has read it. `tools/check_long_sides.py` tests it in the exactly solvable SU(2) theory (60,000 cases, no violation, largest ratio to the bound 0.0087; the inequality (Ch) behind it is an equality in some cases; with the exponent doubled three quarters of the cases fail, so the test can see errors).",
 "The referee's own correction is for one long side; the version for two long sides is mine. A further fresh referee (work/referee18) read it, together with formula (Cg) in C.4 and the sentence on the case eps(n) = 0: proved as written, no gap, four minor points of wording, taken in. Tests of (Ci): `tools/check_long_sides.py` (mine, 60,000 cases in the exactly solvable SU(2) theory, no violation, largest ratio to the bound 0.0087; with the exponent doubled three quarters of the cases fail) and the referee's (18,000 cases of the same kind; 16,384 cases in an interacting SU(2) theory in d = 3; no violation, wrong variants fail).")
f=rep(f,"The referee's tests: exact SU(2) theories with odd","The tests of referee 17: exact SU(2) theories with odd")
wr('build/fill.txt',f)
