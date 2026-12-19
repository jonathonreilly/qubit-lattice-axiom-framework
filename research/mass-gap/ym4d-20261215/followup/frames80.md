# GF80. Rotation cost spread over many vertices

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof using the one-link score bounds and settings of [RS80](rotations80.md). No new input about decay or the continuum. Independent check pending.

## 1. A polynomial range in total squared angle

For the two remote records $Z$ of RS80, write $Q_X$ for the prediction given the entire starting plane. Keep $g_t,\theta_i,u,d$ from that note and put
$$
        w=(\beta+\beta^2)\sum_{i\in S}|\theta_i|^4,\qquad
        H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2 .
$$
For every $p>2$,
$$
 \boxed{\displaystyle
   E_X H^2(Q_X,Q_{g_1X})
       \le C_p e^{C_p w} u(1+u)\,d^{1/2-1/p}.}                    \tag{1}
$$
The orientation at each positive base is free, and several rotated links may share a face. The expectation is for a specified deterministic rotation. There is no supremum over rotations inside the expectation.

For the full exterior at fixed coupling this tends to zero if $w=O(1)$ and $u=O(R^{1/4-\epsilon})$, $\epsilon>0$, by choosing $p$ sufficiently large. For instance on a spatial cube of side proportional to $R$ inside the allowed region one may rotate every link through angles $O(R^{-11/8-\delta})$ for any $\delta>0$. The exponent follows from $3-2(11/8+\delta)=1/4-2\delta$. The left side bounds the mean squared total variation. Tracking chi-squared divergence instead gives the smaller range of RS80. Even (1) does not cover fixed-size rotations at a positive density.

## 2. A cost of fourth order in the angles

Independently at the base vertices $v$ of $S$, choose Haar unit quaternions and let $O_v$ be their adjoint rotations. Use the same rotation for every outgoing selected link there. Denote the random directions by $\Theta_i=O_{v(i)}\theta_i$. Write $h$ for left multiplication on the selected links by $\exp(-t\Theta_i)$ with $0\le t\le1$, acting as identity elsewhere, and $U$ for the incident log Gibbs weight. For the full field $\omega$ define
$$
          W(\omega)=E_O \exp\{U(h\omega)-U(\omega)\}.
$$
We claim for every positive integer $k$ that
$$
                        E_\eta W^k\le e^{C_k w}.                   \tag{2}
$$
In the product use independent draws $h_1,\ldots,h_k$ and put $G=h_1\cdots h_k$ with this fixed order. Conditional on every link outside $S$, change variables to $\omega'=G\omega$ in the Haar integral. Against the original Gibbs law of $\omega'$ the exponent becomes
$$
 D=\sum_{a=1}^k U(h_a G^{-1}\omega')-(k-1)U(G^{-1}\omega')-U(\omega').
$$
In particular the order of the rotations at the same link is retained. We bound $E_O e^D$ uniformly at fixed $\omega'$.

For an incident plaquette $P$ put $r_P=\sum_{i\in P\cap S}|\theta_i|$ and write its contribution as $D_P$. Then
$$
             |D_P|\le C_k\beta r_P^2,\qquad
             |E_O D_P|\le C_k\beta r_P^4 .                         \tag{3}
$$
To verify, give each of the $k$ frames its own scalar multiplier of all its angles, in both occurrences of that draw. With all but one multiplier zero the difference vanishes identically, including when no multiplier is used. Thus at the origin every nonzero Taylor term uses at least two draw indices. At degree two or three one of these occurs just once. Its term has zero expectation by conditioning on all other draws, since it is linear in the centered vectors from that draw. This argument does not require independence of the four links. Along the line with all multipliers equal, the derivatives of order $l=2,4$ are bounded by $C_k\beta r_P^l$ over the unit interval. Differentiate the ordered product of unit quaternions, with each differentiated factor costing its angle length per derivative. Taylor's theorem at orders one and three gives (3).

Changing one independent frame at one vertex in one draw changes $D$ by at most $C_k\beta\sum_{P\ni v}r_P^2$. Only a bounded number of plaquettes meet that vertex, each plaquette touches at most four vertices, and each selected link meets six plaquettes. The sum of the squared bounded differences is at most $C_k\beta^2\sum_i|\theta_i|^4$. Reveal frames one at a time. Each conditional mean increment has mean zero and range at most its bounded difference. The exponential moment at one is at most the exponential of one eighth of the squared range by the tilted variance bound. Multiply and use (3) on the mean of $D$ to prove (2).

## 3. A direction sampled under the displaced law

Given $\omega$, let $\rho$ be the probability on frames with density $\exp[U(h\omega)-U(\omega)]/W(\omega)$ against the independent frame law $\nu$. Put
$$
                    A(\omega)=\sum_{i\in S}
                                 |\theta_i|^2|\nabla_i U(\omega)|^2 .
$$
Then
$$
             D(\rho\Vert\nu)\le C(u+A),\qquad
             \|A\|_{L^k(\eta)}\le C_k u .                          \tag{4}
$$
Indeed the linear part of the log change at zero has mean zero under $\nu$ and log moment at parameter two at most $C A$ by the same bounded increment inequality applied per base, with at most three outgoing links. The remainder has absolute value at most $Cu$ by the second derivative bound in RS80 §3. Thus $\log W\ge-Cu$ by Jensen and the log second moment of the density of $\rho$ is at most $C(u+A)$. This dominates the entropy. For the other bound use the single-link derivative moments from $k' U'(0)\le U(g_{k'}\omega)-U(\omega)+C(k')^2\beta$ for one unit generator, all real $k'$. Integration gives Gaussian moment bounds for each component. Apply the norm triangle inequality.

At a given $(X,Z)$ use the score vectors $v_i$ of RS80 and write $T=\sum_i |\theta_i|^2 |v_i|^2$. With the data fixed, $\sum_i\Theta_i\cdot v_i$ is centered with log moment at parameter $\lambda$ at most $C\lambda^2 T$ under $\nu$, again grouping by base. Therefore its square divided by $T$ at a small absolute positive parameter has bounded exponential moment by integrating the Gaussian tail. Entropy duality and (4) give
$$
             E_\rho \left|\sum_i\Theta_i\cdot v_i\right|^2
                            \le C T(1+u+A).                       \tag{5}
$$
At $T=0$ the assertion is immediate. This pays for the bias in the frames after a change of variables.

## 4. Prediction along the path

Gauge covariance permits replacing the deterministic rotations in the **mean** on the left of (1) by rotations with directions $\Theta$. Indeed conjugating the change by the gauge transformation acts on each generator by the adjoint at its initial vertex. The transformed remote predictions are compared after the same bijection on the output, preserving Hellinger distance. For each fixed gauge the conditional laws transform almost surely, including at changed inputs by finite Gibbs equivalence. Average over the independent gauges.

For fixed directions and fixed unaltered plane, use the square roots of the densities of $Q$ in the common measure of RS80 §3. The fundamental theorem of calculus and Cauchy over time bound the squared distance by one fourth of the time integral of the mean square directional score, with the output drawn at the **moving** input. At fixed sizes, smoothness and bounded positive densities justify the formula. Change variables on the full field to that moving input by multiplying the selected links by $h^{-1}$. The density factor is $\exp[U(h\omega)-U(\omega)]$ at the new field. The remote record in the score is drawn afresh from $Q_X$ at the new plane independently of the other full-field coordinates given $X$. This order matters because changing the plane alone does not resample the rest of the original field.

Apply (5). The integrand up to an absolute factor is bounded by $E[ W (1+u+A) T]$ under this joint sampling. By (2) and (4) the $L^p$ norm of the first two factors together is at most $C_p e^{C_p w}(1+u)$, rounding the needed moment of $W$ up to an integer. Under the new unweighted sampling each $v_i$ has its original law. By RS80 (2) and fourth moments of the single-link score, $\|T\|_1\le C u\sqrt d$ and $\|T\|_2\le C u$. Interpolate for $p'=p/(p-1)$ to get $\|T\|_{p'}\le C u d^{1/2-1/p}$. This proves (1) by Hölder and integration. No assumption of spatial mixing was used.
