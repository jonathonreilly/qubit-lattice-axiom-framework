# AC245. A common cap on a logarithmic number of arbitrary Wilson links

28 December 2026 UTC. Use [OC245](color245.md)'s stationary Wilson law with $s$ divisible by eight and $\beta\ge2$. Use [ST227 (2)](tilt227.md) and the marked transfer argument of [CP24.1](cap24.md). We improve CP24's $\beta/\log\beta$ size at logarithmic running by using a single total cost. Work on **all** invariant rows, with no flat-sector projection.

Fix $k$ links sharing no spatial face and one incident spatial face per link. Write $z$ for the other links and $v_i(z)$ for the selected unit staples. Define
$$
 D(x)=\tfrac\beta2\sum_i|x_i-v_i(z)|^2,\qquad
 W(x,y)=\tfrac\beta2\sum_i|x_i-y_i|^2,\qquad p=e^{C k-t/2}.
$$
Here $C$ is the single-face constant in ST227 (2) for exponent $1/2$. Let $O_z$ require $\frac\beta2\sum_i|y_i-v_i(z)|^2\le4t$ and let $G$ require $D(x)\le t$ and $P_x(O_z)\ge1/2$. As in CP24 put $Q f=1_G E[f\mid z,G]$, zero on empty fibers. Then on the full band $\Pi_\rho=1_{[\rho,1]}(P)$, $0<\rho<1$,
$$
 \boxed{\quad \|(I-Q)\Pi_\rho\|^2
       \le (\rho^{-1}+2)p+(2+8 e^{18t})(1-\rho) . \quad}           \tag{1}
$$

Indeed the marked spatial operator $P^{1/2}1_{\{D>t\}}P^{1/2}$ and the symmetric marked crossing kernel $1_{\{W>t\}}P(x,dy)$ each have invariant-space norm at most $p$. Take powers of period divisible by eight, mark all steps and take trace roots at fixed cutoff. The first trace cycles to a product of spatial indicators. For the second insert the gauge projection between steps, permitted by simultaneous gauge equivariance. Each marked bond becomes its actual mixed plaquettes. In either case the $k$ distinct faces per step across all steps are distinct spacetime faces, so exponential Markov and ST227 give the ordinary trace ratio at most $p$ to that period. The unmarked trace root tends to one. Even powers bound the norm also for the possibly indefinite second kernel.

For a band unit $f$ this charges the spatial tail under $|f|^2$ by $p/\rho$ and the crossing tail by $p+1-\rho$ by CP24.1, using the exact squared difference across the symmetric crossing. Since $D,W\le t$ imply $y\in O_z$ by the triangle inequality, $G^c$ costs at most $p/\rho+2(p+1-\rho)$. For two good starts at the same exterior and $y\in O_z$, either crossing cost is at most $9t$. Thus the **normalized restrictions** to $O_z$ have likelihood ratio between $e^{-18t}$ and $e^{18t}$. Each full row has mass at least half there. Their common minimum measure has mass at least $e^{-18t}/2$. Integrate the squared difference of the two starts through this common end, using $|a-b|^2\le2(|a-c|^2+|b-c|^2)$, then average over two independent starts conditional on $z,G$ with weight $\pi(G\mid z)$. Each difference to the end integrates to at most $2(1-\rho)$ by domination by its own stationary transition. Halving for the variance gives (1).

In particular take $\rho=e^{-b/m}$ for fixed $b>0$, $t=(\log m)/36$ and $k\le(\log m)/(144(1+C))$. The squared error is $O_b(m^{-1/144})$, even without logarithmic running. This holds for each prescribed set in operator norm. The cap keeps an indicator, and there is no summation over sets or assertion that $Q$ commutes with $P$. At logarithmic running the estimate removes a logarithm in the size and gives exponential accuracy in $\beta$. CP24's coherent massless comparison still permits this local insensitivity. The key missing step is controlling the exterior means jointly in OC245 (2), including their cancellations between colors. [Finite controls](aggregate245.py) check the comparison constants and the cost of omitting normalization. No independent verification, physical gap or continuum construction.

