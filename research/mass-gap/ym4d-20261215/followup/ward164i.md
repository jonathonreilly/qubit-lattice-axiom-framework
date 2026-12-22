# WG164i. A constant potential in the nonlinear observation

22 December 2026 UTC. OpenAI Codex. Working proof using the experiment of [LC163i §1](local163i.md) and the Green estimates in [RP159i §3](return159i.md) and [CA159i §§1,3](curl159i.md). Verification open. This concerns the Gaussian comparison experiment only.

## 1. Estimate

Let $r\to\infty$, $r\le C\beta^{1/2-\eta}$ with fixed $\eta>0$, $\lambda=\sqrt\beta$. Take the full closed cube of radius $r$ and the tangential links at radius $Dr$, with $D$ a large fixed integer. In the **same** infinite twelve-component scalar Green field $G$ use LC (1) on each, with separate cutoffs of padding comparable to $r$, and independent Haar vertex gauges. Write $P_*$ for this joint law and $Q_*$ for its product of marginals. Then
$$
         \limsup_\beta \int (dP_*/dQ_*-1)^2\,dQ_*
                         \le C_0 D^{-8}.                           \tag{1}
$$
The constant is independent of $D$. The input cube for the smaller observation is contained in radius $2r$ and the outer input is in the shell of radii $(D\pm1)r$. A constant rotation kills the entire first Gaussian degree. To gain the other four powers in (1) we control mixed terms containing a constant **link** direction. Removing the nonlinear observation by total variation would be unjustified here.

## 2. An infinitesimal test

Let $G=\Sigma^{1/2}g$ on a full padded inner list (use the radius-$2r$ cube), with $g$ standard and $\Sigma$ the restriction of the infinite covariance. All links entering the weighted cubic are on this list. Put
$$
  L(g)=\Sigma^{-1/2}Y_\chi(G),\qquad
  Z=G-Y_\chi(G)=\Sigma^{1/2}(g-L(g)).
$$
Use the same formula on every link of the list for this calculation. A direction $h=\Sigma^{-1/2}u$ has $u_i(x)=u_i^0/r$, with constant color vectors $|u_i^0|\le1$. With $H_j$ denoting the multilinear Wick product in the indicated directions, we claim for $1\le j\le3$,
$$
  \sup_{|f|\le1,\ |v_i|\le1}
  |E f\, H_j(g;h,v_2,\ldots,v_j)|=o(1).                              \tag{2}
$$
Here $f$ tests the inner observation after averaging the vertex gauges. There is no smoothness or support restriction within that observation.

We give norm details for the derivative. Write $\lesssim$ allowing fixed log powers in $r+2$. For each input $v$ the extension of $\Sigma^{1/2}v$ of minimum gradient energy has gradient norm $|v|$, by the Green isometry. Thus its fourth norm is $O(|v|)$ by scalar Sobolev on the four-dimensional lattice (extend by multilinear interpolation as in [RC118 (3)](rare118.md)), its local second norm is $O(r|v|)$ and its row evaluations are bounded. Use a cutoff on a fixed enlargement for $u$ to obtain $|h|\le C$. Also $\|\Sigma^{-1/2}\|\le4$. We have
$$
   \|L'(g)\|\lesssim \|G\|_4/\lambda,\qquad
   \|L'(g)\|_{\rm HS}\lesssim\|G\|_2/\lambda.                        \tag{3}
$$
Indeed $L$ is one third the gradient in $g$ of LC's weighted cubic since its source is on the list. In the Hessian put the one difference on a variation, summing by parts if necessary. Terms differentiating the cutoff cost $O(1/r)$ instead. Pair the differentiated variation in second norm, the other two factors in fourth norms. For the Hilbert–Schmidt estimate the differentiated map is bounded and the undifferentiated variation multiplied by the base field has squared row norms summing to $O(\|G\|_2^2)$. These are the estimates of LC (8) on this finite restriction. In particular $\|L'(v)\|_{\rm HS}\lesssim r |v|/\lambda$.

Set $\psi(x)=-\sum_i x_i u_i^0/r$ in coordinates about the inner center. Let $M$ be multiplication at the initial vertex by $\operatorname{ad}_{\psi(x)}/\lambda$ (the quaternion commutator), $J=\Sigma^{-1/2}M\Sigma^{1/2}$. Then
$$
           \|J\|\le C/\lambda,\qquad
           \|J+J^*\|_{\rm HS}\le Cr/\lambda .                       \tag{4}
$$
To verify this, extend $\psi$ to zero outside radius $4r$ by a cutoff, so $\|M\|_\infty\le C/\lambda$ and $|\nabla M|\le C/(r\lambda)$. The minimum extension norm proves the first bound by the product rule. In the bilinear form for $J$, pair the full gradient of one minimum extension with the gradient of $M$ times the other extended field, meaning the gradient of their product. This is exact because a minimum extension is orthogonal in gradient norm to every zero-data perturbation. On symmetrizing, terms with $M$ at the same endpoint on both gradient slots cancel by skew symmetry. For the others the differenced field map has operator norm one and the field map multiplied by $\nabla M$ has Hilbert–Schmidt norm $O(r/\lambda)$ by bounded evaluation on $O(r^4)$ sites. This gives (4) even for the boundary of the finite list.

## 3. Gauge variation with small Gaussian divergence

Take a smooth cutoff $\omega$ in $\|G\|_4<2B r$, $|L|<2r$, equal to one on the half cutoffs, as a product of two rescaled fixed cutoffs, with $B$ sufficiently large and fixed. The half cutoffs hold with probability $1-o(1)$. Indeed $E\|G\|_4\le C r$ and this norm has bounded Lipschitz constant. Also $EL=0$ by color symmetry, so Gaussian Poincaré with (3) gives $E|L|^2\lesssim r^4/\beta$. On the support $\|Z\|_4\le C r$ by Sobolev, in particular $\max|Z_e|/\lambda=o(1)$. The two cutoff gradients cost $O(1/r)$ and $\lesssim 1/\lambda$ respectively.

For the vertex gauge $e^{t\psi(x)/\lambda}$ acting on the left and the inverse at the other vertex, the derivative of the scaled log of the transformed $e^{Z_i(x)/\lambda}$ at zero time is
$$
                        u+MZ+E_0(Z).
$$
A common generator at both ends gives exactly $MZ$. The remaining right tangent gives $u$ at zero log, with remainder $|(E_0)_e|\le C|Z_e|/(r\lambda)$ and derivative in the link of norm $\le C/(r\lambda)$ by smoothness. In standard coordinates solve for a vector field $V=h+Jg+\delta$ giving this precise variation:
$$
    (I-L'(g))\delta=-J L(g)+\Sigma^{-1/2}E_0(Z)+L'(g)(h+Jg).         \tag{5}
$$
The inverse has norm at most two by (3). We claim on this set, taking root mean squares against the original Gaussian with the indicated restriction,
$$
          \||\delta|\|_{L^2}+\|\|\delta'\|_{\rm HS}\|_{L^2}
                  \lesssim r/\lambda+r^2/\beta=o(1).                \tag{6}
$$
The first term on the right of (5) and its Hilbert–Schmidt derivative cost $\lesssim r^2/\beta$ in root mean square by (3)–(4). The second costs $\lesssim r/\lambda$ for both estimates by $\|Z\|_2\le Cr^2$ and bounded derivative row norms. Use (3) on $L'(g)h$ and $L'(h)$.

For $U=L'(g)Jg$, use the full Gaussian. The derivative $U'=L'(Jg)+L'(g)J$ has Hilbert–Schmidt root mean square $\lesssim r^2/\beta$ by (3)–(4), $\|MG\|_2\le C\|G\|_2/\lambda$ and $E\|G\|_2^2\le C r^4$. Test the mean against any fixed unit vector $v$. By the symmetric third derivative the result is $\operatorname{tr}(L'(v)J)$, bounded by $\lesssim r^2/\beta$ since $L'(v)$ is symmetric and (4) applies to the symmetric part. Gaussian Poincaré proves the value estimate. This use of the mean avoids a deterministic loss from a derivative on the base field. Differentiating the inverse in (5) adds $L'(\delta)$ inside it, controlled by (3). This proves (6).

For a vector field $v$ put $\operatorname{div}_\gamma v=g\cdot v-\operatorname{tr}v'$. Then
$$
           \|\operatorname{div}_\gamma(\omega V)-g\cdot h\|_{L^2}
                                      =o(1).                        \tag{7}
$$
Indeed the divergence of $Jg$ has second norm $\le C\|J+J^*\|_{\rm HS}$. For $\omega\delta$ extended by zero, use (6) and
$E|\operatorname{div}_\gamma v|^2=E(|v|^2+\operatorname{tr}((v')^2))$
from two integrations by parts. The gradient cutoff terms in direction $h$ vanish in norm. In direction $Jg$ the fourth-norm cutoff costs $O(1/\lambda)$ since $G$ varies by $MG$, and the other costs at most $C|U|/r$ by the derivative just estimated. Finally $g\cdot h$ has bounded fourth moment. This gives (7).

A smooth averaged reading has zero derivative along $V$ on the support, exactly by the gauge rule. Multiply by $P=H_{j-1}(g;v_2,\ldots,v_j)$ and integrate by parts. Thus
$$
       E f\,\{P\operatorname{div}_\gamma(\omega V)
                                  -DP[\omega V]\}=0.
$$
Replacing the divergence by $g\cdot h$ costs $o(1)$ by (7). Replacing $\omega V$ in the second term by $h$ also costs $o(1)$ by (6), the cutoff probability and $\|J^*v_i\|\le C/\lambda$. All fixed-degree factors have uniformly bounded second and fourth moments by Gaussian pairing. The remaining bracket is the Wick recursion, proving (2). Smooth bounded approximations on the finite compact observation space, averaged over gauges, give the measurable version by integration against the observation law weighted by the absolute polynomial. The errors were independent of derivatives of the reading.

## 4. Which low degrees survive

Whiten the two Gaussian input lists separately, writing $C$ for their cross matrix, mapping outer to inner. RP §3 gives $\|C\|_{\rm HS}\le C_1/D$. Split $C=C_c+C_r$ by subtracting from the Green kernel its value at the inner center, for each direction and color. The constant term $C_c$ has range in the span of the $h$'s, rank at most twelve. As in CA §3, two cutoffs of widths comparable to $r,Dr$ and the mixed gradient bound $O((Dr)^{-4})$ on the subtracted kernel give $\|C_r\|_{\rm HS}\le C_2 D^{-2}$. Indeed each derivative on the inner cutoff costs $1/r$ compensated by the subtraction over distance $O(r)$, and the larger collar for the outer cutoff can extend on both sides of the shell. The product of square-root volumes is $O(r^2(Dr)^2)$. Whitening costs at most this extension energy in the two arguments. A unit vector in the constant span corresponds to bounded coefficients $u^0$ by the local second-norm estimate preceding (3).

In degree $j$ the Gaussian likelihood in the product law has coefficient operator $C^{\otimes j}$ restricted to symmetric tensors in normalized Wick bases. This follows by expanding the joint moment of the two generating exponentials $e^{t\cdot g-|t|^2/2}$, giving $e^{t\cdot C s}$ for the two parameters $t,s$. Its squared norm is bounded by $\|C\|_{\rm HS}^{2j}$. The expansion holds in second norm for large $D$ by the Gaussian density formula in CA §3 and polynomial density. Observation conditions the density on the two outputs under independent sampling, a contraction in second norm. The first degree vanishes exactly since simultaneous color rotation in the smaller input is absorbed by its independent gauges.

In degrees two and three, each term with a $C_c$ leg vanishes in second norm after observation in the limit at fixed $D$. Indeed for an inner Wick product on unit directions with such a leg, the conditional mean has first norm $o(1)$ by (2) and bounded fourth norm by Jensen, hence second norm $o(1)$ uniformly. Expand each matrix factor by singular vectors. To bound the resulting Hilbert–Schmidt norm use the full ordered tensor basis on the outer side **before** symmetric projection, with the singular vectors for each respective leg. Squared coefficients sum to at most the product of the squared Hilbert–Schmidt norms, and each inner symmetric product after observation has norm $o(1)$ (normalization depends only on degree). Projecting the outer side and observing cannot increase this bound. The all-remainder terms have second norm $O(D^{-2j})$. The sum of degrees at least four has second norm $O(D^{-4})$ even before observation by geometric summation. This proves (1).

The skew part of the input rotation may have large Hilbert–Schmidt norm. Treating its entire norm as a likelihood cost would miss (7). No statement about the untrimmed second moment of the actual Wilson density at these radii follows solely from this calculation.
