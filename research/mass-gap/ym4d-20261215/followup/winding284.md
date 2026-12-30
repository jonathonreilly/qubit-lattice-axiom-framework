# FW284. The first cycle of a sparse directed Wilson graph

30 December 2026 UTC. Working result using [PA283 (1)](pair283.md) and [EX283 §§3–5](exterior283.md). [Source comparisons](sources284.md) and [finite controls](winding284.py). Same family, separate contexts. No empirical input or independent verification.

## 1. One graph and an unknown scalar

Use ordinary pure isotropic four-dimensional Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, periodic spatial cube of side $s$, temporal links integrated and both spatial half weights in $T$. Set $R=T/\|T\|$, $I_j=\operatorname{Tr}T^j$, $Z_j=\operatorname{Tr}R^j$, $V=s^3$. Take inverse mesh $m\to\infty$, $\beta\sim (11/(3\pi^2))\log m$, and either geometry of [AS283 §1](assign283.md):

* $s=2M$ with even $M$ and $M/m\to A_0\in(0,\infty)$,
* $L=s/m\to\infty$ with even $M$ and $M/m\sim C_*\log L$, $C_*>0$.

Take $0<u<v<1/44$, the even short period $B$ of PA283, and $b\mid M$, $1\le b\le\beta^u$, $k=M/b$. In particular $b=1$ always works. Let
$$
 D=VD_b,\quad W=V/b^3,\quad p(x)^2=T^B(x,x)/I_B,\quad
 d\mu=p^2 dx,\quad K(x,y)=R^b(x,y)/(p(x)p(y)).
$$
Here $D_b$ is the integral in PA283 §1, $D\asymp W$, $\log k=o(W)$ and $\log Z_B=o(W)$. Use any fixed $\epsilon>0$ and $n=\lceil e^{D+\epsilon W}\rceil$.

At each of $k$ cyclically ordered layers take $n$ independent rows from $\mu$, independently across layers. To every possible directed edge to the next layer give an independent uniform $U\in(0,1)$. Insert edges in order of increasing
$$
          U\,\sqrt{T^B(x,x)T^B(y,y)}/T^b(x,y).                         \tag{1}
$$
Stop at the first directed cycle. In case of several cycles use a fixed order on the simple ones. Write $J$ for the length of the chosen cycle divided by $k$. All lengths are multiples of $k$. The reading needs neither a physical circle sampler, the vacuum, nor a Perron division. Exact short-period draws and the indicated evaluations are inputs. Directed cycle detection suffices, for example by adding one edge and testing for a path back before adding the next.

For the proof rescale the order by the common multiplier $n\|T\|^b/I_B$. The resulting insertion time is $nU/K(x,y)$. Use clock $z=t^k$ at rescaled time $t$, and let $S$ be its value at the first cycle. Put $r_i=\lambda_i(R)^M$ with multiplicities, $r_0=1$, $Z=Z_M$, and
$$
        F(z)=\prod_{i>0}(1-zr_i),\qquad D_0(z)=(1-z)F(z).
$$
Then for some $c>0$ the **joint law** of $(S,J)$ differs in total variation by at most $e^{-cW}$ from
$$
 \boxed{\quad \Pr_*(S\in dz,J=j)=D_0(z)Z_{jM} z^{j-1}dz,
       \qquad 0<z<1,\quad j\ge1 .\quad}                               \tag{2}
$$
The comparison uses the Fredholm determinant of the **ordinary** transfer. Bounds are absolute even for unbounded heat. A refinement attaches to each winning $j$ its ordered rows, rooting uniformly at one of the $j$ visits to layer zero. Under the comparison law these have the true Wilson circle law of period $jM$ observed every $b$ steps, independently of $S$ given $j$. The same total variation bound applies. Intermediate rows and temporal links may then be restored by their exact conditional bridge laws.

## 2. Costs under conditioning

All clipping in this proof is for estimates only. Choose $0<\eta<\epsilon/20$. Set $A=e^{D+\eta W}$, $H=e^{\eta W}$. Form $K'$ by deleting entries larger than $A$ and entries with either endpoint in $\{K1>H\}$, where the operator acts on $L^2(\mu)$. This is an entrywise restriction of a nonnegative symmetric contraction. Hence it is a contraction by testing absolute functions. For every $\ell\ge1$,
$$
 \sup (K')^\ell\le AH,\qquad
 0\le Z_{jM}-\operatorname{Tr}(K')^{jk}\le jk e^{-aW}\quad(j\ge1).    \tag{3}
$$
Here and below $a>0$ can decrease. The first bound follows directly at one step and then by Cauchy using $\int K'(x,y)^2\,d\mu(y)\le AH$ and operator contraction in between. For the second, the row set has $\mu$-mass at most $H^{-2}$ by contraction. The true diagonal at every indicated period divided by $p^2$ is at most $Z_B$ by spectral monotonicity. Each omitted large entry costs at most $Z_B e^{-a'W}$ by the single cut in EX283 §4, with no dependence on the longer return length. Use the union bound.

Choose a small fixed $\gamma>0$ with $20\gamma<\min(a,\epsilon-2\eta)$, and take
$$
            z_*=1-e^{-\gamma W},\qquad l_*=\lfloor e^{2\gamma W}\rfloor,
            \qquad P=k l_* .
$$
For simple cycles winding $j$ the number of choices up to rotation is $(n)_j^k/j$, using falling factorials. At $z\le z_*$ and $j\le l_*$ the clipped cycle intensities integrated up to $z$ are exactly
$$
         \frac{z^j}{j}\left(\frac{(n)_j}{n^j}\right)^k
                              \operatorname{Tr}(K')^{jk}.              \tag{4}
$$
Indeed all $jk$ visited rows and all uniforms along the cycle are independent before conditioning. Edge probabilities $tK'/n$ need no saturation. The uncut intensities have upper $z^j Z_{jM}/j$ even with saturation, by replacing each probability by its linear upper bound. Couple by the same uniforms. The expected number of additional uncut cycles through $z_*$ is exponentially small by (3), since $k l_* e^{-aW}$ is. For $j>l_*$ the sum of the uppers is at most $Z z_*^{l_*}/(1-z_*)$, also negligible.

Including the rooted row marks, the clipped intensities have density in clock time given by differentiating $z^j/j$ in (4), with the remaining trace replaced by its cyclic integrand. By (3) and $1-((n)_j/n^j)^k\le k j^2/n$, their total variation difference on this window from the measures
$$
           Z_{jM} z^{j-1} dz\, d\mathbb P_{jM}
$$
is exponentially small, where $\mathbb P_{jM}$ denotes the ordinary marked circle probability. Their total mass is at most $Z[-\log(1-z_*)]=e^{o(W)}$. These are mean measures. Approximating first arrivals still requires control of all intersections.

Condition on all rows and uniforms of one present clipped simple cycle of length at most $P$. Every **distinct** simple cycle of length at most $P$ meeting it uses one or more fresh paths. Break the second cycle at each visit to a planted vertex. Group the edges followed along the plant into runs, allowing zero-length runs between fresh paths. The interior of each fresh path avoids the plant. A single new edge between two planted vertices counts as a fresh path. If there were none, the cycle would equal the plant.

For $d$ fresh paths, list in cyclic order their ordered endpoints and lengths. There are at most $P^{3d}$ choices, since the intervening runs are forced by the directed plant and each is shorter than a complete turn around the plant. A fresh path of length $l$ has at most $n^{l-1}$ choices of intermediate indices. For each allowed tuple all its new variables are independent across paths. Integration costs at most $n^{-l}(K')^l(x,y)$ per path at fixed endpoints before counting. Dropping the distinctness restrictions only in the **count** now gives a uniform conditional bound on the expected number of meeting cycles,
$$
                    \sum_{d\ge1}(P^3 AH/n)^d\le e^{-cW}.              \tag{5}
$$
This is valid even on a specified arbitrarily unlikely plant in the retained set. No comparison of conditioned marks with independent Wilson paths has been made.

## 3. Passing from individual cycles to a joint law

For each possible clipped cycle through $z_*$, $j\le l_*$, keep its birth time and row mark if present and a null value otherwise. Variables for a cycle and the whole collection with disjoint vertex sets from it are independent. Write $p_C$ for individual presence probabilities. Sum over ordered distinct pairs sharing a vertex. The sum of joint probabilities is exponentially small by (5) times the total intensity. The sum of $p_C p_{C'}$, now also including the diagonal, is at most $(\sum p_C)^2 k l_*^2/n$ by vertex symmetry at each layer.

Here is an elementary replacement proof for the **marked process**. Order the variables and replace them one at a time by mutually independent copies with their original marginal laws. In any test bounded by one subtract the same test with the current coordinate set to null. Its expectation difference between before and after replacement is unchanged. In this difference temporarily set the remaining neighbors of the current cycle to null. The new difference is zero by independence. Restoring those neighbors costs at most four times the two sums just bounded, over the whole replacement, since an error needs both a nonnull current value and a present neighbor. For independent marked Bernoulli variables, replacement by independent Poisson measures with the same intensities costs at most $2\sum p_C^2$ by comparing zero, one and multiple points, with the same conditional mark law at one. Superpose, and change the intensities to the full target measures in §2 by coupling their common part. Thus the entire process through $z_*$ has exponentially small total variation error. The result includes simultaneous births, which the independent continuous clocks would miss if intersections were common.

For the target Poisson process the probability of no birth through $z$ is
$$
 \exp\left(-\sum_{j\ge1}Z_{jM}z^j/j\right)=D_0(z)
$$
by nonnegative summation and $\sum_i r_i<\infty$. Its remaining probability at $z_*$ is at most $1-z_*$. The first-point density gives (2). All statements concern the first simple cycle. Counting arbitrary walks as new arrivals repeats shorter cycles.

For **two independent sets of uniforms on the same lists**, the joint marked law is likewise exponentially close to two independent copies. Apply the proof to both colors. Conditional on one plant, shared edges in the other color cost at most one as before. The identical planted cycle in the other color costs at most $(A/n)^{jk}$. This covers the only case without fresh paths. Thus for any prescribed bounded event, its conditional probability given the lists differs from the comparison probability by $e^{-cW}$ outside list probability $e^{-cW}$, by the second moment with a smaller $c$. This is not a simultaneous total variation claim given the lists. A finite list of exact rows is singular against a continuous marginal.

## 4. The last level and the full thermal cost

There is a convenient description of the comparison law. Give each positive $r_i$ an independent uniform $U_i$ on $(0,1)$ and let $S=\min_i U_i/r_i$. Almost surely the winner exists and is unique, since the number at most one has finite expectation $Z$ and includes $i=0$. The joint density with winning index $i$ is $D_0(z)r_i/(1-zr_i)$. Conditional on this pair take
$\Pr_*(J>h\mid z,i)=(zr_i)^h$ for integers $h\ge0$. Summing the resulting masses gives (2).

**A determinant after deleting only one vacuum.** For integer $h\ge1$,
$$
  \boxed{\quad (h+1)\Pr(J>h)
       =\prod_{i>0}(1-r_i)+O(1/h+(h+1)e^{-cW}).\quad}                 \tag{6}
$$
For the lower keep only winner zero and integrate $z^h F(z)$. For the upper use
$E_* S^h=h\int_0^1 z^{h-1}(1-z)F(z)\,dz$.
For $z\ge1/2$, $-zF'(z)\le1$, the probability of exactly one success among independent coins of probabilities $zr_i$, $i>0$. Use finite truncations first. Thus $F(z)-F(1)\le2(1-z)$ there, while the remaining interval costs $O(2^{-h})$ before multiplication by $h+1$. This proves (6) uniformly. In particular if the left side stays above $d>0$ for $h\to\infty$, $\log h=o(W)$, then $r_1\le1-d+o(1)$ and $Z-1\le-\log d+o(1)$, by the product bound. An arbitrarily small overlap has no effect on these inequalities.

**One comparison without a growing $h$.** Write $p_{>}=\Pr(J>1)$. For $a=\lfloor Z\rfloor$ and $x=Z-a$,
$$
 \frac1{6Z^2}\le \Pr_*(J>1)
      \le 1-\frac{Z}{a+1}\left(1-\frac{x}{a+2}\right)\le\frac1Z,
 \qquad |p_{>}-\Pr_*(J>1)|\le e^{-cW}.                                  \tag{7}
$$
Indeed for the lower keep winner zero and integrate $z F(z)$ over $[0,1/Z]$ using $F(z)\ge 1-z(Z-1)$. For the upper, $\Pr_*(J=1)=Z\int_0^1 D_0(z)\,dz$. At fixed sum transfer weight from a smaller entry to a larger until one hits zero or one. The two-factor product can only decrease. Use finite lists and continuity in their total mass. Hence $D_0(z)\ge(1-z)^a(1-zx)$. The resulting bound on $\Pr_*(J=1)$ increases continuously with $Z$ and is at least $a/(a+1)$.

On the first geometry a lower with fixed slack
$$
                        p_{>} > 113/243+\xi,\qquad \xi>0                  \tag{8}
$$
forces $Z_M<10/9$ eventually, since at $Z=10/9$ the upper in (7) is $113/243$. Another sufficient condition is a liminf in (6) strictly larger than $e^{-1/9}$ at any $h\to\infty$ with $\log h=o(W)$. By [OR263 (1)](orbit263.md), either condition gives uniform relative contraction $\|R_l^d v\|\le e^{-c'd/M}\|v\|$ for **all** larger cubes $l\ge2M$, all $d\ge0$ and all $v$ orthogonal to the Perron vector. This includes the surviving vector after every earlier wait. With stationary time first, spatial limit at each mesh, then a total match including means, the constant and translated positive-time Gram functions, the physical edge would be at least $c'/A_0$ and the vacuum simple.

On the second geometry, for $0\le\delta<1$,
$$
               p_{>}\ \ge \exp(-L^{\delta+o(1)})                          \tag{9}
$$
is equivalent to [GA30.5](activation30.md#limits-and-discrimination) with the same exponent, allowing changes to $o(1)$. This follows from (7) since $\log Z=o(W)$ and $L^{\delta+o(1)}=o(W)$. The edge implication there still needs the bounded or uniformly square-integrable dense local match and relativistic reconstruction. It leaves the zero space.

For comparison, a second level $r_1\to1$ forces the upper in (7) down to at most $1/3+o(1)$ and sends the product in (6) to zero. It need only cost $\log 2$ in (9). A fixed finite list of strictly positive physical energies passes both strict tests of the first geometry by taking $A_0$ sufficiently large. The ordinary massless even control of OR263 §5 fails (8) and the determinant margin by its heat lower, and the massless Bose shell fails (9) since $\log Z\gtrsim(L/\log L)^3$. One must separately check the graph law on a massless control.

In fact (2)–(7) persist on tensoring Wilson with **any** independent symmetric positive semidefinite transfer with nonnegative kernel, positive short diagonal on its support, top one and $\log Z_{2b}^{\rm aux}=o(W)$. Use the product proposal and score, leaving $D$ and $n$ unchanged. Omit zero-kernel edges. If there is no finite cycle use $(\infty,0)$, which falls in the exceptional probability by the void estimate. In (3) split the upper cutoff between the Wilson score at half tolerance and the auxiliary score at $e^{\eta W/2}$. The latter loses at most
$$
 Z_B^{\rm aux}\, e^{-\eta W/2}\int K_{\rm aux}^2\,d\mu_{\rm aux}^2
       = Z_B^{\rm aux}\, e^{-\eta W/2} Z_{2b}^{\rm aux}
$$
per cut in the auxiliary trace by spectral Cauchy on the return. The unaffected trace is $e^{o(W)}$. The row estimate is unchanged on the product.

* This covers a two-state reversible refresh transfer with any nonzero stationary masses, however unbalanced, and nonconstant eigenvalue $e^{-1/m^2}$ or $e^{-g/m}$, $g>0$. It also covers an exact invariant bit.
* For the first geometry take just the real oscillator modes at squared indices $1$ through $5$ in OR263 with even total occupation. Use the ordinary normalized oscillator heat kernels averaged under simultaneous sign reversal, a commuting projection. They are nonnegative by the Mehler formula, have the stated even spectrum, and each unprojected oscillator costs $-\log(1-e^{-2b\omega})=O(\log m)$ at $2b$, with $\omega=2\pi |j|/s$. The two-particle lower there already applies at this dispersion.
* On the second geometry take the zero-deleted shell $0<\|j\|_\infty\le s/(12M)$ with the same dispersion, unprojected. Each factor costs at most $O(\log(2s))$ at $2b$. Thus $\log Z_{2b}^{\rm aux}=O((s/M)^3\log(2s))=o(W)$, since $M\sim C_*m\log L$. At $M$ each contributes a positive absolute constant to log heat at least. This product actually passes the graph estimates and fails the required lower (9).

## 5. Sampling and the remaining test

A single experiment uses $kn$ independent short rows and $kn^2$ independent uniforms. By $\int K\,d\mu^2\le1$ the expected number of edges through $t=1$ is at most $kn$, and with exponentially high probability the first cycle has already appeared. All potential edge weights may still have to be computed. Conditional on $J=1$ the winning path has total variation error $O(e^{-cW})$ against an ordinary period-$M$ path, since this event has probability at least $1/2-o(1)$. This gives a replacement for a whole-circle sampler with the stated short inputs. The larger winding event of probability $p_{>}$ has empirical relative variance at most $1/(Np_{>})$ from $N$ independent experiments. For (6) at bounded positive determinant, order $h$ trials suffice at fixed relative precision and confidence. Exact conditioning on a graph that happened to produce a long winding is not an independent trial.

The remaining physical estimate is a **lower** on the probability that at first closure the cycle uses at least two distinct vertices of layer zero. A short compatible pair at every vertex would not imply this lower. Neither an interacting total construction, a simple Wilson vacuum, a physical gap nor the general group result has been proved.

## 6. A single prime on an integral tensor

Let $A_i$ be the zero-one $n$ by $n$ matrix of present arcs from layer $i$ to the next at first closure, with the last inserted edge included, and $C=A_0\cdots A_{k-1}$ over the integers. Here the layer subscript on $A_i$ is unrelated to the physical aspect. With error probability at most $e^{-cW}$,
$$
        \det(I-y C)=1-y^J,\qquad
        \operatorname{coker}_{\mathbb Z}(I-2C)\simeq
                    \mathbb Z/(2^J-1)\mathbb Z .                       \tag{10}
$$
Indeed the directed graph had no cycles immediately before first closure. Every new simple cycle uses the inserted edge, and by (2)–(5) with exponentially high probability there is only one. For clarity the intersection bound (5), the discarded-cycle bound and the first-arrival window suffice for this uniqueness. On the full layered graph weight one layer of edges by $y$. In the determinant of identity minus this adjacency, every family of disjoint simple cycles contributes its weight with one minus sign per cycle, by the permutation expansion. Eliminate $k-1$ successive layers with identity pivots. This reduces the same matrix to identity blocks and $I-yC$ by integral polynomial elementary operations. Before elimination the minor deleting the row and column of a vertex on the cycle equals one, since the remaining graph is acyclic. Thus at $y=2$ all but at most one Smith factor are units. This proves (10) including $J=1$.

In particular define
$$
             p_3=\Pr\{\ker_{\mathbb F_3}(I+C)\ne0\}.
$$
This is an actual integral comparison **after** sampling. It is exactly the even-winding event on (10). In the limit comparison law, given $z,i$, its probability is $zr_i/(1+zr_i)$ by the geometric sum. Consequently
$$
 \tfrac12\Pr_*(J>1)-e^{-cW}\le p_3\le
 \int_0^1\frac{(1-z)e^{-(Z-1)z}}{(1+z)^2}dz+e^{-cW}.                    \tag{11}
$$
For the upper use $zr_i\le z$, integrate $S/(1+S)$ by its survival function, and use $F(z)\le e^{-(Z-1)z}$. In particular if $Z\ge10/9$, then $e^{-(Z-1)z}\le1-z/10$ on this interval by convexity of $e^{-z/9}$ and $e^{1/9}\ge10/9$. The integral is at most
$$
            1-\log 2-\tfrac1{10}(3\log 2-2)<3/10 .
$$
The first three terms of $2\sum_{a\ge0}3^{-2a-1}/(2a+1)$ give $\log 2>9/13$. Thus on the first geometry it suffices to prove
$$
                      \boxed{\liminf p_3\ge 3/10.}                    \tag{12}
$$
At rank one the ideal value is $1-\log 2>3/10$ since $e^{7/10}>2$. Vanishing excited heat gives the same limit by keeping just winner zero in the lower integral for even winding. On the second geometry $p_3$ can replace $p_{>}$ in (9), by (7), (10) and (11). A second invariant still passes the latter scale when it is the only extra level. By contrast it makes the integral upper in (11) strictly less than $3/10$.

This comparison has a serious limitation. Even at very high replication, testing a **fresh independent** sign on each edge for consistency round the first cycle succeeds with probability exactly $1/2$ given that cycle. A fixed minus sign on one layer per turn gives the parity of the winding. And conditional on a single closure the arithmetic loss summed over all primes is just $\log(2^J-1)$ in (10). No lower on the frequency of a factor at three follows from that identity. A test that forgets which prime divides the scalar might be saturated in either phase.

## 7. Accuracy of the order and a width obstruction

[CG284 §5](clip284.md) estimates the raw integrals in (1) with no global normalization and gives exact independent proposals in its real arithmetic model. Simultaneous relative errors $e^{-\kappa W}$ in those evaluations for fixed $\kappa>0$ suffice for exponentially accurate **winding and row marks**. Indeed every simple cycle's birth is the maximum of its edge times, so log clock errors are $O(k e^{-\kappa W})$. Take $\gamma$ in §2 also smaller than $\kappa/10$. With probability $1-O(e^{-\gamma W})$ the first cycle appears before $1-2e^{-\gamma W}$ in the exact clock, by the same void estimate. On $[0,z_*]$ the target intensity density is at most $Z/(1-z_*)$. Its total mass is $e^{o(W)}$. By the second factorial moment of independent Poisson points the probability of distinct births within $O(k e^{-\kappa W})$ of each other is exponentially small. Equivalently condition on their Poisson number and use independent marks with normalized intensity. Apply the process comparison of §3 and the discarded-cycle estimate. The chosen cycle is unchanged outside these errors. The same argument applies to rank modulo three, since on uniqueness all that enters (10) is the winding. Choose the failure exponent in CG284 larger than $2\log n/W+1$ and use a union bound. This prices $kn^2$ evaluations at expected work $\exp(2D+(2\epsilon+2\kappa)W+o(W))$ or less before cycle detection. This is an exponential cost, without a bit-complexity claim.

Conversely, for $\log n\le D-\epsilon W$ the graph cannot reproduce (2) even at one fixed positive clock below one. The uncut saturation at $t\le1$ gives the effective kernel $\min(K,n/t)$ multiplied by $t$. At $z=1/2$, $t=2^{-1/k}$, the total expected number of $j=1$ cycles is at most $\tfrac12\operatorname{Tr}\min(K,n/t)^k$, with the minimum taken entrywise before powering. On just one edge where $K\ge e^{D-\epsilon W/2}$ the ratio of the new to old integrands is exponentially small. The original low-edge mass is exponentially small by the lower cut in EX283 §4. Thus the expectation vanishes exponentially. But in (2) the probability of $J=1$ and $S\le1/2$ is bounded below by $Z\int_0^{1/(2Z)}(1-Zz)\,dz=3/8$, by the product bound. This failure concerns the joint clock and winding experiment. It need not rule out every estimator of the winding alone.

**Decision.** The need to sample a symmetrized physical period in [AS283](assign283.md) has been removed for these tests. Try to prove (12) directly for the integer matrices at first closure by counting which incoming edges connect a path with odd winding after adding the edge, versus even. Keep the dependence on absence of earlier directed cycles. The prefactor of the integral transfer cancels from the ordering, but its relative edge weights do not. The massless shell and arbitrarily rare collapsing state defeat any inference from sparse sampling or an aggregate arithmetic height alone.
