# HP306. All conditional singular directions on one Wilson strip

31 December 2026 UTC. Working proof given [QS306 (1)–(2)](score306.md), including its joint [PR176i](perimeter176i.md) hypothesis. [Finite tests](posterior306.py). No empirical input or independent verification.

## 1. Estimate

Use four-dimensional pure isotropic Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr}(U_p)/2)$ counting each face once. At periodic spatial side $s$, take stationary time first, integrate time links and keep both spatial halves. With positive unit Perron vector $\Omega$ use
$P=\Omega^{-1}(T/\|T\|)\Omega$, $\pi=\Omega^2 dX$.
As inverse spacing $m\to\infty$, let $M/m\to A>0$, $s\ge2M$, $\beta\asymp\log m$.

Fix $0<\alpha<1/2$. At row zero prescribe arbitrary values $z$ of earlier links, then take $r\ge1$ further links $X$, with $r$ **fixed** and at most $m^{1/2-\alpha}$ distinct links altogether. Use any prior $\lambda$ on $X$ and the actual continuation given $z,x$. In particular one may use the true conditional prior given $z$. At row $M$ read all internal links $Y$ of a cube of side $1\le\ell\le\beta^{3/25-\gamma}$, $0<\gamma<3/25$ fixed. Set
$$
     \delta=\ell^5\beta^{-3/5},\qquad d=64\lfloor\beta^{1/5}\rfloor .
$$

Reveal $Y$ by any finite filtration from trivial to full, possibly chosen using $z$ before starting. Use measurable observations in standard Borel spaces. At each prefix $i$, take the centered conditional expectation between $X$ and the next reading. Let $J_i$ be the sum of **all** its squared singular values, so the squared maximal correlation $c_i^2\le J_i$. Set $S=\sum_i J_i$. For every fixed positive integer $p$,
$$
              \boxed{\quad \|S\|_{L^p(Y\mid z)}\le C_{p,r,\gamma}\delta .\quad}       \tag{1}
$$
The law uses the specified prior. Constants may also depend on the fixed scaling bounds and $\alpha$. No stop, dimension of a source function space, probability floor on the prior, or number of reveals enters. This strengthens [SA305 (1)](simultaneous305.md) for a fixed number of current links. The source *prefix* can be long.

Take now the genuine row law, with $Z$ the random earlier links. For any unit row function $v$, write $D_t(v)=\langle v,(I-P^t)v\rangle$. Then
$$
 E\left[|v(X_0)|^2\min\{1,S(Z,Y)^p\}\right]
                \le C_p(\delta^p+D_{M+d}(v)).                              \tag{2}
$$
Here $X_t$ denotes the full row. For any fixed $a,\eta,N>0$, in a family of at most $\beta^a$ such strips at this lag, with common parameter bounds, one has
$$
 E\left[|v(X_0)|^2 1_{\{\exists j:\ S_j>\beta^\eta\delta_j\}}\right]
             \le C_{a,\eta,N}\beta^{-N}+8D_{M+d}(v).                      \tag{3}
$$
The same loss is paid **once**, even for overlapping boxes and different source prefixes. This applies after every integer wait using $v=P^u f/\|P^u f\|$ when defined. Since $D_{M+d}\le2D_M$ eventually by positivity and the spectral theorem, the exception vanishes for any putative arbitrarily slow survivor. The conclusion is local in the two rows.

## 2. Predictable costs of all singular directions

Let $P_x$ be the law of $Y$ given $z,x$ and $\mu=\int P_x\lambda(dx)$. In the filtration $\mathcal F_i$ of $Y$, let $t_i(x)$ be the density of the posterior relative to $\lambda$. Equivalently $t_i=E_\mu[dP_x/d\mu\mid\mathcal F_i]$, a scalar martingale at each $x$, with $t_0=1$. Denote its terminal value by $t_n$. Conditional continuation in the next reading has density $t_{i+1}/t_i$ relative to the predictive law. Subtract the constant kernel and integrate its square, obtaining
$$
       J_i=\int E_i\left[\frac{(t_{i+1}-t_i)^2}{t_i}\right]d\lambda(x).       \tag{4}
$$
This is the Hilbert–Schmidt identity of [CA304 §1](channels304.md) with both true marginals, including the whole singular tail. Positive Wilson densities ensure equivalence. Conditional expectations may be chosen jointly on the product of the prior and observation law.

The extra Wilson input besides QS306 is an integrable envelope. Replacing $r$ pinned links changes the action by at most $6\beta\sum_j|x_j-x'_j|$ by telescoping faces, including shared ones. Normalizing doubles this bound on the log likelihood ratio of any observation. Partition $SU(2)^r$ into $O_r(\beta^{3r})$ cells of diameter $1/\beta$ per link, using spherical angle grids. On each positive-mass cell $C$,
$$
 t_i(x)\le b(x):=e^{12r}/\lambda(C),\qquad
    \int b\,d\lambda\le C_r\beta^{3r},\qquad |\log t_i|\le C_r\beta .
$$
The cell estimate integrates the local ratio against the prior on the same cell. The log bound uses the full compact diameter. These are prior-almost-everywhere estimates and do not require a minimum cell mass.

For $a,a'>0$ bounded by $b$ and $u=a'/a$,
$$
   (a'-a)^2/a\le 2 b(u-1-\log u).
$$
Indeed integrate $(t-1)/t$ between one and $u$ using $\max(1,u)$ for the denominator. Conditional expectation kills $u-1$ in (4). Thus from **any** prefix $i$ the expected remaining sum for each $x$ is at most $C_r\beta b(x)$ by telescoping log densities. In particular
$$
          E_i\sum_{j\ge i} J_j\le K_0=C_r\beta^{3r+1}.                 \tag{5}
$$
This is an emergency bound only.

By QS306 (2), convexity of $d_q^q$ and triangle inequality, $d_q(P_x,\mu)^q\le C_q\delta^{q/2}$ for every fixed even $q$. Write $g_n(x)$ for $t_n(x)$ clipped to $[1/2,2]$, $g_i=E_i g_n$. For every fixed $p,N$ uniformly in $x$,
$$
   E_\mu |g_n-1|^{2p}\le C_p\delta^p,\qquad
   E_\mu[(1+t_n)1_{t_n\notin[3/4,3/2]}]\le C_N\beta^{-N}.             \tag{6}
$$
For the first use $q=2p$ and the Lipschitz bound of the clipped $q$th power as a function of the root. For the second take $q$ large since $\delta\le\beta^{-5\gamma}$ and $|t^{1/q}-1|^q$ dominates a fixed multiple of $1+t$ off the indicated interval. All orders are fixed before taking the limit.

Set $V_i=\int E_i[(g_{i+1}-g_i)^2]d\lambda$ and $A_i=(J_i-4V_i)_+$. We claim
$$
                E\sum_i A_i\le C_N\beta^{-N}                           \tag{7}
$$
for every $N$. At a fixed $x$, stop on first leaving $[1/2,2]$ by $t_i$. The probability is smaller than every inverse power by (6). Indeed the conditional expectation of $t_n$ clipped to $[3/4,3/2]$ stays in that interval, so at the stop the conditional expectation of the absolute clipping error is at least $1/4$. From the stop onward use the pointwise version of (5). Before the stop, **including a jump out**, the integrand of (4) is bounded by four times the conditional squared increments of $g$ and $t-g$ added together. The expected sum for $t-g$ is at most $E|t_n-g_n|^2\le C_N b(x)\beta^{-N}$ by orthogonality and (6). Integrate in $x$, increasing $N$ to absorb the polynomial envelope. This proves (7) without any simultaneous stopping event over $x$.

Because $0\le A_i\le J_i$ is predictable, expanding the $p$th power, ordering its indices and conditioning successively at the preceding index gives
$$
        E(\sum A_i)^p\le p! K_0^{p-1} E\sum A_i .
$$
Repeated indices are included by (5). Finally let $W_i=\sum_{j<i} V_j$ and $U_i=\int(g_i-1)^2d\lambda$. Then $W_{i+1}$ is $\mathcal F_i$ measurable, $E_i(U_{i+1}-U_i)=V_i$, and
$$
 E W_n^p\le p E\sum_i W_{i+1}^{p-1}V_i
          \le p E[W_n^{p-1} U_n].
$$
The last step sums by parts with nondecreasing weights and $U_i\ge0$. Hölder, Jensen and (6) give $\|W_n\|_p\le p\|U_n\|_p\le C_p\delta$. Together with (7) this proves (1).

## 3. Carry a common surviving state

For $0\le F\le1$,
$$
       P' F\le 2^{q-1}(Q' F+d_q(P',Q')^q)                              \tag{8}
$$
by comparing the two density roots pointwise. For each $z$, (1) bounds $\mu F$ by $C_p\delta^p$ for $F=\min(1,S^p)$ and by $C_p\beta^{-p\eta}$ for $F=1_{S>\beta^\eta\delta}$. Apply (8) from $\mu$ to the common reference $Q$ using QS306 (2), with $q$ sufficiently large. This preserves the respective orders. Now condition on the full QS306 exterior at the target, which includes the **actual** $Z$. Use (8) again from $Q$ to the conditional law with that $Z$ held fixed. Average with $w=|v(X_{M-d})v(X_{M+d})|$ using QS306 (1). Thus the same orders hold for $E[wF]$. The second order can beat any fixed power of $\beta$ by increasing $p$ and then $q$. This permits a union over the family in (3) on the same weight, even though each conditional comparison used its own exterior.

As in [TA305 §2](arms305.md) the geometric mean lies between its inputs, so
$$
 E(|v(X_0)|-\sqrt w)^2\le 2D_{M-d}(v)+2D_{M+d}(v)\le4D_{M+d}(v).
$$
The bound $E[|v(X_0)|^2 F]\le 2E[wF]+8D_{M+d}(v)$ proves (2)–(3). This argument never assumes that conditioning on the surviving state itself preserves a local Gibbs kernel.

## 4. Failed weakening and physical test

Uniform Hellinger distance alone in [PP305 (1)](pins305.md) would not suffice for (1). Take a stationary uniform label on $n$ symbols, refreshed to uniform except for retention $u$ per step. Independently redraw a uniform selector at every step. This is a reversible nonnegative transfer. Read the source label and, at lag $M$, first the selector $j$, then the bit that the new label equals $j$. Write $h=u^M$. Given original label $x$, the conditional bit probability is
$$
                  (1-h)/n + h1_{x=j}.
$$
Against the stationary joint observation, every $x$ has squared Hellinger cost at most $4/n$ by total variation. Yet at every selector the conditional centered singular value is $h$ by conditioning the bit on $x$ and dividing its predictable variance by its stationary variance. The bit has only one centered direction. This violates the desired small sum for fixed $h>0$. On the matched selector, $d_q^q$ costs order $1/n$ after averaging over selectors, too large for the higher powers of the Hellinger bound. All unconditioned label directions have retention $h$.

For a control passing (1)–(3), use a row of fair signs, refreshing uniformly conditional on its parity after evolving the parity with retention $u$. The transfer is the sum of the constant projection and $u$ times the parity projection. Every proper subset of the opposite row is independent of the entire starting row, so $S=0$ in each such strip, even after arbitrary source pins. The final bit given both other prefixes exposes correlation $h$. With $u=e^{-E/m}$ one obtains a fixed physical loss for $E>0$ fixed, vanishing loss for $E=2\pi m/s$ as $s/m\to\infty$, or another vacuum for $E=0$. Parity normalized after any wait has exactly this retention. These are comparisons outside the Wilson class. They disprove promotion of the local result to a whole-row bound without further input.

**Decision.** Retire the finite source-space restriction for fixed current link blocks. For $B$ consecutive such blocks and $J$ opposite reveals, the realized matrix of conditional correlations on the event in (3) has Frobenius norm at most $\sqrt{B\beta^\eta\delta}$ for a common box. These random bounds cannot simply be inserted as deterministic thresholds into [RC304 (1)](reveal304.md). Seek a stopped comparison for the actual normalized martingale differences, controlling accumulation along the reveal order by their squared energy. Challenge it on the final parity bit. There is no estimate here for the last macroscopic cycles, [GA30.5](activation30.md#limits-and-discrimination), interacting total matching, an unselected simple vacuum or a physical edge.
