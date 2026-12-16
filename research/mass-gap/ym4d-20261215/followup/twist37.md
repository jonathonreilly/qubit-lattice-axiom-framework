# TW37. A center flip spread across space and time

16 December 2026 UTC. Working proof for ordinary isotropic Wilson SU(2) on a periodic spatial cube of side $n\ge4$, $\beta\ge2$. OpenAI GPT-6.3 Astra, max, lead37. Same-family adversarial reading by anglecheck37. No independent verification or physical gap claim.

## 1. A bound on every charged state

Use the stationary, Perron-normalized transfer $R$ and notation of [RA37](angle37.md) and [ES36](sector36.md). Set
$$
 K=\min(n,\beta^{1/3}),\qquad r\asymp K^{3/4},\qquad
 B=r+1,\qquad A=n^2\beta/K^{3/2}.
$$
The integer choice of $r$ is specified below. There are absolute $c,C>0$ such that
$$
 \|R^B|_{\rm charged}\|\le 1-c e^{-CA},
 \qquad \omega_B\ge c e^{-CA}.                                  \tag{1}
$$
Here the space is the direct sum of the seven nontrivial spatial center characters on gauge invariants. The second quantity is the minimum of the three stationary endpoint overlaps with a one-axis flip of the second endpoint. Consequently the physical edge on this charged space is at least $c e^{-CA}/(aB)$ at spacing $a$. The norm after $b$ additional steps, also following any wait, is bounded by $(1-c e^{-CA})^{b/B}$ by nonnegative spectrum. This covers the first direction in each character as well. A uniform lower bound on the neutral loss is **not** used.

At $n\ge\beta^{1/3}$ the exponent is $C n^2\sqrt\beta$, compared to order $n^2\beta$ in [ES36 (4)](sector36.md). The gain is unbounded in the exponent scale when $n,\beta\to\infty$. The result is still exponentially weak in area. In particular the guaranteed loss over $ab$ fixed can approach zero. This is consistent with [CW36](charge36.md), which supplies actual arbitrarily slow charged states on trajectories $\beta\ge10^4 n$ with $an\to\infty$. The proof does not put a matched physical trajectory there.

## 2. A common reference slice

It suffices to work for large $K$. Put $R_0=\lfloor K/16\rfloor$, $r=\lfloor R_0^{3/4}\rfloor$, taking both at least one. For bounded $K$ use $r=1$ and (1) with adjusted constants by the one-step bound in ES36 (4), since $1-\tanh(\beta n^2)\ge e^{-2\beta n^2}$. Overlap is nondecreasing by the Markov property and flip symmetry. All remaining estimates take $K$ large enough for $r+2<n$.

Fix a real unit test $f$ of a nontrivial character and a direction $i$ on which it is odd. Write $d=1-\langle f,R^B f\rangle$. If $d\ge1/2$ the desired loss bound holds, so suppose $d<1/2$. Let $Q$ be the ordinary temporal-gauge path law on $0,\ldots,B$, weighted by $|f(U_0)f(U_B)|$ and normalized by $Z_f=\langle|f|,R^B |f|\rangle\ge1-d>1/2$. For overlap use the same $Q$ with $f=1$. Write $U=U_1$ for the reference slice and $e$ for an oriented spatial link. Uniformly for $1\le t\le B$,
$$
 \|U_t(e)-U(e)\|_{L^4(Q)}\le C\sqrt{(t-1)/\beta}.
                                                                    \tag{2}
$$
A spatial plaquette in an interior slice, or a temporal plaquette anywhere, has chord of second norm at most $C/\sqrt\beta$. The chord of a spatial strip $1\times s$ on the reference slice has fourth norm at most $C\sqrt{s/\beta}$. These are applications of RA37 (2), with the factor $1/Z_f\le2$. In particular a test concentrated on a tiny part of the stationary space is allowed.

Construct a unit imaginary quaternion $h_x$ at each spatial site, depending only on $U$ and auxiliary randomness, so that
$$
 \mathbb E |h_x-\operatorname{Ad}_{U(e)}h_y|^4\le C R_0^{-3},
 \qquad e=(x,y).                                                  \tag{3}
$$
All expectations include the common auxiliary draw unless stated otherwise. Take independent standard three-dimensional Gaussians $G_z$ for all spatial sites $z$. Let $u_x(z)$ be the product tent $\prod_{j=1}^3 (1-|z_j-x_j|/R_0)_+$ normalized in $\ell^2(z)$, using periodic distances. Translation gives the same denominator, comparable to $R_0^{3/2}$. Thus $\|u_x-u_y\|_2\le C/R_0$ on neighbors. Transport $G_z$ back to $x$ using the coordinate-ordered path $P_{xz}$ in the lifted box, and set
$$
 Y_x=\sum_z u_x(z)\operatorname{Ad}_{P_{xz}}G_z,\qquad h_x=Y_x/|Y_x|.
$$
The zero case may be defined arbitrarily. Conditional on the links each $Y_x$ is standard normal. For a fixed edge put $V=Y_x-\operatorname{Ad}_{U(e)}Y_y$, $v=\mathbb E_G |V|^2$. On the common support of the weights, the two paths from $x$ to $z$ differ by moving the extra first edge through at most two coordinate runs and then combining or cancelling it. This gives at most two $1\times s$ strips of length $s\le R_0+1$, with conjugations. The lifts are consistent since $R_0+1<n/4$. Use $\|\operatorname{Ad}_{g}-I\|\le 2|1-g|$, Gaussian isometry, the coefficient difference on the entire union and Minkowski on the weighted sum of squared strip chords. Then
$$
 \|v\|_{L^2(Q)}\le C(R_0^{-2}+R_0/\beta)\le C R_0^{-2}.
$$
For the normalization loss, condition again on $U$. Gaussian regression gives $V=D Y_x+\eta$ with $\|D\|^2\le v$, $\eta$ independent of $Y_x$ and $\mathbb E_G|\eta|^2\le v$. The fourth power of the difference of unit vectors is at most $16\min(1,|V|^4/|Y_x|^4)$. The integral of $\min(1,s^4/|Y_x|^4)$ is at most $Cs^3$ by splitting at radius $s$ in dimension three. The regression term costs $C\min(1,v^2)$ and the residual costs $C\mathbb E_G|\eta|^3\le C v^{3/2}$. Averaging proves (3). Dividing by a fourth Gaussian moment of the inverse radius would be invalid.

## 3. A triangular Haar change of variables

Write $j=x_i$ with $0\le j<n$. Take $g_x=\exp(\pi j h_x/r)$ for $0\le j\le r$ and $g_x=1$ otherwise. The value at $r$ is the central $-1$. Take $\sigma_e=-1$ on forward $i$ edges from $j=r$ and $+1$ elsewhere. This flat seam precisely compensates the discontinuity at $r$. Define
$$
 A_e=\sigma_e g_x U(e) g_y^{-1} U(e)^{-1},\qquad a_e=|1-A_e|.
$$
Outside at most $C n^2 r$ edges $A_e=1$ and neither endpoint has a noncentral transformation. By (3) and the Lipschitz bound for quaternion exponentiation on this ball,
$$
 \mathbb E a_e^4\le C(r^{-4}+R_0^{-3})\le C r^{-4}.              \tag{4}
$$
On the compensating seam $A_e=1$ identically. For fixed Gaussians leave $U_0,U_1$ unchanged and set
$$
 U'_{1+k}(e)=A_e^{k/r}U_{1+k}(e)\quad(1\le k<r),\qquad
 U'_B(e)=\sigma_e g_x U_B(e)g_y^{-1}.                             \tag{5}
$$
Use the principal power, with a fixed axis at $-1$. At fixed $U$ these are left and right translations at the remaining links, invertible and product Haar preserving. No derivative of the frame is used. The last slice has exactly the required gauge transformation and seam, independent of how far it has moved from the reference. Merely using $A_e U_B(e)$ there would not have this property.

In the Haar density of $Q$, the two endpoint Perron factors, endpoint spatial half weights and $|f(U_0)f(U_B)|$ are unchanged under (5). A positive Perron function is invariant under every gauge map and flat flip. We may take representatives of $f$ satisfying the same absolute invariance. The relative entropy of the image $Q'$ against $Q$ therefore equals the mean change of Wilson action, with the same partition and normalization. We show
$$
 \mathbb E_G D_{\rm KL}(Q'\Vert Q)\le C n^2\beta/r^2.             \tag{6}
$$

For a temporal edge pair before the last crossing, the new chord is at most the old chord plus $C a_e/r$. At the final crossing add $2|U_B(e)-U(e)|$ by comparison of the last expression in (5) with $A_e U_B(e)$, equal at the reference link. Thus the expected action cost per affected spatial link summed over the crossings is at most $C(r+\beta/r^3)$ by (2) and (4), since $1-\operatorname{Re} W=|1-W|^2/2$ for unit quaternions.

For an interior spatial plaquette let $W(V)$ denote its oriented product from the four positive links of a slice $V$, using inverses as required. For $0\le s\le1$ set $W_s(V)=W((A_e^s V(e))_e)$. Uniformly in $s$,
$$
 |W_s(V)-W(V)-s[W_1(U)-W(U)]|
 \le C\left[(\sum_e a_e)^2+
       (\sum_e a_e)\sum_e |V(e)-U(e)|\right].                     \tag{7}
$$
Indeed $|A^s-1-s(A-1)|\le C|1-A|^2$ by the angle formula on $[0,\pi]$. Expand the four factors, with adjoints for reversed edges. Terms with two changes cost the square. In each single change, replacing $V$ by $U$ costs the product on the right. Apply the expansion once more at $s=1$ on $U$. The flat sign product around the face is one, so $W_1(U)$ is conjugate to $W(U)$ and their difference has norm at most $2|1-W(U)|$. That cancellation removes the order-$a_e$ term at the reference.

Now use (7) on $V=U_{1+k}$ and $s=k/r$. By Cauchy and (2)–(4), the expected new squared chord is at most $C(\beta^{-1}+r^{-4}+r^{-2}r/\beta)$. Each interior affected face thus costs at most $C(1+\beta/r^4)$ in expected action. There are $O(n^2 r)$ affected faces per layer and $O(r)$ layers. The temporal contribution has the same upper order. Since $r^4\le\beta$, this proves (6).

## 4. From average action to the lowest charged energy

Some fixed auxiliary draw attains the upper bound in (6), with constants enlarged if necessary. Under the weighted law, $\epsilon=Q\{f(U_0) f(U_B)<0\}=(1-(1-d)/Z_f)/2\le d/2$. Zeros have zero weighted mass. The transformation interchanges the two signs, so taking just this binary event gives
$$
 D_{\rm KL}(Q'\Vert Q)\ge (1-2\epsilon)
                     \log((1-\epsilon)/\epsilon).
$$
The finite upper bound rules out zero error. This proves the stated lower loss for **all** real unit vectors in the character. Use reality for complex vectors and decompose by characters for the norm.

With $f=1$, map the two endpoints to gauge orbits. Their laws are precisely the stationary pair and its flip. For probabilities $P,Q$ the affinity $\int\sqrt{dP dQ}$ is at least $e^{-D_{\rm KL}(P\Vert Q)/2}$ by Jensen, and at most $\sqrt{2\int\min(dP,dQ)}$ by Cauchy. Data processing gives the second bound of (1). The construction can be used for any of the axes. It selects one deterministic change of variables for each weighted-law estimate. It does not need an independent sample from a rare support or a separate simultaneous success event on all links. On $k$ independent boxes the entropy cost would add $k$ times.

A product with a neutral slow bit satisfies the same charged estimate while failing a uniform neutral edge. Thus even an improvement of (6) to constant order at a fixed physical interval would leave a separate neutral and matching task. The direct action upper bound here spends order one on every disturbed spatial plaquette in the large-box regime. Next test whether integrating the deformed interior before measuring endpoint entropy cancels this cost. Retain the normalization and the endpoint tilt. In parallel the unweighted neutral physical heat and simplicity of the limiting vacuum remain open.

Related search included the center-vortex free energy literature, for instance T. G. Kovács and E. T. Tomboulis, [Phys. Rev. Lett. 85, 704](https://doi.org/10.1103/PhysRevLett.85.704). This proof uses the open-time stationary endpoint pair under an eigenvector-dependent tilt. It imports no vortex free energy assertion or physical identification. [Finite tests](twist37.py) and [log](TWIST37.txt) check the noncommuting interpolation, a planted failure at the final slice, the radial exponent and scale accounting.
