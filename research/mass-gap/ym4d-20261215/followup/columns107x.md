# CA107x. Local Wilson scans, reversals and restarted histories

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, working argument. Same-family exploration. Independent verification open. Uses [CT107 §1](clock107.md) on the infinite stationary path at finite spatial size and coupling. Only the extension to complete columns uses [VC107 (1)](volume107.md). No framework, empirical input or matched trajectory assumed.

## 1. A retained row charges an entire run, even for deterministic rotations

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, periodic spatial side $n\ge8$, infinite stationary time first. Include the temporal links. Write $P$ for the positive self-adjoint Perron-normalized spatial row transition, $d(f)=\langle f,(I-P)f\rangle$ for real row tests, and
$$
 D(f)=\tfrac12 E(f(X^{\rm last}_0)-f(X^{\rm first}_0))^2 .
$$
All experiments start at stationarity. Between consecutive runs redraw an independent two-sided history given just the current row zero. Prescribe the schedule independently of the fields. Each run induces a contraction $K_i g(x)=E[g(Y)\mid X=x]$ on row space, with $X,Y$ its initial and final rows. The restart makes the row transition the product of the $K_i$.

Suppose for each run there is a coupling of its actual pair $X,Y$ to a **common** row $Z$ such that both $(X,Z)$ and $(Y,Z)$ have the stationary physical joint law at lag $u_i\ge1$. No conditional independence given $Z$ is required. Then for all $f$,
$$
  D(f)\le (2+\sqrt 2)^2\,d(f)\sum_i u_i .                           \tag{1}
$$
For $F=P^{u_i}h_i$ use
$$
 \langle F,(I-K_i)g\rangle
  =E[(h_i(Z)-F(X))(g(Y)-K_i g(X))].
$$
The two squared norms on the right are $\|h_i\|^2-\|F\|^2$ and $\|g\|^2-\|K_i g\|^2$. Take $U=\max_i u_i$, $F=P^U f$, $h_i=P^{U-u_i}f$. The former cost is at most $2u_i d(f)$. Telescope the product, applying the rightmost contraction first, with $g$ each successive intermediate vector starting from $F$. The latter costs telescope to $\|F\|^2-\|K_1\cdots K_R F\|^2\le2D(F)$. Hence $D(F)\le4d(f)\sum u_i$. The square root of $D$ is a seminorm and $D(f-F)\le2\|f-F\|^2\le2U d(f)$, giving (1). This argument does not invert $P$ or require a rank cutoff. Even when every underlying move is a posterior redraw, the independent restarts still matter for the product on **row** space.

**Actual Wilson application.** At each move, take a fixed collection of disjoint finite sets of links which share no plaquette between different sets. Call these sets blocks. Within each block use any kernel preserving its Wilson conditional law, possibly deterministic or nonreversible, depending only on its contents and incident plaquettes. Use independent randomness across blocks, or an exogenous common choice for which conditional invariance holds at every fixed choice. Include on a time axis both endpoints of every link in the block and every plaquette meeting the block at a link. Suppose this support has diameter at most $b_t\ge1$ for each updated block at move $t$. Spatial size inside a block is unrestricted.

Trace the fixed output row backwards through a run. At each move retain only those updates with an output needed by the current list and enlarge the list by their input supports. Other outputs on the list pass through. Each retained update is still a full conditional-law preserving move. The truncated run has the same initial and final row pair by construction, and still preserves the entire Wilson law by conditional product structure. At finite $n$ the list at each stage is finite. The row at $u_i=1+\sum_{t\text{ in run }i} b_t$ stays untouched in this truncated run. Use it as $Z$. This also covers simultaneous changes on every other time slice. No globally untouched row of the original run need exist. A rule inspecting remote fields for its choice of rotation would require enlarging the input support.

A concrete case takes a coface-independent color of spatial links, across time as well as space. Write $H$ for a link's sum of six oriented staples in unit quaternions. For $H\ne0$ the map
$$
 x\longmapsto 2(\widehat H\cdot x)\widehat H-x
$$
preserves both Haar and $\exp(\beta H\cdot x)$ at fixed exterior. Use the identity when $H=0$. This is an exact conditional involution. Use $b_t=2$ for these simultaneous moves. One can mix in a fresh posterior for that color with probability $\eta$, even taking $\eta=0$. A fixed finite coloring covers all spatial links as in [KT28 §3](kinetic28.md). A sweep repeated $s$ times, with any number of independent restarts between moves after dropping empty runs, therefore costs $D(f)\le C s d(f)$. The bound allows genuine motion on the scale $s\asymp j$ even for pure involutions. It gives no lower bound there.

## 2. A second bound for noisy moves, collective blocks and complete columns

Here the moves may use a more general record $A$ drawn by a prescribed channel on the path. Within its true posterior let $Q$ be any stationary Markov kernel, preserving the record. In the joint $L^2$ space impose
$$
 \|(I-Q)g\|^2\le \Gamma(\|g\|^2-\|Qg\|^2).                          \tag{2}
$$
The fresh posterior has $\Gamma=1$. If the contraction on conditional mean-zero functions has norm at most $1-\eta$, take $\Gamma=(2-\eta)/\eta$ by splitting off the conditional mean. This includes a mixture of any posterior-preserving move with a fresh posterior at probability $\eta>0$. For a pure involution (2) may fail for every finite $\Gamma$.

Write $V_A(F)=E\operatorname{Var}(F\mid A)$ and $K$ for the induced path kernel. Lift tests to the joint space by ignoring $A$. Subtract the conditional mean of $F$ against $(I-Q)g$ and compress $Qg$ to the initial path. Cauchy and (2) give
$$
 |\langle F,(I-K)g\rangle|
 \le \sqrt{\Gamma V_A(F)}\sqrt{\|g\|^2-\|Kg\|^2}.
$$
The same product telescoping as in §1 gives path endpoint loss at most $2\sum_t\Gamma_t V_{A_t}(F)$. This allows noncommuting, nonreversible moves. It reproduces the endpoint order of [PS105 (1)](period105.md) for independent posterior redraws. A history restart is itself one more projection.

Use $F=M^{-1}\sum_{h=0}^{M-1} f(X_h)$. The following costs $w_t$ satisfy $V_{A_t}(F)\le C w_t d(f)/M$.

* For collective updates it suffices that, given the actual record, rows at distances at least $L_t\ge1$ be conditionally independent in pairs. Use $w_t=L_t^2$. Indeed $E\operatorname{Var}(f(X_h)\mid A_t)\le E(f(X_h)-f(X_{h+L_t}))^2\le 2L_t d(f)$ by the conditional independence and spectral calculus. In the variance sum there are at most $M(2L_t-1)$ nonzero terms, each bounded by $2L_t d(f)$ after averaging. For the fixed blocks above take the whole retained complement as record and $L_t=b_t+1$. For a single coface-independent color use $L_t=1$. Adaptive selection is covered only if the true posterior including the selection likelihood still has the stated independence.
* For the complete spatial columns of [IC106 §1](tensor106.md) take $w_t=\log^2(2+\beta)$, by [VC107 (1)](volume107.md) on the actual new exterior. This cost is uniform in $n$. Temporal-only moves fixing $F$ can be omitted from the telescoping sum if stationary.
* For a fresh history given the present row zero use the separate bound $V_A(F)\le\|F-f(X_0)\|^2\le(M-1)d(f)$ by Jensen and the spectral increment inequality.

Consequently for $R$ nonempty runs separated by $R-1$ restarts,
$$
 D(f)\le C d(f)\inf_{M\ge1,\ M\in\mathbb Z}
 \left[R(M-1)+\frac{\sum_t\Gamma_t w_t}{M}\right]
 \le C' d(f)\min\{W,\sqrt{RW}\},\qquad W=\sum_t\Gamma_t w_t .       \tag{3}
$$
Use the seminorm triangle bound to return to $f(X_0)$ and choose $M=1$ or $\lceil\sqrt{W/R}\rceil$. The restart cost is genuine. Applying the same averaging test on each run while ignoring the changes of history would miss it.

For $N=Rk$ bounded-size-in-time local moves with common damping $\eta$, (1) and (3) give
$$
          D(f)\le C d(f) R\min\{k,\sqrt{k/\eta}\}.                     \tag{4}
$$
Use only the first term at $\eta=0$. In particular for $N\asymp j$ and any surviving centered unit directions with $d(f)=O(1/j)$ a fixed positive lower bound requires $k\eta=O(1)$. With fresh complete columns and $N\asymp j/\log(2+\beta)$, (3) requires $R\gtrsim N$ under the same survival hypothesis. The finite-range argument in §1 does not apply to complete columns. These are necessary conditions. Nothing here makes many independent restarts sufficient for Wilson contraction.

## 3. Sharp dependence on noise and restarts in a changed law

Take a stationary variance-one Gaussian chain with one-step correlation $e^{-\mu}$, $\mu>0$. On the skeleton of spacing $L\ge1$, write $m=L\mu$, $\lambda=e^{-m}$, $a=\operatorname{sech}m$. Alternate parity, starting with even skeleton sites. At each active site the conditional law given the other parity is normal with mean $B=a(x_{i-1}+x_{i+1})/2$ and variance $v=\tanh m$, independent across active sites. Use fresh independent standard normals $G_i$ and replace
$$
 x_i\longmapsto B-q(x_i-B)+\sqrt{(1-q^2)v}\,G_i,\qquad q=1-\eta\in[0,1].
$$
For $L>1$ also redraw all intermediate bridges given the new skeleton. This preserves the full path law by disintegration. Equivalently condition on the inactive skeleton and use the independent intervals between consecutive inactive sites. Their lengths are $2L$. The contraction on the conditional mean-zero space is at most $q$ by the Hermite basis on the active sites and projection off the bridges. Thus (1) and (3) give (4) with an extra factor $L$.

Take odd $k=2N+1$ moves per run. Put $H_k=\min(k,\sqrt{k/\eta})$, with $H_k=k$ at zero noise. If $mH_k\le c$ for a sufficiently small absolute constant, the infimum of $D$ over **all** centered unit row tests satisfies
$$
                  \inf D\asymp \min(1,RmH_k).                        \tag{5}
$$
In particular neither the exponent of $\eta$ nor the cost of changing histories in (4) can be reduced in general.

To see this, let $u_t(i)$ be the covariance of the current value at a site updated at step $t$ with the original value at zero. Use $u_{-1}(i)=u_0(i)=r_i=e^{-m|i|}$ for the starting parities. Extend the recurrence to all $i$ algebraically. The values on the updated parity are unchanged by this extension. For $v_t(i)=r_i-u_t(i)$,
$$
 v_t(i)=\tfrac12(1+q)a[v_{t-1}(i-1)+v_{t-1}(i+1)]-qv_{t-2}(i)
             +(1+q)\tanh m\,\mathbf1_{i=0}.
$$
Both initial differences vanish. The source follows from $r_i-a(r_{i-1}+r_{i+1})/2=\tanh m\,\mathbf1_{i=0}$. As formal power series, summing the time recurrence and taking the spatial constant coefficient yields
$$
 \sum_{t\ge1}v_t(0)z^{t-1}
 =\frac{(1+q)\tanh m}{1-z}
   \left[(1-z^2)(1-q^2z^2)+(1+q)^2\tanh^2 m\,z^2\right]^{-1/2}.       \tag{6}
$$
Indeed the spatial resolvent is the inverse of $1+qz^2-(1+q)az(y+y^{-1})/2$. Its constant term uses $\binom{2h}{h}$ at even powers and zero at odd powers.

Write $B(w)=[(1-w)(1-q^2w)]^{-1/2}$ and $S_N=\sum_{i=0}^N[w^i]B$. For $c_i=4^{-i}\binom{2i}{i}\asymp(i+1)^{-1/2}$,
$$
 S_N=\sum_{i+h\le N}c_i c_h q^{2h}\asymp
 \sqrt{N+1}\min\{\sqrt{N+1},\eta^{-1/2}\}\asymp H_k.
$$
Bound above by the full square and below by the square up to $\lfloor N/2\rfloor$. For the weighted sum use its infinite value $(1-q^2)^{-1/2}$ when $q<1$. For the lower bound keep $h\le1/(4\eta)$ when $\eta\le1/2$ and use the constant term for larger $\eta$.

With $\delta=(1+q)^2\tanh^2m$, the bracket to power $-1/2$ in (6) is $B(w)(1+\delta wB(w)^2)^{-1/2}$ at $w=z^2$. The error in its sum of coefficients through degree $N$ relative to $S_N$ is at most $\sum_{h\ge1} c_h(\delta S_N^2)^h$, by nonnegativity before taking the alternating sum. This is below $1/2$ for small enough $mH_k$. Therefore $1-u_k(0)\asymp mH_k$, with $0<u_k(0)<1$. The restarted endpoint pair is jointly standard Gaussian of correlation $u_k(0)^R$ by independence given the retained row. Its centered Hermite eigenvalues are the positive powers of this correlation. This proves (5), including normalized tests after arbitrary waits.

## 4. Even deterministic parity moves can miss a massive signal

An adverse comparison shows why attaining (4) needs actual Wilson input. Take $M$ even labels and a distinct symbol $*$. Give $*$ mass $p\in(0,1/2)$ and each label mass $(1-p)/M$. Write $\Pi$ for complete refresh from this law. From a label, $P_0$ keeps that label with probability $1-p$ and goes to $*$ otherwise. From $*$ use $\Pi$. The kernel is reversible by direct balance. It acts by $1-p$ on the zero-sum label space extended by zero at $*$, by one on constants and by zero on the remaining line. Use
$$
 P=(1-p^2)P_0+p^2\Pi
$$
for strictly positive entries and a positive semidefinite transfer. The balanced sign $f=\pm1$ on the two label halves, $f(*)=0$, has variance $1-p$ and eigenvalue $(1-p^2)(1-p)$.

Predict $f(X_0)$ by the sign of the single distinct label seen at $-1,1$ when there is exactly one such label, and zero otherwise. Under $P_0$, given a middle label, the only error is two erasures, of probability $p^2$. Given a middle $*$, the probability of error is $2p(1-p)+(1-p)^2/M$. Here the two neighbors are conditionally independent by reversibility and the Markov property. Under $P$ use the same comparison except on a refresh coin at either neighbor, of probability at most $2p^2$. The predictor's failure probability is therefore at most $11p^2+p/M$.

For **any stationary** update keeping these two neighbors fixed, a sign change needs a predictor failure at one end. This uses only the unchanged predictor and the two stationary marginals. If the update keeps row zero fixed it cannot change the sign. Thus for $s$ prescribed moves each of either type, including pure conditional rotations and arbitrarily many row-zero history restarts,
$$
          D(f/\sqrt{1-p})\le 4s(11p^2+p/M)/(1-p).                     \tag{7}
$$
Use a union over sign changes and the maximum squared difference four. No independent-noise lower bound enters. The same conclusion holds for random choices if each actual intermediate law is stationary and the move types above exhaust the possibilities.

Take $p=E/j$, $E>0$ fixed and $M\ge j$ even. Then the physical centered norm to power $j$ tends to $e^{-E}$, yet (7) vanishes at $s=O(j)$. There is a nontrivial gapped limit in this changed model. For dyadically growing $M$ identify labels with successive equal subintervals of $[0,1]$. Map a bounded dyadic step test to its label values, with its mean at $*$. Norms and products converge since the erasure mass vanishes. Centered tests are exact eigenvectors, so at $\lfloor tj\rfloor$ the limiting transfer on this dense class is $\Pi+e^{-Et}(I-\Pi)$ with Lebesgue refresh. The one additional erasure line has zero one-step eigenvalue. This limit has simple vacuum and edge $E$. A block changing adjacent times together need not keep the predictor fixed. Accordingly (7) is specific to the single-time or separated-parity updates, including those working in §3 at $L=1$.

### 4b. A massive comparison defeating even collective blocks of increasing length

There is a stronger obstruction in another changed law. Fix any integers $1\le L=L_j\le j$. One can have a strictly positive reversible transition with strictly positive spectrum, a single nonconstant mode of limiting physical energy four, and all other energies escaping to infinity. Yet every stationary update retaining **some** earlier and some later row at distances at most $L$, or retaining row zero itself, costs at most $O(j^{-5})$ in probability of changing the slow sign. This covers deterministic and noisy updates, arbitrary restarts at row zero and masks with no fixed choice of the two retained positions. For $L=o(j)$ even the full physical heat trace at every fixed positive time converges to that of the two-state limit.

Put $d_*=j^8$, $N=(2d_*)^{12L}$ and take $d_*$ independent uniform permutations $S_a$ of $N$ symbols. From a row $(x,\sigma)$ with $\sigma=\pm1$, kernel $Q$ picks one of $S_a,S_a^{-1}$ uniformly among all $2d_*$ choices, applies it to $x$, and multiplies $\sigma$ by $e_a$, where $e_a=-1$ for $a\le d_*/j$ and $+1$ otherwise. It is symmetric under uniform measure. For $\alpha=N^{-1}$ take
$$
                P=(1-2\alpha)Q^2+\alpha I+\alpha\Pi,                 \tag{8}
$$
where $\Pi$ refreshes the whole row uniformly. Its sign eigenvalue is $(1-2\alpha)(1-2/j)^2+\alpha$.

Choose the permutations to meet both of the following requirements. We give the probabilistic existence proof to keep the large-degree and large-radius limits explicit.

1. On functions with zero sum over $x$ at each sign, $Q$ has norm at most $1/j$. In the two sign parities it is the average of the independent self-adjoint contractions $A_a=(S_a+S_a^{-1})/2$ on the mean-zero symbol space, weighted either by all ones or by $e_a$. Each has mean zero there. In the expected trace of power $2k$ of such an average, words with a singleton index vanish by independence. At most $k$ indices occur in any remaining word, so at most $k d_*^k k^{2k}$ words remain, each trace bounded in modulus by $N$ before normalization. The failure probability in either parity is at most $Nk(j^2 k^2/d_*)^k$ by the even power. At $k=j^2$ this tends to zero uniformly in $L\le j$.
2. Except on a fraction at most $j^{-8}$ of roots, all reduced words of length at most $4L$ in the directed generators, including the empty word, lead to distinct symbols from the root. Explore the reduced word tree from a uniform root, skipping the inverse of the entering edge. Before a collision every directed query at the vertex being explored is fresh except that skipped inverse. Expose a permutation or inverse value uniformly among its still available choices. There are at most $B=2(2d_*)^{4L}$ vertices and queries up to a fixed factor. The collision probability is at most $B^2/(N-B)$ by exposing up to the first hit on a seen vertex. It is $O((2d_*)^{-4L})$, so Markov's inequality gives the claimed exceptional fraction with probability tending to one.

Fix any such choices. For each $1\le a,b\le L$, predict $\sigma_0$ from rows at $-a,b$. Except for probability at most
$$
        j^{-8}+2\alpha(a+b)+\frac{2(a+b)-1}{2d_*}=O(j^{-7}),          \tag{9}
$$
the initial symbol is a good root, all $a+b$ transitions use $Q^2$, and the $2(a+b)$ directed letters never immediately backtrack. Their word is therefore reduced. The terminal symbol identifies this word uniquely from the initial symbol. Apply its first $2a$ sign multipliers to the initial sign. Default to $+1$ if uniqueness fails. This produces a deterministic predictor for every fixed pair of positions on the original stationary path.

If a move keeps one such pair intact, changing the sign forces a predictor error before or after the move at some pair. Union over the $L^2$ possible pairs at both stationary marginals. This gives the asserted $O(j^{-5})$ probability, without conditioning on the adaptive choice. Row-zero restarts never change the sign. Even $O(j)$ moves give vanishing loss on the normalized sign and on every normalized wait of it. In particular moving from a single-site bridge to two or many consecutive sites does not solve the comparison problem from positivity and the physical spectrum alone.

The centered complement to the sign has norm at most $2/j^2$ under (8), whereas the sign to power $\lfloor tj\rfloor$ survives with multiplier tending to $e^{-4t}$ for every $t>0$. The constant and the sign span a fixed two-state algebra and its stationary transitions are exactly the corresponding two-state chains. Thus there is no other finite-energy sector even in operator norm on the complement. If $L=o(j)$, the remaining heat is at most $2N(2/j^2)^{\lfloor tj\rfloor}\to0$. No such all-time heat assertion is made here for $L=j$. This comparison has no Wilson plaquette law. The predictor uses a high-entropy symbol that disappears from the finite-energy limit.

## 5. Decision and scope

For example, take $L=1$ and $\mu=E/j$ with fixed $E>0$. In a single run at odd $k\sim c_E j$ with $c_E>0$ small, exact reflection has a fixed positive all-test margin while fresh parity heat baths have vanishing margin. With one fresh history per move and $R\sim j$, even the heat bath has a fixed margin. Replacing $E$ by $E_j\downarrow0$ loses both positive margins. The Gaussian control changes the law. A fixed massless example is the product of independent such chains with $E_i=1/i$, taking increasingly many coordinates at finite cutoff. The upper on the last linear coordinate suffices to destroy a uniform margin. The finite-dimensional distributions in each fixed set of coordinates at physical lags converge to those of stationary Ornstein–Uhlenbeck processes. On their countable product the finite-support Hermite products are complete, the vacuum is simple and the positive spectrum accumulates at zero.

For the Wilson test choose bounded-range six-staple involutions with $O(1/j)$ damping over $O(j)$ moves, or independently regenerate the two-sided history after each short posterior sweep. Check the **infimum over centered unit row functions** for the resulting product, including directions localized on exceptional configurations. First test whether a balanced finite-valued slow reading can be predicted from the two adjacent rows with error $o(1/j)$ as in (7). If so, the one-time rule fails. Before using larger blocks, test prediction across the proposed block length on the actual Wilson law, in view of (9). A uniform positive margin on an $O(j)$ right-hand cost in (1) or (3) gives $1-\|P|_{1^\perp}\|\gtrsim1/j$, hence a physical loss at $aj\to D_0>0$. Conversely an $o(j)$ cost fails even on a massive surviving mode as in CT107. At finite cutoff all these bounds hold on normalized survivors of arbitrary waits. No Wilson lower bound, nontrivial total matching as $a\downarrow0$, $an\to\infty$, or simplicity of the full limiting vacuum follows here.

**Comparison checked.** [KT28 §§1–3](kinetic28.md) uses fixed-time neighbors and disintegration over coface colors. [PS105 §1](period105.md) uses forward and reverse martingale differences for fresh posteriors. Eberle and Lörler, [Theorem 11, proof (22) and Remark 12(i), printed p. 15](https://arxiv.org/pdf/2402.05041#page=15), test a lifted generator on a low-energy vector and use contraction for the first-order lift variant. Their semigroup relaxation statement does not give (1)–(4) for a time-dependent scan. Here the second norm in the product estimate telescopes, and a retained physical row controls every run separately. No outside mixing estimate imported.

The companion Python check uses rational noncommuting circulations at a common retained row, a six-staple reflection, direct wave recurrences against (6), explicit erasure triples, decoding at a single tree root and the powers in §4b. These finite checks do not establish asymptotics.

[Finite checks](columns107x.py) and [recorded output](COLUMNS107X.txt). These test identities and controls only.
