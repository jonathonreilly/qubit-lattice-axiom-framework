# PER50. Stationary exchange and two lengths of projected circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period50. Same-family exploratory argument from [the round 49 handoff](sources49.md). The Wilson population bounds and the matched construction remain open. No empirical premise.

## 1. Test the visible invariant without a lower bound on every splitting

Keep [ZM49](zero49.md) and [PR49](reserve49.md). Ordinary isotropic four-dimensional pure Wilson SU(2), half trace, probability Haar, even spatial side $n$, stationary time first, dyadic $m=1/a_{\rm lat}\to\infty$, $n/m^2\to\infty$, $L=n/m$. Retain the positive [MC35 §4](matching35.md) trajectory and all its bridge and calibration hypotheses with the coupling unchanged. Use even $j$, $j/m\sim C_*\log L$, $0<C_*<\infty$. In stationary coordinates $\pi$ with the true Perron normalization put
$$
 S=P\Pi_0 R^{j/2},\quad K=S^2,\quad K_a=K^a,\quad
 B_a=\operatorname{Tr}K_a,\quad B=B_1.
$$
Subscripts here count **multiples** of $j$. The translation average $P$ and flat-neutral projector $\Pi_0$ are the same at every length. The strictly positive, symmetric projected kernels preserve probability and $0\le K\le I$ as an operator. The zero eigenvalues on the omitted subspace do not affect the traces.

Fix $0\le\gamma<4/3$ and write
$$
 \mathcal W=L^{4/3}/\log L,\qquad U=\mathcal W/L^\gamma .
$$
First suppose $B=O(L^\gamma)$. The following three conditions are equivalent.

1. At some positive integer lengths $a,b$ and $0<t\le1$, with $\log(a/t)=o(U)$, the **stationary** crossed score $Q_{ab}(t)$ below tends to zero. One may even allow the conditional averages below with a finite number of distinct or repeated auxiliary lengths $b$. No upper bound on those lengths is needed for sufficiency.
2. There exist integers $d\ge1$, $\log d=o(U)$, such that $\beta_d=\operatorname{TV}(\pi(dx)K_d(x,y)\pi(dy),\pi^2)\to0$.
3. For every fixed $c>0$, the largest variance among real slice functions $|f|\le1$ with $\langle f,(I-K)f\rangle\le e^{-cU}$ tends to zero, taking a supremum. This tests the entire bounded class, allowing the function to change with cutoff.

For the matched strongly continuous positive-energy local completion of ZM49 any of these suffices for vacuum simplicity and its relative contraction by $e^{-3\tau/C_*}$ for every fixed $\tau>0$ after **any** wait on the vacuum complement. They may be stronger than necessary on just the local completion. They permit an almost fixed eigenstate of arbitrarily small stationary weight.

### Common conditional expectation and coupling

Take two independent stationary segments $(X,Y),(D,V)$ with laws $K_a\,d\pi^2,K_b\,d\pi^2$, respectively. Define
$$
 W_{ab}=\frac{K_a(X,V)K_b(D,Y)}{K_a(X,Y)K_b(D,V)},\qquad
 Q_{ab}(t)=E(1-W_{ab}/t)_+ .                                      \tag{1}
$$
All four arc entries must be fully integrated. Each length occurs once above and below, and each endpoint once on either side. Thus unnormalized projected Haar arcs work without a Perron oracle. In particular, the second segment is independent of the first even if $a=b$. By symmetry the density ratio for interchanging $Y,V$ is $W_{ab}$. The common quantity before averaging is
$$
 E[W_{ab}\mid X,V]=K_a(X,V),\qquad E W_{ab}=1.                      \tag{2}
$$
Indeed $X,V$ are independent $\pi$ endpoints, the two conditional transition densities cancel, and the integral of $K_b(D,Y)$ against $\pi^2$ is one at every $b$.

Given $X,V$, take fresh independent conditional draws of $Y,D$ at the chosen lengths for each replication. Any convex average $\bar W$ of these ratios with common deterministic $a$ and with weights and auxiliary lengths $b_i$ fixed given $X,V$ has (2). Use $Q=E(1-\bar W/t)_+$, including the single draw. Conditional Jensen gives
$$
 q_t=\int(1-K_a(x,v)/t)_+\,d\pi^2\le Q.
$$
In fact, for every positive integer $r$,
$$
                \boxed{\quad \beta_{ar}\le(1-t)^r+2q_t .\quad}       \tag{3}
$$
Write $d_t(x)=\int(1-K_a(x,v)/t)_+\,d\pi(v)$. Couple two $K_a$ chains starting independently at stationarity, keeping coincident positions together. At distinct positions $x,y$ use their common transition density $\min(K_a(x,z),K_a(y,z))$ for a shared move, and the two residual laws otherwise. The common mass is at least $t(1-d_t(x)-d_t(y))$ by cutting both densities at $t$. The probability of remaining unequal at the next step is at most $1-t$ times the preceding probability plus $2tq_t$, since both marginal chains are stationary. Given the first starting point, the second chain still has stationary marginal at every step by its conditional transition. The coupling inequality averaged over the first start proves (3).

Use $r=\lceil (1+\log L)/t\rceil$ to prove 1 implies 2. Conversely take $a=b=d,t=1$ and a single replication. The score is the total variation between the original two-segment law and its endpoint exchange, bounded by $4\beta_d$ by comparison with $\pi^4$. Also 2 implies 3 since
$$
 \operatorname{Var}_\pi f\le 2\beta_d+d\langle f,(I-K)f\rangle
$$
by $1-z^d\le d(1-z)$ and the product test $f(x)f(y)$.

### Entropy and growing multiplicity

Suppose 2 fails. Then for some $c>0$, $N=\lfloor e^{cU}\rfloor$ and some $\epsilon>0$, $\beta_N\ge\epsilon$ on a subsequence. Otherwise diagonalize over $c=1,1/2,1/3,\ldots$. The distances decrease in the length by Markov contraction. For $r\ge1$ set $I_r=\int K_r\log K_r\,d\pi^2$. Jensen gives $I_1\le\log B_2\le\log B$. With $x,y$ distributed by $\pi K$, meaning $K(x,y)d\pi^2$, one has
$$
 D_r=I_r-I_{r+1}
 = E_{\pi K}\operatorname{KL}(K_r(y,\cdot)\,d\pi\;\Vert\;K_{r+1}(x,\cdot)\,d\pi) .
$$
Expand the logarithm and compose the kernels. Since $I_{N+1}\ge0$, choose $1\le r\le N$ with $D_r\le(\log B)/N$.

Write $h_x=\sqrt{K_r(x,\cdot)}$ as a unit vector of $L^2(\pi)$. Relative entropy dominates the squared distance of square roots by $-\log s\ge1-s$ applied to the root likelihood. Conditional least squares for $h_y$ given $x$ now gives $1-\|Kh\|_2^2\le D_r$, using the competitor $\sqrt{K_{r+1}(x,\cdot)}$. Consequently
$$
 E_{\pi K}\|h_x-h_y\|^2
     =2\langle h,(I-K)h\rangle
     \le2\langle h,(I-K^2)h\rangle\le2D_r .                         \tag{4}
$$
The middle step uses operator positivity. In contrast
$E_{\pi^2}\|h_x-h_y\|\ge\beta_r\ge\epsilon$ by the total variation bound by root distance (Cauchy on the difference of squares) and averaging the second row to $\pi$.

Round these rows with **one common** Gaussian hyperplane. For a countable orthonormal basis take independent standard normal coefficients and the sign $f(x)$ of their scalar series against $h_x$. The series converges in $L^2$ of the Gaussian law times $\pi$ by Parseval, with the prescribed pairwise Gaussian marginals almost everywhere by the same isometry. The rows are invariant on projected orbits so a representative of $f$ on the quotient suffices. At angle $\theta$ the disagreement chance is $\theta/\pi$ by rotation in their span, as in [Goemans–Williamson, Lemma 3.2][gw]. For chord $s$, $s/\pi\le\theta/\pi\le s/2$. Thus
$$
 E\operatorname{Var}_\pi f\ge2\epsilon/\pi,\qquad
 E\langle f,(I-K)f\rangle\le\sqrt{2D_r}.
$$
The probability of energy above $e^{-cU/3}$ tends to zero. Since variance is at most one there exists a bounded sign with variance at least $\epsilon/\pi$ and energy below this threshold for all late members of the subsequence. This contradicts 3. In particular no dimension factor from a search over possible slow vectors enters (4).

### The Wilson implication

Use [ZM49 (5)](zero49.md) through $d$ periods. Its sum of distinct positive excited levels is at most $B=O(L^\gamma)$, so one can enlarge its exponent strictly below $4/3$ to absorb a fixed constant. Its logarithmic interpolation price is at most $B(1+\log d)=o(\mathcal W)$ by the harmonic sum. One can replace $d$ by $\max(d,\lceil L^3\rceil)$ by monotonicity. Thus the returns of all bounded local predictions at this delay converge to the full limiting zero atom by the cited matching, [LW47](long47.md), [RR46](rows46.md) and [ZC46](zcritic46.md). The entire nonzero-momentum contribution tends to zero by ZM49 (1) since $Z_j\le8n^3 B$. The projected return differs from the squared stationary mean by at most $2\beta_d$ for each real unit-bounded prediction. Polarization, matching the constant and density identify the limiting atom as the stationary rank one. The positive-band exclusion of RR46 on this same completion gives
$$
 \|e^{-(w+\tau)\mathcal H}v\|\le e^{-3\tau/C_*}\|e^{-w\mathcal H}v\|,
 \qquad w\ge0,\quad\tau>0,\quad v\perp1 .
$$
The MC35 positive signal must survive in this very construction. No assertion about unmatched sectors or the normalization of vanishing vectors is used.

### Cost and an open bound on the actual arcs

One pair of independent stationary segments suffices for (1). Project a true stationary transition by independently randomizing its terminal slice over flat twists and spatial translations. This uses symmetry of $\pi$ and the commuting averages. A single random shift in a **ratio** would not evaluate the marginal. For $s$ conditional repetitions the common roots are two independent stationary slices, followed by $2s$ conditional segments of total length $j\sum_{i=1}^s(a+b_i)$ and at most $1+3s$ distinct projected entries. A direct projected entry averages over $8n^3$ raw actions of these symmetries. The hinge is bounded and 1-Lipschitz in $\log\bar W$, so uniform log-entry error $e$ changes it by at most $4e$. At fixed confidence, absolute tolerance $u$ costs $O(u^{-2})$ independent **outer** groups. No uniform second moment of a raw stationary ratio is assumed. Repetition can raise conditional acceptance on average, but repeating the very same draws within a group adds no information.

A concrete sufficient upper to try at $a=b=1$ is
$$
               E[(-\log W_{11})_+]=o(U).                           \tag{5}
$$
Take a threshold $t=e^{-u_L}$ with $u_L=o(U)$ dominating the mean, then use Markov's inequality. For the signed mean, if $P_K=\pi K$ then
$$
 E[-\log W_{11}]=2\big(\operatorname{KL}(P_K\Vert\pi^2)
                               +\operatorname{KL}(\pi^2\Vert P_K)\big).
$$
The negative part of $-\log W_{11}$ costs at most one by (2). The forward entropy is at most $\log B_2$. **The reverse entropy** or the weaker lower tail in (1) remains to be controlled. Even (5) can be stronger than the visible test if one extremely rare cell has a much smaller transition probability. The elementary Wilson endpoint comparison of [LT48 §5](lift48.md) pays order $\beta n^3$ and does not give (5).

### A shorter window allowing much larger heat

There is a separate sufficient test using (3) **without** polynomial heat. Suppose
$
 D=1+\log Z_{n/2}=o(\sqrt L),\qquad \log B=o(L^2),\qquad
 Q\to0,\qquad a(j/m)/t=o((L/D)^3).
$
Here $Q$ is from (1) or its conditional average, and $Z$ still denotes full heat at the indicated number of lattice steps. The two projected log-heat bounds can also be used at those exact lengths by $Z_i\le8n^3\operatorname{Tr}P\Pi_0R^i$ and $\log n=O(\log L)$. On the same matching this gives simplicity and the RR46 edge $1/C_*$. Compared with the local swap of [ZR46 §6](zero46.md), the score here takes the fully marginalized stationary slice kernels and requires no mark-dependent comparison.

Indeed let $T=j/m$ and choose $d$ a multiple of $aT$ such that
$
          L(D+\log L)+aT/t=o(d),\qquad d=o((L/D)^3).
$
This is possible since $D^3(D+\log L)=o(L^2)$, for example by rounding the geometric mean of the lower and upper scales upward. Then (3) with $r=d/(aT)$ controls the projected contribution. To handle the rest, use [ZM49 §1](zero49.md) with the length of its time average changed from $L^2$ to $d$. In the notation there keep $h$ unchanged and take $N=\lfloor md/h\rfloor$. The fraction of close pairs is $O(n/(hN)+1/N)=O(L/d)$, and the remaining pairs still cost $O(L^{-5})$ by ZM49 (3). In its convexity calculation the initial differences at $u,2u$ now cost $O(L/d+L^{-5})$ by the same Fourier tail. The secant extension costs at most $O(D+\log L)$ times this quantity, which vanishes. The final squared multiplier dominates $e^{-dx}$ by Jensen. This removes all nonzero momenta of bounded local returns at this delay. Now [ZC46 (1)](zcritic46.md) identifies the full limiting zero atom at $d$. The positive edge uses [RR46 (1)–(2)](rows46.md) at its exponent two since $\log Z_j\le\log B+O(\log L)$.

Alternatively take the **flat-neutral** transition $\Pi_0 R^{aj}$ throughout (1)–(3), keeping both heat hypotheses but allowing $D=o(L)$. Only $aT/t=o(d)$ and $d=o((L/D)^3)$ are then needed. Every bounded local prediction considered is already flat neutral, so this law has the full local return without the nonzero-momentum estimate. The actual lower tail and both thermal bounds are still open at the prescribed calibration.

## 2. A two-circle comparison allowing polynomial heat

Here do **not** assume the preceding polynomial bound. For a projected circle of period $aj$ use the opposite pair law $J_a=S^a(x,y)^2d\pi^2/B_a$, the square of a kernel **entry** after composition. On independent $J_a,J_b$ put
$$
 Z_{ab}=\frac{S^a(X,V)S^b(D,Y)}{S^a(X,Y)S^b(D,V)},\qquad
 c_{ab}=E\frac{2Z_{ab}}{1+Z_{ab}^2}
       =E Z_{ab}=\frac{B_{a+b}}{B_aB_b},\qquad E Z_{ab}^2=1.       \tag{6}
$$
Use the convention that $(X,Y),(D,V)$ are the two opposite pairs. Swapping $Y,V$ changes the density by $Z_{ab}^2$ and inverts the ratio. The bounded integrand is invariant, so symmetrizing gives its equality with the raw mean. Closing the four arcs gives the remaining identity. This extends [L25 §§1–2](lift25.md) to different lengths **between** circles. Each circle still has two equal halves, essential in view of its §5 control. The trace overlap also appears in [Ekert et al., (2)][swap]. Here (6) is an ordinary positive Wilson integral.

For $\alpha=C_*E_c>3$ of PR49 set $A_*=2\alpha-3$. At the unchanged positive crossing a sufficient test is that for some fixed $0<\nu<1/2$ and some possibly varying integer $h\ge1$ with $\log h=o(U)$,
$$
 \boxed{\quad (1-w)c_{hh}+w c_{1h}\ \ge\ \tfrac12-O(L^{-A_*}),
             \qquad w=\tfrac12+\nu L^{-\gamma}.\quad}              \tag{7}
$$
It implies $B=O(L^\gamma)$ and for the largest excited $z_2$ of $K$, with $\delta=1-z_2$, $s=B-1-z_2$,
$$
                   \delta\ \gtrsim\ \frac{\sqrt{\min(1,s)}}{h},
                   \qquad -\log\delta=o(U).                        \tag{8}
$$
In particular the error in (7) uses the original **short** calibration even if $h$ grows much faster than a polynomial.

Indeed $c_{hh}\le1$, $c_{1h}\le 1/B$, so $w/B\ge\nu L^{-\gamma}-O(L^{-A_*})$ gives the heat bound. Write $z_i$ for all the levels of $K$, $z_1=1$. With $s_a=\sum_{i\ge3}z_i^a$, $\delta_a=1-z_2^a$,
$$
 \tfrac12-c_{aa}
   \ge\frac{2s_a+s_a^2-\delta_a^2}{2 B_a^2}
   \ge \tfrac16\min(1,s_a)-\tfrac12\delta_a^2.
$$
Expand $B_a^2-2B_{2a}$ using $\sum_{i\ge3}z_i^{2a}\le z_2^a s_a$ and $1\le B_a\le2+s_a$. Also $2c_{1h}\le c_{11}+c_{hh}$ by the squared distance of the normalized spectra. Thus the left of (7) is at most $1/2+\delta_h^2/2-\min(1,s)/24$. By [PR49 (1)](reserve49.md) at two marks, $s\ge L^{-A_*+2\kappa}$ for a fixed $\kappa>0$, without bounded heat. Since $\delta_h\le h\delta$ this proves (8). Consequently the distinct-node price through infinity is at most $O(B(1+|\log\delta|))=o(\mathcal W)$ by splitting at $z=1/2$. Apply ZM49 at infinity with the same matching as in §1.

Conversely, if $B\le C L^\gamma$ with $C\ge1$ and $-\log\delta=o(U)$, take
$$
 h=1+\lceil(2\gamma+2)(\log L)/\delta\rceil .
$$
Then $B_h-1\le(B-1)z_2^{h-1}=O(L^{-\gamma-2})$, $c_{hh}\ge1/B_h^2$, $c_{1h}\ge1/(B B_h)$. With $\nu<1/(8C)$ this yields (7) with positive slack of order $L^{-\gamma}$. The existential form of this comparison therefore captures exactly that polynomial-heat and splitting regime on the stated calibration. It is not a derivation of those estimates.

For (7) choose the two lengths by the indicated mixture **before** producing fresh circles. This costs two projected pairs per bounded reading, at most $2n^3$ ordinary neutral proposals in expectation by [ZM49 §3](zero49.md), at periods up to $hj$. Estimating to tolerance $u$ uses $O(u^{-2})$ independent groups at fixed confidence. Uniform log-entry error $e$ costs at most $4e$ by the derivative of the hyperbolic secant. For §1 alone the simpler alternative $c_{1h}\gtrsim L^{-\gamma}$ already gives its heat hypothesis.

## 3. Long circles for the actual CP49 integral

This is a separate attempt at [PR49 §5](reserve49.md) in the interval $2\le B\le b$ for fixed $b$, for instance $b=7$. Two independent root pairs $(x,y),(u,v)$ have law $J_1$. The [CP49 (2)](period49.md) term with leg counts $l,k\ge0$ is
$$
 V_{lk}=\frac{S^{2l+1}(x,v)S^{2k+1}(u,y)}
                {B^{l+k}S(x,y)S(u,v)} .
$$
The following estimator of $2^{l+k}V_{lk}$ uses **at most two** fresh auxiliary circles per conditional replication. Its second moment including the roots is at most 16, independently of the two lengths. Constants needed below can themselves be priced without a Perron oracle.

Let $L_i$ denote the fully marginalized projected Haar arc of duration $ij/2$. Algebraically it has form $L_i(x,y)=d_i\phi(x)\phi(y)S^i(x,y)$ with arbitrary positive scalar $d_i$ and common Perron vector $\phi$ (stationary density $\phi^2$ in Haar coordinates). For $l\ge1$ put $i=2l-1$ and
$$
 H_l=E_{J_i}[L_1(A,D)/L_i(A,D)],\qquad
 G_l(x,v)=\frac{L_1(x,A)L_1(D,v)}{H_l L_i(A,D)},\quad (A,D)\sim J_i.
$$
Use $G_0=L_1$. Set $\mu_0=\mu_1=1$ and
$\mu_l=\prod_{a=1}^{l-1}c_{1a}=B_l/B^l$ for $l\ge2$. Use independent leg draws, including at equal lengths, and form
$$
       Z=2^{l+k}\mu_l\mu_k
                  \frac{G_l(x,v)G_k(u,y)}{L_1(x,y)L_1(u,v)}.         \tag{9}
$$
The scalar in $H_l$ transforms by $d_1/d_i$ and the endpoint factors cancel inside its expectation. Hence $G_l$ transforms by $d_1\phi(x)\phi(v)$ and $Z$ is unchanged. Work in stationary coordinates $L_i=S^i$. Then $H_l=B_l/B_i$ by composing the two powers, and
$$
 E[G_l(x,v)]=S^{2l+1}(x,v)/B_l,\quad
 \int E[G_l(x,v)^2]\,d\pi(x)d\pi(v)=B^2 B_i/B_l^2 \qquad(l>0).
$$
One factor of $S^i$ cancels for the mean, both for the second moment, leaving two independent squared short arcs. For $l=0$ the integrated second moment is $B$. Cancelling the root densities in (9) gives
$$
 E[Z\mid x,y,u,v]=2^{l+k} V_{lk},\qquad
 E Z^2=\prod_{\substack{a\text{ in the two legs}\\a>0}}
              \frac{4^a B_{2a-1}}{B^{2a-1}}\le 16.                 \tag{10}
$$
Count the legs with multiplicity. Each factor is at most $4^a B^{2-2a}\le4$. For the same conditional target at fixed roots, the raw short-circle estimator had **unconditional** second moment $4^{l+k}$. Neither estimate bounds the conditional second moment uniformly in the roots.

For the full split score capped at $M\ge1$ there are $N_M=(M+1)(M+2)/2$ ordered splits. Each had exactly $(l+k)!$ orderings before sharing as in CP49. Choose a split uniformly, draw (9), and multiply by $2N_M$. Average $r$ independent such replications given the roots before clipping at one. At exact normalizations concavity biases acceptance downwards, and the unconditional bias is at most $8N_M/\sqrt r$ by (10) and Cauchy. This conservative comparison works at any cap. The cost per conditional replication in additional periods is at most $2Mj$ in total length. This approach trades access to longer circles for fewer draws.

The relative second moment of the raw $H_l$ reading is $B B_{2l-1}/B_l^2\le b^2$. Also $c_{1a}\ge b^{-2}$. With independent calibration draws, uniform log errors $u$ for all $H_l$ and $u/M$ for each $c_{1a}$, $0<u<1/4$, cost $O(b^2 M^3 u^{-2}\log(M+1))$ projected pairs at fixed confidence. Indeed use relative Chebyshev (for the bounded $c$ use variance at most its mean) with relative tolerances half the log tolerances, followed by independent batch medians and a union bound. The resulting log error of (9) is at most $4u$, hence so is the absolute change after averaging and clipping. The same table can be used on all independent outer groups on this event. Uniform log-entry errors $e$ perturb the score by $O((M+1)e)$ since each bounded $c$ reading changes by at most $4e$ in log, each $H_l$ reading by at most $2e$, and positive averages preserve the bounds. This presupposes the correct sampling law.

Use $O(u^{-2})$ independent outer groups and $r=O(N_M^2/u^2)$ with large enough constants for total $O(u)$ accuracy at fixed confidence. Multiply the projected pair count by at most $n^3$ for expected ordinary neutral proposals per pair. At $B-2\ge L^{-A_*}$ and $B\le7$, the omitted mean is at most $(2/B)\sum_{q>M}(q+1)(2/B)^q$ by CP49, so $M$ of order $L^{A_*}\log L$ with large enough coefficient suffices at tolerance $L^{-A_*}$. Below that range PR49 (2) already applies. None of these oracle counts price generating one genuine circle, drawing a stationary segment or computing one integrated arc. Neither the required upper on the defect nor the exclusion of large heat follows from (10).

## 4. Attempts to break the tests

* **Massless and zero sector.** Deleting the spatial zero oscillator of the free massless gas still leaves the opposite-momentum pairs of ZM49 §3. Their independent paired occupations give $\log B\gtrsim(L/\log L)^3$. Even a cold probe $c_{hh}$ close to one cannot save (7) since $c_{1h}\le1/B$. A check on stationary exchange alone would miss this heat requirement.
* **Gapped gas.** On $3L^3$ independent fair bits in the tested sector (take integer $L$, trivial translation and flat actions) let the excited ratio at $j$ be $L^{-3}$. Then $B\to e^3>7$ and $B_2\to1$. With $h=2,\gamma=0,\nu=1/100$, the left of (7) tends to $0.49+0.51e^{-3}>1/2$. Also $2\beta_1\le\sqrt{B_2-1}$ by Cauchy. These are comparison semigroups with positive subdivisions.
* **A uniform spatial sign.** Tensor that gas with a stationary two-state sign of masses $(1-\eta,\eta)$ and multiplier $z=\exp[-(j/m)e^{-L^2}]$ on the centered state. This is a genuinely zero-momentum factor even at tiny $\eta>0$. It multiplies $B_a$ by $1+z^a$ and $c_{ab}$ by $(1+z^{a+b})/((1+z^a)(1+z^b))$, independent of $\eta$. For any admissible $h$, $z^h\to1$, so (7) fails. On the sign alone $\beta_d=2\eta(1-\eta)z^d$. At $\eta\to0$ the full stationary test passes by the product TV bound at $d=1$, whereas at fixed $0<\eta<1$ it fails even on every allowed window. With $\eta=1/L$ the reverse entropy at one period still grows at least on the order of $L$ by the two off-diagonal entries. Taking $\eta=1/\log L$ instead makes it larger than $\mathcal W$, yet the stationary test passes. Thus (5) can lose a decisive amount. A different control uses $k\to\infty$ equiprobable labels with transition $zI+(1-z)P_1$ and $k=O(L^\gamma)$ for $\gamma>0$. Each individual normalized centered singleton has vanishing $L^1$ norm. A balanced union gives a visible bounded witness, as required in §1.
* **Wrong replication.** On a fair sign with off-diagonal transition probability $\varepsilon$, the stationary event of two reversed off-diagonal transitions has probability $\varepsilon^2/2$ and $W_{11}=((1-\varepsilon)/\varepsilon)^2$. Its second moment diverges as $\varepsilon\downarrow0$. Setting $(D,V)=(X,Y)$ in (1) at $a=b$ gives ratio one identically. The circle identity $E Z_{ab}^2=1$ is a different calculation.

[Diagnostic](per50.py) · [output](PER50.txt). Run Python 3 on the script and compare stdout to the log. It enumerates a nonuniform product chain, including pointwise conditional means, unequal periods, artificial raw arc scales and (10). The initial attempt to pass (7) in this finite example at multiplier three failed (about 0.4164). The same example at multiplier five gives about 0.5510. Both are kept. The entropy and angle calculation uses floating point. The remaining equalities use rational arithmetic with rounded display. No Wilson simulation or verification of the limits.

## Sources and scope

Used the [saved separate readings](reading-alpoge.md), [CP49 sources](period49.md#sources-and-scope), [VS47](visible47.md) and [round 49 prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md). Default-branch searches for “replica Wilson transfer” and “Yang Mills exchange cycle purity” returned no files. Open PR searches for “Wilson transfer” and “mass gap” gave no new input to these calculations. Targeted literature searches on mixed swaps and randomized signs located the two cited proof steps. The arithmetical motivation is separate from the [OpenAI reading](reading-openai.md).

Levent Alpöge’s [original outline with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4 and p. 4 items 7–16, distinguishes the length of iterated theta lifts, the price and divisibility of each, a period independent of the character, and subsequent averaging. Its account is qualified by the author. In (2) independence of the result from the auxiliary length is proved before averaging. In (9)–(10) the price of each inserted arc is computed in both moments. There is no Wilson divisibility step.

For the separate December Alpöge–Anonymous–Claude work see the [MIT distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read the **unofficial Deicyde mirror** at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. [M29208 lines 18–55][shares] distinguishes normalized prime shares and the truncated and displaced comparison from its full version. [M48539 lines 13–64][fiber] uses the exact total and restricting subgroup, including the denominator from the inertia degree. [M62381 lines 47–112, 121–178][scale] rounds a square-root scale, keeps both sides of the displaced interval and absorbs the logarithmic losses. [M98999 lines 46–129][cut] charges the omitted tail and the change of scale separately. Here the split count, conditional normalization and omitted tail have their own explicit prices. No arithmetic assertion, archive comparison, local Lean replay or independent check enters.

[gw]: https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf
[swap]: https://arxiv.org/pdf/quant-ph/0203016#page=2
[shares]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L55
[fiber]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48539.lean#L13-L64
[scale]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L47-L178
[cut]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L46-L129
