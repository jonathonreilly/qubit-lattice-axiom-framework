# LT174i. A stronger ceiling at fixed coupling before the late limit

22 December 2026 UTC. OpenAI Codex. Working proof on [PA174i](path174i.md), [XR174i](range174i.md) and its stated inputs. Independent verification open. There is additional room for the tests that send the side lengths to infinity at each fixed coupling. We use compactness for **local** moments only. The spectral extrapolation will be on each finite torus.

## 1. Claim

For every fixed
$$
                  0<\sigma<1/288,\qquad p=1/2+\sigma
$$
and sufficiently large $\beta$ depending on $\sigma$, take $J$ the dyadic floor of $\beta^p$. On all ordinary periodic tori of even spatial and time sides $s,n$ above some finite $S(\beta,\sigma)$ the estimates PE173i (1), DM173i (1) and NL173i (1) of XR §1 hold at this $J$. Keep their respective remaining hypotheses and constants depending on $\sigma$. In particular
$$
 \boxed{\quad
       \gamma_\beta \le C_\sigma \beta^{-1/2-\sigma}
          \quad\text{for endpoint-rate, FR62 (7) and CI62 (3)},\qquad
       \frac{3-\delta_\beta}{C_\beta}\le C_\sigma\beta^{-1/2-\sigma}
          \quad\text{in CR62 (2)} .\quad}                                    \tag{1}
$$
Here the first three tests concern the exponent per $B$ in their respective exponential uppers. Also, for the thermodynamic limits of PA taken first, [BD174i](bands174i.md) and the four-coordinate conclusions of XR hold whenever $m\to\infty$, $m=O(\beta^p)$. Nothing here takes $\sigma=1/288$.

## 2. Local inputs at late periods

For fixed $\beta$ take any local weak limit with $s,n\to\infty$, allowing different growth. It has translations, reflections in each coordinate and the local Gibbs specifications. It need not have permutation symmetry. The row-separation proof of PA §1 works with **each** choice of time. Its tiles are finite subsets of the infinite transverse lattice, the entropy estimate uses the local specification and translations, and reflection supplies the reversed marginal. The exponential crossing Gram passes to this law from these same even tori in each direction. No interchange symmetry between the directions is needed. Thus the block proof of PA §§2–3 gives PA (1) in this limit with its original constants, since it uses only these properties in the separate directions.

Choose $0<\rho\le1/100$ with
$$
                72\sigma<\tfrac14-\rho/2 .                                  \tag{2}
$$
For the chosen $J$, all coordinate rectangles of longer side $b\le16J$ satisfy
$$
             \|1-U_{\rm rect}\|_4\le 2 C_\rho\epsilon b^{1/2+\rho}             \tag{3}
$$
on every such torus past a threshold $S(\beta,\sigma)$, enlarged so all size conditions hold. Indeed $16J\le\beta$ for large $\beta$. At fixed coupling only finitely many lengths and orientations occur up to translations. If the threshold failed there would be a diverging sequence with one fixed violating rectangle. Pass to a subsequence converging locally by compactness. Its bounded continuous fourth power has a limiting expectation and violates PA (1), a contradiction. This gives no quantitative bound on the threshold. The same reasoning works at all dyadic lengths up through $J$ simultaneously.

## 3. Power check and propagation to large periods

Apply XR §§2–4 on these **finite** tori with (3), $\nu=1/2+\rho$ and $l=1$. The update in powers of $K=\lfloor\epsilon^{-1/18}\rfloor$ is
$$
 J\le C K^{18+36\sigma},\qquad
 R_0\le C K^{9.1},\qquad
 \eta\le C_\rho K^{-8.6},\qquad
 b_K\le C_\rho K^{-1/4+\rho/2}\sqrt{\log(2K)}.
$$
Indeed $36\sigma<1/8$, $18.125(0.51)<9.4$, and XR (5) gives the indicated first power in (6) of XR. Replacing $0.12$ by $0.125$ leaves the determinant checks valid. The exponents for the product of the off-diagonal Hilbert–Schmidt norms and the transverse operator norm in FH (7) are bounded by $2(0.125)+9.1-18+4=-4.65$ and $0.125-18+3+9.1=-5.775$ respectively, and the transverse Hilbert–Schmidt exponent is at most $2.125$. Consequently $b_K(\epsilon J)^2=o(1)$ by (2). This proves the required estimates for every $r\le J$, including the frozen case as in XR. The local moment comparison DS uses only the ordinary finite-volume inputs here. For LM173i one can replace $150/151$ in XR by $144/145$, still larger than $0.99$. The remaining threshold checks hold unchanged.

In particular [PE173i §2](edge173i.md) obtains a uniform short secant on the actual period-$n$ torus. Its spectral extrapolation on that very torus gives the long-time factor. All uses of the motion in PE §3, [DM173i](mixture173i.md) and [NL173i](noise173i.md) have their required norms by the preceding calculation. There is no approximation of a long-distance correlation by an additive compactness error. For example take $n=4d=2B$, $k=d$ and use DM (1). Positivity of the normalized transfer gives $0\le G_{3B}\le G_{2B}$, so directly
$$
        G_B\ \ge\ G_B+G_{3B}-2G_{2B}
                  \ \ge\ c_\sigma N J^{-3}e^{-C_\sigma B/J}.                \tag{4}
$$
Putting $B\sim C_\beta\log s$ proves the second part of (1). PE and NL give the endpoint and integrated cost lowers of XR §5 past the same threshold. At fixed $\beta$ it is harmless in a joint diverging sequence, and for the iterated force limit one first takes all $s$ large at each $2B\ge S(\beta,\sigma)$ then sends $B$ to infinity. This proves the first part of (1). For instance any strictly positive $\liminf m_\beta\gamma_\beta$ in one of these tests implies
$$
                      \liminf_{\beta\to\infty}
                         \frac{\log m_\beta}{\log\beta}\ge\frac12+\frac1{288}.
$$
This consequence uses separate constants at each fixed $\sigma$.

For the volume-first continuum assertion one needs no threshold. At fixed integer $R$ the same powers with a fixed extra factor in $J_R$ still make the mask error vanish by (2). In AV use $0.509$ in place of $0.51$ throughout the path and odd-mark bounds. Then $0.509+5/6-144/145<7/20$, and in SP the exponents $0.85-144/145$ and $0.86-144/145$ are below $-0.14$ and $-0.13$. The original $0.51$ would exceed the AV threshold here. Use PA with $\rho=9/1000$ in AV, $\rho=1/100$ in SP's connector replacements and a choice satisfying (2) for the motion. Thus XR §5 gives the assertion.

For unrestricted simultaneous refinement the quantitative finite side condition in XR §1 is still useful. This argument cannot compare that refinement to $S(\beta,\sigma)$, and it does not extend the late-period lower to arbitrary physical scales. In particular it permits an exponentially growing inverse spacing and leaves the positive upper unresolved.
