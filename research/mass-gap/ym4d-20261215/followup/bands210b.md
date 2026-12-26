# PB210b. An inverse moment for local path directions at large rank

26 December 2026 UTC. On the [stationary Wilson model of RL210b](rare210b.md), its two compact inputs suffice to bound the **sum** of the two endpoint spectra for a path interval of arbitrary bounded physical width. We separate the raw second norm from the reflected norm. This gives a quantitative restriction on arbitrarily rare moving directions. It still allows spectral weight down to zero.

## 1. Statement

Use a local time interval $[0,w]$, $w\ge0$ integer, $u\ge2$, $d=u+2w$, $b=4d$, $D\ge b$ even. The spatial support fits strictly inside the side-$D/2$ box. Take $r$ real gauge-invariant readings $f_i$ of this one record, orthonormal in the raw stationary law. Put
$$
 z=(f_1,\ldots,f_r)/\sqrt r,\quad F=|z|,\quad
 A=E[z\mid X_0],\quad C=E[z\mid X_w].
$$
Both forecasts are viewed as functions on the same full spatial row at finite even side $s\ge D$. Use $P$ for its true normalized transition and write $\mu_A,\mu_C$ for the spectral measures of $P^u$ against these vectors, summing over components. They each have mass at most one. Use the pressure $A_s$ and rounding $\rho_s$ of RL210b. Write
$$
 \Delta=\log r-2\rho_s A_s-3G_{2u}(D).
$$
At fixed $\delta\in(0,1]$, $E>0$ define
$$
 I_\delta=\int_{x\ge e^{-E}}
       \frac{d\mu_A(x)+d\mu_C(x)}{\delta+1-x^{2w/u}} .
$$
For every $L\ge1$,
$$
 I_\delta\le\sqrt{I_\delta}+4/L+
       2\delta^{-1}e^{E/2}
       \exp\left(\frac{128\log(2L/\delta)-\Delta}{136}\right).     \tag{1}
$$

Consequently suppose $\Delta\to+\infty$ and $w/u\to a<\infty$. For example a single uniform compact bound on $G_{2u}(D)$ suffices for all $r\to\infty$ by [RL210b (1)](rare210b.md) since $D/2\ge2u$. In any weak limit of the two measures,
$$
 \boxed{\quad
   \int_{(0,1]}\frac{d\mu_A+d\mu_C}{1-x^{2a}}\le1 .\quad}           \tag{2}
$$
Take the integrand infinite where the denominator vanishes. For $a=0$ both spectra lose every finite physical band when $u$ is fixed in physical units. For $a>0$ their *combined* mass on $[e^{-E},1]$ is at most $1-e^{-2aE}$. This also bounds a single endpoint, and halves for an individual endpoint if the two spectral measures agree. One may first take stationary spatial limits at each cutoff using finite lists of bounded continuous local tests and density. Indeed on $[0,1]$ the moments at positive integer powers are reflected correlations at delays $ju$, and the zeroth is given by the two arms sharing their endpoint row. Alternatively extract a diagonal of finite sides for the positive moments only. These determine the restrictions to $(0,1]$. For (2) pass through continuous cutoffs inside slightly larger bands and take $\Delta\to\infty$ at fixed $\delta,E,L$, then $L\to\infty$, then remove $\delta$ and enlarge $E$. No discontinuous spectral projection has to converge. In particular the measured strengths after normalizing an arbitrarily small reflected return are not bounded by (2).

## 2. A mask at the other end

The following applies to the orientation with forecast $A$, and equally with the interval reversed. Take any measurable event $J$ on the **full** path segment such that on $J$, $F\le L H(X_w)$ with a nonnegative full-row function $\|H\|_2\le 2/\delta$. The mask itself need not be local. Write $A_J=E[\mathbf1_J z\mid X_0]$. We claim
$$
  \langle A_J,P^u A_J\rangle
       \le \exp\left(\frac{128\log(2L/\delta)-\Delta}{68}\right).  \tag{3}
$$

Read two copies of the local interval with initial rows facing one another across a gap $u$, so their **outer** rows are distance $d$ apart. Each copy uses its own inward-to-outward coordinates, with true time reflection including orientations. Write $\sigma=z/F$ at $F>0$, completed arbitrarily to unit length elsewhere, and $c=|\langle\sigma_1,\sigma_2\rangle|$. Tilt the *whole* stationary segment between the two outer rows by
$$
                   F_1 F_2 c\,\mathbf1_{J_1}\mathbf1_{J_2}/Z .
$$
Then $Z\ge\langle A_J,P^u A_J\rangle$ by dropping the sign in the reflected pairing. At zero mass (3) follows. For the proof take bounded readings first, and replace $H$ by its minimum with a constant large enough to retain the mask. The law $Q$ of this tilted segment is symmetric under reversal. Repeat it by the stationary Markov chain of outer rows with these endpoint transitions and the **tilted conditional bridges**. Its entropy charge per step of length $d$ is
$$
 e=D_{\rm KL}(Q\Vert P_{\rm seg})-D_{\rm KL}(Q_{\rm outer}\Vert\pi)
       \le\log(L^2\|H\|^2/Z)-l,\quad l=E_Q\log(1/c).
$$
Here $P_{\rm seg}$ denotes the original path law. Expand the log density, upper bound both $F$ terms by $LH$ and test the marginal entropy with $\log H^2$, truncating at zeros. The equality of the outer marginals cancels both logarithms. This step fails for an arbitrary clip on the *inner* endpoint.

Use [RL210b (2)](rare210b.md) with cell width $2d$ and grid offset one. The proof there works with this new $e$ by the same segment entropy chain rule. Observe just the two **unmasked local** records in one step strictly inside the cell. Their divergence against the compact pair is at most $\rho_s A_s+32e$. Taking the compact product reference of [MX46 §1](mixcritic46.md), the local mutual information under $Q$ is at most $2\rho_s A_s+64e+3G_{2u}(D)$. Indeed the other gap is $3d\ge2u$. Dominate the long kernel by the two diagonal square roots of $P_D^{2u}$, pass them through the two nonnegative slab kernels for the records, and apply Cauchy to the remaining $P_D^u$. Each vector after propagation has squared norm at most $e^{G_{2u}(D)}$ and the squared Hilbert–Schmidt norm of the gap gives the third such factor. These are costs for the local records alone, regardless of the masks used in defining $Q$.

On one local record let $S$ denote the original law tilted by $F^2$. Its direction has second moment $I/r$. The observed marginal $Q_1$ has density against the original record bounded by $F_1 E[F_2\mid\text{record 1}]/Z$ by discarding the two masks and $c$. Hence
$$
 \int(dQ_1/dS)^2\,dS\le 1/Z^2
$$
by conditional Jensen. The same holds at the other end. Test the divergence of the observed pair against $S\otimes S$ with $\log c^2$. Since the reference expectation of $c^2$ is $1/r$, this gives
$$
 \log r\le I_Q(\text{record 1};\text{record 2})+4\log(1/Z)+2l .
$$
Substitution proves (3). For general square integrable readings one can include the extra symmetric restriction $F_i\le M$ in the masks, retain the original $S$ and orthogonality, and increase $M$ to infinity. This uses only bounded tilt numerators, and the absolute pairing converges in first norm.

## 3. Disjoint charges

Set $T=\mathbf1_{\{P^u\ge e^{-E}\}}(\delta+1-P^{2w})^{-1}$ by spectral calculus and $V=TA$, $Y=TC$. Define the two events
$$
 J_0=\{F\le L(|V|+|P^wY|)(X_0)\},\qquad
 J_w=\{F\le L(|Y|+|P^wV|)(X_w)\}.
$$
Their majorants have second norm at most $2/\delta$. In $E[z\cdot V(X_0)]$ the contribution of $J_w$ has modulus at most $\delta^{-1}e^{E/2}$ times the square root of the upper in (3), by projecting $A_{J_w}$ to the indicated band. Outside both events the contribution costs at most $1/L$ since $E F^2=1$. On $J_0\setminus J_w$ subtract $P^wV(X_w)$ inside the pairing at additional cost $1/L$. Do the reversed calculation for $E[z\cdot Y(X_w)]$. These two original expectations sum to $I_\delta$.

The residual contributions now live on **disjoint events**. Cauchy charges at most
$$
 \sqrt{E|V(X_0)-P^wV(X_w)|^2+E|Y(X_w)-P^wY(X_0)|^2}
          \ \le\ \sqrt{I_\delta}.
$$
Indeed the two subtractions are the actual opposite forecasts, so the squared sum integrates $(1-x^{2w/u})/(\delta+1-x^{2w/u})^2$ on the band against the two measures. This proves (1).

## 4. What survives

For the positive reset semigroup $P_t=e^{-gt}I+(1-e^{-gt})\mathbf1\pi^t$ on labels $0,\ldots,r$ take $\pi_0=1-\epsilon$, $\pi_i=\epsilon/r$ for $i\ge1$, $g>0$ and fixed $u,w>0$. Here $\pi^t$ denotes transpose. Use
$$
 f_i=\frac{\mathbf1_{\{X_0=i, X_w=0\}}}
              {\sqrt{\pi_i(1-e^{-gw})\pi_0}} .
$$
The tests are orthonormal. On these exits $F=[\epsilon(1-e^{-gw})\pi_0]^{-1/2}$ whereas any bounded-second-norm majorant on the outer label is bounded there. Every fixed clip of §2 eventually loses all the exits. The average front return at gap $u$ equals
$$
 (1-e^{-gw})\pi_0\,[e^{-gu}+(1-e^{-gu})\epsilon/r].
$$
The back return is $(\epsilon/r)(1-e^{-gw})[e^{-gu}+(1-e^{-gu})\pi_0]$. Their limiting inverse moment at $\epsilon\to0$, $r\to\infty$ is $1/(1+e^{-gw})$. This model has growing compact heat and supplies no counterexample to a Wilson compactness claim. It shows why repeating the outer-row clip alone can lose the whole visible charge. Arbitrarily small overlaps at arbitrarily low positive energies are consistent with (2).

**Next.** Bound the compact heat in the intended units, and test the remaining directed exit contribution on Wilson paths with a proof using more than reversibility. No positive spectral edge, total match or construction follows from an inverse moment alone. [Finite controls](bands210b.py) test masks and the separate reset law. Independent review open.
