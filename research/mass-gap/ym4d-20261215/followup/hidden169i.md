# HL169i. Two Wilson transports with a hidden common link

22 December 2026 UTC. OpenAI Codex. Working proof for the corner of [LF168i (4)](faces168i.md). Unlike [FP167i (1)](pair167i.md), the interaction between the two displayed paths here goes through an **integrated** link. We need the estimate even on a mixture of products, since squaring and then marginalizing an amplitude produces just such a mixture.

## 1. Local statement

Use real unit quaternions with probability Haar. Write $X=(X_1,X_2),Y=(Y_1,Y_2)$, $p(X)=X_1 X_2^{-1}$, $e=1$ the quaternion unit, $b=\max(1,\beta)$, $L=1+\beta+|\log\beta|$ for $\beta>0$. Let $k=1$ or $2$. For any probability law of real linear forms $\ell$ on the four quaternion slots and vectors $h_j\in\mathbb R^4$, with all coefficient norms at most $C_0\beta$, set
$$
 E(z)=\frac2\pi\int_{-1}^1 e^{zu}\sqrt{1-u^2}\,du,\qquad
 F(X,Y)=\int e^{\ell(X,Y)}
       \prod_{j=1}^k E\big(|\beta[p(X)+p(Y)]+h_j|\big)\,d\mu .          \tag{1}
$$
Thus each factor integrates the exponential of a linear field against one Haar link. The two factors for $k=2$ have the **same** four path arguments. The fields and the law may depend on $\beta$. Constants below depend only on $C_0$. With $I=(e,e)$,
$$
 \boxed{\displaystyle
 \max_{X,Y}|F(X,Y)F(I,I)-F(X,I)F(I,Y)|\ \ge\ e^{-CL}.}                \tag{2}
$$
In particular $F$ cannot be constant. Fixed right transports $X_1 A X_2^{-1},Y_1 B Y_2^{-1}$ can be absorbed by rotating the first slots, with the base point changed accordingly. All values on real paths are between $e^{-Cb}$ and $e^{Cb}$.

## 2. The two endpoints of the sphere integral

The entire even function $E$ obeys $E''+3E'/z-E=0$ by integrating the derivative of $(1-u^2)^{3/2}e^{zu}$. It has $E(0)=1$ and $E(z)=1+z^2/8+O(z^4)$. On positive real $z$ put
$$
 K(z)=\frac2\pi\int_1^\infty e^{-zv}\sqrt{v^2-1}\,dv,\qquad
 E_+=E+iK,\qquad E_-=-iK.
$$
Then $E=E_++E_-$. Each solves the same equation by integration by parts. On the closed sector $-\pi/6\le\arg z\le7\pi/6$, and even on a slightly larger sector, for $|z|\ge1$,
$$
                        |E_\pm(z)|\le C e^{\pm\Re z}.                 \tag{3}
$$
The continuation here goes **above** zero. To see this, integrate the density in (1) on the two outgoing rays from $-1,1$ in a common direction $\phi\in(0,\pi)$ with $\Re(ze^{i\phi})<0$. Use the square root continued from the interval into the upper half-plane. The ray from $-1$ minus the ray from $1$ gives $E$ by closing at infinity. For positive real $z$ the first ray can be moved to the negative real direction. Its value is $-iK$ since the square root just above $u<-1$ is $+i\sqrt{u^2-1}$. These identifications continue by rotating the rays within the decay region. The available arguments of $z$ cover $(-\pi/2,3\pi/2)$. On compact subsectors choose the rays with decay at least $c|z|$ and bound the remaining algebraic factor by $C(\sqrt r+r)$ at distance $r$ from the endpoint. This proves (3).

After one positive turn about zero, $E_+$ changes by $\nu E$ for a fixed $\nu\ne0$. Indeed $K$ has a pole term $(2/\pi)z^{-2}$ on approach from the right, by scaling its integral and dominated convergence. Near zero reduction of order gives $(K/E)'=c z^{-3}E^{-2}$ with $c=-4/\pi$. Its residue is $-c/4\ne0$. This proves the assertion by continuation, without any zero-free assumption on $E$ away from zero.

## 3. The short and the long growth scales

Fix one imaginary quaternion unit $\mathbf i$ and for a complex scalar $R\ne0$ set
$$
 S=(R+R^{-1})/2+\mathbf i\,(R-R^{-1})/(2i),\qquad
 X=(S,S^{-1}),\qquad Y=(S^{-1},S).
$$
Here $i$ in the denominator is the complex unit. Inversion on the complex quadric is quaternion conjugation, linear over the complex scalars. The paths are real on $|R|=1$. Use $t=\beta R^2/b$ on its two-sheeted cover. Then $\beta[p(X)+p(Y)]=w e$ with $w=b t+\beta^2/(bt)$. In the continuation of (1) square the vector by the bilinear dot product. Evenness of $E$ removes square-root choices.

Write $F(t)$ for the joint value, $D(t)$ for the determinant in (2). For $|t|\ge1$,
$$
 |F(X,I)|+|F(I,Y)|\le \exp(C b\sqrt{|t|}).
$$
Indeed $p(X)\cdot p(X)=1$ and its coordinates are $O(|R|^2)$ there. Squaring the field on a single varying path therefore costs only $O(b^2 |t|)$, and $|\ell|\le C b\sqrt{|t|}$. In the joint value, on $|t|\ge r_0$ with $r_0$ an absolute constant large in terms of $C_0$, take
$$
 z_j=\sqrt{w^2+2w\,e\cdot h_j+h_j\cdot h_j}=bt+O(b)
$$
by the binomial series. Uniformly each is single-valued outside the disk and goes once around zero per turn. Increase $r_0$ so (3) applies on $-\pi/6\le\arg t\le7\pi/6$.

Let $A(t)$ be the joint integral with every $E$ replaced by $E_+$, and $U(t)=e^{-kbt}A(t)$. On this sector $|U(t)|\le\exp(C b\sqrt{|t|})$. For $|\arg t|\le\pi/12$ all the remaining terms of $e^{-kbt}F(t)$ contain at least one minus endpoint, hence total at most $\exp(C b\sqrt{|t|}-2b\Re t)$. Consequently for any sufficiently large fixed $T$, if $|D(t)|\le1$ at $|t|=T$ on that arc, then
$$
                         |U(t)|\le e^{-c bT}                          \tag{4}
$$
there. We used $F(I,I)\ge e^{-Cb}$ and the two single-path bounds. There is no positivity assumption on continued fields.

## 4. Why the leading term cannot disappear

We give quantitative details because compactness at fixed $\beta$ would lose all control of the price as $\beta$ changes. The constant $T$ below can be chosen independently of $\beta,\mu$.

First, (4) makes $A$ smaller than $e^{-M b}$ on a fixed small disk about $t=2r_0$ for any prescribed $M$, provided $T$ is large enough in terms of $M,C_0$. In the annular sector $r_0<|t|<T$ of §3 multiply $U$ by
$\exp[-C' b\sqrt{e^{-i\pi/2}t}]$ using the root with positive real part. The real part of the root is at least $\sqrt{|t|}/2$ and the product is bounded by one. A fixed subarc of the arc in (4) has harmonic measure at least $c_0 T^{-3/4}$ on that disk. Indeed put $\theta=\arg t+\pi/6$, $p=3/4$, take a nonzero nonnegative smooth bump bounded by one in the subarc and expand it in $\sin(np\theta)$. For zero inner and radial-side data the radial multipliers are
$$
 \frac{(r/r_0)^{np}-(r/r_0)^{-np}}{(T/r_0)^{np}-(T/r_0)^{-np}} .
$$
The first coefficient is positive and the tail is $O(T^{-2p})$ there. Applying the maximum principle to log modulus gives $\log|A|\le C b-c_1 bT^{1/4}$ on the disk, as claimed.

Continue $A$ along the circle $|t|=2r_0$ through $2k$ turns, then back to the positive base point on each even sheet. On a fixed neighborhood of this lifted path $|A|\le e^{C_2 b}$. For example start with (3) and its derivative bound from the rays, and propagate the first-order system for $(E_+,E_+')$ along each $z_j$ curve. Its coefficients are bounded for $|z_j|\ge1$ and path lengths are $O(b)$ by the binomial series. The estimate is uniform under the mixing integral. Smallness propagates by a finite chain of disks. In disks of radius $4d$ with centers spaced by at most $d$, the log bound on radius $2d$ is at most the average of the bounds at $d$ and $4d$ by three circles. Choose $d$ fixed small and $M$ sufficiently large. Thus (4) would make all $k+1$ values at turns $0,2,\ldots,2k$ smaller than $e^{-M' b}$ for any fixed $M'$ chosen before $T$.

After $2n$ turns $R$ has returned, and these values are a polynomial in $n$ of degree at most $k$ obtained by replacing each $E_+$ by $E_++2n\nu E$. Its leading coefficient is $(2\nu)^k F(2r_0)$. Finite differences therefore force $|F(2r_0)|\le C e^{-M'b}$. To avoid assuming a lower bound on that complex value, apply the same argument on a smaller disk around it, using the propagated disk bounds. On that disk $F$ itself is equally small. One more bounded continuation is needed when $\beta$ is small. We give it explicitly below.

On $\rho=\beta/b\le |t|\le 8r_0$ the joint value has modulus at most $e^{C_3 b}$ by (1). It has that bound also on $\rho^2/(8r_0)\le |t|\le\rho$ by exchanging $R,R^{-1}$ in the estimates. Propagate smallness by the same fixed disk argument to the whole lifted circle $|t|=2r_0$, **including both sheets**, then apply three circles in $R$ down to $|t|=\rho$. The log weight of the outer circle in that interpolation, with inner radius $\rho^2/(8r_0)$ in $t$, is at least $1/2$. We can thus force $|F(I,I)|<e^{-Cb}$ with $C$ exceeding the real-path lower bound. This contradiction excludes (4) for one fixed $T$.

Finally on $\rho\le|t|\le 2T$, $|D|\le e^{C_T b}$ by (1). If the maximum in (2) were below $e^{-C_* L}$, three circles in $R$ would give $|D|\le1$ at $|t|=T$ by choosing $C_*$ large, since the inner weight is $\log 2/\log(2T/\rho)$ and $L\ge c b(1+|\log\rho|)$. This implies the excluded (4), proving (2).

The shared field is essential. Integrating two independent hidden links with zero other fields instead makes both spherical integrals constant on real paths. The proof uses the elementary sphere integral, contour deformation and the scalar maximum principle. See [NIST DLMF §10.40](https://dlmf.nist.gov/10.40) for related modified Bessel expansions. No asymptotic formula with a nonuniform remainder is used.
