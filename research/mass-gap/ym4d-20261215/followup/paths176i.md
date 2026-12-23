# JP176i. Joint diffusive moments on a finite Wilson circle

23 December 2026 UTC. OpenAI Codex. Working proof, independent check open. Compare [LM152i (3)–(4)](motion152i.md), [FM171i (1)](moment171i.md), [PA174i (5)](path174i.md) and [SP174i (3)](space174i.md). This argument keeps the periodic closure throughout. No bound on log heat.

## 1. Simultaneous tests

Take pure isotropic Wilson SU(2) in four dimensions, probability Haar, weight $\exp(-\beta\sum_p(1-\operatorname{Re}U_p))$ in unit quaternions, $\beta>0$. Use any axis as time on a periodic box with sides at least four and time period $n$. Work in temporal gauge off one seam, with spatial rows $X_t$ in that frame. Take any finite list of intervals of steps $I_i$ of lengths $h_i\ge1$ avoiding the seam. On that row take $f_i$ a real weighted sum of quaternion transports along paths with common ordered endpoints for each $i$, total absolute weight at most one. Closed paths are allowed. Suppose each path has length at most $C_0\beta$ and edge multiplicity at most $C_0$. Let $S_i$ be the sum of squares of the edge loads, counting occurrences without orientation with absolute weights. Whenever two intervals use the same step require disjoint sets of row links in their words. No disjointness of vertices or separation on inactive steps is required.

For fixed $0<p<\infty$, uniformly in the number $k$ of tests, their shapes, coupling and box,
$$
 E\prod_{i=1}^k |f_i(X_{\max I_i+1})-f_i(X_{\min I_i})|^p
 \ \le\ \prod_i \big(C_{p,C_0}\sqrt{h_i S_i/\beta}\big)^p .           \tag{1}
$$
Number a step by its initial row. The norms in (1) are gauge invariant on restoring the time transports. The same bound holds for specified real components. In particular $k$ may grow with the volume. Taking disjoint straight runs of lengths $b_i$ gives the joint chord estimate with $\sqrt{h_i b_i/\beta}$ on actual rectangles. At one fixed $i$ a bound using the triangle inequality in time would cost $h_i$ instead of $\sqrt{h_i}$. Applying Hölder to $k$ individual estimates would require order $kp$.

## 2. A pair of crossing kernels

Write $v_i=S_i/\beta$. Drop the trivial case of an empty support with zero change. Take even integer $p\ge2$ for the proof. Constants below can depend on $p,C_0$. With spatial half weight $D$, let
$$
 H(x,y)=D(x)e^{\beta(x\cdot y-N)}D(y),\qquad T=PH=HP ,
$$
where $N$ counts spatial links and $P$ averages the vertex gauge group. $H$ is the unprojected positive transfer, $T$ the physical one. The denominator is $Z=\operatorname{Tr} T^n$. Indeed changing variables row by row sets the rails to the identity on an open chain, leaving the product of the rails as a Haar gauge on the closing step. The spatial weights are gauge invariant and equal-time gauge rotations act orthogonally on links. We use trace ideals on row Haar space. All polynomial insertions below are trace class by finite sums of products of multipliers with $H$ and the exponential feature expansion.

For a real or complex vector polynomial $q_x(z)$ in a selected set of links, put
$$
 B[q](x,y)=\sum_{l\ge0}\frac{\beta^{-l}}{l!}
    \sum_I \partial_I q_x(y)\cdot\overline{\partial_I q_y(x)} .        \tag{2}
$$
Here $I$ is an ordered list of $l$ ambient real coordinates, the subscript on $q$ is frozen and the dot is bilinear. The kernel $H B[q]$ (pointwise product) is positive semidefinite. Apply $q_x(\partial_x/\beta)$ to the feature of the exponential before multiplication by $D(x)$. Pair with the corresponding feature at $y$. Leibniz gives (2), including the conjugation, since derivatives on the exponential replace a variable by its partner. Termwise derivatives converge in feature norm by the factorial series. Products of several factors $B[q_i]$ on disjoint link sets still give a positive kernel with **one** $H$. Use the tensor product polynomial in (2), splitting the derivative slots by sets and cancelling the multinomial against $l!$. These statements include repetitions of a coordinate inside a single factor.

Fix an active path sum, write $d=f(y)-f(x)$, $r=|d|^2/v$ and use the extension by quaternion conjugation on inverted links. The following bound holds pointwise on unit inputs for each fixed $c>0$,
$$
 \sum_{l\ge1}\frac{(c/\beta)^l}{l!}\|\partial^l f(y)\|_{\rm HS}^2
 \le C_c v .                                                        \tag{3}
$$
In a pair of words the first matched pair of occurrences has integrated count $S$ under absolute weights. Every subsequent match has at most $C(1+\beta)$ choices by multiplicity, in fact at most $C\beta$ by the length bound. Unit quaternion multiplication has norm one on unit factors, and at most four coordinate choices occur per matched edge. This gives $C^l S\beta^{l-1}$ and proves (3).

For any fixed $a$ use $q_x(z)=((f(z)-f(x))/\sqrt v)^{\otimes a}$. Then
$$
           |B[q]-(-1)^a r^a|\le C_a(1+r)^{a-1},\qquad a\ge1.           \tag{4}
$$
In the derivative budget of a product of $a$ factors, square by Cauchy with at most $a^l$ assignments of $l$ derivatives to factors. Group the resulting squares by the numbers assigned and use the multinomial cancellation. An undifferentiated slot costs $r$, a differentiated slot costs at most $C_a$ by (3). Omit the all-undifferentiated choice. Use the same estimate in reverse and Cauchy on (2). All these $B$ are real and invariant under simultaneous gauge rotations of $x,y$, by orthogonality on the ambient input coordinates and on the output.

Use $a=p$ even and add a sufficiently large constant to $B[q]$ to get $b$ with
$$
        c(1+r)^p\le b\le C(1+r)^p .
$$
This is possible by (4). Also use $a=p+1$ odd to get $b^-$ with
$$
        b^-\le -r^{p+1}+C(1+r)^p .
$$
Both give positive semidefinite kernels after multiplication by $H$. Only $b$ has to be nonnegative pointwise.

## 3. A uniform trace estimate

For disjoint supports in one step put $K=H\prod_i(1+t_i b_i)$ with $t_i\ge0$, again pointwise. It is positive as an operator, commutes with $P$ and has nonnegative entries. Then
$$
                \|P K\|_{\mathcal S_n}\le Z^{1/n}\prod_i(1+C t_i) .    \tag{5}
$$
To remove slot $i$ let $K_0$ omit it. Integrate against the nonnegative kernel measure with weight $K_0(x,y)(P K^{n-1})(y,x)$. The integral of $b_i^-$ is nonnegative by the trace pairing of positive operators $K_0 b_i^-$ and $P K^{n-1}$. This works even though the factors need not commute with one another. Hence the integral of $r_i^{p+1}$ is at most $C$ times that of $(1+r_i)^p$. Absorb the lower power with a sufficiently small coefficient, leaving at most a constant times the mass of the measure. In particular the integral of $b_i$ is bounded by this last quantity with another constant. Thus
$$
 \operatorname{Tr}P K^n
 \le (1+C t_i)\operatorname{Tr}P K_0 K^{n-1}
 \le (1+C t_i)\|P K_0\|_{\mathcal S_n}\|P K\|_{\mathcal S_n}^{n-1}.
$$
Cancel and iterate. This is where using **two different parities** prevents a price depending on the number of simultaneous tests in each single-slot bound.

## 4. Coefficients on a proper arc

Choose one real component of each change. At a step with active set $A$ replace $H$ by the kernel
$$
 L(x,y)=H(x,y)\prod_{i\in A} E_p(z_i d_i^{\,*}/\sqrt{v_i}),
 \qquad E_p(w)=\sum_{j=0}^p w^j/j! ,
$$
where $d_i^{\,*}$ denotes the selected real component, $|z_i|\le1$. No absolute values are taken inside the polynomial. In (2) use the corresponding one-sided polynomials $q_{i,x}(u)=E_p(z_i(f_i^{\,*}(u)-f_i^{\,*}(x))/\sqrt{v_i})$. Then
$$
                |B[q_i]|\le 1+C|z_i|^2 b_i .                          \tag{6}
$$
The absolute value of the zeroth-order term is $|E_p(w)E_p(-w)|$. The linear term cancels even for complex $w$ in this **modulus**. All higher terms in that product fit the bound. In the positive derivative orders every differentiated polynomial has at least one $z_i$. The product calculation for (4), summed over degrees up to $p$, gives (6). Factor $L=UV^*$ using the tensor polynomial on the first feature only, with $VV^*=H$, $UU^*=H\prod_{i\in A}B[q_i]$.

We specify the projection required between the steps. At each spatial vertex let $m$ count endpoints there among all $k$ tests, counting both ends even on a closed word. Let $Q$ keep the isotypic spaces in the row action of the vertex group occurring in quaternion polynomials of degrees at most $pm$ there, independently at each vertex. With $m=0$ keep just the invariant space. This is an orthogonal projection given by integration of the gauge action against a weight of absolute value at most $C_p^k$. Indeed the degree-$l$ harmonic component on the unit three-sphere has dimension $(l+1)^2$ and supplies the matrix coefficients of the degree-$l$ symmetric power of the defining SU(2) representation. Equivalently take all matrix coefficients spanned by coordinate polynomials of degree at most $pm$. They are a translation-invariant space of dimension at most $\binom{pm+4}{4}$. The projection kernel at identity has supremum bounded by this dimension by invariance of the diagonal and Cauchy. Acting by this central projection in the row representation and multiplying over vertices gives the claimed bound since $\sum m=2k$. In particular there is **one** bounded group weight for $Q$.

For any positive operator $B$ with kernel dominated in modulus by the nonnegative kernel $K$ of (5),
$$
      \|Q B Q\|_{\mathcal S_n}^n
          \le\operatorname{Tr}Q B^n\le C_p^k\operatorname{Tr}P K^n .
$$
The first inequality is scalar Jensen in an eigenbasis on the compressed space. For the second integrate the cyclic kernel with the single gauge weight for $Q$ and use entrywise domination on every step before averaging. In our use the kernels are continuous trace class Gram kernels, so the trace formulas follow also by integrating their factorizations. Apply this to both feature squares, using (6) and then Schatten Hölder on $QUV^*Q$. We obtain
$$
            \|Q L Q\|_{\mathcal S_n}
        \le C_p^{k/n} Z^{1/n} \prod_{i\in A}(1+C |z_i|^2).             \tag{7}
$$
The power $1/n$ on the projection cost is essential. Taking absolute values at each gauge projection in a repeated trace would lose it.

Form the trace around the circle, inserting $QLQ$ at each open step and $T$ at the seam. Divide by $Z$. This is a polynomial in all the $z_i$. Its coefficient at $\prod z_i^p$ is exactly
$$
        E\prod_i \frac{(f_i^{\,*}(X_{\max I_i+1})-
                            f_i^{\,*}(X_{\min I_i}))^p}{p!\,v_i^{p/2}} .
$$
Indeed start at the projected seam. Expand each selected monomial in endpoint multipliers on the two sides of $H$. Propagation by $H$ preserves gauge types. Multiplication by a component of $f_i$ increases the allowed gauge polynomial degree by at most one at each end, by the transformation law of a path. At every intermediate cut the total degree spent on slot $i$ is at most $p$, so $Q$ acts as identity on the needed coefficient. Without those projections it is the exponential coefficient by Taylor truncation and telescoping. This also handles repeated endpoints and coincident spatial supports at different times.

Use trace Hölder with exponent $n$ throughout and (7). On the polydisc $|z_i|\le h_i^{-1/2}$ the normalized trace is bounded by $C_p^k \exp(C\sum h_i |z_i|^2)$. The multivariate Cauchy coefficient bound proves (1) for the real components. Sum over four choices per slot using $|d|^p\le 4^{p/2-1}\sum_j|d_j|^p$. For a smaller positive power apply Jensen to the whole product. This proves (1).

The proof gives no bound at arbitrary fixed pins. It does not charge a traversal through the seam as if the closing gauge were fixed. The one-step input is polynomial in a single row. A sum of arbitrary dependent block marks need not satisfy (3) or (6).
