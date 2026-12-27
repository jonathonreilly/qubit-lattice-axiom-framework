# MC225. A conditional contraction from twenty Wilson faces

27 December 2026 UTC. Working proof. On the mixed cut of [MX224](mixed224.md) we can remove the weight on the active incoming value in [WL224 (1)](weighted224.md). This matters for a score carried by a rare value of that link. The price depends only on the shared context. A second rare-event problem across contexts remains.

Use the same ordinary isotropic four-dimensional Wilson SU(2) torus with probability Haar, face actions $H_p=\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$, sides at least eight, full normalized transfer and prefix of [GP223 §1](pilot223.md) or [SP223](scalar223.md). Take $v\ge2$, $v+2<N$ and any fixed order at the late crossing. Write $T=T_i$, $y=Y_i$, $w=W_i$, retaining the transported frame. We construct $M=M(T)\ge1$ such that
$$
 E M\le C,\qquad
 \boxed{\quad E[\operatorname{Var}(f\mid T,w)\mid T]
    \ \ge\ \frac{\operatorname{Var}(f\mid T)}{6M(T)^{4/3}}\quad}       \tag{1}
$$
simultaneously for all square-integrable $f=f(T,y)$ on almost every fiber. The absolute bound on the mean is uniform in coupling, sides, lag, edge, prefix order and late order. Only that mean uses the unconditioned Wilson law. The exponent $4/3$ is optimal from the two-sample odds and the $4/5$ moment alone, without imposing the Wilson exterior.

## 1. A joint moment above the threshold

For each of the four spatial squares incident to the link form the oriented staple $U_j$ from its three other edges, $k_j$ factors in $W_{<i}$ and the others in $Y_{>i}$. All four staples are known in $T$. Put
$$
 p_j=1+k_j,\quad q_j=4-k_j,\qquad
 A=\sum_j 1/p_j,\quad B=\sum_j 1/q_j,\qquad
 c_y=A^{-1}\sum_j U_j/p_j,\quad c_w=B^{-1}\sum_j U_j/q_j .
$$
The centers are ambient four-vectors. Define
$$
 x=\sqrt\beta(A/B)^{1/4}(y-c_y),\qquad
 z=\sqrt\beta(B/A)^{1/4}(w-c_w),\qquad
 R=|x|^2+|z|^2,\qquad M=E[e^{4R/5}\mid T].
$$
For each square use its two actual spatial faces and the three temporal faces translating the other edges. These twenty faces $\mathcal F$ are distinct. The crossing face at $i$ is excluded. The chord from $y$ to $U_j$ costs at most the sum of $p_j$ chords, one from the spatial face at $Y$ and one for each replaced edge. That from $w$ to $U_j$ uses the remaining $q_j$ chords. This follows by bi-invariance and the same transport as MX224 (5). Squaring and using Cauchy gives
$$
 \sum_{\mathcal F}H_p
  \ \ge\ \frac{\beta}{2}\sum_j
       \left(\frac{|y-U_j|^2}{p_j}+\frac{|w-U_j|^2}{q_j}\right)
  \ \ge\ \tfrac12\sqrt{AB}\,R\ \ge\ \sqrt{2/3}\,R .                 \tag{2}
$$
Indeed $AB\ge(\sum_j1/\sqrt{p_jq_j})^2\ge 16/6$. A single staple would miss the threshold in §2.

For this **fixed cluster** and every fixed $0<\theta<1$,
$$
                    E\exp(\theta\sum_{\mathcal F}H_p)\le C_\theta.    \tag{3}
$$
Use [PL220x §5](critic220x-length.md) with the whole mark strictly inside a box of width four in each direction. Its coordinate span is at most two. Reflect and double the marked slab by the positive-transfer Cauchy inequality as long as it fits, one axis at a time. The $k$ copies have disjoint faces and $k\ge|\Lambda|/8^4$ for $|\Lambda|$ sites. The $k$th power of the original mean is thus bounded by the expectation of the product, at most $Z((1-\theta)\beta)/Z(\beta)$. In PL220x (12) use half of $(1-\theta)\beta$ for the triangular faces, half for the commutator bound. This changes $e^{C|\Lambda|}$ to $e^{C_\theta|\Lambda|}$ and the argument of its four-holonomy integral to $c_\theta\beta/|\Lambda|$. The same radial shrink comparison with (13) costs at most $C_\theta|\Lambda|^6$. Taking the root proves (3) also at odd side. This calculation is on the **ordinary** Wilson period. Averaging the noisy pilot restores this law for the face actions. Take $\theta=49/50$ in (2)–(3), since $(49/50)\sqrt{2/3}>4/5$.

## 2. Two crossed errors and a single reference

Fix $T$. The conditional pair law $P$ of $x,z$ is proportional to
$e^{x\cdot z}\mu(dx)\nu(dz)$ by [MX224 (1)](mixed224.md), since the reciprocal stretches cancel and translating the two centers adds only separate potentials. The temporal gauge, two half weights, closure to the pilot and Perron divisors are handled **before** this step as there. Use any such normalized law in finite real dimension, and any
$$
 \lambda>1/2,\qquad M=E_P e^{\lambda R}<\infty,\qquad
 \kappa=\frac{\lambda}{2\lambda-1}.
$$
Center and normalize $f(x)$ to second moment one. Set $g(z)=E_P[f\mid z]$, $D=E_P(f-g)^2=1-E_P fg$. Use a second independent pair $(x',z')$ in the same context. Put $J=\mathbf1_{\lambda R'\le\log(2M)}$ and $\Delta=(x-x')\cdot(z-z')$. Then
$$
 I=E[J(f-g')(g-f')]
    =E[J](1-D)+E[J f'g']\ge \tfrac12-\tfrac34D .                 \tag{4}
$$
Indeed the cross means vanish, $EJ\ge1/2$ and $4 f'g'\ge-(f'-g')^2$. The reference restriction leaves the **whole** first pair free.

Cauchy with the two opposite exponents gives
$$
 I^2\le E[e^{-\Delta}(f-g')^2(g-f')^2]\ E[J e^\Delta]
       =D^2 E[J e^\Delta].                                       \tag{5}
$$
Multiplying the product law by $e^{-\Delta}$ interchanges $z,z'$ exactly, preserving all four one-sided measures. The squared errors after that interchange are independent and have the same expectation. This is why the first factor is $D^2$, even for a very small loss. Using one crossed square alone would not give this argument.

Since $(2\lambda-1)(2\kappa-1)=1$,
$$
 \Delta\le\tfrac12(\sqrt R+\sqrt{R'})^2\le\lambda R+\kappa R',
 \qquad E[J e^\Delta]\le M(2M)^{\kappa/\lambda}.
$$
Combining with (4) and $(1+\kappa/\lambda)/2=\kappa$ gives
$$
 D\ge [3/2+2^{1+\kappa/(2\lambda)}M^\kappa]^{-1}.                \tag{6}
$$
For $\lambda=4/5$ this gives (1), including by scaling the general case and by summation the vector case. No pointwise comparison with a typical incoming value or a uniform upper bound on a density was used.

## 3. Sharpness and what is left

Test the class of pair laws in §2 with both coordinates taking values $-t,5t/3$. Give the two diagonal cells respective unnormalized masses $1,e^{-128t^2/45}$ and each off-diagonal cell mass $e^{-224t^2/45}$. The product odds are $e^{(8t/3)^2}$ as required, hence the law has the factorization in §2 by absorbing row and column factors. At $\lambda=4/5$ one has $M\asymp e^{8t^2/5}$ by substitution. Predict the indicator of the second atom by the corresponding indicator at the output. The error divided by the incoming variance is $O(e^{-32t^2/15})=O(M^{-4/3})$. Thus (6) has the right power for that moment. At $\lambda=1/2$ instead take $-1,t$, diagonal masses $1,e^{-t^2}$ and the other two masses each $e^{-(t^2+(t+1)^2)/2}$. Then $M$ stays bounded but the relative loss is $O(e^{-t})$. These controls use real two-point laws. They impose neither the exterior nor the plaquette geometry of Wilson.

Even the stronger moment averaged over contexts does not imply an unweighted estimate. Mix the first example with probability $1/M$ into the constant pair $(0,0)$, revealing the choice in $T$. Use the centered indicator only in the first context. The new mean moment is at most two, with the same vanishing relative loss. An exclusion of such score concentration across mixed contexts needs another input.

In [MX224 (2)](mixed224.md) take $f=a_i$, $S_{v,i}(T_i)=\operatorname{Var}(a_i\mid T_i)$. For $h=\lceil T_0m\rceil$ we have
$$
 P_u-P_{u+h}\ \ge\ \frac16\sum_{v=u}^{u+h-1}\sum_i
                       E[M_{v,i}^{-4/3} S_{v,i}].                  \tag{7}
$$
The cost is incurred once on the sum. The two independent pairs in (4)–(5) are conditional replicas of one link crossing, not separate Wilson periods. With exact $M$ and posterior means for the scalar one can sample a uniform index and lag and two independent incoming values given the shared $T_i$. Half the squared difference of the means times $M^{-4/3}$ lies in $[0,8]$. For mean $b>0$ of this reading, $\lceil8/(\delta\alpha^2 b)\rceil$ independent trials suffice by Chebyshev for relative error $\alpha$ with failure probability $\delta$. Obtaining the context, evaluating $M$ and the means, and conditional sampling are additional costs. Naive substitution of a noisy moment in a negative power is biased.

**Decision.** Keep the whole conditional variance on each context with $M\le K$ for fixed $K$. The task is to show that these terms alone, or with the true [MX224 (3)](mixed224.md) loss on the rest, contribute a fixed positive fraction of $P_u^{\rm lim}$. At each sufficiently large $m$ with $\beta_m\asymp\log m$, take volume and period to infinity first at fixed lag along a common sequence, then every sufficiently late $u$. Keep $T_0$ and the fraction independent of $m$. Test whether choosing the order on a block using only its exterior can keep the sensitive contexts in the bounded range. A simultaneous lower on the total variance is also needed. The massless shell of [GP223 §5](pilot223.md) with four copies as in SP223 fails the resulting true fraction because iteration contradicts its polynomial lower. No twenty-face estimate is assumed for that field. The gapped sign passes the true fraction by [LC224 (1)](controls224.md). Neither this comparison nor (7) proves the physical rate, unselected vacuum uniqueness or total interacting match.

[Finite diagnostics](mixed225.py) test (2), the crossed factors, the bad power and the threshold. Same-family calculation and criticism, no independent check or formal proof. Compare the prior source analyses in [reading224](reading224.md). No arithmetic theorem enters.
