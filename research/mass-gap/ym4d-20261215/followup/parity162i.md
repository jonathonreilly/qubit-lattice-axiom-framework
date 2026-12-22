# PF162i. Collective parities on a Wilson surface

22 December 2026 UTC. OpenAI Codex. Working proof for the pure four-dimensional Wilson SU(2) Gibbs laws of [SR161i §1](return161i.md), pending independent verification. This addresses the obstruction in [161i §3](sources161i.md) on two classes of actual Wilson observations. The number of elementary faces can grow without bound. They may share edges and vertices.

## 1. Which observations are excluded

Write $\lambda=\sqrt\beta$, $\theta_p=\arccos(\operatorname{ReTr}U_p/2)$, use probability Haar and weight $\exp(-\beta\sum_p(1-\cos\theta_p))$. Take $\beta\to\infty$, fix $0<a<\infty$ and read
$$
                    b_p=\mathbf1_{\{\lambda\theta_p<a\}}
$$
on a deterministic set of $N$ **distinct unoriented elementary faces**. Let $P'$ denote any change of law by exterior pins or a normalized nonnegative exterior weight, including two endpoint factors, with the following clearance. Around one chosen base vertex of each face keep the entire cube of radius $R=\lceil\beta^{1/3}\rceil+12$ free of the change. Ordinary fillings with the prescribed tangential boundaries are allowed. There is no disjointness requirement on these cubes.

Use any binary matrix $H$ of row rank $r$ on these $N$ positions. The observed label is $Z=Hb$ over $\mathbb F_2$. For $u\ne0$ write $D_u=\operatorname{supp}(H^\top u)$ and $w_u=|D_u|$. We obtain the following two bounds against the uniform law $U_r$ on $r$ bits, **uniformly** over the allowed exterior.

* On any of the cubical surfaces in [MA60 §1](match60.md), there is $c_a>0$ such that
$$
      \|P'_Z-U_r\|_{\rm TV}
               \le \tfrac12\left(\sum_{u\ne0}4 e^{-c_a w_u/\beta}\right)^{1/2}.
                                                                         \tag{1}
$$
The same estimate holds for an arbitrary four-dimensional set with $\beta$ replaced by $\beta^{4/3}$. More locally the denominator can be replaced by the largest number of sites of $D_u$ in any cube of radius $4R$, separately for each $u$, changing the constant.
* For any fixed $\delta>0$ there is $\rho(a,\delta)>0$ such that on an **arbitrary** set of $N\to\infty$ faces, if
$$
                    \min_{u\ne0} w_u\ge\delta N,\qquad r\le\rho N,
 \quad\text{then}\quad
                    \sup_{P'}\|P'_Z-U_r\|_{\rm TV}=o(1).              \tag{2}
$$
There is no lower growth requirement on $N$ versus $\beta$. The exception probability in this assertion is paid once for all $2^r-1$ characters.

For instance group $k$ disjoint lists of $d$ faces each on a surface, read each list's parity and allow *any* event on the $k$ answers. Then the sum in (1) is at most $4[(1+e^{-c_a d/\beta})^k-1]$. Thus $d/(\beta\log(2k))\to\infty$ suffices. At logarithmic running this includes the $m$ lists of length $m$ from the previous counterexample, regardless of placement. For lists on straight lines of bounded transverse width one can also use the local count. For unions of many lines the local count must include **all** participating lines.

For either vanishing bound, at a growing [MA57](match57.md) last crossing, a rare event on this label has conditional return $o(1)$ at every positive artificial lag. Indeed ordinary and conditional probabilities differ by at most twice the bound, uniformly even given an arbitrary positive-probability event in the opposite record. The clearance holds eventually by [LS160i §5](signal160i.md). Apply the one-step row bound last in an iteration of the stationary conditional kernel. Likewise in the middle band of [MA60 (3)–(5a)](match60.md) with the stated clearance no decision on such a label can have order-one success under the endpoint tilt and vanishing ordinary probability. This is a direct estimate on that **same** tilt, without dividing by its mass. It does not apply to an unrestricted event on all the original bits.

## 2. A two-link estimate inside any character

For each target face $p$ take two adjacent links at one of its vertices as variables. Given all other links, the conditional density against two Haar probabilities is proportional to the weight of the eleven faces meeting either link. Call the remaining links of these faces the local data. For a fixed $K>0$ call the data good if **some** values of the two variables make all eleven angles at most $K/\lambda$. This is a measurable closed condition by compactness, independent of the two unobserved values.

For good data the following holds with $\epsilon=\epsilon(a,K)>0$ independent of the remaining field. Orient and translate the two variables by the fixed links so $\theta_p=\operatorname{dist}(x,y)$ on the round unit three-sphere. For any measurable signs $f(x),g(y)$,
$$
            \left|E\big[f(x)g(y)(-1)^{b_p}\mid\text{rest}\big]\right|
                           \le 1-\epsilon .                         \tag{3}
$$
To see this, the conditional normalizer is at most $C\lambda^{-6}$. Retain just one face touching each link but not the other. Integrate its radial weight using $1-\cos t\ge 2t^2/\pi^2$ and the $\sin^2t$ area factor. Let $x_*,y_*$ be a witnessing pair. On a geodesic from $x_*$ place two $x$ centers at parameters $0,\,6a/(5\lambda)$ and two $y$ centers at $3a/(5\lambda),\,9a/(5\lambda)$. Each cap has radius $a/(20\lambda)$. For large $\beta$ the four products have three distances strictly below $a/\lambda$ and one strictly above. On all of them every touched angle is $\le (3K+5a)/\lambda$ by bi-invariance and the triangle inequality. The conditional law therefore dominates a fixed positive multiple of the product of the two **normalized** Haar cap laws on each product. Use the normalizer bound and each cap's volume $\ge c_a\lambda^{-3}$.

Draw one point independently in each of the four caps. On the four pairs the product of the values inside (3) is $-1$, since each unary sign occurs twice. Thus at least one pair disagrees with each possible constant sign. Integrating and using the four disjoint lower bounds proves (3). A single link would permit a neighboring unary factor to cancel the entire toggle. Two adjacent edges belong to only one common elementary face.

Join two targets in a conflict graph if their variable pairs overlap or a plaquette meets both pairs. The degree is absolutely bounded. For any independent set of selected targets, condition on all other links. The selected pairs have independent Wilson fillings. Every other measured face depends on at most one pair, and within that pair on at most one link. Thus for any $D$ of measured faces and any such selection $I$,
$$
 \left|E_{P'}[(-1)^{\sum_{p\in D}b_p}\mid\text{rest}]\right|
        \le (1-\epsilon)^{\#\{p\in I\cap D:\ \text{good local data}\}}.          \tag{4}
$$
Each good-data test here is on the remaining links. No independence of the measured bits has been asserted.

## 3. Good data with remote pins

For every $\zeta>0$ choose finite $K$ so that uniformly in the position and in all allowed changes, for large $\beta$ each data failure has probability at most $\zeta$. In fact observed angles themselves witness goodness if all eleven are small. Under the reference law, $\lambda\theta$ on each such face is tight by [SR §3](return161i.md). Enclose the fixed observation in a growing box of side of order $\beta^{1/8}$ and use a surface containing that face. In the Gaussian experiment the angle times $\lambda$ is bounded by the sum of the four potential lengths by the group triangle inequality, with bounded variances. Use a union bound. [UP161i (1)](uniform161i.md) transfers this estimate to **all** pins at distance $\lceil\beta^{1/3}\rceil$ from a fixed small cube's center, with the extra clearance in $R$ covering all local offsets.

For (1) take $D=D_u$ of size $w$. Choose a deterministic independent subset $I\subset D$ of size $l\ge c w$ by bounded degree. For a set of these sites at mutual distance greater than $2R+2$, the joint probability of data failures on any sublist of size $j$ is at most $\zeta^j$. Indeed condition on the exterior of their disjoint large cubes and apply the previous uniform bound in each independent filling. This works under $P'$ by the clearance, even when the remaining members of $I$ are nearby and their statuses are **not** conditioned upon.

Color $I$ by separation greater than $2R+2$, using $L$ colors with $L$ at most the largest local count in §1 up to an absolute factor. On a cubical boundary $L\le C R^3$ by its eight planar sides, and always $L\le C R^4$. For $Y$ the number of data failures in $I$, Hölder over colors and the sublist estimates give
$$
   E_{P'}e^{Y/L}\le [1+(e-1)\zeta]^{l/L},\qquad
   P'(Y\ge l/2)\le e^{-l/(4L)}
$$
by taking $\zeta$ small. The first estimate follows by expanding the product of $1+(e-1)\mathbf1_{\rm failure}$ in each color. Apply (4) on the complement and use the trivial bound on failure. This gives absolute bias at most $2 e^{-c_a w/L}$ per character. The squared second norm of the density minus one against $U_r$ is the sum of squared nonconstant biases by Walsh orthogonality. Cauchy gives (1).

## 4. Many checks with relative distance

Here we need concentration only to $o(1)$ but must avoid a union bound on the exceptions. For any deterministic list of $N$ distinct faces the fraction with bad data is at most $2\zeta$ with probability tending to one, uniformly in the allowed exterior. To verify this, [CL161i (1)](clusters161i.md) for two fixed small cubes changes the probability of two local failures by $o(1)$ uniformly in positions. In the reference law two such tests have covariance $o(1)$ whenever their distance $d$ tends to infinity. Indeed enclose the first in a cube of radius $j=\lfloor\min(d/4,\beta^{1/8})\rfloor$ and use its tangential surface. By conditional separation it suffices to decorrelate the first fixed record from this surface. The joint law is within $o(1)$ in total variation of the exponential Gaussian experiment by [CA159i §1](curl159i.md), using the small inner box enlarged to side comparable to $j$ there and restricting back to the actual fixed record. Use the original potential version before longitudinal removal. The whitened cross matrix between the **fixed** links and the distant surface has squared Hilbert–Schmidt norm $O(j^3 j^{-4})$ by the Green decay and covariance lower bound there. Diagonalizing the Gaussian cross covariance gives mutual information $-\tfrac12\sum_i\log(1-\sigma_i^2)=o(1)$ for its singular values $\sigma_i$. Pinsker and the independent vertex gauges preserve the conclusion. This proves the covariance assertion for arbitrary bounded tests on the two fixed records. In the variance of the bad fraction, pairs within any fixed distance contribute $O(1/N)$ with a distance-dependent constant by lattice counting. Use the uniform far bound and Chebyshev, giving the claimed concentration.

There exists **one** deterministic independent set $I$ of the conflict graph meeting every $D_u$ in at least $c_* w_u$ sites, provided $\rho$ is sufficiently small depending on $\delta$. To see this, mark vertices independently with probability $1/2$ and keep only marked vertices having no marked neighbor. Every inclusion probability is at least $\tau=2^{-1-\Delta}$ for degree bound $\Delta$. Color vertices at graph distance at most two differently, with an absolute number $L_0$ of colors. Within one color the inclusion indicators are independent. Hölder as above on the negative exponential of their sum over $D_u$, with parameter $1/L_0$, bounds the probability of fewer than $\tau w_u/2$ hits by
$$
        \exp[-(1/2-e^{-1})\tau w_u/L_0] .
$$
Union over $2^r-1$ choices, using $w_u\ge\delta N$, proves existence with $c_*=\tau/2$. This selection uses the matrix alone.

Take $\zeta<c_*\delta/4$ and then fix $K$. Except on a set of probability $o(1)$, the **remaining links** for this $I$ have at most $2\zeta N$ bad selected sites. Indeed selected failures are measurable there, and their count is bounded by the full count before conditioning. On these remaining data every character has at least $c_*\delta N/2$ good selected sites. Apply (4) conditionally and then Walsh orthogonality. The conditional total variation is at most
$$
                 \tfrac12\,2^{r/2}(1-\epsilon)^{c_*\delta N/2}.
$$
Decrease the fixed $\rho>0$ if necessary so this tends to zero. Mixing the conditional laws costs at most the one exception probability, proving (2).

**Boundary of the result.** The raw bit vector itself has unit-weight characters. Nor does (4) force a small bias for a general Boolean decision after summing absolute Fourier coefficients. A proof for all rare labels on the whole surface, in particular low-degree aggregates and adaptive choices of the tests, is still missing. Numerical controls and the remaining checks are in [the handoff](sources162i.md).
