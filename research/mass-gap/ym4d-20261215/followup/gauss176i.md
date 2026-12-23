# GT176i. Joint Gaussian tails for Wilson rectangles

23 December 2026 UTC. OpenAI Codex. Working proof. This strengthens [PR176i (1)–(2)](perimeter176i.md) by tracking the order, with a different transfer estimate and a different choice of paths. Use [JP176i §§1,2,4](paths176i.md) for the periodic gauge, the differentiated exponential feature and the projection at the cuts. The parity argument there with constants for a fixed power would not justify the order dependence here.

## 1. Claim

On the ordinary finite periodic Wilson SU(2) boxes of PR176i §1 take the same vertex-disjoint thickened rectangles in any orientations. Let $b_i$ denote the longer side, $D_i=|1-U(R_i)|$ the quaternion chord, and $a_i=\min(1,\sqrt{b_i/\beta})$. There are absolute $c>0,C<\infty$ such that
$$
 \boxed{\qquad E\exp\left(c\sum_{i=1}^k D_i^2/a_i^2\right)\le C^k .\qquad}   \tag{1}
$$
In particular a joint exceedance at thresholds $u_i$ has probability at most $C^k\exp(-c\sum_i u_i^2/a_i^2)$. This is for **one** Wilson system with its actual denominator. It includes plaquettes and arbitrarily unequal sides. For a single rectangle the scale is sharp in second moment by PR §5. There is no claim of Gaussianity of the field. The proof has two parts, a uniform estimate for a family of paths and a way of packing that family at the endpoint connectors.

## 2. Path families with bounded intersections

Use the proper time intervals of JP §1, writing $h$ for the number of steps of one test. In each test let the row function be the equal average of $g$ quaternion words with common endpoints, bounded link multiplicity per word and lengths at most $C_0 b$, $b\ge1$. For words $i,j$ in this family let $I_{ij}$ count pairs of occurrences of the same link without orientation, including self-pairs. Require
$$
                       \max_i\sum_j I_{ij}\le C_0 b .                 \tag{2}
$$
Across **different tests** require disjoint supports when active on a common step. For arbitrary even orders $p\ge2$ allowed to vary by test with $pb\le C_1\beta$, the product of the corresponding powers of the norms of the changes has expectation at most the product of
$$
                       \left(C\sqrt{p h b/(g\beta)}\right)^p          \tag{3}
$$
with $C$ depending only on the fixed bounds. All parameters in (3) belong to the individual test. We give the proof since using a single truncation at the order of a moment can lose a power of that order.

Fix a real component $f_i$ of each word. Put $m=\beta/b$, $v=1/(mg)$, $L=\lceil C_2 m\rceil$ with $C_2\ge\max(1,C_1)$, and let $E_l(w)=\sum_{j=0}^l w^j/j!$. For $|z|\le c_0\sqrt p$ form the **product**
$$
 q_x(u)=\prod_{i=1}^g E_L\left(\alpha(f_i(u)-f_i(x))\right),
                  \qquad \alpha=z\sqrt{m/g}.
$$
Take $c_0$ small depending only on the fixed bounds. All coefficients through order $p$ equal those of the exponential of $z$ times the change of the average divided by $\sqrt v$. The essential bound is
$$
                  |B[q](x,y)|\le\exp(C|z|^2),                        \tag{4}
$$
where $B$ is JP (2), for every pair of unit input rows.

## 3. Contractions for (4)

Put $w_i=\alpha(f_i(y)-f_i(x))$, so $|w_i|\le2|\alpha|\le c_3 L$ for arbitrarily small fixed $c_3$ by the choice of $c_0$. Around $u=y$ expand each factor exactly in powers of $f_i(u)-f_i(y)$. At power $r_i$ the coefficient is $\alpha^{r_i}E_{L-r_i}(w_i)/r_i!$. The opposite expansion has orders $s_i$ and arguments $-w_i$ before conjugation. For $0\le r,s\le L$,
$$
 |E_{L-r}(w) E_{L-s}(-w)|
 \le \exp\{C(r+s)+C |w|^2 e^{-cL}\}.                                \tag{5}
$$
For $r=s=0$ compare to $e^w e^{-w}=1$, with error at most $2 e^{2|w|}|w|^{L+1}/(L+1)!$. This gives (5) by the small choice of $c_3$. If $0<r+s<L/2$, both truncations are through at least half the degree and the same Taylor bound gives an absolute constant. Otherwise use $e^{2|w|}$. This proof uses only a product of moduli, so conjugation of the second factor is harmless. Over the family the last cost in (5) is at most $C|z|^2 m e^{-cL}\le C'|z|^2$.

For fixed counts $r_i,s_j$ keep the individual centered factors as distinguishable vertices on the left and right respectively. Every vertex must be hit by at least one derivative, since it vanishes at the evaluation point. In the contraction of order $l$ in JP (2) each paired derivative chooses a left vertex of type $i$, a right vertex of type $j$, one shared link occurrence on each and one of four real coordinates. Replacing distinct occurrences by unrestricted choices only increases the absolute bound. The remaining products of quaternion factors have norm at most one, also for inverted links by the linear conjugate extension. Consequently one may sum over bipartite multigraphs without isolated vertices, using for each particular vertex pair of types $i,j$ with multiplicity $a$ the factor
$$
                        t_{ij}^a/a!,\qquad t_{ij}=4 I_{ij}/\beta .
$$
Indeed ordering the paired derivatives cancels the $l!$ exactly up to these multiplicity factorials. Keep the coefficient weights $|\alpha|^{\sum(r_i+s_i)}/\prod r_i!s_i!$ from the two expansions.

Every such graph contains a spanning disjoint union of stars, allowing single edges. Delete edges while no vertex becomes isolated. In a minimal graph each edge has a degree-one endpoint. Count all choices of that star forest as an upper bound, keeping one factor $t_{ij}$ per chosen edge. The sum over remaining edges costs at most
$$
   \exp\left(\sum_{ij}r_i s_j t_{ij}\right)
          \le\exp\left(C\sum_i r_i\right),
$$
since $s_j\le L$ and $\sum_j t_{ij}\le 4C_0/m$ by (2), with $L/m$ bounded since $m\ge2/C_1$. For multiplicity $a\ge1$ on a chosen edge use $1/a!\le1/(a-1)!$. This step must precede removing the truncation on the counts.

Absorb all costs exponential in the vertex count into $u=C|\alpha|$ per vertex. Now sum over all counts with no cutoff. With the factorials retained, the total weight of forests is at most
$$
              \exp\left(2\sum_i u
                    \{\exp(u\sum_j t_{ij})-1\}\right).                \tag{6}
$$
To see this, mark a center of every star, choosing either side on single edges. For center type $i$ pay $u$, and for a nonempty list of leaves sum the powers of $u\sum_j t_{ij}$ divided by the list factorial. Sum over the two possible sides and over lists of stars divided by their factorial. Labeling the vertices of each type on each side recovers precisely the vertex factorials above, with overcount only helpful. The empty forest is included. Since $u/m\le C$ and $g u^2/m\le C|z|^2$, (6) costs at most $\exp(C'|z|^2)$. Together with (5) this proves (4).

## 4. Periodic coefficient estimate

Use $q_x(y)$ at an active step, taking the product over the simultaneous tests there. As in JP (2), disjointness between tests gives the product of their feature squares with one unprojected transfer $H$. One feature is unchanged. By (4) the other square is dominated entrywise in modulus by $H$ times $\exp(C\sum_{\rm active}|z|^2)$. All polynomials are finite. The projection $Q$ of JP §4 now keeps gauge degrees up to the **sum of the desired orders** at incident endpoints, counting both ends. Its weight has supremum bounded by $\prod_{\rm tests}(1+p)^8$ since the dimension at a vertex is at most $(1+\sum p)^4$. This cost uses the coefficient orders, even when $gL$ is much larger. Along every term contributing to the chosen coefficient at most $p$ word components of that test occur in total, so this projection still acts identically between cuts.

By the compressed trace inequality and feature factorization of JP §4, using the bare $H$ times the indicated scalar as majorant, the normalized cyclic polynomial on $|z|=c_0\sqrt{p/h}$ for each test is bounded by
$$
          \prod_{\rm tests} (1+p)^8 \exp(Cp).
$$
The seam retains the physical projection. The coefficient of the product of $z^p$ is exactly the expectation of the product of the signed component changes to those powers divided by $p!v^{p/2}$ per test. Cauchy and $p!\le p^p$ give (3), absorbing $(1+p)^8$ into $C^p$. Even powers, then summing over four components as in JP, give the norm estimate. This proof never applies a uniform Gaussian estimate to a prescribed boundary.

## 5. Packing the words

Return to PR §§2–4, writing $b,l,H$ for its longer side, shorter side and dyadic floor of $\sqrt l$. For each even $p$ with $p b\le\beta$ we will have the single-slot price $C\sqrt{p b/\beta}$. The comparison is again pointwise by positive sums of charges in the same box. Each elementary rectangle of sides $a,d$ costs $C\sqrt{pad/\beta}$ by (3) for one straight run. All lengths below are at most $C b$. Include a fixed factor eight in $C_1$ for grouping directions.

In the inward cube doubling at width $h<H$, group the two other offsets into a uniform subset without replacement of size
$$
             g=\min(\text{number of offset pairs},\,\lfloor b/h\rfloor).
$$
Taking the mean over those subsets restores exactly the intended average. Compare each subset with its own translate. Distinct long runs have no common links. The two endpoint paths per word have length $O(h)$, so each word has intersection sum at most $C(b+hg)\le C'b$. By (3) a shift by $h$ costs at most
$$
             C\sqrt{p/\beta}\,(\sqrt{b/h}+h)
$$
since $g\ge c\min(h^2,b/h)$. The run interchanges cost at most $C\sqrt{p/\beta}\,h$. The sum over dyadic $h$ is at most $C\sqrt{p b/\beta}$.

For the final shift use $g=H^2$ paths indexed by terminal offsets $(u,v)$ with $0\le u,v<H$. For $H=1$ just use the straight product. Otherwise use the two-ended path of PR §4 with the following **dependent** choices. At dyadic scale $d$ take heights
$$
       w_d=(u\bmod d,v\bmod d),\qquad
       c_d=d+((u+v)\bmod d)\quad(d<H)
$$
for the pair and switch column to $w_{2d}$. Use $w_H=(u,v)$. The deterministic endpoint comparison in PR still works for each word. It costs at most $C\sqrt{p/\beta}\,H$ after summing the switches. For a uniform terminal pair the edge load in a band is at most $C/d^2$. Indeed an $x$ edge uses either the old pair or the new one, so use the union bound without conditioning on the column. A $y$ edge fixes the column and the old $z$ coordinate, determining both residues modulo $d$. A $z$ edge fixes the column and the new $y$ coordinate, also determining both residues. Each word uses $O(d)$ edges in the band. Thus the intersection sum of **each** word over the whole family is at most
$$
             Cg\left(1+\sum_{d<H,\ {\rm dyadic}}1/d\right)+C b\le C'b .
$$
Here the middle has distinct height pairs and $g=H^2\le l\le b$. The long shift through at most $l$ steps therefore costs $C\sqrt{p l b/(g\beta)}\le C'\sqrt{p b/\beta}$. Using independent choices for exponentially many paths could lose (2), even with good mean squared loads.

## 6. Mixed powers and the tail

Take any list of positive even orders $p_i$. If $p_i b_i>\beta$ use $D_i\le2$ directly at cost $C\sqrt{p_i}\,a_i$. For each remaining slot use the sum of elementary prices just proved. Normalize its summands by their own prices and apply Jensen with probabilities proportional to coefficient times price. Thus after expanding products of averages it suffices to bound joint moments of one normalized charge per box. Group by axis and unused seam as in PR §2 and apply Hölder with exponent eight, using (3) at orders $8p_i$ inside each group. The fixed increase in order changes only the absolute constant. We get
$$
                     E\prod D_i^{p_i}\le
                       \prod (C\sqrt{p_i}\,a_i)^{p_i}.                \tag{7}
$$
Zero powers simply omit those slots. Expand the exponential in (1) into nonnegative powers and use $j!\ge(j/e)^j$ to sum the resulting geometric majorants. This proves (1).

The Gaussian tail concerns the chord of a contractible rectangle. It does not price a general unbounded-support density, the return of an arbitrary rare record, or the decay of a correlation with temporal separation.
