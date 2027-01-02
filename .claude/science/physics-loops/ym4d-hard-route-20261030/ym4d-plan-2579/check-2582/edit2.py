p='check.md'; s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
sub("so (22) and (30) would survive a fault there.","so the Wilson numbers in (22), and (30), would survive a fault there. Only the third entry of (22), the one with \\(b_j(R)-E_j(R)\\), needs (7) at \\(R>1\\).")
sub("Only (1) uses simple colour, and only at short distance.","Only (1)-(4) use simple colour, and only at short distance.")
sub("At weak coupling the kept fraction tends to a constant, 1/2 for (24) and 1/24 for (19). There the lower number","In this chain the kept fraction tends to a constant at weak coupling, 1/2 for (24) and 1/24 for (19). There the lower number")
sub("For every radius at which \\(\\ell_h\\) makes sense the certified amplitude is at most \\(Ct^{-2}\\sqrt{S_j}\\)","The coefficient is a short-distance one, so \\(h\\le h_0<1\\) in units of \\(t_*\\), and the certified amplitude is at most \\(Ct^{-2}\\sqrt{S_j}\\) at every such radius")
sub("On it (4), (22) and (30) give at most \\(Ct^{-8}\\) after deletion of the ball and \\(C/t\\) with it, and the deficit ratio in (23) tends to one.",
    "On it the versions of (22) and (30) with the ball deleted give at most \\(Ct^{-8}\\), and every other lower number, (4) included, at most \\(C/t\\). The deficit ratio in (23) tends to one.")
sub("They can refute, never prove.","They can refute, never prove. All of them met their criteria.")
sub("`two_round_stop` only encodes the counting rule used in section 9.2. It proves nothing about the record.",
    "Use: the symmetry line in (2) with a control; the six link classes of (21), by listing at period 4 and for every even period; the box counts of (26); the Ward tensors at integer momenta and on shell; the virtualities in (D); the reversal in (8); the two-moment inequality behind (19); the powers of \\(t\\) in (14) and (29) for general \\(\\kappa\\ge4\\); the wrong-sign frequencies; the constants of (27); the signs of the gauge divergence with a control. `two_round_stop` only encodes the counting rule of section 9.2. No theorem here is about an operator, a Wilson expectation, (L) or a gap.")
sub("**Verdict: HOLD.** Ordinary rounds on (L) end by K4.","**Verdict: HOLD.** Ordinary rounds on (L) end by K4. The label itself is the lead's (rule 13(g)); this is the check of its use here.")
open(p,'w',encoding='utf-8').write(s)
