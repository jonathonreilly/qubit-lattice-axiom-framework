# SH69. A current with its active links left free

19 December 2026 UTC. Input dc01da082. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [MP69](packet69.md) and the earlier inputs named below. Independent verification open.

Use the ordinary four-row Wilson experiment of [FP69](force69.md), $2B=4d$, $N=3s^3$, $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, $\delta=I(A;Y\mid X,Z)/N$. There is a finite fixed $A_*$ such that, with
$$
        r=\min(s,B,\beta^{1/3}/J^{A_*}),\qquad
        M=\min(s,B,\beta^{1/3}),
$$
for sufficiently large $\beta,s,B$,
$$
 \boxed{\displaystyle
       c r^{-4}e^{-CB/r}\le\min\{j(0)/\beta,\delta\},\qquad
       \max\{j(0)/\beta,\delta\}\le \frac{C J^C}{M^3 B}
                                 +\frac{C J^C}{M^4}.}             \tag{1}
$$
More precisely $\delta\lesssim M^{-3}/B$ and $j(0)/\beta\lesssim M^{-2}\sqrt\delta$ where $\lesssim$ allows fixed powers of $J$. The latter comes from [VP69](price69.md), the former from [PA66 (3)](pair66.md) with $k=\lfloor d/2\rfloor$ and [H37 (1)](heat37.md) for $G_{2k}$ (or the stronger heat window of [HP40](heat40.md) on its inputs). Keep the actual difference in VP69 (2) at long times. This upper argument is independent of the lower below.

## 1. Change the electric source only

Fix a small smooth nonnegative nonzero bump for the magnetic reading of MP69, say supported in $(-1/16,1/16)^3$. In its spatial cell translate the bump by $1/2$ in **axis one** in scaled coordinates and use it in the same definition of $f$ to obtain $f^*$. Take the electric weights
$$
        w'_1(x)=\mathbf1_{\{x_2\ {\rm odd}\}}(C_s^*f^*)_1(x),
                  \qquad w'_2=w'_3=0                               \tag{2}
$$
with parity from the lower corner. Use coordinate order $1,2,3$ for each spatial bit. Keep the original magnetic reading at both times, and use $w'$ in $D,O,H$ of MP69 throughout this note. The support of $w'$ consists of the **active links**. No magnetic face meets that support at large $m$. No path used by $H$ traverses an active link. Indeed every first-axis run in a spatial dyadic descent has even second coordinate, including the last generation when first-axis moves precede the unit second-axis move. Therefore $H$ is determined by the untouched starting links. Also $|H|\le C$ deterministically since $m\sum(w'_e)^2\le C$.

For $m$ as in MP69 (2) and a sufficiently large size margin,
$$
               E O_0 B_{4m}\ge c/\sqrt m,\qquad E O_0^2\le C .     \tag{3}
$$
For the first assertion MP69 (4) and (5) for the electric source use only support, absolute size and the paired time layers. No differences of $w$ were taken there, since the cutoff differences act on $\psi$. Its adjoint now includes a temporal component from the divergence of $w'$, orthogonal to the purely spatial $d_{\rm c}^*$ of either magnetic source, also after scalar convolution. The spatial component is still $w'$ times the time difference in MP69 §3. The magnetic characteristic function is unchanged. The mixed coefficient $k(a)$ is replaced by
$$
 k_*(a)=\frac12\int_{\mathbb R^3}p_2^2|\widehat b(p)|^2
                      \cos(p_1/2)e^{-a|p|}\,\frac{d^3p}{(2\pi)^3}.
$$
Indeed the constant half of the mask gives the translation phase and the shared second difference multiplier from the two first components. The alternating half shifts the transform in frequency two by $\pi$. In the product with the unshifted smooth magnetic transform at least one factor is rapidly small in $m$ by differencing. This still holds after any fixed polynomial prefactors. No angular average at the magnetic row was changed.

For positivity at $a=4$, the inverse transform of $e^{-a|p|}$ is $a/\{\pi^2(a^2+|x|^2)^2\}$ by radial integration. Its negative second derivative in coordinate two has sign of $a^2+|x|^2-6x_2^2$. This is positive at every difference between the two bump supports after the shift. Integrate against their positive masses. Thus $k_*(4)>0$, giving the asserted mixed correlation by MP69. The second moment follows by the last argument of MP69, or directly by the opposite-translation estimate of [VA67 §1](variance67.md) on the active subset with the other links and opposite row held fixed. This second proof needs no derivative of $H$.

## 2. Long-time propagation of the exact odd reading

Take $m$ dyadic comparable to a small fixed multiple of $r$, with the margin for (3) and $d\ge64m$. Use $A_*$ at least the power in MP69. When $\min(s,B)\le\sqrt\lambda/J$ use [CU68 (1)](current68.md) directly, since its length is then $r$ for sufficiently large coupling. In the remaining range the new $m$ satisfies MP69 (2) for a suitable $c_0$.

Write $A(t)=-E O_0 O_t$ for $2\le t\le 2B-2$. The two-step insertion for $O$ is skew by time reversal, so the positive transfer expansion as in CU68 §4 gives a nonnegative symmetric log convex function decreasing to the midpoint. More explicitly the weights are squares of insertion entries times the eigenvalue powers with exponents $t-2,2B-t-2$, divided by the unmarked trace. Reflect about time $4m$, also holding the opposite row. The two halves are reflected conditionally independent copies, and $B_{4m}$ is known there. Hence
$$
      A(8m)=\|E(O_0\mid X_{4m},X_{4m+B})\|_2^2
                                  \ge |E O_0 B_{4m}|^2\ge c/m .   \tag{4}
$$
For the upper at $4m$ take the variance of a sum on $4m$ consecutive **even** rows. Its diagonal costs at most $C m$, and all cross terms are nonpositive. At lags $2,4,\ldots,4m$ they have magnitude at least $A(4m)$, with at least $2m$ pairs at each lag. Thus $A(4m)\le C/m$. Log convexity across this secant now yields
$$
                 A(t)\ge (c/m)e^{-Ct/m}\quad(8m\le t\le B).         \tag{5}
$$
The positivity needed for the extrapolation follows from (4) and the spectral expansion. This use of the one-row mixed insertion avoids estimating a trapezoid error over $m$ steps.

Let $\mathcal F$ be the forward segment from $Y$ through $Z$, including both pins. The average of the $m$ currents at $d+1,d+3,\dots,d+2m-1$ is measurable there, with second norm at most $C/\sqrt m$ by the sign of the cross terms. Its correlation with $O_0$ has magnitude at least $(c/m)e^{-CB/m}$. Consequently
$$
       g=E(O_0\mid\mathcal F),\qquad
       E g^2\ge (c/m)e^{-CB/m}.                                   \tag{6}
$$
Indeed its pairing with the average is unchanged. Also $E(O_0\mid X,\mathcal F)=H\cdot p/\lambda$ by the two arcs. Pack at least $c s^3/m^3$ disjoint spatial cells and sum (6). The deterministic bound on $H$ gives the first lower for $j(0)/\beta$.

## 3. Charge the same predictions to information

The following argument gives a constant independent of $m,\beta$, including on the long tail. In every packed cell $i$ use its own $H_i,g_i$, and set $V=\sum_i g_i H_i$. At fixed $\mathcal F$ this is a function of the untouched links alone, so $\phi X=\exp(t V/\lambda) X$ preserves product Haar exactly for every real $t$. Only active links move.

Use [PA66 §1](pair66.md)'s step weight $k_A(X)$, $f_y=T^d(\cdot,y)$ and $F_z=T^{2d}(\cdot,z)$. In particular $X$ has conditional density proportional to $f_y F_z$ given $\mathcal F$. Entropy duality between the two posteriors of $A$, testing $\log(k_A(\phi X)/k_A(X))$, gives
$$
 N\delta\ge E\log\frac{k_A(\phi X)}{k_A(X)}
                      -E\log\frac{F_z(\phi X)}{F_z(X)}
           \ge 2 E\log\frac{k_A(\phi X)}{k_A(X)} .
$$
For the last step the product of the two pin ratios has mean one by substitution. Apply Jensen and use that the $f_y$ ratio is the posterior mean of the step ratio under the actual forward law. The linear term on the right is $2t E[V\cdot u_A/\lambda]$. Differentiating the same Haar identity gives $E[V\cdot(u_A+u_C)]=0$. Thus this term equals $t\sum E g_i^2$. The geodesic second derivative of the step log in scaled units is bounded by $C|V|^2$ by bounded incidence, and $|V|^2\le C\sum g_i^2$ by disjoint supports. Choosing a small absolute positive $t$ gives
$$
                  N\delta\ge c\sum_i E g_i^2 .
$$
Now (6) proves the other lower in (1). This route preserves the prefactor even when the upper coefficient in VP69 loses logarithms. It is essential that the magnetic test and its color paths avoid **all** active links simultaneously.

## 4. The rate actually tends to zero in these units

Put $L_\beta=\beta^{1/3}/J^{A_*}$. For every $\epsilon>0$ there are positive $b_\epsilon,C_\epsilon$ such that for all sufficiently large $\beta$ and **all** $s,B\ge C_\epsilon L_\beta$,
$$
        \min\{j(0)/\beta,\delta\}\ge
             b_\epsilon L_\beta^{-4} e^{-\epsilon B/L_\beta}.       \tag{7}
$$
Keep a dyadic $m\in[L_\beta/2,L_\beta]$, without shrinking it as the lag multiplier increases. Use a fixed large multiple $a$ of four and enlarge the period margin depending on $a$. In §1 the mixed limit at lag $am$ is bounded below by $c a^{-9}$ with $c>0$ independent of $a\ge4$. Indeed the Poisson derivative on the fixed pair of supports is bounded below by $c a^{-5}$, and $c(a)\ge c' a^{-4}$ by integration on a ball of radius $c''/a$ where $|\widehat b|$ is bounded below. The negative of the angular integral is at least $c(a)/3$ by the series for the odd hyperbolic sine. Choose the accuracy of MP69 after fixing $a$. Thus
$$
      A(2am)\ge c a^{-18}/m,\qquad A(4m)\le C/m .
$$
The second constant is uniform by the untouched-link variance proof. The secant gives a lower beyond $2am$ with exponential rate at most $(C+18\log a)/((2a-4)m)$. Take $d\ge 2am$ with room for the averaging interval. Repeating (6) and §3 squares this estimate once. Choose $a$ large enough that the resulting rate in $B/L_\beta$ is at most $\epsilon$. All costs depending only on $a$ enter $b_\epsilon,C_\epsilon$ and the large-$\beta$ threshold. This proves (7) without any uniformity assumption in a growing list of test times.

In particular **every** family of positive lattice rates $\gamma_\beta$ in the endpoint-rate obligation on any jointly diverging sequences must satisfy $L_\beta\gamma_\beta\to0$. The same holds for a rate on $\delta$ or on the decrease $(G_l-G_{l+2})/s^3$ in its own even period $l$. For the latter take $d=l$, $k=l/2$ in PA66 (3). Convexity of $G$ and (1) give
$$
  \frac{G_l-G_{l+2}}{s^3}\ge c r_l^{-4}e^{-C l/r_l},
        \qquad r_l=\min(s,l,L_\beta)
$$
as in [SP68 §1](spectrum68.md). Use (7) with half the desired exponent for the slow-rate claim. Therefore a positive physical rate via this endpoint test with inverse spacing $h_\beta$ and $\liminf h_\beta\gamma_\beta>0$ requires $h_\beta/L_\beta\to\infty$.

## 5. A spectral check independent of the secant extrapolation

At each coupling first take any local limit of the finite circles with spatial and temporal sizes tending to infinity. Use the positive unit time transfer on the local reflected space of [DE64 §1](detect64.md). Choose the same $m$ as in §4 and the centered bounded magnetic row of MP69. In lattice energy $E$ its spectral measure pushed to $mE$ converges, as $\beta\to\infty$, to
$$
         e^{-v}\sum_{n\ge1}\frac{\rho^{*2n}}{(2n+1)!},
 \qquad
     \rho=(p\mapsto |p|)_*\left(\frac{d\nu(p)}{2|p|}\right) .       \tag{8}
$$
Indeed this reading has fixed finite support at each fixed coupling, and the magnetic estimates of MP69 at $a=0,4,8,\ldots$ survive the local limit. Subtract the squared mean. These are all moments, including mass, on the compact variable $e^{-4mE}$, counting a possible infinite energy at zero of that variable. The series in (8) has exactly the limiting moments by the power series of $\sinh c/c-1$. Polynomial approximation proves the convergence on the compactification. The limit has no mass at either endpoint and charges every sufficiently small positive energy interval since $\widehat b(0)>0$. This proves a nonzero gapless **reading in this particular scaling**. It gives no identification with the requested nontrivial continuum construction, whose physical spacing has not been established here.

These estimates still allow $\delta$ and $j(0)/\beta$ comparable to $B^{-4}$ at all large times with heat density comparable to $l^{-3}$ on large sides. For (7) use boundedness of $x^4e^{-\epsilon x}$ for each fixed $\epsilon$. Nor do the estimates demand such a tail. For example an eventual extra factor $e^{-B/L_\beta^2}$ in the two signals is compatible with the displayed lower envelopes at sufficiently large coupling. These are size tests only, with no model assigned to the profiles.
