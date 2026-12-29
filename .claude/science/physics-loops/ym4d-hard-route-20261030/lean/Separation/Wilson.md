# What a missing set of spatial links can hide

These finite-volume estimates are a separate attempt at the missing
Wilson estimate in [the spectral test](README.md). The passage from
the Wilson law to the Lean inputs below is a hand argument. In particular
the spectral test has **not** been met.

## A two-neighbour comparison for prescribed links

Consider the SU(2) Wilson vacuum on a finite periodic spatial lattice
with all periods at least four and coupling $\beta\ge0$. Denote three
consecutive slices in temporal gauge by $U,X,V$ and a physical
test by f. Let P be the normalized vacuum transfer, with stationary
measure ν. Put $\mathcal D(f)=\langle f,(1-P)f\rangle_\nu$.
Time reversal and stationarity give
$\mathbb E(f(X)-f(U))^2=\mathbb E(f(X)-f(V))^2=2\mathcal D(f)$
for a real test. Complex tests split into real and imaginary parts.

Take k specified spatial links I with no two in a common plaquette
and write $Z=X_{I^c}$. Use the real unit quaternions with normalized
Haar measure, so half the real trace of $xy^{-1}$ is $x\cdot y$.
The four spatial staples incident to link i sum to $h_i(Z)$ with
$H_i=|h_i|\le4$. The two temporal staples sum to $w_i=U_i+V_i$,
of length at most two. Given $Z,U,V$ the missing links s have density

$$
 q_w(s) \propto \exp\left(\beta\sum_{i\in I}(h_i+w_i)\cdot s_i\right)
$$

against product Haar. Indeed the three-slice weight is the product
of the two Wilson kernels and the two outside ground-state factors.
The spatial half-weights combine on X. Each remaining plaquette
that uses a missing link gives exactly one of the six scalar products
above by cyclically permuting or inverting the product. This also
explains why no prior independence of U and V given Z is needed.
See [row 1298, (7)](../../library/gap-solve34-astra62.md#L98-L108).

For $0<r\le1$ let $b_r$ be the Haar measure of a closed chordal
r-ball on the unit sphere, independent of its centre by multiplication.
It is positive since finitely many translates of the open ball
cover the compact group. Set

$$
 L(H)=\begin{cases}
 2-H^2/4 & H\le 2,\\
 2/H & H>2,
 \end{cases}
 \qquad
 \delta(Z)= b_r^k\exp\left[-\beta\sum_{i\in I}(L(H_i)+6r)\right].
$$

For almost every z,

$$
 \frac{\delta(z)}{2+\delta(z)}
 \operatorname{Var}(f(X)\mid Z=z)
 \le\mathbb E[\operatorname{Var}(f(X)\mid Z,U,V)\mid Z=z]. \tag{3}
$$

Averaging the right side gives at most $2\mathcal D(f)$ by predicting
with f(U). For fixed k the worst exponential cost in (3) can be
made arbitrarily close to $2k\beta$ by choosing r small before taking
the cutoff limit. Compare the $8k\beta/3$ estimate for general
sets in [row 1315's two-observation argument, (14)–(15)](../../library/gap-solve35-astra62.md#L172-L192).
Here I must be plaquette-separated.

**Proof.** For each coordinate take two fields $a=h+w$ and
$a'=h+w'$ at the same z. Project the candidate point to
$h/\max(2,H)$ and extend it to a unit vector x by adding a vector
orthogonal to $h,a,a'$. There is a fourth dimension. For $H\le2$,

$$ |a|-a\cdot x\le 1+|a|^2/4-a\cdot h/2
       = 1+(|w|^2-H^2)/4\le L(H). $$

For $H>2$ use $2H|a|\le |a|^2+H^2$ to get
$|a|-a\cdot x\le |w|^2/(2H)$. These bounds also hold for $a'$.
On the r-ball about x each loss increases by at most $6r$.
The normalizer is at most $\exp(\beta\sum |a_i|)$ for product
probability measure. Both densities therefore have a common
subdensity of mass at least δ on the product of these balls.
[Staple](Staple.lean) and [Overlap](Overlap.lean) check the geometry
and integral for an arbitrary probability supported on unit links
with the stated ball bound. The product norm in Lean is the maximum
of the Euclidean norms.

Now let $c_y,d_y$ be the mean and variance of the test in posterior y,
where y denotes both neighbours. Integrating
$(c_y-c_{y'})^2\le2((f-c_y)^2+(f-c_{y'})^2)$ against the smaller
density gives $\delta(c_y-c_{y'})^2\le2(d_y+d_{y'})$. Average over
independent y and y' at fixed z to get
$\delta\operatorname{Var}(c_y)\le2\mathbb E d_y$. Adding back
the conditional variance gives (3). See [Variance](Variance.lean)
and [Redraw](Redraw.lean). The centered mean and the error integrals
appear explicitly in the latter. At a fixed grid the tilt densities
are uniformly bounded above and below by positive constants, so
square integrability on almost every fibre suffices.

For example, if $k=5,\ H_i\ge19/5,\ r=1/1000$ the sum in the
exponent is at most $5(10/19+6/1000)<8/3$. For
$\beta/\log n\to11/(3\pi^2)$ the inverse comparison constant is
$o(n)$ there. This arithmetic is checked by `five` and `budget`.
[Row 1298, (8)–(10)](../../library/gap-solve34-astra62.md#L109-L142)
already yields the five-link conclusion about low energies using
one neighbour. Its bad-exterior argument applies verbatim here.
A small H implies at least one incident spatial face has deficit
greater than $1/20$ for every completion. Repeated marks bound
its mass in unit vectors of bounded physical energy by a quantity
tending to zero. The additional content of (3) is a direct comparison
with the variance after **both** neighbours have been revealed.
The deterioration with k remains.
