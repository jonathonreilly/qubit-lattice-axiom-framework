# TS196. Time differences, a common ordered list and one count of agreements

26 December 2026 UTC. Working result for the ordinary thermal rectangles of [IP191](offset191.md). This replaces the pressure hypothesis for the **open** band in [TV195 (12)](thermal195.md) by a spatial shortening only. It also allows an information bound on a single count for each test, weaker than the full row information bound. The estimates below do not establish either required upper at the interacting scaling.

## 1. Statement

Use the supplied isotropic SU(2) Wilson action, probability Haar and four periodic sides $(H,s,s,s)$, $H=2j$, $s$ even, $r=\lfloor j/4\rfloor$, $g=\lfloor j/2\rfloor$. In fixed physical units let inverse spacing $m\to\infty$, $L=s/m\to\infty$ and $j/m\sim C_*\log L$ with $C_*>0$. All pressures $p$ are log unnormalized partition integrals per site at the same $\beta>0$ for each comparison. In each direction $T$ includes both spatial half weights and integration over intervening links and is divided by its own Perron value. Write $B_F(l)$ for the reflected return at gap $l$ in [IP191 (4)](offset191.md).

On the matched sequence it suffices to find a common subsequence and even $D$ such that
$$
 m\ll D\ll H,\qquad
 \theta=m D^3\big[p(H,D,D,D)-p(H,s,s,s)\big]\longrightarrow0.      \tag{1}
$$
Here $\ll$ denotes little-oh. In particular a zero lower limit over growing fixed physical widths of the inner lower limit suffices by diagonal selection. The gap ratio hypothesis of [MV196 (4)–(5)](match196.md) implies (1) since $mD^3\Delta p\le m d$ there. No shortening in time and no bound on the heat of the $D$ cube at period comparable to $D$ is required. TV195 (12) implies the corresponding diagonal condition for its choices by monotonicity and $b/m\sim 2B$.

For $0\le\delta<3$ suppose on that subsequence
$$
 Q=I(X_r;X_{r+g}\mid X_0)\le L^{\delta+o(1)}.                     \tag{2}
$$
The same conclusions hold with (2) replaced by (7) below for each tested word. Then every reflected spectral measure matched along the same subsequence for a uniformly bounded real invariant word of bounded physical widths gives zero mass to
$$
                      (0,(3-\delta)/C_*).                         \tag{3}
$$
Only the undifferenced fixed-positive-time returns need converge to the Laplace transform of that measure. On a total such match with constants identified, adding the strict ratio and first compact loss in MV196 gives simplicity and
$\|e^{-(t+h)\mathcal H}v\|\le e^{-(3-\delta)h/C_*}\|e^{-t\mathcal H}v\|$
for every $v\perp1$, all $t\ge0,h>0$. This tests every nonzero surviving norm, without a lower on overlap. A nonzero separated reading and a total interacting identification remain additional construction obligations.

## 2. Entropy for many translates on the same circle

Write $\Delta p$ for the bracket of (1). For spatial volume $V$ transverse to an axial transfer, write $G_D(V)=\log\operatorname{Tr} T^D$, with the three actual lengths understood. The only triples we use are
$$
               (s,s,s),\quad(H,s,s),\quad(H,D,s),\quad(H,D,D).
$$
For each of these,
$$
                         G_D(V)\le 2D V\Delta p.                   \tag{4}
$$
Indeed, the pressure at axial length $D$ is at most $p(H,D,D,D)$ by permutation and monotonicity, as one other length is at least $H$. At length $H$ for the first triple and $s$ for the others, the pressure is at least $p(H,s,s,s)$. Convexity in reciprocal axial length bounds the drop from $D$ to infinity by twice this secant drop since the longer length is at least $2D$. This convexity is log-sum-exp for transfer powers in the perspective variable, or follows by trace Hölder. The triple $(D,D,D)$ is deliberately absent.

For $|J|\le1$ as in §1, take $F=(J-\tau_{-a}J)/2$ for $a=\lceil m\rceil$ steps of time, with both words anchored relative to the final face of $J$. Choose integers $u$ and $W$ with
$$
 u/m\to\infty,\qquad u/H\to0,\qquad
 W/H\to0,\qquad u/W\to0,\qquad (\theta u/m)H/W\to0.
$$
For example use $u=\lfloor m/\sqrt{\theta+m/H}\rfloor$ and $W=\lceil H\sqrt{u/H+\theta u/m}\rceil$. Put $M=\lfloor s/(2D)\rfloor$ spatial sites of pitch $2D$ in each axis. At each such site place one copy at each final time $r-4ku$ for $0\le k\le\lfloor W/(4u)\rfloor$. List all copies in **increasing time**, breaking ties in any fixed order. Each $F_i$ lies in $[0,r_i]$ with final time $r_i$. Write $N=M^3(1+\lfloor W/(4u)\rfloor)=L^{3+o(1)}$.

On this single field generate conditionally independent signs $S_i$ of means $F_i$. Let $S_c$ denote all signs at a single spatial site. In the original law,
$$
 I(S;X_0)+D_{\rm KL}(P_S\Vert\textstyle\prod_c P_{S_c})
                     \le C H s^3\Delta p .                         \tag{5}
$$
Use the gap-kernel product bound and slab shortening of [SG194 (3)–(4)](sg194.md). To recall the first, between two marked groups a gap of length at least $D$ has kernel bounded by $\sqrt{T^D(x,x)T^D(y,y)}$ by spectral Cauchy and contraction. Each remaining marked group sums over outcomes to a mass at most $\operatorname{Tr}T^D$. The circle denominator is at least one. Thus separation of $q$ groups costs at most $qG_D$ in log domination by some product law, and the same upper on relative entropy to the product of actual marginals follows by minimization. An initial relative entropy to a comparison law adds to this bound. The pin and full record have both gaps at least $D$ eventually, costing $2G_D(s,s,s)$.

Split the record into $x$ planes at cost $M G_D(H,s,s)$. For each unconditional plane on the original law shorten $x$ to $D$ by SG194 (3), at cost $O(H D s^2\Delta p)$. The record lies strictly inside a half-width in that direction. On the shortened law split $y$ at cost $M G_D(H,D,s)$. For each unconditional $(x,y)$ group on the original law shorten those two directions afresh at cost $O(H D^2 s\Delta p)$ and split $z$ at cost $M G_D(H,D,D)$. All pitches leave gaps at least $D$, including the last one. Relative entropy to products splits into the parent cost plus the costs of the unconditional children. Multiply the last two bounds by $M$ and $M^2$ respectively and apply (4) to get (5). Every pressure comparison has an actual long transverse side. Private coins pass by data processing.

Use $p_i=E[S_i\mid X_0,S_{<i}]$, $P_i=E[p_i\mid\text{field}]$, $D_i=F_i-P_i$, $e^2=N^{-1}\sum E P_i^2$. Let $l_i$ predict from only the earlier signs at the same site. The chain rule and binary Pinsker in that very order bound $\sum E(p_i-l_i)^2$ by twice (5). By temporal reflection Cauchy through the plane $u$ steps before the start of $F_i$, every earlier sign of that site lies across the plane, so
$$
 E l_i^2=E F_i l_i\le\sqrt{B_{F^*}(2u)E l_i^2},\qquad
 B_{F^*}(2u)\le C a/u .
$$
Here $F^*$ is the time reversal of the whole support, so the final-face convention gives the return at the initial face. All supports fit the respective half periods and coins are averaged first. Four times the return is the second difference of the reversed $J$ return at gaps $2u,2u+a,2u+2a$. It is nonnegative and at most $Ca/u$ by convexity and the bound between zero and one on $[0,H-2\,\mathrm{width}(J)]$. Predictor orthogonality and Jensen now give
$$
                e^2\le C\big(a/u+(\theta u/m)H/W\big)=o(1).       \tag{6}
$$
Temporal repetition provides the factor $W/u$ in the denominator. The sites are not independent samples. The subtraction is essential for a general reading that may have a stationary component.

## 3. The two lists of fair signs

Mirror the whole experiment by time inversion $t\mapsto 2r+g-t$, with the same labels and the order mirrored with the experiment. Include the reflected pin. Use separate private coins on the reflected copy. Keep both copies on one Wilson circle. On the first copy draw a new sign $A_i$ with conditional mean $(S_i-p_i)/2$, using another fresh coin at each step. On the second copy draw $A_i'$ by exactly the reflected rule. Define
$$
            C_N=\#\{i:A_i=A'_i\},\quad
 \mathcal D=D_{\rm KL}(\mathcal L(C_N)\Vert{\rm Bin}(N,1/2)).
$$
The smaller sufficient input in place of (2) is
$$
                          \mathcal D\le L^{\delta+o(1)}.            \tag{7}
$$
Each list separately is exactly uniform on all binary strings. In fact $E[A_i\mid X_0,S_{<i},A_{<i}]=0$ by the fresh coins, which gives independence also of the pin. The images need not be independent of one another. Hence
$$
 \mathcal D\le I(A;A')\le I(A;A'\mid X_0)\le Q.
$$
The first step uses the law under independent fair lists. For the last one the two arcs are screened by $X_0,X_r$ and by $X_0,X_{r+g}$ in succession. The far list uses only the reflected arc beginning at $r+g$, plus its private randomness.

Averaging the coins leaves
$$
 E A_i A_i'=\tfrac14 B_{D_i}(g_i),\qquad
       g_i=g+2(r-r_i)\in[g,g+2W].
$$
Indeed the residual is a function of the slab through $r_i$, since no earlier sign uses a later field. The same reflected sign kernel is used on the second arc. The extra time padding at the initial end cancels in the transfer formula. With $z=E C_N/N$, the Bernoulli Chernoff variational bound gives
$$
 \mathcal D\ge N D_{\rm KL}({\rm Bern}(z)\Vert{\rm Bern}(1/2))
        \ge 2N(z-1/2)^2,\qquad
  z-\tfrac12=\frac1{8N}\sum_i B_{D_i}(g_i).
$$
This uses the binomial moment generating function on the comparison law only. It does not assume a binomial count under Wilson.

Now $B_{D_i}(0)\le E D_i^2\le E(S_i-p_i)^2\le1$. Log convexity in [IP191 (4)](offset191.md), concavity of the common fractional power and the triangle inequality for the direct sum of the return seminorms yield, for $0<l\le g$,
$$
 \boxed{\displaystyle
 \sqrt{B_F(l)}\le e+
  \min\{1,\sqrt{32\mathcal D/N}\}^{\,l/[2(g+2W)]}.}               \tag{8}
$$
All individual returns use their own final face. Averaging against one final face without correcting the gaps would attenuate early signals. At $l/m\to t>0$ the limsup of $B_F(l)$ is at most $e^{-(3-\delta)t/C_*}$. The two powers of one half, from taking the square root of the entropy and from the return norm, are paid by the shorter separation $g$ and by squaring at the end.

For a match of $J$ with measure $\nu_J$, this return tends to
$\frac14\int e^{-tE}(1-e^{-E})^2\,d\nu_J(E)$.
Only now let $t\to\infty$. Any positive mass in (3), however small, contradicts (8). The multiplier misses an actual zero sector. For example an independent static sign can be recovered from the pin and has zero temporal difference. This is why MV196 or another vacuum argument is still needed.

## 4. What the count measures

In fact put $M_N=E(C_N-N/2)^2/N$. For $i<k$ set $J_{ik}=E[A_iA_k\mid\text{field}]$. Do not replace this by the product of the two conditional means. The second predictor can read the first sign. Then
$$
 2 M_N-\log(N+1)\le\mathcal D\le4 M_N+\log(N+1),\qquad
 M_N=\tfrac14+\frac1{2N}\sum_{i<k}B_{J_{ik}}(g_k).                \tag{9}
$$
Indeed a binomial reference probability at $k=Nz$ lies between
$e^{-N d(z)}/(N+1)$ and $e^{-N d(z)}$, where $d(z)$ is binary relative entropy to $1/2$. Tilt to parameter $z$, where $k$ is a mode, including endpoints. Use $2(z-1/2)^2\le d(z)\le4(z-1/2)^2$ by Pinsker and the chi-square upper and subtract the actual count entropy between zero and $\log(N+1)$. For the identity expand the square of $\sum A_i A'_i$ and average the independent coins on the two sides. Each $J_{ik}$ ends at $r_k$. Its return is nonnegative. Thus (7) can be tested by a second moment without estimating rare individual count probabilities.

The mean alone with $z-1/2\le L^{-(3-\delta)/2+o(1)}$ also suffices in (8) via the exact mean identity. It need not give (7). Take a uniform string $S$ and $S'=BS$ with one independent fair common sign $B$, trivial pins and zero predictors. This joint law has positive semidefinite transition, the projector averaging each string with its opposite. Given the unordered pair the arms are independent. Apply the independent sign channels of means $S_i/2,S_i'/2$. Conditional on $B$ the count is binomial of parameter $1/2+B/8$. Its mean excess vanishes after mixing, but (9) costs order $N$. This abstract example distinguishes the tests without claiming a Wilson realization.

## 5. Cost and falsification

No conditional mean oracle is required to define a sampled pair of lists. For each sign draw a fresh auxiliary $\widetilde S_i$ from its conditional law given the actual pin and prefix, independently of the current field given those data. Use a fair coin to choose $S_i$ or $-\widetilde S_i$. This implements the stated channel exactly. There are $2N$ conditional sign draws plus one base circle per paired experiment. Exact conditional field sampling with prefix weights can be arbitrarily expensive. For $k$ independent replicas of the **whole** law the pressure losses and row information add, the Perron values multiply and the concatenated count costs at most the sum of the separate divergences by data processing. Repeating a read on one field does not achieve this. For the mean agreement fraction, $n$ independent paired experiments have variance at most $1/(4n)$ after averaging. This alone cannot certify the divergence upper.

An independent static label tests the missing zero mode. The massive oscillator with its trace upper in [SG194 §4](sg194.md) passes (7). The two massless scalar fields in [FM196](free196.md) pass the compact ratio and force the divergence of this very count to have logarithmic exponent three. Conversely, given (1) and a matched gapless bounded reading with low positive spectral mass arbitrarily near zero, (8) forces failure of (7) for **every** $\delta<3$. [Finite controls](stack196.py) test the pin, prefix conditioning, coin independence, the binomial comparison and the cost of separated time differences. No simulation, continuum construction or independent verification.

**Next obligation.** Estimate the actual law of the agreements, retaining the same prefix on every sign. A power saving on (9) for all fixed bounded matched probes would suffice under (1). The mean test needs less but is itself a long-return upper. A bound only on the number of signs or their single-list marginal law cannot do so.
