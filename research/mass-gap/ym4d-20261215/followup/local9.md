# Uniform comparison on local regions and a vacuum Hilbert space

OpenAI Codex lead, 15 December 2026. This extends [neutral8](neutral8.md) under [the short neutral seed](joint9.md). We allow arbitrary **bounded** functions of the links in a box, even changing with the cutoff. No matched moment returns, detector assumption, train law, or charged gap enter the finite estimate. The seed remains hypothetical. The construction below gives a possibly trivial subsequential space for local bounded observables only.

## Total variation on a growing region

Use the same coupling and $n,u$ as (J9.1), and the ordinary periodic $L^4$ lattice. Let $\mathbb P$ be its law and $\mathbb V$ the infinite-time stationary Perron process on the **same spatial torus**. For a time slab of $w$ steps the latter law is obtained by putting the Perron vector at both ends of the marked, top-normalized slab. The two boundary half weights, product Haar and the unmodified Wilson interior define this probability consistently under extension by the eigenvector equation.

Take a rectangular region supported in this slab, translatable strictly into the intersection of two open positive spatial half-tori for perpendicular site reflections. Require each spatial interval contractible, with all link endpoints included. For $L\ge32(w+n)$ we get
$$
 \sup_{\|F\|_\infty\le1}
 \big|\mathbb P F-\mathbb V F\big|
       \le C\sqrt{(w+n)/L} .                                      \tag{L9.1}
$$
The supremum is over functions of **all** the links in the region, including temporal links. Thus half of the bound suffices for total variation in the supremum-over-events convention. The spatial dimensions can be fixed fractions of $L$ subject to the stated geometry. No cardinality factor enters. Gauge averaging a function first preserves its support, bound and both expectations. It then commutes as an insertion with every center flip, since each flip extended through the slab is a vertex gauge on the region. The Perron state is invariant by positivity and simplicity.

Use $R$ on this spatial torus, $P=|\Omega\rangle\langle\Omega|$, $Q=\Pi-P$. From the proof of (J9.2), for all integer $s\ge L/2$,
$$
        \|QR^s\|_1\le e^{-s/n},\qquad
        \|QR^b\|\le e^{-b/n}\quad(b\ge0).
$$
For the first inequality choose the largest $T=8^j n\le L/2$, so $T\le L\le16T\le AT$. Power $\theta(T;L^3)\le e^{-T/n}$. For any bounded insertion $B$ of slab width $w$ its kernel satisfies $|A_B|\le\|B\|_\infty R^w$ entrywise, hence $\|A_B\|\le\|B\|_\infty$ by testing on absolute values. For width zero use multiplication. The same estimate holds for products grouped in one slot.

Put $D=w+n$, $K=\lfloor L/(4D)\rfloor$, $Y=F-\mathbb V F$, and average $Y$ at offsets $jD$, $0\le j<K$, obtaining $H$. With $J_i$ the two reflected conjugations, apply the finite twist inequality (Q8.2) to $H$. The proof only needs the stated spatial supports and a time seam outside the marks. Thus
$$
 |\mathbb P F-\mathbb V F|^4\le
       8 N(H(J_1H)(J_2H)(J_1J_2H)).
$$
Here $N$ is the neutral numerator divided by the **ordinary** normalized trace $M\ge1$. All four single images are centered for $\mathbb V$ by the spatial symmetries of the Perron process. They have norm at most two.

Expand the four averages. For one assignment of the four labels to slots, combine equal slots and order the $d\le4$ occupied slots. The exterior gap has at least $L/2$ steps. In the neutral trace replacing that power by $P$ costs at most $16e^{-L/(2n)}$ by the trace norm estimate, independently of the assignments. Between consecutive occupied slots $j<k$ expand
$$
                 \Pi R^{(k-j)D-w}=P+QR^{(k-j)D-w}.
$$
A $P$ cuts the product into Perron expectations. A $Q$ joins the slots at cost at most $e^{-(k-j)}$. Every nonzero term has at most **two** connected groups, since a group containing just one original label has centered mean zero. This also handles coincident slots. For each fixed ordering with ties and choice of cuts, the sum of absolute bounds over slot positions is at most
$$
       16 K^2\max(1,\sum_{s\ge1}e^{-s})^3=16K^2.
$$
Choose one start per group freely and sum each internal spacing. There are at most $4!2^3$ orderings with ties by permuting labels and choosing breaks, and at most $2^3$ cut patterns. Divide by $K^4$. Since $L/(2n)\ge2K$, the exterior error also costs $O(K^{-2})$. Taking the fourth root proves (L9.1). This argument improves the simple collision estimate by centering **every** image and charging actual time gaps. In particular the comparison does not require independent time samples.

For two disjoint time slabs with free gap $b$, both contained in an eligible larger box, the Perron connected correlation of bounded gauge-invariant marks $F,G$ is bounded by
$$
             \|F\|_\infty\|G\|_\infty e^{-b/n} .                 \tag{L9.2}
$$
Indeed their kernels preserve the neutral space and the connected insertion uses $QR^b$. For unit bounds the periodic version costs at most three additional right sides of (L9.1) for the larger box. This does not assert total variation mixing of arbitrary joint events between the two slabs.

## A conditional construction without a vacuum axiom

Suppose the seed holds on a sequence with $a\to0$, $aL\to\infty$, $an\le R_0<\infty$, $R_0>0$. Consider any countable collection of uniformly bounded gauge-invariant lattice observables supported in fixed bounded physical boxes, with the unit. They may depend on the cutoff. Place positive-time words strictly inside the positive half-space, allowing products, linear combinations, time reflection with conjugation, and translations by fixed rational physical times with lattice rounding. Use exact lattice reflections. Take the countable list of operations first, using rational complex coefficients. Diagonal subselection makes all their bounded expectations converge. By (L9.1) the Perron and periodic values have the same limits, even for the reflected products. Every fixed spatial box fits the comparison eventually.

Use the reflected inner product $\lim\mathbb P[(JF)G]$ on the positive-time words, quotient null vectors, complexify by continuity and complete. Explicitly, with time measured from the reflection plane, a positive word gives a vector $v_a=R_a^b A_F\Omega_a$ in the finite neutral space where $b$ is the free buffer in steps, $R_a$ the spatial transfer at the cutoff and $A_F$ comprises the rest of the word. The reflected Perron integral is precisely the Gram product of these vectors. In particular there is positivity, and the unit gives a vector $\Omega$ of norm one. Spatial gauges at boundary slices are already integrated. The physical buffer $ab$ is bounded below by a positive constant for each word. All marks of a word are shifted **together** when defining the time translation on words.

Forward translation by $s\ge0$ inserts $R_a^{\lfloor s/a\rfloor}$ on these vectors. For rational $s$ this defines a positive self-adjoint contraction on the completion, independent of null representatives. Rounding errors in composing two translations disappear because, for $0\le x\le1$ and integers $b,k\ge0$,
$$
      x^b(1-x^k)\le k/(b+1).
$$
Use $1-x^k\le k(1-x)$ and the geometric sum. This also proves strong continuity at zero on the dense word span, since $k=\lfloor s/a\rfloor$ and the initial buffer is positive. Contractivity gives a strongly continuous extension to real times. The semigroup has a nonnegative self-adjoint generator $H$. For example its time-one operator has zero kernel by taking successive positive roots and strong continuity. Its spectral negative logarithm then generates the same rational powers by uniqueness of positive roots, hence the entire semigroup.

For every finite linear combination orthogonal to $\Omega$, the finite vectors have Perron coefficients tending to zero. The neutral operator bound gives
$$
                 \|e^{-sH}v\|\le e^{-s/R_0}\|v\|
                   \quad(v\perp\Omega).
$$
To pass to all such vectors subtract the scalar projection onto the unit on the dense span and use continuity. Thus the zero eigenspace in **this constructed space** is exactly one-dimensional, and the entire complement has spectrum in $[1/R_0,\infty)$. This includes sectors generated by products of the chosen words. There is no assumption that a stress tensor sees every excitation.

Nontriviality requires a positive limiting centered reflected norm. A useful sufficient test requiring no identification of fields is a pair of uniformly bounded local observables in fixed opposite time boxes with positive lower limit of the absolute connected correlation. Reflect the negative-time one into the generating set. Cauchy–Schwarz gives a nonzero centered vector. Conversely if every centered reflected norm vanishes for the positive words, this construction gives only the vacuum. A family consisting of the unit alone illustrates why a spectral lower bound need not have a physical upper witness.

## Scope

This is a time reconstruction on chosen subsequential local data. It does not establish the seed, give a nonzero witness along the physical trajectory, or identify the data with the intended Yang–Mills fields. It does not prove Euclidean rotation symmetry, spatial continuity for arbitrary cutoff-dependent marks, the continuum axioms or density in a separately given physical theory. The earlier detector route with its own hypotheses remains available. Bounded probes cannot automatically be replaced by unbounded renormalized point fields. Test a nontrivial reflected norm using physical-size bounded loop or smeared observables and separately control the seed. A sparse set of individually stable lattice probes need not capture a massless mode, as [curl9](curl9.md) demonstrates.

The [diagnostic](local9.py) checks the slot count, a finite product chain with three center bits and the buffer inequality. No historical result on transfer total variation is assumed. The search included open repo PRs on Wilson vacuum total variation, the pinned discussion of cyclicity and detector identification, and the finite neutral comparison above.
