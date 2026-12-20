# OS104. Independent placements on every spatial side

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof on the supplied ordinary isotropic Wilson SU(2) model, no empirical input or independent review. Extension of [OF104](flags104.md) and [OW104](tensor104.md). The $b^5$ exponent in [WG56](wallgauge56.md) is unchanged.

## 1. A translated partition

Use all the hypotheses of OF104 except $b\mid n$. Take $2\le b\le\sqrt n$, $k=\lfloor n/b\rfloor$, $q=n-kb$ and now $K=k^3$. Lift one spatial period to $[0,n]^3$ with opposite faces identified. In each direction keep the $k$ intervals of length $b$ starting at $0,b,\ldots,(k-1)b$. The unused end has length $q<b$. In each of the $K$ product cubes leave unobserved just the usual SW56 interior links swept through the strip, before any flags. Observe **every other link** in the strip including the ends of the unused region. Thus unobserved temporal links are over strict interior vertices. An unobserved spatial edge has its two transverse coordinates strictly interior to that cube, with its longitudinal unit interval in the cube. Exactly the same rule is used at the outer and inner spatial rows.

Each plaquette involving any unobserved variable is contained in its corresponding closed box swept in time and uses unobserved variables from just that box. Indeed a temporal face over a strict vertex projects to an edge of the cube. For a spatial face meeting an unobserved edge its other varying coordinate can change by one in either direction from a strict integer coordinate without leaving the cube. An unobserved variable in that face belongs to the same box since none lies on a common boundary. All closed boxes embed since $n\ge2b$. Shared spatial test faces still arise only between face neighbors. Consequently SW56's conditional kernels, WG56's reference test and OF104's packing and simultaneous estimate (1) apply verbatim. The extra recorded region changes only the exterior and the wall-only factors. In particular the number of boxes in the norm estimate is exactly $k^3$.

The unobserved counts per spatial row and per temporal layer before flags are $3K b(b-1)^2$ and $K(b-1)^3$. Hence a specified spatial edge is always on the initial record for a fraction
$$
 d_x=1-(kb/n)^3(1-1/b)^2\le 3q/n+2/b\le5/b
$$
of uniform translations. The corresponding temporal fraction is
$d_t=1-(kb/n)^3(1-1/b)^3\le6/b$.
Here the translation is of the whole partition. Thus the initial wall link count is
$$
 m=3n^3(L+1)d_x+n^3 L d_t\le21n^3(L+1)/b .
$$

## 2. A single test with private origins

Take two **independent** uniform spatial translations, one for each strip, independent of the path. Include the translation in each corresponding record, even on overflow. Apply the OF104 flag, cap and quantization rule in each translated partition. Denote the two finite lists by $A,A'$ and their centered maximal correlation by $\rho$. With the new $K,m$ and all the other definitions of OF104,
$$
 \rho\le r^{j-2L},\qquad
 r^j\le\rho+2t_*+3p_* .                                                \tag{1}
$$
Indeed, conditioned on the first origin the replacement of a past test in its pairing with any future test costs at most $p_*$ before quantization, by OF104. The origin is independent of both external tests. Average this estimate and use the corresponding conditional-mean projection on the record **including** its origin, zeroed on overflow. Its norm is at most one and its mean for a centered unit test has modulus at most $\sqrt{p_*}$. The other independent origin permits the second replacement after the first. The cell calculation conditions on the origin and has the same constants. Conversely conditioning on the two inner rows leaves private, conditionally independent exterior observations and gives the first inequality by the actual transfer. Reflection pairs the same conditional function, including the independent origin average on each side, so the joint table is symmetric positive semidefinite and OW104 (4) applies. Sharing one origin between the two recorded lists would give maximal correlation one from the shared index alone. The extra table size factor is at most $n^3$ per record. The ordered counts and positions from OF104 are still paid.

For every specified link $e$ of the strip and unit past and future tests $F,H$ outside it, including the end rows as in OW104 §2,
$$
 E[|FH|\,\mathbf1_{\{e\text{ recorded}\}}]\le 6/b+\alpha.            \tag{2}
$$
For fixed origin either it was a wall link or it needs a one flag at its unique box. Use OF104 (1) on that singleton and average. More strongly, repeat the **same strip on the same underlying history** $a\ge1$ times with fresh origins and flags. Put $z=1-e^{-2\omega-\eta}$. Then
$$
 E[|FH|\,\mathbf1_{\{e\text{ recorded in every copy}\}}]
 \le (6/b+z)^a+a e^{-L}.                                             \tag{3}
$$
For each fixed list of origins charge any bad box that could be needed for this link by the single-box bound (3) of OW104, unioned over at most $a$ boxes. Outside this union each nonwall occurrence costs at most $z$ independently in the private coins conditional on the path. Average the resulting product over the independent origins. This does not give a power of the bad-wall probability. Nor does (2) extend without proof to tests depending on the inside of the strip.

## 3. Simultaneous agreement on a rare event

For the same event $C$ on either list write $p=\Pr(A\in C)\in(0,1/2]$, $\phi=\Pr(A\in C,A'\notin C)/p$. Let $f$ and $f'$ be the corresponding conditional probabilities given the **entire** underlying path before either origin and coin set is drawn. Then
$$
 2p\phi=E(f-f')^2+2E f(1-f).                                        \tag{4}
$$
This is the mean squared difference of the two indicators decomposed conditionally, using independence of both origin and coin sets and time reflection. Hence two fresh copies on the same first strip disagree with probability at most $2p\phi$. More quantitatively, conditional on one original success, the probability of losing that success in any of $a-1$ new private readings of that strip or the second strip is at most $a\phi$, by a union bound and (4). The cost stays relative to the original mass however rare the cut is. This agreement statement does not make the Wilson paths independent.

For $n,j\to\infty$ with $\log(2+\beta)=O(\log j)$ choose $b=\lfloor\min(\sqrt n,(\log j)^{1/6})\rfloor$ eventually, and $L,\eta,d$ as in OF104 §3. No divisor or relative-growth assumption remains. At $aj\to D_0>0$ with $a$ now the lattice spacing, (1) gives the full normalized fixed-duration test after any wait. If $r^j\to1$ then OW104 (4) gives cuts with $\phi\to0$. These cuts must agree as in (4) here even if the number of repeated readings tends to infinity with product of that number and $\phi$ tending to zero. Conversely such cuts force $r^j\to1$ by the other direction of OW104 (4) and (1). For example independently scattered readings of a redundant common bit can agree despite vanishing coordinate overlap. The estimates on a **single** coordinate in (2)–(3) alone do not preclude such encoding. A lower bound on the relative cost of disagreement exploiting the spatial Wilson law, nontrivial matching and full vacuum uniqueness are still open.

[Finite checks](offset104.py) enumerate the projected plaquettes across a remainder boundary, compute the conditional variance split on an asymmetric rare bit and contrast independent and shared origins. They do not verify a Wilson rate.
