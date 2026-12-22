# FR158i. A uniform bound for whole growing Wilson records

22 December 2026 UTC. OpenAI Codex. Working proof. In the window below the error applies to every event of all links in the record. It is an additive error, which limits its use for rare returns.

## 1. Statement

Let $0<\eta<1/4$, $\kappa=\eta/4$, $1\le m\le\beta^{1/4-\eta}$. Let $\mu$ be any translation-invariant infinite-volume Gibbs law of the pure isotropic SU(2) Wilson specification. Let $\nu$ be the link law $e^{G/\sqrt\beta}$ in [GF158i (1)](gaussian158i.md), with fresh independent probability Haar gauges at vertices. For each fixed $A$ and all sufficiently large $\beta$, on the **entire link array** inside a free box of side $\le Am$,
$$
                   \|\mu-\nu\|_{\rm TV}
               \le C_{A,\eta}(1+\log\beta)\,\beta^{-\kappa}.          \tag{1}
$$
Here total variation is the supremum over events. The same holds on a periodic cube of side $s\ge K\ell$, with $K=2\lceil\beta^\kappa\rceil$, $\ell=\lceil C_A m\rceil$ and $C_A$ sufficiently large. The law $\mu$ is invariant under finite vertex gauges by its conditional probabilities, as is the periodic law. Thus Haar averaging the observation reduces (1) to all invariant measurable $0\le f\le1$. This is why one can use the local changes in GF without observing any of the frames.

We repeat the transfer comparison of [TP158i §§3–4](tile158i.md) with a different concentration bound. A pointwise Lipschitz estimate for the reading is no longer available.

## 2. The Gaussian cost of simultaneous restrictions

Take the $M=K\ell$ cube of GF, $k=K^4$ cells. Place each reflected copy in the central half of its cell with at least four lattice steps of spare margin. For fixed background as in GF take the Gaussian $W$ there with squared norm $\|L_q W\|_2^2$ on $S$, uniformly equivalent to $\|dW\|_2^2$. In standard Gaussian coordinates let $P_i$ project orthogonally onto the span of the coordinates of $W$ observed in cell $i$. We claim
$$
                         \sum_i P_i\le C K^2 I .                     \tag{2}
$$
For a deterministic variation $W$, the squared norm of the projected standard input is the minimum squared input norm realizing the same observed $W$ coordinates in that cell. We construct competitors. With ordinary incidence operators set $V=d\Delta^{-1}W$, using the scalar positive Laplacian on components off zero. Then $d^* V=W$, $\|\nabla V\|_2\le C\|W\|_2$ and $\|\nabla^2 V\|_2\le C\|dW\|_2$ by the wedge identity. Here $\nabla$ takes all coordinate differences. For each cell take a real cutoff $\chi_i$ equal to one on an enlargement of the observation, supported strictly inside the cell, with derivatives of order $j=1,2$ bounded by $C\ell^{-j}$. Let $v_i$ be the componentwise average of $V$ in that cell. Use
$$
                       W_i=d^*[\chi_i(V-v_i)] .
$$
It belongs to $S$ by the complex identity $(d^*)^2=0$ and the zero sums of differences. It agrees on the observed links by the spare margin. On each cell $\|V-v_i\|_2\le C\ell\|\nabla V\|_2$ with just the internal gradient, by the one-dimensional telescoping bound successively in each coordinate. Hence the finite difference product rule and bounded overlap give
$$
 \sum_i\|dW_i\|_2^2
   \le C(\|\nabla^2 V\|_2^2+\ell^{-2}\|\nabla V\|_2^2)
   \le C(1+M^2/\ell^2)\|dW\|_2^2 .
$$
Use $\|W\|_2\le C M\|dW\|_2$. This proves (2). The subtraction of $v_i$ prevents an extra factor $K^2$.

We include the Gaussian product argument. For orthogonal projections with $\sum P_i\le p I$, $p\ge1$, and positive bounded functions $h_i$ of their projected coordinates bounded away from zero,
$$
           \mathbb E\prod h_i\le \prod (\mathbb E h_i^p)^{1/p}.       \tag{3}
$$
Write $u_i(t,x)=\log \mathbb E[h_i(x+\sqrt t\,g)^p]$ with standard Gaussian $g$, and $U=\exp(\sum_i u_i/p)$. The heat equation gives $(\partial_t-\Delta_{\rm Eucl}/2)U\ge0$ since $|\sum\nabla u_i|^2\le p\sum|\nabla u_i|^2$ by the projection hypothesis. Integrate against the heat kernel for remaining time $1-t$ from zero to one. At zero time use bounded approximation or almost-everywhere heat convergence. This gives (3). For $S_f$ the sum of any $[0,1]$ cell functions and fixed $q$, use (3) with $p=C K^2$ and $h_i$ exponentials. The scalar log moment after centering is bounded by $t^2/8$ because its second derivative is a tilted variance at most $1/4$. Therefore
$$
        \mathbb E \exp(t(S_f-\mathbb E S_f))\le\exp(C K^2 k t^2).    \tag{4}
$$
The entire argument is conditional on the background in the Gaussian reference only. The Wilson density is handled next.

## 3. The pressure comparison

Let $\theta=\pm K/k$. Use the reflected placements of TP on the comparison cube. We claim for $b_f=\mathbb E_\nu f$,
$$
             M^4[p_\theta(M)-p_0(M)]\le\theta k b_f+O(1) .           \tag{5}
$$
Indeed the choice of $M$ permits [CW158i (1)](cubic158i.md) for a smaller fixed power margin. As in TP §2 discard the bad-energy set at cost $\le\exp(K-c M^4\log\beta)$ relative to the ordinary partition. Use the same upper charts. The region $T>K$ contributes at most $C\exp(K-c K^2)$ by extracting a portion of $e^{-Q}$ in CW §4. Both errors are negligible even at $e^{-K}$.

For each remaining background, before the Wilson density correction GF (2) gives $|\mathbb E S_f-k b_f|\le Ck/K$. Indeed a reflected cell is just another gauge-invariant bounded test. The infinite free link law restricted to gauge invariants has the same value on all copies: reversing an axis shifts that component's starting point and negates its free field, and the different direction fields are independent stationary reflection-invariant Gaussians. In (4) use $t=2\theta$. Its exponent is bounded since $K^2 k\theta^2=1$. As in TP use Cauchy–Schwarz against the second moment of the density correction bounded in CW §§3–4 after separating $e^{C T^2/\log\beta}$. That factor integrates with the constant-mode weight at bounded relative cost by CT (12) and WS (1) as used in CW. Thus the upper count of charts, including the absolute normalizations of the ordinary denominator, gives (5) for either sign.

Equations (2) of TP and (4) of [AX158i](extend158i.md) now give, for $s\ge M$ with TP's $\alpha\ge1/2$,
$$
       \alpha^4\theta k(\mathbb E_s f-b_f)\le O(1+\log\beta).
$$
For infinite-volume Gibbs laws use TP §4 at fixed $\beta$ and $\alpha=1$. Both signs prove (1). No smooth approximation of a high-dimensional event or conditioning on a likely subset of its values enters.

## 4. A probability range for rare returns

Use the volume-first positive transfer and invariant event $E$ of [ER157i §1](extreme157i.md), with widths at most $Am$, probability $p$ and joint reflected probability $p_d$ at gap $d$. Then for a constant $c_A>0$,
$$
      p\ge\beta^{-\kappa/2}\qquad\Longrightarrow\qquad
                        p_m/p\le C_{A,\eta}p^{c_A}.                 \tag{6}
$$
To prove this take a fixed large integer $D$ and compare the pair at $d=Dm$ using (1) on the containing box with increased fixed multiplier. In the infinite Gaussian experiment the two records have maximal linear correlation $\le C_A D^{-2}$. Indeed for the off-diagonal covariance the differences of orders $j\le2$ are $O((Dm)^{-2-j})$ by integrating the infinite heat bound of GF §3. Cut off in each argument on a box of size $O_A(m)$, extending each record by a collar, and use the two gradient contractions there. This gives Hilbert–Schmidt norm at most $C_A m^4 m^{-2}(Dm)^{-2}$ for the cross matrix between whitened restrictions. Independence of the finitely many colors and directions preserves the bound. Take $D$ large enough for this to be at most $1/4$.

For the two observed subspaces the sum of their projections has norm at most $1+1/4$ by the two-by-two block Gram bound, so (3) applied to indicators (by adding a vanishing constant) gives Gaussian joint probability at most the common marginal to power $8/5$. Independent Haar gauges are immaterial for invariant events. By (1) for the pair and the marginal,
$$
       p_{Dm}\le(p+e)^{8/5}+e,\qquad
       e=C_{A,D,\eta}(1+\log\beta)\beta^{-\kappa}.
$$
For the indicated $p$, $e\le C p^{8/5}$. By the spectral measure of the nonnegative transfer and Hölder, $p_m\le p_0^{1-1/D}p_{Dm}^{1/D}$ and $p_0\le p$ by Cauchy–Schwarz. This gives (6) with $c_A=3/(5D)$. The argument does not control $p$ arbitrarily far below the additive error. In particular it does not fill the interval through the extreme tail of ER (1), establish the last crossing, or prove a physical gap.
