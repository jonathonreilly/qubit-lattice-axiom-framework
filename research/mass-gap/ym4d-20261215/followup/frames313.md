# LF313. A small degree budget for local Wilson traces, including rare families

31 December 2026 UTC. Same-family working argument with [algebra controls](frames313.py). Use [PS237 §1](polynomial237.md), [NT312 §§2–3](native312.md) and the [SH229 §§2–3](shell229.md) unselected volume-first construction for reflected consequences. Probability Haar, four-dimensional isotropic SU(2) Wilson cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $\beta=O(\log m)$ for inverse spacing $m$. For the local result any such DLR law suffices. No empirical input.

## 1. What has to match

Fix $\epsilon>0$, physical cube radius positive and fixed, lattice radius $r\asymp m$. There is a common list of $O_\epsilon(m^3)$ normalized fundamental traces, each on a walk of **bounded lattice length** $C_\epsilon$ in the collar $r-1\le\|x\|_\infty\le r+2$. For each raw second-norm unit gauge-invariant reading $F$ of the closed cube a common positive linear contraction in raw second and supremum norms gives a polynomial $YF$ on this list. It has total degree at most $m^{3+\epsilon}$, degree per trace at most $m^\epsilon$ and a representation of coefficient one-norm at most
$$
                               \exp(m^{3+\epsilon}).                 \tag{1}
$$
After placing the cube with a fixed positive physical buffer,
$$
                            \|[YF]-[F]\|\le O(m^{-1}).               \tag{2}
$$
The raw error is against the updated PS237 representative. This allows rare readings of unbounded supremum norm. Walks may be longer than eight and use an extra layer beyond PS237. The physical enlargement vanishes.

Thus all these polynomials suffice for the whole buffered completion. To compare with a second positive Gram, an entrywise discrepancy $o(e^{-2m^{3+\epsilon}})$ on all pairs of **individual bounded monomials** in the caps preserves the entire represented Gram to $o(1)$ by (1). This works for mixed box placements and the raw and reflected Grams when the corresponding entries are supplied. No inverse bound on a polynomial Gram is required. In a common Gram limit this gives an isometry onto the closed span of the represented families. It says nothing about extra directions of the second construction or about obtaining such accuracy.

## 2. Clear the center before choosing frames

By PS237 (1)–(2) at tolerance $1/m$ take $WF$ after division by $1+1/m$. It contracts raw norms, has degree $d=O(\log^2 m)$ in each quaternion link of the collar $C$ of radii $[r-1,r+1]$, and differs from its exact updated representative by $O(1/m)$ in raw second norm. Include in $C$ all cells of this closed cubical annulus. It retracts radially onto a three-sphere.

For any gauge-invariant such polynomial average first over vertex signs. In every surviving monomial the odd-use edges form a binary cycle. This is the boundary modulo two of a set of elementary squares of $C$, since its first homology vanishes. Each chosen face $p$ occurs just once. At a fixed corner write its quaternion as $(a_p,b_p)$. Insert
$$
                           1=a_p^2+\sum_{i=1}^3 b_{p,i}^2
$$
for each chosen $p$. In each summand keep one coordinate of each square as a new variable and expand its twin in link coordinates. All residual link degrees are even and at most $d+6$. This works also at $a_p=0$.

Each quadratic product of components of a unit quaternion $(a,b)$ is affine in the entries of its rotation
$$
 R=(a^2-|b|^2)I+2bb^t+2a[b]_\times.
$$
Indeed $4a^2=1+\operatorname{Tr}R$, the skew part gives $ab$, the symmetric part gives $bb^t$. Thus only the rotations $R_e$, the $a_p$ and the vectors $b_p$ remain. There are $O(d+1)$ vector indices per vertex in any term, counting one at each end of a rotation. A torus with a nonbounding odd-use cycle would invalidate this step.

## 3. A common scalar factor

For each vertex $x$ in $C$ use $J$ frames as in NT312, each the vector columns of the three plaquettes at the base of a unit cube, transported to $x$ by a common handle. Place the $J$ cubes disjointly on a single three-face of the outer shell of radius $r+2$. They can lie within graph distance $O(1+J^{1/3})$ of $x$. Move a maximal coordinate outwards, then use three inward-pointing tangent signs and a grid of pitch two. Handle paths stay in the enlarged collar. Between different vertices reuse is harmless. Write $B_{xj}$ for a frame, $G_{xj}=B_{xj}^tB_{xj}$ and $D_x=J^{-1}\sum_j\det G_{xj}\in[0,1]$. The identity
$$
                 D_x I=J^{-1}\sum_j B_{xj}\operatorname{adj}(G_{xj}) B_{xj}^t    \tag{3}
$$
holds even at deficient rank, by continuity.

Record singles, pairs and ordered triples of frame loops at each vertex, the plaquette singles and pairs with the frames at their bases, and edge traces between endpoint frames as in NT312. This costs $O(J^3)$ readings per vertex with lengths $O(1+J^{1/3})$. They give all frame dot and triple products, $B_{xj}^tb_p$ and $B_{xj}^tR_e B_{yk}$ at bounded polynomial cost by quaternion multiplication.

Choose $L=O(d+1)$ at least the maximum number of vector indices at any vertex. Multiply the polynomial by $\prod_x D_x^L$. Insert (3) on every vector index and keep unused powers as scalars. The inner contractions just listed are recorded. To dispose of the remaining free components of the frame vectors, average over vertex gauges, preserving the original invariant and every recorded scalar.

The first two rows $u,v$ of a Haar rotation are a uniform unit vector and, conditionally, a uniform unit vector perpendicular to it. The third row is $u\times v$. Replace a third component on $b$ by $v\cdot(b\times u)$. Average the resulting products of linear forms in $v$ by pair contractions with $I-uu^t$, then those in $u$ with $I$. This sphere rule follows by polarizing the even powers of one linear form, proportional by rotation invariance to powers of its squared length, and odd moments vanish. Expansion gives only dot products and oriented triples of the original columns by $(a\times b)\cdot(c\times d)=(a\cdot c)(b\cdot d)-(a\cdot d)(b\cdot c)$. Thus the result is polynomial in the recorded traces of degree $O(L)$ per vertex. No inverse is taken.

## 4. Uniform cost and a positive cutoff

Put $\eta=\min(\epsilon/3,1/2)$, $h=m^{-\eta}$, and fix $J>24/\eta$. Given every link except those on the outer shell, for every $x$,
$$
           \Pr(D_x<h\mid\text{off outer shell})
                    \le [C(1+\beta)^{9/2}\sqrt{Jh}]^J .             \tag{4}
$$
Indeed each cube has three private links, one per square. The handles disappear from each determinant. The uniform one-link bound in NT312 §3 applied successively dominates these $3J$ links by the corresponding multiple of product Haar. Under Haar the three plaquettes are independent after fixing their other links. For independent vector parts $b,u,v$, the probability that $|\det(b,u,v)|<s$ is at most $Cs$. Use the bounded one-coordinate density for $v$ and integrate $|b\times u|^{-1}$, finite by the two-coordinate disk density and the three-dimensional pole cap estimate of [LS312 §3](eight312.md). All $J$ determinants must be below $\sqrt{Jh}$ in absolute value. A union over vertices in (4) costs $o(m^{-4})$.

For $N=\lceil C (L+\log m)/h\rceil$ let $p(t)=\Pr(\mathrm{Bin}(N,t)\ge L)$ on $[0,1]$. It contains $t^L$ as a polynomial factor, lies in $[0,1]$ and for $t\ge h$ has $1-p(t)\le 2^L(1-t/2)^N\le m^{-6}$ for large absolute $C$. Set
$$
                          Y F=W F\prod_x p(D_x).
$$
By §3 cancellation of the polynomial factors is exact. The multiplier is a contraction and positive. It differs from one by $O(m^{-3})$ outside the bad set. Since $WF$ uses no outer-shell links, (4) gives $\|YF-WF\|_2=O(m^{-2})\|WF\|_2$. This relative bound holds simultaneously for **every** old collar polynomial of the prescribed link degree. The reflected statement follows from PS237 (4) and reflection Cauchy. Degree per vertex is $O(N+L)$. Even identifying identical traces costs only a fixed factor by bounded walk length and local incidence, omitting constant walks.

For (1), use the sum of absolute monomial coefficients, submultiplicative under products. In PS237 (3) each local replacement has coefficient sum at most $\exp(O(\log^2 m))$. The numerator Taylor series has absolute sum $e^{O(\beta)}$ after substituting the bounded-size staple, and the reciprocal polynomial has bounded Laurent coefficients and Chebyshev coefficient cost at most $3^k$ at degree $k$ by the recurrence. Even powers use the fixed-size polynomial $|A|^2/36$. In the integration over new shell links each monomial has modulus at most one. The old conditional mean has first norm against product Haar at most $e^{O(\beta m^3)}$ by varying the shell links in the DLR density. Therefore the initial log coefficient cost is $O(m^3\log^2 m)$. The parity expansion, (3) and the rotation averages add $O_\epsilon(m^3 L\log(2+L))$ by bounded local substitutions and at most $(C L)^{C L}$ contractions per vertex. Finally $p(t)/t^L$ costs $e^{O(N)}$ by binomial expansion, also after substituting the fixed-size $D_x$. These estimates prove (1), with room in the exponent.

**Controls and decision.** A visible sign of energy $\mu$ retains the SH229 rate $\mu$, including zero. The massless return $(1+K^2)^{-2}$ retains zero rate. An invisible independent sign violates the generating premise. To see why entry accuracy matters, the positive Grams $I$ and $I+\mathbf1\mathbf1^t/n$ differ by $1/n$ per entry but by one on the normalized sum. Keep the whole degree-capped list in the true metric. No interaction, prescribed field identification, simple vacuum or physical lower bound follows.

**Comparison.** The shell filling, polynomial sweep and trace reconstruction use the indicated PS237, NT312 and LS312 arguments. Compare N. J. Watson, [Solution of the SU(2) Mandelstam Constraints, (16)–(18)](https://arxiv.org/pdf/hep-th/9311126#page=5), for the orientation ambiguity. Here the cutoff removes singular frames without a lower bound on a field Gram. Main and open-PR queries for Wilson center parity, SU(2) trace frame, Mandelstam local polynomial and Wilson loop local frame returned no matches. No independent verification or priority claim.
