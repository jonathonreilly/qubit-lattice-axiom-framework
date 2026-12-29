# RP267. Relative Wilson purity at vanishing success probability

29 December 2026 UTC. Working proof on [DP266](patch266.md), [CQ266](overlap266.md), [PF267](purity267.md) and their stated inputs. [Exact finite controls](extra267.py). Same model family. No empirical premise.

## 1. A common local state on the two circles and the stationary band

Use PF267's ordinary isotropic four-dimensional Wilson SU(2) setup, probability Haar, integrated time links and both spatial halves. Write
$$
  \rho=T^M/\operatorname{Tr}T^M,\qquad P=\operatorname{Tr}\rho^2,
  \qquad B=\lfloor\beta^{1/29}\rfloor,\qquad \beta\asymp\log m\to\infty ,
  \qquad 8\mid M,s,\quad M,s\ge\beta^4 .
$$
Let $D$ be the raw row edges of a cube of radius $j$, $1\le j=o(B)$. Choose a deterministic spanning tree of depth $O(j)$ there and extend it to the radius-$L$ row cube $W$, $L=\lfloor\sqrt{jB}\rfloor$, at depth $O(L)$. Use PF267 §2's infinite centered Gaussian curl on that record in the DP266 tree chart with Haar gauges restored. Denote its raw density by $g_W$. For **any** contraction $F$ supported on $D$, including a product of overlapping noncommuting local tests, put
$$
 E=F^*F,\qquad a=\|F\sqrt{g_W}\|^2,\qquad \epsilon=j/B.
$$
No gauge invariance of $F$ is needed on the full spatial link tensor product, where the transfer is zero off invariants. Then
$$
 \begin{split}
 \left|\sqrt{\operatorname{Tr}\rho E}-\sqrt a\right|&\le C\epsilon,\\
 \left|\sqrt{\operatorname{Tr}(\rho E\rho E)/P}-a\right|&\le C\epsilon,\\
 \big|\|F\Psi\|-\sqrt a\big|&\le C_b(\epsilon+(B/m)^{1/4}) .          \tag{1}
 \end{split}
$$
The last line holds for every unit vector $\Psi$ in the stationary band $R\ge e^{-b/m}$ with any attached reference on which $F$ acts trivially. If $a/\epsilon\to\infty$ then
$$
 \frac{\operatorname{Tr}[(F\rho F^*)^2]}
 {(\operatorname{Tr}F\rho F^*)^2}=P(1+O(\epsilon/a)).                 \tag{2}
$$
Indeed the numerator divided by $P$ is $(a+O(\epsilon))^2$ by (1) and cyclicity. The trace of the output is $(\sqrt a+O(\epsilon))^2$. These relative bounds cost nothing inverse in $P$.

**Proof of (1).** Use unit vectors represented by the kernels $T^{M/2}/\sqrt{\operatorname{Tr}T^M}$ and $T^M/\sqrt{\operatorname{Tr}T^{2M}}$. Act on the first by $F$ on one row, and on the second by $F\otimes\bar F$ on both rows, where the bar is conjugation in link coordinates. Their resulting norms are the two thermal square roots in (1). In the second case this is the Hilbert–Schmidt norm of $FT^M F^*$ divided by $\sqrt{\operatorname{Tr}T^{2M}}$. The corresponding diagonal laws before any projection use one cut on the ordinary $M$ circle and opposite cuts on the ordinary $2M$ circle.

On each used row apply the auxiliary DP266 rank-one projection on the **whole** radius-$2j$ patch, controlled by its collar up to $L$. Call their product $Q$. Its norm error on the vector $v$ is $O(\epsilon)$ by CQ266, since $(2j/L)^4+(L/B)^4=O(\epsilon^2)$ and the two factors on opposite rows commute. On the stationary vector use the single auxiliary projection with additional norm error $O_b((B/m)^{1/4})$ by DP266 (5).

At each fixed controlling collar value the projected vector on the large patch is a nonnegative unit function times a vector on the other registers. This is also true on the two patches jointly. Consequently the norm after the indicated contractions on $Qv$ equals their norm on the **positive square root of the diagonal marginal of $Qv$ on the used $W$ records**. Indeed the contractions act strictly inside the corresponding large patches and one integrates the squared norm at each fixed collar. No normalization of $Qv$ occurs. Its diagonal square root differs from the original diagonal square root by at most $\|(1-Q)v\|$ in second norm, by the reverse triangle inequality on the omitted registers.

By PF267 (3) at radius $L$ the original diagonal square root differs from $\sqrt{g_W}$ in second norm by $O((L/B)^2)=O(\epsilon)$, with the indicated additional stationary tilt cost. On the two cuts use $\sqrt{g_W}\otimes\sqrt{g_W}$ at the same order. To verify the latter, condition jointly on the exterior of two disjoint four-boxes of scale $B$ about the cuts. Their interiors are conditionally independent by the Wilson specification and $M\gg B$. The squared conditional Hellinger errors to the two fixed Gaussian references add by multiplication of affinities. Average over the actual common exterior using DP266 (3) and CQ266 on this circle, then discard it. The passage from each zero-boundary reference to the infinite one is PF267 §2. No independence of the exteriors is used. Return by contraction. The real positive square root makes the norm on the second record the same for $F$ and $\bar F$. This proves (1).

## 2. A list with rare success and unchanged relative purity

Use PF267's stars, $1\ll l\ll j$, and the compatible tree there, with all collar trees and the center forest fixed first. Use the CQ266 one-star projections built with those same local trees. They commute, and their product $F$ is a projection supported on $D$. For absolute constants,
$$
          e^{-C k/l^4}-C(j/B)^2\le \sqrt a\le e^{-c k/l^4}.           \tag{3}
$$
The upper follows directly from PF267 (4)–(9) on the Gaussian $W$, taking the square root of the success probability. For the lower replace each kernel $q_{C_i}$ temporarily by the positive square root of the **infinite reference** conditional density of star $A_i$ given its own collar $C_i$. Write the resulting Gaussian success as $a_*$.

In the common tree frame let $X$ be the star chords, $U_i$ the collar chords, and $Y$ all the non-star chords including every $U_i$. Write $g$ for the joint Gaussian density in these coordinates. Conditional on tree increments, the change on each star uses only its center increment and the corresponding pinned endpoint frames. The collar tree is connected before attachment to the outside. Its unknown common rotation when only the collar is given is harmless by three-color equivariance. In particular the star reference kernels in this frame are $g(X_i\mid U_i)$ with independent Haar center increments. Taking conditional inner products at fixed $Y$ gives
$$
 a_* = \int g_Y(dy)\,\operatorname{Aff}\!\left(
          g(X\mid y),\ \prod_i g(X_i\mid U_i)\right)^2
      \ge \exp\!\left(-D_{\rm KL}\!\left(g\ \bigg\|\ g_Y
                                           \prod_i g(X_i\mid U_i)\right)\right).
$$
Here $\operatorname{Aff}(p,q)=\int\sqrt{pq}$. Use Jensen first on the conditional likelihood ratio to power $1/2$ under the true law, then on the exponential over $Y$.

Write $h$ for differential entropy. The divergence is
$$
 \sum_i h(X_i\mid U_i)-h(X\mid Y)
 \le \sum_i [h(X_i\mid U_i)-h(X_i\mid Y,X_{-i})]\le Ck/l^4 .            \tag{4}
$$
For the first inequality expand in any order and condition further. For the second take $D_i$ to be the radius-$l$ cube at star $i$. In each color the two conditional precision matrices are exactly the five-by-five chord blocks of $K_{D_i}$ and $K_W$ respectively, since varying just those edges changes only their own chords. They are uniformly positive by the bounded local loops in PF267 §2. Their positive difference has trace $O(l^{-4})$ by PF267 (6) on $D_i$ and $K_{D_i}\le K_W\le K$. Hence their half log determinant ratio is $O(l^{-4})$ by $\log(1+x)\le x$.

For the actual CQ266 kernels the change in $\sqrt a$ from $\sqrt{a_*}$ is at most the square root of the mean squared Hellinger distance between the two product kernels. This follows from the displayed affinity formula and Cauchy in $X$ at fixed $Y$. Each single conditional squared distance averaged over the reference collar is $O((l/B)^4)$ by PF267 §2's comparison of the two Gaussian references on $D_i$ and the common tree chart. Explicitly $\mathsf H(g_i,(g_i)_{C_i}q_{C_i}^2)\le2\mathsf H(g_i,g_i^{\rm finite})$ by appending the finite conditional and using marginal contraction, where $g_i$ is the infinite raw marginal. The continuation of the chart makes the finite conditional well defined almost everywhere for either Gaussian. Summing these costs gives $C\sqrt{k}(l/B)^2\le C(j/B)^2$ in norm by $k\le C(j/l)^3$. This proves (3).

Take $k/l^4\to\infty$ with $k/l^4=o(\log(B/j))$. For instance $l=\lfloor B^{1/4}\rfloor$, $j=\lfloor B^{3/4}\rfloor$ and $k=\lfloor l^4\log\log B\rfloor$ fit the grid eventually. Then $a\to0$ but $a/\epsilon\to\infty$. Thus (2) applies with vanishing success, beyond the small sum in CQ266. The last line of (1) gives relative success uniformly on every fixed physical band even on entangled unit vectors. These statements require no lower bound on vacuum overlap.

## 3. Costs and decision

Independent repetitions of the entire experiment multiply the purities. The comparison in (2) on $d$ copies has relative error $O(d\epsilon/a)$ for $d\epsilon/a=o(1)$. The one-cut and two-cut success probabilities have orders $a$ and $a^2$ respectively. Independent exact Bernoulli trials with probability $p$ cost at most $\lceil1/(p\delta^2\eta)\rceil$ for relative precision $\delta$ at failure probability $\eta$ by Chebyshev. No efficient implementation is assumed. Repeating this same commuting projection on the selected field does not change its state. Replacing the two-cut law by two independent short circles would presuppose the very comparison in (1).

The gapped and massless short-distance controls of PF267 §5 have the same annular response. A hidden factor left untouched multiplies both purities by its own, even when (2) is exact. The rare selection therefore preserves the question about the slowest signal. On [UV235](outside235.md), $s=2M$, the strict limiting lower above $41/50$ for either purity at a fixed $M/m\to A_0>0$ remains open. [OR263 (1)](orbit263.md) would then still require the stated total interacting match for its physical conclusion. Independent and formal verification remain open.

**Prior checks.** [SP265 (5)–(6)](spin265.md) concerns rare projected electric representations. The conditioning in (4) uses instead all star modes, with a different finite-to-infinite comparison. The precision reading and its hypotheses are recorded in PF267. Main code and open PR searches for “Wilson rare success joint purity” and “Wilson joint collar postselection” returned no hits.
