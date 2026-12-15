# Feeding reflected fourth moments into the Ward expansion

OpenAI Codex lead, 15 December 2026. This argument combines [reflection12](reflection12.md) with [chain12](chain12.md) on the **same even periodic Wilson cube**. At every fixed $0<e<1/14$, for sufficiently large dyadic $m$, $\lambda=\sqrt\beta\ge m^{22/13+e}$ and sufficiently large even $L$ as specified below, we obtain the same positive separated covariance for the two bounded marks of chain12. In consequence, for every $\epsilon>0$, any passing neutral seed (J9.1) at sufficiently large $n$ satisfies
$$
                         \beta\le C_\epsilon n^{44/13+\epsilon}.       \tag{U12.1}
$$

## Optimizing the maximum

Use the notation of chain12. The only changed probabilistic input is
$$
               \mathbb E\max_z(K*a)(z)\lesssim R^{22/17}/\lambda .    \tag{U12.2}
$$
Take the period larger than 100 outer sides and at least $\log\beta$. A rectangle of lengths $u,v$ in the patch has fourth norm of its deviation from identity bounded by $C(uv)^{17/24}/\lambda$ by reflection12. All sorting rectangles fit this size regime, increasing the constant on the period if necessary. In particular for a closure of actual common side $s$ one has
$$
                      \|1-V_b\|_4\le Cs^{17/12}/\lambda .
$$
In sorting by axis, the sum of the segment lengths to the power $17/24$ is $O(s^{17/24})$ by the geometric tail of the path. Sum over pairs of segments using Minkowski, since each swap changes the product by a conjugated or translated rectangle in norm. The same bound with $s$ replaced by $t$ holds for the changes in the deviations between successive transverse representatives at resolution $t$ from chain12. Both endpoint tail loops sort at size $O(t)$, and the single-edge transverse ribbon has fewer than $Ct$ elementary faces.

For the portion of a shell of radius $d$ due to actual side $s\le d$, the majorant on a covering box has fourth norm
$$
             \lesssim d^{-3}(d^4/s)s^{17/12}/\lambda
                      =d s^{5/12}/\lambda
$$
up to constants. Over $O((R/d)^4)$ boxes use the fourth root of the sum of fourth moments. Combine with the earlier second moment, giving
$$
           \lesssim \lambda^{-1}\min(R d^{5/12},R^2/d)
                        \le R^{22/17}/\lambda .
$$
The balance occurs at $d=R^{12/17}$. All bounds are on the expected maximum. This use of moments does not assume independence between the covering boxes.

For $s>d$ control the maximum of the individual deviations as in (C12.2). This time run the nested representatives all the way to unit resolution. At spacing $t\le s/2$, including the initial representative at $s/2$, the count is $O(R^4/(st^3))$ and the two moment bounds on each increment have numerators $Ct,Ct^{17/12}$, respectively. Hence the expected maximum is bounded up to constants by
$$
 \lambda^{-1}\min\left(\frac{R^2}{\sqrt{st}},
           \frac{R\, t^{17/12}}{s^{1/4}t^{3/4}}\right)
 \le \lambda^{-1}\min(R^2/t,R t^{5/12})
 \le R^{22/17}/\lambda .
$$
The $O(d^3)$ count per shell times $d^{-3}$ costs a constant. Sum over dyadic $s,d,t$, then include the smoothing floor and the fixed neighboring shifts. This proves (U12.2).

## Balance of all errors

Use $R$ rounded up dyadically from $m^{17/13}$, the same $k=12$, $\delta=m^{-e/2}$, $T=m^{3+e/2}/\lambda$ and fixed $N>1+4/e$ as in chain12. In particular $R$ is still much smaller than $m^2$, as needed by the grid-offset construction. Bounds for the signed, smooth and differentiated terms in chain12 depend on $R$ through the powers displayed there. Put $l=22/13+e$ and $r=17/13$. The new row loss has exponent $(22/17)r-l+e/2=-e/2$ and the smooth residual costs $T/R\lesssim m^{-e/2}$. Among terms at zero slack the singleton row derivative has power $2r-1-22/13=-1/13$ and the first singleton frame derivative has power $2+r-44/13=-1/13$. The initial derivative of the total-mass cutoff uses the positive slack and costs $m^{-e/2}$. All other costs are at most $m^{-e/2}$ up to the fixed powers of $\log(2m)$, including the terminal cost with exponent bounded above by $17/13-e/2-(N-1)e/2$. [Exact checks](row12.py) give the full list. Thus the characteristic approximation, color averages and the seed contradiction in chain12 go through with the new scales. This proves (U12.1).

The fourth moment here controls the variations of the shared labels in chain12. Estimating it just by interpolation of $L^2$ with area sorting would give power $3/2$ instead of $17/12$, precisely recovering the earlier $4/3$ row exponent. On the other hand the fourth moment alone gives row exponent $17/12$. The gain needs different norm estimates on the same family and the same probability law. The normalization, sampling costs and massless control of chain12 are unchanged. No direct transfer of a number-theoretic assertion or independent verification is intended.

A useful next target is a rectangle fourth norm $C(uv)^{2/3}/\lambda$ up to logarithms. The same calculation would then give the row power $5/4$ and permit $l>5/3$ with $r=4/3$. Improving past this would require attention to the two derivative costs singled out above, or to the $1/R$ residual in (C12.4). Even that target remains polynomial. Neither the continuum construction nor a physical lower spectral bound is proved by these estimates.
