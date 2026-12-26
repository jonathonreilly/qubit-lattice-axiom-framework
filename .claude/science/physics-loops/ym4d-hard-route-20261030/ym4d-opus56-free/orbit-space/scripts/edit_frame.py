s=open('attack.md',encoding='utf-8').read()
def between(a,b,new):
    global s
    assert s.count(a)==1 and s.count(b)>=1,(a,b)
    i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+new+s[j:]
between("## 1. What is claimed","## 2. Setting","""## 1. What is claimed

The question: does the curvature of the space of gauge fields modulo gauge transformations force the gap in four dimensions (D = 3 space dimensions)?

**Not alone (Theorem 8, PROVED).** On exactly the same orbit space, with the same metric and the same electric term, there is a local, bounded, gauge-invariant, centre-neutral potential of size 0.39 to 0.50 times g0^2 (per pair of neighbours, D = 3)
for which the infinite-volume lattice theory has one vacuum, confines static charges linearly and has NO mass gap; this for every g0, every cutoff and every D >= 2. One may even keep the zeros of the magnetic energy, its germ at the flat fields and its
exact form on all but a small fraction of the plaquettes: no bound on the gap that is uniform in the volume follows. Reason: the metric does not know which function is the potential.

**Where a curvature argument breaks for the true magnetic energy (Theorems 1, 2, 2T, PROVED; Corollary 2T' relative to the record).** "Curvature" means here the tensor that enters the spectrum of the kinetic operator on gauge-invariant functions: the
Bakry-Emery Ricci tensor of the orbit space B with the image of Haar measure, that is curvature plus the effect of the volume of the orbits. With a cutoff a the curvature term is a number of order one times g0^2/a (at every field, for boxes with frozen
boundary: Lemma 2). A finite mass is infinitely small compared with that when a/g0^2 -> 0, as asymptotic freedom demands for D = 3. So in the vacuum the curvature term is cancelled by the Hessian of log(vacuum functional), averaged along the light states,
up to the relative accuracy a m/g0^2 (Theorem 1). Every argument that bounds the Hessian term by a fixed fraction of the curvature would exclude all states of finite energy (Theorems 2, 2T). Relative to the record this happens in a box of fixed physical
size in the Euclidean SU(2) theory, for a centre-neutral state, with an uncancelled fraction that is exponentially small in beta (Corollary 2T').
Without any assumption: no fixed fraction holds for all boxes and couplings (Theorem 3), and the pointwise criterion is false for the true lattice vacuum at a smooth point of the orbit space (Theorem 4).

What this is not: it does not decide whether Yang-Mills theory has a gap, and it is not a step of a proof of the gap. It says what such a proof cannot be made of, and which input it must use: the magnetic energy at typical fields.

""")
a="| softly broken N = 2, bosonic part:"
assert s.count(a)==1
s=s.replace(a,"""| twin of section 7 at j_c (SU(2), any D >= 2) | the same orbit space and metric, so exactly as for SU(2) | massless with one vacuum: lambda -> 0, and by (1) the cancellation becomes complete. The step that fails for a gap proof is any bound of the Hessian term by less than the whole curvature term |
"""+a)
a="Cutoff: Theorem 2 is about the limit a -> 0"
assert s.count(a)==1
s=s.replace(a,"""Does Theorem 8 refute too much? It holds in D = 2 as well, where a gap is expected. That is no contradiction: it says that also in D = 2 the gap of the kinetic operator (the mass that Karabali and Nair read off the measure on the orbit space) can be
destroyed by some local gauge-invariant potential of the same size, so that the true magnetic energy has to be examined there too. In D = 1 there are no plaquettes and no potential; there the geometry does force the gap. The dimension enters Theorem 8 only
through D >= 2 (plaquettes exist, I_D is finite).
"""+a)
i=s.index("## 9. What is left, and the better question")
s=s[:i]+"""## 9. What is left, and the better question

1. (Reading of Theorems 1, 2, 2T) An argument that ends in a lower curvature bound (CI) for the cutoff theory has to know the Hessian of log(vacuum), averaged along the light states, to the relative accuracy a m/g0^2.
   That is knowledge of the gap itself.
2. (Reading of Theorem 8) Whatever is added to the geometry must see the magnetic energy at typical fields. Structural properties (locality, positivity, centre symmetry, one vacuum, linear confinement, zeros and germ of the potential) do not suffice. In
   Hamiltonian form it is open whether translations by one lattice unit and the same term on every plaquette make a difference; for Euclidean weights they do not exclude a second phase (record, stress.md, Theorem T3).
3. (ARGUED) What can survive is curvature at a physical length R: the same count with a replaced by R and g0^2 by the running g^2(R) gives an energy k g^2(R)/(2R), finite and of the right size once
   g^2(R) is of order one. A bound gap >= k g^2(R)/(2R) can be true only for R >= k g^2(R)/(2m), so it cannot start at short distance. In D = 3 geometry is marginal, so it cannot start the growth of g^2(R).
4. The better question is therefore a statement at ONE physical length: is there one box of size <= A xi(beta) whose box number is <= 1/46 (record, drafts/one-coupling.md, Corollary 7.7)? It ends in the
   gap. Curvature can enter there only through the measure of blocked links at that length, and by Theorem 8 only together with the magnetic energy.
5. Smaller open points on the present line: (i) the hypothesis-free neutral version of Theorem 3, in boxes g0^(-4/3) << L << g0^(-2), where the expected toron energy g0^(2/3)/L gives lambda_1 ~ g0^(-4/3)/L -> 0 in D = 3, but (g0^2 L)^(-2/3) >= 1 in D = 2
   for L <= g0^(-2) (GUESS from Luescher's effective Hamiltonian). Tried in this pass and given up: elementary trial states work only for L^4 << 1/g0^2, where the neutral levels are still high; larger boxes need control of the ultraviolet modes.
   (ii) A twin with the same term on every plaquette in Hamiltonian form.

## 10. Hostile reading of my own text

First step that does not follow: from "the geometry alone cannot do it" (Theorem 8) to anything about Yang-Mills theory itself. Neither the existence nor the absence of its gap is touched.
 (i) The twins have other potentials. At typical fields, 1 - u_p of order g0^2, they differ from the Kogut-Susskind potential by amounts of order one on a fraction of the plaquettes, and near p_x they lack or truncate its terms. An argument that uses the orbit
     space together with the magnetic energy at typical fields on all plaquettes is not excluded by Theorem 8.
 (ii) For the true potential Theorems 1, 2, 2T exclude every argument that ends in (CI), pointwise or averaged, with a constant c that does not close like a m/g0^2, provided the class of functions f contains the light states. Not excluded: control of the
     Hessian of log(vacuum) along the light states to that accuracy (this is the gap itself), and curvature of blocked variables at a physical length (it needs the growth of the running coupling, which the geometry does not give).
Second: Theorem 8 uses four cited inequalities for spins that are paths, as limits of systems with finitely many real spins. The places to check are the limit eps -> 0 in step 1 and the hard wall as a limit of Ellis-Monroe-Newman densities. Remark 8.2 is an
independent example that needs neither.
Third: the twin has a preferred sublattice (translations by b, not by 1), and at j_c it is presumably a free massless scalar field at long distance (ARGUED). For a refutation this is enough; as a model of nature it is not meant.
Fourth: Theorem 8(f) is a statement about fixed tori; eta is not controlled quantitatively.
Fifth: Theorem 2(c) assumes a state of finite energy. Corollary 2T' supplies a centre-neutral one for the heat-kernel action in a box of fixed physical size, but only relative to the record and to the public texts it uses.
Sixth: Lemma 2(b) is for boxes whose gauge transformations are 1 on the boundary; Theorems 1 to 4 live on the torus, where only the lower bound 2(a) holds. The no-go uses only the lower bound.
Seventh: Theorem 4 is about one field at the cutoff scale, not about typical or smooth fields. That typical fields in a large box also have negative directions is ARGUED only.
Eighth: Theorem 3 lives in boxes that are tiny in physical units and in the centre-odd sector; it says nothing about the dimension.

RESULT: PARTIAL (new statement: Theorem 8, a gapless twin on the same orbit space, with the curvature budget of Theorems 1, 2, 2T) - the geometry of the orbit space alone cannot force the gap, because on the same SU(2) orbit space with the same metric a local gauge-invariant potential of size 0.39 to 0.50 times g0^2 gives a theory with one vacuum, linear confinement and no mass gap, and for the true magnetic energy the light states must cancel the curvature term up to the fraction 2aE/(k_D g0^2), while the mass gap of Yang-Mills theory itself stays open; the next step I would try is one cold box at a fixed physical length (box number <= 1/46) with an input on the magnetic energy at typical fields.
"""
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B7] Sections 1, 8, 9, 10 and the result line rewritten. The first step that does not follow has moved: it is now the step from "geometry alone" to the true magnetic energy at typical fields, which is the problem itself.
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
