# AH216. Opposite sparse walls and the cost of joining adjacent rows

27 December 2026 UTC. Working arguments on the ordinary isotropic four-dimensional pure SU(2) Wilson torus with probability Haar and face costs $\beta h_p=\beta(1-\operatorname{Tr}U_p/2)$. They use the conditional odds of [SR215 §4](sparse215.md) and joint face moments of [TM138 (1)](tails138.md). A test on two disjoint finite records recovers the absolute heat up to a small change of time. A proposed low-rank shortcut fails at contact, even at arbitrarily large inverse coupling. The required bound for separated records remains open.

## 1. Two records without a Perron factor in the test

Use side $s$, $V=s^3$, and the one-step Wilson transfer $T$ against row Haar, with both spatial half weights and temporal links integrated. Put $K=T/\|T\|$, $H_b=\operatorname{Tr}K^b$ and $G_b=\log H_b$. The stationary conjugate is $P$ with marginal $\mu$. For probability laws use affinity $A(p,q)=\int\sqrt{dp\,dq}$ and
$$
 \mathcal F(J)=\sup_{u,v} A(J,u\otimes v)
$$
over **all** probability laws on the two sides. On a finite alphabet this is the operator norm of the entrywise square root of the joint probability matrix. Take absolute values of both unit test vectors and square their coordinates. The same argument works for densities, since singular parts of the candidate measures cannot increase the optimum.

On a circle of length $B=2t$, the two exact rows at $0,t$ have density $K^t(x,y)^2/H_B$ against product Haar. Consequently their $\mathcal F$ is exactly $H_B^{-1/2}$. Instead retain **only** the two [SR215](sparse215.md) binned wall windows of radius $a=kR$ around $0,t$, $k\ge1$, $2a<t$, with $t$ a multiple of $R$. Include the two end planes of each window. Let $J$ be their actual joint probability on this one circle and $F=\mathcal F(J)$. Then, with $q=C V\alpha^k$ from SR215,
$$
 \boxed{\qquad G_B-4q\ \le\ -2\log F\ \le\ G_B+2G_{B-4a} .\qquad}       \tag{1}
$$

**Reconstruction.** Within each window pin its two end rows at any fixed compatible representatives. Generate the center row by the true restricted Wilson integral there. For either half of a window, SR215 §4 bounds the absolute log cross ratio of its pinned weight by $q$ as the center and the outer pin vary inside their respective bins. Thus changing both outer pins alters the center density after normalization by factors between $e^{-2q}$ and $e^{2q}$. Indeed the ratio before normalization has log oscillation at most $2q$ on the whole center bin. Given the actual four outer rows and the records, the two interiors are independent. Mixing over those rows, the two independent local reconstructions from $J$ reproduce the true pair density within $e^{\pm4q}$. Affinity increases under applying a common probability kernel, by Cauchy. Independent reconstructions preserve products. This gives $F\le e^{2q}H_B^{-1/2}$.

**Reverse comparison.** First observe both full windows. Use two independent stationary windows as the candidate product, with start and end rows $(x,y),(x',y')$. Against this product the actual density is
$$
 \rho(y,x')\,\rho(x,y')/H_B,\qquad
 \rho(u,v)=\frac{dP^{t-2a}(u,\cdot)}{d\mu}(v).
$$
This follows by multiplying the two missing bridges, with the ground-state factors cancelling around the circle. For $f(u,v)=\sqrt{\rho(u,v)}$, the candidate affinity is
$$
 \frac{\langle f,(P^{2a}\otimes P^{2a}) f\rangle_{\mu^2}}{\sqrt{H_B}}
 \ \ge\ \frac{(\int f\,d\mu^2)^2}{\sqrt{H_B}}
 \ \ge\ \frac1{H_{B-4a}\sqrt{H_B}}.
$$
The first inequality uses positivity on the orthogonal complement of constants. For the second use $1=\int\rho\le(\int\sqrt\rho)^{2/3}(\int\rho^2)^{1/3}$ and $\int\rho^2=H_{B-4a}$. Forgetting everything but each record increases this affinity. This proves (1). The stationary product is needed only for the reverse bound.

Fix $C_*>0$, $D>0$, $m$ an integer tending to infinity, $\beta\asymp\log m$, $R=m$, $\alpha=1/m$, $L=s/m$, $B\sim C_*m\log L$. Take
$$
            k=\left\lceil (D+4)\log L/\log m\right\rceil .
$$
For all sufficiently large $m$, then all sufficiently large $s$, $q=O(L^{-D})$ and $4a/B=O_D(1/\log m)$ at fixed $C_*$. The labels occupy only that fraction of time, using $O(\log m/m)$ bits per site there. There is no correction register and no stationary input in $J$. Unlike [PT215](positive215.md), (1) calls for an approximation of the **normalized joint law**. At this period prove
$$
                           1-F\le L^{-\gamma+o(1)},\qquad 0<\gamma<D .   \tag{2}
$$
Then $H_B-1\le L^{-\gamma+o(1)}$, hence the upper limit of the full centered norm at $\lceil um\rceil$ is at most $e^{-u\gamma/C_*}$ for every fixed $u>0$, including after arbitrary waits. Conversely the absolute heat estimate at the shorter period implies (2). A strict heat rate there is still unproved.

## 2. Even signed approximations can give the weaker logarithmic test

Let $M$ be any real or complex matrix of ordinary rank $r$ on the two record alphabets. Write $\epsilon=\sum_{i,j}|J_{ij}-M_{ij}|$. If $\epsilon<1$, then
$$
             1-\epsilon\le \sqrt{r(1+\epsilon)}\,F.                  \tag{3}
$$
Normalize each nonzero row of $M$ by its sum of absolute values. In coordinates on their span choose $r$ normalized rows of maximal absolute determinant. By row replacement every normalized row has coefficients of modulus at most one in this basis. Therefore $|M_{ij}|\le r\|M\|_1 u_i v_j$ with $u$ the normalized row masses and $v$ the average of the absolute basis rows. Here the norm is entrywise. Sum $\min(J_{ij},|M_{ij}|)\le\sqrt{J_{ij}|M_{ij}|}$ and use $\|M\|_1\le1+\epsilon$. This proves (3).

Thus $\epsilon$ bounded away from one and $\log r\le L^{\delta+o(1)}$, $0\le\delta<1$, suffice for [GA30.5](activation30.md) with its separate bounded-family, matching and vacuum conditions. Rank one with $\epsilon\le L^{-\gamma+o(1)}$ suffices for (2). A bounded rank larger than one alone does not. These bounds allow signs and do not require a per-entry relative approximation.

## 3. A Wilson obstruction at contact

For the **complete** rows one lattice bond apart, let $J_{\rm adj}$ denote their ordinary circle law. There are absolute $c,C,\beta_0,s_0>0$ such that
$$
  \mathcal F(J_{\rm adj})\le e^{-cV}
  \qquad(\beta\ge\beta_0,\ s\ge s_0,\ B\ge C\beta).                 \tag{4}
$$
The same holds in the stationary cylinder and for separate vertex gauge orbits. For complete binned rows it persists, decreasing $c$, when the maximum link diameter $d$ satisfies $\beta d$ sufficiently small. By (3) even **signed** rank $e^{o(V)}$ cannot achieve a fixed entrywise error below one on those binned pairs. This strengthens the $e^{-80\beta}$ coefficient in [SH214 (1)](shapes214.md) at weak coupling. It concerns microscopic contact, not two walls a physical unit apart.

### A three-step bound with arbitrary outer weights

Take the three successive bonds $z,x,y,w$ with nonnegative unit $L^2$ factors $l(z),r(w)$ on the two outer rows. Use the product of the three Perron-divided kernels and retain the time transports in the integral. This measure has mass at most one. For any set $S$ of faces on the three crossings and the two inner spatial rows,
$$
        \int e^{\sum_{p\in S}\beta h_p/4}\ \le\ 2^{|S|}.            \tag{5}
$$
Indeed let $D$ be the three-step operator with this insertion. The ratio $\operatorname{Tr}(DD^*)^n/\operatorname{Tr}K^{6n}$ is a moment on the ordinary torus with $2n$ reflected or translated sets of marks. No mark lies on a shared outer row. Apply TM138 (1) at $1/4$ and take the $2n$-th root as $n\to\infty$ at fixed side. This gives $\|D\|\le2^{|S|}$, proving (5).

First prove the affinity bound against any product law on $x,y$ for this subprobability. On the full circle Cauchy on the complementary kernel gives
$$
 K^{B-3}(w,z)\le \sqrt{K^{B-3}(w,w)K^{B-3}(z,z)} .
$$
Normalizing the two square roots as outer factors costs $H_{B-3}/H_B$ in density. By log convexity $G_{B-3}-G_B\le3G_1/(B-1)$ and $G_1\le 12\beta V$, since $T(x,x)\le1$ and $T(x,y)\ge e^{-12\beta V}$. Thus a sufficiently large absolute $C$ in (4) absorbs the cost. For stationarity use the Perron vector on both sides. This argument applies Cauchy **after** establishing (5) and the full subprobability estimate. Restricting a circle to good flags first and then changing its side conditionals would not justify the affinity comparison.

### Flat frames and a constant fraction of free patches

Choose $n\ge c_0V$ spatial unit squares in directions 1,2 with mutually disjoint fixed-radius neighborhoods, using bounded-degree packing. Use their oriented boundary links in cyclic order, inverting negatively traversed links. In each inner row the four corresponding three-edge detours across direction 3 determine four centers from the patch complement. Keep the first three centers and make the fourth close the loop exactly. They are therefore $c_i c_{i+1}^{-1}$ for four unit quaternions $c_i$, indices cyclic. Fix one starting frame by a deterministic rule. Use notation $d_i$ on the other row.

Given the outer row and outer crossing transports on each side, the weight apart from the middle crossing splits into side factors. Within each side, holding the patch complement fixed, let $\phi$ be the product of the spatial and outer crossing weights touching that patch. These factors are disjoint between patches, and $0<\phi\le1$. Call a patch regular if all faces in both $\phi$ factors and both shifted squares have $\beta h_p\le D_0$. By (5) the mass with fewer than $n/2$ regular patches is at most $e^{-c_1 n}$ for sufficiently large fixed $D_0$. Indeed specify one offending face per failed patch, sum over the bounded choices and subsets and pay $2e^{-D_0/4}$ per specified face.

On a regular patch the first three links have chord distance at most $\sqrt{2D_0/\beta}$ from their detours. The fourth has at most twice this distance from its corrected center, since the product of the detours is conjugate to the shifted face. In coordinates
$$
 x_i=c_i\exp((X+\xi_i)/\sqrt\beta)c_{i+1}^{-1},\quad
 \sum_i\xi_i=0,\qquad
 |X|\le R_0,\quad\sum_i|\xi_i|^2\le R_0^2,                           \tag{6}
$$
the actual links are in the displayed domain for a sufficiently large fixed $R_0=O(\sqrt{D_0})$. Use the analogous $Y,\eta_i,d_i$ on the other side. The exponential is that of unit quaternions on imaginary vectors, injective here at large $\beta$. Let $b$ be the infimum of $\phi$ over (6) with the side complement fixed. On a regular patch $b\ge b_0>0$ absolutely, since moving every link within this domain changes each incident face chord by $O(R_0/\sqrt\beta)$ and $\beta h_p$ is half the squared scaled chord. No such lower is needed at other pins.

Split $\phi=b\,1_{(6)}+(\phi-b\,1_{(6)})$ and flag the first term independently given all original variables. With mass error $e^{-c_2 n}$ there are at least $\theta n$ common flags for some fixed $\theta>0$. Indeed on the regular patches the common success probabilities are at least $b_0^2$ independently, so the exponential Markov inequality applies. Regularity is used only in this counting step.

As in SH214, given $x,y$ the two outer augmentations including flags have separate conditional kernels. Apply the same kernels to any competing product law. This leaves affinity unchanged. Singular competitors may first be reduced to their absolutely continuous parts. Reveal both augmentations, flags and all inner links outside the common patches. Under the competitor the remaining variables are independent **between** the sides, even though the common set uses both flags. Given fixed flags the remaining restrictions are separate. Under the true law now condition additionally on the middle time transports $g_i$ for the calculation only. Each common patch has just (6) on each side, Haar factors and its four middle crossing weights. The common patches are conditionally independent.

### A joint radial law independent of the coherent transport

Write $a_i=c_i^{-1}g_i d_i$. Call the patch coherent if $|a_i-a_{i+1}|\le D_1/\sqrt\beta$ for every edge. For any fixed small $\delta>0$ one can choose $D_1$ so the mass with more than $\delta n$ incoherent common flags is exponentially small. On a flagged patch (6) implies that an incoherent edge forces a middle face chord at least $(D_1-4R_0)/\sqrt\beta$. Use (5) and the subset count again. Coherence depends only on disclosed variables and the middle transports.

On every coherent patch let $O$ be conjugation by $a_1$ on imaginary quaternions and $A_i=\sqrt\beta\,\operatorname{Im}((a_i-a_{i+1})a_1^{-1})$. Then $\sum A_i=0$ and the sum of the four middle face costs is
$$
 \tfrac12\left(4|X-OY|^2+\sum_i|\xi_i-O\eta_i-A_i|^2\right)
                   +O_{R_0,D_1}(\beta^{-1/2}).                     \tag{7}
$$
Indeed the exact chords are the norms of
$\exp((X+\xi_i)/\sqrt\beta)a_{i+1}-a_i\exp((Y+\eta_i)/\sqrt\beta)$.
Multiply on the right by $a_1^{-1}$ and expand. The real parts of $(a_i-a_{i+1})a_1^{-1}$ are $O_{D_1}(\beta^{-1})$ by the unit sphere identity. The mixed terms disappear by the zero sums. The Haar Jacobians divided by their constants are $1+O_{R_0}(1/\beta)$, by $(\sin z/z)^2$, and separating the means is linear.

After normalization and integration over residuals, the radii $(|X|,|Y|)$ therefore have density within $e^{\pm C_{R_0,D_1}/\sqrt\beta}$ of a **single** probability $p$ on $[0,R_0]^2$ proportional to
$$
    r^2s^2 e^{-2(r^2+s^2)} \,\frac{\sinh(4rs)}{4rs}.                \tag{8}
$$
The residual domain is independent of the means, and rotation eliminates $O$ in angular integration. This law is not a product. After stripping the one-variable factors, the continuous kernel equals one on both axes but exceeds one inside. The square-root kernel has Hilbert–Schmidt norm one and rank greater than one, so $\kappa=\mathcal F(p)<1$.

Given the disclosed variables, first group the latent middle transports by the subset of incoherent common flags. For any one subset of size $\le\delta n$ and at least $\theta n$ common flags, keep just the radii on the remaining $j\ge(\theta-\delta)n$ patches. Their joint density after mixing the transports within that group is bounded by $e^{Cj/\sqrt\beta}p^{\otimes j}$. Under the competitor the two radial lists still have a product law. Tensoring the operator norm bounds this group's conditional affinity by $e^{Cj/(2\sqrt\beta)}\kappa^j$. For the mixture, subadditivity of the square root and Cauchy cost at most $e^{n h_2(\delta)/2}$ where $h_2$ is binary entropy in nats. Choose $\delta<\theta/2$ small enough first, then $D_1$, then $\beta$ large. The resulting exponent is strictly negative. Integrating the disclosed variables by Cauchy and adding square roots of the exceptional masses proves (4). No disclosure of the middle transports to the product competitor was used.

Both row gauges act independently on the true pair. Lifting a product on gauge orbits by independent uniform orbit measures preserves affinity, giving the orbit claim. For bins, lift any binned product by independent Haar restricted to each bin. The log of the true row density oscillates by at most $C\beta Vd$ on each bin rectangle by telescoping the incident face products before integration. Hence binned affinity is at most $e^{C\beta Vd}$ times the lifted one. This gives the stated small-diameter version.

## 4. Decision and controls

In the stationary case (4) also implies $G_2\ge 2cV$. Against the product of the stationary marginals the likelihood ratio $p$ has second moment $H_2$, so $1\le(E\sqrt p)^{2/3}(E p^2)^{1/3}$. This microscopic lower does not extrapolate to period $B$. It rules out obtaining (3) by replacing each **adjacent complete row pair** with a cheap approximation in this norm. It makes no claim about a single thin spatial wall, signed contractions of a partition function alone, or a contraction after integrating a long middle interval.

For a two-state stationary transfer with nonconstant eigenvalue $e^{-E/m}$, $H_B=1+e^{-BE/m}$ irrespective of the two positive stationary masses. At fixed $E>0$ the absolute target holds with a suitable exponent. A hidden $E=L^{-2}$ keeps $H_B\to2$, even if its stationary mass vanishes arbitrarily fast. Exact opposite records of that factor have rank at most two and fail (2). Omitting it violates the reconstruction premise. In the massless Bose cube without the zero oscillator, the order $(L/\log L)^3$ modes with energy below $1/(C_*\log L)$ each contribute a fixed positive amount to $G_B$. Even (3) with the stated logarithmic rank allowance must fail for any valid reconstruction there.

**Next obligation.** Bound the ordinary signed approximation error of the *separated* two-window probability matrix, keeping both intervening Wilson bridges integrated before estimating. For the full edge use rank one and a positive inverse power of $L$. Retain the weaker rank allowance only with GA30's separate hypotheses. No interacting upper, total identification, vacuum proof or independent verification is claimed.

**Source and checks.** Main and open-PR searches for “Wilson affinity” and “Hellinger rank” returned no match. The branch comparisons are SH214, TM138, SR215 and PT215 above. For the rank comparison see Rahul Jain, Yaoyun Shi, Zhaohui Wei and Shengyu Zhang, [§1 and §5, Lemma 5.1](https://www.comp.nus.edu.sg/~rahul/allfiles/QStateGen.pdf#page=11). Their finite-dimensional pure-state overlap at Schmidt rank $r$ is the square root of the sum of the largest $r$ squared Schmidt coefficients, by truncation and the Frobenius lower bound. The affinity formula uses the rank-one case directly. Inequality (3) concerns ordinary rank of a signed approximation to probabilities, a different matrix from the amplitude. [Finite checks](adhesion216.py) test normalizations, geometry and adverse examples.
The first diagnostic exhausted its power-iteration budget on a nearly degenerate hidden sign. The two-row Gram norm is now evaluated by its quadratic formula. The finite controls include floating-point checks and do not certify uniform constants.
