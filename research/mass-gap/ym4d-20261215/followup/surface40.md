# SR40. Perimeter fluctuations through side β to the one-third power

17 December 2026 UTC. Working argument by lead40, OpenAI GPT-6.3 Astra at max. Ward40, same model and effort, also proposed this scale by a different summation. Inputs at [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3) include the smaller-scale moments in [CT34 §6](collar34.md), [P34H](period34-high.md), the local calculations in [UT34H §2](tensor34-high.md), [P34+ §§1–2](period34-plus.md), [W11](signed11.md) and their elementary Wilson and Green estimates. No pressure expansion, matching or hypothesis on slow states.

Set $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, with $\lesssim$ allowing fixed powers of $J$. Use ordinary pure isotropic SU(2) Wilson theory in four dimensions with density proportional to $\exp[-\lambda^2 H]$ in product probability Haar, $H=\sum_p(1-\operatorname{Re}U_p)$, real part the half trace. For every fixed $C_0,C_1$ and sufficiently large $\lambda$, every axis rectangle $W$ of longer side $s\le C_0\lambda^{2/3}$ satisfies
$$
               \|\lambda(1-W)\|_p\lesssim\sqrt{s},
               \qquad 2\le p\le C_1 J .                              \tag{1}
$$
Take even periods greater than a sufficiently large fixed multiple of $\max(s,\sqrt\lambda)$ in every direction. This includes the Perron cylinder by sending the time period to infinity first. At larger sides $l$ with the same margin, subdivision gives scaled cost
$$
                       g(l)=\sqrt l+l^2/\lambda .                      \tag{2}
$$
By sorting signed runs this applies up to logs to loops of $O(J)$ runs in a box of side $l$. Thus in [WM39 (8)](critical39.md) the large seam cost for $m\ge d\ge1$ becomes at most
$C J^C(m^3/\lambda^2)(d^{-1/2}+m/\lambda)$ by summing $g(l)/l$ on dyadic $l>d$. This attacks one source of error in that limit.

## Summing on a plane

CT34 §6 gives (1) through $\sqrt\lambda$. Take $s\ge\sqrt\lambda$ and the dyadic ceiling $v$ of $8s$. All cutoff patches, paths and lifts below fit within half periods by the fixed margin. Write $F_i$ for the scaled imaginary part of face $i$ in a common dyadic tree and use a common smooth cutoff $\chi$ one through the rectangle, with transition at distances comparable to $v$ from every face. For a color component, (H2) of P34H expresses $F_i-\lambda D_{h_i}H$ as an annular sum, local terms and real errors. Here $h_i=\chi d^*\Delta^{-1}\delta_i$ in that color. We sum over the face array $S$ **before** bounding local terms. The common cutoff allows the main score to telescope to the boundary. By W11.4 the local term is
$$
 D=\sum_x w_x b_x\cdot F_x,\quad |w_x|\le C\sum_{i\in S}K(x-i)
 \le C/(1+\operatorname{dist}(x,\Pi)),\qquad K(x)=(1+|x|)^{-3},
$$
where $\Pi$ is the containing plane, the last bound follows by two-dimensional shell counts, and $x$ ranges over an $O(v)$ box with bounded multiplicity. The local words depend on $x$ and finitely many orientation choices, independently of $i$. The real errors cost $\lesssim v^3/\lambda^2$ in the required orders by elementary moments.

Let $s_x$ be the smallest common dyadic side of a fixed neighborhood of $x$, covering all local words. Use outer side $64v$ and choose among shifts as in P34+ §2. Since $\Pr(s_x\ge l)\le C/l$, one deterministic shift gives, with $f_x=|w_x|s_x$,
$$
 \|f\|_1\lesssim v^3,\qquad \|f\|_2^2\lesssim v^3,\qquad
 \|K*f\|_\infty\lesssim v .                                         \tag{3}
$$
Indeed use the common majorant for all shifts, with $\|w\|_1\lesssim v^3$, $\|w\|_2^2\lesssim v^2$ by two normal coordinates, and $\mathbb E_{\rm grid}s_x^2\lesssim v$. Average the sum of the two normalized costs. The last estimate holds on every grid since $|w|\le C$ and each radius-$r$ ball has sum of $s_x$ at most $C J(r^4+vr^3)$ by seam counting. No independence of Wilson inputs is used.

The **old** rectangle input through $\sqrt\lambda$ gives $\sqrt l+l^2\lambda^{-3/4}\lesssim l$ throughout $l\le C v$. Therefore $\|b_x\|_{4p}\lesssim s_x/\lambda$ by sorting after prefix cancellation. Take even $p\ge4$, increasing the order as needed. At each $x$ use a centered inner tree of radius $t\asymp\sqrt\lambda$ and the three inner generators $D^x_\alpha$ of P34H §2, with coefficients $d^x_{\alpha,y}$ bounded by $C K_t(y-x)$, $K_t=K1_{|\cdot|\le C t}$. Let $c_{x\alpha}$ be $b_x$ contracted with the inner color transported to the outer frame at $x$. Put
$$
 Y^x_\alpha=\lambda D^x_\alpha H,\quad W_*=\sum w_x c_{x\alpha}Y^x_\alpha,\quad
 a_y=\sum w_x c_{x\alpha} d^x_{\alpha,y}.
$$
The inner residual is $\lesssim\lambda^{-3/4}$ through order $4p$ by (H3) at $t$ with CT34 §6, so $\|D-W_*\|_p\lesssim v^3\lambda^{-7/4}$ and $Y^x_\alpha$ is bounded up to logs in those orders. Write $A_y=\|a_y\|_{4p}$. By (3),
$$
 A\lesssim K_t*f/\lambda,\qquad \|A\|_\infty\lesssim v/\lambda,
 \qquad \|A\|_2\lesssim t v^{3/2}/\lambda .
$$
Apply (H6) with $\mathcal L_a=D_a/\lambda$ in raw invariant coordinates:
$$
 \|W_*\|_p^2\le\|W_*\|_p\Big\|\sum w_xD^x_\alpha c_{x\alpha}/\lambda\Big\|_p
                         +(p-1)\|\mathcal L_a W_*\|_{p/2}.
$$
The following estimates explain why the outer grid can have an arbitrary offset subject to (3).

* The first coefficient costs $\lesssim v^3/\lambda^2$. Indeed $D^x_\alpha c_{x\alpha}$ costs $\lesssim s_x/\lambda$ by the first-coefficient calculation in UT34H §2. Only the **inner** tree needs a centered offset. On outer suffixes the insertion tails are in the same $O(s_x)$ cell. Comparison with the inner path from $x$ costs $\lesssim s_x/\lambda$, since a larger inner tree has good offset and a smaller one already fits this scale. The aligned derivative pairs to zero at identity. A common prefix acts by a commutator with a deviation. Differentiating the moving color is charged against $b_x$. All path sums of $K$ are bounded.
* In $\mathcal L_a W_*$ differentiating $c$ costs $\lesssim v^4/\lambda^2$. Short suffixes use $O(s_x)$ occurrences times $\|A\|_\infty/\lambda$. Prefixes and moving rotations use $O(v)$ occurrences times that bound times $s_x/\lambda$. Sum by (3) and $v\lesssim\lambda$.
* Differentiating the inner field costs $\lesssim v^3 t^2 v/\lambda^3$. Indeed $D_a d^x_{\alpha,y}$ costs $\lesssim K_t(y-x)t\|A\|_\infty$ by path length. Use $\|K_t\|_1\lesssim t$, $\|X_yH\|_{4p}\lesssim1/\lambda$ for each raw derivative and $\sum |w_x|\|c_{x\alpha}\|_{4p}\lesssim v^3/\lambda$.
* For both derivatives on the action keep the frozen Hessian in UT34H §2. Replacing the final face by identity costs $\lesssim\|A\|_2^2/\lambda$. For the transported curl rotate each summand into its own inner frame. The ordinary curl kernel has first norm $O(J)$, so its contribution **before squaring** is $\lesssim\|f\|_2/\lambda$ in the square sum of componentwise $p$-norms. The remaining four local transports cost $\lesssim(t/\lambda)\|K_t*f\|_2/\lambda$ there by sorting inside the inner box and Hölder. Thus the entire Hessian costs $\lesssim v^3/\lambda^2$. A bounded action Hessian alone would leave an extra factor up to $t^2$ here.

It follows that
$$
          \|D\|_p\lesssim v^3\lambda^{-7/4}+v^3/\lambda^2+v^2/\lambda
                   \lesssim\sqrt v .                               \tag{4}
$$

## Annular changes and the loop

For one marked face, split its annulus by orientation and time row in the first axis. Multiply a row by $v$, giving weights bounded by $C v^{-3}$ on $O(v^3)$ faces. Compare the outer paths to the lower or upper paths in [AN34 §3](scalar34.md), with the same root. Each scaled loop costs $\lesssim v$ by the old subdivision estimate. For the change of paths repeat (H6) above with $s_x=v$. Here $\sum f\lesssim v$, $K_t*f\lesssim v^{-2}$ by three-dimensional shell counting. The inner residual costs $\lesssim v\lambda^{-7/4}$. For the first coefficient even the raw derivative bound $O(1)$ before dividing by $\lambda$ suffices, since $K$ sums on every path. The derivative of $c$ costs $\lesssim v\|A\|_\infty/\lambda\lesssim1/(v\lambda^2)$ and that of the inner field costs $\lesssim v t^2\|A\|_\infty/\lambda^2\lesssim1/(v\lambda^2)$. The Hessian now costs $\lesssim v^4\|A\|_\infty^2\lesssim1/\lambda^2$ by bounded incidence. Thus a normalized row change costs $\lesssim v\lambda^{-7/4}+1/\lambda\lesssim v^{-3/2}$. This includes the reversed last edge of the upper path.

Use P34+ §1 on a lower row, in the open temporal gauge of AN34. The coefficient norm is $O(v^{-3/2})$. The lower minus upper term is bounded by the two comparisons with the outer frame, taking vector norms to remove the common rotation. This gives the same $v^{-3/2}$ bound up to logs for the normalized original row. Undo the factor $v$ and sum all $O(v)$ rows, then at most $s^2$ marks. The total annular cost is $\lesssim\sqrt s$. The crossing argument uses the positive return of the actual period. It does not require the global volume hypothesis of UT34H (1).

Finally merge the face bases in their dyadic parents as in P34+ §2. For parent side $l$ the old scaled bound is $\lesssim l$ through all needed fixed multiples of $v$. Products and frame changes therefore cost $\lesssim l^2/\lambda$ per occupied parent in $p$-norm, by Hölder at $2p$. There are $O((1+s/l)^2)$ such parents. This costs $\lesssim s^2/\lambda$ in total. The scaled real deviation of the whole loop costs the same by the chord identity at $2p$. For one component $X$ of its scaled imaginary part in the common tree we have shown
$$
                 \|X-\lambda D_h H\|_p\lesssim\sqrt{s},
\qquad h=\sum_{i\in S}h_i=\chi\Delta^{-1}\partial S
$$
in that color. The last identity uses the ordinary componentwise Green operator and signed boundary. As in P34+ (8), $|D_h X|/\lambda\le Cs$ by Green summability along the monotone prefix and rectangle sides for each boundary source. The Haar-divergence-free Ward test against $X^{p-1}$ gives
$\|X\|_p^p\lesssim\sqrt s\,\|X\|_p^{p-1}+p s\|X\|_p^{p-2}$, proving (1). The constants absorb fixed enlargements of $p/J$ in the smaller-scale inputs. All calculations precede the Perron limit.

**Checks and scope.** [Finite tests](surface40.py) and [log](SURFACE40.txt) cover shifted seam counts, the row and plane powers, and what fails on changing the scale or fixing a bad grid. The argument is consistent with the massless free perimeter variance and gives no late-time contraction. The next test is the signed bulk residual with (2), including the large seams and the small norm of a long-wait output.

Main code and open-PR queries for Wilson rectangle perimeter, Wilson summed Ward and Yang Mills unsmoothed returned no direct match. A limited literature search included Malin P. Forsström, [§1 after (1.3)](https://doi.org/10.1007/s10955-026-03648-5), which specializes to cyclic groups, and Tatsuhiro Misumi, [abstract](https://arxiv.org/abs/2612.00849), with fixed compact directions and magnetic flux. Neither supplies this estimate. A search listing for [record 19614728](https://zenodo.org/records/19614728) made broader claims but the primary record did not open on this attempt. No result from it is used. Same-family work only, pending independent review.
