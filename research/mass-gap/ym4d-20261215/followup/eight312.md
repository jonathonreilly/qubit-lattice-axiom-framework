# LS312. Eight-link traces on the same shell suffice

31 December 2026 UTC. Strengthening of [NT312](native312.md) with the same hypotheses, maps and order of limits, including [SH229](shell229.md) for the full buffered space and the centered replica test. Working argument with [finite checks](eight312.py), no independent verification or empirical inputs.

The fundamental walks in NT312 may all have length at most **eight**. No long handle and no link between two different observation vertices need be recorded separately. The polynomial degree per variable remains at most $m^{6+\epsilon}$ for every fixed $\epsilon>0$ eventually at logarithmic running. The products and coefficients still depend on the cutoff.

## 1. A fixed local list

At every shell vertex $x$ take all elementary shell squares incident there, regarded as unit quaternions based at $x$, one orientation per square. As in NT312, write them as $(a_P,b_P)$. Record all single and pair traces at that vertex. Write $B_x$ for the matrix of columns $b_P$. The entries of $B_x^t B_x$ are determined by these traces.

Use also two triples at $x$. A triangle of outgoing signed directions $i,j,k$ with all three pair squares in the shell supplies $P_{ij},P_{jk},P_{ki}$, oriented to go out on the first ray and back on the second. Record the normalized trace of this ordered triple. The common rays cancel successively, the last and first cyclically, so its trace needs **six** links. It determines the oriented determinant of the three vectors by NT312 §2. Reversing a chosen orientation just negates its vector.

These triangles can be taken with one common square and four other distinct squares. If just one coordinate is fixed at an extreme of the cube, take three tangent directions, then reverse the third one. If two are fixed, choose the two freely varying directions and either inward direction as third. If three or four are fixed, take two inward directions and either of two other available coordinate directions, inward on any fixed coordinate. With three fixed coordinates, a pair of inward directions leaves a third fixed, as required. There are at least six incident squares at every vertex and at least three on every edge. Indeed they correspond to pairs of available nonparallel directions leaving at least one fixed coordinate untouched. For one to four fixed coordinates respectively the square counts are $12,12,9,6$ and the minimum numbers through an available shell edge are $4,4,3,3$.

For each edge $e:x\to y$, choose three distinct incident squares. Let $H_e$ be their three columns at $x$, with orientations transported consistently to $y$. The corresponding columns at $y$ are $\operatorname{Ad}(U_e)^{-1}H_e$ by cycling the start of each square. These identities use **actual** links. We infer an edge rotation from two independent shared vectors, without taking traces of walks through that link between two frames.

## 2. Stable recovery

Let $q_x$ be the least of the three singular values of $B_x$, $d_x$ the larger absolute determinant of the two triangles, and $r_e$ the **second** largest singular value of $H_e$, each capped above at one. Replace the cost of NT312 by
$$
 L=\sum_x(q_x^{-2}+q_x^{-1}d_x^{-1})
     +\sum_{e=xy}r_e^{-1}(q_x^{-1}+q_y^{-1}).
$$
Zero denominators cost infinity. If all recorded traces change by at most $h$ and $hL$ is sufficiently small, the sum of edge errors modulo gauge is at most $ChL$.

Choose a three-column basis $A$ of maximum absolute determinant from $B_x$. Every column $b=A c$ has $|c_i|\le1$ by exchanging it with a basis column. Thus $B_x B_x^t\le CAA^t$ and the least singular value of $A$ is at least $c_0q_x$. Write primes for the other configuration. The Gram of $A'$ differs by $O(h)$, so its least singular value is at least $c_0q_x/2$. Align the two bases by an orthogonal map, initially allowing either orientation. The polar argument in NT312 gives $\|A'-A\|\le Ch/q_x$. For each aligned $b'$ we have
$$
 |(A')^t(b'-A'c)|
 \le |(A')^t b'-A^t b|+\|(A')^tA'-A^tA\|\,|c|\le Ch .
$$
Consequently every column differs by at most $Ch/q_x$. The determinant of the better triangle changes by at most $Ch$ from the measured data before alignment and by $O(h/q_x)$ compared with its unprimed value after alignment. A reversal would require $2d_x\le Ch/q_x$, excluded by $hL$ small. Hence the alignment is proper and lifts to a vertex gauge.

After these gauges the two edge rotations differ by a matrix $D$ with
$\|D H_e\|_F\le Ch(q_x^{-1}+q_y^{-1})$, taking the rotations in the transport direction from $x$ to $y$. A difference of proper three-dimensional rotations has two equal largest singular values and a zero. Thus $\|D H_e\|_F\ge r_e\|D\|_{\rm op}$, since deleting one direction removes at most the largest squared singular value of $H_e$ from its squared Frobenius norm. Converting each edge rotation to a quaternion up to sign costs at most a constant factor. Every full face quaternion already agrees within $Ch/q_x$ at its base by the column estimate and the measured scalar. Hence as in NT312 the signs multiply to one on each square and are removed by vertex signs on the cubical three-sphere. Summing proves the assertion.

## 3. Uniform cost under separate exterior and interior readings

At any one vertex all the incident plaquettes have distinct private edges opposite that vertex. Condition first on the other links, including the outgoing star. By NT312 §3 the joint law of any $k$ of these plaquette quaternions is dominated by $C_k(1+\beta)^{3k/2}$ times product Haar. Indeed reveal the private edges successively, using the uniform full conditional bound and averaging out unrevealed edges. Each selected edge is used only once and enters just its own product through a translation or inversion. All estimates below remain uniform conditional on every off-shell link.

For $0<t<1$ the following bounds hold, with $c$ an absolute finite power:
$$
 \Pr(q_x<t)\le C(1+\beta)^c t^4,\qquad
 \Pr(r_e<t)+\Pr(d_x<t)\le C(1+\beta)^c t^2 .
$$
For the first, a unit normal must have dot product at most $t$ in absolute value with each of six specified columns. Take an $O(t^{-2})$ net on the two-sphere at radius $t$ and use the bounded single-coordinate Haar density with tolerance $2t$ for each. For the second singular value the three columns must each be within $t$ of a common line by rank-one approximation. Use the same net for its direction. Two orthogonal coordinates of a uniform point on $S^3$ have bounded joint density on the disk, so the price is $O(t^6)$ before the net.

For the determinants work under product Haar of the five squares. Given the common vector $b$, each of the two other pairs $u,v$ gives
$$
 \Pr(|\det(b,u,v)|<t\mid b)\le Ct/|b|.
$$
Indeed given $u$ use the single-coordinate estimate in direction $b\times u$. The inverse length of the projection of $u$ perpendicular to $b$ has bounded mean by the two-coordinate density. The two pairs are independent under this comparison. Also $E|b|^{-2}<\infty$ by the three-dimensional cap volume at the two poles. This proves the final tail bound after returning to Wilson weights. The two-coordinate density assertion follows for instance by normalizing four independent real standard normals, since the two squared pair lengths are independent exponentials before normalization and the pair angles are uniform.

Integrate these tails and use Hölder with exponents $3,3/2$ on each mixed reciprocal. No independence between neighboring frames or between a frame and a shared square is needed. This gives
$$
                 E[L\mid\text{off-shell links}]\le C v(1+\beta)^{c'}
$$
for an absolute $c'$. Thus NT312 §§3–6 apply with a changed power of $1+\beta$ in the negligible bad-set bound. At $\beta=O(\log m)$ this is absorbed by any fixed power slack there. The construction controls every bounded-raw-norm family, including sequences concentrated on increasingly unlikely interiors. Reflection of the trace list or inclusion of both lists preserves the size bound.

## 4. What is and is not excluded

The mixed Grams in [FM311](match311.md) transfer at the actual coefficient cost in NT312 §5, taking the depth limit first at each fixed stage. Under the hypotheses of NT312 §6 the centered finite polynomial Gram also has the same limiting cycle root as the full shell. In particular the norm estimate $\|(I-\Pi_m)Q_0\|=o(1)$ there holds for the smaller list. This prevents a missed unit with order-one return **at fixed physical box and delay** in that estimate. It does not identify a finite continuum field algebra. A plaquette trace alone misses a traceless face's sign. Dropping the orientation tests leaves a reflection ambiguity in the vector Gram step. Extending the shell argument to a torus without extra loop information would miss flat center holonomies.

**Decision.** On this buffered completion test the operator norm of the centered mixed Gram in the true marginal inner product for **all** these polynomials. For the [SH229 (4)–(6)](shell229.md) separations the target is an upper $C e^{-cK^2}$ after the depth limit, with $c>0$ independent of $K$. A visible sign with fixed positive physical energy has such a return, and one with energy tending to zero or a frozen copy fails it. A massless return $(1+K^2)^{-2}$ also fails, despite tending to zero. Retain the ordinary compact heat test for a uniform cutoff conclusion. No upper of this strength, interaction, identification with a prescribed continuum theory or simple limiting vacuum is established.

The [runner](eight312.py) checks the arrangement at every vertex type, the private edges, cyclic reductions, a rotation with a rank-two shared matrix and loss of orientation from pair data. Compare the [NT312 source discussion](native312.md) on the SU(2) trace ambiguity. Main and open pull request searches for Wilson plaquette tomography there are the prior search for this same construction. No independent check or priority claim.
