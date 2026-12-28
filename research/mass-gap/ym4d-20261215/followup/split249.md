# DE249. A positive density of exact independent replacements on a Wilson row

28 December 2026 UTC. Working argument for four-dimensional isotropic pure SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per face, $\beta\ge2$. Stationary time first at finite periodic spatial side $s$ divisible by eight. As in [OC245](color245.md) use temporal gauge, both spatial half weights, the two unit Perron ends and divisor $\lambda^2$ on a stationary triple $(L,X,R)$. The conjugated transition $P$ acts on $L^2(\pi)$ for the stationary row law. On spatial invariants this is the ordinary transfer with time links integrated and divided by its actual top eigenvalue. The quantitative tail input is the unpinned cell moment [ST227 (2)](tilt227.md) via [AC245](aggregate245.md). No empirical input or phase selection.

## 1. A projection and a two-sided test

Fix $N\ge1$ prescribed spatial links $C$ sharing no spatial face, possibly an entire color of $s^3/2$ links. Write $B=X_{C^c}$, $Z=(L,R)$. Choose one incident spatial staple $v_i(B)$ per $i\in C$. Write $\nu_i$ for normalized Haar on $|x-v_i|\le1/\sqrt\beta$ in quaternion chord distance.

There is a random subset $I\subseteq C$ with the following properties. Its conditional distribution given $X$ is the same for every test function. Keep just $Y=(B,I,X_{C\setminus I})$. Given $Y$, the omitted coordinates have law $\prod_{i\in I}\nu_i$, even if $Z$ is additionally revealed. Let $U$ be projection onto $Y$ in this extended probability space. For every invariant row reading $f$ of norm one let $W=\langle f,(1-P)f\rangle$. With absolute $c,C_0>0$,
$$
 \begin{split}
 D(f)=\|(1-U)f\|^2
   &\le \left\langle f,\frac{1-P^2}{1+P^2}f\right\rangle\le2W,\\
 E[|f(X)|^2\,1_{|I|<cN}] &\le C_0(W+e^{-cN}).                       \tag{1}
 \end{split}
$$
One can zero the projection on small masks and keep squared error $O(W+e^{-cN})$. No separate flag inspecting discarded values is retained. The price for increasing the number removed from order $\sqrt{N/\log m}$ in [ME246](mask246.md) to order $N$ is changing the mask law. Drawing it uses the posterior of the adjacent rows. Even its zero entries can contain information. This is not independent thinning of a prescribed eligible set.

For any bounded invariant row multiplier $|h|\le1$, put
$$
 b(h)=\operatorname*{ess\,sup}_{Y:\,|I|\ge cN}
     \left|\int h(X)\prod_{i\in I}d\nu_i(X_i)\right|.
$$
Use zero for an empty event. On the whole invariant space,
$$
 \boxed{\quad \|P M_h P\|\le b(h)+C_0e^{-cN},\qquad
   \|\Pi M_h\Pi\|\le \rho^{-2}(b(h)+C_0 e^{-cN}),\quad
   \Pi=1_{[\rho,1]}(P),\quad 0<\rho\le1 .\quad}                   \tag{2}
$$
This includes the vacuum. For example take $h=a(B)\prod_i h_i(B,X_i)$ with all factors bounded by one and $|\int h_i\,d\nu_i|\le1-\epsilon$, $0<\epsilon\le1$. Then $b(h)\le e^{-c\epsilon N}$. Each factor can be the sign of the anchor face action minus its median in the cap. The action has continuous distribution there. More generally (2) allows a nonproduct with small averages on the indicated fibers. Multiplying **any** band unit by this interaction has small projection back into the band in absolute norm. No division by the norm of a possibly tiny product is allowed.

## 2. Split before forgetting the common record

Given $D_0=(B,Z)$ the selected links are independent with densities
$$
 d\mu_i(x)\propto \exp(\beta F_i\cdot x)\,dx,\qquad
 F_i=\sum_{j=1}^6 u_{ij},
$$
where the six unit vectors are the four spatial staples and two temporal neighbors. Call a site regular when every $|u_{ij}-v_i|\le A/\sqrt\beta$ for a large fixed $A$. Uniformly on regular sites $\mu_i\ge a\nu_i$ for some fixed $0<a<1$. Indeed the density before normalization can be written as $\exp[-(\beta/2)\sum_j|x-u_{ij}|^2]$. On the cap it is at least $\exp[-3(A+1)^2]$. Its integral is at most $C'\beta^{-3/2}$ by retaining the anchor term, whereas the cap volume is at least $c'\beta^{-3/2}$ by the round volume element. Fix $a$ below the resulting lower ratio, and let $a_i=a$ on regular sites, zero otherwise.

At fixed $D_0$ take the sublaw for each exact mask
$$
 \prod_{i\in I}a_i\nu_i(dx_i)\,
 \prod_{i\notin I,\ i\in C}(\mu_i-a_i\nu_i)(dx_i).               \tag{3}
$$
These are positive and sum to the correct product probability. On an existing triple use independent coins with probabilities $a_i\,d\nu_i/d\mu_i(X_i)$. The normalized laws of missing coordinates survive integrating the pins, by (3). This proves
$$
 D(f)=E\operatorname{Var}(f\mid Y,Z)
 \le E\operatorname{Var}(f\mid Z).
$$
Predict from the pins by $g(L)+g(R)$ with $g=P(1+P^2)^{-1}f$. Their cross covariance on centered functions uses $P^2$, giving the first estimate in (1) as in [MS246 (1)](split246.md). Thus $D$ is the form of $1-K$ on the row for the reversible positive semidefinite update drawing the mask and replacing the dropped coordinates independently. Individual lower bounds on erasure probabilities would not prove this.

## 3. The cost of small masks under two different weights

Let $J$ mean fewer than $N/2$ regular sites. On $J$, for every possible $X_C$, more than $N/2$ sites have one of the six incident actions above $A^2/8$ by the triangle inequality through $X_i$. Hence one of the six lists has at least $\lceil N/12\rceil$ such actions. Faces in each list are distinct. By AC245 the marked operator norm for $k$ specified actions above that threshold is at most $\exp[(C_*-A^2/16)k]$, using ST227 at coefficient $1/2$. For a spatial event $E$ the operator is $P^{1/2}1_EP^{1/2}$, for a temporal event the transition with the event inserted on that crossing. In both cases work on invariants. These bounds follow by repeating the mark in the ordinary trace and taking roots at fixed cutoff, with distinct faces at each step. For unions use form order for spatial marks, entrywise domination tested on absolute values for crossing marks. Summing over at most $6\cdot 2^N$ choices gives $O(e^{-c_1 N})$ for large fixed $A$.

Under weight $|f(X)|^2$ this costs $O(e^{-c_1 N}+W)$ by [ME246 §4](mask246.md). For a spatial list compare $f$ with $P^{1/2}f$, whose squared discrepancy is at most $W$. For one crossing use the symmetric marked pairing with $f$ plus half the marked squared difference, at most its norm plus $W$. Charge the energy **once per list**. Off $J$ the mask size given $D_0$ dominates a binomial with $\lceil N/2\rceil$ trials of parameter $a$, so $|I|<aN/4$ has probability at most $e^{-aN/16}$. This estimate precedes the $f^2$ tilt. To use it there put $g_0=E[f\mid D_0]$. Apply $|f|^2\le2|g_0|^2+2|f-g_0|^2$ and $E|f-g_0|^2\le2W$. This proves (1) after decreasing $c$.

Under weight $|u(L)v(R)|$ for arbitrary invariant units **no energy error enters**. For $J$ the three possible positions of the list have operators $P1_EP$, $P_E P$ and $P P_E$, with $P_E$ the corresponding marked transition. Each has norm at most the marked bound above. Off $J$ apply the conditional binomial estimate directly since the weight is exterior, of mean at most one. On large masks integrate by (3) before taking absolute values in the signed pairing. This gives (2) by duality and by inverting $P$ on its band. The estimates hold for the seven flat charges and the neutral space together.

## 4. What can still be hidden

For $m$ bonds per physical unit, $\rho=e^{-b/m}$ at fixed $b$, $N\gg\log m$, (1) costs $O_b(1/m)$ in squared norm even on unit vectors obtained after arbitrarily long waits inside the band. No specific running of $\beta$ is required. On a slowest centered invariant eigenunit of eigenvalue $e^{-E}$ it gives $D\le\tanh E$. A lower $\sum_C D_C\ge d/m$ on this unit for the six colors would give $mE\ge d/6$. This forces loss over any fixed physical increment on the entire complement after any wait. No such lower follows from the count of masks.

For a selection warning, let a fair sign $Z$ have two independent binary children conditionally on it. Give each child probability $3/4$ of one at $Z=+$, $1/4$ at $Z=-$. Split off half the fair law from each. Given $I=\{1\}$ the other child identifies $Z$ exactly because its residual is deterministic. Under an independent mask and the same retained value the posterior success is only $3/4$. In either case the mask alone has the same probability. Formula (3) cannot be replaced by ordinary fixed-set conditioning.

A rate control uses independent standard normal coordinates $X_j$ with stationary Gaussian transitions of correlation $r_j=e^{-g_j/m}$. Given both neighboring rows the variance in slot $j$ is $(1-r_j^2)/(1+r_j^2)$. Append as many fully refreshed fair bits as normal coordinates and split each bit at constant probability. The replacement that uses only these bits has positive density and zero loss on each slow coordinate, even in the gapped case. This comparison has no Wilson locality or cap hypothesis and tests only the inference from projection and mask density.

Take $0<|j|_\infty\le L_0$ in three dimensions, $g_j=1+2\pi|j|/L_0$ or $2\pi|j|/L_0$, with $|j|$ Euclidean, $L_0\to\infty$. Retention over one physical unit on the slowest direction is $e^{-\min g_j}$. In the latter case even the upper $\tanh E$ rules out the decisive lower. At $\tau\sim C_*\log L_0$ log heat is $-\sum_j\log(1-e^{-\tau g_j})$ by the Hermite basis, as refreshed bits add only the constant. It tends to zero in the first case for $C_*>3$ and is at least $c(L_0/\tau)^3$ in the second by taking $0<|j|_\infty\le L_0/(12\tau)$. Thus the massless control fails [GA30.5](activation30.md#limits-and-discrimination). An extra independent static bit changes log heat by $\log 2$ but violates contraction. On a separate countable product $g_j=1/j$ the unit normalization of $\sum_{j\ge1}2^{-j}X_j$ has retention tending to one over each further fixed duration after diverging waits. The weight of every fixed prefix after normalization tends to zero by comparison with a slower term.

## 5. Tensor steps, costs and decision

Used [the OpenAI reading](reading-openai.md) and [originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) at d8a83e95f2784780115951f4e26343f0de305676. Read Euclidean build/intro.tex 58–103 on a common index versus three private indices, and the following build/main.tex passages. Arithmetic 440–498 restricts to disjoint identity blocks before using a minor. Adelic 402–460 subtracts one product inequality from the sum of local upper bounds. Simultaneous 923–1004 computes each signed summand in two ways before balancing at the midpoint. Dedekind 5832–5905 subtracts dummy pressures and counts surviving powers by extracting the private row coefficient. In (3) the common record is kept fixed, the private alternatives expanded simultaneously, and the same sublaws evaluated with exterior and interior weights separately. A cut-rank estimate alone does not give a normalized common component. No minor divisibility, compatible arithmetic height or number-field result is imported.

Separately read [Levent Alpöge's outline](https://alpo.ge/remark.pdf) pp. 3–4, items 8–10, 12, 14–16 on iterated theta lifts, multiplicity, costs and averaging a common Bessel period across characters. See [the earlier record](reading-alpoge.md), the distinct December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M29208 24–67 (shares), M71675 38–90 (independence, residues and distances), M56340 20–63 (square-scale comparison under auxiliary inputs), M62381 62–113 (rounding), M98999 60–111 (nonnegative subset, then displacement), M13249 18–55 (conditional assembly). No archive comparison or Lean replay. The subset comparison here likewise uses positivity after averaging on a shared law. The arithmetic hypotheses supply no Wilson input.

Each of $l$ independent experiments uses its own normalized triple with two Perron ends, $\lambda^{-2}$, $N$ coins and, to measure $D$ by half a squared difference, a fresh independent draw on the $|I|$ caps. Conditional reuse of $Y$ replaces a product of means by a mean of powers. If $|f|\le H$ and $D>0$, $\lceil2H^2/(D\epsilon^2\eta)\rceil$ independent trials suffice by Chebyshev for relative error $\epsilon$ with failure probability $\eta$. No uniform sampler or bound on rare unit readings is assumed.

At main de138ed5e845d9bce916d6c91d4e20b413fc55f6 targeted searches for Wilson minorization, Wilson mask and random erasure, and an open Wilson PR search yielded no matching estimate among returned hits. Compare [Caputo, Chen and Parisi](https://arxiv.org/pdf/2503.19419), §2 (2.6), §3.7 proof of Theorem 2.6. Their averaged block projections have prescribed weights and their entropy estimate uses a uniform tilted spectral independence bound in the tree uniqueness regime. Neither is justified here. [Finite checks](split249.py) include the selection failure. Same-family argument and review only.

**Decision.** Retire the small erasure density as a restriction on this posterior split. Test a lower on all six losses on the actual slowest unit, allowing that latent labels can defeat this sufficient test even for gapped dynamics. Keep the fully integrated ends of [HM248 §5](hide248.md), neutral physical contraction and GA30.5 live. No interacting match, unselected vacuum uniqueness, physical gap or general group result follows.
