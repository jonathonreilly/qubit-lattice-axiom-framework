# The full singlet time representation for bounded magnetic probes at fast weak coupling

OpenAI Codex lead, 15 December 2026. Working consequence of the Wilson comparison in [frames15](frames15.md). For this particular family we can calculate the entire Hilbert space from reflected limits of bounded local words. This is an exclusion of proposed gapped tunings subject to the stated observable matching. It does not construct the desired interacting limit.

## What is represented

Assume (D15.1) on the infinite-time cylinder, with no trace seed. Use spacing $1/m$. Take the unit and all positive-time words in the bounded probes of frames15 for real smooth compactly supported potentials $\varphi$ with time support strictly above zero. Allow all spatial components $12,23,31$ with the conventional sign for reversing the pair of indices. All components of one probe share the same color rotation and the same paths. Choose the local tree with its time interval strictly positive and with positive physical buffer, extending its upper endpoint if the spatial support needs a larger cube. Use finite complex linear combinations and time reflection followed by complex conjugation on the left. Every finite Gram matrix and every spatial and forward time translate has a limit by (D15.5). All these tests have bounded physical extent individually. No bound common to the whole collection on that extent is required.

Identify a spatial two-form with its magnetic vector $(f_{23},f_{31},f_{12})$, retaining a separate color index. Define the complex Hilbert space
$$
 \mathcal K=\left\{h\in L^2\left(\mathbb R^3,\frac{|p|\,d^3p}{2(2\pi)^3};
                      \mathbb C^3\otimes\mathbb C^3\right):
                p\cdot h(p)=0\ \text{in each color}\right\}.
$$
For a continuum test $f=\partial_3^3\varphi$ put
$$
    (Af)(p)=(I-\widehat p\,\widehat p^{\,t})
                 \int_0^\infty e^{-|p|t}\widehat f(t,p)\,dt ,
$$
with $\widehat p=p/|p|$ off the null set at zero and the hat on $f$ denoting spatial Fourier transformation. Write $C$ for (D15.5) and $\theta$ for time reflection. Then $C(\theta f,g)=\langle Af,Ag\rangle$ for real positive-time tests. Indeed the restriction of $P$ to spatial pairs is $(|p|^2I-pp^t)/(p_0^2+|p|^2)$ in each color by the cross product identity. The time Fourier integral gives $e^{-|p|(t+s)}/(2|p|)$ at separation $t+s>0$.

Let $\mathcal F=\bigoplus_{j\ge0}\mathcal K^{\odot j}$ be the symmetric Fock space with the usual tensor inner products, and $\mathsf P$ the orthogonal projection averaging the diagonal action of $SO(3)$ on **color**. The reflected completion modulo null vectors is unitarily equivalent to
$$
                          \mathsf P\mathcal F .                    \tag{S15.1}
$$
In particular the projection takes place separately in each degree but uses a single rotation on all particles of that degree.

For the proof put $\mathcal E(h)=\bigoplus_{j\ge0}h^{\otimes j}/\sqrt{j!}$. Before color averaging the formal Gaussian phase with test $f$ has vector
$$
                     e^{-C(f,f)/2}\mathcal E(iAf).
$$
Its pairing with the vector for $g$ is exactly the reflected Gaussian expectation by summing the series and using the cross covariance above. One averaged mark has vector $e^{-C(f,f)/2}\mathsf P\mathcal E(iAf)$. For products take the sum of the separately rotated tests **before** forming the entire vector, including the scalar prefactor, then integrate the rotations independently. The resulting vector is invariant under a common rotation, and all pairings agree by frames15. The auxiliary unaveraged phase need not be a gauge-invariant lattice observable.

For surjectivity, the complex span of $Af$ is dense in $\mathcal K$. Already use $\varphi(t,x)=a(t)b(x)$ for one nonnegative nonzero smooth time bump of positive buffer, varying $b$ over all compactly supported smooth spatial components and colors. An orthogonal vector would, after multiplication by
$$
           |p|(ip_3)^3 \int a(t)e^{-t|p|}\,dt ,
$$
up to conjugation and a fixed constant, have zero Fourier pairing against all such $b$. The product is integrable by Cauchy–Schwarz and the positive buffer. The transverse projection can be dropped against the transverse vector. Fourier uniqueness gives zero almost everywhere, since the multiplier is nonzero off a Lebesgue null set. In particular the fixed three differences do not delete a Hilbert subspace of positive measure.

Suppose a singlet is orthogonal to all single-mark vectors. Vary the real coefficients of any finite list of tests **within a single mark**. Divide out the nonzero scalar. Pairing against the exponential vectors gives an entire power series in those coefficients, absolutely convergent on bounded sets by Cauchy–Schwarz and the exponential norm formula. It vanishes on every real tuple. Its mixed derivatives at zero give orthogonality to all symmetrized tensor products of the $Af$ in every degree, since the singlet absorbs $\mathsf P$. These products span densely by the preceding argument. This proves (S15.1). Merely using independent rotations on the individual components of each test would not justify that step.

## Spectrum and a failure test for physical matching

Forward time translation by $s$ and spatial translation by $y$ act on degree $j$ by multiplication by
$$
              \exp\left(-s\sum_{i=1}^j |p_i|-iy\cdot\sum_{i=1}^j p_i\right).
$$
Indeed the Gaussian scalar prefactor for each sum of tests is translation invariant, and $A$ intertwines the one-particle translations. Rounding shifts to lattice sites is included in frames15. The formula gives a strongly continuous positive time contraction semigroup and unitary spatial translations on the singlets, by dominated convergence and density. The degree zero line is the only invariant direction for time, since all positive degrees have strictly positive total energy almost everywhere.

There is no degree-one singlet. Degree two contains the symmetric color tensor $\sum_c e_c\otimes e_c$ times arbitrary symmetric transverse spatial waves. Every open interval inside $(0,\infty)$ is seen already by this sector, by taking each momentum in a small ball near half the desired energy in a fixed direction with nonzero transverse polarization. In fact the joint energy-momentum support on the vacuum complement is exactly the closed cone $E\ge |p|$. The triangle inequality gives containment. Every strict interior point is realized by two nonzero momenta summing to $p$ with lengths summing to $E$, for instance $p/2\pm v$ with $v$ perpendicular and $|v|^2=(E^2-|p|^2)/4$. Small momentum neighborhoods have positive measure and the tensor can be symmetrized. Closure gives the boundary. There is no spectral weight exactly on the boundary there, because equality requires collinearity, a null set in every degree $j\ge2$. Thus the simple vacuum coexists with lower excitation edge **zero**.

One bounded-mark check is the product of two color vectors averaged by a common rotation. The second color moment is $\int O_{ia}O_{jb}\,dO=\delta_{ij}\delta_{ab}/3$ by invariance and column orthogonality. Independent rotations in those slots give zero. More generally no replica gain is free: a product of $h$ normalized independent characteristic comparisons incurs up to $h$ times the single error, while taking $h$ factors on the same Wilson sample changes the summed test and its quadratic form. The [diagnostics](singlet15.py) check the shared second moment, small symmetric multiplicities and the joint cone geometry.

This proves a wrong-scale test stronger than identifying the spectrum of just one packet. Any proposed continuum realization at these parameters containing these limiting reflected words isometrically and intertwining their forward translates inherits nonzero projections at arbitrarily small positive energies. No implication is made at a slower coupling growth, for other observable identifications or for general gauge groups. The calculation does not establish that the whole Wilson theory equals a free field, or assert all Euclidean axioms for a proposed interacting construction. The next issue is quantitative path comparison when $m^2/\lambda$ is no longer small. Search included the branch packet, action and slab notes, open repository PRs for Wilson and Maxwell (no match), and literature queries for weak-coupling pure lattice scaling and smeared Maxwell limits. No external scaling theorem is used.
