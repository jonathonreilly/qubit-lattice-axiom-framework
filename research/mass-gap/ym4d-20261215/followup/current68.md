# CU68. Long-period lower bounds with a uniform prefactor

19 December 2026 UTC. Input efb02648a. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

On the ordinary four-row experiment of [EP68](endpoint68.md) let $2B=4d$, even spatial side $s$, $J=\log(2\beta)$ and
$$
       r=\min(s,B,\beta^{1/4}/J),\qquad
       M=\min(s,B,\beta^{1/4}/J^{3/4}) .
$$
For all sufficiently large $\beta,s,B$ with absolute positive constants,
$$
 \boxed{\displaystyle
   c r^{-4}e^{-CB/r}\le \min\{j(0)/\beta,\delta\}
        \le \max\{j(0)/\beta,\delta\}\le C M^{-4}.}                  \tag{1}
$$
In particular for $B\le\min(s,\beta^{1/4}/J)$ both quantities have order $B^{-4}$. This controls their order without identifying an asymptotic coefficient. At fixed large coupling the bound on any positive lattice exponential rate on jointly diverging sides and periods is now $C J/\beta^{1/4}$. The existence of such a rate is open.

Use [RW68](row68.md) with a large dyadic $m\asymp c_0 r$, taking $c_0$ sufficiently small to meet all of its size and error requirements, and $B\ge 32m$. Write $L=\log(2m)$, $\lambda=\sqrt\beta$. Use its $B_t,Z_t,w$ in a side-$4m$ cell. In this note the unsubscripted $B$ always denotes the half period. Our odd observable is the actual scaled tangent derivative
$$
       H_t=\sqrt m\,\partial_{X_t} B_t,\qquad
       O_t=H_t\cdot (u_{A,t}-u_{C,t})/\lambda .                     \tag{2}
$$
All its coefficients use the starting spatial cell alone. The derivatives are in left rotation components and already contain $1/\lambda$. The key difference from [CU66](current66.md) is that these coefficients need not be uniformly bounded pointwise. We keep fourth moments on the two factors in the final projection.

## 1. Moments of the linear term

Here and below constants may depend on any fixed moment order $q\ge2$. We first show
$$
          \left\|\sum_e w_e\operatorname{Ad}_{G_x} E_t(e)\right\|_q
                                                  \le C_q m^{-1/2}. \tag{3}
$$
Use $E_t$ for the scaled imaginary temporal plaquette as in SH67. To bound the full forward starting score, test a fixed color $\xi$ using $V_e=w_e\operatorname{Ad}_{G_x^{-1}}\xi$. This direction depends on the active row. It satisfies
$$
 |V|\le C m^{-1/2},\qquad
 |\partial V|\le C/\lambda,\qquad
 |\operatorname{tr}\partial V|\le C m/\lambda .
$$
Indeed the squared path derivative per link costs $C m w_e^2/\lambda^2$, and that link occurs at most once in its own path for the trace.

Translate the row by $\exp(t V/\lambda)X$ componentwise for $|t|\le\sqrt m$. The differential argument of EP68 §5 applies. Its log Haar Jacobian differs from $t\operatorname{tr}\partial V$ by at most $C t^2(|V|^2+|\partial V|^2)$. In particular it is bounded in absolute value by a constant. The change of either adjacent step log is its first derivative up to $C t^2|V|^2$ by bounded Hessian in scaled units. For the sum of the two scores, Haar substitution therefore bounds the exponential moment of $t V\cdot(u_A+u_C)/\lambda$ by a constant. For the difference use opposite translations on the two arcs to the opposite row $P$. The two resulting factors are transfer kernels from the two translated rows to $P$ of equal length. Cauchy, then substitution in each squared integral, gives the same bound since each inverse Jacobian is bounded. Use both signs at $|t|=\sqrt m$ and Hölder for the single forward score. This gives $C_q/\sqrt m$ for its scaled test. No independence of the test from its own row was used.

Remove the spatial half score. In its face expansion change the incident transports to the spatial grid path to each face base. A neighbor of scale $a$ costs $C_q a/\lambda$ after multiplication by a scaled face, using RW68 (4). The seam counts and $|w_e|\le C m^{-2}$ give total cost $C_q m L/\lambda$. What remains has face weights $C_s w$ times a constant, bounded by $C m^{-3}$ with two further differences bounded by $C m^{-5}$. For each orientation use one of its axes as time, pairing weights as in IN68 §4, with residual absolute sum $O(m^{-2})$. Route each pair through its row origin. This change costs $C_q m/\lambda$ using (4) of RW68 and the bounded absolute weight sum, including any common path from the original corner to the new origin. Each of $O(m)$ rows has weights on a two-dimensional support of size $O(m^2)$ and norms $O(m^{-2})$ in $\ell^2$, $O(m^{-1})$ in $\ell^1$. Sum [IN68 (2)](interior68.md) by triangle to get $C_q(m^{-1}+m/\lambda)$. This proves (3) since the spatial score cancels from the difference but is needed for a **single** increment.

## 2. One temporal step along a geodesic

Bring the next row to the current one by the actual temporal links and write
$$
 Q_e=\lambda\log(a_e X_e^{-1}),\qquad
 X_e(v)=\exp(v Q_e/\lambda)X_e,\qquad 0\le v\le1 .
$$
Use $v$ as a scalar parameter only in this calculation. The $Q_e$ have bounded fixed moments and $\|Q_e-E_t(e)\|_q\le C_q/\lambda^2$ by the sine remainder and H17.3. Put $Z(v),B(v)$ for the functions of RW68 on this row. The endpoints of $B(v)$ are $B_t,B_{t+1}$ by gauge invariance.

Here are the path derivative estimates used in the step. For any contiguous subpath of length $b\ge1$ in a dyadic descent, writing $P(v)$ for its product,
$$
 \left\|\sup_v |P'(v)|\right\|_q\le C_q\sqrt b/\lambda,\qquad
 \left\|\sup_v |P^{(j)}(v)|\right\|_q
           \le C_q L b^{j/2}/\lambda^j\quad (j=2,3).               \tag{4}
$$
The same holds on reversing and for a bounded concatenation of such paths and individual steps, by subdivision and the product rule. For the first estimate compare $P(1),P(0)$ by commuting one time step past each straight segment using RW68 (4). Their difference costs $C_q\sqrt b/\lambda$ since the subpath has at most two partial segments and the complete segments have geometrically bounded square-root sum. The raw bound on the supremum of the second derivative is $C_q b^2/\lambda^2$ by differentiating twice. It fits the first estimate since $b\le C m$. Compare $P'(v)$ with its integral to conclude. For the better second bound bisect the path into equal lengths up to rounding. The mixed term costs $C_q b/\lambda^2$ by the first estimate and Hölder. Sum over the binary tree, paying $O(L)$ levels, including the single steps. For the third derivative the mixed terms cost $C_q L b^{3/2}/\lambda^3$ by the first two bounds. The sums over levels are geometric for the exponent $3/2$. This proves (4).

For $V_e(v)=G_x(v)X_e(v)G_{x'}(v)^{-1}$ and its side $a$ we have
$$
       \left\|\sup_v |1-V_e(v)|\right\|_q\le C_q a/\lambda .
$$
Cancel the common descent up to conjugation, use the initial chord of RW68 and apply (4) on the remaining $O(a)$ steps. In addition,
$$
 \begin{split}
 \left\|\sup_v |V_e''(v)|\right\|_q
  &\le C_q\left(\frac{m L a}{\lambda^3}
                   +\frac{\sqrt{ma}+La}{\lambda^2}\right),\\
 \left\|\sup_v |V_e'''(v)|\right\|_q
  &\le C_q Lm^{3/2}/\lambda^3 .
 \end{split}                                                       \tag{5}
$$
For the second derivative write $V_e-I$ as the short chord conjugated by the common prefix. Two derivatives on the prefix factors retain that chord. One on each part costs $C_q\sqrt{ma}/\lambda^2$. Two on the short part cost $C_q L a/\lambda^2$. For the third use the whole path. Summing against $\lambda |w_e|$, with seam sums $\sum |w_e|a\le C m L$, $\sum |w_e|\sqrt a\le C m$, gives
$$
 \left\|\sup_v |Z''(v)|\right\|_q
     \le C_q\left(\frac{m^2 L^2}{\lambda^2}
           +\frac{m^{3/2}+m L^2}{\lambda}\right)
                         =o(m^{-1/2}),\qquad
 \left\|\sup_v |Z'''(v)|\right\|_q\le C_q Lm^{5/2}/\lambda^2
                         =o(m^{-1}).                               \tag{6}
$$
These little-oh bounds are uniform under RW68 (1).

## 3. The current and the trapezoid rule

Writing $D_x=G'_xG_x^{-1}$, one has
$$
     V_e'= D_x V_e+ \operatorname{Ad}_{G_x}(Q_e/\lambda)V_e
                              - V_e D_{x'} .
$$
The $D_x-D_{x'}$ terms sum to zero by spatial divergence freedom. At $v=0$ the middle term with $V_e$ replaced by identity gives the sum in (3) up to $O_q(m/\lambda^2)$ in $Z'$. The other terms all have a chord. Their total cost by (4) and the seam counts is $C_q m^{3/2} L/\lambda$. Thus $\|\sup_v |Z'(v)|\|_q\le C_q/\sqrt m$ by (6). The same identity with an arbitrary scaled row variation gives
$$
                 \|\partial_X Z_t\|_q\le C_q/\sqrt m .              \tag{7}
$$
Indeed the direct terms have Euclidean operator row norm at most $C\|w\|_{\ell^2}$ by distinct input links and unit multipliers. Each differentiated path in the other terms costs at most $C\sqrt m/\lambda$ in the Euclidean derivative array, still multiplied by a chord after cancellation. Consequently $\|H_t\|_q\le C_q$.

All derivatives through order three of $\Phi$ are bounded by its representation as the spherical average of phases. By (6), (7) and the first derivative estimate,
$$
       \|B'(0)\|_q+\|B'(1)\|_q\le C_q/\sqrt m,\qquad
       \left\|\sup_v|B'''(v)|\right\|_q=o(m^{-1}).
$$
In particular the product of the first and second derivatives of $Z$ in the last bound is small enough. Taylor's formula with integral remainder gives
$$
          \|B'(0)+B'(1)-2(B_{t+1}-B_t)\|_q=o(m^{-1}).
$$
In $B'(0)$ one can replace $Q_e$ by $E_t(e)$, with cost $C_q m/\lambda^2$ by (7), Hölder and $O(m^3)$ links. At the terminal end use the same velocity in the transported frame. Gauge covariance and time reversal give the negative reverse electric contribution there with the same error. Thus $O_t/\sqrt m$ is the sum of the outgoing initial derivative and the preceding terminal derivative up to $O_q(m/\lambda^2)$, since the spatial half scores cancel.

For $m/4\le l\le2m$ write $\bar O(t,l)=l^{-1}\sum_{j=0}^{l-1} O_{t+j}$. After pairing the interior derivatives and exchanging the two unmatched ends, each of size $O_q(1)$ in current units before division by $l$, we obtain
$$
        \left\|\bar O(t,l)-\frac{2\sqrt m}{l}(B_{t+l}-B_t)\right\|_q
                          =o(m^{-1/2}).                             \tag{8}
$$
In particular $\|\bar O(t,l)\|_4\le C/\sqrt m$. These estimates apply on the true periodic law.

## 4. Lower bound from the same circle

For $A(t)=-E O_0 O_t$, $2\le t\le 2B-2$, reflection oddness makes the two-step insertion skew. The positive transfer spectral expansion is a sum of nonnegative terms proportional to $\lambda_i^{t-2}\lambda_j^{2B-t-2}$ times squared matrix entries, with $\lambda_i$ now transfer eigenvalues. Hence $A$ is nonnegative, symmetric, log convex and decreasing to the midpoint. This is the argument of [CU66 §4](current66.md) on the actual insertion (2).

For $l=2m$ and lag $4m$ the negative correlation of the two averages in (8) is at least $c/m$ by RW68 (3) and Cauchy. Each contributing lag is at least $2m$ and at most $6m$, so $A(2m)\ge c/m$. For $l=m/4$ and lag $m/2$ the contributing lags are in $[2,m]$ while the absolute correlation is at most $C/m$ by (8), giving $A(m)\le C/m$. Log convexity through this secant yields
$$
               A(t)\ge (c/m)e^{-Ct/m}\qquad (2m\le t\le B).          \tag{9}
$$

Use $\bar O(d+1,m)$ wholly between $Y$ and $Z$. Its correlation in absolute value with $O_0$ is at least $(c/m)e^{-CB/m}$. Project the latter on $X$ and the complete segment $Y$ through $Z$. By the Markov property the projection is $H_0\cdot p/\lambda$ where $p$ is the full predictor in EP68. Thus for the starting cell's internal edges $S$,
$$
       (c/m)e^{-CB/m}
          \le \|p_S/\lambda\|_2\,\|H_0\|_4\,\|\bar O(d+1,m)\|_4
          \le (C/\sqrt m)\|p_S/\lambda\|_2 .
$$
Pack at least $c s^3/m^3$ disjoint cells and sum the squared bounds to get $j(0)/\beta\ge c m^{-4} e^{-CB/m}$. Now EP68 (1) implies $\delta\ge c M^4(j(0)/\beta)^2$. Since $M\ge r\asymp m$, this gives the other lower in (1). The uppers are EP68 and [KS68](step68.md). The proof uses the Gaussian approximation only at fixed multiples of $m$ in RW68. Extrapolating that approximation to time $B$ would give no uniform lower.

The rate obstruction is for lattice time. A positive physical edge through the endpoint-rate obligation with inverse spacing $h_\beta$ and $\liminf h_\beta\gamma_\beta>0$ would require $h_\beta\gtrsim\beta^{1/4}/J$. This is a necessary size bound for that test. It supplies no such choice or construction.
