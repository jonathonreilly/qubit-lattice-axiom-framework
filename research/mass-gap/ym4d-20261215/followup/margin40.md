# MV40. A second-moment perimeter bound by summing the alternating products

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, critic40. Working derivation on the inputs of [SR40](surface40.md), including its conclusion, and the earlier local Wilson estimates at [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3). No pressure, spectral or matching assumption. No independent verification.

Use the ordinary isotropic Wilson SU(2) probability law in four dimensions, proportional to $\exp(-\lambda^2 H_W)$ in probability Haar with $H_W=\sum_p(1-\operatorname{Re} U_p)$, half trace, $\lambda=\sqrt\beta$. For each fixed $C$ and any axis rectangle $W$ with longer side $s\le C\lambda^{4/5}$,
$$
                        \|\lambda(1-W)\|_2\lesssim \sqrt s .          \tag{1}
$$
Take even periods larger than a sufficiently large fixed multiple of $\max(s,\sqrt\lambda)$, or take time infinite first at fixed spatial cutoff. The constant in the margin accommodates all fixed patch enlargements. Here $\lesssim$ permits fixed powers of $\log(2\lambda)$. By subdivision the bound at larger sizes $l$ is $\sqrt l+l^2\lambda^{-6/5}$ with the corresponding margin. **Only second moments** are asserted at this improved scale.

Keep SR40 for $s\le\lambda^{2/3}$. In the rest of the proof $v$ is the dyadic ceiling of $8s$, $t\asymp\sqrt\lambda$ dyadic with a small prefactor, $K(z)=(1+|z|)^{-3}$, $K_t=K1_{|\cdot|\le Ct}$. The SR40 input gives scaled loop chords
$$
  g(l)=\sqrt l+l^2/\lambda
$$
up to logs through any required fixed multiple of logarithmic moment order for loops of logarithmically many runs in side $l\le C'v$. Cancel common prefixes before sorting. Use [CT34 §6](collar34.md) at $t$ for centered singletons with residual of second norm $\lesssim\lambda^{-1}$, bounded fourth norm, potential $h_j$ bounded by $C K_t(\cdot-j)$, ordinary curl kernel of logarithmic first norm, and derivatives $D^j_\alpha$ with the inner transported generators. Interpolation to order $2J/(J-2)$, $J=\lceil\log(2\lambda)\rceil$, preserves the residual estimate up to logs. The exact field decomposition and product rule are [PC39 (3)](paths39.md), with $\delta A=\lambda^{-1}\sum X_i^*A_i$ in the normalized law.

## 1. Summing the plane before estimating its residual

Let $F_i=\lambda\operatorname{Ad}_{G_i}\operatorname{Im}U_i$ on the oriented planar array $S$ of the rectangle in a common dyadic tree $G$ and take one color component $e$. Use the common cutoff $\chi$ of SR40, equal to one through $S$ with transition at distances comparable to $v$ from every base on $S$. With $h=\chi\Delta^{-1}\partial S$ in this color, $\partial S$ the signed edge boundary, we claim
$$
             \left\|\sum_{i\in S}e\cdot F_i-\lambda D_h H_W\right\|_2
                       \lesssim \sqrt v .                            \tag{2}
$$
Use the decomposition [W11.4](signed11.md) on the sum of the cutoff Green potentials as in SR40. The annular weights have magnitude $\lesssim v^{-2}$ since each of at most $v^2$ faces contributes $O(v^{-4})$. The local terms have weights bounded by a common deterministic majorant
$$
     w_x=C\sum_{i\in S}K(x-i)\le C'/(1+\operatorname{dist}(x,\Pi)),
 \qquad \|w\|_{\ell^1}\lesssim v^3,\quad\|w\|_{\ell^2}\lesssim v ,
$$
on the active $O(v)$ box, where $\Pi$ is the coordinate plane. The second norm follows by summing over the two normal coordinates. Both real cube errors cost $\lesssim v^3/\lambda^2\lesssim\sqrt v$ by [H17.3](heat17.md).

For the local term $\sum w'_x b_x\cdot F_x$, $|w'_x|\le w_x$, take the shifted grid of [P34+ §2](period34-plus.md) with $s_x$ the first common side for a fixed neighborhood of $x$. The grid satisfies $\Pr(s_x\ge l)\le C/l$ at dyadic $l$. A single deterministic shift therefore gives, with $f_x=w_x g(s_x)$ and $B=v(1+v^{3/2}/\lambda)$,
$$
 \|f\|_{\ell^1}\lesssim v^3,\quad\|f\|_{\ell^2}\lesssim B,\qquad
 \|w\sqrt{s_x}\|_{\ell^2}\lesssim v .                               \tag{3}
$$
Indeed the first moments of $g(s_x)$ and $s_x$ are log-bounded as $v\lesssim\lambda$, and $\mathbb E_{\rm grid}g(s_x)^2\lesssim1+v^3/\lambda^2$. Average the sum of the three normalized costs with the last two squared.

Insert the centered score at $x$ in this local term. Its coefficient $c_{x\alpha}$ contracts $b_x$ with the singleton color in the outer frame and costs $\lesssim g(s_x)/\lambda$. The residual and product-rule correction cost $\lesssim v^3/\lambda^2$ combined. For the latter, $D^x_\alpha c_{x\alpha}$ costs $\lesssim g(s_x)/\lambda$ before the extra division. On a common prefix differentiate by a commutator with a deviation, and on a suffix compare the inserted color to the endpoint by the loop of scale $s_x$. The centered inner offset puts the connecting path at this scale when $s_x<t$. The aligned derivative at identity pairs to zero and the differentiated moving color multiplies $b_x$. The absolute sum of $K$ along any such path costs at most logs.

For the remaining divergence let $A$ be the sum of the fields with these coefficients and weights. By Young, the spatial second norm of entrywise fourth norms is $\lesssim tB/\lambda$. In raw link coordinates
$$
 \|\nabla A/\lambda\|_{L^2(\mathrm{HS})}
          \lesssim (t/\lambda)(v+\sqrt v\, B/\lambda).
$$
Indeed short suffix derivatives of $b_x$ have aggregate cost $O(\sqrt{s_x})$ and use the last estimate in (3). All prefix, rotation and inner field derivatives carry the smaller factor $g(s_x)/\lambda$ on paths of length $O(v)$. In the exact square [H37 (8)](heat37.md), Cauchy pays for the reversed product and the one-link bracket. Replacing the final face by identity in the Hessian costs $\lesssim(tB/\lambda)^2/\lambda$ by H17.3. For the transported curl, rotate the four insertions of each summand into its own singleton frame before estimating. Its ordinary curl costs $\lesssim B/\lambda$ after summing by Young, and residual transports cost $\lesssim(tB/\lambda)\sqrt t/\lambda$ in the same second norm. Thus
$$
       \|\delta A\|_2\lesssim B/\lambda+
               (t/\lambda)(v+\sqrt v\,B/\lambda)\lesssim\sqrt v .
$$
A bound using only $\|A\|_2$ and no curl would leave $tB/\lambda$, too large at $v\asymp\lambda^{4/5}$.

For the annulus read each orientation in its first axis on an open segment. On any one time row change the tree paths to the lower or upper coordinate paths of [AN34 §3](scalar34.md). Write $\nu$ for the absolute weights on that row. Then $\|\nu\|_{\ell^1}\lesssim v$, $\|\nu\|_{\ell^2}\lesssim v^{-1/2}$ and $\|K_t*\nu\|_{\ell^2}\lesssim1$ by the three-dimensional kernel sum and $O(v^4)$ support. The difference coefficient in PC39 (3) costs $\lesssim b=g(v)/\lambda$. Its singleton derivative has the same bound before division, since aligning a path insertion with the endpoint color gives zero bracket, also on the reversed last step using the prefix through it. The raw gradient cost is $\lesssim\sqrt v/\lambda$ after division by counting occurrences. The residual, product correction and [DA33.2](divergence33.md) therefore cost together
$$
       \lesssim vb/\lambda+b+\sqrt v/\lambda\lesssim v^{-1/2}.
$$
The last inequality uses $v\lesssim\lambda^{4/5}$. AN34 (5) at order two now bounds the lower reading by the same size, using the coefficient norm and the lower minus upper difference. Return to the original paths, sum the $O(v)$ rows and the orientations by triangle inequality. This proves (2), without high moments on the summed residual.

## 2. The alternating products of small rectangles

Use the exact splits of P34+ §2 on the dyadic cells of face bases. At side $l$ there are $O((1+v/l)^2)$ occupied parents. Write $A_i$ for their at most four child holonomies in child frames and $D_i$ for the loop taking the child frame into the parent frame along the prescribed one or two sides. Thus the parent word in its frame is $\prod_i D_i A_i D_i^{-1}$ in the splitting order. Each of these loops reduces to diameter $O(l)$ after cancelling the common tree prefix. Set $L$ a dyadic scale comparable to $\lambda^{1/5}$.

At sides $l>L$ the ordinary chord product estimate costs $\lesssim g(l)^2/\lambda$ per parent for the difference between the scaled parent imaginary part and the sum of the child parts. Summing this difference costs
$$
                  \lesssim v^2/(\lambda L)+v^4/\lambda^3
                         \lesssim\sqrt v.                            \tag{4}
$$
At $l\le L$ put $x_i=\lambda\operatorname{Im}A_i$, $z_i=\lambda\operatorname{Im}D_i$. By the quaternion product formula that difference is
$$
 \lambda^{-1}\left(\sum_{i<j} x_i\times x_j+
                 2\sum_i z_i\times x_i\right)
                 +O_{L^2,\log}(l^{3/2}/\lambda^2).
$$
The omitted imaginary terms contain three chord factors, counting real deviations twice. Linearize each $x_i,z_i$ separately by the signed swaps after [CW40 (3)](carry40.md). The error per factor in fourth norm is $\lesssim l^{5/2}/\lambda$, while its norm and the linear approximation's are $\lesssim\sqrt l$ since $l^2\lesssim\lambda$. Thus the further error is $\lesssim l^3/\lambda^2$ per parent, totaling $\lesssim v^2 L/\lambda^2$.

It remains to bound, at one side $l$, the sum of the alternating products before the common $\lambda^{-1}$. These have the form
$$
             \sum w_{jk}\ e\cdot(F_j^{P}\times F_k^{Q}).
$$
Keep repeated path choices as separate entries. Each factor in one parent has absolute coefficient sum $\lesssim l^2$ and per-face sum $\lesssim1$ since a run swap sweeps each face in its rectangular array once. Thus for $\nu_j=\sum_{k,P,Q}|w_{jk}|$ we have
$$
 \|\nu\|_{\ell^1}\lesssim v^2l^2,\quad
 \|\nu\|_\infty\lesssim l^2,\quad
 \|K_t*\nu\|_{\ell^2}\lesssim vl^3 .                                \tag{5}
$$
Indeed each parent contributes $\lesssim l^4$ in its $Cl$ neighborhood, with bounded parent overlap there. A ball of radius $r\ge l$ sees at most $C(r/l)^2$ parents since their lower cells belong to the same plane of bases. For the last inequality use $K*K(y)\le C(1+|y|)^{-2}$ by splitting two near balls and dyadic tails. In radius $l$ around each $j$ its sum against $\nu$ costs $\lesssim l^4$ using the supremum. Farther dyadic shells cost $\lesssim l^2$ apiece by planar counting. Multiply by $\|\nu\|_{\ell^1}$ and take the square root.

Insert the centered singleton score for $F_j$ at $t$. The residual costs $\lesssim\|\nu\|_{\ell^1}/\lambda$. The field and scaled raw gradient in DA33.2 cost $\lesssim \|K_t*\nu\|_{\ell^2}$ together. The other elementary face has bounded fixed moments and its scaled gradient has a bounded direct insertion plus the path contribution $\lesssim\sqrt v/\lambda$. In the product correction a derivative on a path costs $\lesssim1/\lambda$ by path summability. For the direct derivative of $F_k$ the generator at its edge differs from the transported singleton color of the first factor by $\lesssim\sqrt l/\lambda$ in second norm. Indeed the two paths retain the same prefix into the parent and the centered singleton connects $j$ to the raw insertion within $O(l)$ after prefix cancellation. The final face product costs $O(1/\lambda)$ to replace by identity. The remaining oriented insertion is **parallel to the first factor's generator** and its cross product with that generator is zero. This argument includes $j=k$.

Restoring the factor $1/\lambda$ and summing the small sides gives
$$
   \lesssim vL^3/\lambda+v^2L^{5/2}/\lambda^2\lesssim\sqrt v.         \tag{6}
$$
The first term is of the allowed order at the endpoint. Bounding all parent errors in absolute value without this cancellation would leave $v^2/\lambda$.

## 3. The actual loop

All child sums telescope in the chosen common frame. For $X$ a component of $\lambda\operatorname{Im}W$ conjugated by the tree path to its initial corner, (2), (4), (6) give $\|X-\lambda D_h H_W\|_2\lesssim\sqrt s$. By P34+ (8), $|D_h X|/\lambda\lesssim s$ since each boundary edge supplies a Green kernel summable on the prefix and sides. The divergence-free score identity gives
$$
            \mathbb E X^2\lesssim\sqrt s\,\|X\|_2+s.
$$
The real deviation costs $\lesssim g(s)^2/\lambda\lesssim\sqrt s$ by SR40 in fourth norm and the chord identity. This proves (1). The estimate uses no comparison of two boundary laws. Any consequence at a slower tuning must still account for products needing higher moments. In particular one cannot simply substitute (1) for a logarithmic-order bound in path changes.

**Sources and checks.** In addition to the scope search in CW40 and SR40, used P34+ §2's cut order and explicit child transports, PC39's reversed insertion convention, H37's signed unit swaps, the local angular proof in AN34 §2, and the exact raw-adjoint identity in DA33. No source on a different gauge group supplies a perimeter comparison here. The [finite test](margin40.py) and [log](MARGIN40.txt) exercise the cut formula, the leading alternating terms and endpoint powers with perturbations. No empirical data or independent standing.

In a preliminary diagnostic at denominator 256, the squared error of a finite Taylor approximation was about 0.313, exceeding an unjustified absolute tolerance of 1/8. The diagnostic now checks exact coefficients of truncated products and error decrease, with changed signs and transport as adverse controls. No fixed finite Taylor tolerance is claimed.
