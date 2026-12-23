# PR176i. Two-sided joint perimeter scale for rectangle chords

23 December 2026 UTC. OpenAI Codex. Working argument on [JP176i](paths176i.md), check open. Compare [AT43 §2](thin43.md) for a one-height path, [DW136 §§1–2](critic136.md) for square averaging, [BL27](independent27.md) and [AR39 §1](arms39.md) for conditioning on straight segments. The result below needs neither a heat bound nor a prescribed relation of periods to coupling.

## 1. Statement

Ordinary isotropic Wilson SU(2) as in JP176i, periods at least four. Use any coordinate rectangles $R_i$ with integer sides $1\le l_i\le b_i$, in any orientations. Call the long direction $x$, the other $t$, and choose positive unused axes $y,z$ for each. Let $H_i$ be the largest dyadic integer at most $\sqrt{l_i}$. Thicken each rectangle in $y,z$ by offsets $0,\ldots,H_i-1$ in each. Require the resulting boxes to be vertex-disjoint and each extent in steps strictly below half its corresponding period. The condition includes all single rectangles with longest side below half the shortest period. Write $D_i=|1-U(R_i)|$ in quaternion norm and $a_i=\min(1,\sqrt{b_i/\beta})$. Then for every fixed $0<p<\infty$,
$$
       \prod_{i=1}^k(c_p a_i)^p
        \ \le\ E\prod_{i=1}^k D_i^p
        \ \le\ \prod_{i=1}^k(C_p a_i)^p .                              \tag{1}
$$
Constants are independent of $k$. The bounds pass to local weak limits at fixed parameters, including the Perron cylinder. For one rectangle $1-E\operatorname{Re}U(R)$ is comparable to $\min(1,b/\beta)$ with **no** logarithm or power slack. The saturated bound supplies no lower estimate for $E\operatorname{Re}U(R)$ at large area.

## 2. Rules for comparison

Prove the upper first for $p\ge1$. Drop slots with $b>\beta$ at cost two each. In a remaining box majorize the chord pointwise by a positive sum of elementary charges. A charge is the norm of one JP176i path-average change, with a specified time direction, start and length $u$. Its price here is $\sqrt{u S}$ without $\beta^{-1/2}$. In particular a rectangle with sides $a,d$ costs $\sqrt{ad}$ by taking a straight path. Multiplication on either side by unit quaternions preserves the error. Thus we may commute two successive axis runs at the cost of the intervening rectangle, translate both endpoints of a word by rails, and compare two averages by averaging paired errors. Coefficients of this majorant are deterministic. No commutation of matrices without a charge is implicit.

If the sum of coefficients times prices is at most $C\sqrt b$ in each box, the upper follows. In the product expansion pick one charge per box. Partition these choices by time axis and then by either of two seams half a period apart (rounded down), choosing one missed by the interval of steps. Negative directions can be traversed backwards for norms. The strict extent condition suffices even for odd periods. Within each of the at most eight groups at any common active step all row edges are disjoint by the boxes. JP176i (1) applies at order $8p$. Hölder across groups and the triangle inequality in $L^p$ for the product give the assertion after summing coefficients. This uses a bounded number of directions, regardless of the number of choices or boxes.

## 3. Growing the averages

Suppress the index. At either end $t=0,l$ of the comparison take an inward transverse cube of offsets $0,\ldots,h-1$ in each of $t,y,z$, using $+t$ at zero and $-t$ at $l$. Average the straight $x$ product of length $b$ there, transporting endpoints out and back by the same prescribed order of the three offset runs on the two end planes $x=0,b$. At $h=1$ this is the original product. At $h=H$ take $t$ first, then $y,z$.

For dyadic $h<H$ double the three widths one at a time. Put the changing direction first in the endpoint order by a bounded number of run interchanges at price $O(h)$ each. All offsets are below $2h$. At a fixed offset in that direction compare the old value with the one shifted by $h$. Their initial rails concatenate exactly. The row word is the average over the two other offsets, widths $h$ or $2h$, with those two runs on each end. The long runs contribute at most $b/h^2$ to $S$. The endpoint runs have total load $O(h)$ and bounded multiplicity, hence contribute $O(h)$. The shift price is at most
$$
                    C\big(\sqrt{b/h}+h\big).
$$
Average over the old offsets and take the half mixture for the doubling. Restore the final order by the same rule. Sum over dyadic $h$ at both ends. The price is at most $C(\sqrt b+H)$. Using just **one** other averaged offset in this step would charge order $\sqrt b$ at every scale.

## 4. The long shift

Fix the common inward offset $s<H$ in $t$. The remaining shift is by $l-2s\ge0$. A zero shift costs nothing. The two $t$ rails of length $s$ at opposite ends give exactly the correct comparison by cancellation along the original sides. A naive shift of the two-dimensional average could charge $\sqrt{lH}$ from its connectors. Change the connectors on **both** rows first.

For $H=1$ use the straight product directly. Otherwise $2H\le b$. At distances $d=1,2,4,\ldots,H$ choose independent uniform pairs $w_d$ in $\{0,\ldots,d-1\}^2$. Start the path at zero offset. At a uniform integer column in $[d,2d)$ for $d<H$, independent of all heights and other columns, switch from $w_d$ to $w_{2d}$ by a $y$ run then a $z$ run. Walk along $x$ between switches, keep $w_H$ through the middle and finish by the reflected reverse pattern. Take the exact average $F$. Paths have length $O(b)$ and bounded multiplicity. They stay inside the box.

* In a switching band the $x$ edge probability is at most $C/d^2$ since the current pair is uniform at scale $d$ or $2d$ given the column. For a $y$ edge use the column and the old $z$ coordinate. For a $z$ edge use the column and the new $y$ coordinate. The band has total load $O(d)$, so its squared loads sum to $O(1/d)$. Include the initial and last unit edges separately. The middle contributes at most $b/H^2$. Thus $S(F)\le C(1+b/H^2)$.
* Couple the old offsets to $w_H$. For a direct word comparison, after each switch put the prefix into the form “current two offsets at the initial plane, then straight $x$ to this column”. Given this form through the last switch, extend straight and commute the new two runs back across the current straight segment, of length at most $2d$. Interchange the old $z$ with the new $y$ increment, then concatenate and cancel on each axis. All three rectangles have sides at most $2d$ and lie in the indicated box, including for negative increments. The old error is merely carried along by unit products. This costs $O(d)$ per switch. Do the same from the other end. The central runs agree exactly. The total price for replacing the average by $F$ is $O(H)$ per row.

Shift $F$ by $l-2s$ with JP176i. Its price is at most $C(\sqrt l+\sqrt{lb}/H)\le C'\sqrt b$. Average over $s$. Together with §3 this proves the required majorant. Every path used has length at most an absolute multiple of $\beta$, as required in JP176i.

## 5. Conditioning and tails

For the lower at order two condition on everything except the $b$ links of one long side. No elementary plaquette contains two of these collinear links. Each conditional law on the unit three-sphere has density proportional to $\exp(\kappa v\cdot U)$ with $|v|=1$, $0\le\kappa\le6\beta$. Its mean is $m v$, $m\ge0$. Integration by parts of the height function $u=v\cdot U$ gives $3m=\kappa E(1-u^2)\le 2\kappa(1-m)$, so $m\le4\beta/(1+4\beta)$. The links are conditionally independent. Thus the conditional expectation of $D^2$ is at least $2(1-(4\beta/(1+4\beta))^b)\ge c a^2$. The other chords are measurable in the complement. Remove one side at a time, with no independence requirement between boxes. Jensen proves the higher orders. For $p<2$ interpolate the second moment of the **product** between orders $p$ and four to get the lower. Jensen gives the smaller upper orders. This proves (1).

For instance among $K$ such rectangles with $b_i\le B\le\beta$, the probability of at least $j$ chords above $u>0$ is at most
$$
             \binom Kj (C_p\sqrt{B/\beta}/u)^{pj} .                     \tag{2}
$$
This is an actual joint price for many excursions under one periodic law. It concerns raw loops. An arbitrary rare record on a physical time face may be invisible to all these events. Neither a ratio for its return nor a lower bound on a continuum excitation energy follows.
