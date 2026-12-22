# DR169i. Recovering coincident paths from Gaussian marks

22 December 2026 UTC. OpenAI Codex. Working proof on [HL169i (2)](hidden169i.md). All constants below may depend on the fixed bound on the fields. Write $b=\max(1,\beta)$ and $L=1+\beta+|\log\beta|$. Use two pairs $X,Y$ of unit quaternions and a second copy $X',Y'$, with product probability Haar. The two copies share their displayed marks. Variables of the two pairs need not be independent.

## 1. Statement

Let $f(X,Y,X',Y')$ be a probability mixture of functions
$$
 \exp\{\ell(X,Y,X',Y')+
 g\cdot\beta[p(X)+p(Y)]+g'\cdot\beta[p(X')+p(Y')]
 +g\cdot h+g'\cdot h'\}
$$
integrated over **independent** Haar $g,g'$ at each parameter. Here $p(X)=X_1 X_2^{-1}$, and $\ell$ is linear with all field norms at most $C_0\beta$, including the same bound on $h,h'$. The primed and unprimed fields in the mixing law may be correlated arbitrarily. The function need not integrate to one. For marks $a=(a_1,a_2),d=(d_1,d_2)$ with independent standard Gaussian four-vectors use the density
$$
 q(a,d)=Z^{-1} \int f\exp\big\{\sqrt\beta [(X+X')\cdot a+(Y+Y')\cdot d]\big\}.
$$
The integral is over all eight path slots, $Z$ makes $q$ a probability density against the Gaussian measure. For **every** pair of probability densities $u(a),v(d)$ against those measures,
$$
                         \int\sqrt{q u v}\le1-e^{-CL}.                 \tag{1}
$$
Independent fixed orthogonal rotations of the four marks and the corresponding path slots are harmless. This includes absorbing the two fixed spectator transports of HL when they agree across copies.

## 2. A polynomial test for the diagonal

For one independent pair $x,x'$ on the unit three-sphere put $s=x+x'$, $r=|s|/2$, $w=s/|s|$, and $t=r^2$. Ignore the null set $s=0$. Then $w$ is uniform independently of $t$, and $2t-1=x\cdot x'$ has the first-coordinate law of the sphere. Conditionally
$$
                  x,x'=r w\ \pm\sqrt{1-t}\,u
$$
with $u$ uniform on the unit sphere in $w^\perp$. For a unit point $z$ and integer $n\ge1$ form
$$
 D_{n,z}(s)=
 \left[\sum_{j=0}^n(j+1)U_j(2t-1)\right]
 \left[\sum_{j=0}^n(j+1)r^j U_j(z\cdot w)\right],
 \quad U_j(\cos\theta)=\frac{\sin((j+1)\theta)}{\sin\theta}.
$$
It has degree at most $3n$ and sum of absolute monomial coefficients at most $e^{Cn}$. Indeed $r^j U_j$ obeys the polynomial recursion with multipliers $z\cdot s,-|s|^2/4$, starting at $1,z\cdot s$. The first factor has multipliers $2(2t-1),-1$. For every polynomial $P(x,x')$ of degree at most $n$,
$$
                       \int D_{n,z}(x+x') P(x,x')=P(z,z).             \tag{2}
$$

To prove this take a homogeneous degree $k\le n$. Averaging over $u$ gives a sum of $r^{k-2a}(1-t)^a$ times polynomials in $w$ of degree at most $k$ and parity $k$. Odd moments vanish, and the even moments are constants times sums of products of $I-ww^T$ by spherical invariance, or by normalizing a Gaussian in the three-plane. The $U_j$ are orthonormal for the first-coordinate law by the sine formula. On integrating $w$ against $U_j(z\cdot w)$ only $j\le k$ of parity $k$ can contribute. Indeed the latitude average at $z\cdot w=v$ of a degree $k$ polynomial of that parity is a polynomial in $v$ of degree at most $k$ of the same parity. Thus the radial powers including $r^j$ give polynomials in $t$ of degree at most $(k+j)/2\le n$. The first factor evaluates these at $t=1$ by orthonormality and $U_j(1)=j+1$. The remaining angular sum evaluates the latitude average at $v=1$ for the same reason. This proves (2). Products recover simultaneous coincident values for any fixed number of pairs.

## 3. From path values to a mixed determinant

For an independent second list of arguments denoted by tildes, set
$$
 W=f(X,Y,X',Y') f(\tilde X,\tilde Y,\tilde X',\tilde Y')
      - f(X,\tilde Y,X',\tilde Y') f(\tilde X,Y,\tilde X',Y').
$$
When all eight primed slots coincide with their partners, each $f$ is exactly HL (1) with $k=2$, up to a doubled field bound. By HL, some diagonal value of $W$ has absolute value at least $e^{-C_1 L}$, using the identity for the tilded slots. To recover it under the integral use
$$
 W_0=W\exp[(\beta/2)\sum_{i=1}^8|s_i|^2]
$$
where $s_i$ are the eight path sums. On the diagonal the extra factor is $e^{16\beta}$. The sup norm of $W_0$ on real paths is at most $e^{Cb}$.

Before any integration in the hidden variables each of the two terms is an exponential of a degree at most two polynomial bounded by $C\beta$ on these spheres. Truncating that exponential at order $a=\lceil D b\rceil$, $n=2a$, incurs sup error at most
$2e^{C\beta}(C\beta)^{a+1}/(a+1)!$ for the difference, also after mixing. Use (2) at the indicated points, once for each pair. The product $P_*$ of the eight tests costs at most $e^{C n}$ on real sums, with $C$ independent of $D$. Choose a fixed $D$ large. The factorial bound, with the extra power $\beta^{a+1}$ retained for $\beta<1$, makes the error times $1+e^{Cn}$ less than half the diagonal lower. Therefore
$$
                           \left|\int P_* W_0\right|\ge e^{-CL}.       \tag{3}
$$

Let $W_q=q(a,d)q(\tilde a,\tilde d)-q(a,\tilde d)q(\tilde a,d)$. In $P_*$ replace each monomial $s^\alpha$ in all coordinates by $\beta^{-|\alpha|/2}{\rm He}_\alpha$ of the corresponding marks, with probabilists' Hermite polynomials. Denote the resulting test by $H$. The Gaussian generating function gives
$$
                    \int H W_q=Z^{-2}\int P_* W_0 .                  \tag{4}
$$
Indeed the exponential moment contributes the **positive** tilt in $W_0$, the same for both assignments. Also $e^{-Cb}\le Z\le e^{Cb}$. Under either of the two probability terms of $W_q$, the marks are a mixture of standard Gaussians translated by vectors with each coordinate at most $2\sqrt\beta$ in absolute value. For total degree $j$ the second norm of a shifted Hermite monomial after multiplying by $\beta^{-j/2}$ is at most $(2+\sqrt{j/\beta})^j$ by the translation formula, the binomial theorem and Hermite orthogonality. Since $j\le24n=O_D(b)$, summing with the coefficient bound yields
$\int H^2 |W_q|\le e^{CL}$. Cauchy and (3)–(4) now give $\|W_q\|_1\ge e^{-CL}$.

For a product density the mixed determinant is zero. Changing $q$ to $uv$ in both products costs at most $4\|q-uv\|_1$ in first norm. Finally $\|q-uv\|_1^2\le8(1-\int\sqrt{quv})$. This proves (1) after changing the absolute constant.

No bound on high-degree observable norms at fixed physical scale follows. The recovery uses only the paired Haar slots and the displayed Gaussian law. Check the common-argument restriction, angular parity, radial evaluation and Gaussian tilt sign before using the estimate.
