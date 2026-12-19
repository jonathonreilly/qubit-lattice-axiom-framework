# CH74. A sharp conditional decay rate inside the magnetic box limit

19 December 2026 UTC. Input 8dcff452c. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [DM74 (2)](domain74.md) and its Wilson inputs. Independent review open.

## 1. Two ends of a box

Use the sizes, laws and full exterior $\mathcal E_m$ of DM74. Take
$$
                 D=(0,1)^3\times(-1,T+1),\qquad T>0.
$$
At times 0 and $T$ respectively read bounded continuous invariant functions $F_m,G_m$ of finite lists of magnetic smears as in DM74, using only the respective layers. Use any of the three tangential orientations and smooth compactly supported spatial profiles inside the unit cube. Put
$$
 L_T(F,G)=\lim_{(1)\ {\rm of\ DM74}}
                  E|\operatorname{Cov}(F_m,G_m\mid\mathcal E_m)|.
$$
The limit exists by the joint assertion there applied to both functions and their product. Write $\omega_*=\pi\sqrt 2$. Then
$$
 \boxed{\displaystyle
 L_T(F,G)\le
    \frac{\sinh \omega_*}{\sinh((T+1)\omega_*)}
       \|F\|_\infty\|G\|_\infty .}                                 \tag{1}
$$
This is uniform in the finite lists **after** the limit. For one fixed nonnegative smooth bump $b$ and the same reading $F=G=\exp(-|M_{12}(b)|^2/2)$ at both ends we have
$$
       L_T(F,F)>0\quad(T>0),\qquad L_T(F,F)\asymp e^{-\omega_* T}
                              \quad(T\to\infty).                   \tag{2}
$$
In particular at unit aspect there is information even given the raw exterior. For the two invariant lists $X_m,Y_m$ containing this reading, conditional Pinsker and Jensen give $\liminf I(X_m;Y_m\mid\mathcal E_m)\ge2 L_T(F,F)^2$ in nats, using the product test in $[0,1]$. The exponent in (1) scales inversely with the transverse width if both end buffers are scaled with that width.

## 2. The projected covariance

For one color write $q_t$ for a tangential two-form with smooth spatial coefficients $b_{ij}$ times a delta function on layer $t$. Let $j=d_s^* b$ be its spatial curl adjoint. Thus $j$ is divergence free and compactly supported. For component $i$ expand $j_i$ in the orthonormal basis on the spatial cube with cosine in coordinate $i$ and sines in the other two. Use $\sqrt2\cos(\pi n x)$ and $\sqrt2\sin(\pi n x)$ for positive indices, and 1 for the zero cosine. Write $j_{i,n}$ for the coefficients. Only $n_i$ can be zero, and $\omega_n=\pi|n|\ge\omega_*$. For another test $q'_{t'}$ the covariance of the $U$ part of DM74 is
$$
 \langle u_t,u'_{t'}\rangle
       =\sum_{i,n}j_{i,n}j'_{i,n}\,g_n(t,t'),\qquad
 g_n(t,t')=
 \frac{\sinh(\omega_n(1+\min(t,t')))\sinh(\omega_n(1+T-\max(t,t')))}
      {\omega_n\sinh(\omega_n(T+2))}.                              \tag{3}
$$

To verify this projection, build a one-form $A$ with temporal component zero and spatial coefficients at time $s$ equal to $j_{i,n}g_n(s,t)$. The kernel vanishes at both time boundaries, solves $(-\partial_s^2+\omega_n^2)g_n=\delta_t$ by the derivative jump, and has energy $g_n(t,t)\le1/(2\omega_n)$. The series therefore converges in the first Sobolev norm. The tangential components of $A$ vanish on every face. Its divergence vanishes since each derivative changes the cosine into the corresponding sine and $\sum_i n_i j_{i,n}=0$ at all positive indices by testing against the all-sine function. Terms with a zero index differentiate to zero in their own direction.

Extend $A$ by zero. The distributional curl has no boundary measure by the tangential condition, hence is a square-integrable closed form supported in $\overline D$. By DM74 §3 it lies in $\mathcal H_D$. For every smooth compactly supported one-form $h$ inside,
$$
        \langle dA,dh\rangle=\langle j,h_s(\cdot,t)\rangle
                      =\langle q_t,dh\rangle=\langle Pq_t,dh\rangle ,
$$
where $h_s$ denotes the spatial components. This follows by zero divergence and the scalar equations in the interior. Thus $dA=u_t$. In pairing two such solutions, the integral of the curls equals the integral of the full gradients, by zero divergence and the tangential boundary condition. Explicitly in each cross term $\int\partial_i A_j\,\partial_j A'_i$ for $i\ne j$, integrate first in $i$ using $A_j=0$ at those faces, then in $j$ using the vanishing of the tangential derivative $\partial_i A'_i$ at the $j$ faces. This yields $\int\partial_j A_j\,\partial_i A'_i$. The diagonal terms already have that form. Use finite spatial sums grouped by $n$ before taking the Sobolev limit. The scalar energy pairing gives (3).

The diagonal time kernels at 0 and $T$ agree. Their cross to diagonal ratios are
$$
            g_n(0,T)/g_n(0,0)=\sinh(\omega_n)/\sinh((T+1)\omega_n).
$$
These decrease with $\omega_n$, since $x\coth x$ increases for $x>0$ by $\sinh(2x)>2x$. Cauchy–Schwarz in the weighted sum (3), including all colors, bounds every linear correlation between the two Gaussian lists by the coefficient in (1).

For fixed $V$ in DM74, adding the means leaves this Gaussian bound for all centered functions in second norm. Indeed remove zero variances, whiten each side on its range and diagonalize the cross matrix by orthogonal changes. In standard coordinates the pairs have correlations $r_i$ bounded in modulus by that coefficient, with unmatched coordinates independent. The product normalized Hermite polynomials diagonalize the pairing with factors $\prod r_i^{l_i}$, by expanding the Gaussian exponential generating functions. They are complete since a square-integrable function orthogonal to polynomials has entire Gaussian Laplace transform with all derivatives zero, hence vanishes by Fourier uniqueness. Every nonconstant product costs at most the largest $|r_i|$. This proves (1) after averaging, without a factor counting the smears.

## 3. Exciting the lowest mode with a length

Take just $b_{12}=b$, smooth nonnegative nonzero supported in $(1/8,3/8)^3$. Then $j=(\partial_2 b,-\partial_1 b,0)$. The coefficient $j_{1,(0,1,1)}$ is nonzero by integration by parts since $\cos(\pi x_2)\sin(\pi x_3)$ is positive there. Write
$$
 v_D=\sum j_{i,n}^2 g_n(0,0),\qquad z_D=\sum j_{i,n}^2 g_n(0,T).
$$
Both depend on $T$. We have $0<z_D<v_D$ and
$$
 z_D\sim e^{-\omega_* T}
    \sum_{\omega_n=\omega_*,i} j_{i,n}^2
                      \frac{2\sinh^2(\omega_*)e^{-2\omega_*}}{\omega_*}.
                                                                    \tag{4}
$$
Indeed each rescaled kernel is bounded by $C/\omega_n$ for $T\ge1$, and the higher frequencies drop out. Also $v_D$ has a finite positive limit by (3).

Let $v,c(T)$ denote the free variances and covariance from [GX71 §3](gibbs71.md). Thus $v=c(0)$ and $c(T)\sim C_b T^{-4}$ with $C_b>0$ by rescaling. The random means $x,y$ at the two layers from $V$ have per-color variance $v-v_D$ and cross covariance $c(T)-z_D$. Their variance is bounded below uniformly by $c(2)^2/v>0$. Indeed the same test at time $-2$ is exterior and its projection is orthogonal to $\mathcal H_D$, as is seen by smooth approximation in the normal coordinate using MF70 §3. Pair it with the reading at zero and use Cauchy–Schwarz. Reflect for the other side. Thus as $T\to\infty$ the two means converge jointly to independent nondegenerate normals.

For fixed means let $K_z(x,y)$ be the covariance of the two shifted length functions under three independent Gaussian pairs of variance $v_D$ and covariance $z$. At zero means,
$$
 K_{z_D}(0,0)=((1+v_D)^2-z_D^2)^{-3/2}-(1+v_D)^{-3}>0 .
$$
This follows by the two-dimensional Gaussian integral in each color. Continuity and positive probability near zero even for singular Gaussian means give strict positivity in (2). At large $T$,
$$
 K_{z_D}(x,y)=z_D\,\nabla f_D(x)\cdot\nabla f_D(y)+O(z_D^2),\qquad
 f_D(x)=(1+v_D)^{-3/2}\exp\{-|x|^2/(2(1+v_D))\}.
$$
Differentiating the Gaussian average in the cross covariance applies $\sum_i\partial_{x_i}\partial_{y_i}$ to the product, by the Gaussian characteristic function. Two derivatives are uniformly bounded since the original functions have bounded second derivatives. The mean absolute value of the dot product tends to a strictly positive constant by the independent limiting means. This and (4) prove the sharp lower.

The signed average has a different prefactor. With $B(z)=((1+v)^2-z^2)^{-3/2}$ it equals
$$
    B(c(T))-B(c(T)-z_D)
            \sim 3(1+v)^{-5} c(T) z_D .                            \tag{5}
$$
For the second term use two independent interior draws with the same exterior, as in DM74 (2). Without conditioning the covariance is $B(c(T))-B(0)$ of order $T^{-8}$. Thus the product of the two exterior predictions carries the polynomial tail even though the interior conditional covariance decays exponentially. Dropping that product in the law of total covariance would give a false gap argument.

The geometry supplies the rate here. The limit in DM74 precedes $T\to\infty$, the transverse width stays fixed, and the supremum in (1) concerns fixed finite continuum tests after taking the limit. There is no assertion of a bound on the full Wilson transfer at fixed cutoff, nor of a surviving positive rate when the walls are removed.
