# SM105. Fixed smooth local Wilson observables at the cell normalization

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic105. Same-family working proof on [MC105 §§1,6](match105.md) at (14)–(15) and [XC70 (2)](cross70.md). These are inputs, pending independent verification. No framework or empirical input.

## 1. Statement and normalization

Use the same ordinary isotropic four-dimensional SU(2) Wilson laws and order of limits as MC105. Write $\lambda=\sqrt\beta$. Take $m\to\infty$ on (1) there, or on (17) given that extension. In either case $m\le\sqrt\lambda$. Use probability Haar and half trace $\operatorname{Re}$. Choose any real smooth gauge-invariant function $f$ of a **fixed finite** set of lattice links. The support and the function in link coordinates stay fixed under translation to a mark. Center at the actual mean at each cutoff. The reading is
$$
                      A_f=m^4\lambda^2(f-E f).
$$
Use an independent real variable $h_{\mu\nu}$ for each of the six positive face orientations. On the fixed patch define links, with $e$ any unit imaginary quaternion,
$$
 U_{x,\nu}(t,h)=\exp\!\left(t e\sum_{\mu<\nu} x_\mu h_{\mu\nu}\right),
 \qquad
 Q_f(h)=\tfrac12\left.\frac{d^2}{dt^2} f(U(t,h))\right|_{t=0}.
$$
Coordinates are relative to the translated mark. A change of $e$ conjugates all links, and a translation of the coordinate origin adds a constant commuting one-form, a vertex gauge on this patch. Hence these choices do not change $Q_f$. It is a quadratic form.

For every fixed list the joint moments at separated marks converge, uniformly on the distinct-point compact sets of MC105, to the Wick moments of
$$
                   \boxed{\quad\sum_{a=1}^3 :Q_f(\mathcal F^a):\quad} .   \tag{1}
$$
Here $\mathcal F^a$ is the six-component linear field of MC105 in color $a$ and the colons exclude contractions internal to a single reading. In particular a vanishing quadratic form gives a null reading at this scale. This is a statement about joint separated moments. No estimate at coincident physical points is used.

For example $1-\operatorname{Re}U_W$ has $Q(h)=\frac12(a_W\cdot h)^2$, with $a_W$ the signed areas of MC105 §6, since the holonomy here is $\exp(t e\,a_W\cdot h)$. The dot product of two imaginary holonomies at a common base gives $Q(h)=(a_W\cdot h)(a_V\cdot h)$. In fact their dot product equals $(\operatorname{Re}U_{WV^{-1}}-\operatorname{Re}U_{WV})/2$.

## 2. From based polynomials to individual loops

Add finitely many connecting lattice paths if needed to put the prescribed edges in one finite connected graph, and extend $f$ by ignoring the added links. Fix a spanning tree rooted at the marked site, adjoining a path to it too if needed. Gauge the tree edges to identity by the products along its paths from the root. Each remaining positive link becomes the holonomy $A_i$ of a fixed based loop. Gauge invariance gives a smooth function $F((A_i))$ invariant under simultaneous conjugation. If there are no remaining links, the centered reading vanishes.

Every simultaneous-conjugation invariant polynomial in the real quaternion coordinates of these $A_i$ equals a finite linear combination of constants and half traces of based words in $A_i^{\pm1}$. We give the finite contraction proof to track the signs. Put
$$
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 g=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix},
 \qquad |z|^2+|w|^2=1.
$$
Then $gJg^T=J$, $Jg^TJ^{-1}=g^{-1}$ and $\bar g=JgJ^{-1}$. For $2r$ entries of one Haar matrix,
$$
 \int\prod_{l=1}^{2r}g_{a_l b_l}\,dg=
 \frac1{(r+1)!}\sum_{\text{pairings }P}
          \prod_{(i,j)\in P}J_{a_i a_j}J_{b_i b_j}.                 \tag{2}
$$
Odd moments vanish by $g\mapsto-g$. To prove (2), start with four independent standard real Gaussians as the real coordinates of $z,w$. The resulting linear entries have bilinear covariance $2 J_{ac}J_{bd}$ for indices $(a,b),(c,d)$, by direct multiplication. The direction is uniform on the three-sphere and independent of the radius. The radius has $2r$-th moment $2^r(r+1)!$ by radial integration. Gaussian pairing, obtained by differentiating the exponential of the covariance quadratic form divided by two, gives (2) on cancelling $2^r$. In particular the opposite signs of $\int g_{11}g_{22}=1/2$ and $\int g_{12}g_{21}=-1/2$ matter.

The entries of $B_i=A_iJ$ span the real coordinates over the complex numbers, and simultaneous conjugation sends them to entries of $g B_i g^T$. Expand a polynomial into monomials and average each over $g$. For a monomial of degree $r$, (2) pairs the $2r$ matrix ends. The first $J$ in each pair contracts fixed external indices. The second joins two summed indices, so each occurrence of $B_i$ is a vertex with two ends and every component is a circuit, allowing a one-vertex circuit. Traverse a circuit. The contraction is up to sign the trace of the product of factors $B_i J$ or $B_i^T J$, according to traversal direction. Reversing a joining $J$ changes its sign. Since
$$
                        B_i J=-A_i,\qquad B_i^T J=A_i^{-1},
$$
each circuit gives a signed word trace. Products reduce recursively by
$$
 \operatorname{Re}A\operatorname{Re}B
     =\tfrac12(\operatorname{Re}(AB)+\operatorname{Re}(AB^{-1})),
$$
which follows from $B+B^{-1}=2\operatorname{Re}(B)I$. All words are based at the same root. Take real parts of coefficients for a real polynomial. This proves the assertion.

After centering, each half trace contributes the negative of its MC105 action reading. The same sign appears in its quadratic form. Linearity at each mark proves (1) for these polynomials, since a finite linear combination only uses fixed loop lengths. The derivative defining $Q$ also shows directly that the result is independent of the particular trace expansion.

## 3. Smooth functions and moment orders

For each finite $p\ge1$, $\|1-A_i\|_{L^p}\le C_{p,i}/\lambda$ in chord norm. Sort a fixed closed walk to cancelling steps by finitely many adjacent exchanges. Each exchange costs one conjugated elementary plaquette chord, bounded at that order by XC70 (2), since the squared chord is twice the plaquette action. Add these costs. This works for the added paths as well.

Fix a separated product of $k\ge1$ centered readings. For each $F$ take a polynomial of degree at most $N=4k$ by Taylor expansion about the identity tuple. One smooth ambient extension near that tuple is obtained by normalizing each quaternion by its Euclidean length before applying $F$. Average the Taylor polynomial over simultaneous conjugation to get $P_N$. Conjugation preserves chord distance to identity, and $F$ is invariant. Thus
$$
       |F-P_N|\le C_{F,N}\left(\sum_i |1-A_i|\right)^{N+1}.
$$
This holds locally by Taylor's theorem and on the whole compact product by increasing the constant off a neighborhood. In particular $Q_{P_N}=Q_f$ on substituting the tree loops, since they are smooth in $t$ and equal identity at $t=0$. The bound needs only $C^{4k+1}$ for this particular product.

Replace the readings one at a time. The centered raw error in $L^1$ is at most $C\lambda^{-N-1}$ by the chord moments. Every other raw centered factor is bounded at the chosen fixed degree. Even after restoring all scaling factors, the difference in product expectations is bounded by
$$
                 C(m^4\lambda^2)^k\lambda^{-N-1}\le C\lambda^{-1}.
$$
Section 2 now applies. The degree can depend on $k$ because the quadratic form does not. No derivatives of a Taylor remainder in a Wilson integration by parts are required. The only high-order input for this replacement is the fixed finite list of plaquette chord moments through $4k+1$, plus the separated loop conclusion for the finitely many words at that degree. In particular the logarithmic version uses MC105 (17) with its stated uniform choice of logarithmic exponent.

On the reflected phases of MC105 the ordered completion for these smooth readings is the same one as for its loop family. Indeed (1) is a linear combination of the 21 elementary curvature products there. This identification holds in every reflected Gram including mixed words, so replacing a smooth reading by that combination gives a null difference in the limiting norm. Conversely every fixed loop reading is smooth. Hence this completion has simple vacuum and centered lower edge zero by MC105 (13) and its ordered argument. This concerns that short choice of spacing and this normalization only. It does not cover growing patches, arbitrary cutoff-dependent tests, a new normalization for a zero quadratic form, or the full physical Hilbert space.

## 4. Source comparison and finite check

Compared MC105 and XC70 at the interfaces above. Default-branch code search for “Wilson skein trace” and open PR search for “SU(2)” with “skein” gave no matches. C. Vignat and S. Bhatnagar, [An extension of Wick's theorem, §3](https://arxiv.org/pdf/0709.1999#page=2), divide Gaussian moments by an independent radial moment for the uniform sphere. The complex entry covariances and cancellation in (2) use dimension four. N. J. Watson, [Solution of the SU(2) Mandelstam constraints, (3)–(4)](https://arxiv.org/pdf/hep-th/9311126#page=4), records the trace product identity in full-trace notation. The finite calculation above does not use a global parametrization of the gauge quotient.

This Python 3 check compares (2) with separate phase integration. Under Haar, $|z|^2$ is uniform on $[0,1]$ with independent uniform phases of $z,w$, by normalizing the two independent complex Gaussians. Thus a balanced monomial has a beta integral and the sign from the lower-left entry. It checks every monomial through degree twelve.

```python
from functools import lru_cache
from fractions import Fraction
from math import factorial
from itertools import product

@lru_cache(None)
def pair(v):
    if not v:
        return 1
    (a,b),w = v[0],v[1:]
    return sum((c-a)*(d-b)*pair(w[:i]+w[i+1:])
               for i,(c,d) in enumerate(w))

total = nonzero = 0
for a,b,c,d in product(range(13),repeat=4):
    n = a+b+c+d
    if n > 12:
        continue
    entries = ((0,0),)*a+((0,1),)*b+((1,0),)*c+((1,1),)*d
    moment = Fraction(pair(entries),factorial(n//2+1))
    direct = (Fraction((-1)**c*factorial(a)*factorial(b),
                       factorial(a+b+1)) if a==d and b==c else 0)
    assert moment == direct
    total += 1
    nonzero += moment != 0
print(total, nonzero)
```

The run printed `1820 28`, counting respectively all tested monomials and the nonzero integrals. This checks the finite Haar contraction only.
