# A local adjoint integral for the signed Wilson heat

21 December 2026. Working proof using [CR141](critic141.md), [LS139](localsigns139.md) and [NG140](gate140c.md). Independent verification is open. This gives an upper on the cost of eliminating a sum over sign sectors on the actual first finite crossing. The remaining local partition comparison is open.

## 1. Two four-dimensional integrals

Use the pure isotropic four-dimensional Wilson SU(2) action with probability Haar, $0<\beta<\infty$, on a periodic rectangle $\Lambda$ of $v$ sites, all lengths at least eight. For six binary fluxes $z$ let $W_z$ be the raw twisted partition of CR141 §1. At an effective face the cost divided by $\beta$ is $h_p=1-\operatorname{ReTr}U_p/2$ with the seam sign included. Set
$$
 D=\tfrac18\sum_z (-1)^{z_{01}z_{23}+z_{02}z_{13}+z_{03}z_{12}}W_z,
 \qquad N=\tfrac18\sum_z W_z .
$$
By CR141 (2) and its projected deletion bound, $N/8\le D\le N$. Both are positive. The following single integral $\mathcal D$ is over **only** SO(3) links. It has local factors of bounded range including a complex phase. There are no free binary fields and no global period checks.

* Choose measurable lifts of the links $A$. For each face let $r_p$ be the half trace of its lifted holonomy, and let $h_p(c)=1-(-1)^{c_p}r_p$.
* Join faces belonging to a common elementary three-cube. In the radius-five ball at each face minimize the sum of $h_p(c)$ over its binary entries subject to even parity on every three-cube entirely in the ball. Retain only the central bit, and call the assembled field $\hat c$. Reject ties and multiply the integrand by a zero for each violated elementary cube. These are all local operations. Ties are Haar null as in LS139 because distinct plaquette half traces are orthogonal nonzero functions of SU(2) links and analytic, and there are only finitely many changes of lift.
* On acceptance use the bounded-range product $\omega(\hat c)$ in §2 and take
$$
 \mathcal D(\Lambda)=2^{-3v}\int 1_{\rm accepted}\,
         \omega(\hat c)\exp\!\left(-\beta\sum_p h_p(\hat c)\right)\,dA .       \tag{1}
$$
Write $\mathcal N$ for (1) with phase one. Changing the link lifts translates each admissible decision by the same link coboundary, so (1) is well-defined.

For an absolute constant $C$, $q=C v\beta^{12}e^{-6\beta}$ and all sufficiently large $\beta$,
$$
 0\le N-\mathcal N\le qN,\qquad
                 |D-\mathcal D|\le qN\le 8qD .                       \tag{2}
$$
In particular the relative error is $O(m^{-6.7})$ on both $M\times(2M)^3$ and $(2M)^4$ at [AP138](application138.md)'s first finite crossing, $M/m\to T_*\in(0,\infty)$. Indeed NG140 gives $\liminf\beta/\log m\ge4/2.226$ on its stated inputs, and $24/2.226-4>6.7$. The estimate permits isolated negative effective traces at the borderline of [IS140 (1)](isolated140c.md). It requires no strict margin there.

## 2. Local evaluation of the signs

Here are details so that no topological or continuum identification is needed for (1). Compare Anton Kapustin and Ryan Thorngren, [*Topological field theory on a lattice, discrete theta-angles and confinement*, pp. 12–14](https://arxiv.org/pdf/1308.2926#page=12), in particular their four-torus evaluation and the Appendix formula for the Pontryagin square and the product of degrees two and three. We use that local cochain identity, **not** an assumption that the dynamical Wilson law is topological.

Triangulate each unit four-cube by the increasing paths of the 24 coordinate orders. Each simplex uses the order along its path, consistent on shared faces. For a closed cubical bit field $c$, define a simplicial two-cochain $f$ by filling the boundary of each ordered triangle. Replace each directed diagonal by its increasing-coordinate edge path in the cube. The two paths through the intermediate vertex and directly to the end differ by a sequence of adjacent coordinate swaps. Sum $c$ on the squares of the swaps. The result is independent of the filling since the cube has zero second homology and $c$ vanishes on three-boundaries. The same observation for a tetrahedron gives $df=0$. On each original square its two triangles add to the original bit.

Lift $f$ entrywise to integers $a$ using zero and one. On an ordered four-simplex put
$$
 Q(01234)= a(012)a(234)+a(034)\,da(0123)+a(014)\,da(1234).
$$
The product of $i^{\pm Q}$ over simplices, with orientation signs, is $\omega(c)$. Indeed this is $i$ to the integral of $a\smile a+a\smile_1 da$ modulo four. Changing the lift by $2X$ changes the integral by twice the integral modulo two of
$$
 X\smile f+f\smile X+f\smile_1 dX .
$$
Here $da$ is even. The last display is $d(f\smile_1 X)$ modulo two, verified by expanding $(f\smile_1 X)(0123)=f(023)X(012)+f(013)X(123)$ and using $df=0$. Hence it integrates to zero. On the four-torus there is a closed integer lift. In fact the coordinate two-torus periods specify the mod-two class in the exterior algebra on the four circle classes. Take the corresponding sum of integer cup products of coordinate classes and lift the remaining exact difference by a coboundary. The integral of the square of the closed lift modulo four is
$$
            2(z_{01}z_{23}-z_{02}z_{13}+z_{03}z_{12}),
$$
by the exterior product and the evaluation on the oriented torus. Thus the product equals the desired real sign. Only the proof used global periods. Omitting the two terms involving $da$ can change the answer in the local lift, as in the [finite checks](local141.py).

## 3. Error under the original positive mixture

Conditional on the projective links in reference measure, the $4v$ lift signs are independent fair bits. Add the six independent seam bits before Wilson weighting. The resulting unweighted effective word is uniform on all closed two-cochains. Indeed every exact word is reached from the link signs, and the seam representatives span the six remaining classes. The link coboundary has kernel of dimension $v-1+4$ from gauge functions and the four winding bits. Thus the closed space has dimension $3v+3$. The prefactor $8\cdot 2^{-(3v+3)}$ in the raw sum is precisely the factor in (1). In $D$ each word additionally carries its sign from §2. The positive reference for estimating errors is the unnormalized $N$ divided by its total mass.

For $0<u<1$ and any $j$ distinct faces in this mixture,
$$
 E\exp(u\beta\textstyle\sum h_p)\le64(1-u)^{-2j}.
$$
Use the proof of [LS139 (2)](localsigns139.md) on each of the 64 weakened numerators. In the first direction the incident signs are a commuting closing flip. Drop its unitary norm in trace Hölder. Tangential signs stay in the two positive half multipliers, repeated in that direction. In the next direction their incident signs are again a closing flip. The same operation removes them while preserving the previous repetitions. After four directions there are only ordinary translation-invariant couplings and the unchanged weighted mean count of weakened faces. The ordinary bound of LS139 gives the assertion since the sum in the denominator contains the untwisted integral. Dropping all signs by a single homogeneous spectral argument **before** the repetitions would not be justified at general weakened couplings.

A wrong central decision entails a connected disagreement component with at least six faces. In fact a component reaching graph distance five has that size. Otherwise all three-cubes incident to the component are in the tested ball, so its indicator is closed. A nonempty closed set contains a face and at least one other face in each of its four incident three-cubes, all different. A set of size five would be exact, since a nonzero period requires a face in every parallel coordinate two-torus, by [H18 §2](heat18.md). An exact set has even size because a link coboundary changes six faces. This proves the count.

Toggle that component in the minimizing assignment. This preserves every tested equation since all disagreements on a common three-cube are adjacent. As complementary costs sum to two, the sum of **true** costs on the component is at least its cardinality. For each candidate set of size $j\ge6$ this has probability at most $64(\beta^2 e^{1-\beta})^j$, using $u=1-1/\beta$. There are a bounded number of choices per face by fixed radius. A failed global closure already implies a wrong decision. Hence the probability of losing the true word is at most $q$, proving both assertions of (2). In particular for $q<1/8$ under the accepted positive weight the mean sign is at least $1/8-q$. A prediction of the sign from the projective record has error at most $q$ averaged under the joint law. If $\sigma$ is the sign, then $E|E[\sigma\mid A]|\ge1-2q$. Cancellation between opposite signs **at the same exact adjoint record** therefore cannot be the main mechanism.

## 4. A pressure test and its remaining sign

For a fixed spatial cube $(2M)^3$ use subscripts 1 and 2 for periods $M$ and $2M$. Ratios below use **raw** sums. Volume factors cancel. With $q_1,q_2$ from (2), $8q_j<1$, one has
$$
 \frac{\mathcal D_2}{\mathcal D_1^2}\frac{(1-8q_1)^2}{1+8q_2}
 \le \frac{D_2}{D_1^2}
 \le \frac{\mathcal D_2}{\mathcal D_1^2}\frac{(1+8q_1)^2}{1-8q_2}.       \tag{3}
$$
Thus a lower limit **strictly greater than $.957$** for the local ratio in (3) suffices at the indicated crossing by CR141 (4), $M\ge1024$. For clarity the true spectral list uses all time links, gauge projection, both spatial halves and the ordinary Perron divisor $\lambda$ on this spatial box. If $d=D_1/\lambda^M-1$, then
$$
 \frac1{(1+d)^2}\le D_2/D_1^2\le \frac1{1+d}.
$$
These follow from the nonnegative unit-coefficient spectrum in CR141. No positivity of a transfer built from the local complex factors is being presumed.

For [the orientation defect](orientation141.md), $r=BC/A-1$, we obtain a converse estimate. For $r\le1/316$, its high case gives $d\le h+6\Delta/(1-20r)$. Its low case gives $d\le h+12\Delta/(1-8r)$ even before minimizing over the two lists. Hence
$$
             r\le(1+d)^2-1,\qquad
             r\le1/316\ \Longrightarrow\ d\le12r/(1-8r).
$$
The first uses $B,C\le D_1$ in their own orientations and $A\ge\lambda^{2M}$. In particular $r\le1/570$ eventually gives a strictly passing local ratio. A neutral level with $ME\to0$ fails (3)'s sufficient test however small its stationary probability. So does the parity-even massless control of CR141 §5. Here use the sharper bound $D_2/D_1^2\le p^2+(1-p)^2$ from CR141 §2 for $p=1/(1+d)\ge1/2$, with $d\ge21e^{-2\pi}$, and the bound by $p$ otherwise. A finite massive list with large $ME$ can pass. The transfer implication uses space first, then fixed-window limits as in CR141. At other runnings, in particular when $v\beta^{12}e^{-6\beta}$ does not vanish, do not use the local replacement without a fresh estimate.

## 5. The physical rate from local integrals

At the finite calibration of [RC141 §3](rate141c.md) write $S=D_2/D_1^2$, $p=(1+d)^{-1}$ and $\hat S=\mathcal D_2/\mathcal D_1^2$. Then $1-p\le 1-S\le 2(1-p)$ and
$$
 \left|-\log(1-S)-\log(1+1/d)\right|\le\log 2 .
$$
Moreover by [MC141 (1)](motion141c.md) and §4,
$$
 1-S\ge 1-1/\sqrt{1+r}\ \ge c' T^3 e^{-G T}
$$
for $T=M/m$ sufficiently large in its stated range. The last constant is decreased if necessary. At each such fixed physical aspect with $M=\lceil A m\rceil$, (3) gives $|\hat S-S|=O(T^4 m^{-6.7})$. The error divided by $1-S$ even vanishes uniformly for $T_0\le T\le a\log m$ when $0<a<6.7/G$. Thus $0<\hat S<1$ eventually in this window, and the difference of the two log deficits is $o(1)$. By the uniform comparison of $f_M,f_M^D$ in RC141 §1, both rates $\gamma_\pm$ in its (5) are unchanged on replacing $q_m(A)$ by
$$
                       -\frac{\log(1-\hat S)}{A}.
$$
Indeed the error after the inner limit is at most $C/A$. Rounding $T$ to $A$ is harmless by the displayed lower on the deficit. This uses no positive lower on either rate and does not exchange the limits. A mere additive $o(1)$ approximation without the lower on the actual deficit would not justify taking its logarithm.

**Decision.** Test $2\log\mathcal D_1-\log\mathcal D_2<-\log(.957)$ with a fixed margin at a long fixed physical interval. The local sign approximation itself costs a vanishing amount at the calibrated coupling. A constant bulk free-energy estimate gives no such accuracy after subtraction. Exact integration of the signed factor uses the six-bit mixture or the local product, and the two powers of the shorter partition require independent integrations. Sampling the bounded sign under the positive law has bounded variance with nonvanishing mean, but comparing the **positive normalizers** still requires work. Independent uniform link and sign proposals for the underlying mixture can cost $e^{12\beta v}$ attempts per accepted field. Neither a gap nor an interacting construction follows from the error estimate. The branch comparisons were H18, LS139 and the earlier [adjoint construction](adjoint19.md). Main and open PR searches for the Pontryagin square and Wilson heat gave no additional physical upper.
