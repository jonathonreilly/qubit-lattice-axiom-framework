# FM287. A fractional matching bound for one positive Wilson orientation

30 December 2026 UTC. Same-family working proof using [CP142 §§2–4](period142.md), [CR141 §§1–2](critic141.md), [CR142 §1](critic142.md), [DP256](drift256.md), [LV286](vacuum286long.md) and their stated inputs. [Exact finite controls](vacuum287.py). No empirical input or independent verification.

## 1. Two uses of one rectangle

Use isotropic pure four-dimensional Wilson SU(2), probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Hold $0<\beta<\infty$ fixed across every volume of a comparison. Take $n=4t=2M$, $t\ge4$ integral. On $(l,n,n,n)$ let $C_l$ be the **raw** partition averaged over the eight electric twists in one fixed long direction $i$. Use the ordinary Perron root $\lambda_n$ on the spatial **cube** of side $n$, including time links, both half actions and gauge projection. Define
$$
             1+x=C_t/\lambda_n^t,\qquad S=C_{2t}/C_t^2 .
$$
The ratio $S$ uses no Perron input. For even $t$ it has the two independent circle reading of CP142 §6 with score zero or eight, including independent magnetic backgrounds before weighting.

* **Fixed physical size.** For all sufficiently large $M$, either condition
$$
          x\le5/56 \qquad\text{or}\qquad S\ge3186/3721                 \tag{1}
$$
gives ordinary neutral contraction off the Perron vector at most $e^{-c/M}$ per step on **every** integer spatial cube of side $s\ge n$, with absolute $c>0$. The implication uses DP256 (1) after choosing one of two lists once at side $n$. On $M/m\to A\in(0,\infty)$, $m$ inverse spacing, this gives a simple vacuum and edge at least $c/A$ on a total ordinary stationary match of local gauge-invariant buffered readings with constants, as specified in §3.
* **Growing auxiliary size.** On the geometric inputs of [SV286](vacuum286.md) and LV286, take $n$ dyadic and sufficiently large. For each fixed $1<K<2$,
$$
 \boxed{\quad 1+x\le K\ \Longrightarrow\
 \operatorname{Var}_\mu(\Pi f)
      \le C_K(\ell/n)^2\operatorname{Var}_\mu f .\quad}                 \tag{2}
$$
Here $\mu$ is any stationary infinite-lattice Gibbs law, $\Pi$ conditions on joint translation invariants, and $f$ is any raw second-norm reading of an even dyadic $\ell$-cube, $\ell\le n$. A fixed lower margin on $S$ above $1/2$ suffices. At $m=o(n)$ this is the unselected vacuum conclusion of LV286, now at $t=n/4$ in place of $29n/128$. The physical edge needs separate control in this regime.

## 2. All eight vertices have equal fourth-power sums

The following estimate holds for the actual Wilson integrals. It also holds with a repeated positive bounded cell weight as in LV286 §2, invariant under signed cell permutations and flat flips, supported strictly inside each cell. In this variant all lengths are even cell counts, and $\lambda_n$ denotes the positive root per lattice step of the ordinary one-slab Perron value with that weight.

Read $l$ as time. As in CP142, put $I=\{b\in\mathbb F_2^3:b_i=0\}$. For each magnetic background $b\in I$ and electric label $q\in I$, list the $t$-powers $y$ of transfer ratios in that sector in **common ordinary** Perron units, counting multiplicities. With cells, use absolute slab ratios raised to the number of cells in $t$. Mark one ordinary neutral Perron one. The entries lie in $[0,1]$, and for $p=1,2,4$,
$$
 F_{b,q}(p)=\sum_{b,q\ {\rm sector}}y^p,\quad
 Z_p=\tfrac14\sum_j y_j^p=C_{pt}/\lambda_n^{pt},\quad
 F_{b,q}(p)\le F_{b,0}(p)\le F_{0,0}(p).
$$
The factor $1/4$ arises because two long-axis electric twists become magnetic, and the third gives the even projection on the $i$-flip. Raw positivity gives the first sector inequality. To get the second, average the electric bit meeting a spatial direction, read that direction as time and delete the incident magnetic flips against the even projection, repeating as in CR141 §1. The slab transfer need only be self-adjoint since all powers here are even for cells. The same deletion without the projection and long even roots bound every magnetic slab norm by the ordinary one. All flips are on cell boundaries. These observations also justify using the cube interchange of CP142 (4) with the weights. In particular $Z_4=F_{0,0}(4)=:L\ge1$, $x\ge0$, $S=Z_2/(1+x)^2\le1/(1+x)$.

Number the sectors $4b+q$ using the transverse two-bit integers. The six sets
$$
\begin{array}{lll}
 (1,8,11,13,15)&(1,9,10,12,14)&(2,4,7,14,15)\\
 (2,5,6,12,13)&(3,4,6,10,11)&(3,5,7,8,9)
\end{array}
$$
each have fourth-power sum $L$ by CP142 (5). Indeed interchange of the short and reference directions at $l=n$ gives the symplectic Fourier identity there. On summing over one displayed set the character sums are $5,-3,1$ at the origin, in the set and elsewhere. Its sum $H$ satisfies $4H=5L-3H+(3L-H)$.

Use these sets as six vertices. Each nonzero sector occurs at two vertices, and the fifteen pairs are distinct. Put one edge between the corresponding vertices for **each level** of the sector. Add two more vertices joined by all the origin levels. Every vertex has incident fourth-power sum $L$. Dividing by $L$ gives a fractional perfect matching. Parallel edges are essential.

Order $1=y_1\ge y_2\ge\cdots$ with the marked one first, padding by zeros. Write
$$
 T=\sum_{j\ge5}y_j,\qquad d_j=1-y_j\ (1\le j\le4),\qquad
 d=d_4,\qquad D_*=\sum_{j\le4}d_j,\qquad T=4x+D_* .
$$
We claim
$$
                       2y_5\le T+d.                                 \tag{3}
$$
For $y_5>0$ consider its edge $e$. If the first four edges do not match, some vertex is missed and another is covered at least twice. Thus $L\ge2y_5^4$. At the missed vertex even after removing $e$ at least $y_5^4$ remains. The first powers of the remaining tail therefore sum to at least $y_5$.

If the four edges match, and $e$ does not parallel a matched edge, take an endpoint of $e$ and its matched partner. After removal of their common matched edge both have the same residual fourth-power sum. At the partner this sum is at least $y_5^4$ and excludes $e$. If $e$ is parallel to the marked edge, $L-1\ge y_5^4$ and any original vertex has at least $L-1$ left after removing its matched edge. Finally if $e$ parallels a nonorigin matched edge, the whole sector has first-power sum at most $F_{0,0}(1)=1+u$. Since the matched edge contributes at least $1-d$, we have $y_5\le u+d$. Here all the $u$ is in the tail away from $e$. This proves (3), including arbitrary ties.

Consequently
$$
  \sum_{j\ge5} y_j^2\le (T^2+d^2)/2,\qquad
  \boxed{\quad x\le5/16\quad\Longrightarrow\quad Z_2\le1+2x^2 .\quad}  \tag{4}
$$
For the first inequality use $y_5 T$ if $y_5\le T/2$, otherwise use $y_5^2+(T-y_5)^2$ and (3). For the second, put $\Delta=4x\le5/4$. The bound
$$
 4\le\sum y_j^4\le3+y_4^3(1+\Delta)
$$
follows by bounding $y_j^4\le y_4^3y_j$ for $j\ge4$ and $y_j^4-y_4^3y_j\le1-y_4^3$ for the first three. Thus $y_4^3\ge4/9>(3/4)^3$, $D_*\le3d$. Subtracting $4+\Delta^2/2$ from the sum of squares gives at most
$$
 D_*(\Delta-2)+D_*^2/2+\sum_{j\le4}d_j^2+d^2/2
 \ \le\ D_*(\Delta-2+3d)\le0 .
$$
This halves the quadratic coefficient in LV286 §4. It uses sector domination as well as the cube equality.

## 3. Choosing the list at half period

If $S\ge3186/3721$, then $x\le S^{-1}-1<5/16$. By (4),
$$
 S\le(1+2x^2)/(1+x)^2 ,
$$
decreasing up to $1/2$ and equal to the threshold at $5/56$. Thus either input in (1) gives $4x\le5/14$. Now $y_4^3\ge14/19>(9/10)^3$ and $T\le5/14+3/10<2/3$. By (3), $y_5<2/5$. Since the first four fourth-power deficits sum to at least $3D_*$ and at most the tail fourth powers,
$$
 D_*\le T y_5^3/3 < 1/64 .
$$
Hence $T<3/8$, $y_5<(3/8+1/64)/2<1/5$, $D_*<1/1000$ and $T<5/14+1/1000$. Also $u=F_{0,0}(1)-1\le4x$ since the nonorigin first powers sum to at least $3L$. All neutral excitations are in the tail. Here $L\le1+u^4<2(9/10)^4$, so the top four edges form a matching.

At period $t$ consider the ordinary nonzero charges $(0,q)$ and complementary charges $(q,q)$ with $q\in I\setminus\{0\}$. Each triple of sector sums has the form $(U,U,V)$, $V\le U$, and its invisible all-odd charge is also at most $U$. This is CR142 §1. For the ordinary table pair electric inputs differing at a singleton bit. The difference with that bit absent minus present is nonnegative by deleting its incident twist in the corresponding time reading. The singleton coefficient adds all these differences with positive signs. For the second table convolve all six twist entries with $(-1)^{e\cdot b}/8$. In each time reading this changes the electric coefficients to $F_{b+q,q}$ in the extended three-bit notation, retaining the directional Fourier positivity needed in the deletion. No raw positivity of that transformed table is used.

No complementary charge can contain a top-four edge. Otherwise both complementary singletons have sum at least $y_4$, as do their two magnetic charge-zero partners by raw positivity. Each of these four distinct sectors must then contain a top edge since $T<y_4$, impossible alongside the marked one. If an ordinary nonzero charge has a top edge, both ordinary singletons do by the same argument. In the displayed six sets their labels $1,2$ force the last matched edge to have label $3$. Thus either the two triples are both in the tail, or all three magnetic charge-zero partners of the complementary triple are also in the tail. The latter partners dominate that triple termwise. In both cases one can choose a triple with
$$
                           2U+V\le(T-u)/2.
$$
Use its whole list, ordinary or signed, at $M=2t$. The seven nonzero charges contribute at most $4U^2+3V^2\le(2U+V)^2$ by powering each sector separately and using $V\le U$.

Put $z=(L-1)^{1/4}$. Every neutral excitation is at most $z$. At each original vertex the incident first powers sum to at least $1+z$, since at fixed sum in $[1,2]$ the fourth powers are maximized by filling a one then a single remainder. This follows by moving mass to the larger of two fractional entries and taking limits. Double counting gives $3z\le4x-u$. The excited sum on the chosen full list at $M$ therefore satisfies
$$
 \min(O,D)-1\le u(4x-u)/3+(T-u)^2/4
            \le T^2/4 < \tfrac14(5/14+1/1000)^2<1/31 .             \tag{5}
$$
Here $O,D$ are the two normalized sums of CR142 at $M$. This argument for (5) uses the unweighted Wilson law. Apply DP256 (1) to the successful list without switching it at larger sizes. Both lists include the full ordinary neutral sector. Only the ordinary choice also bounds every ordinary charged sector.

On a stationary cylinder every local gauge-invariant reading in a nonwrapping spatial box yields a neutral vector. A flip cut can be moved outside the support by a center gauge transformation through its whole time slab, as in [OW256 §3](oriented256.md). For any such centered vector $v$ and previous wait $h\ge0$ in lattice steps,
$$
 \|R_s^{h+\lfloor mT_0\rfloor}v\|\le
      e^{-c\lfloor mT_0\rfloor/M}\|R_s^h v\|,\qquad T_0>0.
$$
Take the ordinary spatial limit first at fixed cutoff, then refinement. If constants and these local strictly buffered vectors with convergent means and translated Grams span a dense subspace of the specified strongly continuous reflected completion, the centered norm bound extends by continuity. The spectral theorem gives simplicity and the edge $c/A$ there. This needs no lower bound on overlaps. No assumption about density on a larger space is implicit.

## 4. A quarter period on a growing auxiliary cube

Use LV286 §§1–2 with $a=1/4$, $w=n/128$, $k=t/w=32$. The bound $1+x\le K$ controls ordinary heat at $t$ by $8K$ using positivity, and the ordinary neutral complement at $n$ by $K-1$ since $Z_4\le Z_1$. Thus the median comparison of SV286 §2 has empty-interval factor at most $(K-1)^{1/8}$ and bounded ordinary half-period heat. Along failure of the bounded-test estimate there, it supplies a signed-permutation invariant interior cell event $U$ rare on the ordinary stationary $n$ cylinder, whose complement is rare under a stationary Gibbs conditioning. Use the two penalties $G=\exp(-hN_U)$ and $B=\exp(-h(N-N_U))$ of LV286 on the $N=k\,128^3$ cells. Take the cutoff limit at fixed $h>0$ along a subsequence with $n^4(P_n-P_\infty)\to C\ge0$ in the ordinary pressures of LV286, then take $h\to\infty$.

Write $Q_0$ for the ordinary infinite-time $G$ pressure on the spatial cube and $\lambda_G=\exp(n^3 Q_0)$. Put $x_n=C_t(G)/\lambda_G^t-1$. LV286 (2) gives $n^4(Q_0-P_n)=o(1)$ and $n^4(P_{B,\infty}-P_\infty)\ge-o(1)$ by the stationary test vector and Gibbs entropy estimate respectively. The reference-axis neutral trace contains the ordinary rectangular Perron term with coefficient one, so $C_t(B)/\lambda_n^t\ge e^{-C/4-o(1)}$. Using $G+B\le1+e^{-hN}$ under each positive raw twist gives
$$
   0\le\limsup x_n\le(1+e^{-hN})K-1-e^{-C/4},\qquad
   X:=K-1-e^{-C/4}\in[0,1).
$$
The strict bound $K<2$ implies $-\log(1-X)<C/4$.

For $Q_j$ with $j$ additional infinite spatial lengths and $3-j$ remaining sides $n$, set $d'_j=n^4(Q_0-Q_j)$. Then $d'_0=0$, $d'_3\ge C-o(1)$ since the bulk $G$ pressure is no larger than $P_\infty$. For $p=1/4$ or $1/2$ the ordinary reciprocal-length secant gives
$$
 d'_{j+1}\le\frac{d'_j+\log(C_{pn}(G)/\lambda_G^{pn})}{1-p}.
$$
Indeed the pressure shortened to $pn$ in one remaining direction is at most that with the other two spatial lengths $n$ by ordinary spectator monotonicity. This last ordinary infinite-time pressure is bounded using the unit Perron term in the **long** reference direction. There is no monotonicity claim for a list divided by four.

Taking $p=1/4$ three times gives the first upper below. For $X<5/16$ take $h$ sufficiently large that $x_n<5/16$ eventually. Use (4) on the **weighted** list, then the periods $1/2,1/4,1/4$ in order. This gives
$$
 C/4\le\frac{37}{27}\log(1+X),\qquad
 C/4\le\frac89\log(1+2X^2)+\frac79\log(1+X)\quad (X<5/16).           \tag{6}
$$
For $X\ge5/16$ the difference of $-\log(1-X)$ and the first right side is increasing and positive at $5/16$ by $16^{64}>11^{27}21^{37}$. For $0\le X\le5/16$ the difference with the second right side is zero at zero and positive at $5/16$ by $16^{16}128^8>11^9 153^8 21^7$. Its derivative has the sign of $2-16X+4X^2+64X^3$, a convex cubic positive at zero and negative at $5/16$, so the minimum is at an endpoint. This contradicts the strict lower in both ranges.

This proves the bounded-test estimate of SV286 §2. Its §5 uses [VG264 §2](vacuum264.md) to average a raw reading on a small fixed fraction of the auxiliary cube at cost $O_K((\ell/n)^2)$ times the raw variance in squared error off the invariant projection. The two events on either side of its median then have invariant conditional probabilities at least $1/4$. This controls the invariant variance by four times that error. Vertex gauge averaging preserves the invariant projection and decreases raw variance. Thus (2) includes arbitrary raw units, including those supported on rare events. For $m=o(n)$ this removes invariant weight for fixed physical boxes. VG264 §2 separately bounds the positive-energy return at delay $T_0\ge1$ by $O((1+T_0)^{-2})$ for such units. Pass to a total buffered match as in SV286 §1 before sending the delay to infinity.

## 5. Source comparison and discrimination

The search continues CP142, [PU142](purity142.md), DP256 and LV286. Default-branch code and open-PR searches for “Wilson fractional perfect matching” and “Perron vacuum purity” returned no matching items. Compare Roger E. Behrend, [Theorem 22 and alternative proof with Proposition 9](https://arxiv.org/pdf/1301.7356#page=29), for a finite undirected graph with nonnegative prescribed vertex sums. A feasible point is extreme precisely when every support component is a tree or has a unique cycle of odd length. The proof tests a perturbation in the kernel of the support incidence matrix. Leaves force zero, an odd cycle forces zero by alternation, while an even cycle permits alternating signs. Two odd cycles joined by a path permit alternating changes with doubled path magnitude. Here even at six vertices the two disjoint triangles of weight $1/2$ satisfy the vertex equations without admitting a decomposition into perfect matchings. For countable spectra one can aggregate each sector to get a finite graph at fourth powers, but doing this before the first and second powers loses level multiplicity.

For a recent endpoint comparison see Telikepalli Kavitha, [MFCS 2026, Claim 11 and Appendix A](https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/html/LIPIcs.MFCS.2026.56/LIPIcs.MFCS.2026.56.html). On the induced bipartite marriage instance there with strict rankings, the vote against a perfect fractional matching can be summed on the edges of a fixed perfect matching. The proof counts each matched vertex once and averages its votes against its fractional neighbors. The matching case in (3) uses paired endpoints directly with common residual fourth powers. It needs neither preferences nor conversion to an integral mixture. See also Shi Li's [Fall 2026 lecture 2, §§1.1–1.2](https://tcs.nju.edu.cn/slides/aa2026/lp/notes/AA26-LP-02-integrality-en.pdf#page=3), including the alternating-path proof for a finite bipartite graph and the triangle exception. No graph integrality theorem supplies a Wilson estimate.

As in [the saved source record](sources286.md), the shared-label calculation in the OpenAI tensor manuscripts and Levent Alpöge's common-period argument are distinct comparisons. Here a level supplies the same fourth power at both incident vertices, while different levels in the same sector are separate summands. Replacing two levels $r,r$ by their combined first power $2r$ multiplies their fourth-power contribution by eight. Sampling the two incident vertices independently would lose the equality used at the matched partner. The two circles measuring $S$, in contrast, must be independent. No arithmetic assertion, release or formal certificate is imported.

* The cap $F_{b,q}(1)\le F_{0,0}(1)$ matters. Take the origin one and three disjoint edges each initially of weight one. Split one of the latter levels into $s,(1-s^4)^{1/4}$, $s\downarrow0$. The fourth-power equations remain exact, but $(Z_2-1)/x^2\to4$. This violates the cap. Instead place two levels $s$ on the alternative pairing of two matched edges and reduce those matched entries to $(1-s^4)^{1/4}$. Then the cap and equations hold and the ratio tends to two. Thus (4)'s coefficient is sharp for these incidence and cap conditions alone. Neither list is asserted to realize the full Wilson tensor.
* For the four identical blocks of CP142 §6 use a reversible reset with stationary masses $(1-p,p)$, $0<p<1$, and nonconstant eigenvalue $r$. At time $t$ put $y=r^t$. Then $x=y$, $S=(1+y^2)/(1+y)^2$ and the excess at $M$ is $y^2$, independent of $p$. A static extra copy attains $1+x=2$ and $S=1/2$. If $M(-\log r)\to0$, the strict margins fail even when $p\to0$ arbitrarily fast. A fixed positive physical energy passes (1) at sufficiently long fixed physical time. Many copies can fail despite a gap.
* For a gapless comparison on growing $n/m$ take independent signs indexed by $k\in\mathbb Z^3\setminus\{0\}$ with physical energies $v m |k|_1/n$, using the same trivial twists. The product heat at $t$ has log at most $[(1+z)/(1-z)]^3-1$ for $z=e^{-v/4}$. At $v=4\log 32$ this is below $1/2$ and (2)'s thermal test passes while the least energy tends to zero. This list has no asserted common Wilson pressure comparison. For a separate fixed-aspect check, the six modes of the zero-deleted even massless scalar in CR141 §5 already contribute $21e^{-2\pi}>1/31$ at $M$ from two quanta. These comparisons distinguish the two scales and the all-level requirement.

**Decision.** Test the one-orientation ratio (1) on the interacting trajectory at a fixed physical size. It removes the need for a separate early estimate if the stated total stationary local match holds. If that threshold is inaccessible, keep the strict $1/2$ margin at growing size for vacuum selection and retain the separate early heat test of [GA30.5](activation30.md). No such Wilson lower, interacting total construction, unrestricted charged contraction, unconditioned simple vacuum or physical mass gap has been established.
