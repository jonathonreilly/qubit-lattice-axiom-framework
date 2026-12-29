# SG279. Folding arbitrary Wilson sources to one signed grid

29 December 2026 UTC. Working argument on [SP278](alternative278.md) and [GP274 §4](match274.md). Only §4 needs the blocked-law comparison in [UV235 §§1–2](outside235.md) and the unverified construction there. [Finite checks](matching279.py). Same family as the lead. No empirical inputs or independent check.

## 1. A bound uniform in the external coefficients

Use the ordinary periodic isotropic four-dimensional Wilson SU(2) law $W_s$ with probability Haar and cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Let $h$ be a translated real local reading, $|h|\le H$, fitting in a closed lattice cube of integer side $b$. Set $P=2b\le s/2$, $V=s^4$, $q=\lfloor s/P\rfloor$, $B=q^4$. Take the product grid $G_P$ of pitch $P$ with $q$ points per axis, up to arbitrary common translation. Write
$$
 R_P(t)=\max_{\sigma=\pm1}\log W_s\exp\left(\sigma t\sum_{z\in G_P}h_z\right).
$$
For every $v>0$,
$$
 \sup_{|a_z|\le1}\frac{\log W_s\exp(v\sum_z a_z h_z)}{v V}
 \le \frac{R_P(vP^4)}{vV}
             + C\left(\frac{\beta}{sv}+\frac{HP}{s}\right).               \tag{1}
$$
The supremum is over deterministic arrays and the left sum uses all sites. For a product grid $G$ of $B'$ points with cyclic gaps at least $b$ in each axis, assume the support cubes fit inside the $s$-box without crossing its seams. For $t>0$,
$$
 \sup_{|a_z|\le1}\frac{\log W_s\exp(t\sum_{z\in G} a_z h_z)}{t B'}
 \le \frac{R_P(16t)}{16t B}
       +C\left(\frac{\beta s^3}{tB'}+\frac{\beta P^4}{st}+\frac{HP}{s}\right).       \tag{2}
$$
The constants are absolute. Neither a reflection symmetry of $h$ nor divisibility of $s$ by $b$ is needed.

**Proof.** Pass to side $L$ a common multiple of $s,P$ by repeating the source and comparing with independent $s$-boxes, assigning each link to its base. Changing the seam faces and normalizers costs at most $C\beta L^4/s$ in either log integral difference for the same source. In (1) also charge $CHv L^4 P/s$ to change the source across the seams. In (2) no marked support crosses. Throughout, the centering in $h$ stays the same.

On the large torus suppose first that the source lies on a product grid of $J$ points with gaps at least $b$. Use parameter $t$. In one axis partition the circle into the occupied slabs of length $b$ and the remaining positive gaps. An occupied slab includes the exponential of every mark in it. Its integrated kernel $A$ includes half the spatial face weights at both ends and the temporal links integrated. Reversal with the usual inversions gives $A^*$. If $D$ is the empty one-step kernel, an empty gap of length $g$ gives $D^g$. Here $D$ is positive semidefinite by Wilson positivity. For instance the time-gauge convolution uses the positive tensor series of $e^{\beta x\cdot y}$ on unit quaternions, compressed by averaging the gauges and multiplied on both sides by the same half weights. The partition is $\operatorname{Tr} D^L$.

Schatten Hölder charges exponent $L/b$ to each occupied slab and $L/g$ to each gap. These reciprocals sum to one. The gap's contribution cancels its share of the partition. Each occupied term costs
$$
   \left[\frac{\operatorname{Tr}[(A^* A)^{L/(2b)}]}{\operatorname{Tr}D^L}\right]^{b/L}.
$$
Here the numerator denotes the trace of the indicated power. Even if the support includes both boundary rows, the alternating trace is exactly the exposure of this slab and its reflections at pitch $b$. Repeat on the three remaining axes. A reflection in an earlier axis does not move later slab boundaries. Each original mark thus contributes weight $(b/L)^4$ to the log of its own repeated array. This array carries its own coefficient, and the bound by the maximum of the two signs follows by convexity.

Split its $2^4$ parity classes by ordinary Hölder. Within each class all copies are global translates of a single orientation at pitch $P$. A global coordinate reflection and translation restore the original mark in law. If
$$
 R_{P,L}(w)=\max_{\sigma=\pm1}\log W_L
      \exp\left(\sigma w\sum_{z\in P\mathbb Z^4\bmod L} h_z\right),
$$
the original grid log moment at side $L$ is therefore at most
$J(b/L)^4 R_{P,L}(16t)$. Cutting this last dense array back into $s$-boxes gives
$$
 L^{-4} R_{P,L}(w)
 \le V^{-1}R_P(w)+ C\beta/s+C H |w|/(sP^3).
$$
Indeed each box has $q$ or $q+1$ sites per axis. Keeping $q$, restoring wrapped readings and dropping extras costs only $O(q^3)$ sites per box. Translation invariance removes each offset in its independent box.

For (2), $J=(L/s)^4 B'$ and $b^4=P^4/16$. Use $P^4 B\le V$ and $R_P\ge0$. For (1) on the large torus first apply Hölder over the $b^4$ residue grids of pitch $b$ to the full exponential. Each such grid has $J=(L/b)^4$ and parameter $t=b^4 v$, so the final parameter is exactly $P^4v$. This proves both bounds.

## 2. The four-field test from signed products on one field

Use $s=8\lceil m^5/8\rceil$, $\beta=x_N$, $h_i=F_i-W_s F_i$ with the same history and joint list as in GP274. Choose the support bounds $d_i$ with enough slack that $h_i$ fits a cube of side $b_i=d_i m+2$. This is allowed before fixing the list and its weights $p_i$. Then $P_i=2b_i$ is precisely SP278's pitch. With preassigned smaller bounds one may instead use $b_i=2(d_i m+2)$ and the doubled pitch for this test, retaining the old weights. Let $R_i$ denote §1's $R_{P_i}$ for $h_i$.

For $u>0$ and any fixed initial segment $1,\ldots,I$ eventually included,
$$
 0\le J_m(u)\le 4\sum_{i>I}p_i^2+
 \max_{i\le I}\frac{2R_i(2p_i uP_i^4)}{uV}
   +C_I\left(\frac{\beta}{su}+\frac{m}{s}\right).                      \tag{3}
$$
To see this, bound the omitted score pointwise. Apply convexity of the exponential with weights $p_i$ and idle weight $1-\sum_{i\le I}p_i$. For the $i$th term condition on fields 3 and 4. Set $a_z=(F_i^3(z)-F_i^4(z))/2$. The remaining two independent fields give two factors in (1) with parameters $2p_i u$ and opposite arrays. The bound is uniform in those arrays. Integrate and take logs. The lower is Jensen. In particular no four-field concentration or assumption on tilted pointwise densities was used.

Here is an exact threshold for the **upper estimate** on the right. Take $u=m^{-9/2}$, fix $i$, use $B=B_i$ and put $A=2p_i u P_i^4 B$. Let $D_k$ denote SP278's signed average on $G_{P_i}$. Then $R_i(A/B)=o(A)$ if and only if, for every $0<\delta<2e$,
$$
 \limsup_m\ \max_{\substack{\delta A\le k\le 2eA\\ k\ {\rm even}}}
           (e A/k)|D_k|^{1/k}\le1.                                  \tag{4}
$$
In fact $A\to\infty$, $A/B\to0$. The maximum of the two exponential means lies between the cosh mean and twice it. With $M=B^{-1}\sum_{G_{P_i}} h_i$, the even series has nonnegative terms $A^k\|M\|_k^k/k!$. In the indicated range one may replace $\|M\|_k$ by $|D_k|^{1/k}$ at uniform additive cost $O(\sqrt{A/B})$ by SP278 (1). Integral comparison gives $\log k!=k\log k-k+O(\log(2+k))$. Hence a violation gives a positive limsup of the normalized log, while satisfaction bounds each middle term by $\exp(o(A))$. The smaller terms cost at most $\delta\log(2e/\delta)+o(1)$ in normalized log for $\delta<2$, using $|M|\le2$. Above $2eA$ the majorant $(2A)^k/k!$ has bounded first term and geometric tail. Take $\delta$ down to zero.

Thus (4) for each fixed $i$ gives $J_m\to0$ by (3) on the same subsequence. This is a sufficient condition on one field for [DP278 (2)](delete278.md). It is not claimed necessary for the four-field pressure. Even $|D_k|^{1/k}\to0$ at a single even $k\sim uV$ suffices, by SP278 (1) and the elementary estimate below.

## 3. The smaller seam order can suffice at a slower tilt

For a bounded mean $|M|\le2$ put $r=\|M\|_k$. Splitting at $|M|=\sqrt r$ gives
$$
 E e^{A|M|}\le e^{A\sqrt r}+e^{2A} r^{k/2}.                            \tag{5}
$$
Use the evident interpretation at $r=0$. At $k\sim uV$ this proves the single-order assertion. More generally let $k=2\lceil\beta s^3/2\rceil$. Suppose $|D_{i,k}|^{1/k}\to0$ for every fixed $i$ on one common subsequence. Then some $\ell_m\to\infty$, $\ell_m\le\log m$, gives
$$
                         J_m(\ell_m\beta/s)\longrightarrow0.          \tag{6}
$$
Indeed $k/B_i\to0$ for each fixed $i$. Choose $\ell_m$ by diagonalization so $\|M_i\|_k\le e^{-12\ell_m}$ eventually at every fixed $i$, possible by SP278 (1). In (3), $A=2p_i u P_i^4B_i\le 2\ell_m k$, so (5) suffices. The seam term tends to zero. Individual liminfs on unrelated subsequences do not give (6). SP278 §6's rare bit cautions against prescribing $\ell_m$ arbitrarily fast.

### A converse for whole-word averages

Take the same local readings but replace each $F_i$ by its average $\bar F_i$ over all whole-word shifts in $\{0,\ldots,m-1\}^4$, enlarging support bounds before applying §2. The average retains the **identical** cutoff projection onto joint translation invariants, by stationarity. Hence these tests still address every coordinate of the HM273 static profile. There is no assumption that shifting one factor of an overlapping word is continuous. Denote the pressure and signed products of this averaged list by $\bar J,\bar D$.

Along any common depth subsequence, the following are equivalent.

* $|\bar D_{i,k}|^{1/k}\to0$ for each fixed $i$ at $k=2\lceil\beta s^3/2\rceil$.
* Some positive $u_m$ with $\beta/(su_m)\to0$ satisfies $\bar J_m(u_m)\to0$.

One implication is (6). For the converse suppose at a fixed $i$ the centered grid mean $\bar M_i$ has $k$-norm at least $\delta>0$ infinitely often. One of its two signed tails above $\delta/2$ has probability at least $(\delta/2)^k/4$, by $|\bar M_i|\le2$. Condition $W_s$ on that tail to give $\nu$. Then $D(\nu\Vert W_s)\le k\log(2/\delta)+\log4$. For every integer shift $|a|_\infty\le \delta m/32$ the signed expectation of the shifted mean is still at least $\delta/4$. Indeed the difference for any configuration is at most $8|a|_\infty/m$ by counting changed sites in each average. These shifted grids are disjoint as sets of centers. Jensen on each grid gives
$$
 V^{-1}\sum_z\left(\nu \bar F_i(z)-W_s\bar F_i(z)\right)^2
                      \ge c_i\delta^6
$$
eventually, since $B_i m^4/V$ stays bounded below. Use $\nu\otimes W_s\otimes\nu\otimes W_s$ as an entropy trial. Every summand in the trial mean is a nonnegative square. Thus
$$
 \bar J_m(u_m)\ge p_i^2 c_i\delta^6-2D(\nu\Vert W_s)/(u_m V),
$$
contradicting the second assertion. SP278 (1) finishes the converse. The same trial also shows that vanishing **original** pressure implies the first assertion with averaged tests, since spatial averaging is a contraction on the array of mean differences. This equivalence concerns two finite-volume criteria. Simplicity on just the unselected match is not claimed to imply either one.


## 4. Actual upper on a moving ultraviolet family

Use a single run of UV235 with the additional finite accuracy requests below made **before** choosing the delays. This is an admissible refinement of that choice, with no guarantee for every earlier choice. No change of $x_N$ is made after extraction. At each depth the stationary unselected volume-first law uses both spatial half weights, integrated temporal links and each cylinder's own Perron divisor, then the spatial limit through multiples of eight. Fix the same auxiliary $p_N$ for all tests at that depth.

For a fixed list of $n$ distinct rational points take the UV235 conditional word
$$
 F(z)=\prod_{a=1}^n Y(z+k_j r z_a),\qquad
 r=m/m_{i_j},\qquad h=F-W_sF .
$$
Here $Y$ uses the unselected law's mean and separated denominator, including when the local function is evaluated on $W_s$. Set $H_j\ge 2$ so $2\|F\|_\infty\le H_j$ by the deterministic bound in UV235 §2. The word needs a cube of side $b=K_j r$ with $K_j$ fixed from stage data before the delays, for example twice the sum of the largest coordinate offset magnitude in level units, $d_j$ and four. Set $P=2b$. If necessary enlarge the scale request so $P\le m$ at each admitted stage. Use the iterated order $\lim_{j\to\infty}\limsup_{N\to\infty}$ on the same trajectory.

* The normalized four-field pressure of GP274 with the single word $F$ at unit weight tends to zero at $u=m^{-9/2}$.
* On any product grid $G$ as in (2) with $B'\asymp_j V/m^4$, both the signed and squared roots of SP278 for this word tend to zero at either even order $k\sim\beta s^3$ or $k\sim uV$. This includes a much sparser grid than $G_P$ when the stage is large.

These are upper estimates on unaveraged readings. They allow diverging normalization in the outer limit. For the temporal pair at distance $\ell_j=k_j/m_{i_j}$ the unselected covariance of the normalized constituent readings is one by construction. Thus a vanishing pressure here does not indicate pointwise disappearance of the signal.

**Dense pressure.** Write $\varepsilon_j=[j(1+H_j)^2]^{-1}$. For any $t=t_N>0$ tending to zero with $j$ fixed we arrange
$$
                     \limsup_N R_P(t)/(t B)\le \varepsilon_j.        \tag{7}
$$
Here only the tight pitch $P=2K_j r$ occurs. The key is that its density among level-$i_j$ sites is $(2K_j)^{-4}$ up to rounding, with no factor $m_{i_j}^{-4}$.

For clarity, on the auxiliary fine torus of side $L_*=m L_{p_N}$ let $V_*=(L_*/r)^4$. Denote the exact blocked reference law by $\xi$. The proof of [GL143i §§2–5](gaussian143i.md) with [PN144 §3](wp144a.md)'s tiles gives, for deterministic $|a_x|\le1$ on the output sites and $|w|\le1$,
$$
 V_*^{-1}\log E_\xi\exp\left(w\sum_x a_x(g_x-c_*)\right)
                  \le e_*+ C_j w^2 .                                \tag{8}
$$
Here $g_x$ is the product on the actual output plaquettes, using the same affine normalization of $X$ as in $Y$, and $c_*$ its infinite Gaussian comparison mean at the actual symbol and normalization. Distinct enlarged boxes in this one stencil are disjoint for large $j$, so its fine conditional mean is $F$ at the corresponding origin. No independence between stencils is needed. At a fixed stage the sup and Lipschitz bounds on $g$ are finite uniformly in $N$ by UV235. To check the weighted extension, the bad-tile, crossing-stencil and chart remainders there were bounded in absolute value. The Lipschitz bound on the sum in each tile still costs at most $C_j$ times the square root of tile volume by bounded stencil overlap. The comparison of Gaussian means uses the **sum of absolute** covariance entry differences at each fixed offset from the trace norm estimate, followed by uniform continuity. Thus the centering error remains uniform over the weights. These bounds and the unaltered lower normalizer give (8), with $e_*$ arbitrarily small by increasing the fixed-stage threshold and auxiliary volume.

For either the torus law $W_s$ or its tilt $\nu$ by $\pm t\sum_{G_P} F$, tile the auxiliary torus with independent copies of the corresponding $s$-box, using restrictions on the remainders. Use translated copies so the grid's anchors lie on the global $r$-lattice. Each translate need move by less than $r$ in each coordinate. The entropy against the auxiliary reference, per output site after the same history, is bounded by
$$
 \delta_*\le C r^4\left[\frac{D(\nu\Vert W_s)}{V}
     +(\beta+y)(1/s+1/L_*)+|\beta-y|\right],\qquad
                 y=\beta(N,p_N).                                    \tag{9}
$$
For the untilted input use zero for $D$. Indeed the cost per complete or restricted tile relative to its untilted version is at most $D$ by data processing, including translates. Choose $L_*\gg s$. The comparison of those references uses the seam and normalizer argument in UV235 (2) or SP278 §4. For a partial tile the conditional internal law differs from the open law only by boundary faces, uniformly in the exterior. Also $D\le 2t H_j B$ by boundedness, so its contribution tends to zero at fixed stage. In (8) select just the aligned grid anchors in complete boxes whose stencils stayed off the joins and the shifted seams. Lost fractions are $O_j(P/s+s/L_*)$. The two signs in the entropy inequality now bound
$$
 \left| E_\nu B^{-1}\sum_{G_P}F -c_*\right|
 \le C(2K_j)^4\left[(\delta_*+e_*)/w+C_j w\right]
              +O_j(P/s+s/L_*)                                      \tag{10}
$$
for $0<w\le1$. This uses the same $c_*$ on both inputs. It never requires the tilted law to be stationary.

For each word on the finite stage list choose $w$ small enough first. Raise the UV235 threshold $T_j$ to absorb $e_*$, then take $p_N$ sufficiently far along its cluster sequence to absorb the coupling and auxiliary-side errors for the finitely many stages in play. The terms $\beta r^4/s$ vanish in the inner limit. These choices make the limsup in (10) at most $\varepsilon_j/2$ for both inputs. Subtract the untilted mean. The tilted expectation bounds the normalized log moment by nonnegativity of relative entropy, giving (7). The requests are finite at each stage and can be taken on the same enumerated lists as in UV235, with every fixed rational list eventually included.

**Consequences.** For the single four-field pressure apply (1) at $v=uH_j$, conditioning as in §2 since $|\Delta F'|\le H_j$. Its upper limit is at most $2H_j\varepsilon_j$ by (7), since $vP^4=O_j(m^{-1/2})$. For (2) take $t=\sqrt{k/B'}$ with $k$ either designated even order. Then $t\to0$, $tB'/k\to\infty$, and $\beta s^3/(tB')\to0$, $\beta P^4/(st)\to0$. If $X=B'^{-1}\sum_G a_z h_z$, both signs give
$$
 \Pr(|X|>c+x)\le 2e^{-tB'x},\qquad
 \|X\|_k\le c+2k/(tB')
$$
with $c$ the right side of (2), by tail integration. For $a_z=1$ this bounds the ordinary mean's norm. For $a_z=h'_z/H_j$ from one independent field the bound holds conditionally and hence after integration. The norm of the product mean therefore has upper limit at most $H_j\varepsilon_j$. Apply SP278 (1) to each, paying $O(H_j^2\sqrt{k/B'})$ at fixed $j$. This proves the two assertions.

## 5. Scope, tests and decision

The [runner](matching279.py) enumerates a $4$ by $4$ positive spin transfer with a mixed difference on the elementary square. Its checkerboard source exceeds the unreflected repeat and the incorrectly halved parity tilt. A rare static sign with probability $2^{-3U}$ has a nonzero order-$U$ root while its small cosh pressure vanishes, with failure after doubling the tilt. Neither control is a Wilson trajectory.

Compared Marek Biskup, [Reflection positivity and phase transitions in lattice spin models, Theorem 5.8, (5.34) and proof through (5.46), pp. 44–46](https://arxiv.org/pdf/math-ph/0610025#page=44). The proof homogenizes one coordinate at a time by reflection Cauchy. Its regular blocks require compatible tori and reflections. Section 1 uses a common multiple and the transfer proof, including empty gaps of different sizes. Compare also [FP272](fold272.md) for coupling arrays and [GA30](activation30.md) for arbitrary marked kernels. The independent mask comparison is related to Aolin Xu and Maxim Raginsky, [Lemma 1 and Appendix A, (A.1)–(A.2)](https://arxiv.org/pdf/1705.07809#page=11). Their decoupling bound requires a centered subgaussian moment at every real tilt under the product law. We have only (8) with an additive error on a bounded interval, so (10) uses the two fixed tilts directly. Searches of default-branch code and open PRs on Wilson ultraviolet pressure, Gaussian adaptive tilt, sparse chessboard pressure, source mask reflected grid and tilted four replicas gave no matching result. No novelty claim.

**Decision.** Test (4) on a single fixed joint history word with overlapping neighborhoods at a fixed physical level. Keep (6) when only the smaller order can be reached. Section 4 does not permit taking $j$ to infinity with a fixed physical stencil. Descending from level $i_j$ to such a stencil generally occupies order $m_{i_j}$ sites per axis and the tile and Lipschitz errors in (8) have no supplied uniform bound then. Neither simplicity on the unselected match, a total interacting identification nor any physical gap follows from the moving tests.

