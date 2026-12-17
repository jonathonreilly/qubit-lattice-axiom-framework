# CV51. Recovering a plane displacement from squared high differences

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic51, same-family exploratory argument. Use [JD50](diagonal50.md) at the [round 50 record](sources50.md) with its arbitrarily fixed positive grid ratio bounds. The improvement here conditional on a stronger **high difference** estimate is to remove the single-step clipping obstruction in [QV50](variation50.md). The displacement probability and high-difference moment concern the same Wilson field. An auxiliary reversible chain below is a change of measure whose entropy is charged.

## 1. Interface and small increments

Take ordinary pure isotropic Wilson SU(2), half trace, probability Haar, $\beta>0$, periods $(2n,2n,p,2n)$ in $(0,x,y,z)$, $n,p$ even, $2d+2<p<n$. Write $Q$ for this law, $R$ for the true Perron-normalized time transfer in stationary coordinates on $(2n,p,2n)$, $\pi$ for the stationary row, $Z_s=\operatorname{Tr}R^s$, $D=Z_n^2/Z_{2n}\ge Z_n\ge1$. Let $m,L=n/m\to\infty$, $d$ positive even, $d\asymp m$, $h=8d$, $U=U_0^h$. Use the JD50 plane mean $G$ of a real gauge-invariant reading bounded by one supported in $[0,d]\times[-d,d]^3$, with pitch $h$, $r\asymp L$ anchors per direction in $x,z$ and $rh\le n/4$. Let $g$ be the even part of $G$ under time reflection about $d/2$. For fixed integer $a\ge2$, put
$$
 M_0=\lfloor n/(4h)\rfloor,\quad
 Y=\sum_{i=0}^{M_0-1}|(1-U)^a U^i g|^2,\qquad K=L^{3/5}.
$$
The input supplied for $a=32$ by [FP51 (4)](four51.md) is
$$
 E_Q Y^v\le D\,[C/L+C v^4/L^3]^v \qquad (v=1,2,\ldots).            \tag{1}
$$
Then for all even $0\le s\le n/4$, $0<\eta\le2$,
$$
 Q(|G-U_0^sG|\ge\eta)\le C D^C L^C
       \exp[-c\min(\eta^2L,\eta K)].                                 \tag{2}
$$
In particular the exponential moment of this absolute difference at $0\le\lambda\le c'K$ is at most $C D^C L^C\exp(C\lambda^2/L)$, by integration and completing the square. The quadratic cost matters on composing many intervals.

As in JD50 §3 it suffices to bound $|\sum_{i=0}^{k-1} x_i|$ where $x_i=U^i(1-U)g$, $1\le k\le M_0$. The even residual step in $[h,2h)$ and the two odd endpoints have tail $CD e^{-cL\eta}$ by [PC47 (4)](rpcritic47.md). For $0<s<h$ compare both endpoints to the reading at $2h$. Fixed fractions in the threshold change only constants.

Set $T=c_0\min(\eta L,K)$, $u_0=1/T$, $B=\eta T$, ignoring bounded $B$ by enlarging the constant. For every sufficiently small fixed $\epsilon>0$, first taking $c_0$ small enough gives
$$
 Q(Y>\epsilon\eta/T)\le D e^{-cB}.                                  \tag{3}
$$
Indeed $T/(L\eta)\le c_0$ and $B^4 T/(\eta L^3)=\eta^3 T^5/L^3\le8c_0^5$. Use (1) at $\lfloor B\rfloor$. Every fixed translate obeys the same bound.

We use two deterministic facts. For a real list $x$, $J=\operatorname{clip}_{[-u,u]}x$, $\Delta$ forward difference, sums using only available entries, and arbitrary $\delta>0$,
$$
 \sum_i(J_i-J_{i+2})^2\le\delta\sum_i J_i^2+C_{a,\delta}\sum_i|\Delta^{a-1} x_i|^2
                         +C_{a,\delta} u^2.                         \tag{4}
$$
Let $\phi$ be odd, zero on $[0,5/4]$, one on $[2,\infty)$ and linear between on the positive axis. Then
$$
 \sum_i|\Delta\phi(x_i/u)|^2\le\delta\#\{|x_i|\ge u\}
           +C_{a,\delta}u^{-2}\sum_i |\Delta^{a-1}x_i|^2+C_{a,\delta}. \tag{5}
$$
To prove both, take $u=1$ by scaling. On consecutive blocks of fixed large size $l$, approximate $x$ by the polynomial $P$ of degree $\le a-2$ interpolating its first $a-1$ entries. Squared maximum error costs $C_{a,l}\sum|\Delta^{a-1}x|^2$ there by the finite difference recursion. A polynomial on $l$ equally spaced points has at least $c_a l$ values of magnitude $\ge .95$ times its grid maximum, for all large $l$. Rescale to $[0,1]$ and bound the derivative by $C_a$ times that maximum via interpolation at $a-1$ well-spaced grid points. Thus the squared maximum of the clipped polynomial costs $C_a/l$ times its squared sum. Its total variation costs $C_a$ times its maximum absolute value by the bounded number of monotone intervals. These bounds, Lipschitz continuity and the maximum error estimate prove (4) inside each block, including endpoints charged separately at their squared clipped maxima for edges crossing cuts. For (5), if a block has any nonzero transformed value and the error is below $1/16$, at least $c_a l$ entries have $|x|\ge1$. The transformed polynomial has bounded total variation, and larger errors pay for the entire block. Count crossing edges at the two endpoint squares as above. Take $l$ large depending on $a,\delta$ and pay a bounded amount for the final incomplete block.

Apply [QV50 (2)–(3)](variation50.md) **before** imposing no clipping, at $J_i=\operatorname{clip}_{[-u_0,u_0]}x_i$. Its four reflected classes give
$$
 \sum_i J_i^2\le C\left[(1+b)u_0^2+\sum_i(J_i-J_{i+2})^2\right]
$$
except with probability $4D e^{-b}$ for $b\ge1$. Use (4) with small $\delta$ and absorb. By (3) and $b=c_1 B$ with small $c_1$, outside probability $CD e^{-cB}$ we have
$$
                \sum_i J_i^2\le \epsilon_1\eta/T                     \tag{6}
$$
for any prescribed sufficiently small $\epsilon_1>0$, with $B$ sufficiently large and constants chosen accordingly. The signed two classes of QV50 (1),(4) at parameter $T/100$ on these **clipped** increments then bound $|\sum J_i|$ by $\eta/2$ at the same tail scale. In fact QV50 (1) alone extends to arbitrary bounded odd tilts $t$ by pointwise domination by the corresponding tilt clipped at $\pm1/100$, since $e^{t-64t^2}$ decreases on each exterior ray away from zero. This observation does not extend the paired tilt QV50 (2).

## 2. The charge for many large increments

If the sum of the discarded magnitudes reaches $\eta/2$, some parity of indices carries $\sum_{|x_i|\ge u_0}|x_i|\ge\eta/4$. In that parity let $N_w=\#\{|x_i|\ge w\}$. Maximize $w^2 N_w$ on the dyadic sequence $w=2^j u_0$, $j\ge0$. The maximum is at least $\eta u_0/16$, since the dyadic upper sum is at most four times the maximum divided by $u_0$. By (6) with $\epsilon_1<1/16$ it occurs at $w=2u$, $u\ge u_0$. Hence for some $q=N_u$,
$$
 N_{2u}\ge q/4,\qquad q u^2\ge c\eta/T .                            \tag{7}
$$
There are polynomially many choices. For any fixed bounded range of $q$, (7) is covered by the one-step PC47 tail and a union bound, since $L\sqrt{\eta/T}\gtrsim B$. Now take $q$ above a sufficiently large fixed constant. In the parity list use $M$ consecutive blocks of width $2h$, one per increment, padded symmetrically by $(h-d)/2$ on each end. Their combined length $A=2hM$ is at most $n/4+2h$. Block reversal negates its increment $x$.

Condition $Q$ on just $N_u=q, N_{2u}\ge q/4$, assuming positive probability $e^{-H}$. Draw one of the $M$ marked blocks uniformly from this conditional path and reverse with probability $1/2$. Write $\sigma$ for the resulting law, $\rho$ its common endpoint marginal, $W$ its conditional block transition given the start. The reference $W_0$ is the stationary Wilson block given its start, including the full slab and terminal row. Write $c(z)=D_{\rm KL}(W_z\Vert (W_0)_z)$, $\bar c=\int c\,d\rho$. In what follows $d_t(z)=\sqrt{R^{2t}(z,z)}$ uses the kernel against $\pi$. Then
$$
 \frac{d\rho}{d\pi}\le e^H d_n^2/Z_{2n},\qquad
 M \bar c\le H+\log Z_n.                                                \tag{8}
$$

Indeed each unconditioned single row has the stated thermal density. The actual arc law relative to the stationary arc is $R^{2n-A}(y,z)/Z_{2n}$ at its ends. Cauchy bounds the numerator by $d_r(y)d_r(z)$, $r=n-A/2$. Against the stationary arc weighted by $d_r$ at **both** ends the conditional entropy is therefore at most $H-\log Z_{2n}$. Here entropy against a finite measure means integrating the log density ratio without normalizing the denominator. Twice this entropy equals the sum of the forward and reverse chain-rule transition costs plus the two endpoint entropies against $d_r^2\pi$, each at least $-\log Z_{2r}$. Use $2r\ge n$. Mixing conditional transitions first over pasts, then positions and orientations, only decreases conditional entropy by convexity. This proves (8) without charging the stationary density of a possibly rare thermal row.

## 3. Stopping at high visits

Use the auxiliary stationary two-sided chain of complete blocks with law $\rho,W$. It is reversible by construction. Write $I_i=1_{|x_i|\ge u}$ now in block indices and $p_*=E I_0=q/M$. Condition on $I_0=1$ and stop just after the $l$-th high block, counting this first one. Denote its path law by $P_*$ and its length in blocks by $b$. The following elementary return identities justify all costs here. Under conditioning on a high block, shifting to the next high block preserves the conditioned law, and for nonnegative $f$ the conditional expected sum from the block after the current high through the next high is at most $E f/p_*$. Indeed almost surely on a hit there are hits in both directions by stationarity (the disjoint locations of a last or first hit have zero mass). Shift each summand to zero and partition by the previous hit. Equality holds when $f$ vanishes on the no-hit component. This also proves invariance by taking $f$ supported at hits. In particular $E_* b\le 1+(l-1)/p_*$.

Compare $P_*$ to the finite measure on finite paths obtained at each length $b\ge1$ by weighting the stationary Wilson path at its two ends by $d_n$ and multiplying by $1/[b(b+1)]$. Call this measure $\nu$. Its mass is at most $Z_{2n}$ by contraction. For $l\le q$,
$$
             D_{\rm KL}(P_*\Vert\nu)\le C(H+\log Z_n+\log L).         \tag{9}
$$
At each fixed length, the path with exactly $l$ hits, first and last high, has density under $P_*$ given by the stationary auxiliary path divided by $p_*$. Thus it has reversal symmetry at each length. In the entropy, the endpoint contribution is $E_*\log[(d\rho/d\pi)(X_0)/d_n^2(X_0)]$ by this symmetry, at most $H$ by (8). The length and conditioning cost is at most $2\log(E_* b+1)+\log(1/p_*)=O(\log L)$. For the transition log likelihood $\log(dW/dW_0)$, the first block costs at most $\bar c/p_*+1$, since its unconditioned integral over the complement of the hit is at least $(1-p_*)\log(1-p_*)\ge-p_*$ by the log-sum inequality. Subsequent inclusion is predictable, hence costs the expected sum of $c$ at the starts, at most $(l-1) \bar c/p_*$ by the return identity. Negative parts are integrable by the return bound for conditional negative parts, using $r\log^-(r)\le1/e$ for density ratios $r$. At fixed cutoff $d_n$ is bounded above and below away from zero by compactness and strict positivity. The endpoint logarithms are integrable since the selected initial density is bounded by $(d\rho/d\pi)/p_*$ and (8) holds. This proves (9).

Put $f_i=\phi(x_i/u)$. Given the common cut, adjacent auxiliary blocks are independent and equally distributed after reversing one. Consequently $E f_0 f_1\le0$ and $E|f_0-f_1|^2\ge2E f_0^2\ge p_*/2$. The return identity, now from each hit through the block **before** the next, gives
$$
 E_*\sum_{i=0}^{b-2}|f_i-f_{i+1}|^2\ge(l-1)/2 .
$$
This sum is at most $8l$, as each nonzero difference touches a hit. With fixed positive probability it is at least $c l$. Choose $l=\lfloor c_2 q\rfloor$ for a small fixed $c_2>0$. By the mean length bound and Markov, still with fixed positive probability $b\le n/(8h)$ as well. Take the threshold for bounded $q$ above sufficiently large. By (5) and exactly $l$ hits, on this event
$$
                 \sum_i |\Delta^{a-1}x_i|^2\gtrsim l u^2\gtrsim\eta/T . \tag{10}
$$
On the actual block geometry, these are stride-$2h$ differences of stride-$h$ increments. The operator is $(1+U)^{a-1}(1-U)^a$ up to sign. Thus the event in (10) is bounded by a translate of $\{Y\ge c\eta/T\}$, using squared Cauchy and extending the sum. The needed starting positions all fit within $M_0$. Pick the small constants in (3),(6) after the fixed constants in (7)–(10).

For each admissible $b$, let $V$ be the stationary insertion of the local event (10) at width $a'=2hb\le n/4$. Put $t=(n-a')/2$. Minkowski applied to the row kernel gives $d_n\le R^t d_{n-t}$. Positivity and Hilbert–Schmidt Cauchy give
$$
 \langle d_n,Vd_n\rangle\le Z_{n+a'}\|R^t V R^t\|_{\rm HS}
 \le Z_n\sqrt{Z_{2n} Q( Y\ge c\eta/T )} .
$$
Indeed the squared Hilbert–Schmidt norm uses the ordinary circle of length $2n$ and two reflected indicators. Drop one, enlarge the remaining event to the translated $Y$ event, then use translation invariance. Summing with the length weights therefore costs at most $CD^C e^{-cB}$ by (3). On this event $P_*$ has fixed positive mass. If its $P_*$ probability is $p_0$ and its $\nu$ mass is $v_0$, log-sum bounds (9) below by $p_0\log(1/v_0)-\log 2-\log Z_{2n}$. This forces $H\ge c B-C(\log D+\log L)$. Summing the polynomially many possibilities proves (2).

## 4. Scope and failure tests

I found no counterexample to JD50 or QV50 with their stated inputs. In JD50 §1 a distinct-pair cycle has a nonzero time row even when the realized times coincide. The rank argument precedes the sum over times. Two pairs can produce opposite rows, so an extra full rank per cycle would fail. The disk arguments concern one fixed list of stencil labels with the same unexpanded product across the readings. Tied anchors are expanded inside a common slab, the width bound absorbs the remaining shifts, and the span and wrap gaps are those of the original anchors. For JD50 §4 a zero gap on the first lag means two predictions sharing the actual boundary row. At the omitted excited value in the interpolation remainder one includes a further **distinct** node. These checks use [SC47 §§1–2](scalecritic47.md), [CH47 §§3–4](chunk47.md), [SL47 §3](lag47.md) and [ZM49 §§1–2](zero49.md). They do not amount to independent review.

At $\log D=O(\log L)$, (2) gives a fixed-height exponent of order $L^{3/5}$ on this arc. Applying [CH47 §3](chunk47.md) with $\lambda\asymp K$ to $b$ such arcs incurs $O(b K^2/L)$ in log price even before heat costs. Thus a direct composition with this bound alone allows $b$ of order $L^{2/5}$ with small constant, insufficient to substitute $K$ for $\sqrt L$ in all of JD50 §4. A test of any improvement is whether it retains both the $1/L$ floor in (1) and the cost of each short arc.

A spatially constant two-state sign at physical energy $e^{-L^2}$ could satisfy (2) for polynomial heat yet survive as an extra invariant. At stationarity on a symmetric sign chain the flip probability across physical duration $s/m$ is $(1-e^{-sE/m})/2$, and conditioning on the ordinary periodic closure costs at most two. At energy $L^{-2}$ the same sign on the periodic circle changes across a fixed fraction of it with polynomial probability (both arcs need odd flips), incompatible with (2). A sign of vanishing stationary mass can disappear from bounded predictions even as its eigenvalue remains. A product of order $L^3$ independent fixed-energy signs has heat tending to one at period $C_*\log L$ for $C_*E>3$ by the binomial formula. The removed-zero free massless Bose gas fails polynomial projected heat by [ZM49 §3](zero49.md). These are comparisons only. Actual logarithmic-period heat at the same [positive calibration](matching35.md), simplicity after the full limit, nontrivial matching and general gauge groups remain open.

[Finite checks](critic51.py) · [output](CRITIC51.txt). Python 3 enumerates one reversible two-state circle, computes the auxiliary transition and compares the hit-cycle identities with geometric waiting times. Folding the increment to its magnitude breaks the sign bound. Dropping the final high block breaks reversal. All finite comparisons except the rounded entropy use rational arithmetic. No empirical input, formal verification or novelty claim.

The [round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md) and [round 50 record](sources50.md) give the background. Main code search for “Wilson reflection quadratic variation” and open PR search for Wilson and “quadratic variation” returned no matches. A targeted literature search on reflection positivity, reversible increments and stationary return cycles led to François Baccelli and Takis Konstantopoulos, [*Stationary flows and uniqueness of invariant measures*, §2 (1b), Theorem 1 (3a)–(4) and Proposition 1](https://www.ams.org/qam/2010-68-02/S0033-569X-10-01194-5/S0033-569X-10-01194-5.pdf#page=2). Their cycle identity retains the set visited in the past and the induced return preserves the restricted measure. Here §3 proves the needed version directly, allowing a component that never hits. No mixing or recurrence hypothesis on an infinite-volume gauge theory is used.
