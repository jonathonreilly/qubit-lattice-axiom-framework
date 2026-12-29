# WA261. A common quadratic response at every order on a weak disk

29 December 2026 UTC. Use the hypotheses of [WT261](ym261signed.md), including the mean part of DA33.1 also at couplings in $[b/2,b]$ on the same tori. With $c$ sufficiently small, the signed term obeys
$$
 |G_P(w)-G_Q(w)|\le C\frac{Vw^3}{b}\big(\delta_b+w b^{-1/2}\big),
 \qquad 0\le w\le c.                                                   \tag{1}
$$
The improvement over WT261 for fixed small $w$ comes from comparing local second moments also on a new tilt. All symbols below refer to WT261.

## 1. Perturb the ordinary law by the remainder alone

Use $0<w\le c$, $t=w^3/16$ and $M=(L(w)-B_s(w)+tD)/w^4$. Let $\mu$ be the tilt of the ordinary law $\nu$ by $e^{aM}$, $0\le a\le 2w^4$. Then
$$
 \operatorname{Ent}(\mu\mid\nu)\le CV/b,\quad
 |X^2 M|\le C\|v\|_2^2/b.                                             \tag{2}
$$
Indeed $|M|\le C(J+V)/b$ by WT261 (2). Its log moment at any bounded parameter in $[-1,1]$ has modulus $O(V/b)$ by the layer bound, convexity and Jensen for sufficiently large $b$. For $b$ in a bounded interval use $J\le CbV$ directly, enlarging the absolute constant. Bound the derivative on $[0,1/2]$ by secants. For the second inequality apply the coefficient derivative bounds in WT261 §1. A degree-$n$ log ratio uses at most polynomially many links in $n$ and each link occurs in at most polynomially many such neighborhoods, also when $n\ge s/16$ since then $V\le(16n)^3$. The $L_i,X_i$ are products of at most three links. Along the flow every axis is constant. Each term thus costs at most $C_1^n/b$ times the local sum of squared velocities $v_f^2$ by the chain rule, with polynomial factors absorbed. Sum the absolute series starting at degree four.

For each time layer all $E_\mu H_q\le C$ as before, now by (2) and the inequality $E_\mu Z\le\log E_\nu e^Z+\operatorname{Ent}(\mu\mid\nu)$ from Jensen. Simultaneous spatial translation invariance holds for the full $M$. Thus the WT261 variation applies to any face, with $S=\sum H_q-aM$, omitting the two other traces in $Y$. It gives $E_\mu(\sqrt b\operatorname{Im}U_q)^2_j\ge1/2-C\log(2b)/b$ for each color $j$ with base at its own root.

On a single time step sum the temporal $H_q$ and the two adjacent half spatial sums to obtain $W$. Trace Hölder on its torus of period $l$ gives, for $0<\theta\le1/2$,
$$
 \log E_\nu e^{\theta W}
 \le \frac1l\log\frac{Z_l((1-\theta)b)}{Z_l(b)}
 \le V\left[\tfrac92\theta+C(\theta^2+\theta\delta_b)\right].
$$
Indeed the product contains one full transfer at reduced coupling and $l-1$ ordinary transfers. Integrate DA33.1 in log coupling for the last step. Apply (2) with $\theta=b^{-1/2}$ for large $b$. Since $H_q=b|\operatorname{Im}U_q|^2/2+H_q^2/(2b)$, all contributing orientations on each of the three layers have mean at least $3/4-O(\log(2b)/b)$. Their weighted sum per site is at most $9/2+O(b^{-1/2})$, so translation invariance yields
$$
 E_\mu H_q\le3/4+C b^{-1/2},\qquad E_\mu H_q^2\le C b^{1/2}.           \tag{3}
$$

One can bound $E_\mu H_q^{3/2}$ by an absolute constant too. For any set $A$ of faces in one orientation on one ordinary torus,
$$
 E_\nu\exp(\tfrac12\sum_{q\in A}H_q)\le e^{C|A|}.
$$
Use the replication proof of [H17.3](heat17.md) with different patterns on each slice. For an axis in the marked orientation the transfer at step $i$ has just the indicated crossing couplings halved, hence is positive by the exponential Gram series and simultaneous gauge invariance. For a transverse axis write the product cyclically with factors $T^{1/2} M_i T^{1/2}$, where $M_i$ multiplies by all the marks on slice $i$. These too are positive. Trace Hölder along that axis bounds log expectation by the average of the log expectations replicating each single pattern throughout this axis. Repeat in each remaining axis. The final pattern is full in this orientation with weight $|A|$ divided by spacetime volume, and empty otherwise. The full log costs at most $\log(Z_l(b/2)/Z_l(b))$, bounded by a constant times spacetime volume by the ordinary mean input.

In one time layer $B$ of that orientation use
$e^{H_q\mathbf1_{H_q>u}/4}\le1+e^{-u/4}e^{H_q/2}$.
Expand the product over subsets of $B$ and use the last bound. Its log is at most $C V e^{-u/4}$. Thus (2) and spatial translation give $E_\mu H_q\mathbf1_{H_q>u}\le C(e^{-u/4}+1/b)$. Integrate against $du/(2\sqrt u)$ from zero to $2b$. This proves the asserted moment. In particular a face chord cubed costs $O(b^{-3/2})$ in mean.

## 2. Compare patches in one common frame

For degree $4\le n\le L/100$, $L=\lceil b^{1/4}\rceil$, take the patch of each deleted term and its three separate incoming rows. In one row choose a spatial coordinate tree from a root $o$ in the patch. Extend it in four dimensions with the time coordinate last. Write $Y_{q,j}=\sqrt b(\operatorname{Im}G_x U_q G_x^{-1})_j$ for a face $q$ based at $x$ in the patch, including correct temporal faces based on the upper row. Allow orientation signs in $e_q$. Then for faces $p,q$ in this one patch of this row,
$$
 E_\mu Y_{p,j}Y_{q,j}=P_{pq}+O(C_2^n b^{-1/2}).                       \tag{4}
$$
In fact apply WT261 §3 to $Y_{p,j}\pm Y_{q,j}$ using the cutoff lift of $e_p\pm e_q$, centered at $o$. The same transported axis at both base points is constant along this flow. The cutoff error is still $O(L^{-4})$ since the sources have distance at most $4n$ from $o$ in maximum norm. The weighted squared lift norm is $O(\log(2L)+n^2)$ by translating the two dipoles. The expectation of the differentiated observable differs from its flat value by $O((1+n)^2/b)$ by the same strip bounds. The score square gives the lower $\langle e_p\pm e_q,P(e_p\pm e_q)\rangle-O(C_2^n/b+ C\log(2b)/b)$ for the second moment, and likewise for each single face. The color sum and (3) give the matching single upper $1/2+O(C_2^n b^{-1/2})$. Expanding the two lowers now proves (4). No assertion of independence between the three patches enters.

Gauge the coefficient to these three spatial trees. In each row every framed $X_i$ is a product of transported spatial faces or their inverses with at most polynomially many factors. Start with the coordinate path to its initial vertex followed by that edge and move the last step to its proper place in coordinate order, cancelling any retracing. At a swap the loop changes by a square conjugated by its prefix. Equivalently the strip identities can be used successively along the last coordinate. If a prefix differs from the chosen tree path, its extra loop is itself filled by polynomially many faces, by sorting the coordinate steps. Thus all extra loops use only faces in the same coordinate box. The corresponding $L_i$ also uses one correct temporal face based at the upper vertex, since the loop $L_i X_i^{-1}$ starts at that vertex.

More explicitly each imaginary link deviation is therefore a signed sum of framed imaginary face parts up to an error bounded by a polynomial in $n$ times the squared sum of patch face chords. This follows by telescoping the unit products and replacing the prefix transport by the tree transport, costing a product of the extra loop chord and the face chord. At the identity, the coefficient has no linear imaginary term. It is invariant under **independent** constant conjugations in the three rows, by right translation of the rotations. Thus its quadratic terms in imaginary variables are sums of within-row scalar products. On different rows invariance under the first rotation alone forces a linear invariant, hence zero. On one row the three coordinate half turns kill unequal colors and coordinate permutations with corrected signs equate the three diagonal entries. Real deviations are minus half the squared chord, equal to minus half the squared imaginary part up to fourth order. Taylor with the third Cauchy bounds and the link expansion above leaves error at most $C_3^n$ times the sum of cubed patch face chords. This bound also holds for large chords, using bounded derivatives and the polynomial number of factors. By the last moment in §1, each such cube costs $O(b^{-3/2})$ in mean. By (4) the expected quadratic polynomial differs from its common projected value divided by $b$ by $O(C_4^n b^{-3/2})$.

Match the deletion orders after reversing the row labels to identify the two directed three-cycles. The patches, polynomial coefficients and within-row projections are then identical. Degrees above $L/100$ cost $O(V e^{-c_1 L})$ by the uniform bounds after decreasing the disk. Consequently there is a common $m_s(w,b)$ with $|E_\mu M-m_s(w,b)|\le C V b^{-3/2}$ for both geometries and all the indicated tilts.

## 3. Signed consequence

In WT261 §4 use $L(w)-B_s=-tD+w^4M$ exactly. Use the ordinary mean in the Jensen lower and integrate the tilted mean of $M$ through $2w^4$ in the Hölder upper. Both contain $w^4 m_s(w,b)$, which cancels in the signed difference. This proves (1). It does not reach $w=b$ or bound the remaining order-one comparison. The [WT261 controls](ym261signed.py) test finite projected cross terms, color averaging and transport. The uniform analytic expansion and mixed second moments have no independent verification. Same-family working calculation.
