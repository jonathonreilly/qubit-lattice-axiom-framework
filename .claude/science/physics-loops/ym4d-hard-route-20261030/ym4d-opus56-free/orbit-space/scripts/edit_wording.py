s=open('attack.md',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
rep("there is a local, bounded, gauge-invariant, centre-neutral potential of size 0.39 to 0.50 times g0^2 (per pair of neighbours, D = 3)\nfor which",
    "there is a local, bounded, gauge-invariant, centre-neutral potential, a nearest-neighbour coupling with constant j_c = 0.39 to 0.50\ntimes g0^2 for D = 3 (energy at most 1.24 g0^2 per pair of neighbours), for which")
rep("a local gauge-invariant potential of size 0.39 to 0.50 times g0^2 gives a theory with one vacuum","a local gauge-invariant potential with coupling 0.39 to 0.50 times g0^2 gives a theory with one vacuum")
rep("A local gauge-invariant potential of the size of the curvature energy itself, j_c = (0.39 to 0.50) g0^2 per pair of neighbours for D = 3, removes","A local gauge-invariant potential of the size of the curvature energy itself, with coupling j_c = (0.39 to 0.50) g0^2 for D = 3, removes")
rep("   (ii) A twin with the same term on every plaquette in Hamiltonian form.\n","""   (ii) A twin with all translations by one lattice unit and ONE vacuum in Hamiltonian form. With two vacua such potentials are easy to name: - j sum u_p u_p' over neighbouring parallel plaquettes p, p' has the global symmetry u_p -> -u_p (a sign field
   with all plaquettes -1, side even), which should break at large j (ARGUED); then the gap on tori closes for a trivial reason. The exact reduction of section 7 cannot be made invariant under unit translations: a closed loop has at least 4 links, there
   are only D links per site, so for D = 2, 3 the translates of a loop must share links.
""")
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B8] One fresh referee (the only one of this pass) started on the bare text for-referee-2.md (sections 2, 6, 7 without my comments); checksums of all files taken before. Meanwhile wording: 0.39 to 0.50 g0^2 is the coupling constant j_c, not the
  height of the potential.
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
