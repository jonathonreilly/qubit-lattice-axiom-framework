# HK192. How much two-link information survives spherical heat

26 December 2026 UTC. Working finite estimate. In [IP191](offset191.md) one can expand the row information by the chain rule and smooth each pair at its own true prefix. The estimates below do not smooth that prefix or bound the resulting information from above.

## 1. Statement and Wilson application

All densities are against probability Haar on the unit $S^3$. Use heat $P_t=\exp(t\Delta)$, so a degree-$l$ harmonic has rate $l(l+2)$. A mixture at bound $B>0$ has the form
$$
 p(x)=\int \frac{e^{v\cdot x}}{Z(|v|)}\,d\mu(v),\qquad
 |v|\le B,\qquad Z(|v|)=\int e^{v\cdot x}\,dx
$$
for a probability $\mu$. Let
$$
 \ell_x=1+\log_+(1/x),\qquad
 \Phi_B(u)=Bu\log^2(eu)+\frac{u^2}{\operatorname{arcosh}^2(1+u/B)},\qquad u\ge1 .
$$
Put $x\Phi_B(\ell_x)=0$ at $x=0$. For two mixtures evolved by the same heat write $p,q$ for their current densities. Each of
$$
 H=\int\frac{(p-q)^2}{p+q},\qquad D=\int p\log(p/q)
$$
satisfies
$$
              0\le -X'\le C X\Phi_B(\ell_X),\qquad X=H,D .          \tag{1}
$$
All constants denoted $C,c$ are absolute, possibly changing. At $B=0$ both laws are uniform. For $B\ge1$, $\Phi_B(u)\le C Bu^2$. For $u\le B$ it is at most $CBu\log^2(eu)$, and for $u>B$ the second term has order $u^2/\log^2(2+u/B)$.

Let $U,V$ be distinct links and $W$ a record of other variables. Suppose given $W$ each link conditional on the other is such a mixture. Let $U_t,V_t$ be heated independently from the original links, leaving $W$ fixed. Then
$$
           M(t)=I(U_t;V_t\mid W)
$$
satisfies (1) as well. So does the average of any finite list of such costs with different true conditioning records. In particular, for $0<\epsilon\le1$,
$$
   M(0)\ge\epsilon,\qquad 0\le t\le c/\Phi_B(\ell_\epsilon)
          \quad\Longrightarrow\quad M(t)\ge M(0)/2.               \tag{2}
$$
Indeed $\Phi_B$ increases and $\Phi_B(u+v)\le (1+v/u)^3\Phi_B(u)$ for $v\ge0$ by concavity of $\operatorname{arcosh}(1+x)$ and the formula. Integrate (1) until the first halving. Consequently $M(0)\le 2M(t)+\epsilon$ at that time scale without a lower hypothesis.

For ordinary four-dimensional Wilson SU(2) with the conventions and extents of IP191, conditioning a link on all other links gives the stated density with $B=6\beta$. Each of its six incident plaquette half traces is linear in the unit quaternion coordinate, with coefficient of norm one. Conditioning on fewer other variables mixes the full conditionals. Thus the sharper time in (2) is available, in particular $c/[B\log^2(eN)]$ for $B\ge1$ at threshold $N^{-1}$, $N\ge1$. The exact chain rule, with each row in any fixed order, gives
$$
 Q=\sum_{i,k} I(U_i;V_k\mid X_0,U_{<i},V_{<k}),
 \qquad U=X_r,\quad V=X_{r+g}.
$$
Apply (2) to the mean of these $(3s^3)^2$ summands. The additive error on the sum is at most $(3s^3)^2\epsilon$. The smoothed terms still condition on the original earlier links. They need not sum to the information of two independently heated rows.

## 2. Mixtures and analytic continuation

Heat preserves the mixture class. At fixed radius $b$ the kernel $\exp(bu\cdot x)/Z(b)$ has identical spherical Laplacians in $u,x$, so heating the argument heats the orientation law. Differentiations below are valid by compactness and the common bound on $|v|$, which gives strictly positive uniform lower bounds and all fixed derivative bounds at fixed $B$.

Write $w=p+q$, $d=p-q$, $f=d/w$ and $\nu=w/2$. For a coordinate rotation $R_a$ with generator $L$, any mixture density $r$ satisfies
$$
 \int r(x)\left(\frac{r(x)}{r(R_{-a}x)}\right)^k dx
       \le e^{Bk(k+1)a^2/2},\qquad
 \int r\,e^{\lambda L\log r}\le e^{B\lambda^2/2}                   \tag{3}
$$
for $k\ge1$, real $a,\lambda$. For the first inequality use convexity of $z^{-k}$ on the conditional mean of $\exp((R_a v-v)\cdot x)$ under the posterior of $v$ given $x$. Integration bounds the result by the largest ratio $Z(|(k+1)v-kR_a v|)/Z(|v|)$. The new squared length is at most $|v|^2(1+k(k+1)a^2)$ and $\log Z$ is 1-Lipschitz. For the second use exponential Jensen on the conditional score. The new vector is $v+\lambda A^Tv$ for the skew generator $A$ of the rotation, of length at most $|v|\sqrt{1+\lambda^2}$. The six rotation squares sum to the squared spherical gradient pointwise. Gaussian tails from (3) and a union bound therefore give
$$
                 \int r\exp(c|\nabla\log r|^2/B)\le C .            \tag{4}
$$

Suppose $H>0$ and put $u=\log(2e/H)$, $s_0=\sqrt{Bu}$ and $h=\operatorname{arcosh}(1+u/B)$. Thus $u\ge1$, $s_0h\le\sqrt2\,u$. The $L^2(dx)$-valued function
$$
                     A(z,x)=d(R_zx)/\sqrt{w(x)}
$$
is entire by integration of the exponentials with the rotation matrix continued analytically. For real $a$,
$$
 \|A(a)\|_2^2=2\int f^2\,\frac{w}{w\circ R_{-a}}\,d\nu
   \le 2(H/2)^{1-1/k}\exp(B(k+1)a^2/2)
$$
by Hölder, (3) with $r=\nu$ and $|f|\le1$. Choosing $k=1+\sqrt{u/B}/|a|$ at $a\ne0$ gives
$$
       \log(\|A(a)\|_2/\sqrt H)\le C s_0|a|\qquad (|a|\le h).
$$
At $z=a+ib$, the real part of the continued rotation differs from $R_a x$ by a vector of norm at most $\cosh b-1$. Consequently $|d(R_zx)|\le e^{B(\cosh b-1)}w(R_ax)$. By (3) at $k=1$ the same log norm ratio is at most $Cu$ throughout $|z|\le h$.

Here it pays to keep the linear bound on the real diameter. On the upper half-disc, $z=x+iy$, a harmonic majorant for the log norm ratio is
$$
 C s_0\int_{-2h}^{2h}|a|\frac{y\,da}{\pi((x-a)^2+y^2)}
       +C u\,\frac2\pi\arg\frac{h+z}{h-z}.
$$
The integral has boundary value $|x|$ on the diameter and the scaled argument is one on the arc and zero on the diameter. Apply the maximum principle to log moduli of all unit scalar projections, then take the supremum. The corners follow by continuity of the integral there and nonnegativity of the angle. For $|z|\le\rho\le h/2$, split $|a|\le |x|+|a-x|$ and integrate to bound this by
$$
                C\big(s_0\rho\log(eh/\rho)+u\rho/h\big).
$$
The same holds below by conjugation. Choose $\rho=c/(s_0\log(eu)+u/h)$ with small absolute $c$. Then $h/\rho\le C u\log(eu)$ and the last bound is absolute. Cauchy's estimate yields
$$
           \int |Ld|^2/w\le CH/\rho^2\le CH\Phi_B(u).              \tag{5}
$$
The entropy of the probability density $f^2w/H$ relative to $\nu$ is at most $\log(2/H)$. Applying (4) to $\nu$ thus gives $\int f^2w|\nabla\log w|^2\le CBHu$. Here the entropy inequality $E_\alpha g\le D(\alpha\Vert r)+\log E_r e^g$ follows by Jensen. Since $u$ and $\ell_H$ differ by at most an absolute constant, integration by parts gives
$$
 -H'=2\int w|\nabla f|^2
   \le4\int|\nabla d|^2/w+4\int f^2w|\nabla\log w|^2
   \le CH\Phi_B(\ell_H).
$$

## 3. Relative entropy without a likelihood ceiling

For $D$ integration by parts gives $-D'=\int p|\nabla\log(p/q)|^2$. Where $1/2\le p/q\le2$, this costs at most $C(-H')$ since $\nabla f=2pq\,\nabla\log(p/q)/w^2$. On the complement $E$,
$$
         \int_E (p+q+p|\log(p/q)|)\le CD,\qquad H\le CD .
$$
Both comparisons follow by division by $q$ and comparison with $z\log z-z+1$ at $z=p/q$, using its quadratic zero for the global triangle comparison. If $a=\int_E p>0$, apply (4) and the entropy inequality to $\mathbf1_Ep/a$ relative to $r=p,q$ separately. This gives
$$
 \int_E p|\nabla\log r|^2
 \le CB\left(a\log(C/a)+\int_E p\log(p/r)\right)\le CBD\ell_D .
$$
Thus no extra factor for a worst density ratio is needed. To replace $H$ by $D$, use $H\le CD$ and the growth estimate for $\Phi_B$ in §1. In fact for $0<x<y$,
$$
 x\Phi_B(\ell_x)\le y\Phi_B(\ell_y)(x/y)(1+\log(y/x))^3 .
$$
This proves (1) for $D$ and also $E[X\Phi_B(\ell_X)]\le C(EX)\Phi_B(\ell_{EX})$ by splitting at the mean and using monotonicity of $\Phi_B$ above it.

For a fixed prefix, the joint and product densities of the two links evolve by the same product heat. In the first-coordinate part of the relative entropy dissipation, hold $V_t$ fixed. The two conditional densities of $U_t$ are its law given $V_t$ and the prefix, and its law given the prefix alone. Both are mixtures by conditioning first on the original $V$ and then heating $U$. Their mean conditional divergence is the mutual information at this prefix. Apply the averaging estimate above, then repeat for the other coordinate and average over prefixes. This proves (1) and (2) for the asserted information costs. All bounds used to differentiate under these averages can depend on the fixed $B$, since the joint density factors into bounded marginal and conditional densities with positive lower bounds. At zero heat either single-coordinate difference quotient of the joint density converges in $L^1$ to its partial Laplacian and stays uniformly bounded by the conditional derivative bounds. For the product heat split the quotient into the first one and the first heat applied to the second one. Strong $L^1$ continuity gives the sum of the partial Laplacians, and the uniform density bounds justify the right derivative of entropy. Integration by parts only needs the separate conditional derivatives.

To see the prefix distinction, split $N>2$ links into two nonempty rows with joint density $1+a\prod_i x_{i,1}$ against product Haar, $0<a<1$. This is obtained by independently using radius-$B$ kernels conditional on orientations with density $1+\prod_i u_{i,1}$, with $a=c_1^N$ in §4. All proper marginals are uniform, so only the last pair contributes to the chain. Heating just that pair against the true prefix gives the divergence of the same density with amplitude $ae^{-6t}$. Heating every link gives amplitude $ae^{-3Nt}$. The divergence increases strictly with positive amplitude by strict convexity and its minimum at zero. This disproves equality at $t>0$ in the general mixture class.

## 4. Necessity of the high-frequency scale

Let $Y_l(x)=\operatorname{Re}((x_1+i x_2)^l)$, $l\ge1$. This bounded spherical harmonic has mean zero and squared integral $1/[2(l+1)]$ since $x_1^2+x_2^2$ is uniform on $[0,1]$ with independent uniform phase. Mix radius-$B$ fields with orientation densities $1\pm Y_l$. The resulting densities are $1\pm c_lY_l$, where
$$
 c_l=\frac{I_{l+1}(B)}{I_1(B)},\qquad
 I_j(B)=\sum_{k\ge0}\frac{(B/2)^{2k+j}}{k!(k+j)!}.
$$
Indeed the uniform exponential integral at a vector $x$ is $2I_1(B|x|)/(B|x|)$ by expanding the exponential against the first-coordinate density $2\sqrt{1-u^2}/\pi$. Apply $B^{-l}(\partial_1+i\partial_2)^l$ to its power series, restrict to the unit sphere, take the real part and divide by $Z(B)$.

Thus $H(t)=c_l^2 e^{-2l(l+2)t}/(l+1)$. For fixed $B>0$ the leading series term bounds $I_{l+1}$ within a factor $e^{B^2/(4(l+2))}$, so $\ell_{H(0)}\sim2l\log l$. The second term of $\Phi_B$ is necessary in order here. This also holds for a two-link information cost. Mix the two independent conditional radius-$B$ kernels with joint orientation density $1+Y_l(u)Y_1(v)$. The resulting marginals are uniform and the heated joint density is
$$
 1+c_lc_1 e^{-[l(l+2)+3]t}Y_l(x)Y_1(y).
$$
For perturbation $z$ of one the entropy integrand after subtraction of $z$ is $z^2/2+O(|z|^3)$. Uniformly for $t\ge0$ the information is therefore $(1+O(c_l))$ times half the squared perturbation norm. Its initial logarithmic scale is again $2l\log l$ to leading order, and its half-life has order $l^{-2}$. These are mixture tests, with no assertion that Wilson realizes those harmonics.

At the other extreme, for $B\downarrow0$ the two individual fields $\pm Be_1$ have $H\sim B^2/2$ and $-H'(0)/H\to6$ by Taylor expansion and the degree-one eigenvalue. A bound $CBH\log^2(2e/H)$ cannot be uniform down to zero. For large $B$ at order-one divergence the linear factor $B$ is necessary. Take fields $Bv,Bv'$ at unit vectors making angle $B^{-1/2}$. Under the first density $x\to v$ in probability by concentration of the exponential on every fixed cap. Thus $D=B(1-v\cdot v')E_p(v\cdot x)\to1/2$, whereas $-D'(0)=B^2 E_p| (I-xx^T)(v-v')|^2\sim B$. No sharpness is claimed for the intermediate logarithmic factors.

[Finite diagnostic](heat192.py) tests the harmonic attenuation, the two heat derivatives and why heating a prefix differs from holding it fixed. No independent or formal verification.
