# CB200. Compact concentration suffices after rare Wilson selection

26 December 2026 UTC. Working deduction on the ordinary isotropic pure four-dimensional Wilson SU(2) circles of [CR200](critic200.md), including their probability Haar and transfer conventions. This uses the same two orders of limits as [TV195 (8)](thermal195.md). It removes the vanishing two-size condition of CR200 as an additional input when that strict compact pressure hypothesis is available.

## 1. Statement

Use the physical sequence and retained pins of [round 199 (4)](sources199.md), with $j=r+t$, $H=2j$, $s=mL$, $j/m\sim C_*\log L$, $r/j\to\xi\in(0,1)$, $m,L\to\infty$. Write $a,b$ for its backward and separate forward distances and require $\min(a,b)/m\to\infty$. Set $c=\lceil m\rceil$. Suppose there are positive integers $B_j\to\infty$ (here the subscript indexes comparisons), $d_j=2B_j c$ and even $D_j$ with $D_j/m\to v_j<\infty$ at fixed index, $v_j\to\infty$, such that
$$
 \limsup_{j\to\infty}\limsup_m
 d_jD_j^3[p(d_j,D_j,D_j,D_j)-p(H,s,s,s)]<\log2.                  \tag{1}
$$
Use the same coupling in every unnormalized pressure. Then either information hypothesis of CR200 §3 suffices at $0\le\delta<3$, with **no further selected bias hypothesis**. On the same nontrivial total one-point and positive-time Gram match there, the vacuum is simple and the spectral edge on its full complement is at least $(3-\delta)/(2(1-\xi)C_*)$. In particular the heat test can use the separate draw and the same rare selection at all placements. No estimate of (1) or that information on an interacting calibration is claimed.

## 2. Spend bounded entropy per block

Choose a slowly increasing diagonal in (1) with lengths $d,D$ such that $\min(d,D)/m\to\infty$, $\max(d,D)=o(\min(a,b,H))$, and $dD^3\Delta\le c_0<\log2$, writing $\Delta=p(d,D,D,D)-p(H,s,s,s)$. At each fixed index the aspect limits and strict upper allow this diagonal. Keep $P$ for the original law, $\nu$ for the ordinary compact law on $(d,D,D,D)$. Put $N=\lfloor s/(2D)\rfloor^3$ disjoint spatial blocks of side $D/2$ on pitch $2D$. Inside each allow a finite record $S_u$ supported strictly in the block in a common temporal interval of width less than $d/2$. Use invariant readings and independent private coins. Let $S$ collect the blocks. Against the original joint law allow any change $Q$ of entropy $h$. Then
$$
 D_{\rm KL}(Q_S\Vert\prod_u\nu_{S_u})+I_Q(C;S)
       \le O(h+s^3 d\Delta)=O(h+N),                              \tag{2}
$$
where $C$ is optional and lies on the complementary time arc at both gaps at least $d$. Its comparison law with $S$ must be the ordinary joint law.

First split $C$ on the **original** field, paying $h+2G_d(s,s,s)\le h+4ds^3\Delta$ by CR200 §2 and the temporal secant from $H$ to $d$. Next shorten time for the record alone. For $P_0$ on $(d,s,s,s)$, [TV195 (2)](thermal195.md) in time alone gives
$$
 2\log E_P e^{f(S)/2}\le 2ds^3\Delta+\log E_{P_0}e^{f(S)}
$$
for any bounded real $f$. Indeed first repeat the entire marked half-slab $2\lfloor H/d\rfloor$ times with alternating reflections by TV195's two-basis convexity, and then shorten to $d$ by Hilbert–Schmidt squares. The rounding factor $H/(d\lfloor H/d\rfloor)$ is at most two. Private randomness passes by conditional Jensen. Thus the record entropy against $P_0$ is at most $2h+2ds^3\Delta$. Apply the spatial argument of CR200 (2) to the **blocks as units** on $P_0$. Only the three spatial secants from $s$ to $D$ are needed, valid also for $d<D$. Their combined pressure difference is at most $\Delta$. This proves (2). Shortening time only after summing spatial costs would instead pay for the original long time.

## 3. Internal estimates on the ordinary compact law

Use the following consequence of [TV195 §4, (9)](thermal195.md) on $\nu$ in the spatial direction $z$. For every translated bounded invariant real mark $Y$, $|Y|\le1$, of bounded physical widths, allowing moving marks,
$$
 \lim_{k\to\infty}\limsup_m
      \operatorname{Var}_\nu\big(k^{-1}\sum_{i=1}^k\tau_{ic e_z}Y\big)=0 . \tag{3}
$$
Indeed compare $\nu$ with the **fixed-index** smaller boxes of (1), oriented with $d_j$ along $z$. For each fixed index these eventually fit, all four ratios of long to short lengths diverge, and the pressure cost is at most the one in (1) since $p(d,D,D,D)\ge p(H,s,s,s)$. The proof of TV195 (9) applies to unequal transverse lengths. Its spreading and shortening operate separately on each coordinate and each of the four rounding factors tends to one. Explicitly, failure of (3) gives long averages with variance bounded below. Subdivision then gives a stationary subsequential process of fixed-stride readings with a nonconstant invariant average. Two disjoint open intervals about support points of that average have positive inner masses. For any fixed number $q$ of consecutive smaller half-cells their trimmed averages all approach this same random variable in the successive limits, first along that one subsequence and then as the comparison index increases. TV195 (7) forces each interval to cost at least $e^{-c_1}p_*^{16/q}$ of the smaller-box law, with $p_*>0$ below its inner mass and the limiting upper in (1) below $c_1<\log2$. Let $q$ grow to get a contradiction.

For the centered mark $Y-E_\nu Y$ and either axial orientation the reflected return tends uniformly to zero at gaps $l/m\to\infty$, $l/D\to0$. To see this, average $k$ translates inward from its facing boundary. Its reflected return at gap zero is the average of the original returns at $(i+j)c$, $1\le i,j\le k$, and is bounded by the raw variance in (3). For fixed $k$ each such gap is eventually below $l$. Convexity of the original return to the opposite endpoint $D-2\operatorname{width}_z(Y)$ and boundedness there put its value at $l$ below that average plus $O(l/D)$. Send $k$ to infinity last.

In each block take $K\to\infty$ copies on one $z$ line at pitch $u$ with $u/m\to\infty$ and $Ku=o(D)$, all fitting strictly inside. For example use $K=\lfloor(D/m)^{1/3}\rfloor$, $u=Kc$. For $Y=F=(J-E_P J)/2$ as in CR200 and private signs $S_i$ of these means, put $r_i=E_\nu[S_i\mid S_{<i}]$ in line order. The preceding return estimate gives
$$
 E_\nu K^{-1}\sum_i |r_i-E_\nu F|=o(1),\qquad
 \operatorname{Var}_\nu(K^{-1}\sum_i Y_i)=o(1)                      \tag{4}
$$
with the variance also for $Y_i=F_i F_i'$ at each fixed physical reflection gap. For the first, test the centered current mark against $r_i-E_\nu F$. A spatial reflection plane about a third of a pitch before the mark separates all previous signs. Reflection Cauchy bounds the squared predictor norm by the centered axial return at that doubled buffer, since the other reflected norm is bounded by the raw predictor norm. For the second, use midpoint reflection Cauchy on each pair of centered marks. Both self-returns vanish uniformly by the gap range, allowing one lattice step for rounding. Diagonal terms cost $O(1/K)$. Adding independent binary readings of the product changes this variance by at most $1/K$.

## 4. Transfer to the selected prefixes

Use the conditional law of both flags at each fixed physical gap, so $h\le2\log(1/p_G)=o(N)$ since $N=L^{3+o(1)}$. The first-arm $(C,S)$ and its reflected counterpart separately have ordinary comparison laws by bridge disintegration before selection. For each use (2) and order the signs by blocks then along the line. Binary Pinsker bounds the average change from the actual full $Q$ predictor to the compact within-block $r_i$ by $O(K^{-1/2})$. Switching to predictors under just the respective single flag costs at most $\sqrt{2h/(NK)}$.

Moreover the average marginal block entropy against $\nu$ is bounded by (2) divided by $N$. Thus any uniformly bounded block statistic approaching zero in compact probability does so in selected mean averaged over blocks. Indeed for events of compact probability $p_0\to0$ the average selected probability is at most $(O(1)+\log2)/\log(1/p_0)$ by binary divergence. Apply this to (4), also to the variance bound with auxiliary signs for the product. Apply the same argument to $P$ with $h=0$. The single-mark averages therefore identify $E_\nu F=E_P F+o(1)=o(1)$ and the pair averages under selection differ from $B_F(l)$ by $o(1)$. All channel changes in CR200 (3) now cost $o(1)$. The same predictor argument at $Q=P$ handles the unselected RD199 alternative. The interpolation and spectral argument of CR200 §3 apply with $n=NK=L^{3+o(1)}$.

The strict margin in (1) matters. Two equally weighted static labels cost $\log2$ in the fixed-index compact limit and already make (3) false. The entropy transfer alone would allow conditioning on just one of them. [Finite controls](compact200.py) test the order of comparison and loss of a label at equality. Use (1) when available, otherwise keep the distinct two-size and selected exterior tests. No interacting matching or gap claim, independent check or formal verification.
