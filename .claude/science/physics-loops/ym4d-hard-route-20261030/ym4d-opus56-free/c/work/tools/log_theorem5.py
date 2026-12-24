# replaces the log entry on frozen surfaces (now Theorem 5 in B.8) and adds one line on a claimed proof
import sys
p=sys.argv[1]
s=open(p,encoding='utf-8').read()
i=s.index("- **The same for one frozen surface in the isotropic theory (follows from Liu's theorem")
j=s.index("- **More lines looked at and dropped (ARGUED).**")
new = """- **The same for frozen surfaces in the theory with arbitrary couplings: Theorem 5 in B.8 (PROVED).** Let all couplings be arbitrary, for example equal and weak, and set only the links U_0, U_1 over one or several transverse sites y to 1 (over all x). Then SU(2) acts at y, the 2(d-2) transverse links at y are the spins, everything else is a background on which this SU(2) does not act, and the proof of Appendix B goes through for each background. So charges at y cost an energy at least exp(-C(1+beta_M)^2), whatever the volume and the other couplings. In U(1) at weak coupling the energy of such a charge goes to zero as the surface grows. For the correlation functions this also follows from Liu's theorem, with a better rate.
  I do not count this as progress on the crux, for two reasons. The proof is the same in every dimension d >= 3, also in d = 5, where the theory is expected to have a massless phase; so it cannot contain information on confinement. And (ARGUED) in d = 4 a charge on such a "wire" can spread along it, and the stiffness b of its orientation at length l satisfies db/dlog l = -(g^2/2 pi) b^2 - 1/(4 pi) with g^2 = 4/beta (Coulomb energy of a wire plus one-loop running). It vanishes at log l of order 7 beta^(1/2), long before the confinement scale log l = 2.7 beta. So this gap is a property of the wire at weak coupling.
"""
s=s[:i]+new+s[j:]
old="None of them contains Theorem 3 as far as I can see. The nLab status note of 30 November 2026 also says that the mass gap is open."
assert s.count(old)==1
s=s.replace(old, old+" A Zenodo preprint of March 2026 (record 18906249, one author, unrefereed) claims the gap for the isotropic SU(2) theory at beta >= 9587 on the basis of Balaban's work; I have read only its description and cannot vouch for it.")
open(p,'w',encoding='utf-8').write(s)
