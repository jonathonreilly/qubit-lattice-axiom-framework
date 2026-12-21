# WS124. Conditioning on fixed spatial walls and a Wilson obstruction at large coupling

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, walls124. Same family, separate context. Working arguments on the supplied ordinary isotropic four-dimensional Wilson SU(2) law. No independent or formal verification. No framework or empirical premise.

## 1. A conditional information bound

Use probability Haar, face action $\beta|1-U_p|^2/2$ in unit quaternions, periodic spatial side $s=m^{12}$, dyadic $m$, even time period $L\sim C_*m\log(s/m)$ and $\beta\to\infty$ with $\beta\le m^B$ for fixed $B>0$. Choose an integer $4\le b\le m^{1/2}$ dividing $s$, with
$$
 b^8\le c_*\beta/\log(2+\beta)
$$
for a sufficiently small numerical $c_*>0$. Partition space into cubes of side $b$. Take the walls of [TW123 §2](tube123.md), namely links tangential to the grid hyperplanes, including temporal links there. A layer contains the positive links based at its time.

For every fixed $a>0$ there is a padding
$$
 d=O_{a,B}(b^{3/2}\log m)=o(m)
$$
with the following property. Take any consecutive interval of layers $J$ whose expansion by $d$ on each side fits without wrapping onto itself. Let $H$ be **all** links in $J$, $W$ the wall links throughout the expansion and $E$ **all** links outside the expansion. For all sufficiently large $m$, in nats,
$$
 I(E;H\mid W)\le m^{-a}.                                             \tag{1}
$$
The averaging over actual wall values is essential. In particular if $J$ contains the support including padding of the record $A$ of [round 123](sources123-slow.md), then $I(X_0;A\mid W)\le m^{-a}$ when row zero is outside. This includes the positions, frames and values of exceptions.

For just $J=\{L/2\}$ write $R$ for the transfer with both spatial halves, all temporal transports integrated and division by its actual Perron eigenvalue. Then
$$
 \boxed{\log\operatorname{Tr}R^L\le I(X_0;W)+m^{-a}.}                \tag{2}
$$
Indeed $I(X_0;X_{L/2})\le I(X_0;W)+I(E;H\mid W)$. For the opposite inequality needed in (2), set $Z=\operatorname{Tr}R^L$. The joint row density is the squared nonnegative kernel of $R^{L/2}$ divided by $Z$. Its affinity with the product of its marginals is at most $1/\sqrt Z$, by testing the kernel on the unit square roots of the marginal densities. Jensen gives $I(X_0;X_{L/2})\ge\log Z$ as in [RP123 §1](tensor123.md). The observation has $O(s^3/b)$ links per layer. Its total size can exceed one row.

## 2. Pairing the bridges

Condition on $W$, and take two independent replicas under this conditional law. Each marginal after averaging is exactly the ordinary field. Work in the anchored axial variables of TW123, keeping the independent Haar tree coordinates for reconstructing raw links. Transform only in the interior of the expanded interval, leaving at least two layers at its ends untouched by vertex gauges. On side walls the local frame changes are deterministic from $W$ and can differ between neighboring cubes. In each tube Haar translations from the base are triangular. A transformed temporal link uses the two endpoint frames, so leave an extra layer beyond $J$ inside every exchange below. In particular no gauge changes any exterior link. Given $W$, all nonwall face factors in the interior lie in individual tubes and use at most neighboring layers. Every plaquette is contained in a closed spatial cube times time, and a face shared between cubes has only wall links. Couplings in the exterior may be arbitrary among tubes.

On each side of $J$ in every tube take $n$ candidate windows $[t,t+T]$, starts spaced $T+12$, where
$$
 T=\lceil C_0 b^{3/2}\log(2+\beta)\rceil,\qquad
 n=\lceil C_1\log m/\log(2+\beta)\rceil .
$$
Take $d=n(T+12)+30$ so the windows with four layers of padding on both sides fit inside the framed region and are at least two layers clear of $J$. The constants will be chosen below.

For fixed walls let $K(u,v)$ integrate the open interior of one window, with endpoint layers $u,v$ fixed. Include all actions between successive layers and all interior one-layer actions. Keep endpoint one-layer factors outside. Let $G(u,v)$ be the same unnormalized integral restricted to the product of radius $r=c_0 b^{-2}$ balls of [the bridge estimate](bridge124.md), including endpoint tests. Set $G=0$ if the required reference chords exceed $10r$. Those references are determined by the walls alone. Call the window eligible if both actual configurations meet these restrictions. No test on the actual plaquette chords is part of eligibility. By the frame telescoping in TW123 §2, if every face in the padded window has chord at most $h=c_1 b^{-4}$ in both replicas, eligibility holds. Indeed the transverse errors are $O(bh)$ and the last axial errors $O(b^2h)$, also in chart distance, and four such errors plus $h$ bound the reference defects. Take $c_1$ sufficiently small.

On eligibility, the four endpoints $u,u',v,v'$ all pass their own tests. The two crossed integrals are therefore also positive. By the mixed log bound in [the bridge estimate](bridge124.md),
$$
 \left|\log\frac{G(u,v')G(u',v)}{G(u,v)G(u',v')}\right|
 \le \delta=C\beta b^6 e^{-cT/b^{3/2}} .
$$
Independently over windows conditional on both complete configurations, mark an eligible window with probability the smaller of one and the displayed ratio, and never mark the other windows. Each eligible rejection probability is at most $\delta$.

Now integrate the open interiors of *all* candidates, retaining only their endpoints, all other layers and the mark pattern. A marked edge contributes exactly
$$
 Q=\min\{G(u,v)G(u',v'),\,G(u,v')G(u',v)\}.                         \tag{3}
$$
An unmarked edge contributes $K(u,v)K(u',v')-Q$. These are the two masses even if some endpoint fails its test, since failure then zeros both products in (3). The product over candidates follows from their separation and the conditional coins. Padded plaquette events are used only in probability estimates, never held fixed during this integration.

On the event of some mark on each side of each tube, select the first such mark on each side in deterministic order. In each tube exchange the two replicas on the entire remaining segment between the selected edges, including their center-facing endpoints. This transformation is an involution depending only on the retained pattern. The two boundary factors (3) are invariant under exchanging just one endpoint pair. Every other candidate factor is unchanged or has both pairs exchanged, including unmarked factors. The same applies to ordinary local factors. The reference measures on the retained variables are preserved. Tree variables are exchanged too, so the raw fields on $J$ are interchanged, with their common walls fixed. The exterior fields are untouched. On failure use the identity.

Given the wall, this couples $(E_1,H_1)$ under its joint law to the product of the two marginals with discrepancy probability at most the conditional failure probability. Indeed the transformed first exterior and second center have the same law as $(E_1,H_2)$ and agree with $(E_1,H_1)$ on success. Merely choosing the first eligible window without the thinning would generally change the measure.

## 3. Error and entropy

Put $k=\lceil n/2\rceil$, $M=6(b+1)^3(T+9)$. On one side of one tube the probability of no mark, averaged over the walls, is bounded by
$$
 \binom nk(2\sqrt M)^k
 \exp[-(\beta h^2/8-C\log(2+\beta))k/2]+\delta^{n/2}.             \tag{4}
$$
The first term is [CW124 (2)](tensor124.md) for at least $k$ padded windows with a large chord in some replica. Otherwise at least $n/2$ windows are eligible. Only the thinning coins need to be independent given the complete pair to obtain the second term. There is no product assumption on the large chord events. With $C_0$ sufficiently large, $\delta\le(2+\beta)^{-4}$. Since $\log M=O(\log(2+\beta))$, choosing $c_*$ sufficiently small makes (4) at most $2(2+\beta)^{-n}$ for large $m$. Sum over $2(s/b)^3$ sides. The averaged total variation from conditional independence (supremum over events) is at most $4s^3 m^{-C_1}$.

To upgrade this to (1), remove the time-crossing plaquettes at the two boundaries of $J$ in the original raw, wall-conditioned law. At most $6s^3$ terms of range $2\beta$ are removed. In the new law $H$ and $E$ are independent given $W$. The density ratio of original to new at each fixed wall lies in $[e^{-D},e^D]$ for $D=12\beta s^3$, also on any marginal. Thus the log density ratio of the original conditional joint to its own conditional product has absolute value at most $3D$. Relative entropy is at most $6D$ times total variation, by adding reverse relative entropy. Choosing $C_1>a+B+74$ proves (1), including the small probability cost of failed exchanges. Since $\log(2+\beta)=O_B(\log m)$ the stated padding follows.

### Two wall records

Let $X=X_0$, $Y=X_{L/2}$, and take the wall records $U,V$ around these two rows with the same padding. Their expanded intervals are disjoint for large $m$. Twice applying (1) gives
$$
 D_{\rm KL}(P_{XUYV}\,\|\,P_{UV}P_{X\mid U}P_{Y\mid V})
 = I(X;Y,V\mid U)+I(Y;U\mid V)\le 2m^{-a}.
$$
Consequently $\log Z\le I(U;V)+2m^{-a}$ by the chain rule and (2)'s affinity argument. Also, in the notation of [CR124 §1](critic124.md),
$$
 e^{-H(U;V)/2}\le Z^{-1/2}+\sqrt{2m^{-a}} .
$$
Indeed the approximating law of the row pair comes from the wall pair by separate conditional draws, increasing the maximal affinity against product laws. Its square root is within $\sqrt{2m^{-a}}$ in second norm of the true row-pair square root by Jensen on affinity and marginalization. The latter, as an integral kernel, has operator norm $Z^{-1/2}$. A Hilbert–Schmidt perturbation controls the change of this norm. This bound is additive in affinity even when $Z$ is large.

One can delete a spanning forest of each wall graph in either upper. Gauge each forest to identity from fixed roots and retain the other links in those frames. For arbitrary fixed remaining framed values and opposite record, the tree transports from the roots are independent Haar. Indeed the raw wall and opposite marginal is invariant under independent changes of frame at every nonroot vertex of this wall, acting transitively by independent translations on the transports and fixing the retained values. The bands have disjoint vertex sets. Dropping the transports can therefore be reversed by local randomization. This also applies to $W$ in (2).

## 4. A large-coupling obstruction from the seven nontrivial spatial center sectors

On this same ordinary model, for any $\beta>0$ and integer $L\ge2$,
$$
 \boxed{\operatorname{Tr}R^L\ge
 \sum_{k=0}^3\binom3k
 \left[1-\tfrac12\left((1+4/\beta)^{ks}-1\right)\right]_+^L .}     \tag{5}
$$
In particular $\beta/(sL)\to\infty$ gives $\liminf\operatorname{Tr}R^L\ge8$. More generally $\beta/(sL)\to q\in(0,\infty)$ and $L\to\infty$ give the lower $(1+e^{-2/q})^3$. Thus the first regime, possible under polynomial growth, forces $\liminf I(X_0;W)\ge3\log2$ in (2). The estimate does not address logarithmic running or force a low-energy state in the center-neutral restriction.

**Winding trials.** Write $\Omega$ for the positive normalized vacuum and $\pi=\Omega^2$ relative to product Haar. In one spatial row take three straight winding loops based at a common vertex, one in each direction. Let $F_i$ be their fundamental half-traces and $F_A=\prod_{i\in A} F_i$. For $i\in A$,
$$
 \pi F_A^2\ge \tfrac14\pi F_{A\setminus\{i\}}^2.                    \tag{6}
$$
Indeed prove this first on a finite ordinary time circle, rotating direction $i$ to be transfer time. The other loops all lie in the base slice. For $P_i$ the holonomy, $4F_i^2=1+\chi_{\rm ad}(P_i)$ by the SU(2) character identity. The unnormalized integral with the adjoint character times the nonnegative remaining square equals
$$
 \operatorname{Tr}[(M_{F_{A\setminus\{i\}}^2}\otimes I)D_{\rm ad}^{\,s}]\ge0 .
$$
Here the unprojected rotated one-step operator $D_0$ is multiplication by the two spatial half-weights on either side of the Gaussian crossing kernel $\exp(-\beta |x-y|^2/2)$ on row quaternions. It is positive semidefinite and commutes with the row gauge action. On row space tensored with the adjoint representation at the base vertex, multiply $D_0\otimes I$ by the Haar projector averaging the gauge action tensored with that representation. The result $D_{\rm ad}$ is positive semidefinite. Expanding the trace integrates one independent gauge per vertex at each crossing, exactly the temporal links in this direction. The matrix trace inserts their ordered adjoint character at the base vertex. Explicitly, for $(g y)_{uv}=g_u y_{uv}g_v^{-1}$ take the representation $f(x)\mapsto f(g^{-1}x)$. In $D_0$ times this action, changing the integration variable gives kernel $D_0(x,g y)$, multiplied in the tensor product by $\operatorname{Ad}(g_{\rm base})$. Compactness and the bounded kernel give trace class for the indicated powers. Let the original temporal period tend to infinity at fixed $s,\beta$ to get (6) by the simple strictly positive vacuum.

**A Gaussian derivative inequality.** The stationary two-row law, for observables invariant separately in each row, can be integrated as
$$
 d\nu(x,y)=c\,p(x)p(y)K(x,y)\,dx\,dy,\qquad
 K(x,y)=e^{-\beta |x-y|^2/2},
$$
where $p$ is $\Omega$ times the actual spatial half-weight and $dx,dy$ denote row Haar. This follows by changing $y$ by the crossing gauge in the integral. Both marginals are $\pi$ since $p$ is invariant. No flat-center transports are added.

For any real polynomial $F$ separately affine in each link quaternion, extended to ambient Euclidean coordinates, write $\partial_J$ for the tensor of coordinate derivatives once at each link of a subset $J$ of its support. Then
$$
 E_\nu(F(x)-F(y))^2\le
 \sum_{J\ne\varnothing}\beta^{-|J|}\pi|\partial_J F|^2.            \tag{7}
$$
To prove this, apply in each argument of $K$ the operator
$$
 D_x=\sum_{J\ne\varnothing}\beta^{-|J|}
                  \langle\partial_JF(x),\partial_{x,J}\rangle
$$
with coefficients outside the derivatives. The integral of $D_xD_yK$ against $p(x)p(y)$ is nonnegative by the Gaussian Fourier representation, giving the average of an absolute square with finite Gaussian moments. For formal shifts $z,w$ use
$$
 K(x+z/\beta,y+w/\beta)/K(x,y)
 =e^{z\cdot(y-x)+w\cdot(x-y)}
  e^{z\cdot w/\beta}e^{-(|z|^2+|w|^2)/(2\beta)} .
$$
The last factor can contribute only its constant since no link is differentiated twice on either side. With no cross contraction the first exponential yields $(F(y)-F(x))(F(x)-F(y))$ by multilinearity. Contracting a nonempty set $J$ of links through the middle factor instead gives $\beta^{-|J|}\langle\partial_J F(y),\partial_J F(x)\rangle$, by Taylor expansion in all remaining links. Summing and applying Cauchy on the equal marginals proves (7).

For $F_A$ and a nonempty $J$ hitting exactly the loops $D\subset A$, the squared derivative tensor norm is
$$
 |\partial_JF_A|^2=4^{|J|-|D|} F_{A\setminus D}^2.
$$
Indeed on each hit loop fix the coordinate basis quaternions at all differentiated links but one. At the remaining link the real part of the product is a unit linear functional, since every other factor has norm one. The four squared coordinates sum to one. Sum the other choices and multiply over disjoint loops. Applying (6) repeatedly bounds the derivative integral by $4^{|J|}\pi F_A^2$.

The eight vectors $F_A\Omega/\sqrt{\pi F_A^2}$ are orthonormal. Multiplying the links across each spatial seam by the center sign preserves the transfer and hence its simple positive vacuum, and the vectors have distinct parities. Their one-step Rayleigh quotients are $1-E_\nu(F_A(x)-F_A(y))^2/(2\pi F_A^2)$, bounded below by the positive-part bases of (5) by (7) and positivity. Spectral Jensen and summing the eight diagonal elements of $R^L$ prove (5).

## 5. Scope and sources

### Shorter padding with spatial endpoints

There are two further choices in (1) and (2). First use [CW124 §2](tensor124.md)'s strip and face witnesses instead of individual large chords. Their failure bound (4) there with threshold $\epsilon b^{-3}$ replaces the exponent in (4) here. This gives the same result with $b^8\le c_*\beta$.

Alternatively [CW124 §3](tensor124.md) gives
$$
 b^6\le c_*\beta,\qquad d=O_{a,B}(b\log m)
$$
with $4\le b\le m^{1/2}$ and the other assumptions unchanged. Take $T=\lceil C_0 b\log(2+\beta)\rceil$, the same $n$ and now use spatial rows as endpoints. In the original anchored frame integrate every temporal link from the first endpoint time through the time before the last, plus all spatial rows strictly between. This is an edge between spatial rows. The new ball restrictions inside that integral use the wall choice of CW124, common to the two replicas and both pairings. At either end the change of spatial coordinates is rowwise and depends only on that row and the common wall. Thus endpoint tests still factor, and any endpoint Jacobian cancels between pairings. Links entering the first row or leaving the last stay outside the integral. Exchange those outside variables between the two marked edges along with their spatial segments. Formula (3) applies verbatim with these kernels. Use CW124 (5) for $\delta$ and CW124 (4) with $\eta=\epsilon b^{-2}$ for the bad windows. They give the same two powers of $(2+\beta)^{-n}$ after increasing $C_0$ and decreasing $c_*$. All other steps are unchanged.

### What remains

A common sign carried by both the wall and the center can give zero conditional information with one bit of unconditional information. With two nearly disjoint transfer sectors even a small stationary probability is unsafe. For a reversible reset with stationary masses $(1-p,p)$ and eigenvalues $1,\lambda$, its circle heat is $1+\lambda^L$ independently of $p$. At $\lambda=e^{-\mu/m}$ with fixed $\mu>0$ this tends to one, whereas $\lambda=e^{-1/(m(s/m)^2)}$ gives two even for $p\to0$. The circle marginal need not be the stationary marginal. The exchange argument makes no inference about a normalized rare direction from its stationary weight. In (5) all witnesses other than the vacuum carry nontrivial spatial parity. No corresponding neutral-sector lower follows. To continue at a moving calibration, estimate the information in the wall variables themselves. In particular test the wall bridge after summing over successive shifted grids, retaining the joint law of the old and new walls. Conditional independence after either observation alone does not control their common signal.

Main and open-PR searches for Wilson tube swapping, wall conditional mutual information, chessboard, Polyakov adjoint projector and commutator returned no match. Compare Michael Aizenman, Matan Harel and Ron Peled, [§3, Proposition 3.2](https://arxiv.org/pdf/1907.06459#page=7), and Diederik van Engelenburg, Lorca Heeney and Marcin Lis, [Definition 4, Proposition 5 and Remark 5](https://arxiv.org/pdf/2609.01362#page=12), on cluster exchange symmetry. Dongmin Lee, William Lu, Anuran Makur and Japneet Singh, [§IV.A, (36)–(37)](https://arxiv.org/pdf/2606.19859#page=12), extract common mass for maximal couplings. Here (3) extracts it for two pairings of unnormalized path integrals, without monotonicity or an Ising representation. Compare Owe Philipsen and Marc Wagner, [§3, (25)–(29)](https://arxiv.org/pdf/1305.5957#page=10), for gauge sectors with adjoint charge. The trace argument for one winding character with additional square insertions is supplied above.

[Finite diagnostics](walls124.py) test the full marked exchange against omitted thinning, the Gaussian derivative expansion against omitted contractions and the reset limits. These are algebra checks, not numerical evidence for a mass gap or the remaining information estimate.
