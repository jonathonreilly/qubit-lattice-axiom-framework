# AM304. Absolute summation for signed Wilson readings of growing rank

30 December 2026 UTC. Working deduction on [JS261 §§1–2](surface261.md), with [finite controls](critic304.py). Same-family work, no independent verification. Take the same unselected isotropic pure Wilson SU(2) law, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Use stationary time on periodic spatial cubes with both spatial half weights, temporal integrations and each transfer's own Perron divisor, then a local spatial limit at fixed cutoff. Assume [MT200 §§1–2](match200.md)'s axial and swap symmetries, positivities and cones on that same limit. Use JS261's bounded ordinary heat input $\log\operatorname{Tr}R_{2M}^M=O(1)$ at the same coupling, $M/m\to A\in(0,\infty)$ for inverse spacing $m\to\infty$.

## 1. The tail of a thick box

Use $r=r_m\to\infty$ real gauge-invariant readings of a joint box, orthonormal in **raw** second norm. Include all endpoints in the lattice widths $w_i$, with $w_i/m\to b_i<\infty$ for $i=0,1,2,3$. Put the near time face at zero. Let $\mu$ be any weak limit on $[0,\infty]$ of their average reflected energy measure for $E=-m\log R$, with transfer-null mass at infinity. Then
$$
 \boxed{\displaystyle
 \int E^{-4}\,d\mu\ \le\
 \frac{2 b_0 b_1 b_2 b_3}{\pi^3(6-16/e)} .}                         \tag{1}
$$
The integrand is infinite at zero and zero at infinity. This includes arbitrary signs and arbitrary rare records. JS261 (7) treats disjoint nonnegative readings at low energy. A common spatial order in JS261 (6) need not justify (1).

## 2. Moving one endpoint around the other two

Write $z=(f_i)_{i\le r}/\sqrt r$, $F=|z|$, $v=z/F$ or zero at zero. Take the common projection $P$ of JS261 §2, also discarding heavy eigenspaces for the time-reflected reading in every normal. This costs at most $8\sqrt r$ dimensions by the same trace argument. Put $s=Pv$, so $E|z-Fs|^2\le8/\sqrt r$. Use copies in either time orientation. For three copies $i,j,k$ consider
$$
 T(i,j,k)=E_{\rm law}\, F_iF_k(s_i\cdot s_j)^2(s_j\cdot s_k)^2 .       \tag{2}
$$
If $j$ lies strictly between the others in one coordinate with positive physical gaps, JS261 (3) gives $T=o(1)$. Only the middle insertion needs the compact reference estimate. The ends $F s^{\otimes2}$ can have either orientation since their raw vector second norms are at most one.

Consider a fixed finite grid of boxes whose projected intervals in each coordinate are identical or separated by a positive physical gap, with positions converging in physical units. Use distinct grid cells. Then (2) tends to zero for **every choice of the middle index**. Fix $j$. Along a coordinate distinguishing $i,k$, at least one of them, say $k$, is a strict extreme relative to both others. Hold $i,j$ fixed. Translate $k$ by a physical vector $y$ rounded to the lattice. On any open half-space of translations where $k$ is strictly beyond both fixed boxes along one signed axis, every subsequence has a further subsequence on which (2) converges locally uniformly to a real analytic function of $y$.

Indeed use that axis for time. The two marks across the gap are
$$
 F_i(s_i\cdot s_j)^2 s_j^{\otimes2},\qquad F_k s_k^{\otimes2}.
$$
Their raw vector second norms are at most one even though their common auxiliary dimension grows. Reflect the first for the pairing. The joint spectral theorem gives an integral of $e^{-a_m E+i p\cdot u_m}$ against a complex measure of variation at most one by spectral Cauchy. Here $a_m$ is the positive physical gap, $u_m$ the tangential displacement, and $p$ are principal tangential angles times $m$. The measures can be fixed over each half-space by anchoring the marks on their facing planes. The gap tends to an affine function $a(y)>0$ and displacement to an affine $u(y)$, locally uniformly. By MT200, $|\sin(p_l/(2m))|\le\sinh(E/(2m))$, giving tight momenta on bounded energy sets and $|p_l|\le E$ in the finite-energy limit. Extract vague convergence there, dropping the tail above $L$ at cost $e^{-L\inf a/2}$ on any compact subregion for large $m$. The resulting integral is locally analytic by the exponential gap and limiting cone. This also proves local uniform convergence despite rounding.

Extract simultaneously for all eight exterior half-spaces. Their limits agree on overlaps since they evaluate the same translated fields. Their union is connected since half-spaces on different axes intersect. In a coordinate separating $i,j$, place $k$ strictly beyond $j$ opposite $i$. This gives an open subset where the limiting function vanishes by the ordered case of (2). Real analytic uniqueness propagates the zero throughout the union, including the original position. Every subsequence gives the same zero. The argument uses a second axis to pass around a box. There is no continuation across overlapping supports.

## 3. A matching and an absolute pair sum

On any such fixed grid of $N$ copies,
$$
             \limsup_m\sum_{i<k} E_{\rm law}|z_i\cdot z_k|\le N/2 .   \tag{3}
$$
First replace $z_i$ by $F_i s_i$ at vanishing cost. For $F_*=\max_i F_i>0$ keep vertices with $F_i\ge\eta F_*$ and join them when $|s_i\cdot s_k|>\eta$. A vertex with two neighbors costs at least $\eta^6 F_*^2$ in the integrand of (2) for that triple. Thus the expectation of $F_*^2$ on the union of these exceptions is $o(1)$ at fixed $\eta,N$. Otherwise the graph is a matching, and the retained edge sum is at most $\sum_i F_i^2/2$. All omitted pairs cost at most $N^2\eta F_*^2$. Use $E F_*^2\le N$ and send $\eta$ to zero.

Take strides $h_l>b_l$ in space and $h_0>2b_0$ in time. In every temporal period place a reversed box ending at its start and a forward box starting $\delta$ after it, $0<\delta<h_0-2b_0$. Round strides once, then take integer multiples. These two orientations on the same spatial grid satisfy §2. Extract a joint finite-energy limit $\widehat\mu$ with momenta as above for the averaged diagonal spectral measures. For $n$ consecutive periods and $n$ sites in each spatial direction there are $2n^4$ boxes. Keep only reversed-to-forward pairs with forward period later or equal. Divide (3) by $n^4$, take the cutoff limit first, then $n\to\infty$. Each fixed relative offset occurs with multiplicity asymptotic to $n^4$. Hence
$$
 \sum_{r'\ge0,\ x\in\mathbb Z^3}
 \left|\int e^{-(r'h_0+\delta)E+i\sum_l h_l x_l p_l}
                    d\widehat\mu\right|\le1 .                       \tag{4}
$$
Only finite lists are needed before exhausting the grid. The strictly positive delay removes any escaping energy.

## 4. Different momentum windows at every delay

For $r'\ge0$ and $t\in(r'h_0,(r'+1)h_0)$, periodize the function
$$
        \frac{\pi^3t^3}{h_1h_2h_3}
           \prod_{l=1}^3\mathbf1_{\{|\theta_l|<h_l/t\}}
$$
by adding all translates through $2\pi\mathbb Z^3$. Its probability Haar integral equals one, so every Fourier coefficient has modulus at most one. At each lag in (4) use its product Fejér means evaluated at $\theta_l=h_l p_l$, averaged in $t$ with $dt/h_0$. These are nonnegative polynomials with coefficients bounded by one. The total integrated spectral pairing is therefore at most one. By Fatou and the interior lower at $tE<1$ from the cone, it dominates in the limit
$$
 \frac{\pi^3}{\prod_{i=0}^3 h_i}
 \int e^{-\delta E}\int_0^{1/E} t^3 e^{-tE}\,dt\,d\mu(E).
$$
Indeed $r'h_0\le t$, and the central copy alone gives the interior lower even where other translates have jumps. This excludes any zero atom. The inner integral is $(6-16/e)E^{-4}$. Send $\delta\downarrow0$, $h_0\downarrow2b_0$, $h_l\downarrow b_l$ for $l>0$. This proves (1).

**Discrimination.** A dyadic law with weights proportional to $2^{-4j}$ at $E_j=2^{-j}$, $j\ge1$, meets a weak fourth-power bound but fails (1) at any positive overall mass. Weights proportional to $2^{-5j}$ can meet (1) at small mass, putting the remainder at infinity. Truncating this second list gives a gapped counterpart. These are controls on (1) alone. A fixed hidden zero or slow bit disappears from a growing-rank average. No vacuum selection, finite-rank exclusion or interacting identification follows. For each fixed limiting measure its return is $o(a^{-4})$ as delay $a\to\infty$ by dominated convergence. This last little-oh has no asserted uniformity over measures.

**Decision.** To exclude a thick-box tail, test the remaining isolated pair in (3). The heat premise on [UV235](outside235.md), uniform compactness at positive thickness, total interacting matching and the physical edge remain open.

**Comparison.** Compared [RR260](row260.md), [CO260](obstruction260.md), [PB210b](bands210b.md), [RA252](rare252.md) and JS261. Edward Witten, [Notes on Some Entanglement Properties of Quantum Field Theory, §2.2, (2.5)–(2.8)](https://arxiv.org/pdf/1803.04993#page=7), propagates vanishing by moving one field with positive-energy analyticity. Here only a Euclidean gap and spectral cones on overlapping exterior regions are used. No Minkowski cyclicity is imported. Ramon van Handel, [Theorem 4.2, Corollary 4.9 and §4.4](https://arxiv.org/pdf/0801.4366#page=32), passes conditional tail triviality using equivalence of conditional laws for a fixed model. That argument supplies no uniform estimate over the normalized rare records in CO260. Searches of main and open PRs for Wilson analytic continuation physical cone, signed inverse moment high rank and triple overlap matching gave no matching argument in returned material. The last PR search also returned the different subjects of #10124 and #10131. No priority claim.
