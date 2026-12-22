# FM171i. Fourth moments on Wilson rectangles and on a tapered displacement

22 December 2026 UTC. OpenAI Codex. Working argument. The purpose is a second-order entropy price for a velocity proportional to a **random** score in [the neighboring-period test](near171i.md). An expected action Hessian alone would not suffice for that price.

Use [LM152i](motion152i.md) and [ED152i](shift152i.md), ordinary four-dimensional isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, even periods at least $64J$, dyadic $J$ sufficiently large, $\epsilon=\beta^{-1/2}\le1/J$. All constants are absolute, allowing a fixed height fraction in §3. We give the extra moment proof. In particular the result does not require higher-moment estimates for a stationary cylinder or a lower bound on a period in terms of $\log\beta$.

## 1. One bond and a reflection

For a real component $f$ of a convex average of open path transports on a row, let $p_e$ be the average unoriented loads and $S=\sum_e p_e^2$. Assume paths have length at most $C R$ and bounded edge multiplicity, $1\le R\le16J$. In temporal gauge on a proper interval,
$$
 \boxed{\quad \|f(X_l)-f(X_0)\|_4
       \le C\, l^{3/4}\epsilon\sqrt S,\qquad 1\le l\le16J.\quad}     \tag{1}
$$
Use a common frame on this interval. One can equivalently keep the temporal links and transport each row to the first frame. The estimate holds in any coordinate direction chosen as time.

Extend words by quaternion multiplication and conjugation in the ambient coordinates. At unit inputs the ordered derivative arrays satisfy
$\|\partial^k f\|^2_{\rm HS}\le C^k R^{k-1} S$ for $k\ge1$ by [LM (4)](motion152i.md). Indeed in a pair of words the first matching of edge occurrences has averaged count $S$. Each additional match has at most $CR$ choices at fixed words. Sum at most four coordinate choices per match. An individual differentiated word term is bounded by one.

Here is the useful change to the Gram calculation of LM (3). For every row $x$ freeze the coefficients of
$$
                 q_x(z)=(f(z)-f(x))^3 .
$$
Apply $q_x(\partial_x/\beta)$ and the corresponding operator at $y$ to the two sides of the Gram feature for $C(x,y)=\exp(\beta(x\cdot y-N))$ with $N$ links on that row. Coefficients are never differentiated. The resulting kernel is positive semidefinite, by the exponential power series with termwise derivatives of each fixed finite order. Divided by $C$ it is
$$
 -(f(y)-f(x))^6+
 \sum_{k\ge1}\frac{\epsilon^{2k}}{k!}
       \langle(\partial^k q_x)(y),(\partial^k q_y)(x)\rangle .
$$
This follows by applying the second operator to the polynomial left by the first together with the exponential. The sum terminates. Its expectation with the leading term included is nonnegative on one ordinary crossing. Indeed the other kernel in the integral is $D(x)T^{n-1}(x,y)D(y)$ for the positive spatial half weight $D$, full positive transfer $T$ in this direction and period $n$. Both kernels are positive operators. Fixing the crossing to temporal gauge leaves the projection on the other arc.

Write $u=|f(y)-f(x)|$. In the $k$th derivative hitting $r$ of the three factors the norm is at most
$C^k u^{3-r} R^{(k-r)/2} S^{r/2}$, $1\le r\le\min(k,3)$, by Leibniz and the derivative bound. Square and sum, using $\epsilon^2 R\le C$ and the factorial. Thus for $v=\epsilon^2 S$,
$$
                   E u^6\le C(v E u^4+v^2 E u^2+v^3).
$$
Hölder gives $\|u\|_6\le C\sqrt v$, including $v=0$. This proves more than the required one-step estimate. The cube gives the negative sign on the sixth power.

For doubling, condition on the middle row and its opposite. The two reflected halves are independent and identically distributed read from the middle, with temporal links included. In the middle frame let $A,B$ be the two differences from the middle to distance $l$. For iid real variables,
$$
                       E(A-B)^4\le 8 E A^4 .                       \tag{2}
$$
To check this conditionally, scale the fourth moment to one when nonzero and write $m_i=E A^i$. By Cauchy,
$|m_3-m_1m_2|\le\sqrt{m_2(1-m_2^2)}$. Completing the square gives $-m_1m_3\le(1-m_2^2)/4$. Now expand $2+6m_2^2-8m_1m_3\le8$. The difference in the middle frame has the ordinary law of the $2l$ comparison in temporal gauge. In fact fixing any one frame on a proper time interval and gauging outward gives the same open path weight with the gauge-projected closing kernel. This also explains why no conditional independence of the two halves in an infinite-volume phase is needed. Apply (2) on dyadic lengths and sum the dyadic pieces of a general interval in fourth norm, in one common temporal gauge. Each subinterval has the same gauge-fixed marginal as if gauged separately, by the projection outside it. This proves (1).

## 2. Two directions for the detour

For every embedded coordinate rectangle of sides $b,l\le R\le16J$ we have
$$
                  \boxed{\quad\|1-U_{\rm rect}\|_4
                                      \le C\epsilon R^{11/12}.\quad} \tag{3}
$$
First compare a straight $b$-edge path to its translate in the $l$ direction. Equation (1) gives $C\epsilon\sqrt b\,l^{3/4}$ for the quaternion distance. This bound is gauge independent for the closed rectangle.

Now put $h=\lceil R^{1/3}\rceil$. Average the path going out by $i,k$ in the two remaining coordinate directions, along the $b$ edges, then back in reverse order, for independent uniform $0\le i,k<h$. The end segments have total load at most $4h$ with bounded multiplicity and the long runs have squared load $b/h^2$. Thus $S\le C R^{1/3}$. The translated average costs at most $C\epsilon R^{3/4+1/6}$ by (1). At each end of the comparison, restore the straight path by two rectangles of sides $b$ and at most $h$. More precisely transport the two parallel long paths back to the same endpoints, insert the intermediate path displaced by just $i$ and use invariance of quaternion distance under multiplication by units. This costs $C\epsilon\sqrt b\, h^{3/4}\le C\epsilon R^{3/4}$. Triangle inequality proves (3). No independence between the translated detours is used.

## 3. The price of the motion

Use exactly the root transports $R_x$, mask and axes of [LM §4 (9)–(10)](motion152i.md). Then for adjacent transverse sites
$$
                \|R_x-\operatorname{Ad}_{U_{xy}}R_y\|_4\le C\epsilon. \tag{4}
$$
Indeed the interpolation recurrence for the maximum norm $M(r)$ at mesh $r$ now reads
$M(r/2)\le M(r)/2+C\epsilon r^{11/12}$ with $M(J)\le C\epsilon J^{11/12}$. Couple corner choices before taking the norm. The differing coordinate chooses distinct corners with probability $1/2$ in the **deterministic average** of linear maps. The remaining comparisons insert boundedly many rectangles of side at most the parent mesh up to fixed factors as in LM. Thus (3) applies, and $\sum_{i\ge0}2^{-i/12}$ converges. The bounded extra halvings at any fixed dyadic height fraction have the same estimate by the vertical comparison in LM. We use height $J$ below. The first-axis root run is common within each transverse box.

Fix one of the three root directions and rotate the links of LM (10) on rows $0,\ldots,J$ by the common parameter $r$ times $1-t/J$. Let $\mathcal D$ be the generating field on these rows. The axes use no active links, so this is a Haar-preserving flow. Let $g$ be the forward arc integrand of length at least $J$ with both half weights. Only changed faces enter
$$
 S_+=\mathcal D\log g,\qquad T_+=\mathcal D S_+ .
$$
Use the reflected flow on the other arc with the same starting displacement counted just once in the joint flow. Assume the opposite row is at least $J$ steps away. In the ordinary circle
$$
 \boxed{\quad \|T_+\|_2+\|S_+\|_4\le C,\qquad
       \sup_{r\in\mathbb R}|\mathcal D^3\log g(\phi_r)|\le C .\quad}  \tag{5}
$$
Here $\phi_r$ denotes the flow. For a changed face put the two generators at one base, with zero allowed, and write $d$ for their difference in norm. Each generator is bounded by $C\epsilon/J$. By (4), the taper and spatial Lipschitz bound, $\|d\|_4\le C\epsilon/J^2$. The absolute second derivative of its half trace at zero is bounded by
$C(d^2+d(\epsilon/J)|1-U_p|)$, from the scalar square and vector cross product of the two infinitesimal quaternions as in [ED §2](shift152i.md). Equation (3) for a single face gives $\|1-U_p\|_4\le C\epsilon$. Summing second norms over $O(J^4)$ faces times $\beta$ gives $C(1+J\epsilon)$. The third derivative is bounded uniformly by $C\beta J^4(\epsilon/J)^3$ since the axes are fixed along the flow. This proves the Hessian and third derivative assertions.

On the whole torus the joint field is divergence free and differentiates the log weight to $S_++S_-$. By integration by parts,
$$
 E(S_++S_-)^4=-3 E (S_++S_-)^2(T_++T_-).
$$
Thus $\|S_++S_-\|_4\le C$. Conditionally on the starting and opposite rows, $S_+,S_-$ are iid. The conditional mean of the sum given these rows and the first arm is $S_++E(S_+\mid\text{rows})$, and given just the rows is twice the second term. Two conditional contractions and triangle inequality now bound $\|S_+\|_4$. The same statements hold at an endpoint pointing the other way.

Every moment in (5) is on the ordinary torus. It also applies to **each** duplicated arm separately under the tilted experiment of [ER171i](erase171i.md), provided both original arcs have length at least $J$, since one arm at a time has the original marginal. The two arms there need not be independent without the pins. No uniform conditional moment at arbitrary fixed pins has been asserted.
