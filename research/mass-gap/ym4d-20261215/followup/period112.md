# RP112. Common-prefix excess on ordinary Wilson histories

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working proof, independent review open. Continue [RP111](period111.md), [CP110](period110.md), [SI111](shared111.md) and [GA30](activation30.md). Two uses of a change of measure are important here. The first localizes the **predictable** diagonal excess at logarithmic plaquette cost even for exponentially small purity. The second gives a nonnegative unbiased read at the sharp threshold without a deterministic draw cap, a lower bound on purity or a bias correction. Neither bounds the late physical pressure.

## 1. One full history and two periods

Use the pure isotropic Wilson SU(2) torus of RP111 with probability Haar, spatial side $s\ge4$, $V=s^3$, even period $B\ge4$, $\beta\ge2$, $\log\beta\le BV$. Include temporal gauge integration and the spatial halves in $T$, let $R=T/\|T\|$, $G_B=\log\operatorname{Tr} R^B$, $\Delta=2G_B-G_{2B}$, $L=e^{\Delta/2}$, $P_B=L^{-2}$. Thus $G_B\le\Delta\le2G_B$. Draw $X$ from the ordinary period-$B$ row $P(dx)=T^B(x,x)dx/\operatorname{Tr}T^B$. Use the tree, three wrap seeds, and $2V-2$ triangular links of CP110 §2, in that order. Each triangle closes its own spatial plaquette, of cost $H_i(u)=\beta(1-\operatorname{ReTr} U_{p(i)}(v,u)/2)$ at the previous prefix $v=X_{<i}$. Set $H_i=0$ on seeds. Tree factors are one. All preceding pins, including tree and seeds, stay in the experiment.

At $v$, $p_i$ is the next ordinary density. On a fresh $2B$ circle pin the same $v$ on **both** opposite rows. Write $Q_i$ for the next pair's joint density, $q_i$ its common marginal, $f_i(u)=Q_i(u,u)/q_i(u)$. These are density disintegrations. With the quarter rows held, both halfway readings have the same conditional density $a_Z$. The quarter-row law is tilted by the square of the prefix likelihood. Hence $q_i=E a_Z$, $q_i f_i=E a_Z^2$ at each argument. In particular $f_i\ge q_i$. Independent exteriors would change this identity.

Write $d_i=\sqrt{q_i f_i}$, $b_i=\sqrt{q_i/f_i}$, evaluated on the anchor when no argument is given. By [RP111 (1)–(2)](period111.md), $d_i/p_i=\sqrt{c_{vi}/c_v}$ where $c_v$ is the purity of the conditional mean projector onto the normalized half-bridge, $vi$ means the prefix with the current reading appended, $c_\varnothing=L^{-2}$ and $c_{\rm end}=1$. Thus
$$
 \prod_i d_i/p_i=L,\quad P\prod_i b_i=L^{-1}W,\quad
 E_P[\prod_{j>i} b_j\mid X_{\le i}]=\sqrt{c_{vi}},             \tag{1}
$$
where $W$ uses transitions $q_i$ and $W\le LP$. The last identity follows by the same telescoping from the given child. For **any** nonnegative transition densities $h_i$ chosen from the preceding history with mass at most one,
$$
 E_P\prod_i h_i(X_i)/d_i(X_i)\le L^{-1},                       \tag{2}
$$
with equality for probability transitions. Indeed the integral is $L^{-1}$ times the total mass of the successively applied transitions.

Use the Wilson estimates of CP110 §§2–3 and RP111 (5). With $b_*=C_0\beta^{3/2}$ sufficiently large, $p_i,q_i,f_i\le b_*$. For triangular indices and any subset $J$,
$$
 E_P e^{H_i/2}\le C,\quad E_P e^{\sum_{i\in J} H_i/6}\le C^{|J|},
 \qquad \int b_* e^{-aH_i(u)}du\le C_a\quad(a>0).             \tag{3}
$$
The middle inequality uses positive-transfer replication in all four directions for a single orientation and Hölder for the three orientations. Distinct closing faces matter. The last integral is uniform over all prefixes by translated Haar. No independent plaquette assumption enters.

## 2. Localization with a multiplicative error

Take $\ell\ge1$, $A_i=\{u:H_i(u)\le\ell\}$, the whole group on seeds. Put
$$
 e_i=\int_{A_i}(d_i-q_i)du,\quad J_i=\log(1+e_i),\quad
 J=\sum_i J_i,\quad D=E_P e^{-J}.
$$
These functions depend on all preceding readings and the integration variable is fresh. The integrand is the excess $\|a_Z(u)\|_2-Ea_Z(u)$ in SI111 §4 under the **current** common posterior. On a triangle
$$
 0\le e_i\le\tfrac12\int_{A_i}(f_i-q_i)du,\qquad
 e_i\le\sqrt{b_*|A_i|}\le C(1+\ell)^{3/4}.                       \tag{4}
$$
Use arithmetic-geometric means, then Cauchy and the SU(2) cap volume. On each seed $e_i\le C e^{-cs/\beta}$ when $s\ge\beta$ by CP110 (3a), since the proof there bounds both densities uniformly before triangular conditioning.

For every fixed $0<\varepsilon\le1$,
$$
 \boxed{\quad 0\le D-\sqrt{P_B}\le CV e^{-\ell/2},\qquad
 D^{1+\varepsilon} e^{-C_\varepsilon V e^{-\varepsilon\ell/24}}
                     \le\sqrt{P_B}\le D .\quad}                    \tag{5}
$$
First use the probability transition $h_i=(1_{A_i}d_i+1_{A_i^c}q_i)/(1+e_i)$ in (2). This gives the exact formula
$$
 \sqrt{P_B}=E_P\left[e^{-J}\prod_{i:H_i(X_i)>\ell} b_i\right].
$$
The union bound and (3) give the additive error. By itself this error can swamp an exponentially small root.

For the other bound put $a=\varepsilon/12$ and replace $q_i$ in the outside part of the numerator by $b_*e^{-aH_i}$. Its outside integral is at most $z=C_\varepsilon e^{-a\ell/2}$ by (3). Divide now by $1+e_i+z$ on triangles, leaving the seed transitions unchanged. These are subprobabilities. Since $d_i\le b_*$, (2) gives
$$
 L^{-1}\ge e^{-2Vz} E_P e^{-J-aT_\ell},\qquad
 T_\ell=\sum_i H_i(X_i)1_{H_i(X_i)>\ell}.
$$
Expand the product for $E_P e^{T_\ell/12}$ after bounding each excess over one by $e^{-\ell/12}e^{H_i/6}$ on triangles. The subset bound (3) gives $E_P e^{T_\ell/12}\le\exp(CV e^{-\ell/12})$. Hölder applied to
$e^{-J}=(e^{-J-aT_\ell})^{1/(1+\varepsilon)}
 (e^{-J+T_\ell/12})^{\varepsilon/(1+\varepsilon)}$
now proves (5). Replacing a subset estimate by a one-face estimate in this step would require new justification.

For a version using only a bounded one-point read, replace $e_i$ by $u_i=\frac12\int_{A_i}(f_i-q_i)$ in any **sufficient lower** test from (5). On a triangle use a Haar-uniform $u$ in $A_i$, force the first current pin $u$ on a fresh common-prefix double circle and use the opposite link's conditional Wilson density $k_{a'}(u)$ from its sampled neighbors. Subtract the indicator of $A_i$ on one unforced common-prefix double circle, after multiplying the first read by $|A_i|$, then divide by two. The conditional mean is $u_i$ and magnitude at most $C(1+\ell)^{3/2}$. This read may have either sign. It cannot simply be put into the reciprocal in $D$.

## 3. Slow signals and the moving calibration

At [RL111 (1)–(2)](refine111.md), $s=m^{12}$, $S=s/m$, $\frac14\log m<\beta_m\le m^{25/4}$, $B/m\sim C_*\log S$ at the original first crossing. In particular $V=m^{36}$ and $s/\beta_m\ge m^{23/4}$. With $\ell=C_1\log V$ for sufficiently large fixed $C_1$, the additive error in (5) is $o(S^{-4/5})$. Thus $D\ge1/\sqrt2-O(S^{-4/5})$ is equivalent to the open RL111 purity lower. One may use just the triangular factors, retaining the seed **values** in all prefixes, at an additional $O(e^{-cs/\beta_m})$ additive cost. The same law is used throughout. No admissibility gate is inserted into the measure.

For fixed $\varepsilon$ take $C_1>48/\varepsilon$. If $P(J\le H)\ge e^{-K}$ then
$$
 G_B\le\Delta\le2(1+\varepsilon)(H+K)+o(1).                       \tag{6}
$$
Conversely $P(J\le H)\le\exp(H-\Delta/[2(1+\varepsilon)]+o(1))$. This allows exceptional sets on the ordinary path space without an absolute-error floor at a power of the volume. For example $H+K\le S^{\delta+o(1)}$, $0\le\delta<1$, would suffice for the GA30 bound at that exponent, on its bounded differenced probes. This conclusion uses no identification of the continuum vacuum.

More explicitly suppose the **infinite-time finite-spatial-volume** return $c_t$ of a bounded differenced GA30 probe with $w=O(m)$ satisfies $\liminf c_t> e^{-ET}$ at $t/m\to T>0$ for $0<E<3/C_*$. GA30.2 with $2u=B$ gives
$$
 G_B\ge 3\left[ M c_t^{B/(3t)}/(Ce)-2\right],\quad M=\lfloor s/(10w)\rfloor .
$$
Consequently for any $0<\gamma<1-C_*E/3$, $G_B\ge S^\gamma$ eventually. A nonzero limiting component strictly below $E$ yields the return premise for some sufficiently large **fixed** $T$ when its Grams match. By (6), except on probability at most $e^{-c S^\gamma}$, $J\ge c S^\gamma$. More than $c' S^\gamma/\log\log V$ distinct triangular links then have $J_i\ge c'' S^\gamma/V$, by (4), the seed bound and discarding the smaller terms first. This counts measured links on one history. It does not produce independent Wilson samples. The bounded local optimizer of RL111 need not by itself have the stated slow return.

For the massless Bose control without its zero oscillator the mode count in GA30 gives $G_B\gtrsim (S/\log S)^3$, violating the heat premise of (6) for every $\delta<1$. No Wilson row disintegration is asserted for that continuum control. For one symmetric sign transfer with spectrum $1,r$ use the full two-child split with counting measure. Then $p=q=1/2$, $f=(1+\rho)/2$, $\rho=2r^B/(1+r^{2B})$, $J=\log(1+\rho)/2$. A rate $S^{-2}$ in physical units passes the half-purity threshold and retains a centered norm tending to one. Independent copies add their $J$'s without improving this centered rate. The separate moving witness and rank argument in RL111 remain essential.

## 4. An exact reverse-order read of the sharp root

The full root, without an angular grid or localization error, has a nonnegative unbiased read $Z$ with
$$
 E Z=\sqrt{P_B},\qquad E Z^2\le C_\alpha P_B^{\alpha/2}
  \exp\left( C_\alpha (V+b_*^\alpha)/k\right),\qquad
 E\,\#\text{restricted draws}\le C_\alpha k(V+b_*^{1-\alpha})       \tag{7}
$$
for any fixed $0<\alpha<1$ and integer $k\ge1$. One unrestricted anchor is additional. On RL111, $b_*=O(m^{75/8})=o(V)$, so $k=V$ gives $O_\alpha(V^2)$ expected restricted draws at bounded second moment. The case $\alpha=1/2$ uses the square-root moment in RP111 (5) directly. The count is unconditional even when purity is unknown. This improves the deterministic censoring and bias tradeoff in RP111 (9)–(10).

**Local randomness.** Conditional on the complete anchor use independent experiments across indices and repetitions. One original trial selects the $q$ or $f$ stream fairly and accepts with probability given by the tested link's conditional density $k_{a'}(X_i)/b_*$ on a fresh restricted $2B$ circle as in RP111 §3. The $f$ stream pins the first current link as well. Success has probability $w=(q_i+f_i)/(2b_*)$. Success labels are iid with probability $z=q_i/(q_i+f_i)\le1/2$ of label $q$, independently of the geometric waiting times of mean $1/w$.

Take the RP111 §4 factor $M=U'V'$ with original trial count $C_i$. For clarity, put $a_j=4^{-j}\binom{2j}j$. In the first label sequence stop at the first $q$ or at an independent cap with survival $a_{j-1}$ to label $j$. Return its success indicator $U'$. In the second independent sequence wait through the first $f$ at label $N$, returning $V'=\sum_{j=0}^{N-1}a_j$. Thus $EU'=\sqrt z$, $EV'=(1-z)^{-1/2}$ by the binomial series and $EM=b_i$. The expected label counts are $z^{-1/2}$ and $(1-z)^{-1}$. With all expectations here conditional on the anchor,
$$
 EC_i\le C b_*/d_i,\qquad E[M^r C_i^h]\le C b_i(b_*/q_i)^h,
 \qquad r=2,3,\quad 0\le h\le2.                                    \tag{8}
$$
Indeed $1/(w\sqrt z)\le 2b_*/d_i$. Conditional on first-sequence success its label count $J'$ has mass $a_{j-1}(1-z)^{j-1}\sqrt z$ at $j$. Hence $E[(J')^2\mid U'=1]\le C/z^2$ by differentiating the binomial series twice. Since $V'\le N$ and $N$ has uniformly bounded moments through order five, conditional on success the expectation of $(V')^r(J'+N)^2$ is $O(z^{-2})$. Given these label counts the sum of geometric waits has second moment at most $2(J'+N)^2/w^2$. Multiply by $\sqrt z\le b_i$ and use $wz=q_i/(2b_*)$. The case $h=0$ follows from the same geometric moments, then Hölder gives the rest.

Independently cap **original** trials by survival $j^{-\alpha}$ through trial $j$. Return $Y=M C_i^\alpha$ on completion, zero on exhaustion. This second cap differs from the cap on labels inside $U'$. Conditioning on the uncapped experiment and using (8) gives
$$
 EY=b_i,\quad E Y^r\le C b_i g_i^{r-1},\quad
 g_i=(b_*/q_i)^\alpha,\quad r=2,3,\qquad
 E\,\#\text{trials}\le C_\alpha(b_*/d_i)^{1-\alpha}.             \tag{9}
$$
For work sum $j^{-\alpha}$ to $C_i$ and apply Jensen. Let $X'_i$ be the average of $k$ independent copies of $Y$. Then
$$
 E(X'_i)^3/b_i\le b_i^2+C b_i g_i/k+C g_i^2/k^2
                     \le (1+C' g_i/k)^2 .                           \tag{10}
$$
The three terms correspond to three different copies, one repeated pair and one repeated triple.

**One backward pass.** Number the off-tree links $1,\ldots,N_*$, $N_*=2V+1$. Regard all $X'_i$ as available in advance for the proof, and set $F_j=\prod_{i\le j}X'_i$, $S_j=\prod_{i>j}X'_i$ with empty products one. Use a **single** independent uniform $U$ on $(0,1)$. Compute in descending order. Attempt index $i$ only if $U\le\min_{j\ge i} S_j$. Every factor needed for this decision has already been computed if the run has reached this stage. On stopping return zero. On completing all stages return
$$
             Z=F_{N_*}/R_*,\qquad R_*=\min_{1\le j\le N_*} S_j .
$$
Use zero when $R_*=0$, which also forces $F_{N_*}=0$. Given all factors the success probability is precisely $R_*$. This proves unbiasedness by (1). Using a new uniform at each stage against the same cumulative minima would give the wrong answer.

For cost, condition on the anchor and average the suffix and uniform. The chance of attempting $i$ is at most $E[S_i\mid X]=\prod_{j>i}b_j$, independently of the current read. Conditional on the prefix through $i$, this upper bound averages to $\sqrt{c_{vi}}\le\min(1,d_i/p_i)$ by (1). Therefore the cost at $i$ is at most
$$
 C_\alpha k E_P[\min(1,d_i/p_i)(b_*/d_i)^{1-\alpha}]
       \le C_\alpha k E_P(b_*/p_i)^{1-\alpha}.                     \tag{11}
$$
For a triangle the last expectation is at most
$(E_P e^{H_i/2})^\alpha
 (E_P e^{-\alpha H_i/(2(1-\alpha))} b_*/p_i)^{1-\alpha}\le C_\alpha$
by Hölder and (3), integrating the current pin against $p_i$ in the second factor. On a seed use $b_*^{1-\alpha}$ by probability Haar. This proves the cost in (7). Averaging the actual trial cost before the suffix test would lose the factor that cancels a rare small $d_i$.

**Squared read.** Given the preassigned factors,
$$
 E_U Z^2\le F_{N_*}\max_{j\le N_*} F_j ,
$$
where the maximum ranges from one to $N_*$, with equality when all factors are positive. Weight the law by $L F_{N_*}$. By (1) the anchor law is now $W$, and conditionally each $X'_i$ is independently reweighted by $X'_i/b_i$. By (10) the squared prefix product divided by $\prod_{i\le j}(1+C'g_i/k)^2$ is a nonnegative supermartingale under this conditional law. Stopping at its first crossing of $t^2$ gives probability at most $t^{-2}$. Integration from $t=1$ to infinity shows that the conditional mean of the maximum of the **unsquared** products is at most $2\prod_i(1+C'g_i/k)$.

For any subset $J$ of triangles and $l$ selected seeds, include both in the product below and use $H_i=0$ on the seeds. By Hölder,
$$
 \begin{aligned}
 E_W\prod g_i
 &\le (E_W e^{\sum H_i/6})^{1-\alpha}
      \left(E_W\prod e^{-(1-\alpha)H_i/(6\alpha)} b_*/q_i\right)^\alpha\\
 &\le L^{1-\alpha} C_\alpha^{|J|} b_*^{\alpha l}.
 \end{aligned}                                                     \tag{12}
$$
For the first factor use $W\le LP$ and (3). In the second integrate backwards under $W$ so that each selected $q_i$ cancels. The remaining Haar integral is bounded at every earlier prefix. Expand $\prod_i(1+C'g_i/k)$ over all subsets and multiply by $2/L$. This proves (7).

For tolerance $h$ and failure probability $\eta$ one may use $\lceil C_\alpha/(\eta h^2)\rceil$ independent complete runs at $k=V$ on the calibration, increasing the constant to dominate (7). The $S^{-4/5}$ additive scale thus costs $O_\alpha(V^2 S^{8/5}/\eta)$ expected restricted draws. The square of a single noisy root would be biased for purity. Two independent runs give an unbiased product. Relative resolution when the mean is exponentially small can still be expensive. These are ideal-arithmetic counts with exact sampling. Product Haar on free links and acceptance by Wilson weight can cost up to $e^{12\beta jV}$ expected proposals per restricted period-$j$ circle. Neither a mixing time nor a proof by sampling follows.

## 5. Testing the localized excess without imposing the current link

Here is a direct alternative for (5). It needs only fresh **common-prefix** $2B$ circles after the ordinary anchor, with neither current link prescribed. Omit seed factors from $D$ on RL111, retaining their pins throughout. Denote the resulting expectation by $D_0$. For $\ell=C_1\log V$ and $0<h<1$, a signed read with bounded second moment can have mean in $[D_0-h,D_0]$ at expected cost
$$
        O\big(V^2(1+\ell)^3 \log(2V(1+\ell)/h)\big)               \tag{13}
$$
such circles. This procedure has a different purpose from (7). It estimates the product of **predictable** factors at a stated accuracy.

Fix a triangular prefix. Draw $u$ uniformly from $A_i$ independently, and write $K_i=b_*|A_i|\le C(1+\ell)^{3/2}$. On a fresh circle with only the two prefixes prescribed, freeze everything except the current two links. Their incident plaquette sets are disjoint since the rows are $B$ steps apart. Their conditional densities are $k_{a'}$ and $k_{a''}$ of CP110 §3. A coin with conditional success probability $k_{a'}(u)k_{a''}(u)/b_*^2$ thus has unconditional probability $x=Q_i(u,u)/b_*^2$ at this fixed $u$ and prefix. For repetitions redraw the entire restricted circle, keeping the same $u$.

Choose an independent cap with survival $1/j$ at trial $j$, also stopping at $M$. If first success occurs at $j$ within both limits return $Y=j a_{j-1}$, else zero. Since $a_{j-1}\le j^{-1/2}$ by the binomial recursion,
$$
 EY=\sum_{j=1}^M a_{j-1}x(1-x)^{j-1},\quad
 0\le\sqrt x-EY\le M^{-1/2},\qquad E Y^2\le1 .
$$
Indeed the omitted terms use at most $a_M$ times the remaining geometric mass. The work is at most $1+\log M$ in expectation. With $I$ the indicator of the current link in $A_i$ from a separate restricted circle, set
$$
          U_i=K_i(Y+M^{-1/2})-I .
$$
Its mean $e'_i$ given the prefix lies between $e_i$ and $e_i+K_i/\sqrt M$, and its second moment is at most $C(1+\ell)^3$. Take $M=\lceil(C V(1+\ell)^{3/2}/h)^2\rceil$ with sufficiently large $C$, so the summed excess is at most $h$.

For each triangle draw an independent mean-one exponential $t_i$ and then a Poisson count with mean $k t_i$. Multiply one factor $1-U_i/k$ per count, each from an independent repetition including a fresh $u$, and take the product over triangles. All auxiliary experiments are independent given the original anchor. At fixed $t_i$ the Poisson series gives conditional mean $e^{-t_i e'_i}$ and second moment $\exp(t_i(-2e'_i+E[U_i^2\mid v]/k))$ for that triangle. After integrating the exponentials the conditional product mean is $\prod_i(1+e'_i)^{-1}$. It differs downwards from $e^{-\sum_{\rm triangular}J_i}$ by at most $h$ by telescoping. With $k=C' V(1+\ell)^3$ large enough, the conditional product second moment is bounded by $(1-1/(4V))^{-2V}$. This proves (13). At $h=S^{-4/5}$ take $O(1/(\eta h^2))$ independent complete runs for an additive sampling error $h$ with failure probability at most $\eta$. Include (5) and the seed error when inferring a lower on the full root. Sharing a single pair across the Poisson factors would generally violate the conditional product identity.

## 6. Direct sources and limits of the adaptation

[Levent Alpöge's account with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12, 14–16, describes a theta chain of order $\sqrt X$ to gain multiplicity. Norm, level and divisibility costs are separate from the seesaw's common Bessel period and the later character averaging and near orthogonality. Page 3 n. 4 qualifies the summary. In the [November source mirror][nov], TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41, ascent_of_rungs uses existence of a tower and three rung hypotheses, alternates the intermediate and Bessel steps and uses evenness at the top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149, stepX_of_laws, keeps the two input normalizations, applies the span and rapid-decay hypotheses, then obtains a common finite translate expansion with two kernel scalars and an additional scalar. The final interchange uses vanishing for each translate. Here (2) requires an actual mass bound at each imposed prefix. A shared period alone would give no gain.

Separately the [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the Alpöge–Anonymous–Claude source as received on 12 December and the ERH target. In the [December mirror][dec], M40988.lean 12–16 defines the integrated fourth-power kernel. M29208 18–39 separates the full and displaced comparisons with nonnegative shares. M71675 81–109 includes an auxiliary joint construction and the premises for the scale step. M56340 291–350 first works on a singleton, multiplies by nonnegative shares, then bounds separate errors using shares at most one. M62381 21–49, 90–129 passes from $m=\lceil\sqrt x\rceil$ to a displaced argument, with strict slack $\delta<1/2$. M17011 11–86 bounds a difference of cubes and integrates a majorant. M98999 12–109 splits at the cutoff, uses nonnegativity for inclusion, and charges the omitted tail and the displacement separately. M13249 24–37 assembles dependencies. These are selected mirror readings. No archive identity check or Lean replay. The two distinct losses in (5) and the all-subset estimate in (12) are proved above for Wilson. No arithmetic input implies them. For the two successive coin constructions see [RP111 §§4,6](period111.md), including Mendo, and [CP110 §§4,6](period110.md) on inverse survival weighting.

[Finite controls](period112.py) · [output](PERIOD112.txt). The open estimate is to keep the integrated excess small **after** the earlier short links under this same paired posterior. Estimates of $p_i-q_i$ alone fail even for a common sign. The physical contraction, unique vacuum, interacting construction and independent checks remain open.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
