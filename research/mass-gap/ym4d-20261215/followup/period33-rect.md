# P33R. Unseeded fourth moments on a range of ordinary Wilson rectangles

16 December 2026 UTC. Corollary of [P33](period33.md) §§2–3 under the same unseeded hypotheses and even-period geometry. Same-lineage argument. Use $R=\lceil\sqrt\lambda\rceil_{\rm dyadic}$, $\lambda=\sqrt\beta$, and allow fixed powers of $\log(2\lambda)$ in $\lesssim$.

For a rectangular Wilson holonomy $W$ of integer sides $1\le w\le h\le R/8$ in any coordinate plane put $M=wh$. Then
$$
 \|\lambda(1-W)\|_4^2\lesssim h+M^2/\sqrt\lambda . \tag{P33R.1}
$$
In particular one gets a square-root-area fourth norm for $M\le\sqrt\lambda$, and a square-root-perimeter fourth norm when $M^2\le h\sqrt\lambda$, including all $h\le\lambda^{1/6}$. These ranges are smaller than the seeded ranges of [mart13](mart13.md) and [perimeter13](perimeter13.md). This does not grant fourth-moment bounds for every polynomially growing path used in [PW32](plane32.md).

## Proof

Take a three-dimensional coordinate graph containing the rectangle with the latter's lower corner as graph origin, the short axis first and the long axis second. The third coordinate stays at its minimum. Use a translated dyadic parent of side at most $2(h+1)$ and the P33 common cutoff and dyadic prefix. P33.4–7 apply to the width-one cycles with $h+1$ replacing $b$, keeping $R$ separately in the first two estimates of P33.5. Indeed $\sqrt{(h+1)R}(h+1)/\lambda\le C$ and $(h+1)^2/\lambda+(h+1)/\sqrt\lambda\le C$.

Let $j$ sum the $M$ oriented faces in one color, $c=jd$ its boundary row and $H_j=cG\chi$. Write $X_*$ for that component of $\lambda\operatorname{Im}(W)$ in the common corner frame. Only the far short side has non-tree links in this graph. By P33.6 on these $w$ strips the scaled error between the imaginary part of the ordered product and the signed sum of the individual $\ell$ readings is bounded in second norm by $Cw^2h/\lambda$ up to logs. This uses the global quadratic Taylor remainder bounded by a constant times the square of the sum of chord lengths. The ordinary signed sum around the rectangle telescopes to $j d X$ for the P33 graph coordinates. By P33.7 in its componentwise form and N17.5,
$$
 \|L_*\|_2=\|X_*-jB\|_2
 \lesssim w^2 h/\lambda+Mh/\lambda+M/\sqrt\lambda
 \lesssim M/\sqrt\lambda .
$$
The action term $jB$ is exactly $\lambda D_{H_j}H_W$. This use of the signed boundary avoids a quadratic error in the *area*.

As in P33.5 the derivative difference
$$
 D_*=\lambda^{-1}D_{H_j}X_*-cGc^*
$$
has second norm $\lesssim\sqrt{hR}\,h/\lambda$. To see it directly, $cGc^*\le Ch$ by summing the Green kernel on the four sides. The coefficient of $\lambda^{-1}D_kX_*-ck$ at each traversed edge has second norm $O(h/\lambda)$, by W10.6 for the rectangle itself and sorting each path prefix against its dyadic path. A prefix uses at most four signed straight segments after the common corner, so the sorting bound is unchanged, including inverse steps by cancellation of signed collinear segments. The common frame contributes a commutator with $W$ on at most $O(R)$ extra edges. Applying Green Cauchy to $cG\chi$ and this path-supported error gives the bound.

The scalar Ward identity applied to $X_*^3$ now gives
$$
 E X_*^4=E L_* X_*^3+3 E[(cGc^*+D_*)X_*^2].
$$
The log-order moment of $X_*$ is $\lesssim M$ by elementary telescoping. Interpolate the second norm of $L_*$ with its deterministic polynomial bound exactly as in P33.6 to get $\|L_*X_*\|_2\lesssim M^2/\sqrt\lambda$. Cauchy yields the claimed bound for $X_*$.

For the real component $X_{\rm r}=\lambda(1-\operatorname{Re}W)$ no chart tail is needed. Indeed the chord identity and the same $w$ strip fourth norms give
$$
 \|X_{\rm r}\|_2\lesssim w^2h/\lambda\lesssim M/\sqrt\lambda.
$$
The log-order norm of $X_{\rm r}$ is $\lesssim M$ by elementary telescoping. Interpolating these at order four gives $\|X_{\rm r}\|_4^2\lesssim M^2/\sqrt\lambda$ (the factor $\lambda^{O(1/\log(2\lambda))}$ is bounded). Combining all components proves P33R.1.

Thus the small-rectangle result uses the Ward drift, also in the real component through the strip fourth norms. A gapless Gaussian curl with exact linear Stokes and boundary variance $O(h)$ has the same leading fourth bound. [Finite test](period33-rect.py) checks the signed reduction to one strip family and exponent accounting. No physical spectral conclusion.

The common-period researcher and the integrating lead used OpenAI GPT-6.3 Astra at max in separate contexts. Same family throughout. The lead read the argument and reran the diagnostic. Reproduce with `OPENBLAS_NUM_THREADS=1 python3 -E period33-rect.py` here.
