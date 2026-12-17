# TH44. An area exponent forced by the projected collision

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta44. Same-family exploratory argument. Uses [LC43 §§1,5](liftcheck43.md) with the all-positive twist sum. The result is conditional, including on the chosen Wilson dynamics. No numerical phase identification or arithmetic result enters.

## 1. Claim and the common period

Use isotropic pure Wilson SU(2) in four dimensions, half trace, probability Haar and finite $\beta>0$. On a periodic rectangular torus write $W$ for its ordinary partition function, $W_F$ for the same integral with the twists indexed by the subset $F$ of the six pairs of axes. An $ij$ twist negates the trace in the action on all $ij$ plaquettes with one fixed $i,j$ coordinate pair. Write
$$
 q_{ij}=W_{\{ij\}}/W,\qquad
 W^+=\tfrac18\sum_F W_F,\qquad M^+_t(B)=W^+(t;B)/\lambda_B^t ,
$$
where $\lambda_B$ is the **ordinary** Perron top on the three-dimensional box $B$. Keep $\beta$ fixed throughout all changes of lengths. Suppose $s\ge16$ is divisible by eight and
$$
 d_s=2\log M^+_{s/2}(s^3)-\log M^+_s(s^3)\le1/4096 .              \tag{1}
$$
For example [LC43 (8)](liftcheck43.md) gives (1) from the ordinary neutral excess at $s/4$ at most $10^{-5}$ and the seven ordinary charged traces at $s$ each at least $1-10^{-18}$. On the [CS43 §2](seed43.md) window at fixed $s/m\to r>0$ with $\liminf\beta_m/m>0$, the seven lower bounds follow eventually given [AT43](thin43.md). The neutral hypothesis is open.

There are absolute $A,c>0$ such that at **every** even $n\ge A^2s$,
$$
 q_{ij}(n,n,n,n)\le e^{-c(n/s)^2},\qquad
 0\le E_e=-\log(\lambda_{n,e}/\lambda_{n^3})
      \le s^{-1} e^{-c(n/s)^2}.                                  \tag{2}
$$
Here $\lambda_{n,e}$ is the top in ordinary flat electric character $e\in\mathbb F_2^3$ on $n^3$. Each top is simple in its sector. For each character the remaining eigenvalues divided by $\lambda_{n^3}$ have sum of $t$-th powers at most $e^{-\kappa t/s}$ for all integer $t\ge n/2$, $\kappa=(\log 2)/8$. The ordinary neutral vacuum is simple and the stronger neutral bound of LC43 still applies. At fixed $\beta,s$, even one sequence with $n\to\infty$ and $-\log q_{ij}=o(n^2)$ would therefore **exclude (1)**. The exponent controls the ratio itself. It gives a lower bound on the vortex free energy.

The mechanism is to retain one flux label on one common torus while interchanging four transfer directions. Two transverse length doublings give multiplicity four by positive powers. In the two incident directions electric character differences replace powers of signed sums. Their cost includes every excited level. To make that error small enough, first keep *both* incident lengths quadratic in the transverse length. At a prescribed cube size stop the iteration at a square-root transverse scale and complete the transverse powers alone.

**Premise check.** On any rectangle,
$$
 0<W_F\le W_{\{ij\}}\le W\quad(ij\in F).
$$
Delete all twists incident to either of the other two axes in succession. With tangential signs held fixed, each deletion removes a commuting orthogonal flat flip in a positive trace. This uses closed plaquette signs and the same transfer normalization in every orientation. The positive sum $W^+$ reads as the sum of **neutral** projected traces in eight magnetic backgrounds. This follows by Fourier averaging over the incident signs with the factor $1/8$, leaving the magnetic sum unaveraged. It lies between $W/8$ and $8W$, so its Perron root agrees with the ordinary one. Keeping just the ordinary neutral trace would invalidate the four-axis secants. The secants in LC43 (4), doubling in (5) and interpolation in (8) give the indicated constants. In particular $2[10^{-10}+56(1+10^{-5})^{2/3}(10^{-20}+10^{-18})^{1/3}]<1/4096$. No gap was identified in these finite steps. We need neither the skew extension nor a change of basis of the mixed signs.

## 2. Rectangles and the cost of changing direction

Fix $u=2^k s$, $k$ a nonnegative integer, $w=u/s$ sufficiently large. On any three even sides $b_j\in[u,64u w^3]$, we have
$$
 \log M^+_{u/2}(B)
 \le d_u\prod_{j=1}^3(2 b_j/u-1),\qquad d_u\le 2^{-w}/2048 .        \tag{3}
$$
Indeed the proof of LC43 (4) extends one spatial period at a time, multiplying its accumulated pressure difference plus $d_u/u^4$ by at most $2-u/b_j$. Extending time to infinity costs a factor two. The one-short-side pressure is bounded by its value at $u/2,u,u,u$ by monotonicity. Subtract the infinite-time pressure and multiply by $(u/2)\prod b_j$ to obtain (3). For doubling the excess at $u/2$ on side $2u$ is at most $e^{27d_u}-1\le28d_u$. Squaring only the nonvacuum weights bounds $d_{2u}\le2048d_u^2$. The stated starting threshold gives the second inequality by induction. Hence $M^+_{u/2}(B)-1\le\epsilon:=e^{-2\kappa w}$ for all large $w$, uniformly over these boxes. Polynomial aspect losses are paid here only.

Write $H_e(t)=\operatorname{Tr}\Pi_e(T_0/\lambda_B)^t$ and $M_t=\sum_e H_e(t)$. For $t\ge u/2$, $H_e(t)\le H_0(t)\le1+\epsilon$ by electric Fourier inversion with nonnegative twist integrals. Thus $1\le M_t\le16$. In any four-box in the indicated window each elementary twist costs $q_{ij}\le8\epsilon$. Indeed in a transverse cut the unprojected magnetic trace is at most eight times its magnetic neutral trace. The latter is part of $M^+-1$ after normalization, and $W/\lambda_B^t\ge1$. This argument needs **both** transverse sides and the actual magnetic terms in the common period.

Apply the elementary twist bound also with time $u$ and the same $B$. Electric Fourier inversion yields $H_0(u)-H_e(u)\le128\epsilon$, since each of at most four nonzero terms has coefficient $1/4$, each twist ratio is at most $8\epsilon$ by deletion, and $M_u\le16$. Let $r_e$ denote the largest ordinary normalized eigenvalue in this character. Then
$$
 r_e^{u/2}\ge H_e(u)/H_e(u/2)\ge1-129\epsilon,\qquad
 H_e(u/2)-r_e^{u/2}\le130\epsilon .
$$
In particular the top is simple. Power the remaining positive weights to get, uniformly for $t\ge u/2$,
$$
 0\le H_e(t)-r_e^t\le(130\epsilon)^{2t/u}\le e^{-2\kappa t/s}.       \tag{4}
$$
For an arbitrary even cube of side $n\ge A^2s$ use the largest such $u\le n$ in (4). This already gives the stated tail. No separation between different characters was assumed.

Fix $ij$ and let just one length $t\ge u$ grow to $pt$, $p\ge1$ real with integral final length. Keep every length even and inside the window. Use $q(t)$ for the ratio. Two distinct rules apply.

* In a transverse direction the numerator is an unprojected positive magnetic trace. Therefore
$$
 q(pt)\le (16q(t))^p.                                              \tag{5}
$$
Divide both traces by the corresponding powers of the *same ordinary* $\lambda_B$, use the sum of powers bound on the numerator and the lower bound one on the new denominator.
* In an incident direction, say $i$, let $f=e+\mathbf e_j$, where the paired character differs only in the bit testing $j$. Then
$$
 |H_e(t)-H_f(t)|\le M_t q(t)\le16q(t).
$$
Indeed in the electric Fourier difference the surviving four twists all contain $ij$ and their absolute coefficients are $1/4$. Use deletion **before** any powering. By (4), the same difference of the top powers costs at most $16q(t)+2e^{-2\kappa t/s}$. The power map of exponent $p$ on $[0,1]$ is $p$-Lipschitz. Restore the two tails at $pt$, sum the four paired differences and use $M_{pt}\ge1$. Thus
$$
 q(pt)\le80p\,[q(t)+e^{-2\kappa t/s}].                              \tag{6}
$$
Even a rare sector with small visible overlap must be charged in (4). Applying (6) repeatedly at $t\asymp u$ would put a linear exponent in the additive error and lose the area estimate.

## 3. Iterating the same twist and reaching a prescribed cube

Increase a dyadic constant $A$ as needed below. At $u=2^jAs$, $j\ge0$, set $X=u^2/s$ and write $Q_j=q_{12}(X,X,u,u)$ in axis order $1,2,3,4$. First double the two transverse lengths and then quadruple the two incident lengths. All intermediate sides fit the window at $u$. Equations (5) and (6) imply
$$
 Q_{j+1}\le C(Q_j^4+e^{-2\kappa w^2}),\qquad
 C=2\cdot320^2\cdot16^6.
$$
The initial value is at most $8e^{-2\kappa A}$. Put $b=\kappa/(2A)$ and $L=\log(2C)$. Then
$$
 -\log Q_j\ge b w^2+L.
$$
At $j=0$ this holds for large $A$. In the induction the lower estimate is $\min(4bw^2+4L,2\kappa w^2)-L$, at least $4bw^2+L$. The constant reserve prevents a cost at each doubling from reducing the exponent to an almost-area bound.

Given $n\ge A^2s$ even, choose the largest $u=2^jAs\le\sqrt{ns}$. Thus $X\le n<4X$. Let $T$ be either $n$ or the least even integer at least $n^2/s$. Grow the two incident sides to $T,n$ with transverse sides still $u,u$. The larger factor is at most $18w^2$, and $T\le64u w^3$. Twice applying (6) bounds the new ratio by $C'(1+w)^2e^{-bw^2}\le e^{-bw^2/2}$ with $C'$ absolute. The latter holds by increasing $A$ once, since $bw^2\ge\kappa w/2$. Now grow each transverse length to $n$ by (5) with $p=n/u$. Each step spends $\log16$ inside the power. Consequently
$$
 -\log q_{12}(T,n,n,n)\ge p^2(bw^2/2-2\log16)
                   \ge (b/4)(n/s)^2.                              \tag{7}
$$
This last use of the two transverse powers allows the incident sides to stop at the desired lengths. No shortening inequality for a signed trace is needed.

For $T\ge n^2/s$ as chosen above, every nonzero electric twist on that rectangle is bounded by (7) by symmetry and deletion. Inverting again gives $H_e(T)\ge1-16e^{-(b/4)(n/s)^2}$. Use (4) on the actual spatial cube $n^3$ to remove the entire excited tail. Then $r_e^T\ge1-17e^{-(b/4)(n/s)^2}$, and $-\log(1-x)\le2x$ for $0\le x\le1/2$ gives (2), for example with $c=b/8$ after a final enlargement of $A$. All choices of $A$ can be made simultaneously.

The inference applies at a single finite coupling passing (1), with no upper limit on how large a comparison box may become. On $a\downarrow0$, $as\to r>0$, $an\to\infty$, the neutral bound of LC43 would imply an edge $2\log(2)/r$ on a nontrivial strongly continuous **total matched** centered local neutral space with positive-time Gram convergence. Equation (2) would forbid such an edge on the full cutoff complement, even with arbitrarily long waits, since each charged top is an actual eigenvector. Contractible local marks miss those characters. No matched charged direction or nontrivial continuum is proved here.

## 4. A conditional test on ordinary Wilson endpoints

There is an equivalent test of the area consequence using no magnetic samples. On the ordinary $n^4$ torus choose one time axis and write $A(x,y)$ for the fully integrated positive half-circle kernel at $n/2$. Opposite endpoints have density $A(x,y)^2/W$ against product link Haar. Keep $x$ and the orbit of $y$ under the eight spatial flat flips $S_a$. In any representative the conditional assignment probabilities are
$$
 p_a=\frac{A(x,S_a y)^2}{\sum_b A(x,S_b y)^2}.
$$
Changing representative permutes the labels. This finite group acts freely on link configurations, before quotient by gauge. For each nonzero electric twist $g$ (possibly several incident edges) its partition ratio $q_g$ satisfies
$$
 q_g=\mathbb E\sum_a\sqrt{p_a p_{a+g}},\qquad
 D:=\sum_{g\ne0}q_g=\mathbb E\left[(\sum_a\sqrt{p_a})^2-1\right].    \tag{8}
$$
Integrating the orbit sum replaces the density by its orbit average and gives the positive trace with closure $S_g$. This is a common period even after conditioning. Put $h=\mathbb E(1-\max p_a)$, the best average error for recovering the actual representative. For the maximizing bit string $a_*$, $\sqrt{p_{a_*}p_b}\ge p_b$, while $\sum_{b\ne a_*}\sqrt{p_b}\le\sqrt{7(1-p_{a_*})}$. Thus
$$
 2h\le D\le 2\sqrt{7h}+7h,\qquad
 h\le (7/2)e^{-c(n/s)^2}\quad\text{under (1)}.                      \tag{9}
$$
A subarea lower bound on $h$ at fixed passing coupling would contradict (1). This means conditioning on just the stated data. Observing fewer links could increase the optimal error and would not yield that contradiction. The raw Wilson action comparison gives only $q_g\ge e^{-2\beta n^2}$ for a single twist by counting its plaquettes, hence an area order lower bound on $h$, compatible with (9).

Each single $g$ read in (8), or $1-\max p_a$, lies in $[0,1]$. If its mean is at least $\rho$, $\lceil1/(\eta\alpha^2\rho)\rceil$ independent ordinary circles suffice for relative error $\alpha$ and failure probability $\eta$ by the variance bound and Chebyshev. This can cost exponentially many samples in the area. An absolute per-read error $\xi$ adds at most $\xi$ to the mean error. Squaring a mean needs fresh independent circles, while two draws of the hidden label from the same orbit estimate the conditional collision. Taking $k$ fresh copies of an assignment problem gives product posterior and success $(1-h)^k$, by factorization. Reusing the orbit leaves the variance of its conditional mean. No efficient sampling or exact implementation of the marginalized kernel is assumed.

**Controls.** A neutral oscillator with one-particle energy $E$ has heat $(1-e^{-tE})^{-1}$. Its contribution to the collision deficit is $\log[(1+e^{-sE/2})/(1-e^{-sE/2})]$, small at large $sE$ and too large in (1) at $sE=2\pi$. An independent nearly frozen neutral bit contributes almost $\log2$ regardless of its stationary probability, even if that probability tends to zero. It cancels out of every ratio in (8). Thus (9) alone cannot certify a small neutral seed. For a finite algebraic example use three independent symmetric charged bits with correlation $r$ over the full period. Each generator has $q_g=(1-r)/(1+r)$ and optimal error for one hidden bit $(1-\sqrt r)^2/[2(1+r)]$, so the square-root loss in the upper bound for $D$ is real. This is a check of the conditioned test, without a realization of four-axis Wilson pressures. A diagonal split $H_+=1+z^t$, $H_-=r^t+v^t$ also shows why a small *signed* difference alone does not permit longitudinal powering. Choose $r^t=v^t=1/2$, $z^t$ arbitrarily small. At $2t$ the difference approaches $1/2$. These are spectral numbers only and violate the tail hypotheses. [Finite diagnostics](theta44.py) test these identities, the coefficient constants and the anisotropic iteration.

## 5. Attribution and unresolved steps

The [November outline by Levent Alpöge with Claude](https://alpo.ge/remark.pdf), p. 1, p. 3 n. 4, p. 4 items 8–10, 12 and 14–16, proposes a chain of theta lifts, separate norm and divisibility prices, an invariant Bessel period and averaging across characters. On Wilson the counterpart attempted here is a chain of the two positive transverse powers with identical flux on one period. To pay the two remaining character errors requires genuine spectral purification in (4). The square-root stopping length is fixed by the exponents in (5)–(6). The proof supplies no automorphic lift or divisibility structure.

For the distinct December Alpöge–Anonymous–Claude project see the [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland’s project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and [prior reading](reading-alpoge.md). I inspected selected Lean passages via the [unofficial mirror at e4d4ff2](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Under that directory M40988.lean lines 12–28 defines the integrated profile and displaced differences, M29208 lines 18–39 the normalized shares and two comparison targets, M56340 lines 17–36 the square-scale bound w621260 with simultaneous arithmetic inputs. M71675 lines 18–48 requires both rational approximation and arithmetic control. M62381 lines 21–35, 97–121, 132–177 spends strict exponent slack to round and absorb logarithms. M94366 lines 10–45 keeps the displaced term unchanged and cancels it before bounding the difference, using nonnegative shares at most one. Here we must pair the electric traces *before* changing lengths and pay a separate error for each tail. No archive identity comparison, Lean replay or arithmetic inference. The [OpenAI tensor project](reading-openai.md) is a separate source line.

For the physical alternatives compare T. G. Kovács and E. T. Tomboulis, [Computation of the vortex free energy in SU(2) gauge theory](https://arxiv.org/pdf/hep-lat/0002004), pp. 4–5, cases (a)–(c) and (3)–(4), and Jeff Greensite, [The Confinement Problem in Lattice Gauge Theory](https://arxiv.org/pdf/hep-lat/0301023), §3.4 (46)–(49). Their Wilson loop comparison is an **upper** bound. It does not infer a perimeter lower bound on ordinary Wilson loops from (2). No phase classification, constrained action or measurement enters. Main and open-PR searches for “vortex free energy”, “magnetic twist” and “neutral heat” returned no direct matches, supplementing the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round44.md). Literature searches targeted nonabelian magnetic twist bounds and vortex free energy. Limited searches, no priority claim.

Next obtain an ordinary-action vortex cost $o(n^2)$ at fixed $\beta$ on a subsequence, for example via a subarea lower bound on the actual endpoint assignment error in (9). This would exclude a passing seed there even if its charged witnesses were known only at side $s$. No such bound, actual seed, or proof of total positive-time matching was obtained. Failure of this sufficient seed would leave the local gap problem open.
