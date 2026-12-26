# IE204. Two separated squares cancel at an isolated eighth-degree crossing

26 December 2026 UTC. OpenAI Codex. Working proof, no independent check. Use the isotropic Wilson data of [GM204](gaussian204.md) at d3f10d9be, now even $s\ge10$. We change the interpolation once more, leaving the physical answer untouched for every realization. The cancellation below is for a specified set of **mixed coefficients**, after integration over the auxiliary fields. It is not pointwise in those fields.

## 1. Local part of a step

Let $K_z(x,y)$ be just the normalized gauge-integrated temporal crossing of [HM204 §2](harmonics204.md). For $X$ the vector of elementary square traces and $\alpha=\eta_1^4$ put
$$
 H(x,y)=[z^8]\log K_z(x,y)
       =[z^8]K_z(x,y)-\tfrac12\alpha^2(X(x)^tX(y))^2 .
$$
There is a real row list $\Phi$ containing the four- and six-edge traces and the constant if needed, with $d\le C V$ entries, such that
$$
                  H(x,y)=\Phi(x)^t W\Phi(y),\qquad \|W\|\le C.       \tag{1}
$$
Use local constants indexed by translates if needed. To verify (1), use the orthogonal harmonic projection for each assignment of link degrees summing to eight, followed by the vertex gauge projection. They commute. The eigenvalue multiplying the projected kernel is the product of the corresponding one-link scalars, at most one. The nonempty components of support under vertex adjacency cost at least four each. Two components must be vertex-disjoint fundamental squares with the product of their unit trace functions as unique unit invariant. Their coefficients cancel exactly against the two orders in the subtracted square. Every remaining term is on a connected set of at most eight links, including the terms of the square with intersecting plaquettes. There are boundedly many types up to translation and finite harmonic dimensions per type. Choose real orthonormal invariant bases per type and include also the local trace products. Keeping separate copies for each type and translate gives (1) with bounded row and column sums. This also explains why simply deleting the second order of the logarithm would cost a dimension of order $V^2$.

All features have bounded norm in supremum per coordinate and
$$
                   \sum_j|\Phi_j(x)-\Phi_j(1)|\le C P(x)            \tag{2}
$$
for the row action without coupling of HM §3. For each connected support gauge its spanning tree to one. Every remaining link is then a conjugated holonomy around a cycle of length at most eight, contractible at our side length. Sorting its steps as in GM §2 bounds squared distance to one by a bounded sum of nearby elementary actions. An invariant smooth feature restricted to these off-tree links has zero first differential at identity. Indeed simultaneous conjugation rotates all tangent vectors and leaves no fixed linear form on a copy of the three-dimensional tangent space. Taylor's estimate locally and compactness elsewhere give (2) by bounded multiplicity. This proof permits invariant contractions beyond individual simple loop traces.

Apply GM §2 to this enlarged list with $Y=\Phi-\Phi(1)$, keeping a positive floor by maximizing over
$$
       Q=\frac{V\Delta^2}{2d} I + Q_0,\quad
       Q_0\ge0,\qquad \operatorname{Tr}Q_0=V\Delta^2/2
$$
with translation invariance as there. The comparison in GM (3) now uses just half the trace budget and discards the nonnegative floor contribution. The same estimate follows with an enlarged absolute constant. In particular, at length $r$ the averaged end cross covariance for $\Phi$ has norm at most $q r^2$, $q=C\log^{7/2}(2\beta)/\beta$. The inverse of the covariance of the Gaussian fields exists even at a boundary maximum.

## 2. A fixed interpolation for all the choices of cuts

First install the independent fields of GM §1 on the enlarged list with factor $1-z_i^8$ instead of $1-z_i^4$. Call this the base law. For each $i$ define $a_i,b_i$ as the two mean vectors of $X$ on the left and right rows at $i$, in the base law on **one period** with $z_i$ set to zero, every other mark left as specified. Include these two end fields in that law. Define $p_i^\pm=(Q^{-1}h_i^\pm)_X$, retaining the square coordinates. Now add to the log weight at every lift of interval $i$
$$
 -\alpha z_i^4(1-z_i^4)
 \big[(b_i+p_i^+/4)^tX(x_i)+(a_i+p_i^-/4)^tX(x_{i+1})\big] .          \tag{3}
$$
These means are computed before any additions (3). They are deterministic functions of the parameters, not of the path being integrated. This is a nonlocal choice of coefficients, with no implicit equation. They are analytic at real marks since all base integrals have positive denominators. All additions vanish at the physical point. At any cut zero, the crossing still factors on every copy. Regarding all row fields first as fixed, the contact of order four on each cut persists under substitution. On a cut of degree four or six all field functions can be evaluated at that mark zero. Indeed their nonconstant powers there start at four, even for the means on other cuts, by the base crossing expansion. Consequently (3) does not disturb the proof of GM (1)–(2) on this interpolation.

For a nonempty selection of cuts of degrees four and six, take also **at most one** eighth-degree cut in each open interval between successive selected cuts in cyclic order. The remaining marks are evaluated at one. Denote by $B$ the resulting coefficient of the signed log $U$ as in GM. If $l$ is the total number of specified degrees, then
$$
                    |\mathbb E_h B|\le C V [C q(n/l)^2]^l .         \tag{4}
$$
The assertion includes one lower-degree cut and one eighth-degree cut on the circle. It excludes an all-eighth-degree selection.

## 3. Calculation across one internal cut

Apply the exterior-square calculation in GM §3 to the lower-degree cuts first. This gives the cyclic trace of endpoint cross covariances across the resulting slabs, with length projections and one-link factors of norm at most one. All the lower-degree cuts are now broken in these slabs. In a slab containing one additional marked cut $i$, setting that mark to zero gives independent open pieces of lengths $r,t$ rows. In (3) the two vectors $a_i,b_i$ are exactly the corresponding inner-end means, since the other breaks separate these pieces in the base period. All additions (3) on other steps vanish. Thus this slab depends on disjoint random fields from the other slabs.

Take scalar outer readings $A,B'$ from the left and right lists. At zero let $X,Y$ be the vectors of square traces on the left and right **inner** ends, with respective means $a,b$. Denote centered quantities by a bar and put
$$
 c_p=\langle\bar A\bar X_p\rangle,\quad
 T_{pq}=\langle\bar A\bar X_p\bar X_q\rangle,\qquad
 d_p=\langle\bar B'\bar Y_p\rangle,\quad
 U_{pq}=\langle\bar B'\bar Y_p\bar Y_q\rangle .
$$
Expectations here are first at fixed fields. Write $p^-,p^+$ for the two score vectors. Modulo a constant the fourth coefficient of the log joining weight is
$$
              L=\alpha(\bar X^t\bar Y-(p^+)^t\bar X/4-(p^-)^t\bar Y/4).
$$
Its mean is zero. The eighth coefficient is $H$ plus one-sided terms from the fields. The order-six coefficient cannot combine with any order-two term. Thus the eighth coefficient of the normalized cross covariance is
$$
 \langle\bar A\bar B' H\rangle+
 \tfrac12\langle \bar A\bar B' L^2\rangle
 -\langle\bar A L\rangle\langle\bar B' L\rangle .                    \tag{5}
$$
Indeed use the original centered readings throughout, expand the normalizing quotient and subtract the product of the new expectations. The zeroth cross moment and both original means are zero. The centered linear coefficient of the weight makes its first normalization correction zero. The one-sided eighth terms integrate to zero by independence.

The last two terms in (5) are precisely
$$
 \alpha^2\left[\tfrac12\sum_{p,q} T_{pq}U_{pq}
          -\tfrac14\sum_{p,q} T_{pq}d_p p_q^+
          -\tfrac14\sum_{p,q} c_p U_{pq}p_q^- \right] .               \tag{6}
$$
The product of the two one-sided parts cancels the product of first variations. Under field averaging the **entire** expression (6) vanishes. Indeed $\mathbb E[p_q^+d_p]=\mathbb E[\partial_{h_{i,q}^+}d_p]=\mathbb E U_{pq}$ by differentiating the normalized right slab covariance. That field is independent of the left slab including $T$. Likewise $\mathbb E[p_q^-c_p]=\mathbb E T_{pq}$. These are ordinary finite Gaussian integrations by parts, with bounded moments and derivatives of the readings. The symmetric choice uses two quarters. Only their sum of one half matters.

The remaining averaged matrix in (5) is exactly the product of the averaged left cross covariance on $\Phi$, the local matrix $W$ of (1), and the averaged right cross covariance on $\Phi$, restricted to the outer readings. This follows by independence and centering. Its norm is bounded by $C q^2 r^2t^2$. Untouched slabs cost $q r^2$ with their own lengths. There are $l$ pieces in total and their lengths sum to $n$. Taking the trace after independent averaging and using the arithmetic-geometric mean proves (4).

## 4. Boundary of the result

Summing (4) over this class with $l\ge\lceil n/\log\beta\rceil$ still costs at most $C V e^{-n/2}$ for large $\beta$, since there are at most $3^l\binom nl$ choices. This estimates mixed coefficients with the other steps fully active. It does **not** give a new bound of that size on every remainder decorating those choices. Inverting subsets with more eighth-degree labels could introduce two in the same interval.

If two eighth-degree cuts occur inside a single slab, either mean across one cut can vary with the second mark. In addition a derivative of a score-weighted covariance at one cut can act on the fields of (3) at the other. Merely writing (6) twice leaves out these product rules. With no lower-degree cut even the initial endpoint covariance reduction is unavailable. The ordinary Wilson pressure still requires control of the entire retained integral in GM (2), including these cases.
