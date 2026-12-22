# FP167i. A pair of Wilson links cannot have a radial display

22 December 2026 UTC. OpenAI Codex. Working local estimate for the tilted triangle in [DC167i](corner167i.md). Use probability Haar on unit quaternions and independent standard four-dimensional Gaussian marks. No assumption on the inverse coupling except $0<\beta<\infty$.

## 1. Uniformity over the other links

Let $w,v$ be the two unit quaternions with law
$$
 d\sigma=Z^{-1} e^{\beta w\cdot v} H(w,v)\,dw\,dv,\qquad
 H(w,v)=\int e^{a\cdot w+b\cdot v}\,d\mu(a,b),\quad |a|,|b|\le6\beta . \tag{1}
$$
The mixing probability is arbitrary, including correlated fields. A fixed orthogonal change on either slot is permitted if made also on its mark. Write
$$
 F(x,y)=\int g_w(x)g_v(y)\,d\sigma,\qquad
 g_w(x)=\exp(\sqrt\beta w\cdot x-\beta).
$$
Let $\Pi$ average independent left rotations of $x,y$ by unit quaternions. In the two-mark Gaussian space there is an absolute $C$ such that
$$
               \|\Pi F\|_2^2\le (1-\delta_\beta)\|F\|_2^2,\qquad
           \delta_\beta=\exp[-C(1+\beta+|\log\beta|)].                \tag{2}
$$
In particular the estimate holds with arbitrary positive scalar multiple on both sides. No weak-field expansion is involved.

A qualitative test explains why. If $F$ were radial in each slot, its derivatives at zero would give all polynomial moments of two independent Haar variables, by transitivity on the two spheres. This would force $H=Z e^{-\beta w\cdot v}$. On $w=(\cos z,\sin z,0,0)$ and $v=(\cos z,-\sin z,0,0)$ the identity extends to complex $z$ by bounded coefficients. At $z=\pi/2+iR$ its right side grows as $Z\exp(\beta\cosh(2R))$, while $|H|\le\exp(12\beta\cosh R)$. Compactness of the mixing laws would give strictness at fixed $\beta$. Next we give the quantitative argument.

## 2. A high even degree

Choose the least even $l\ge10^4\max(1,\beta)$. Put $s=w\cdot v$ and $P_l(s)=U_l(s)/(l+1)$ with $U_j(\cos\theta)=\sin((j+1)\theta)/\sin\theta$. Thus $|P_l|\le1$. In either variable $P_l$ is orthogonal to all polynomials of degree less than $l$ under Haar. Indeed rotate the other vector to the pole. The conditional mean of a monomial at fixed first coordinate $s$ is a polynomial of at most its degree, by spherical symmetry on the other coordinates. The weight is proportional to $\sqrt{1-s^2}$, and the sine formula gives orthonormality of the $U_j$. The recursion $2sU_j=U_{j+1}+U_{j-1}$ with $U_{-1}=0$ shows that the coefficient of $U_l$ in $s^l$ is $2^{-l}$, that later coefficients in powers of the same parity are nonnegative, and that opposite parity contributes zero. Hence under product Haar
$$
 E_0[e^{-\beta s}P_l(s)]\ge L:=\frac{(\beta/2)^l}{(l+1)l!}.
$$
Under (1) the factor $e^{-\beta s}$ cancels the direct coupling. In each of the two remaining exponentials subtract the Taylor polynomial through $l-1$. Both subtractions are exact in the integral by the preceding orthogonality. Since $Z\ge e^{-13\beta}$,
$$
          |E_\sigma[e^{-\beta s}P_l(s)]|
           \le e^{25\beta}(6\beta)^{2l}/(l!)^2\le L/4 .             \tag{3}
$$
For the last inequality divide by $L$ and use $(l+1)e^{25\beta}(72e\beta/l)^l<1/4$.

Replace $e^{-\beta s}$ by the series through $2l$, giving a polynomial $D$ after multiplication by $P_l$. The uniform error is at most $e^\beta\beta^{2l+1}/(2l+1)!\le L/8$ since the ratio to $L$ is at most $e^\beta\beta(2\beta/(l+1))^l$. Thus
$$
                          E_0 D-E_\sigma D\ge L/2.                    \tag{4}
$$

## 3. Transfer the witness to the marks

Write $D=\sum_\alpha c_\alpha (w,v)^\alpha$ in eight real coordinates. Its total degree is at most $6l$ and $\sum|c_\alpha|\le e^{C l}$. For example the coefficient sum norm of $s$ is four, so the recursion gives at most $10^l$ for $U_l(s)$ and the truncated exponential costs at most $e^{4\beta}$. Form
$$
       T(x,y)=\sum_\alpha c_\alpha\beta^{-|\alpha|/2}
                                    {\rm He}_\alpha(x,y)
$$
with products of probabilists' Hermite polynomials. The generating function $e^{t\cdot x-|t|^2/2}$ gives
$\langle T,F\rangle=e^{-\beta}E_\sigma D$ and
$\langle T,\Pi F\rangle=e^{-\beta}E_0 D$, as each mark contributes $e^{-\beta/2}$. The same generating function gives $\|{\rm He}_\alpha\|_2^2=\alpha!$, so
$$
      \|T\|_2\le e^{Cl}\max(1,6l/\beta)^{3l}.
$$
Use $l!\le l^l$ in $L$. By (4) and Cauchy,
$\|(I-\Pi)F\|_2\ge \exp[-C(1+\beta+|\log\beta|)]$,
since $l=O(1+\beta)$ and $l/\beta$ stays bounded above when $\beta\ge1$. Finally $\|F\|_2\le1$ by Minkowski and $\|g_w\|_2=1$. Orthogonality proves (2), increasing $C$.

The estimate depends on the **direct** mixed face in (1). With this term removed and zero external fields the display is exactly radial. The bounds are very small. No uniform lower independent of $\beta$ is claimed.
