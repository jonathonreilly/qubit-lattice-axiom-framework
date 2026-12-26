# LK212c. Signed finite boxes, the exact leading one-link stiffness and a pointwise obstruction

26 December 2026 UTC. Working arguments. Use the ordinary isotropic four-dimensional Wilson SU(2) tori of [MS196](multi196.md), probability Haar, action $\beta V=\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta>0$, and the **unit** round metric. We give a finite-patch sufficient test with mixed derivatives in a free collar and the signed interaction in the core. It has no explicit localization threshold to subtract. This does not mean the finite test is positive. Even the exact tilted one-link gaps cannot pay the mixed term pointwise at large $\beta$.

## 1. One box at each cutoff

Write $A_i=\nabla_i^*\nabla_i$ for link $i$ and $A=\sum_i A_i$. Let $I$ be a finite set of oriented positive links on the lattice, $J\supset I$ any finite rectangular enlargement including a full neighbor layer. Pin everything outside $J$, **keeping** all incident plaquettes in the law of the free links. Give the links of $I$ positive weights $w_i$, zero elsewhere, with sum of squares one **for each of the four directions separately**. Put
$$
 C_{ij}=\sum_{z\in\mathbb Z^4} w_{i-z}w_{j-z}.
$$
Require $C_{ij}>0$ for every two different links on a common face, even for pairs not in this placement. For smooth $f$ of the free links put $u_i=\nabla_i f$, and use the resulting conditional expectation and norms. For complex tests use the real part of the sesquilinear pairing. Test
$$
 \begin{split}
 W&=\sum_{i\in I}w_i^2\|u_i\|^2,\\
 Q&=\sum_{i\in I}w_i^2\left(\|A_i f\|^2+
                       \sum_{j\in J\setminus\{i\}}\|\nabla_j u_i\|^2\right)\\
 &\hspace{5mm}+\beta\sum_{\substack{i,j\in I,\ i\ne j\\i,j\ {\rm on\ a\ face}}}
 \frac{w_iw_j}{C_{ij}} E\,(\operatorname{Hess}V)_{ij}[u_i,u_j].
                                                               \tag{1}
 \end{split}
$$
The final pairs are ordered. One may restrict $f$ to be gauge invariant at vertices with all incident links in $J$.

If $Q\ge\lambda W$ on this box for every pin and every such test, the invariant scalar gap of $A$ on **every** torus of sides greater than twice the box diameter plus four is at least $\lambda$ when $\lambda>0$. Indeed restrict the same smooth invariant global $f$ at every placement of the box. Integrate and sum. The right side is $\lambda\langle f,Af\rangle$. The first sum of squares in $Q$ counts every link exactly, and the next uses each ordered pair with coefficient at most one. The signed term is counted **exactly** because of $C_{ij}$. Integration by parts in two distinct factors gives
$$
       \langle A_i f,A_j f\rangle
       =\|\nabla_j u_i\|^2+\beta E\,(\operatorname{Hess}V)_{ij}[u_i,u_j]
$$
in real part. Thus $\|Af\|^2\ge\lambda\langle f,Af\rangle$. Apply this to the nonconstant invariant eigenfunctions. No regularity of a gauge quotient is used.

For inverse spacing $m$ and specified $\beta(m)\asymp\log m$, the box and collar may depend arbitrarily on $m$, provided spatial size goes to infinity first at each fixed cutoff. A common lower $\lambda=\eta\beta/m^2$ with $\eta>0$ would imply
$$
       -m\log r_1\ge 2m\,\operatorname{arsinh}(\sqrt\eta/(4m))        \tag{2}
$$
on sufficiently large spatial sides by [GD119 (6)](singular119.md), taking arbitrarily long ordinary time periods at fixed side. Here $r_1$ is the first excited ratio of the actual transfer with both spatial halves, temporal integration and its Perron value. Thus every centered unit after any prior wait would have a uniform physical loss. The required lower in (1) is open. No conclusion for a joint aspect where the box might not fit, for nontrivial matching or for a different group is implicit.

For comparison on a scalar Gaussian with precision $\beta(\mu^2 I+2d I-\mathrm{Adj})$, take the normalized product Dirichlet sine on $[1,n]^d$, $n\ge2$. At nearest neighbors $C_{ij}=c=\cos(\pi/(n+1))$. After the one-site integration by parts the gradient matrix on $w_i\partial_i f$ is precisely $\beta(\mu^2 I+2d I-\mathrm{Adj}_{\rm box}/c)$, besides nonnegative derivative squares. Its bottom is $\beta\mu^2$ and constant core derivatives attain it, for any pins. Dropping $1/c$ would report a false positive mass for the conditional massless Gaussian. A mass of order $1/m$ passes (2)'s input, $o(1/m)$ fails. This argument uses pinned positive boxes even at $\mu=0$.

## 2. Whole-link conditional lower and its two asymptotics

At link $i$ hold all other links fixed, add the six unit staples in quaternion coordinates and set $k_i=\beta$ times the norm of their sum. The one-link tilt is $e^{kz}$ with $k=k_i$ and $z=\cos\theta$ in a rotated frame. Denote its first positive round gradient level by $\lambda(k)$. Set
$$
 q=\frac{8k}{3k+30+\sqrt{(3k+30)^2+16k^2}},\qquad
       (3+2k)t+2t^2=\tfrac14,\qquad t>0 .
$$
Then
$$
 \boxed{\quad\lambda(k)\ge \max\{3+kq,\ k+\tfrac12+5t\},\quad
   \lambda(k)=
   \begin{cases}
    3+2k^2/15+O(k^4)& k\to0,\\
    k+1/2+5/(8k)+O(k^{-2})& k\to\infty .
   \end{cases}\quad}                                              \tag{3}
$$

We adapt [Bhattacharjee, Bhattacharya and Lockwood](https://hexagonmath.org/pdf/2610.00341v4), p. 63 and Appendix J (exponential trial), and [Alexander Ross Cohen, version 2](https://www.alphaxiv.org/abs/2612.su2-lattice-yang-mills-spectral-gap), Lemma 3.1, pp. 6–7, (3)–(4) (including the singular trial). Cohen's one-link density has $k=4b$ and his energy has an additional factor $1/8$ relative to this unit sphere. We compare radial and angular sectors by concavity and modify both trials. No two-dimensional lattice gap is imported.

In spherical harmonics on $S^2$ the operator is
$L_j=-\partial_\theta^2-(2\cot\theta-k\sin\theta)\partial_\theta+j(j+1)\csc^2\theta$.
Compare $j\ge1$ with $j=1$. Write its radial factor as $\sin\theta\,u$. After subtracting three the operator on $u$ is
$$
 H_a=-(1-z^2)\partial_z^2+[5z-k(1-z^2)]\partial_z+akz,\qquad a=1,
$$
with weight $\sin^4\theta\,e^{kz}d\theta$. For $j=0$ differentiate a nonconstant eigenfunction equation to obtain $(L_1+kz)f'=\lambda f'$, hence $a=2$ after the same transformation. Conjugation by $e^{kz/2}$ gives the untilted operator plus $k^2(1-z^2)/4+(a-5/2)kz$. Its bottom is even and concave in the coefficient of $z$ by reflection and infimum of affine functions. So $a=2$ is bounded below by $a=1$. Smooth eigenfunctions in the indicated reductions have bounded $u$ with regular endpoint behavior. Compactly supported tests suffice by cutting off near each pole at cost $O(\epsilon^3)$ in the transformed form. For any positive smooth interior $v$, integration by parts leaves the square $\int v^2|(u/v)'|^2$ in angle coordinates plus the potential $H_1v/v$. This also permits singular $v$.

* For $v=\exp(-kz/5+kqz^2/10)$ this potential equals
$kq z^2+[k^2(1-qz)(4+qz)/25-kq/5](1-z^2)$. The bracket is at least $kq$ since $k(1-q)(4+q)=30q$ and $0\le q<1$.
* For $v=e^{tz}/(1+z)$ the potential **plus three** is
$k+1/(1+z)+t(2+3z)-(kt+t^2)(1-z^2)$. It is convex with derivative zero at $z=1$. Its minimum gives the other bound.
* As $k\to0$, use $v=\exp S$ with $S'=-k/5+2k^2 z/75+2k^3(1-z^2)/875$ in the $z$ variable. Substitution gives $H_1v/v=2k^2/15+O(k^4)$ uniformly, giving both bounds by the square and the Rayleigh quotient.
* At infinity take $u=\chi(z)/(1+z)$ with smooth cutoff one for $z\ge0$, zero for $z\le-1/2$. Using $v=1/(1+z)$, the cutoff derivative costs exponentially little relative to the denominator. The quotient is $k$ plus the mean of $1/(1+z)$ under density proportional to $\chi^2 e^{kz}(1-z)^{3/2}(1+z)^{-1/2}dz$ up to that error. Set $y=k(1-z)$. The weight gives $E y=5/2+O(1/k)$ and bounded second moment by expansion on $0\le y\le k$ against $y^{3/2}e^{-y}$, with exponentially small tail. Expanding the reciprocal gives the stated upper. The positive root $t$ gives the matching lower.

Thus the diagonal terms in (1) pay $E\lambda(k_i)|u_i|^2$ each before weighting, by the one-link spectral theorem. The field-dependent estimate is conditional on the **other** links, not on the value of $i$ itself.

## 3. A choice giving the full unsigned coefficient in every box

Take $v(x)=\sqrt{2/(n+1)}\sin(\pi x/(n+1))$ on $1,\ldots,n$, zero outside, $n\ge2$. Put $a=\cos(\pi/(2(n+1)))$, $Dv(x)=v(x)+v(x+1)$ on $0,\ldots,n$ and $e=Dv/(2a)$. Then $D^*Dv=4a^2v$ and $\|e\|=1$. Use
$$
                    w_{x,\mu}=e(x_\mu)\prod_{\nu\ne\mu}v(x_\nu).
$$
The two parallel opposite edges on a face have overlap $c$ as in §1. Any perpendicular pair has overlap $a^2$ by the two one-dimensional overlaps of $e$ with $v$ and its shift. The mixed block of one face has norm at most one by differentiating two unit quaternion factors. On scalar arrays $w_i|u_i|$ the unsigned parallel incidence in each transverse direction is the one-dimensional adjacency divided by $c$, of norm 2. Between orientations $\mu,\nu$ the four possible neighbors give $D_\mu D_\nu^*/a^2$ on those coordinates, identity elsewhere, of norm 4. The row sum on orientations gives $3\cdot2+3\cdot4=18$. Consequently
$$
     Q\ge\sum_i w_i^2 E[(\lambda(k_i)-18\beta)|u_i|^2]
                 \ \ge\ (3-18\beta)W .                            \tag{4}
$$
This verifies positivity at small $\beta$ without a box-size loss. It does not cover large $\beta$.

## 4. Why even exact one-link gaps are insufficient pointwise

On an even four-torus of sides at least four set $U_\mu(x)=(-1)^{\sum_{\nu<\mu}x_\nu} I$. All plaquettes equal $-I$, and $k_i=6\beta$. In invariant link frames the unscaled Hessian is $-d^*d$ for the ordinary lattice curl $d$, since expanding each oriented product gives minus the squared infinitesimal curl in the second variation. Its diagonal is $-6I$. On $a_\mu(x)=(-1)^{\sum x_\nu}v_\mu$ with $\sum_\mu v_\mu=0$ and $v_\mu$ imaginary quaternions, $d^*d=16 I$ by the Fourier symbol. This is a nine-dimensional horizontal subspace. Thus even the unlocalized **mixed** matrix plus the exact conditional diagonals has value $\lambda(6\beta)-10\beta=-4\beta+O(1)$ on unit vectors there.

At this reducible field a smooth invariant gradient need not realize such a direction. Perturb to irreducible fields tending to it, for example by changing two links on distinct loops to small noncommuting rotations, leaving a spanning tree untouched. The gauge action at the center has a three-dimensional Lie stabilizer. Continue a maximal independent set of orbit tangents from the center and project the nine-space off them, changing it by $o(1)$ in operator norm. At nearby irreducible fields at most three further orthogonality conditions remain. A nonzero horizontal direction with strict negative value therefore persists, by continuity of the finite matrices and of the conditional gaps (bounded density comparison). At a free orbit of the effective compact gauge group every horizontal covector is realized by an invariant smooth function via a transverse slice and a local cutoff. This refutes a pointwise payment even on the indicated gradients. It does **not** refute (1), which integrates the same $f$ and keeps derivative squares. In particular a vector localized near the negative field pays additional derivative energy.

**Decision.** Retire the pointwise payment. Test the signed box form after using the free collar and conditional derivative terms to pay the negative backgrounds. Arbitrary *frozen inner* links can manufacture the wells of [CW195](critic195.md). The outer pin quantifier is still demanding. The product and translate method is motivated by [Lemm and Xiang](https://arxiv.org/pdf/2112.07756), Theorem 2.2 and (3.1), (3.4)–(3.5) for finite-dimensional frustration-free projectors, and the mixed integration by parts by [Cohen's anisotropic paper](https://www.alphaxiv.org/abs/2612.anisotropic-su2-yang-mills-langevin-gap), Lemma 3.1, pp. 7–8. Neither the projector hypothesis nor small transverse couplings hold in this problem. Here (1) uses a separate reciprocal overlap on each signed pair. [Finite diagnostics](link212c.py) test spectra of the overlap matrices, gradient trial residuals, the Gaussian false mass and the center twists. Same-family work, no independent or formal verification or continuum result.
