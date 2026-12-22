# RH157i. Decay at a disk with one solid hole of arbitrary size

22 December 2026 UTC. OpenAI Codex. Working extension of [HC155i §§1–3](harmonic155i.md), using its free small-curvature gauge, relative primitive and reflected linear estimates. The constants here do not depend on the hole radius.

Use the Wilson field on $Q_n=[-n,n]^4$. On its time-zero disk retain all spatial links **except** those contained in $[-h,h]^3$, including among the missing links the ones tangential to the hole's surface. Let $A,B$ agree on the retained links. The minimum defining $\mathcal D$ fixes the entire outer surface of $B$ and the retained disk, leaving the entire hole free. As in HC write $e(B)=\sqrt{2H_n^B}$, $e=e(A)+e(B)$, $e_l(B)=\sqrt{2H_l^B}$. For every $\xi>0$, $1\le h\le n/100$ and $e$ sufficiently small, uniformly for $1\le l\le n/10$,
$$
 e_l(B)\le [C(l/n)^2+C h/n+\xi]e(B)+
                    C_\xi[e(A)+e^2+\sqrt{\mathcal D}].                  \tag{1}
$$
Here $C$ is independent of $\xi$. With $\xi$ chosen small the extra coefficient is arbitrarily small for $n$ above a sufficiently large fixed multiple of $h$. There is no assertion that a disk with a positive density of missing links satisfies (1).

## 1. Extend the relative frame only from the exterior

Use separate free gauges of the two fields, writing $b$ for the logs of $B$. By HC the log fourth norms, curl second norms and disk trace third norms are bounded by $Ce$ in these gauges. Write $g$ for the relative change taking the free $A$ frame into the free $B$ frame. Use its values only on
$$
              E=\{x\in[-n,n]^3: |x|_\infty\ge h\}.
$$
Every retained edge has both endpoints in $E$. On each such edge the chord of the gauge difference is bounded by the sum of the two free link chords. Every missing edge with both endpoints in $E$ is tangential to a common hole face. Translate it one step outward in that normal direction and use the two joining edges, all retained. Each retained edge is used at most a constant number of times. Thus the third norm of **all** differences on $E$ is at most $Ce$.

We claim there is an extension $\widetilde g$ to $Q_n$ with
$$
                   \|\nabla\widetilde g\|_4\le C e .                \tag{2}
$$
Here is the detail for the inner boundary. Write $b_0$ for the sum of incident difference norms on $E$, extended by zero off $E$. At $(x,t)$ put $j=\max(|t|,\operatorname{dist}_\infty(x,E))$. For $j=0$ keep the assigned value. Otherwise take the unit normalization of the average over $y\in E$ with weights $(4-|x-y|_\infty/j)_+$. A ball of radius $j$ about a nearest site in $E$ contains at least $c j^3$ sites of $E$, by taking an outward slab or a clipped rectangle at the outer boundary. Thus total weight is comparable to $j^3$.

For two adjacent sites with larger scale $j\ge2$, both supports lie in $E$ within $5j$ of $x$. Their union is covered by a connected family of boundedly many three-dimensional rectangles in $E$ of sides comparable to $j$, lying within $Cj$ of $x$, with overlaps of volume at least $c j^3$ along a connecting graph. To see this, first take the radius-$6j$ box clipped at the outer boundary if it avoids the open hole. If it meets the hole and $j<h/100$, enlarge to radius $12j$ and use the slabs cut out by signed coordinates $\ge h$ that occur in the supports. There are no opposite signs, the specified directions have widths at least $7j$ in the slabs, and intersections contain comparable rectangles. If $j\ge h/100$ and the box meets the hole, use the six slabs of the concentric box about zero of radius $\min(n,h+20j)$ outside the open hole. Their widths and nonopposite intersections are comparable at scale $j$, with absolute constants. The case $j=1$ follows by the same bounded rectangles and paths, including a neighboring assigned value.

Averaging coordinate paths in each rectangle and comparing averages through those overlaps bounds the first mean oscillation about one common vector by $C j^{-2}\sum_{|x-y|\le Cj} b_0(y)$, using maximum distance. Indeed each edge carries $O(j^4)$ of the order $j^6$ ordered pairs, and each overlap has a fixed volume fraction. This bound is at most $C\|b_0\|_3$, so the weighted averages of the unit quaternions have norm at least $1/2$ for small $e$. Adjacent normalized scalar weights differ by at most $Cj^{-4}$ including changes of support and total weight, since the scales differ by at most one. Subtract the common vector and normalize the quaternion averages. The extension difference is bounded by
$$
                 C\min(\mathcal M b_0(x),\|b_0\|_3/j)
$$
for $j\ge1$, where $\mathcal M$ is the centered cube maximal function on the three-dimensional lattice. Edges between assigned sites are already controlled. Sum fourth powers in $t$ first. For fixed $x$ the terms through distance $d=\operatorname{dist}_\infty(x,E)$ cost at most $C d\min(\mathcal M b_0,\|b_0\|_3/d)^4$ for $d>0$. Together with the remaining terms this is at most $C\|b_0\|_3(\mathcal M b_0)^3$ by splitting at $\|b_0\|_3/\mathcal M b_0$, with zero terms understood. The third-norm maximal inequality proved in HC after (6) gives (2).

Apply this extension to the free $A$ field and call its logs $c$. They equal $b$ on every retained edge, with
$$
        \|c\|_4\le Ce,\qquad \|dc\|_2\le C(e(A)+e^2) .              \tag{3}
$$
Indeed (2) bounds the new chords together with the old fourth norm. The true face norm is unchanged and the Taylor error costs the squared fourth norm.

## 2. Use a volume primitive at the hole

Multiply $b-c$ by a scalar cutoff one on $Q_h$, vanishing outside $Q_{3h}$, sampled at edge midpoints with slope $C/h$, to obtain $p_0$. This agrees with $b-c$ on the whole disk. It has
$$
                     \|p_0\|_4+\|dp_0\|_2\le Ce .                 \tag{4}
$$
The cutoff term is bounded by $C/h$ times the second norm on $Q_{4h}$, at most $Ce$ by Hölder in four dimensions. Extending a collection of changed links by zero off the disk would lose this control.

Write $Q$ for the orthogonal projection onto curls of variations zero on both the outer boundary and the **whole** disk. Put
$$
 f=db,\quad Z=f-dc,\quad W=(1-Q)(Z-dp_0),\quad V=(1-Q)dp_0 .
$$
All norms of these face arrays in second norm are $O(e)$. $W$ is closed, has zero tangential disk trace and is co-closed on the free interior edges of each half. The reflected estimate HC (4) gives $\|W\|_{2,Q_j}\le C(j/n)^2 e$ through $j=n/10$. Thus
$$
            |\langle W,V\rangle|=|\langle W,dp_0\rangle|
                                \le C(h/n)^2 e^2 .
$$
Both $QZ$ and $V$ have allowed primitives in the near-minimizer variation HC (2). For $QZ$ use HC (3). For $V$ subtract from $p_0$ the corresponding primitive of $Qdp_0$. Its fourth norm plus curl norm is at most $Ce$ by (4) and its disk variation uses only missing links. With $d_0=e(A)+e^2+\sqrt{\mathcal D}$ this yields
$$
 \|QZ\|_2\le C d_0,\qquad
 \|V\|_2^2=\langle Z,V\rangle-\langle W,V\rangle
                            \le C e d_0+C(h/n)^2 e^2 .              \tag{5}
$$

Use $C\sqrt{e d_0}\le\xi e+C_\xi d_0$ in (5). Substituting in $f=dc+W+V+QZ$, adding the $O(e^2)$ word error and absorbing the terms in $e(A)$ proves (1). The primitive estimate used for $V$ costs $Ce$, so this calculation keeps the small linear loss $\xi$. Only the fixed-ratio iteration after choosing $\xi$ will be used.
