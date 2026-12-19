# IV96. Cancelling a Wilson crossing from independently incomplete data

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Use the quaternion coordinates and ordinary Wilson torus of [SP95](probes95.md). Write $\sigma$ for probability Haar on the unit three-sphere. At one link put
$$
 K(x,y)=e^{\beta x\cdot y},\qquad
 O=(U_h,M_{1-p}),\quad U_h=\sqrt h\,x+N ,
$$
where $N$ is standard normal in four real dimensions, $0<\beta,h<\infty$ and $p$ is the **omission** probability. An independent coin gives either a blank or the exact transported $y$. Allow an arbitrary randomized standard Borel output $Z$ of $O$. Call this a separator if $x,y$ are independent given $Z$ under the reference input proportional to $K\,d\sigma\,d\sigma$. Equivalently the posterior factors after any positive bounded separate reweightings in $x,y$ bounded away from zero, by Bayes in both directions. Singular posteriors are allowed.

Let $p_*(\beta,h)$ be the supremum of the feasible omissions. Then for fixed $\beta$ and all sufficiently small $h$,
$$
 c_\beta h^3 e^{-\beta^2/(2h)}
       \le p_*(\beta,h)\le e^{-\beta^2/(2h)},\qquad
 \lim_{h\downarrow0}h\log p_*(\beta,h)=-\beta^2/2 .                \tag{1}
$$
The upper holds at every $h$. At every $h$ there is a positive feasible omission. For sphere heat of **any fixed positive time** instead of the Gaussian, the only feasible omission is zero. These are statements about actually producing a separating output. [SP95 (4)](probes95.md) can do better if only information on $R$ is required.

## 1. A bounded inverse with an independent floor

Let $m(r)=\int e^{r u_1}\,d\sigma(u)$. Given $x$, write $\lambda=\sqrt h\,|U_h|$, $u=U_h/|U_h|$. The radial law has density
$$
 \frac{\lambda^3}{2h^2}e^{-h/2-\lambda^2/(2h)}m(\lambda)
$$
independent of $x$, and the conditional angular density is $e^{\lambda x\cdot u}/m(\lambda)$. For $\lambda>\beta$, start ordinary Brownian motion in four dimensions at $-\beta y$ and stop at first exit $\tau$ from the ball of radius $\lambda$ about zero. Use the measure
$$
    H_\lambda(y,du)=E_{-\beta y}
               [e^{-\tau/2}\,1_{\{B_\tau/\lambda\in du\}}] .
$$
This is the killed exit construction for the modified Helmholtz equation, cf. [Rasila and Sottinen](https://arxiv.org/abs/1310.2167). The exponential martingale stopped in the bounded ball gives
$$
 \int e^{\lambda x\cdot u} H_\lambda(y,du)=e^{-\beta x\cdot y}.
$$
Thus $D_\lambda(u,y)=m(\lambda)\,dH_\lambda(y,\cdot)/d\sigma(u)$ has conditional angular expectation $1/K(x,y)$. Use measurable densities, for example by differentiating on shrinking caps.

On $\lambda\in[\beta+h,\beta+2h]$ with $0<h<\min(1,\beta/4)$ we have
$$
               a=c_\beta h\ \le D_\lambda \le C_\beta h^{-3}.
                                                                    \tag{2}
$$
Constants may change between displays. For the upper bound discard killing. The ordinary ball Poisson density is $(1-|z|^2)/|u-z|^4$ at $z=-\beta y/\lambda$, of maximum $(1+|z|)/(1-|z|)^3$. For example this formula follows by differentiating in $z$ to see harmonicity, integrating in $u$ to obtain the bounded radial harmonic function with value one at zero, and taking boundary limits by concentration. Also $m(\lambda)$ is bounded on this interval.

For the lower let $v(z)$ be the discounted expectation from $z$ of any bounded nonnegative boundary test $f(B_\tau/\lambda)$. The spherical mean of $v$ about $z$ at any interior radius $r$ is $m(r)v(z)$, by strong Markov and rotation invariance at the exit from that smaller ball. Its mean discount is $1/m(r)$ by the same martingale. Hence $v(0)=\int f\,d\sigma/m(\lambda)$. On $|z|=r_0=\beta/4$, integration over $B(z,2r_0)\supset B(0,r_0)$ gives $v(z)\ge c_\beta v(0)$ by integrating the mean formula with weight $r^3$. To reach this inner sphere before exiting, the discounted hitting probability from radius $\beta$ is at least
$$
 w(\beta),\quad w(r)= e^{-b(r-r_0)}-e^{-b(\lambda-r_0)},\qquad
 b^2-3b/r_0\ge1,\quad b>0.
$$
Indeed $(\Delta-1)w\ge0$ in the annulus, $w(r_0)\le1$ and $w(\lambda)=0$. Stop the discounted submartingale. Now $w(\beta)\ge c_\beta h$. This proves (2) as a measure comparison, hence almost everywhere, sufficient for sampling. The constants can be chosen deterministically.

Let $E$ be the indicated radial band, $\rho=\Pr(E)$ and choose $L\ge C_\beta h^{-3}$ of that order, with $a$ reduced if needed. Set
$$
 p=\rho a/L,\qquad
 b(U_h,y)=p+1_E(D_\lambda(u,y)-a)/L .
$$
Then $p\le b\le1$. Output a single symbol $\star$ on every blank. With $y$ available, output $\star$ with probability $(b-p)/(1-p)$ and otherwise output $y$. Discard the auxiliary observations and coin. The probability of $\star$ given $x,y$ is $\rho/(L K(x,y))$. At $\star$ the crossing cancels exactly. At every other output $y$ is known. Keeping the blank flag as part of this **output** would spoil this proof. The input experiment still includes the flag. By the radial formula $\rho\ge c_\beta h^{-1}e^{-\beta^2/(2h)}$. This proves the lower in (1). Larger precisions can first be degraded to any smaller positive one by rescaling and adding independent Gaussian noise.

On the whole row, apply the construction independently. With the return replaced as in SP95 §1, the spatial weights on the two sides are separate. Include the temporal links on the forward side. Every link with output $\star$ has constant remaining crossing and every other one has fixed $y$. Thus SP95 (2) holds for the resulting $Z$ in place of all observations, and by data processing also for the original readings and masks together. This application alone would give a weak information estimate.

## 2. A complex disk test for all postprocessings

Fix a real unit vector $x_0$. Take orthonormal real vectors $a_1,a_2$ perpendicular to it, and put
$$
 x(\zeta)=x_0+\zeta(a_1+i a_2).
$$
The complex bilinear square is identically one. On $|\zeta|=r$, both $|\operatorname{Re} x-x_0|$ and $|\operatorname{Im}x|$ are $r$. At fixed $y$ the output law $F_y(x,dz)$ extends along this disk as a complex measure of total variation at most
$$
                          C(r)=\exp(hr^2/2).                       \tag{3}
$$
Indeed the complex Gaussian shift has this absolute integral, and the subsequent channel with $y$ either available or blank is stochastic. For heat at time $t>0$ one may take $\log C(r)=O_t(1+\log^2(2+r))$. The unit three-sphere heat density has series
$\sum_{\ell\ge0}(\ell+1)e^{-t\ell(\ell+2)}U_\ell(x\cdot u)$
with $U_\ell(\cos\theta)=\sin((\ell+1)\theta)/\sin\theta$. This follows from the radial Laplacian $\partial_\theta^2+2\cot\theta\,\partial_\theta$, orthonormality in $(2/\pi)\sin^2\theta\,d\theta$ and value $\ell+1$ at zero angle. The three-term recurrence bounds the polynomial by $(3+4r)^\ell$ on the disk. Summing gives the claim. Haar alone gives $C=1$.

Here are details allowing arbitrary outputs. Take a countable dense list $y_j$ from the full-measure set specified below. Dominate all $F_{y_j}(x_0,\cdot)$ by their probability mixture $\nu$ with strictly positive weights. For each $j$ there are densities $f_j(x,z)$ real analytic on the real sphere and holomorphic along the disk for almost every $z$, with
$\int |f_j(x(\zeta),z)|\,d\nu(z)\le C(r)$.
For the Gaussian disintegrate the joint observation and output at $x_0,y_j$ given $z$ and integrate the input likelihood ratio. On each bounded complex set the integrand is dominated by a constant times $e^{c|U_h|}$ for finite $c$, integrable also conditionally almost surely, simultaneously for integer bounds. For heat use the series and strict positivity of the real heat kernel at positive time. This also works in local complex coordinates on the sphere.

Separation supplies a **single** posterior kernel $\pi_z(dx)$ for $x$ given $y,z$ independent of $y$. By disintegration, for Haar-almost every $y$,
$$
  K(x,y)\,d\sigma(x)\,F_y(x,dz)
   = \pi_z(dx)\int K(x',y)\,d\sigma(x')\,F_y(x',dz).
$$
Choose the list above from this set. At almost every $z$ where all $f_j(x_0,z)>0$, all functions $K(x,y_j)f_j(x,z)$ are proportional as densities in $x$. Continuity upgrades equality almost everywhere to the full real sphere. Normalizing each by its value at $x_0$ gives the same function $A(\zeta,z)$ along the complex disk, with $A(0,z)=1$. Indeed in a real orthonormal tangent chart the analytic identities persist in the complexified chart by Taylor expansion. The disk has tangent displacement of bilinear square zero, and then one-variable continuation suffices for all $\zeta$.

Let $m_0(z)=\inf_j f_j(x_0,z)$. The common output submeasure from the blank event has mass $p$, so $\int m_0\,d\nu\ge p$. On $m_0>0$,
$$
 m_0(z)|A(\zeta,z)|
       \le |f_j(x(\zeta),z)|\,
                 e^{\beta(\operatorname{Re} x(\zeta)-x_0)\cdot y_j}
$$
for every $j$. At each angle first integrate in $z$, then take the infimum over the dense list. The upper becomes $C(r)e^{-\beta r}$. By the circle mean inequality for the modulus of $A$ and Tonelli,
$$
                         p\le C(r)e^{-\beta r} .                    \tag{4}
$$
Take $r=\beta/h$ for (1) and $r\to\infty$ for heat. No density of the posterior of $y$ given $Z$ has been assumed. In particular continuously valued exact reports of $y$ on part of the data cannot evade the bound.

In fact for the product of crossings with positive separate row weights, a joint separator would give a one-link separator after fixing every other $x,y$. Conditional independence survives this separate conditioning, and the other observations can be generated with those fixed inputs. The stronger test for small **conditional information density** on the true circle is treated separately.
