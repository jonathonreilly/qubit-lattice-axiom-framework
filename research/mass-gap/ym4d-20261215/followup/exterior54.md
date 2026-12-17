# QR54. A quantitative exterior estimate for every bounded slice reading

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54 with review and explicit calibration by ratecrit54. Same-family analytic work. [ET54](tail54.md) left an unspecified inverse cost in its finite-box estimate. We get an explicit power uniformly over a full measurable class by changing the local approximation norm **before** tiling. No weak-field approximation, measured input or uniform physical gap is used.

Use ET54's translation-invariant DLR law for isotropic four-dimensional pure SU(2) Wilson, unit quaternions, half trace, probability Haar, $\beta\ge1$. Time is the direction of $U$. For a rectangular spatial vertex block $B$ containing $q\ge1$ internal links, put $F=f(X_B)$, $|f|\le1$ real measurable and gauge invariant. Place the block with one corner at the spatial origin at time zero, write $\mathcal B_R$ for the exterior in ET54, and let $0<\eta<1/3$. Then uniformly
$$
 E\left|E\left[F-UF\mid\mathcal B_R\right]\right|
                 \le e^{C_\eta\beta q} R^{-1/3+\eta}
                 \qquad (R\ge1).                                      \tag{1}
$$
This is a difference of predictions, **not** prediction of an undifferenced mark or a relative loss after arbitrary waits. The estimate even allows a supremum over all such continuous tests *inside* the expectation, with the simultaneous version specified below. The conditional sign is adapted to the entire exterior. No covering number of the test class enters.

## 1. An inverse for the fields of the untouched links

On the $q$ links write $C(x,y)=\exp(\beta\sum_i x_i\cdot y_i)$, also denoting its Haar operator by $C$. Use the positive feature $\Phi(x)$ with kernel $C$, $\|\Phi(x)\|^2=e^{\beta q}$. Write $W(x)$ for the exponential of the spatial action in the **positive** sign convention $\beta\sum\operatorname{Re}U_p$ on internal plaquettes, omitting constants. Both $W,W^{-1}\le e^{4\beta q}$ by incidence. A key feature of the rectangle is that a spatial plaquette that touches an internal link but is not wholly inside has only one internal link. Indeed any two edges already use at least three corners, forcing the whole face into the box. Thus at one endpoint of an active temporal crossing, fixing the other links and excluding that crossing, the remaining density is
$$
               W(x) w(x),\qquad w(x)=e^{\sum_i h_i\cdot x_i},
                    \qquad |h_i|\le5\beta                             \tag{2}
$$
up to a constant. This is in temporal gauge. The bound includes the other temporal neighbor. We only apply this to the free-ended cylinder used for the DLR comparison, away from all its boundaries.

For $0<r<1$ we have the volume-explicit estimate
$$
                    \|C^{-r} w\|_2\le e^{C_r\beta q} .               \tag{3}
$$
Here $C$ is **unnormalized**. To prove it on one link use the Haar character expansion of [RT54 §1](root54.md). The eigenvalue at degree $l$ is $\lambda_l=2 I_{l+1}(\beta)/\beta\ge(\beta/2)^l/(l+1)!$. Rotate the pole of the field to identity. At length $b\in[0,5\beta]$ the expansion coefficient on the unit-norm character is
$$
 (l+1)\frac{2I_{l+1}(b)}{b}
   \le e^b\frac{(b/2)^l}{l!}.
$$
The limit at zero is understood. In the Bessel series use $(l+1+p)!\ge(l+1)!p!$ and $I_0(b)\le e^b$. Thus the norm is at most the sum of
$$
 e^{5\beta}(l+1)^r\,
      \frac{(5(\beta/2)^{1-r})^l}{(l!)^{1-r}} .
$$
With $\delta=1-r$ and $u=5^{1/\delta}\beta/2$, the factorial term including its numerator is $(u^l/l!)^\delta\le e^{2\delta u}2^{-\delta l}$. Sum the resulting series, bounding $(l+1)^r$ by $l+1$. Tensoring gives (3) with $C_r=5+\delta5^{1/\delta}-2\log(1-2^{-\delta})$. We enlarge this constant in subsequent bounds. The endpoint $r=1$ is generally false already at $b=\beta$, when the inverse coefficients are $l+1$.

## 2. Project before paying for a skew operator

For $D\ge1$ let $V_D$ be the finite span of eigenfunctions with $\lambda\ge D^{-1}$ on the product. All low inverse costs are selected by the **product eigenvalue**. Let $P_D^W$ be the orthogonal projection onto this same span using weight $W\,dx$. Componentwise, set
$$
     B(x)=P_D^W\big(f(\cdot)\Phi(\cdot)\big)(x)=A\Phi(x).
$$
The last representation holds with $\|A\|\le e^{9\beta q/2}\sqrt D$. Indeed use a real orthonormal Haar eigenbasis $e_j$ and feature coordinates $\sqrt{\lambda_j}e_j(x)$ (the character expansion or its matrix coefficients). The squared sum of the vector coefficients of $B$ is $\|B\|_{L^2(dx)}^2\le e^{C\beta q}$ by weighted contraction. Divide each by $\sqrt{\lambda_j}$ on $V_D$ to define the columns of $A$, zero off this set, and use the Hilbert–Schmidt bound. This works for rough $f$ without any estimate on its own polynomial tail.

Define the corrected odd reading $\widetilde G$ by
$$
 C(x,y)\widetilde G(x,y)
       =\langle A\Phi(x),\Phi(y)\rangle-\langle\Phi(x),A\Phi(y)\rangle.
$$
It is the insertion of a skew-adjoint feature operator of norm at most $2\|A\|$. Both $\|\widetilde G\|_\infty$ and that norm are at most $K=2e^{13\beta q/2}\sqrt D\ge4$. The required approximation is
$$
 \left|\int C(x,y)\big(f(x)-f(y)-\widetilde G(x,y)\big)
           W(x)w(x) W(y)w'(y)\,dx\,dy\right|
 \ \le e^{C_r\beta q}D^{-r}
                 \int C(x,y) W(x)w(x) W(y)w'(y)\,dx\,dy.              \tag{4}
$$
For the first endpoint integrate $f\Phi-B$ against $w$ in the $W$ inner product. Its norm is at most $e^{C\beta q}$. By orthogonality one may subtract from $w$ its **Haar** projection onto $V_D$, leaving norm at most $e^{C\beta q}D^{-r}\|C^{-r}w\|_2$ in the weighted space. Apply (3), pair with $\Phi(y)$ and integrate. Interchange the endpoints for the other term. The denominator is at least $e^{-C\beta q}$ by elementary bounds. This proves (4). Discarding the interior plaquette weight before taking the projection would leave higher-degree terms in the unknown field of (2).

## 3. Why the average error can be tiled

Use [ET54 §2](tail54.md) with a grid of translates of this box and its next row, with collars avoiding any interaction between distinct active pairs. A fixed temporal pitch four and spatial pitches the side lengths plus four suffice. If $R\ge C(q+1)$ the number of interior pairs can be taken at least $cR^4/(q+1)^3$. Use the sign $\sigma_b$ of each prediction of $G_b=F_b-UF_b$ given the common exterior of the tiled box. These are constants for its conditional integral. Compare that integral of the positive exponential with the open cylinder at the boundary cost of ET54 before taking temporal gauge.

For $0<t\le1/(2K)$ replace the exponential by the product of $1+t\sigma_b G_b$, paying $\exp(4Mt^2)$ for $M$ tiles. **Inside this product** replace each factor by $1+t\sigma_b\widetilde G_b$ one at a time. Every other factor is nonnegative and independent of the current two blocks as a function of their arguments when the other links are fixed. Each new factor is at least $1/2$. By (4) the relative price per replacement is at most $1+2t e^{C_r\beta q} D^{-r}$, even with all those earlier replacements present. This is an estimate after integration, with no assertion of small pointwise error. The product of the corrected factors costs at most $(1+t^2K^2)^{M/2}$ against the empty Perron power by the skew feature calculation of [CU52 §3](continuum52.md). The half spatial weights stay on the original transfer. As there, the Perron power times the endpoint norms over the actual free integral costs at most $\exp(C\beta R^3)$.

Jensen and exterior inclusion as in ET54 now yield
$$
 E|E(G\mid\mathcal B_R)|
   \le C\left(\frac{\beta(q+1)^3}{Rt}
                     +K^2t + e^{C_r\beta q}D^{-r}\right).
$$
Use $t=(2K\sqrt R)^{-1}$ and $D=R^{(1+6\eta)/3}$, then $r=(1-3\eta)/(1+6\eta)$. Thus $\sqrt{D/R}=D^{-r}=R^{-1/3+\eta}$. Absorb polynomial factors into the exponential. For smaller boxes use the trivial bound two. This proves (1).

The proof works with deterministic different tests at the grid points. Choosing the tests separately using the **common tiled exterior** also works since the bounds are uniform. In particular, for a fixed countable list the expectation of the supremum of the absolute conditional means satisfies (1) too. Take finite lists, choose a maximizing index and sign at each translate after conditioning, and use conditional Jensen for the maximum in the exterior inclusion. Then use monotone convergence. One can take a countable uniformly dense family in the continuous unit ball of invariant functions on the compact block, which gives total variation duality on its gauge quotient.

## 4. What this excludes

For fixed $\beta,q$, (1) gives a rate for the exterior prediction of the **first difference**, and [ET54 (4)](tail54.md) compares the undifferenced prediction with an average of length $o(R^{1/3-\eta})$. The bound also works if $\beta q=o(\log R)$ with a strict power margin. It need not work for a fixed physical block with $q$ of order $a^{-3}$ or for every logarithmic trajectory. A constant phase cancels in the difference. In ET54's sign control the elementary predictor at distance $R$ has coefficients $r^R/(1+r^{2R})$ at each end. Advancing the center one step changes those coefficients by at most $2(1-r)r^{R-1}/(1-r^{4R})$ each, by the two-arm formula. This is $O(1/R)$ uniformly in $0<r<1$ since $1-r^{4R}\ge R(1-r)r^{R-1}$. Thus arbitrarily slow signs also have a small first difference. Quantitative exterior control of **undifferenced** signals on the physical scale remains open. No identification of an infinite-volume Gibbs phase with the stationary cube limit is made.

[Replay](exterior54.py) · [output](EXTERIOR54.txt). The finite test perturbs the projection weight and the second, skew, term. Same-family diagnostics only.
