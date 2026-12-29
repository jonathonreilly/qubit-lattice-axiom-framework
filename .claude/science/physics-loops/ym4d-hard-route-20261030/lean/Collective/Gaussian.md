# A mean action estimate for the high-noise end

The separate [signed estimate](Cubic.md) builds on this
construction and improves the range of (G7) to $\alpha<1/3$.
This version gives a comparison using only one-face tails.

This argument builds on the open-box comparison of
[row 1151](../../library/gap-solve5-astra62.md#L266-L276) and the
conditional two-cut comparison in
[gap-solve45](../../library/gap-solve45-astra62.md#L26-L46).
It uses the same positive link law. It changes the estimate of
the entropy relative to a Gaussian. The previous comparison keeps
a uniformly small chart on good boxes and uses a replacement
elsewhere. Here an upper bound on the **mean log density** permits
principal logarithms everywhere off a null set. A small chart
suffices for the separate lower bound on normalization.

Use either opposite-slice law of [Heat.md](Heat.md). Put
$4\mid n$, $N=n^3$, $T=n/2$, $V=NT$, $\beta\to\infty$ and
$\beta\le C\log n$. Write $W_s$ for the heat output at the first
slice, Y for the full opposite slice. For either the ordinary
or neutral law the proposed estimate is

$$
 I(W_s;Y)\le C_1 N e^{-15s}
     + C_1\frac{N e^{-12s}}{\beta^2}\frac{(\log\beta)^2}{\beta^{1/6}}
                       \qquad (s\ge s_0).                      \tag{G1}
$$

The constants can be increased for sufficiently large cutoffs.
In particular $I(W_s;Y)\to0$ at

$$
 s=s_\alpha=\tfrac1{12}\log(N/\beta^{2+\alpha}),
                    \qquad 0<\alpha<1/6 .
$$

The earlier ordinary estimate used $\alpha<1/12$.
The proof below is by hand with [Lean checks](Curl.lean) of
the path, noncommutative product and action errors. It imports
the periodic marked-face estimate, Gaussian transport inequality
and large-time orbit expansion specified below.

## 1. The reference law and a path estimate

Use $e^{-\beta(1-w)}$ per face. For the neutral law insert
independent uniform spatial center actions before averaging the
path weights, one at the last step of each half. Include both
sign triples in the probability space and normalize only after
weighting. In the ordinary law use identity signs. Denote the
appropriate normalizer by Z and the ordinary one by $Z_{\rm per}$.
The neutral one is at least $Z_{\rm per}/8$ by positivity of
all twisted integrals and the probability $1/8$ of trivial net
twist. Between any two opposite slices the two time arcs each
contain exactly one of these signs in the neutral case. Commuting
the center action through a full step therefore gives the same
joint density of the two slices at every temporal translation.
The same reasoning applies to spatial translations, since two
choices of coordinate cut differ by a vertex gauge. Each joint
density is invariant under separate endpoint gauges.

We use $\mathbb E(\beta(1-w_q))^j\le C_j$ for internal faces
away from the sign steps and for all spatial faces, with an
exponential tail uniform at large $\beta$. In the ordinary case
this follows from [the marked estimate](README.md#4-composition-and-exceptional-exteriors)
with a single mark. In the neutral case put the marked face in
an ordinary half by moving the signs away by changes of variables.
Spatial faces are unchanged. For an internal temporal face,
combine the two seams by flipping all spatial slices on the arc
away from the face. The face then has its original untwisted
value. The half with the insertion $e^{c\beta(1-w_q)}$ has
squared Hilbert–Schmidt norm at most $C Z_{\rm per}$ by reflection
and Cauchy–Schwarz on the two reflected marks, taking $2c\le1/8$.
The other half has squared norm $Z_{\rm per}$. Pair with the
unitary net twist and divide by Z. This gives the claimed tail.

Let $b=\lfloor\beta^{1/6}\rfloor$. In the two open halves tile
disjoint vertex cubes with b vertices per side, omitting the two
cut slices and the leftover strips. All internal faces avoid the
signs. The number of omitted vertices, crossing faces, joining
links and boundary tangents together is $O(V\theta)$ where
$\theta=b^{-1}+b/n$. Fix a tree gauge independently on each cube
by transport from a corner along positive coordinate paths in
the order 1,2,3,4. Haar on all remaining links stays product.
For example, keep the tree products as extra coordinates.
At fixed products the other links are just left and right
translations, including all joining links. The action is independent
of the extra gauge coordinates. This change leaves the two cut
configurations unchanged.

For a free internal link write z for its principal imaginary
quaternion logarithm, with $|z|\le\pi$. For the excluded point
$-1$ take any convention. It has zero probability. Tree links
have $z=0$. Write $c_q=|1-U_q|$ for face chords. The change of
path on appending one link requires at most $3b$ adjacent step
interchanges to restore coordinate order. The interchanged faces
are distinct, since the appended step crosses each later step
once on a monotone path. Hence

$$
 |z_e|\le \tfrac{\pi}2\sum_{q\in P_e} c_q,\quad |P_e|\le3b,
 \qquad \mathbb E|z_e|^4\le C b^4/\beta^2.                    \tag{G2}
$$

The last inequality uses $(\sum c_q)^4\le |P_e|^3\sum c_q^4$
and the individual face moments. There is no independence
requirement on these plaquettes.

Write D for signed linear curl on the free links, K for $D^*D$.
Linearizing the path argument at identity gives
$|z_e|^2\le 3b\|Dz\|^2$. Indeed the linear circulation is a sum
of the same face circulations with signs. Thus K is positive
definite, $K\ge c b^{-5} I$ by summing over edges, and $K\le24 I$
by counting at most six incident faces. These conclusions persist
if any further links are fixed to zero.

## 2. Average action error

For one face let $r=\sqrt\beta c_q$ and $l=\sqrt\beta|(Dz)_q|$.
A reversed link uses the negative logarithm. For a quaternion
exponential $u=\exp(z)$,
$|u-1|\le |z|$ and $|u-1-z|\le |z|^2/2$ by integration twice
along the unitary path. Multiplying in order gives

$$
 |r-l|\le E_q=\tfrac{\sqrt\beta}2
                 \left(\sum_{e\in\partial q}|z_e|\right)^2 .
$$

Indeed for a first factor u, remaining product P and remaining
linear sum S, the remainder is
$u(P-1-S)+(u-1-z)+(u-1)S$. Induction proves the bound without
commutation. By (G2) we have $\mathbb E E_q^2\le C b^4/\beta$.
Since $\mathbb E r^2\le C$,
$|r^2-l^2|\le2r E_q+E_q^2$ gives

$$
 \mathbb E |r^2-l^2|\le C(b^2/\sqrt\beta+b^4/\beta).          \tag{G3}
$$

[Curl.lean](Curl.lean) checks these comparisons from the individual
input bounds. In particular a small maximum over every site of
a box is unnecessary in (G3).

## 3. A lower bound on Z

Take as reference the product over retained cubes of their full
tree-gauge Gaussians with precision $\beta K$ in each of three
colors. Let $Z_G$ be the product of their unnormalized Gaussian
integrals including the tangent Haar constant $c_H=1/(2\pi^2)$
per free link. External links and signs retain their original
probability reference measures. We need

$$
 \log Z_G-\log Z\le C V(\theta\log\beta+b/\sqrt\beta).         \tag{G4}
$$

It suffices to prove this for the ordinary integral, paying at
most $\log8$ extra. In each Gaussian first set all free boundary
tangents to zero. The change of log normalizer is at most
$C b^3\log\beta$ in absolute value per box. Indeed the removed
Schur complement has eigenvalues between $c b^{-5}$ and 24
before the common $\beta$ by minimizing the quadratic form
over the kept variables. There are $O(b^3)$ removed links.

Under this restricted Gaussian each scalar coordinate has variance
at most $3b/\beta$ by the linear path estimate and quadratic
duality. Each component of Dz has variance at most $1/\beta$
by the projection onto the curl image. Truncate the Gaussian
of each box to $|z_e|\le1$ at all its remaining links. This
costs at most $\log2$ per box for large b by a union bound
$C b^4 e^{-c\beta/b}$. Individual nonnegative moments on that
box increase by at most a factor two. Thus the mean discrepancy
of the Wilson and quadratic actions per face is at most
$C(b/\sqrt\beta+b^2/\beta)$, using the product estimate in §2
with l in place of r and the Gaussian fourth moments. The log
Jacobian loss for exponential coordinates on this chart is at
most $C|z_e|^2$ per link, of mean $O(b/\beta)$.

Allow the boundary tangents and all external links to vary in
Haar caps of radius $\beta^{-1}$ about identity. This costs
$O(V\theta\log\beta)$ in log volume. At identity all omitted
plaquettes are flat, since every internal edge of a crossing
face is a boundary tangent. Varying these cap links changes the
exponent by at most a constant per incident face by the Lipschitz
bound for a plaquette, and only $O(V\theta)$ faces meet them.
Jensen applied to the ratio of the two weights in this trial
region gives (G4), including the Gaussian truncation costs. A
lower bound using a single event that all boxes pass with
probability at least one half has not been used.

## 4. Conditional entropy and coupling

Compare the full true law in these tree coordinates to the
reference of §3. Its log density ratio is
$\log(Z_G/Z)$ plus the sum of the internal action differences
$(l^2-r^2)/2$, minus the nonnegative omitted actions, plus the
internal log Jacobians. With the tangent constant already included
in $Z_G$, each Jacobian is $(\sin|z|/|z|)^2\le1$. Equations (G3)
and (G4) therefore give

$$
 D_{\rm KL}(\text{true}\Vert\text{reference})
   \le C V\left(\theta\log\beta+b^2/\sqrt\beta+b^4/\beta\right)
   \le C' V\,\Delta,\qquad \Delta=\beta^{-1/6}\log\beta.       \tag{G5}
$$

This compares the true law directly with the **unrestricted**
Gaussian. The truncation in §3 served only to bound Z. Absolute
continuity holds in this direction. All quantities are integrable
at a fixed grid, including the logarithmic singularity of the
Jacobian at $\pi$, by the Haar volume factor there.

Let C now denote the two raw spatial cuts and the two seam signs.
The reference assigns them their original independent Haar and
sign laws, independent of the internal Gaussian. Whiten the true
first-half tree array by $U=\sqrt\beta K^{1/2}z$ box by box.
By marginalization and the entropy chain rule, the conditional
relative entropy of U against a standard Gaussian, averaged over
the **true** C, is at most the right side of (G5).

Use the triangular Gaussian transport inequality as proved in
[gap-solve45, (4)](../../library/gap-solve45-astra62.md#L76-L84).
It couples U to a standard Gaussian G at mean squared Euclidean
cost at most twice this conditional entropy. The conditional
densities here are bounded relative to the Gaussian at fixed
grid because the tree logs have bounded support and the true
weights are bounded above and away from zero before transforming.
The earlier one-dimensional quantile construction applies also
to densities that vanish and gives measurable couplings. Fill
in the other first-half variables by disintegration. Sample the
second half independently of this coupling given C, as allowed
by the Wilson factorization at the two cuts. Then G is independent
of the whole opposite half and C, and
$\mathbb E|U-G|^2\le C_2 V\Delta$.

## 5. Approximating the action array on a random slice

Choose an independent uniform time strictly inside the first
half and take X there, Y opposite, translating labels back.
One can keep the raw fields before tree gauge for this purpose
by restoring the gauge variables. The true pair has the prescribed
joint law for each shift by §1. For each spatial face q on X
let $A_q=\beta(1-w_q)$. Set $B_q=0$ for omitted faces. On internal
faces put

$$
 B_q=\min(|(D K^{-1/2}G)_q|^2/2,M),\qquad 1\le M\le\beta.
$$

B is independent of Y, including after averaging the shift since
the law of Y does not depend on it. Since $D K^{-1/2}$ is an
isometry into the space of face cochains, the sum of squared
errors in the linear radii on all internal faces is bounded by
$|U-G|^2$ for the first half. The discrepancy between the true
and linear radii has mean square $O(b^4/\beta)$ per face by §2.
Clipping $x^2/2$ at M on the nonnegative axis gives Lipschitz
constant $\sqrt{2M}$. The true clipping tail costs $C e^{-cM}$ in
mean square by §1. Each omitted face costs $O(1)$ and their
fraction after averaging the time is $O(\theta)$. Dividing by
the number of possible times, of order T, gives

$$
 \frac1N\sum_q \mathbb E|A_q-B_q|^2
 \le C_3[M(\Delta+b^4/\beta)+\theta+e^{-cM}].                 \tag{G6}
$$

## 6. The observation channel and the unresolved interval

Apply a fresh independent Haar vertex gauge to X before noising.
This leaves the observed joint law with Y unchanged. For a fixed
order, assign every spatial square to its last edge. For each
reference array B use the sequential Haar densities, with $z_q$
the observed plaquette and $\chi_2$ the ordinary trace,

$$
 1+2e^{-6s}\sum_{q\ {\rm assigned\ here}}
                 (1-B_q/\beta)\chi_2(z_q).
$$

Each new variable integrates to one because each square uses
the new link once. At most four squares occur, so the densities
are at least $1/2$ for large fixed $s_0$ and $s\ge s_0$.
By [row 1337, (4)](../../library/gap-solve44-astra62.md#L55-L71),
the actual conditional output density at fixed input differs
by at most
$C e^{-15s/2}+C(e^{-6s}/\beta)\sum_{q\ {\rm assigned\ here}} |A_q-B_q|$.
This is a property of the Haar gauge and heat channel on one
configuration and applies also under the neutral law.

For densities a and d with $d\ge1/2$ use
$D_{\rm KL}(a\Vert d)\le2\int(a-d)^2$. Sum by the entropy chain
rule and average under the common coupling of X,B,Y. Marginalizing
X,B gives a comparison to an output independent of Y. Its relative
entropy bounds mutual information since the difference is the
relative entropy of the output marginal against the reference.
This gives
$C N e^{-15s}+C(e^{-12s}/\beta^2)\sum_q\mathbb E|A_q-B_q|^2$.
In (G6) take $M=K_0\log\beta$ with $cK_0>1$. This proves (G1).
At $s_\alpha$, the first cost is $O(N^{-1/4}\beta^{5(2+\alpha)/4})$
and the other is $O(\beta^{\alpha-1/6}(\log\beta)^2)$. Both vanish.

By Pinsker and the two-copy argument in [Heat.md](Heat.md), this
implies $A(s_\alpha)\to1$ for either choice of trace. With
$v=1/(\beta^2\sqrt N)$ the two calculations together give

$$
 1-Z_{2T}/Z_T^2=\int_v^{s_\alpha}A'(s)\,ds+o(1),
 \qquad 0<\alpha<1/6.                                        \tag{G7}
$$

The time variable here is **observation noise**. In particular
(G1) is not a decay estimate in physical separation. Even the
first term $N e^{-15s}$ in its upper bound diverges at fixed s.
The small-noise bound is also vacuous at fixed s. I have no
bound below $1/1651$ for the ordinary integral in (G7) at any
permitted physical size. The neutral calculation at $T=n/2$
does not give the much shorter-time test (P3) either.
