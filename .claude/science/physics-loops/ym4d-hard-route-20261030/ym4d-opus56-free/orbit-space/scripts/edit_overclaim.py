s=open('attack.md',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
rep("It says what such a proof cannot be made of, and which input it must use: the magnetic energy at typical fields.",
    "It says what such a proof cannot be made of: it must use a\nproperty that fails in each of the twins of section 7. The natural candidate is the magnetic energy at typical fields (ARGUED, not a consequence of the theorem).")
rep("What the twins do not have: translations by one lattice unit; the same term on every plaquette; and the true magnetic energy at typical fields, 1 - u_p of order g0^2, on all plaquettes. A proof of the gap has to use something of this list.",
    "What none of the twins has: translations by one lattice unit; the same term on every plaquette; the true magnetic energy at typical fields, 1 - u_p of order g0^2, on all plaquettes. A proof of the gap has to use some property that fails in each of the\ntwins: one of these three, or a combination of properties that no single twin has (such as confinement together with the germ at the flat fields).")
rep("2. (Reading of Theorem 8) Whatever is added to the geometry must see the magnetic energy at typical fields. Structural properties (locality, positivity, centre symmetry, one vacuum, linear confinement, zeros and germ of the potential) do not suffice. In\n   Hamiltonian form",
    "2. (Reading of Theorem 8) Whatever is added to the geometry must fail in the twins. Locality, positivity, centre symmetry, one vacuum and linear confinement do not suffice together; the zeros and the germ of the potential do not suffice either (for\n   bounds uniform in the torus). I expect that the missing input is the magnetic energy at typical fields (ARGUED). In Hamiltonian form")
rep("and by Theorem 8 only together with the magnetic energy.","and by Theorem 8 only together with some information on the potential.")
rep("(box number <= 1/46) with an input on the magnetic energy at typical fields.","(box number <= 1/46), using the magnetic energy at typical fields as the input that the geometry cannot supply.")
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B10] Own last reading: "a proof must use the magnetic energy at typical fields" was more than Theorem 8 gives. Corrected in sections 1, 7, 9: a proof must use a property that fails in each twin; typical fields are the candidate I expect.
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
i=s.index("## 9. What is left"); print(s[i:])
