import io
p='secS_1.md'
t=io.open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60])
    t=t.replace(a,b)
rep("Nobody has compiled the edits: a replay was begun (row 2471) and stopped unfinished.",
    "Nobody has compiled the edits: the replay of row 2471 stopped while the *unmodified* release was still being built (26,012 of 37,657 files), before any edit was tried.")
rep("twist37.md, and vortex44.md with Z^{tw}/Z >= c exp(-C D),",
    "twist37.md, and vortex44.md (working notes, no check on file) with Z^{tw}/Z >= c exp(-C D),")
rep("""to go to 0 with the lattice spacing, because of the self-energy of the line. So the bound on <W> says little in that limit.)
""","""to go to 0 with the lattice spacing, because of the self-energy of the line. So the bound on <W> says little in that limit.)

*What is left when the cutoff goes to zero (a two-line consequence).* Fix the stage, h and s, so a_v and B are fixed, and let N grow. For every integer r >= 2R_0 the length L = rS is the fixed physical length r a_v/2, and by (b), (c) the numbers S E_chi(rS) <= eps(B) r + 1/4 and S^2 sigma_chi <= eps(B)
are bounded. So along a subsequence of N they all converge, and the limits e_chi(r), s_chi satisfy |e_chi(r) - s_chi r| <= (1/4) e^{-mu (r-1)} with **s_chi >= sigma_*(B) > 0**: linear flux energies with a positive slope survive. (That these numbers belong to a continuum theory is not claimed; none is constructed here.)
""")
io.open(p,'w',encoding='utf-8').write(t)
print('ok')
