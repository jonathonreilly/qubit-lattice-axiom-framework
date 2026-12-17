# HP40. A pair of shell cutoffs in the Wilson pressure

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, lead40. Working argument using the local Wilson estimates of [H37](heat37.md), [SR40](surface40.md) and [CW40](carry40.md). No independent standing. The new steps are a comparison of **each pair** of shells with its own choice of score and a second-norm use of the third integration on the far shells.

On ordinary pure isotropic four-dimensional Wilson SU(2), even periods, use $\lambda=\sqrt\beta$ and $B_i=\beta(1-\operatorname{Re}U_i)$ with half trace and probability Haar. Write $\lesssim$ up to fixed powers of $\log(2\lambda)$. For any two tori with minimum period at least $w\ge4$, at the same $\beta\ge2$ and same orientation,
$$
          |\mathbb E_1 B_i-\mathbb E_2 B_i|
                    \lesssim w^{-4}+\lambda^{-11/4}.                 \tag{1}
$$
For the physical Wilson transfer $\mathcal R$ divided by its actual Perron top on spatial side $n$, any even $n,u\ge4$,
$$
   \log\operatorname{Tr}\mathcal R^u
       \lesssim \left(\frac{n}{\min(n,u,\beta^{11/32})}\right)^3 . \tag{2}
$$
The same upper bound holds for the neutral trace by positivity and commutation. The previous scale in [H37 (1)](heat37.md) is $\beta^{1/3}$. This still admits the massless volume order at a logarithmic physical period.

## 1. Shell estimates

For $w<\sqrt\lambda$ use [CT34 (9)](collar34.md) at reduced scale $v\asymp c w$ on the two tori, with H17.3 for bounded $w$. Thus by H37 (2) it suffices to treat $\lambda^{2/3}\le w\le\lambda^{11/16}$, reducing larger lower bounds on the minimum period to the upper endpoint. Put $R\asymp c w$, $L\asymp\lambda^{3/8}$ dyadic, with $c$ small enough for all enlarged boxes and paths. Work on the same lift and in the same centered outer grid as H37. All spatial square sums use counting measure. At the fixed mark write $A=F_i-\lambda D_h H_W$ for one component of the singleton residual, with $H_W=\sum_p(1-\operatorname{Re}U_p)$, $h$ the ordinary cutoff Green potential through radius $R$. Use the **exact** [H37 (5)](heat37.md) decomposition
$$
 \lambda A=\lambda N+\sum_{r\le C R} U_r,\qquad
 U_r=\sum_{1+|x-i|\asymp r}w_x C_x\cdot F_x+E_r .                 \tag{3}
$$
Here and below shells partition the sum dyadically. $E_r$ includes the real errors of W11, $|w_x|\le C r^{-3}$, $C_x=\lambda b_x$ the local word coefficients there, and $N$ is the cutoff annulus. Rooted face components include the factor $\lambda$. All local words, including in $E_r$, use no raw link within $\kappa r$ of the mark at large $r$ by the centered bit argument after H37 (11). This includes their actual prefix paths.

We claim
$$
 \|U_r\|_2\lesssim
 \begin{cases}
  r^{-1}+r/\lambda+\lambda^{-1/2}, & r\le\lambda^{5/8},\\
  \lambda^{-3/8}, & \lambda^{5/8}< r\le C R ,
 \end{cases}
 \qquad \|\lambda N\|_2\lesssim\lambda R^{-2}.                       \tag{4}
$$
For the annulus use the time-odd rows as in CW40 §4 with packet scale $R$ and multiply the packet by $O(R^{-2})$. Here $\lambda\gtrsim R^{16/11}$ and all required enlargements fit. More explicitly, (2) there for weights $O(R^{-2})$ costs $o(1)$ on the full support and $o(R^{-1/2})$ on a single row, using $b\lesssim R^{2/3}/\lambda$. Only finite local estimates enter, with $\sqrt\lambda\ll R$ and $\lambda\le C R^{3/2}$. The angular bound [AN34 (5), (7)](scalar34.md) sums the squared row estimates. This does not invoke a limit with fixed period ratio or presume a limiting Maxwell law.

For the shell term use [H37 §§1–2](heat37.md) with inner centered tree and score radius $t\asymp\sqrt\lambda$ on the first range, $t\asymp\lambda^{.56}$ on the second. Write $s_x$ for the smallest common dyadic side around a fixed enlargement of $x$. Define
$$
 g(s)=\sqrt{s}+s^2/\lambda,\quad f_x=|w_x| g(s_x),\quad
 K(z)=(1+|z|)^{-3},\quad K_t(z)=K(z)1_{|z|\le Ct}.
$$
The SR40 loop bound and centered seam counts apply through all needed fixed multiples of logarithmic moment order. As in H37 (9), since $g(s_x)\lesssim s_x$,
$$
 \sum_x |w_x|s_x\lesssim r,\quad
 K_t*f(y)\lesssim (r+|y-i|)^{-2},\quad
 \|K_t*f\|_{\ell^2}\lesssim1,\quad
 \|f\|_{\ell^2}\lesssim r^{-1}+\sqrt r/\lambda .
$$
For the last inequality sum $r^{-6} (r^4/s)g(s)^2$ over dyadic $s\le Cr$.

Write $\delta a=\lambda^{-1}\sum X_j^*a_j$ for the divergence part of the second score, where the adjoints are in the normalized law and $a$ is defined in H37 §2. In the exact square H37 (8) the short–short reversed gradient costs $\lesssim r^{-2}$ by (10) there. Long–long costs $\lesssim R/\lambda^2$ by the path lengths and the convolution bound. For the mixed pair use [CW40 §3](carry40.md). Sum on the long path against the reversed short entry's kernel first, which costs at most a logarithmic factor even for the inner path depending on the other index. The remaining cost is at most
$$
 C_{\log}\lambda^{-1}\|K_t*f\|_\infty \sum |w_x|s_x
                 \lesssim1/(\lambda r).
$$
The bracket and final face cost $\lesssim1/\lambda$. Rotate the four face insertions of each summand into its own centered tree. The curl costs $\lesssim\|f\|_{\ell^2}$ in second norm by the logarithmic first norm of the ordinary curl kernel. The remaining short transports in that tree cost $\lesssim\sqrt t\,\|K_t*f\|_{\ell^2}/\lambda$ by SR40. This yields
$$
                     \|\delta a\|_2\lesssim r^{-1}+\lambda^{-1/2}.   \tag{5}
$$
For the first range [CT34 (8)](collar34.md) and the same-color derivative estimate H37 (6) cost $\lesssim r/\lambda$. The real terms cost the same. This proves the first line of (4).

## 2. The far shells need a signed estimate

Let $r>\lambda^{5/8}$. Relative to the normalized averages of CW40 §§2–3 with box size $r$, the product-rule and residual terms in $U_r$ have factor $r/\lambda$. In fact the exact terms after $\delta a$ are
$$
 \lambda^{-1}\sum w_x(c_{x\alpha}\lambda A^x_\alpha+D^x_\alpha c_{x\alpha})+E_r ,
$$
summing colors as well, where $c$ contracts $C_x$ with the inner color and $A^x_\alpha$ is its singleton residual at $t$. The real error has this same $r/\lambda$ factor after extracting the local cubic as in WM39 §3. We show that the remaining normalized averages have second norm $\lesssim\lambda^{-1/10}$. Since $r/\lambda\lesssim\lambda^{-5/16}$ this suffices with slack.

Use $d\asymp\lambda^{1/10}, S\asymp\lambda^{1/5}$ and $b=(\sqrt r+r^2/\lambda)/\lambda$. In this range $g(l)\lesssim\sqrt l+l^2 r^{-4/3}$ for $l\le Cr$, so $\gamma=2/3$ in CW40 suffices. The following use of CW40 is of its **finite estimates**, not just its limiting statement. The centered singleton at $\sqrt\lambda$ fits since $\sqrt\lambda\ll r$ and the radius $r^{1/2}$ fits CT34 §6. The outer root paths can extend to $O(R)$ before reaching the common cell of the shell. For calculations in second norm move the root to that cell and remove the common prefix, taking all three output colors if necessary. For the product derivative on a removed prefix with nonzero potential this operation needs care: the varied edges have distance at most $Ct$ from the shell. Alternatively keep the prefix throughout. Its derivative has path sum $O_{\log}(1)$, scaled gradient $\lesssim\sqrt R/\lambda$, and the global rotation cost is bounded by $b_*:=g(CR)/\lambda\lesssim\lambda^{-5/8}$, which can replace $b$ throughout. In the next bounds we keep it. In particular the deterministic linear estimate CW40 (1) still holds since $\sqrt{R/\lambda}\lesssim1$.

* In the residual use H37 (5)–(7), (11) at $t$ to keep only the local sum through $d$. The normalized omitted part costs
$d^{-1}+\lambda^{-1/3}+t/\lambda+\lambda t^{-2}$ up to logs. For the retained part CW40 (4) costs up to logs
$$
       r^{-4/3}d^{3/2}+d/r+b_*+d^{3/2}/\lambda+r^{-2}d^2 .
$$
* For the derivative discard $s_x>S$ at cost $\lesssim S^{-1/2}+r/\lambda$ by summing $g(s)/s$ in CW40 (7). The remaining terms of that calculation cost
$\lesssim b_*+S^{3/2}/\lambda+r^{-2}S^2+S/\lambda$ by signed linearization and CW40 (1).
* For the real terms CW40 (3) and the local Taylor remainder of [WM39 §3](critical39.md) cost $\lesssim r^{-1}+b_*$.

Here is the justification for using **second** instead of first norm in these three calculations. The divergences and deterministic lists in CW40 (1), (3), (4) already had second-norm estimates. In the proof of (4) every remaining product-rule error is a finite product of scaled chords, rotation errors or path insertions with fixed-order moment bounds. Apply Hölder with doubled orders, also at each signed swap, before the identical deterministic coefficient sums. In particular the error at a suffix insertion in (5) there is bounded by $C_{\log} b_*\sqrt{t_{xz}}$ in second norm before the two kernel factors, by two fourth moments. The same use of doubled orders applies to the derivative and local cubic remainders. For a singleton residual or its truncated tail available only in second norm times one or two other factors, use those factors at order $J=\lceil\log\lambda\rceil$ and interpolate the residual to $2J/(J-4)$. Its deterministic bound is polynomial in $\lambda$ by compact links, support sizes and bounded generators. Interpolation thus preserves each stated power up to logs. Use the same interpolation for the outer omitted part, with $\sum |w_x|g(s_x)\lesssim r$. No high-order bound on a sum of divergences is inferred from its second moment. This proves (4).

## 3. Pair the core at a radius chosen for each pair

Put $U=\sum_{r<L}U_r$ and $V=\lambda A-U$. By (4),
$$
 \|V\|_2\lesssim L^{-1}+\lambda R^{-2},\qquad
 \mathbb E(\lambda A)^2=\mathbb E U^2+
                   O_{\log}(L^{-2}+\lambda^2 R^{-4}).               \tag{6}
$$
Indeed $V$ uses no link within $\kappa L$ of the mark. On $r<c' L$ with $c'$ small, replace $U_r$ by its divergence at inner radius $c''L$ with fixed small $c''$. The sum of errors costs $\lesssim L^{-1}$ by H37 (6), including the real terms. The divergence pairs to zero with $V$ by support of its varied edges. The remaining core shells together cost $\lesssim L^{-1}$ by (4).

Consider a pair of core shells $i_0\le r<L$, writing $i_0$ for the smaller **radius**, distinct from the marked face $i$. Both norms are $\lesssim$ the reciprocal of their respective radii by (4). There are two ways to compare their mixed expectations.

1. At inner radius $t\asymp\sqrt\lambda$ replace both by divergences. The error in expectation is $\lesssim r/(\lambda i_0)$ by H37 (6), since each individual error is at most its radius divided by $\lambda$ up to logs. The two-period difference of the divergence pairing costs $\lesssim\lambda^{-3/4}$, proved below.
2. For $r\gg i_0$ replace **only** the smaller shell by the divergence at inner radius $t'\asymp c' r$. Its varied links miss the larger shell, so the expectation is $\lesssim i_0/r^3$. Indeed H37 (6) costs $\lesssim i_0((t')^{-2}+\lambda^{-1})$ in norm, including the real errors. Its proof works also at radii below $\lambda^{1/3}$ used here: use CT34 §6 with reduced parameter $(t')^2$ and the actual coupling, allowing logarithms in the latter. We only need this for $r>\lambda^{1/4}\sqrt{i_0}$, so $t'$ grows by a fixed power and all required moment orders fit.

Use the first comparison for $r\le\lambda^{1/4}\sqrt{i_0}$ and the second above. The latter indeed has $r/i_0\gg1$ since $i_0\le L$. Both errors are $\lesssim\lambda^{-3/4}$, whereas charging every core shell absolutely would cost $L/\lambda$.

### Comparing two divergences

Polarize [H37 (8), (13)](heat37.md), keeping $t\asymp\sqrt\lambda$ in both fields. For the transported curl use its proof with the marked core and all active inner edges lying in a common cell of side $O(t)$ by centering. Thus freezing the rotations at the common frame costs $\lesssim\sqrt t/\lambda\lesssim\lambda^{-3/4}$ by SR40 and the convolution bound before (5). Both curl norms are log-bounded. The bracket and final-face error cost $\lesssim1/\lambda$. For the reversed gradients, the two long entries cost $\lesssim R/\lambda^2$ by Cauchy. For one long entry use the mixed estimate before (5) with a further detail for **unequal shells**. After summing first on the long path, the remaining convolution $K_t*f$ for that field is evaluated on suffixes of the short entry's shell of radius $j$. Every such point has distance at least $\kappa j$ from the mark for large $j$, by the same centered support argument as (3). The cost is therefore $\lesssim\lambda^{-1}j^{-2}\sum_{\text{short shell}} |w_x|s_x\lesssim1/\lambda$. Bounded $j$ gives the same conclusion. On both short entries the deterministic reset in H37 (13) has Hilbert–Schmidt second-norm error $\lesssim\sqrt t/\lambda$, since the relative rotations use only $O(t)$ cells and the scaled gradient uses $O(s_x)$ suffix occurrences. Conjugate both indices **after** differentiation. This leaves the same deterministic reversed product in both laws.

Only the ordinary curl product of the two frozen fields remains. As in H37 (14) its absolute kernel is bounded by the convolution of two truncated $(1+|z|)^{-4}$ kernels, of logarithmic-power first norm. Expand the coefficient on the **smaller** shell first in (14). With $s_x$ as above, on a shell of radius $j$ the norms $\||w|s^{5/2}\|_2,\||w|s^2\|_2,\||w|\sqrt s\|_2,\|w\|_2$ are bounded up to logs by $j,\sqrt j,1/j,1/j$, respectively, by seam counting. The resulting two-period difference costs at most
$$
           C_{\log}\lambda^{-1}(i_0/r+\sqrt{i_0 L}/r)
                   \lesssim \lambda^{-3/4}.
$$
The proof of H37 (14) uses only loops in the core and at scale $t$, with the remaining root prefix charged by a bounded path sum. It applies unchanged for $L\le c\sqrt\lambda$. This finishes the comparison of the divergences.

## 4. The action and the physical transfer

Apply [H37 (15)](heat37.md) using the same-color identity [QW21.9–10](matching21.md). The term $\lambda^2 D$ there has a marked contribution and local weights $O(r^{-6})$. Its tail from $L$ costs $\lesssim L^{-2}+R/\lambda^2$ by summing $r^{-6}\sum g(s_x)^2$ with centered seam counts. On the core the cubic Taylor error costs $\lesssim1/\lambda$ as there. For the paired quadratic terms use H37 (14) **on each shell**. Their two-period difference per shell is
$$
 \lesssim\lambda^{-1} r^{-6}\sum_x(s_x^3+\sqrt L\,s_x^2)
 \lesssim\lambda^{-1}(1+\sqrt L/r).
$$
The fixed-face fourth moment in (15) has a common Wick value to $O_{\log}(\lambda^{-1})$ by the local contractions there. The deterministic cutoff term cancels. Combining with (6) and summing logarithmically many pairs gives (1) after division by $\lambda^2$. This used no differentiated asymptotic remainder.

Take the largest even $w\le\min(n,u,\lambda^{11/16})$, treating bounded or smaller scales as in H37. For $w\ge\sqrt\lambda$ integrate the identity in H37 §5 for the log partition at temporal periods $w,qw$, $q$ a positive integer, at fixed spatial side $n$ from square-root coupling $\lambda$ to $w^2$. At every intermediate coupling $z$ we have $w\le z^{11/16}$. The six orientation differences cost $\lesssim w^{-4}$ by (1), since $z^{-11/4}\le w^{-4}$. The upper endpoint has the CT34 heat bound since $\sqrt z=w$. Send $q$ to infinity at fixed cutoff, which subtracts exactly $w$ times the log Perron top. Monotonicity in period proves (2). When $w<\sqrt\lambda$ use CT34 directly.

## 5. What survives at the physical scale

In the notation of [TH39 §3](theta39.md), (2) and its positive secant sum give the improvement
$$
         0\le S^4(p_S-p_*(n))\lesssim1+S^3/\beta^{33/32}
                              \qquad(16\le S\le n\text{ even}).      \tag{7}
$$
Indeed the summand at $s$ is now $\lesssim s^{-2}\min(s,\beta^{11/32})^{-3}$, and the single terminal term has the same tail bound. Independent copies add their log costs. Placement or gauge choices on a shared path do not produce independent copies.

For example take $a=1/m$, $L_{\rm phys}=n/m\to\infty$, $\beta=m^{b+o(1)}$ and $\log L_{\rm phys}\asymp\log m$. For $S\sim m L_{\rm phys}^\sigma$ the sufficient saving in [DT40 (7)](diagonal40.md) then follows from (7) when $\limsup (3+2\sigma\log L_{\rm phys}/\log m)<33 b/32$. But $b>32/11$ lies well inside the adverse [SF40](suffix40.md) comparison for the powers it treats. At $5/2<b\le20$, with the full range of $\sqrt\beta$ in SF40, [HI39](heat39.md) still gives at $2u/m\sim C\log L_{\rm phys}$ the **lower** bound $c(n/u)^3$ on neutral log heat, for every fixed $C>0$. To see this, take the dyadic packet side $M\asymp u$, $M\ge u$. Then $M^{5/4+\epsilon}\le\lambda\le M^{10}$ for some fixed $\epsilon>0$ (require the upper bound also at the endpoint). The two coordinate-ordered families in HI39 have common trunks and monotone suffixes, so SF40 gives precisely its averaged exterior input. Its conditional binary information proof uses a single joint history. Thus at $32/11<b<20$ the two heat bounds even agree up to logarithms, and the massless control wins against the proposed subcubic log-heat input there. A massive free comparison suppresses the logarithmic-period trace for large $C$ as in HI39. A two-level factor with gap $L_{\rm phys}^{-2}$ costs only $\log 2$ in either upper test. No inequality in this note excludes it. The next obligation is an improvement on a **different** scale matching, including smaller couplings, strong enough to distinguish the massless control.

**Reading and checks.** Main and open PR searches for Wilson finite pressure heat and SU2 mean plaquette expansion returned no direct match. Compare Sourav Chatterjee, [Theorem 2.3, p. 5](https://arxiv.org/pdf/1602.01222) on the $U(N)$ box with volume-small remainder, and the abstract of Hassan Tino Rajabu's [preprint](https://www.academia.edu/183925145/A_uniform_transfer_gap_and_a_pressure_bound_for_periodic_four_dimensional_SU_2_Wilson_theory) for $0\le\beta\le0.45$. No result from either is used. The [finite diagnostic](heat40.py) and [log](HEAT40.txt) test shell balances, the normalized pressure identity and hidden-state failures. Neither numerical nor independent confirmation of the asymptotic estimates is claimed.
