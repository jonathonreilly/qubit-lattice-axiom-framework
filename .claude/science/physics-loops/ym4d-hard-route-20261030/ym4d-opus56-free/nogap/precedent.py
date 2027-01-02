s=open('attack.md').read()
# section 10: the 3D example is now covered by two theorems
a=s.index("*A warning from three dimensions.*"); b=s.index("This is a world of type (V) whose massless particle is a photon.")
new='''*A warning from three dimensions.* Pure compact U(1) lattice gauge theory in d = 3 (Villain action) confines and has a gap at every coupling (Goepfert and Mack 1982; CITED second-hand from arXiv:2611.38488, section 1.2). And its continuum limit at a fixed coupling constant is the free massless photon: it "converges to the free electromagnetic field as the lattice spacing approaches zero" (CITED: L. Gross, Commun. Math. Phys. 92 (1983) 137, abstract). The two theorems fit together because the screening mass is m_D = (8 pi^2 tau)^(1/2) e^(-2.494 tau) in lattice units (2611.38488, section 6), where tau = 1/(e^2 a) is the length 1/e^2 in lattice units. So for a -> 0 the correlation length, measured in units of 1/e^2, goes to infinity like e^(2.494 tau) tau^(-3/2). '''
s=s[:a]+new+s[b:]
# section 0
old="This step is argued and not proved; it is the first step that does not follow (10)."
assert s.count(old)==1
s=s.replace(old,old+" There is a proved precedent for the other way out: pure compact U(1) theory in three dimensions has a gap at every lattice coupling, and its continuum limit is a free massless photon. **So even a proof that the lattice theory confines at every coupling would not prove the gap of the continuum.** What would show the difference is the growth of the lattice length: in that example it outruns the natural length exponentially (10; Theorem 2 is the corresponding test for SU(2)).")
open('attack.md','w').write(s)
t=open('scratch/new_tail.md').read()
o2="Second-hand or from search summaries: Goepfert and Mack 1982 (through 2611.38488);"
assert t.count(o2)==1
n2="Second-hand or from search summaries: Goepfert and Mack 1982 (through 2611.38488); L. Gross, Commun. Math. Phys. 92 (1983) 137 (publisher's abstract only);"
open('scratch/new_tail.md','w').write(t.replace(o2,n2))
s=open('attack.md').read(); assert s.count(o2)==1; open('attack.md','w').write(s.replace(o2,n2))
