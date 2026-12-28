# PS237. Wilson polynomials on a shell of thickness two lattice units

28 December 2026 UTC. Working argument on the supplied pure isotropic SU(2) Wilson law. No chosen phase or estimate of physical decay. The totality here is in the unselected buffered completion of [SH229 §§2–3](shell229.md). Matching that completion to any separately constructed fields is a further obligation.

## 1. The uniform replacement

Take probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per positive square, $\beta\ge0$, any infinite Wilson DLR law and a closed lattice cube $B_r$ of integer radius $r\ge2$. The local calculation works also on a torus where the enlarged cube embeds and all incident squares are ordinary. Write $S$ for its tangential surface links, $E=|S|\le C r^3$. Let $C_r$ consist of links in the squares incident to $S$. Both endpoints have distance in $[r-1,r+1]$ from the center in maximum norm.

For $0<\epsilon<1/4$ there is one linear map $f\mapsto W f$ taking gauge-invariant $L^2$ readings on $B_r$ to gauge-invariant polynomials of the quaternion coordinates on $C_r$. All outputs have degree in **each link** at most
$$
 d=C(1+\beta)\big[1+\beta+\log(r/\epsilon)\big].                  \tag{1}
$$
There is no restriction of total degree to $d$. The map uses just the Wilson specification. There is a positive reference map $S_*f$ on that collar, preserving the expectation and all pairings with exterior tests measurable on links outside the internal edge set of $B_r$ and with finite second norm. Exterior tests can be arbitrarily correlated with these links. For $1\le p\le\infty$ whenever $f\in L^p$,
$$
 |Wf-S_* f|\le\epsilon S_*|f|,\qquad
 \|S_* f\|_p\le\|f\|_p,\qquad
 \|W f\|_p\le(1+\epsilon)\|f\|_p.                                \tag{2}
$$
One may divide $W$ by $1+\epsilon$ for exact raw contraction at twice the error. Orthogonal centering after replacement preserves the second-norm error for centered inputs and contracts the second norm. It can cost another $\epsilon\|f\|_\infty$ in the uniform bound.

First integrate all links in the cube off $S$ with its own normalized Wilson filling given $S$, as in [SH229 (4)](shell229.md). Every square meeting such a link lies in the cube. This gives a reading $g$ of $S$. Then from the current field update each link of $S$ once in any fixed order by its exact single-link conditional. Read $g$ on the updated links and average over these draws. This is $S_* f$. Every step preserves the law, contracts every raw norm and preserves every stated exterior pairing by conditional expectation. These assertions do not use commutation of updates or any mixing. In particular $S_* f$ need not approximate $f$ in raw norm.

Write $v$ for the new value of one link and $A$ for the sum of six oriented unit staples, conjugating to use the Euclidean dot product. The count includes **both** directions for each other axis. With $a=6\beta$, $t=|A|/6$, and $u_0$ the scalar coordinate of a unit quaternion, the conditional density is
$$
 q(v;A)=e^{\beta v\cdot A}/Z(at),\qquad Z(z)=\int e^{zu_0}du .      \tag{3}
$$
This includes $A=0$. Put $\delta=\epsilon/(8E)$. There is a positive polynomial $q'$ with relative error at most $3\delta$ in (3) simultaneously for every $v,A$. For the numerator use Taylor at zero. Order $D$ costs at most $e^{2a}a^{D+1}/(D+1)!$ in relative error, at most $\delta$ for $D\ge C(1+a+\log(1/\delta))$, by the factorial bound. For $F(z)=1/Z(az)$ use the ellipse obtained from $z=(w+w^{-1})/2$, $|w|=\rho=1+1/[2(1+a)]$. On and inside it, $|a\Im z|\le1/2$ and
$$
 \Re Z(az)\ge\cos(1/2) Z(a\Re z)\ge1/2.
$$
The last step uses symmetry. The Laurent coefficients of $F((w+w^{-1})/2)$ at indices $\pm j$ have modulus at most $2\rho^{-j}$ for $j\ge0$ by the contour formula and inversion. Keeping both signs up to $D'$ gives an even real polynomial in $t$, since $w^j+w^{-j}=2T_j(t)$ and $F$ is even. The absolute error is at most $4\rho^{-D'}/(\rho-1)$. Since $F(t)\ge e^{-a}$ on the interval, $D'\ge C(1+a)(1+a+\log(1/\delta))$ suffices for relative error $\delta$. The even polynomial is a polynomial in $|A|^2/36$. Multiplication proves the claim including positivity. No unknown normalization remains in its evaluation.

In the integral for the sweep the new links $v_e$ have joint density
$$
 \prod_{e\in S} q(v_e;A_e(v_{<e},U_{>e},U_{S^c})).
$$
Replace each factor by $q'$ to define $Wf$ with the same final $g(v)$. Relative product error is at most $e^{3E\delta}-1\le\epsilon$, so (2) follows by positivity using $|g|\le E(|f|\mid S)$ and Jensen. The integrals of coefficients exist since the actual marginal on each finite set dominates a positive multiple of product Haar by the bounded incident action. A staple uses each old link at most once in a product, with inversion linear in quaternion coordinates. A given old link can occur only for updated links on one of its six incident squares, at most $6\cdot3=18$ factors. Integrating the newly sampled values as separate variables is essential to this count. Hence degree at most $18(D+D')$ suffices. The scalar argument and length in (3) are unchanged by simultaneous gauge transformation of old and new links. Change variables in the integrals to obtain gauge invariance. This proves (1)–(2).

### Fundamental traces

All polynomial replacements belong to the span of normalized fundamental Wilson traces on single closed walks in $C_r$, with at most $d+2$ traversals of any edge, counting both directions together. Include the empty walk. Only the norm of the resulting linear combination is bounded. The walks can self-intersect and can have length $O(r^3d)$.

Indeed expand a polynomial in matrix entries of the defining doublet, which linearly span the quaternion coordinates over the complex numbers. Average over the independent vertex gauges. Dual doublets identify with doublets by the invariant two-index alternating tensor $J$. At a vertex of odd degree there are no invariants by the central sign. At degree $2h$ the invariant dimension is the trace of the Haar projection
$$
 \int_{-1}^1 (2x)^{2h}\frac{2\sqrt{1-x^2}}\pi\,dx
      =\frac1{h+1}\binom{2h}h
$$
by the beta integral. This many independent invariant tensors are obtained by placing a copy of $J$ on each pair of a noncrossing pairing. Indeed their lexicographically first nonzero bit words put zero at each opening and one at each closing. They are distinct since a closing matches the last unmatched opening. The words are exactly the balanced words with no prefix having more closings, counted by $\binom{2h}h-\binom{2h}{h-1}$ by reflecting the first offending prefix. Thus these pairings span. Following the paired ends yields disjoint cycles of **occurrences** of links. Orient each cycle. Using $J^{-1}U^tJ=U^{-1}$ to reverse a factor gives its fundamental trace up to a sign from ordering the alternating tensors. The result is a product of traces with at most $d$ total occurrences of each edge.

The collar graph is connected since the cubical surface is connected and each added square meets it in a link. Choose a spanning tree, assign each cycle to one of its vertices and process the tree from leaves to root. At a vertex combine all traces there using
$\operatorname{Tr}X\operatorname{Tr}Y=\operatorname{Tr}(XY)+\operatorname{Tr}(XY^{-1})$
from the two-dimensional characteristic polynomial. Carry each resulting based walk up to its parent by conjugating along the tree edge. Work termwise in the linear combination. Each extra tree edge is traversed twice at most, since inversion and merging preserve occurrence counts. This proves the assertion after rescaling the traces. The use of one trace per summand does not permit testing the summands separately.

## 2. Totality and the cross Gram

Use [AP233 §1](pins233.md)'s unselected stationary spatial limit, both spatial half weights and integrated time links before each cylinder's own Perron division, and the positive-time completion of SH229 on one fixed free ultralimit. At inverse spacing $m$ take $\beta_m\asymp\log m$, $r=O(m)$, $\epsilon=m^{-1}$ eventually. Translate the cube so that the entire collar remains in the future with fixed positive physical buffer. For such a cube
$$
 [S_* f]=[f],\qquad \|[Wf]-[f]\|\le\epsilon\|f\|_{\rm raw}.           \tag{4}
$$
Indeed the reflection of every future test is exterior to the update and filling. The first equality follows by pairing with all these tests and the second by raw contraction. For centered $f$ use $Wf-EWf$ with the same bound. To handle a generator supported in a rectangular future box, enclose it in a cube of fixed physical size beginning at its earliest time and extending forward, leaving the buffer. Apply the construction to **the whole word**, including overlapping factors, when that word has the required raw norm. Products of separately replaced factors need not represent the original word.

Consequently the full buffered space is generated by sequences of these collar polynomials with per-link degree $O(\log^2 m)$, $O(m^3)$ links and uniformly bounded raw second norm, constants allowed to depend on the family. The invariant and every positive spectral projection agree on these representatives in the common completion. Translation of a representative translates its support and leaves the degree bound intact. All fixed-time Grams pass by Cauchy. This is an unselected totality statement with moving coefficients and growing bases. For example there are at most $\binom{d+4}4^{O(r^3)}$ monomials before imposing gauge invariance. It does not give a fixed countable total set or a bound on coefficients in a poorly conditioned basis.

For [UV235 (5)–(6)](outside235.md) retain the identical trajectory, hypotheses, markings and normalizations. At any sufficiently large **fixed** $j$, let $V$ be the $p=j^3$ column map, and take a basis of gauge-invariant collar polynomials at each of their respective boxes including the constants. Center them, and let $W_0$ be the column map of the resulting reflected states at cutoff. Drop null directions only by orthogonal projection. For $P$ the band projection at this cutoff and $G=W_0^*W_0$ one has
$$
 \sigma_{\min}(G^{\dagger/2}W_0^* P V)
 \ge \frac{\lambda_{\min}(V^* P V)}{\|V\|}
                 -\sqrt p\,B_j\epsilon.                            \tag{5}
$$
Indeed the left is the least gain on the $p$ input coordinates of $\Pi_{W_0}PV$ by polar decomposition. Each column of $V$ lies within $B_j\epsilon$ of this span by (4), so $\|(1-\Pi_{W_0})V\|\le\sqrt p B_j\epsilon$. Apply $V^*$ to the projected output and use $\|PV\|\le\|V\|$. Thus on the UV235 inputs the lower is positive uniformly in sufficiently fine cutoffs for $I=[1,2]$ in units $\ell_j H$, and at least $c/j$ for any interval of length $1/j$ inside it. Here $V$ uses the infinite spatial law at each cutoff. Its (5) moment estimates in UV235 precede extraction by the finite-list comparison there, so the interval argument of UV235 (6) applies at each such cutoff as well. For the limiting projection, (4) gives the same spanning conclusion directly and avoids taking discontinuous projections through a limit. A common ordinary subsequence for UV235's words remains valid for their explicit representatives by (4). The whole moving basis need not have ordinary limiting Grams.

For the overlap alone one may instead set $W_0$ equal to the $p$ explicitly replaced centered columns. By (4), $\|W_0-V\|\le\sqrt p B_j\epsilon$, so (5) still holds. Their Gram has spectrum in $[1/2,2]$ eventually by UV235 (5) at zero lag. This alternative uses the marked functions in the coefficients of the traces. It does not identify a separately prescribed family.

## 3. Static and nonstatic tests

For [AP233 (3)](pins233.md) compare the original radius-$r$ suprema to those on $C_r$ with the degree (1), same centers, same translated pins at radius $2r$ and same reflection. Use the **true** collar marginal and filling predictions, with the lag now $n-2$ between the enlarged near faces. For $r$ sufficiently large the collar is strictly inside the pin surfaces. For a raw unit $f$, conditional prediction onto those pins is unchanged by $S_*$, by the exterior pairing identity. Each such prediction changes by at most $\epsilon$ in second norm under $W$, by (2). This holds on every translate and for their common average, including the remote option. Apply (4) with the plane halfway across the gap. A quadratic form on unit inputs costs at most $2\epsilon+\epsilon^2$ before rescaling, by Cauchy. The same bound holds for the squared norm of a pin prediction. Gauge averaging can precede replacement since it preserves the inner predictions and the reflected pairings on separated boxes and contracts the norm. After centering and division by $1+\epsilon$, both original suprema are therefore bounded by the corresponding polynomial suprema plus $O(\epsilon)$. The latter are at most the enlarged full-box suprema with those pins and lag. This comparison need not be equality at a fixed $K$.

The proof of AP233 (1) for these enlarged suprema still uses only the radius-$2r$ support of predictions and the disjoint pitch. The zero projection is unchanged by exterior conditioning, and the time lag divided by $m$ still tends to $K^2$. Thus its upper implications for a simple vacuum and for the edge off the entire kernel hold with the identical proof and constants up to enlargement of the bounded physical box. The original lower implications pass by the preceding comparison. In particular the dichotomy and rate (4) of AP233 hold with the polynomial suprema in the prescribed order, $m\to\omega$ first at fixed $K$, then $K\to\infty$. A positive original signal of arbitrarily small fixed weight costs no inverse weight in (2). No claim of relative accuracy on a vanishing cutoff signal.

### Optional smaller list, the same for every DLR law

The following refinement uses [SH229 (3a)–(3b)](shell229.md) with its heat input, $\beta\ge2$. It applies to a mark supported in $B_r$ when a larger surrounding cube fits with positive buffer. Fix $0<c\le1$ and set $b=\lfloor r^{14/17}\rfloor$, $L=\lfloor cr/b\rfloor$, $R=r+1+Lb$, taking $r$ large at fixed $c$. There is one list of $M$ gauge-invariant polynomial readings on $C_R$ as in (1), determined by the finite Wilson specification alone, with
$
 \log(1+M)\le C_c\beta r^{48/17}
                   +\frac{2}{L}\log(1/\epsilon).                     \tag{6}
$
Every $f$ as in §1 has a linear combination $Vf$ of those readings with
$
 \|Vf-S_{*,R} f\|_{p}\le 2\epsilon\|f\|_{p},
                    \qquad 1\le p\le\infty,
$
simultaneously in all the actual laws where the right hand side is finite. Here $f$ is viewed inside $B_R$ for the definition of $S_{*,R}$. No claim that each list element is one trace.

Write $x,y$ for the two tangential surfaces at $r+1,R$. First fill to get $g(x)$ on the former, then condition $x$ on $y$. The resulting operator $K$ from functions of $x$ to functions of $y$ is the **same for every exterior**, using the normalized filling of $B_R$ with $y$ fixed. Regard it as an operator between product Haar spaces. Its singular numbers obey
$
 \log\sum_i s_i(K)^{2/L}\le C_c\beta r^{48/17}.                    \tag{7}
$
Indeed in actual marginal norms SH229's proof uses $L$ consecutive annuli, half actions at intermediate ends and (3b) for every factor. Replacing $\lfloor r/b\rfloor$ by the displayed $L$ leaves the contribution from (3b) unchanged up to absolute constants. Only the two endpoint costs $O(\beta r^3/L)$ change by a factor depending on $c$. To switch to Haar, both surface marginal densities and reciprocals are bounded by $\exp(C\beta r^3)$ by conditioning on all links off each surface and counting incident plaquettes. Hence the singular numbers change by a factor at most $\exp(C\beta r^3)$ by the two norm equivalences and the approximation characterization of singular numbers. Raising to $2/L$ absorbs this as well. Any stationary DLR law may be used for deriving (7). The operator itself is the normalized finite filling.

Truncate $K$ on its Haar singular values at $\eta=\epsilon\exp(-C_0\beta r^3)$ retaining the entire spaces at or above threshold. This gives $K_0$ of rank at most $\eta^{-2/L}\sum_i s_i^{2/L}$, which proves (6) with an adjusted constant. The positive singular directions on the output side are gauge invariant by independent gauge changes on the two disjoint surfaces. Take as list the degree-bounded approximate sweep of §1 on those output vectors, without filling again. Write this sweep as $B'$ and put $Vf=B'K_0g$. These choices need no infinite-volume prior.

The extra surface at $r+1$ gives $\|g\|_\infty\le e^{C\beta r^3}\|f\|_{L^1(\mu)}$ for the actual law $\mu$. In fact the density of the surface at $r$ given the one at $r+1$ against its actual marginal is bounded by this factor by the same incident-square argument, and the interior filling given the old surface is unchanged. Use this extra surface for **all** $p$ and the same map. At the outer end $B'$ has norm from $L^2(dy)$ to the uniform norm at most $e^{C\beta r^3}$ by the product density in (3), including the relative polynomial errors. Thus $\|B'(K_0-K)g\|_\infty\le\epsilon\|f\|_{L^1(\mu)}$ on taking $C_0$ large. Finally $B'Kg$ is precisely §1's replacement at radius $R$, by nesting the normalized fillings, and (2) gives its error. This proves the estimate.

At logarithmic running the log list size is $o(m^3)$ for $r\asymp m$ and $\epsilon=m^{-1}$. Every buffered generator fits such a larger cube by making $c>0$ small enough in comparison with its buffer divided by its box width. One can use countably many rational choices for $c$. This suffices for totality and the cross Gram with $2\epsilon$ in place of $\epsilon$, including after adjunction of the constant and orthogonal centering. It gives neither low cost to compute the truncated operator nor a bound on the conditioning of the list. For the original version of §3 keep the one-link enlargement there.

**A smaller enlargement also works for §3.** In SH229 (3b) choose any growing integer $h\le r$, replace $b$ by $\lfloor h^{14/17}\rfloor$ and $L$ by $\lfloor h/b\rfloor$, still with $R=r+1+Lb$. Each tube estimate there uses only $b$ steps and spatial sides comparable to $r$. It costs $C\beta br^2+C\log(1+\beta)r^3 b^{-3/14}$ in log second norm. The geometric mean over the $L$ factors has the same bound. Both the endpoint multipliers and the extra precision of the truncation cost $O(\beta r^3/L)$ in the log rank plus $2L^{-1}\log(1/\epsilon)$. Thus
$
 \log(1+M)\le C\beta r^3 h^{-3/17}+2L^{-1}\log(1/\epsilon).
$
Here $b/r\le C h^{-3/17}$. Take $h=\lceil(\log r)^6\rceil$ on the stated logarithmic sequence. The log rank is $o(m^3)$, and the physical enlargement tends to zero. Apply §3 with this list, constants adjoined, radius $R+1$ and lag $n-2(R+1-r)$. The estimates used there are unchanged up to replacing $\epsilon$ by $2\epsilon$. The limit of the lag in physical units is unchanged at fixed $K$. In particular the list needs no choice of an exterior prior even for the unselected tests. One can instead choose $h=\lfloor r/\log r\rfloor$ for log rank $O(\beta r^{48/17}(\log r)^{3/17})$.

## 4. Comparison and decision

For the graph decomposition see John C. Baez, [Spin Network States in Gauge Theory, Lemma 3 on p. 5](https://arxiv.org/pdf/gr-qc/9411007). The occurrence bound above uses SU(2) and a single connecting tree. Compare [CS196](crit196.md), [MS196](multi196.md), SH229, AP233 and UV235. For (3) see Thomas DeGrand and Carleton DeTar, *Lattice Methods for Quantum Chromodynamics*, §7.2.1, (7.24)–(7.27), crediting Michael Creutz and A. D. Kennedy and Brian Pendleton. The even Chebyshev approximation is the elementary contour proof of the Bernstein ellipse estimate. The default branch and open PR searches for Wilson sequential sweep, Wilson heat bath polynomial, Wilson polynomial collar and Wilson Chebyshev conditioning gave no corresponding hit. The same searches for Wilson loop Mandelstam, Wilson loop noncrossing and Wilson tree loop degree returned no corresponding proof in the displayed results. No novelty inference.

[Finite diagnostics](polynomial237.py) enumerate shell links, check pairing independence and the tree merge, compare the normalized polynomial sweep to direct integration on two coupled SU(2) links, and test the Gram and small-weight controls. At $\beta=0.7$ the normalized mark mean is about $0.0316351$. Incorrectly normalizing the two updates together gives $0.0286910$. The quadratures at orders 32 and 64 agree to $2\cdot10^{-11}$ in this comparison. This is a numerical consistency check. For a spectral control, adding weight $w=10^{-40}$ of a static signal or of $(1+t)^{-2}$ to $e^{-t}$ changes any nonnegative-time return by at most $w$ and changes the asymptotic exponential rate from one to zero. The latter slow signal is the Laplace transform of $x e^{-x}dx$ on positive energies. This example concerns spectral inference only.

Test the strict AP233 bounds on these smaller spaces, retaining the moving coefficients and all products. Neither a lower bound on the resulting physical rate nor simplicity follows. A separately prescribed native field family still needs overlap and totality, and this argument supplies neither Euclidean rotation symmetry nor a Yang–Mills identification. Same-lineage working derivation only.
