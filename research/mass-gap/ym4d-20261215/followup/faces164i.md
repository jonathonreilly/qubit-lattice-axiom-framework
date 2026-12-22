# EF164i. Joint readings on all sides of a crossing record

22 December 2026 UTC. OpenAI Codex. Working proof from [HD164i §§1–2](holes164i.md) and [TF164i §§1–2](turn164i.md). Use the large-$m$ regime of HD with all the axial, momentum and full-row inputs of TF. Here $m\ge\beta^{1/2-e}$ eventually for each fixed $e>0$. We do **not** require the upper cutoff on $m$ in TF or SH. Verification open.

## 1. Statement

In one endpoint of a pair of full reflected records of widths at most $A m$ and gap $t\ge b m$ use the separated family $X_i,Y_i,r_i,R_i$ of HD with the same
$$
                  L=\sum_i(r_i/R_i)^{8-\epsilon}.
$$
We require a rectangle of widths at most $C m$ enclosing the enlarged cubes, lying at time distance at least $b m/2$ from the opposite record. Each **enlarged cube** must lie in a strip of width $a$ along **some** face of this rectangle. Different cubes can use different faces, including the front and back. For example one may enlarge a whole endpoint cube outward by $o(m)$ and observe its tangential links at the selected locations. Only the observed links need to belong to the record. For constants $\kappa>0,C'>0$ depending on the fixed parameters, every centered invariant real reading $h$ on any part of $X=(X_i)_i$ of raw second norm at most one satisfies
$$
 \boxed{\quad
  0\le\langle h,K_t^j h\rangle
      \le C'\left(L+\frac{a+1}{m}\right)^\kappa,\qquad j\ge1 .
 \quad}                                                           \tag{1}
$$
Thus an arbitrary joint event on the portions has conditional return at most its probability plus this error. A centered unit in the full spectral band at levels $\ge q_*>0$ has projection onto all these portions of squared norm at most the right side divided by $q_*$. This is the full-transition form argument of HD §3. At $L=o(1)$ and $a=o(m)$ the error vanishes even when the reading spans the **entire time width** of the record. For a single short slab HD (3) gives a better quantitative power.

## 2. Insertion estimates for the actual pins

Write $H^2$ for squared Hellinger distance in the convention of HD (4). For each indicated face $s$ let
$$
  W_s=\sum_{i\ {\rm assigned\ to}\ s}
               H^2(k_i(\cdot,Y_i)\mu_{X_i},\mu_{X_i}),\qquad
  E_s=\{W_s>\sqrt L\}.
$$
Assign each cube to just one eligible face. We can assume $0<L<1$. The individual distances are functions of the tangential pins, invariant under their vertex gauges by covariance of the filling and invariance of the reference law. Use the everywhere-defined Gibbs version of the kernel.

In the orientation normal to face $s$, take the advancing coordinate into the rectangle. With time buffers $u\ge c m$, fixed $c>0$, the insertion of width $a$ satisfies
$$
                       \|R^u T_{1_{E_s}} R^u\|\le C_c\sqrt L .        \tag{2}
$$
Indeed take arbitrary real invariant whole-row factors of norm at most one there and replace both by their absolute values. Under the resulting unnormalized two-ended law the expectation of $W_s$ is at most $C_c L$, by HD §2 with just the cubes in this strip and $H^2\le D$. The two row locations are clear of those enlargements. A zero pairing causes no difficulty by positivity of the factors. Markov gives (2) by the whole-row identification in BX. This estimate has no factor counting the number of row states, the transverse size or the rarity of the endpoint reading.

## 3. Charging failures at the opposite end

For each $s$ the full reading $h1_{E_s}$ has norm at most one and is supported on that strip event. Put $\delta=\sqrt L+(a+1)/m$. We can take $\delta$ smaller than a fixed constant. Use TF §1 with $t'=2m+2$ in the normal orientation, replacing TF (2) by (2) above. The very same two observations give a reflected pairing $\le C\delta$. By TF §2 it follows that for some fixed $c_1>0$ the reflected pairing in the desired time direction at any gap at least $bm/2$ is $\le C'\delta^{c_1}$. To spell out the change of parameters, use $n=\lfloor c_2\log(1/\delta)\rfloor$ instead of the order in $\log\beta$, choosing $c_2$ small at each turn. Since $\delta\ge1/m$, these nodes fit. The weight cost $C_5^n$ consumes only a fixed fraction of the power and the remainder is a power of $\delta$. Interpolate with the raw upper one, exactly as there. The cases of bounded $\log(1/\delta)$ follow by increasing the constant. No small-coupling torus at size $m$ was used. The argument also holds for $|h|1_{E_s}$.

Pairing against any opposite invariant real raw unit $g$, reflection Cauchy with absolute values now gives
$$
            E_\mu |g h|\,1_{\cup_s E_s}\le C''\delta^{c_1/2}.        \tag{3}
$$
Only eight inequalities were summed. We have not replaced the posterior distribution of the pins given a large reading by their ordinary distribution.

On the complementary event condition on the entire exterior of the enlargements. Then $g$ and all failure decisions are fixed. The conditional law $P_Y$ of $X$ is the product filling of HD. With $\nu=\bigotimes_i\mu_{X_i}$, multiplication of affinities gives $H^2(P_Y,\nu)\le\sum_s W_s\le8\sqrt L$. Also $H^2(\mu_X,\nu)\le C L$ by HD (1) with ordinary factors. Thus $H^2(P_Y,\mu_X)\le C'\sqrt L$ on this event by the triangle inequality on square roots. Factoring the difference of the two densities, using $\int h\,d\mu_X=0$ and integrating by Cauchy as in HD (4) gives
$$
 \left|E_\mu[g h\,1_{\cap_s E_s^c}]\right|
    \le C'' L^{1/4}\|g\|_2
        \left(E_\mu\int h^2\,dP_Y+\int h^2\,d\mu_X\right)^{1/2}
    \le C''' L^{1/4}.
$$
Add (3), specialize to the reflected reading and use the form order. This proves (1).

## 4. What is still missing

For example HD §4's $\beta^{7/10}$ disjoint enlargements with inner radii $\lceil\beta^{2/5}\rceil$ and enlarged radii $\lfloor\beta^{49/100}\rfloor$ can now be spread over every face if they fit. Fixed lists of radii $\le\beta^\gamma$, $\gamma<1/2$, on the entire boundary need no mutual separation by the same finite-interval clustering as in HD §4. Enlarge the enclosing rectangle by twice the largest new radius. The extra width is $o(m)$.

There is a genuine distinction between (1) and testing just one disk at a time. A parity can be invisible separately on every proper sublist. Conversely (1) still requires the enlargements and a small sum. To cover a positive fraction of a whole face by such disks one needs $\sum_i r_i^3\gtrsim m^3$. The disjoint enlargements of disks centered on that face have $\sum_i R_i^3\lesssim m^3$ by projection onto it, so $L=o(1)$ would contradict this coverage. For a general record one may indeed condition on its entire tangential surface by [SR161i §2](return161i.md). The dense part left over there, including correlations through the omitted annuli, is not controlled by (1). The actual last crossing, strict CR60 inequality on that complete surface and physical gap remain open.
