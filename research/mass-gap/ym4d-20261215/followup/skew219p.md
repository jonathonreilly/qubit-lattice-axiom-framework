# SA219p. Early logarithmic heat with a late test on invariant events

27 December 2026 UTC. Working proof on isotropic four-dimensional pure Wilson SU(2) at fixed $0<\beta<\infty$, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$, periodic spatial side $s$, infinite stationary time. Take a local weak spatial limit along any diverging sides. Write $V=s^3$, $P$ for the stationary Perron transition on physical rows, $K$ for the equivalent positive transfer divided by its Perron value, and $P_\infty$ for time translation on the full local reflected completion. Spatial frequencies are one-bond angles. Use the finite cube bound [WH219p (8)](weak219p.md) and the local insertion construction [NZ218 (2)](neutral218.md).

## 1. Separate the two scales

Let $\Pi$ average spatial translations and $h_0(j)=\operatorname{Tr}\Pi K^j$. For integers $u\ge1$ suppose
$$
 G_s=\log(Vh_0(2u)),\qquad 2u\sim C\log s,\qquad
 G_s\le s^{\delta+o(1)},\qquad 0\le\delta<3,\quad C>0 .           \tag{1}
$$
For a separate integer lag $b_s\ge1$ suppose
$$
 b_s=o(V),\qquad b_s^{2/3}G_s=o(V).                              \tag{2}
$$
At this late lag require just the following for each **fixed** $0<r<1/2$,
$$
 \liminf_s\ \inf_{r\le\mu(A)\le1/2}
 \Pr(Y_{b_s}\notin A\mid Y_0\in A)>0.                           \tag{3}
$$
Here $Y$ denotes stationary spatial rows with law $\mu$, and $A$ ranges over all measurable gauge- and translation-invariant row events. The positive lower can depend arbitrarily on $r$ and the cutoff. Then
$$
             \|P_\infty|_{\Omega^\perp}\|\le e^{-(3-\delta)/C}.     \tag{4}
$$
In particular the vacuum is simple. No independent ergodic selection is required. A sufficient late test is $\limsup h_0(b_s)<2$, since every centered invariant ratio to this power is at most $h_0(b_s)-1$. At an early log heat $s^{o(1)}$, (2) permits **every** $b_s=o(s^3)$, including $s^3/\log\log s$ rounded down. At $b_s=s^{a+o(1)}$, $a<3$, it suffices that $\delta+2a/3<3$. Both (1) and (3) are open at the intended couplings.

For inverse spacing $m$ take the spatial limit separately at every sufficiently large $m$. At $\beta_m\asymp\log m$, a test $2u\sim C_*m\log(s/m)$ at a common $\delta<3,C_*>0$ gives physical edge at least $(3-\delta)/C_*$ on any total nontrivial match with vacuum, centered norms and positive-time pairings converging as in NZ218 §5 and strongly continuous time. Indeed (4) first bounds every nonzero centered vector in the fixed-cutoff local completion over $\lceil mt\rceil$ steps by $e^{-t(3-\delta)/C_*}$ times its norm. This includes vectors after any earlier waiting time. Pass to the match and then use density and positive spectral calculus. Existence and identification remain separate.

## 2. Exact skew insertions at all spatial positions

Read any axis as the normal, on a finite ordinary four-torus first. Use the unprojected transfer $T=D C_0 D$ in this axis, with the product $C_0$ of convolution kernels $\exp[\beta(x_e\cdot y_e-1)]$ and tangential half weight $D$. The physical trace uses the gauge projection as in NZ218 §2. Take real exact **one-bond** marks $H$ in the gauge of that axis,
$$
 T_H=D L D=B T=T R,\qquad
 B=D L C_0^{-1}D^{-1},\qquad R=D^{-1} C_0^{-1} L D .              \tag{5}
$$
Here $L$ is finite harmonic on both arguments on a fixed list of links and equals the original convolution on the other factors. Finite sums with their own active lists are allowed. Inverses cancel on spectators and see only finite degrees on the active links. The kernel ratio to $T$ defines a bounded local mark. Restore normal links before raw expectations. Use jointly gauge-invariant insertions, so all operators commute with simultaneous vertex gauges. Adjoints and reflection about the bond preserve this class. It includes the last-bond approximants of NZ218 (2). Constants can depend on the fixed coupling, mark and supports, never on torus sizes.

Let $H^*$ be the bond reflection and $U$ the unit normal shift. Put $J=H-UH^*$. Its insertion across two steps is $T(R-R^*)T$. For an array of simultaneous insertions with disjoint enlarged tangential supports the product has insertion $T\prod_i(R_i-R_i^*)T$. Expand by choosing the first or second crossing for each mark. On the first use $T R_i$, on the second $R_i^* T$, with the corresponding signs. The kernels on each crossing factor after cancellation of common half weights and the disjoint local factors commute.

For the translates $J_i$ over **all spatial** locations and any real coefficients $a_i$,
$$
                   \log E\exp\Big(\sum_i a_i J_i\Big)
                           \le C_H\sum_i a_i^2 .                  \tag{6}
$$
First use one color of the array, so occupied normal intervals have disjoint step interiors or coincide, and at any common interval the enlarged tangential supports are disjoint. A bounded coloring exists by the cyclic distance graph on the normal positions followed by a bounded-degree graph in the tangential coordinates. For a time normal there is only one interval. For sufficiently small $|a_i|$, use $e^{a_i J_i}\le (1+a_i J_i)e^{C_Ha_i^2}$ with positive linear factor. Larger coefficients are paid for directly at cost $C_Ha_i^2$ each by boundedness. On each common interval the linear factors insert a product of $I+a_i(R_i-R_i^*)$ between the two transfers, of operator norm at most $\prod_i(1+C_H a_i^2)^{1/2}$ by skew-adjointness. Restoring the normal links gives the simultaneous marked kernel times the gauge projection at each step, by rotating the second row in that step. This projection commutes through the invariant operators. No unoccupied seam is needed. Evaluate the normal trace on the physical space. For period $n$, every $T$ has Schatten $n$ norm $(\operatorname{Tr}_{\rm phys}T^n)^{1/n}$ there. There are still exactly $n$ such factors. Hölder cancels the true partition function. Apply ordinary Hölder over the bounded number of colors with coefficients multiplied by that number. Finally take stationary time at fixed spatial side. Compare [ET54 §2](tail54.md) and [OL188i §2](link188i.md). No area term or period change occurs in (6).

## 3. The cost on the time pair

Use a fixed $J$ in a finite time slab placed in the future, and its time reflection with $u$ extra empty bonds. Call the two spatial arrays $X,Y$, using matching spatial indices. The joint law relative to the product of its marginals has relative entropy at most
$$
            I(X;Y)\le\log\operatorname{Tr} K^{2u}\le G_s .         \tag{7}
$$
The two arrays are obtained by independent extensions given the two boundary rows, so relative entropy contracts from the row pair. The density of this pair relative to product is the kernel of $P^u$ against stationarity. Its squared integral in the product law equals $\operatorname{Tr}K^{2u}$ by reversibility. Apply Jensen in the joint law. Extra empty bonds only decrease the bound. The translated traces $\operatorname{Tr}U_g K^{2u}$ are nonnegative by integration. Their average includes the unshifted trace with weight $1/V$.

Under the product law condition on $Y$ and use (6) with coefficients $tY_i$. The log exponential moment is at most $C_H t^2 V$. Relative entropy bounds the joint mean of $t\sum_i X_iY_i$ by this cost plus (7), by Jensen against the tilted product law. Optimize $t>0$. With brackets denoting the reflected row representative at a site plane, this yields
$$
 0\le\langle[J],P^u[J]\rangle\le C_H\sqrt{G_s/V},\qquad
 \|\mathbf1_{[0,E]}(-\log P)[J]\|^2\le C_H e^{uE}\sqrt{G_s/V}.    \tag{8}
$$
In particular the power vanishes for $E<(3-\delta)/C$.

For the time normal, (8) excludes this band in the local limit for each $J$ by weak convergence of spectral measures on $[0,1]$ from the fixed-time moments. Use a slightly larger $E$ first. For a bond-even or bond-odd $H$, the multiplier from $H$ to $J$ is $1-P$ or $1+P$ respectively. Hence the open **positive** band is excluded for all marks (5). These suffice by NZ218 (2). A fixed bounded real gauge-invariant polynomial future word, with an empty bond appended, is represented by such a mark translated to its last bond with error at most $\eta$ in reflected norm. The pointwise error is bounded by $\eta$ times the empty slab kernel, hence its pairing with its reflected copy costs at most $\eta^2$ by integrating the disjoint slabs. Any shift by a fixed number of steps has nonzero multiplier at every finite energy. Send $\eta\downarrow0$ and use density. An additional invariant vector could still escape this argument.

For a spatial normal and even $H$, also take $X_i=(H-U^h H)_i$ with any positive integer $h$, and $Y$ its time reflection. It stays bounded independent of $h$. In the product cost telescope the **first** array into $h$ unit differences before (6). The coefficient vector is a sum of $h$ translates, of squared norm at most $C_H t^2 h^2 V$. Thus
$$
 \|P^{u/2}[H-U^h H]\|^2\le C_H h\sqrt{G_s/V}.                       \tag{9}
$$
For odd $H$ use $H+UH$ directly in (8). These are estimates at the true thermal cost without independent replication of the Wilson field. Using a difference on the second side as a bounded reading is essential to the single factor $h$.

## 4. Closing a shrinking neighborhood of zero

It suffices to remove the common spatial atom on the centered representatives of time-bond marks (5). Indeed every time-fixed vector in the reflected completion is spatially invariant. To see this take raw time averages of a local future word. They converge in raw second norm to its time-invariant projection and give the corresponding mean ergodic limit in reflected norm by contraction. The commutator argument of NZ218 §2 puts the raw time-invariant projection in each spatial invariant space. Here take the $N$ averaging positions in **time**, reading a spatial axis as normal. The commutator and nearby fractions are $O(1/N)$ uniformly for temporal period $>2N$ plus the fixed widths. The trace exponent is the spatial side $s$. Take stationary time first, then the spatial limit, then $N\to\infty$ and finally the approximation error to zero. This uses no finite-side gap. Density extends the conclusion to the whole fixed space.

Let $W$ be one fixed time-bond mark, centered in the finite laws. It is enough to consider its spatial reflection-even component in all axes. A component odd in one axis has nonpositive raw correlations beyond the width in that axis by the reflected trace, so its directional average has variance $O_W(1/N)$ in the spatial limit, as in NZ218 §3. Write $f=[W]$ at the initial row, and use $\mathbf1_D$ for a spatial frequency projection. By WH219p (3), for $Q_z=\{p:\max_i|p_i|\le z\}$,
$$
 \langle\mathbf1_{Q_z} f,(1-P)\mathbf1_{Q_z} f\rangle
                     \le C_W(z+s^{-1})^3 .                         \tag{10}
$$
The Fourier representatives of WH219p are normalized by $V^{-1/2}$, so the contribution of each to (10) is divided by $V$. The corresponding raw measure dominates the reflected one on every frequency set by conditional projection.

Choose $d_s\to0$ so slowly relative to $\sqrt{G_s/V}$ and so fast relative to $b_s^{-1/3}$ that
$$
 \sqrt{G_s/V}=o(d_s),\qquad b_s(d_s+s^{-1})^3=o(1),\qquad
                  d_s=o((\log s)^{-1}).                           \tag{11}
$$
For instance take the geometric mean of $\sqrt{G_s/V}$ and $\min(b_s^{-1/3},(\log s)^{-1})$. This uses (1) and (2). At every fixed event threshold $r$, (3) permits some $\kappa_r\le1/2$ in WH219p §6 at all large $s$. Its proof gives $\lambda=1-\sqrt{1-\kappa_r^2}$ and $\epsilon/\lambda\le3r$, without needing $r$ to vary. In WH219p (8) the cube price is explicitly
$$
 C_W\left[d_s+s^{-1}+
       \frac{b_s(d_s+s^{-1})^3+\epsilon}{\lambda}\right] .
$$
Indeed the loss divisor enters only at the zero mode and Gaussian average there. Thus $\limsup_s\|\mathbf1_{Q_{d_s}} f\|^2\le C_W r$. Send $r\downarrow0$ **after** this limit. There is no dependence on an escape constant uniform down to mass zero.

### Approximating the same mark in three other directions

Fix $\eta>0$. In each spatial normal $a$ use NZ218 (2) to replace $W$ by a last-bond mark $H_a$ of (5) with error at most $\eta$ times the empty kernel of a fixed normal slab, including the empty appended bond. First approximate in sup norm by a gauge-averaged polynomial if needed. In particular for the average of $N$ consecutive translates in direction $a$ the **raw** second norm of $W-H_a$ satisfies
$$
 \left\|N^{-1}\sum_{j=0}^{N-1} U_a^j(W-H_a)\right\|_2^2
                \le \eta^2+C_{W,H_a}/N .                          \tag{12}
$$
For $s>2N$ plus fixed widths every distant pair inserts the two residuals in disjoint normal intervals. Their pointwise kernel bounds multiply under the positive complementary trace. Nearby pairs cost their fixed sup bounds. This argument also handles finite-volume centering by subtracting the same constant in both marks.

Move all marks forward by a common fixed number $M$ of time steps, depending on the approximants, to place them in the future. Denote the shifted $H_a$ representatives by $v_a$. For fixed $N$ sufficiently large and then $0<z\le1/N$, the averaging multiplier in (12) has modulus at least $1/2$ on $Q_z$. Therefore
$$
                 \|\mathbf1_{Q_z}(P^M f-v_a)\|\le 3\eta             \tag{13}
$$
for all large $s$. Decompose each $H_a$ into its own bond-even and bond-odd pieces. No equality of the even pieces across axes is assumed. For $0<l<z$ let $D_a(l,z)=Q_z\cap\{|p_a|\ge l\}$. Average (9) on the even piece over $1\le h\le\lceil 4\pi/l\rceil$. On $D_a(l,z)$ the mean squared difference multiplier is at least one, by the geometric series and $|\sin(p_a/2)|\ge |p_a|/\pi$. On the odd piece $|1+e^{ip_a}|\ge1$ there, so use (8). Hence
$$
            \|\mathbf1_{D_a(l,z)}P^{u/2}v_a\|^2
                       \le C_{H_a}l^{-1}\sqrt{G_s/V}.              \tag{14}
$$

### Two annuli, with no implicit rate of local convergence

Take $z_s=1/\log s$. On $Q_{z_s}\setminus Q_{d_s}$ use (14) with $l=d_s$ and (13), then (10) to remove the waiting time,
$$
 \|\mathbf1_{Q_{z_s}}(1-P^{M+u/2}) f\|^2
         \le C_W(1+M+u)(z_s+s^{-1})^3=o(1).
$$
This follows by scalar spectral calculus. Cover by the three $D_a(d_s,z_s)$. The limsup of the norm on this annulus is at most $9\eta$.

On $Q_z\setminus Q_{z_s}$ take $l=z_s$ in (14). Choose a fixed $0<E<(3-\delta)/C$ so small that $e^{ME}\le 2$. For the spectral projection $L_E=\mathbf1_{[0,E]}(-\log P)$,
$$
 \|\mathbf1_{D_a(z_s,z)} L_E v_a\|^2
       \le C_{H_a} e^{uE}(\log s)\sqrt{G_s/V}=o(1).
$$
Only **after** projecting use (13). Thus the limsup of the low-band norm of $f$ on this annulus is at most $18\eta$. The complementary squared norm on all of $Q_z$ is at most $C_W(z+s^{-1})^3/(1-e^{-E})$ by (10). First send $s$ to infinity, then $z$ to zero with the approximants, $M,N,E$ fixed, then $\eta$ to zero. No error of approximation was multiplied by $e^{uE}$. In particular we did not use a uniform power saving in (2).

These estimates give $\lim_{z\downarrow0}\limsup_s\|\mathbf1_{Q_z} f\|^2=0$. Fixed spatial Fourier coefficients of the reflected measures converge by local convergence. The open-cube bound passes to the limit, excluding the common atom. The density and time-invariance arguments now prove (4).

## 5. How to falsify the tests

In a massive independent-site reset model with one-step ratio $e^{-M_0/m}$ and $M_0>0$, full log heat is $V\log(1+e^{-2uM_0/m})$. This permits a positive $\delta<3$ even with very large absolute heat. Every centered signal contracts by $e^{-M_0}$ over $m$ steps. Add an independent spatially invariant bit of fixed stationary mass $p\in(0,1/2)$ and rate $s^{-4}$ per bond. Its early log heat increment is at most $\log2$ but it fails (3) whenever $r\le p$. Thus a single balanced threshold cannot replace all fixed masses by this reasoning. A bit of rate $s^{-2}$ instead passes (3) at $b_s=\lceil s^{5/2}\rceil$ while failing the uniform physical-stride test. This last abstract chain lacks Wilson locality. In particular the bit regarded as a local mark would violate (10), which would give a one-step energy of order at most $1/V$ at its only momentum. It is a separation of price conditions, not a counterexample to (4).

For a massless Bose cube with zero oscillator deleted and physical side $L=s/m$, at physical time $2u/m\sim C_*\log L$ the modes with $0<|j|_\infty\le L/(12 C_*\log L)$ contribute a fixed positive amount each to log heat. Even in the **exact zero momentum** sector one may occupy each disjoint pair $j,-j$ once or not at all, independently in the count. Thus $\log h_0(2u)\ge c (L/\log L)^3$, failing (1) at every allowed power. Late estimates alone would miss this failure.

**Decision.** Use (3) at a lag as long as the actual early price (1) permits. Unlike [TL123 §3](lifts123.md) this uses spatial translations, arbitrary stationary spatial subsequences and a volume-first order. Unlike [CR62 §1](critic62.md) the chosen spatial limit need not be presumed ergodic. For a direct physical-stride attack retain WH219p (10), which needs no heat upper. The next hard estimate is an upper on the genuine row information at $u$, or a bound on the tested signed correlations in (8) and (9) with the same powers. In fact (7) shows that throughout (1)–(2) one can replace $G_s$ by $1+I(Y_0;Y_u)$, since no other heat comparison was used. No bound on the required information, nontrivial total matching or independent review is claimed.

[Finite checks](skew219p.py) compare the two-step expansion by rational matrix multiplication, including removal of the reflection, a repeated site and an adjacent pair. The first trial with a coupled diagonal half weight failed commutation despite distinct active links. The two enlarged supports there meet. We retain this failure as a negative test and check equality on separated supports. Other tests enumerate reset-row second moments and translated prices, and check stride averages numerically. None establishes (1) or (3).
