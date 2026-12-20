# SH110. A Wilson row with most angular readings taken together

20 December 2026 UTC. Working argument, independent checking open. Pure isotropic four-dimensional Wilson SU(2) with probability Haar, coupling $\beta\ge2$ and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. Continue [BA109 §§1–3](balance109.md). There is a choice of local gauge-invariant angular sums for which **all** their restarted bias charges, including the first coarse split in each region, are small. The same sums must be read before their shared input angles. We also give a lower bound on the number of shared angles required by this uniform comparison. Its conclusion has no decay in the physical time.

## 1. Which part of a row can be read

Write $V=n^3$, $N=3V$, $n\ge4$. Fix a block size $M$, $0<\delta\le1/100$, and $1\le l<M$, $r=M-l$. The estimates hold for sufficiently large absolute $C$ when
$$
 M\ge(C\beta)^{16},\qquad
 l\ge C\left[\frac{M\log(C\beta)}{\log M}+
                      \beta^2\log(1/\delta)\right].                   \tag{1}
$$
Within a block of $M$ links take the same one of the three spherical angles of each link, rescaled to $[0,2\pi)$. Denote the list by $x$. There is a fixed sign matrix $A$ of shape $r$ by $l$ such that we can read
$$
 y_i=x_i+\sum_{j=1}^l A_{ij}x_{r+j}\pmod{2\pi},
 \qquad 1\le i\le r .                                                \tag{2}
$$
Keeping $x_{r+1},\ldots,x_M$ as well makes this a bijection up to null boundaries. The determinant is one. The coefficients in both directions are bounded by one.

To choose the links, fix a spatial spanning tree in the row and gauge it to identity from one basepoint. Use the imaginary parts of two other links in this gauge to select a frame by Gram–Schmidt and the oriented cross product. The exceptional collinear case has probability zero by absolute continuity. The residual conjugation rotates the frame and all imaginary parts together. The remaining $2V-1$ quaternions in this frame are thus gauge invariant. Conditional on the tree and these two links, the changes of coordinates on remaining links preserve product Haar. Color the remaining links so no plaquette contains two of one color. Each has at most twelve spatial conflicts, so thirteen colors suffice. In each color take disjoint blocks of $M$, leaving fewer than $13M$ links overall. Form three groups (2) per block, one for each angle.

The construction can instead be made local. Partition each axis into intervals of lengths in $[D,2D)$ with integer $4\le D\le n$, using $\lfloor n/D\rfloor$ intervals. Use an internal tree and two frame links separately in each box. Discard the interbox links for this count, including the cuts at the seam. A box of volume $v$ has $3v-O(v/D)$ internal links. The number of links put in blocks is at least
$$
                  2V-O(V/D+MV/D^3).
$$
Now each reading uses a box of diameter $O(D)$ in lattice units.

Process groups in any fixed order, each in one uninterrupted sequence of splits, before reading the shared angles of that group. In particular one can do all the groups first. Within each group use any finite number of [BA109 (5)](balance109.md) median-of-three splits on the outputs, drawing fresh restricted circles as there. The choice of next output and stopping can depend on the preceding readings. Then
$$
 \boxed{\displaystyle
    \sum_{\text{group steps}} E J_v\le C(V/M)\delta^2,\qquad
    \sum_{\text{group steps}} E L_v\le C(V/M)\delta^2 .}              \tag{3}
$$
Here $J_v$ integrates the squared bridge bias over reference quantiles and $L_v$ is the expected log purity decrease. Both include the prescribed restarts. There is no factor for the depth or the number of outputs per group. This concerns an order of observation. It makes no assertion for first resolving all the shared angles and then reading (2).

## 2. Uniform angular cancellation with the Wilson weights

In the ordinary period $B$ law, or given both quarter rows of the period $2B$ law, fix all spacetime links except the selected block in the measured row. Here $B\ge4$ is even. Fix also the two other angles at each selected link. For spherical angles $\theta,\varphi,\psi$ use $x=2\theta,2\varphi,\psi$ respectively. The conditional densities in the block are independent and have the form, with respect to $dx$,
$$
        \rho(x)=g(x)/Z,\quad g(x)=\sin^a(x/2)e^{F(x)},\quad
        a=2,1,0,\qquad |F'|+|F''|\le C\beta .                       \tag{4}
$$
Indeed no face contains two selected links. Each of the six face terms involving one is a linear form on the unit quaternion of norm at most $\beta$ plus a constant, also after left and right rotations. The two temporal neighbors and connecting links are included in this conditioning. The exponent is periodic for $a=0$. Restrictions on other groups depend only on the fixed data, including other angles when they use the same block. Integrating the fixed data later permits different mixtures under the two laws.

For the Fourier coefficients of each probability measure a common envelope is
$$
 w(0)=1,\qquad w(k)=\min(1-c/\beta^2,C\beta^2/k^2)
                         \quad(k\ne0),\qquad \sum_k w(k)\le C'\beta .
$$
To check this, integrate on an interval of length $c/\beta$ toward the middle from any point. The sine is at least a fixed fraction of its initial value and the exponential changes by at most a constant factor. This gives $\sup\rho\le C\beta$. For any nonzero integer $k$, at most half the probability of $kx\bmod 2\pi$ lies in an arc of radius $c/\beta$ around the phase of its mean, by choosing $c$ small. The real part after rotation gives the first bound. For the second, at distance at least $1/\beta$ from both endpoints, $|g''|\le C\beta^2g$. Within $1/\beta$ of an endpoint, $e^F/Z\le C\beta^{a+1}$ by integrating at distances $1/\beta$ to $2/\beta$ from that endpoint. Differentiating gives $|g''|/Z\le C\beta^3$ there and endpoint derivatives bounded after normalization by $C\beta^2$. The periodic density is continuous. Two integrations by parts including the possible derivative jump give the claimed tail. Summing below and above $\beta$ gives the last estimate.

Take independent fair entries of $A$ temporarily. For any $k\in\mathbb Z^r$ of support size $s>0$, a column gives
$$
     E w((A^t k)_j)\le \min(1-c'/\beta^2,C'\beta/\sqrt{s}).
$$
Fixing all but one active sign shows that zero has probability at most half. Also every atom has probability at most $C/\sqrt{s}$. To see this, absorb the signs of the nonzero $k_i$ into the random signs. Positive-sign subsets giving the same sum of positive weights are incomparable by inclusion. In a uniformly random permutation at most one is an initial segment, and each occurs with probability at least $1/\binom{s}{\lfloor s/2\rfloor}$. Use the central binomial bound, then sum $w$ over the atoms.

For every choice of the conditional densities in (4), the absolute Fourier coefficient of the joint output at $k$ is bounded by
$\prod_i w(k_i)\prod_j w((A^t k)_j)$ by independence. The expected sum of these **envelopes** over $k\ne0$ is at most
$$
   \sum_{s=1}^r \binom rs(C'\beta)^s
             \min(1-c'/\beta^2,C'\beta/\sqrt{s})^l .                \tag{5}
$$
For $s\le\sqrt M$ the sum is at most $\exp(C_1\sqrt M\log M-c_1l/\beta^2)$. For larger $s$ it is at most $\exp(C_2 M\log(C_2\beta)-c_2l\log M)$ by (1). Both are at most $\delta/2$ upon fixing $C$ large, since $\sqrt M\log M$ is then absorbed by a small constant times $M/(\beta^2\log M)$. Choose a single matrix with sum at most $\delta$. Absolute Fourier convergence gives a joint density in $[1-\delta,1+\delta]$ relative to product uniform measure for that matrix. The choice works simultaneously for all exterior fields where the frames are defined. Averaging preserves the interval, including after conditioning on any earlier groups of positive mass. No independence of the mixtures is used.

## 3. Charging a whole group under the restarted law

For clarity write $T$ for the symmetric Wilson transfer with temporal integrations and half the spatial cost at both ends, $R=T/\|T\|$, $G_B=\log\operatorname{Tr}R^B$. In BA109 the reference row law $\nu$ is the period $B$ law, and $Z$ denotes both quarter rows at period $2B$. Given $Z$, the two opposite midpoints are independent draws of the same bridge. At each visited prefix $v$, condition both to lie in $v$, drawing the circle afresh. This weights the original law of $Z$ by the **square** of the probability that a midpoint lies in $v$. Follow the first midpoint to choose a child.

Fix the prefix at entrance to a group. Freeze this conditional law of $Z$ and use its real $L^2$ inner product until the group ends. For an event $E$ on the outputs write $p(E)$ for its reference probability given the entrance prefix, $P_Z(E)$ for its probability under a single bridge restricted to that same prefix. By §2, whenever $p(E)>0$,
$$
        r_E=P_Z(E)/p(E),\qquad |r_E-1|\le3\delta .
$$
At a current event $E$ the restarted law of $Z$ has density $r_E^2/\|r_E\|^2$ relative to the frozen law. Split into $E_0,E_1$ with $p_b=p(E_b)/p(E)>0$, $p=p_0$, and put $D_b=r_{E_b}-r_E$. We have $\sum_b p_bD_b=0$. The child transition $q_b$ and the mean squared bias $h$ of the probability of child zero satisfy
$$
 q_b=p_b\left(1+\frac{\langle r_E,D_b\rangle}{\|r_E\|^2}\right),
 \qquad h=\frac{p^2\|D_0\|^2}{\|r_E\|^2}.
$$
Indeed the restricted bridge probability is $p_b r_{E_b}/r_E$ before averaging. This retains its variance as well as the marginal change.

For $U(E)=\|r_E-1\|^2\le9\delta^2$, expansion gives
$$
 \begin{aligned}
 \sum_b q_b U(E_b)-U(E)
 &\ge\left(1-\frac{2\|r_E-1\|+\max_b\|D_b\|}{\|r_E\|}\right)
                           \sum_b p_b\|D_b\|^2\\
 &\ge \tfrac12\|r_E\|^2\,\frac{h}{p(1-p)} .                         \tag{6}
 \end{aligned}
$$
Use the zero weighted sum to cancel the linear term at probabilities $p_b$, then $|q_b/p_b-1|\le\|D_b\|/\|r_E\|$. The factor in parentheses is at least half. The sum of the two squared increments is evaluated using $pD_0=-(1-p)D_1$.

Thus the expected sum of $h/[p(1-p)]$ through the group is at most $C\delta^2$, by telescoping from $U=0$. The local inequality [BA109 (2a)](balance109.md) gives $0\le L_v\le 2h/[p(1-p)]$. For median-of-three splits, condition on the visited cell and the output chosen before the fresh threshold draws. The reference quantile $p$ has density $6p(1-p)$ so the expected normalized bias is exactly $6J_v$, where $J_v=\int_0^1 h(t)\,dt$ with the split at reference quantile $t$. These arguments give (3) after summing over at most $6V/M$ groups. Capping a stopping rule and using nonnegativity gives the same estimates for almost surely finite lengths. In particular the common posterior never has to be replaced by independent exteriors.

## 4. The dimension still needed and the heat test

The order $M\log\beta/\log M$ in (1) is necessary up to constants for this uniform signed shear when $\beta$ is large and $l\le M/2$. Consider the first polar angles and exterior links tending to identity through configurations with defined frames. Tree products tend to identity at fixed box size and conjugating a near-identity quaternion preserves that property. For each selected link the six faces give in the limit the density proportional to $\sin^2\theta\exp(6\beta\cos\theta)$. The rescaled $x_i=2\theta_i$ are independent with variances at most $C/\beta$, by $1-\cos\theta\ge c\theta^2$ and a denominator bound from $0\le\theta\le\beta^{-1/2}$. The uniform output comparison would persist in this limit by continuity.

Before reducing the sums (2) modulo $2\pi$, their covariance is at most $(C/\beta)(I+AA^t)$. The differential entropy of the reduced sums is at least $r\log(2\pi)-\log(1+\delta)$ by the density bound. It cannot exceed the unreduced entropy, since the integer wrap vector has nonnegative conditional discrete entropy. Comparing the latter to a Gaussian of the same covariance by nonnegativity of relative entropy gives
$$
 r\log(2\pi)-\log(1+\delta)
       \le \tfrac r2\log(C'/\beta)+\tfrac l2\log(1+r).
$$
Here $\det(I+AA^t)=\det(I+A^tA)\le(1+r)^l$ by the column lengths. This proves the lower bound for the stated class and uniform exterior requirement. It does not bound the bias after averaging the actual long bridge.

For example, if $\log(1/a)\asymp\beta$, $\log n=O(\beta)$, $an\to\infty$, take $M=\lceil e^{\sqrt\beta}\rceil$, $D=M$, $\delta=n^{-10}$ and $l$ rounded up from (1). Then $aD\to0$ and the fraction of the $6V$ angular degrees missed by the count in (2) is $O(\log\beta/\sqrt\beta)$. The error in (3) is $O(n^{-17}/M)$, smaller than $(B/n)^2$ even for bounded $B$. This is a conditional choice of scales. No running or matching has been established.

### Completing the address using only the remaining angles

For each box gauge to the representative used in §1. The first frame link has imaginary part along the first positive axis and the second lies in the first two axes with positive second component. Record two polar angles and the angle between the two imaginary parts for this pair. For the global construction use just one such pair. In the local version take a measurable lift of each frame rotation to SU(2) and use those same gauge transformations on the links joining boxes. A choice of sign in each lift is allowed. The cut links in these representatives need not themselves be gauge invariant. The terminal estimate uses only gauge invariance of $T$ in each endpoint. Record three ordinary spherical angles per unused nontree link other than the frame links, including all cut links, and the $l$ shared inputs per group. Together with the outputs these data determine a gauge representative. All the recorded coordinates are jointly absolutely continuous. Under reference product Haar the two frame quaternions after tree fixing are independent Haar, so the two polar angles and angle between their directions have densities. Conditional on trees and frame links the other rotations and translations preserve product Haar. Apply the invertible shears and then absolute continuity of the Wilson law.

Fix a small width $u>0$. First read all output groups to this width, one whole group at a time, then read just the remaining listed angles to width $u$. Use fresh median-of-three splits throughout. At finite positive-mass cells every next angle is atomless. Even for these nonrectangular restrictions the central-split argument in [BA109 (7)](balance109.md) gives finite expected depth. The shorter child can be taken only $O(\log(2\pi/u)+1)$ times per angle, and the total expected binary divergence under the restarted law is at most $\Delta/2$, where $\Delta=2G_B-G_{2B}$. Both estimates first hold with a deterministic cap. Under the path law following $p_b$ in place of $q_b$, the same conclusion holds with zero divergence cost.

For a visited cell $v$ let $\rho_v$ be the reference conditional average of the rank-one projectors onto $T^{B/2}(x,\cdot)/\sqrt{T^B(x,x)}$ and $c_v=\operatorname{Tr}\rho_v^2$. By [BA109 (1)](balance109.md) and Cauchy,
$$
 \frac{q_b}{p_b}=\frac{\operatorname{Tr}(\rho_{vb}\rho_v)}{c_v}
       \le\sqrt{c_{vb}/c_v}.
$$
The fresh threshold experiments have the same law at each given history. Multiplication through a stopped path bounds its likelihood ratio by $\sqrt{c_{\rm end}/c_{\varnothing}}\le e^{\Delta/2}$. This bound holds also for terminal events by summing over finite stopping depths. Under the reference path law one can generate the labels with a single row drawn from $\nu$ and the fresh threshold experiments given past labels.

Call a terminal list bad if, for any output, the interval obtained by subtracting the signed shared input intervals from its output interval meets $2\pi\mathbb Z$. Its length is at most $(l+1)u$. Under the reference path law a bad list requires an original rescaled angle within $(l+1)u$ of an endpoint. By (4) and a union bound this costs at most $C\beta NM u$, hence at most $C e^{\Delta/2}\beta NM u$ under the actual restarted law. On all other lists each original angle has width at most $(l+1)u$ in the representative. The terminal cost $d_v=-\log c_v$ is at most $C\beta NM u$ there and $C\beta N$ everywhere, by the endpoint comparison in BA109 §2. Indeed moving one link by unit speed changes the log of its normalized kernel vector pointwise at rate at most $6\beta$, and the geodesic length is bounded by the sum of the angular changes. The same comparison at the root gives $\Delta\le C_0\beta N$. Thus
$$
 E d_{\rm end}\le C\beta NM u(1+\beta N e^{\Delta/2}).
$$
For any $\tau>0$ this is at most $\tau$ by taking $u$ small enough using the root bound. Exponentially small widths may be required by this estimate. No polar seam is silently identified.

Let $A_{\rm rem}$ be the expected sum of $L_v$ just for the remaining coordinates after all the groups. Telescoping [BA109 (3)](balance109.md) and using the uniform bound on $d_v$ to remove the cap gives
$$
      0\le\Delta-A_{\rm rem}\le C(V/M)\delta^2+\tau .                 \tag{7}
$$
In particular one may bound $\Delta$ above using $12\sum E J_v$ for these remaining steps plus the displayed error. The missing estimate concerns those shared inputs, frame angles and unused links **given all the preceding outputs**. Their small number by itself gives no upper on the sum at physical separations.

For an adverse control on a different transfer take independent uniform circular coordinates and a kernel $1+\lambda f(x_1)f(x'_1)$, with $0<\lambda<1$ and $f$ the sign of the cosine. Only the first coordinate carries the second eigenvalue $\lambda$. With at least one shared angle, the joint output (2) is uniform even conditional on $x_1$. Indeed the first sum contains a uniform shift and the other output coordinates have independent uniform private inputs. This holds for both bridge and reference at every period, giving zero charges through that group. Recovering $x_1$ requires the remaining coordinates. At $\lambda=e^{-a\mu}$ the centered unit direction survives any normalized wait, and the full purity is $(1+e^{-2aB\mu})/(1+e^{-aB\mu})^2$, tending to $1/2$ if $aB\mu\to0$. The omitted readings also cannot be ignored in a massless control with many small positive energies. For the free Bose field with zero oscillator removed, the number of modes of energy at most $1/(aB)$ is at least order $(n/B)^3$ as $n/B\to\infty$ by counting a momentum cube. Each contributes at least $-\log(1-e^{-1})$ to $G_B$. These are discrimination tests on other systems. No lower edge, vacuum uniqueness or nontrivial matched completion follows from (3).

[Finite checks](shear110.py) and [output](SHEAR110.txt) test the Fourier product with shared angles, the posterior change and squared increment, and the hidden direction.
