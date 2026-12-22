# ED152i. A balanced lower bound at long waits on the ordinary Wilson torus

22 December 2026 UTC. OpenAI Codex. Working proof on [LM152i](motion152i.md). Independent checking open. The proof changes one endpoint, spreading its action cost inside the arc. Compare [OR147i §3](turn147i.md) and [HF147i §2](half147i.md). Here the displacement acts on the scale of the observation. There is no inverse transfer step.

## 1. Result

Use the four-dimensional pure isotropic SU(2) Wilson law of LM, with spatial side $s$ and raw time partition $Z(t)$ at the same bare coefficient $\beta$ for every period. There are absolute constants $c,C>0$ such that for a dyadic $J\ge C$, $\beta\ge J^2$, $s\ge64J$, even $n\ge64J$, and **all** integer $1\le B\le n/4$,
$$
 \boxed{\displaystyle
 \log\frac{Z(B)Z(2n-B)}{Z(n)^2}\ \ge\
               c(s/J)^3\exp(-C B/J).}                              \tag{1}
$$
Define short periods by the same transfer trace. The local cost estimates use only ordinary long tori. One may take $n=B\lfloor s/B\rfloor$ when even and in range, as in [round 145](sources145.md). In particular the lower is of volume order in cells of side $B$ already for $\beta\ge B^2$ and sufficiently large $s/B,n/B,B$. One may also take $J$ of order $\sqrt\beta$ and let $B/J$ grow without bound. A constant multiplicity and any common scalar per step cancel. Compare the power window of [AC151i (1)](arc151i.md) and the absolute trace in [LW151i (1)](wait151i.md). There is no assumed tuning of the physical spacing here.

Write $p_j$ for the symmetric strictly positive Haar kernel of $T^j$ with the vertex projection, both spatial half weights and integrated temporal links as in LM §2. Thus $\int p_a p_{n-a}=Z(n)$ against two Haar rows, with pointwise product. Write $E$ for expectation on the $n$ circle.

## 2. Spreading a displacement inside an arc

Work in one LM box. Use the fields $D_{t,\alpha}$ of LM (10) with a dyadic length $h\le J$ comparable to $J$, and write $D_\alpha=D_{0,\alpha}$. In the forward direction rotate the active links on layers $0\le t\le h$ by the left multipliers of LM (10), with $\xi\in\mathbb R^3$ in place of the unit color and parameter $\rho_t=1-t/h$. Write $S_+(\xi)$ for the forward action so changed, counting spatial faces at zero with **half** weight. Omit unchanged additive terms. In the reverse direction define $S_-(\xi)$ by reflection, with the same endpoint change. Use the original temporal links, or the same change in temporal gauge. The axes depend on no active links. For bounded $\xi$, with constants depending on $J/h$ and the bound,
$$
 E\sup_\xi\|\partial_\xi^2 S_\pm(\xi)\|\le C_h,\qquad
 E|s_\pm|^2\le C_h,\qquad s_\pm=\partial_\xi S_\pm(0).              \tag{2}
$$

Each changed face has two parallel direction-1 links, allowing one zero displacement. Move their left multipliers to the same base using the unchanged transverse edge. Its real part has form
$\operatorname{Re}(\exp(-W\xi)\exp(V\xi)U_p)$
up to orientation, for linear maps with norms at most $C\epsilon/J$. For $d=\|V-W\|$, LM (9), the mask and taper give
$$
 \|d\|_2\le C_h(\epsilon/J)(J^{-1}+\epsilon)\le C_h\epsilon/J^2 .
$$
At zero the scalar part of the quadratic term in the product of exponentials is $-|(V-W)\xi|^2/2$, and the imaginary part is a cross product bounded by $C d(\epsilon/J)|\xi|^2$. The Hessian at zero thus costs at most $C(d^2+d(\epsilon/J)|1-U_p|)$ before multiplying by $\beta$. Its variation on the bounded ball costs $C(\epsilon/J)^3$ by three differentiations. Use the single-face estimate of LM §2 and $\epsilon J\le1$. The total over $O(J^4)$ faces costs at most
$$
 C_h\beta J^4\big\{\epsilon^2/J^4+\epsilon^3/J^3\big\}\le C_h .
$$
With fixed $\xi$ the full two-sided change is Haar preserving. Twice differentiating the constant partition gives $E|s_++s_-|^2\le C_h$. Given the exact rows at zero and $n/2$, the two halves are independent with identical reflected laws including the temporal links. Hence $E(s_+\cdot s_-)\ge0$, proving (2). No estimate conditional on an exceptional pin pair is needed.

## 3. A signed insertion with a short signal

Take $F$ to be one of
$$
                \cos\sqrt{1+|q|^2},\qquad \sin\sqrt{1+|q|^2}.
$$
Use $f(X)=F(Q(X))$, $b_\alpha(X)=(\partial_\alpha F)(Q(X))$ and
$$
     V=\sum_\alpha b_\alpha D_\alpha,\quad
     d=\operatorname{div}V=\sum_\alpha D_\alpha b_\alpha,\quad
     H=V+d/2 .
$$
Here $V,d$ are row objects, unrelated to the face maps of §2. The divergence formula holds since the axes omit the active links. The row Haar adjoint of $H$ is $-H$ on smooth functions. The contraction of colors makes $H$ invariant. By LM (2) all $b_\alpha,d$ are bounded absolutely. At separation $1\le l<n$ consider
$$
 C(l)=\frac{\int p_{n-l}(x,y)\,(H_x p_l)(x,y)\, f(y)\,dx\,dy}{Z(n)} .
                                                                         \tag{3}
$$
There exist absolute $c_0>0$ and a fixed small dyadic fraction $\delta>0$ such that with a choice of $F$ on this torus,
$$
                         C(\delta J)\ge c_0.                         \tag{4}
$$

First show $E[|Q|^2/(1+|Q|^2)]\ge c_1>0$. Use height $J$ in (2). Put $w(q)=q/\sqrt{1+|q|^2}$. Differentiating the full two-sided change with the insertion $w_\alpha(Q(X_0))$ gives
$$
 E\sum_\alpha D_\alpha w_\alpha(Q)=E[w(Q)\cdot(s_++s_-)] .
$$
The left side equals $E\operatorname{div}_{\mathbb R^3} w(Q)+O(\epsilon J^{3/4})$ by LM (2). The divergence is nonnegative and at least one on $|Q|\le1$. If $E|w|^2$ were arbitrarily small then this ball would have probability approaching one, whereas the right side is at most $C\sqrt{E|w|^2}$. This proves the uniform claim for large $J$. The two squared gradients sum to $|w|^2$, so choose $F$ with $E|b|^2\ge c_1/2$. Then $E V f\ge c_1/3$ by LM (2).

For $0<l<J$ use the **full height** $J$ on the forward side. Put $f_l=f(X_l)$, $b=b(X_0)$. The exact identity is
$$
 C(l)= E\big[f_l(d/2-b\cdot s_+)
             +\rho_l\sum_\alpha b_\alpha D_{l,\alpha} f_l\big].       \tag{5}
$$
Indeed differentiating the first arc integral in its starting row inserts the negative derivative of that arc action at the start. Add the changes at all rows $1,\ldots,J-1$ on the forward side, even those **beyond** the second observation. Each added row integrates to zero in the whole circle when including the derivative on the observation there, since these rotations are independent of the changed links. They include the second half weight at layer $l$ when differentiating that row. This proves (5) without differentiating a conditional law of a pin.

Replacing $f_l$ by $f_0$ in the first term costs $C\sqrt{l/J}$ by (2) and LM (1). Reflection and integration by parts in the full two-sided change give
$2 E f_0 b\cdot s_+=E(f_0 d+V f)$.
Hence that first term with $f_0$ is $-E V f/2$. In temporal gauge on the forward slab the second term differs from $E V f$ by at most
$C(\sqrt{l/J}+l/J+\epsilon J^{3/4})$
by the Lipschitz gradient of $F$ and LM (1)–(2) at the two times. This proves (4) on fixing $\delta$ sufficiently small, then increasing the absolute threshold on $J$. This argument needs no bound on the typical magnitude of $Q$.

## 4. Propagation with no sign hypothesis at late times

For integers $l\ge2h+2$, $l<n$, place a taper of height $h$ at each end **inside the same arc** of length $l$. In
$$
 \frac1{Z(n)}\operatorname{Tr}(T^{n-l} H T^l H^*)
      =\frac1{Z(n)}\int p_{n-l}(x,y) H_x H_y p_l(x,y)\,dx\,dy
      \le C_h                                                        \tag{6}
$$
the derivative in $y$ represents the adjoint on the right. To see the bound, change interior variables with the endpoint held as a parameter. The interior Jacobian is one because the axes use no active links. The derivative of the changed $p_l$ at either end inserts $-b\cdot s_++d/2$ (using the inward orientation at that end). The two strips share neither affected faces nor axes depending on varied links. The mixed derivative therefore inserts the product. Integrate on the actual $n$ circle and use (2) and Cauchy. The estimate for the multiplier $f$ instead of $H$ is at most one.

In the physical transfer basis, for positive eigenvalues $\lambda_i$, (3) is
$$
 C(z)=Z(n)^{-1}\sum_{i,j}\lambda_i^{n-z}\lambda_j^z H_{ij} f_{ji}.
$$
The analogous positive sums in (6) use squared entries. The spectral formulas at integer powers follow by splitting the positive powers and using Hilbert–Schmidt pairings. At the lengths used below both powers have at least two steps. Differentiated kernels at one step are smooth on the compact row and Hilbert–Schmidt, so the expansions converge. Take $l_0=\delta J$ and $h=l_0/16$ dyadic with $J$ sufficiently large. At $l=l_0/2,n-l_0/2$ use (6) for $H$ and $f$. By Hölder the squared-entry sums are bounded throughout this real interval. Cauchy on the two lists now gives an absolutely convergent holomorphic series in the open strip, bounded there by an absolute $M$. Domination by both endpoint sums justifies local uniform convergence. No positive spectral weights for $C$ are presumed.

Put $R=\max(J,\lceil B/2\rceil)$. There is an **integer** $l\in[R,5R/4]$ with
$$
                         |C(l)|\ge c\exp(-C R/J).                    \tag{7}
$$
Here are the interpolation details. Use the closed disk with center $R$ and radius $r=R-3l_0/4$, inside the strip since $B\le n/4$. The point $l_0$ maps to $w_0=(l_0-R)/r$ in the unit disk, with $1-|w_0|=l_0/(4r)$. Choose $k=\lceil K R/l_0\rceil$ integer nodes, spaced as equally as possible in $[R,5R/4]$, for a sufficiently large absolute $K$. For large $J$ the node distances are at least $R/(8k)$ times the index difference, and their disk coordinates $w_i$ are in $[0,1/2]$. Each factor obeys
$$
 \left|\frac{w_0-w_i}{1-w_i w_0}\right|
        \le 1-(1-|w_0|)/3.
$$
Thus their product is at most $e^{-K/12}$. The degree $k-1$ interpolating polynomial for $C$ at the nodes has disk norm at most $C_2^k\max_i|C(l_i)|$ by the Lagrange formula. Indeed the numerator products are bounded by $2^{k-1}$ on the unit disk and the denominators below by $(8k)^{1-k}(i-1)!(k-i)!$. Divide the analytic remainder by the product of the disk factors with variable $w$ in place of $w_0$. The zeros are removable and the boundary moduli of the factors are one. The maximum principle and (4) imply
$$
        c_0\le 2 C_2^k\max_i |C(l_i)|+M e^{-K/12}.
$$
Choose $K$ to absorb the last term. This proves (7) without passage from an uncontrolled mesh to a real interval.

## 5. A simultaneous change in all spatial boxes

Use $l$ from (7), so $l\ge J$ and $B\le2l\le n$. In the $x$ endpoint pack $N\ge c(s/J)^3$ disjoint translates of the LM box with margins, for example at stride $16J$. Keep the corresponding boxes also on the $y$ row. In each $x$ box $i$ change the active links as in §2 by
$$
                         \xi_i=\tau b_i(x) f_i(y) .
$$
Here $b_i$ is the vector of three coefficients, and $\tau$ can have either sign. **Freeze** it and all axes at the old configuration for the exponential map. Denote the row map by $x\mapsto x'$ and its positive Haar Jacobian by $D_\tau(x,y)$. Uniformly for sufficiently small $|\tau|$ we have
$$
             \log D_\tau=\tau\sum_i d_i(x) f_i(y)+O(N\tau^2).        \tag{8}
$$

For detail, in one box hold the inactive links fixed and write $A_e$ for the linear map from $\xi$ to the exponent at the endpoint, of norm at most $C\epsilon/J$. In left multiplication coordinates on tangent vectors, remove the determinant-one rotation from multiplication by $\exp(A_e\xi)$. The remaining differential is the identity plus the product of a three-column matrix and the derivative of $\tau f_i(y)b_i(x)$. The columns at link $e$ are $A_e+O(|\tau|(\epsilon/J)^2)$, by differentiating the exponential with the rotation removed. The derivative of $b_i$ has block norms summing to at most $CJ/\epsilon$ by word length in LM (8) and bounded second derivatives of $F$. By $\det(I+AB)=\det(I+BA)$ the determinant reduces to size three. Its linear matrix has entries $\tau f_i(y)D_\alpha b_{i,\gamma}$ in row $\gamma$, column $\alpha$, and its remaining matrix is $O(\tau^2)$ uniformly. This gives (8) and invertibility of the differential. The map is a global diffeomorphism for each $y$. A local diffeomorphism of the compact connected row onto itself is a finite covering (its image is open and closed), and the homotopy from zero has degree one with all signs positive. Axes depending on inactive links give only off-diagonal blocks. No two active boxes overlap.

Pair $p_{n-l}$ with $\sqrt{D_\tau}\,p_l(x',y)$ on the two rows. By Cauchy and the exact change of variables,
$$
 \frac{\int p_{n-l}(x,y)\sqrt{D_\tau(x,y)}\,p_l(x',y)\,dx\,dy}{Z(n)}
                 \le \frac{\sqrt{Z(2l)Z(2n-2l)}}{Z(n)}.              \tag{9}
$$
Open the $l$ arc in the numerator and change the interior variables by the same tapered rotations with $h=J$. The far endpoint is unchanged, including when $l=J$. With the old endpoints fixed the interior map is Haar preserving, since it only multiplies active links using inactive links and the fixed parameters. Thus the left side is the ordinary $n$-circle expectation of $\sqrt{D_\tau}$ times the exponential of **minus** the forward action change. All terms affected by the different boxes are disjoint. Log Jensen, (2) and (8) yield
$$
 \frac12\log\frac{Z(2l)Z(2n-2l)}{Z(n)^2}
               \ge N\{\tau C(l)-C_3\tau^2\}.                        \tag{10}
$$
Indeed the linear term per box is precisely (3), since the inward displacement now fits inside the first arc. The expected supremum in (2) permits these field-dependent parameters with no independence among boxes. The tilt is only inside Jensen, so every second-order price uses the unaltered law.

Choose $\tau$ a sufficiently small fixed positive multiple of $C(l)$, which is bounded by $M$. Log convexity of the trace and $B\le2l\le n$ allow replacement of $2l$ by $B$ on the left. Then (7) proves (1).

## 6. Consequences and limits

For large $\beta$ choose the dyadic floor $J$ of $\sqrt\beta$. At every sufficiently large $s$ and for any integer $B\ge1$ one can use arbitrarily large even $n$. Writing $g_s(B)=\log\operatorname{Tr}(T/\lambda_0)^B$ with the true Perron value, the left side of (1) is at most $g_s(B)-g_s(n)$ by monotonicity. Thus
$$
        g_s(B)\ge c s^3\beta^{-3/2} e^{-C B/\sqrt\beta}.             \tag{11}
$$
For $B\ge16J$ use $n=4B$. Convexity gives $g_s(B)-g_s(2B)$ at least one third of the same lower. Both results are about the actual full trace. In the opposite direction, if $s=mL$ and $B/m\sim C_*\log L$, and on arbitrarily fine meshes at each late period $\sqrt\beta/m\to\infty$ in the mesh limit, one may use the dyadic floor of $B$ in (1). For $n=B\lfloor s/B\rfloor$ even this gives $\log A\ge c_{C_*}(L/\log L)^3$ in that order. Hence the first proposed upper of round 145 fails there for every fixed $C_*$. This does not identify such tunings with a matched interacting family. The estimate permits a much smaller positive edge, and grants neither matching nor simplicity in a continuum limit.
