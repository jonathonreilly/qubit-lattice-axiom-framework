# DP48. A determinant and a two-circle defect on the same trial

17 December 2026 UTC. Lead48, OpenAI GPT-6.3 Astra max. Same-family exploratory calculation with detcritic48. No empirical premise or independent verification. The required inequality between the two actual Wilson means is open.

## 1. Two nonnegative prices

Use exactly [PM48](pair48.md) and [LT48](lift48.md), isotropic pure Wilson SU(2), stationary time first and the original neutral quotient, Perron normalization and limits there. Restrict $a=t^2\in(0,1/2]$ in this note. On **one group of three independent** neutral circles of period $j$ take opposite pairs $(x_i,y_i)$ and put
$$
 M_{ik}=S(x_i,y_k),\quad z_\sigma=\prod_{i=1}^3 M_{i,\sigma(i)},\qquad
 A=\frac{(\det M)^2}{\sum_{\sigma\in S_3} z_\sigma^2}.
$$
The raw density of this trial is $z_{\rm id}^2/H^3$ against six stationary marginals, with the three pairs sampled jointly within each circle. Compute the crossed ratio $W$ of PM48 from pairs one and two, and put $h(w)=(1-w/a)_+$ and
$$
 B=B(W),\qquad B(w)=
   \frac{(1-w)^2-h(w)-w^2h(1/w)}{1+w^2}.
$$
The arguments take only the strictly positive Wilson kernels. Zero entries in controls require the convention in §4. Both statistics are invariant under positive row and column rescalings of $M$. Thus Haar half-arc factors can be used, with the full marginalizations specified by LT48. Multiplying by a new normalization for every permutation could change both prices.

With $X=E A$, $Z=E B$,
$$
 0\le A\le3,\quad 0\le B\le1,\qquad
 X=1-3p+2c_3,\quad Z=1-p-Q(t),\quad
 X-Z=Q(t)-2(p-c_3).                                             \tag{1}
$$
Indeed the absolute signed sum in the determinant is at most the larger unsigned sum over the two parities, giving the factor three. Replacing the original pairing by a uniform permutation of the $y_i$ inside the integral leaves $A$ unchanged and changes the numerator of the sampling density to $\sum z_\sigma^2/6$. Expand the squared determinant. For each of the six first permutations, the second relative to it contributes one identity term $H^3$, three negative terms $-H H_{2j}$ and two positive terms $H_{3j}$ before normalizing. This is the cycle composition of LT48: each $y$ integration joins two $S$ kernels to $K=S^2$, followed by one trace per cycle.

The function $B$ is unchanged by $w\mapsto1/w$. For $w\le a$ its numerator is $w^2+(1/a-2)w\ge0$. For $a\le w\le1$ the numerator is $(1-w)^2$. The upper bound follows directly. Symmetrize the two terminal assignments for $W$, so the density multiplier is $(1+W^2)/2$. In the original pairing $E W=p$, $E W^2=1$ and $E[W^2 h(1/W)]=E h(W)$ by changing terminal order. This proves (1). The optional average over all three choices of a pair of circles preserves $Z$. There are still only three independent circles.

## 2. A fractional comparison suffices below the next integer

The signed upper in PM48 now asks only for $X\le Z+o(\min(1,Y))$. In an additional range one can afford a fixed **fraction**. Keep the PM48 conditions on $t$, the [MC35](matching35.md) calibration, the [TH47](theta47.md) reserve $Y$ and all specified limits. For any fixed $0\le b<1$ and fixed $(2+b)/3<\eta\le1$ the test
$$
         \liminf p\ge\frac{2+b^2}{(2+b)^2},\qquad
         Z\ \ge\ \eta X-o(\min(1,Y))                              \tag{2}
$$
already implies $\delta=1-r^j\gtrsim\min(D,t^2\sqrt D)$ and the [LW47](long47.md) conclusion on its matched completion. For instance $\liminf p\ge 11/25$ permits any fixed fraction above $5/7$ by taking $b=1/7$. The certificate $p\ge1/2-o(1)$ alone still allows a hidden second vacuum.

To prove (2) use $p\le1/H$, hence $\limsup H<3$. The bounded-heat reserve gives $Y=O(1)$ and $D\gtrsim Y$. If the conclusion fails, pass to a subsequence where $\delta=o(\min(D,t^2\sqrt D))$, so $\delta\to0$. Write the eigenvalues of $K$ as $1,1-\delta$ and a tail $z_i$ with
$$
        s=\sum z_i=H-2+\delta,\qquad u_k=\sum z_i^k,\quad
        e_3=\sum_{i<j<l}z_i z_j z_l .
$$
Here $D\le s+\delta$ and $\limsup s<1$. In fact
$
 p\le\frac{2+s^2}{(2+s-\delta)^2}.
$
The function $(2+s^2)/(2+s)^2$ decreases strictly on $[0,1)$, since its derivative is $4(s-1)/(2+s)^3$. Thus $\limsup s\le b$. In a spectral calculation only, set the second eigenvalue to one and recompute the normalized spectral functions at $\widetilde H=2+s$. This changes $F(1/H)$, $X$, $p$, $c_3$ by $O(\delta)$, since all denominators are bounded below and the numerators are bounded at bounded heat. It makes no substitution in the sampled arcs. The restored values are
$$
 \begin{aligned}
 \widetilde X&=6(s+s^2-u_2+e_3)/\widetilde H^3,\\
 F(1/\widetilde H)-2(\widetilde p-\widetilde c_3)
       &=2(s^2+s-(s+2)u_2+u_3)/\widetilde H^3.
 \end{aligned}
$$
The second bracket minus $1-s$ times the first bracket, omitting the prefactors, is
$$
       (s^2-u_2)+\sum_i z_i(s-z_i)^2-(1-s)e_3\ \ge\ 0
$$
since $6e_3\le s(s^2-u_2)$ and eventually $s<1$. The sums converge by trace class, or by increasing finite truncation. By PM48 (3),
$$
 X-Z\ \ge\ \tfrac{1-s}3 X
                -C\delta(1+\sqrt{D+\delta}/t^2).                   \tag{3}
$$
On this subsequence $X\gtrsim s\gtrsim D$, using the two leading levels and one tail level in the distinct triple sum. The error in (3) and the allowed error of (2) are $o(D)$. Thus $Z/X\le(2+b)/3+o(1)$, impossible. This also shows why a bare determinant upper with no information on $B$ is insufficient.

## 3. Replication price near a second level

For either $A-B$ or $\eta A-B$, with $0\le\eta\le1$, nonnegativity gives variance at most $3w_*$ where $w_*=X+Z$. Thus when $w_*>0$ the mean on $\lceil24/(\epsilon^2 w_*)\rceil$ independent groups has absolute error at most $\epsilon w_*$ with failure probability at most $1/8$ by Chebyshev. The median of $k$ independent such batches, $k$ odd, has failure probability at most $2^k(1/8)^{k/2}=2^{-k/2}$ by a union bound. This is a price in terms of the population scale. A supplied positive lower bound for that scale suffices for planning a batch. It is no free stopping rule when the scale is unknown.

In the adverse regime of the contradiction in §2, $s\asymp D$ since $s\le b+o(1)<1$, and $X\asymp D$ by the triple formula. Also $Z=O(D)$ by (3). Thus a fixed fractional discrimination in this regime has cost of order at most $1/D$ groups at fixed confidence using this rule. Separately pricing each order-one term of the signed test by boundedness alone costs order $1/D^2$ for the same additive tolerance. For $D\gg Y$ or a vanishing relative margin, use the actual required error, which need not be a fixed fraction of $w_*$. These prices are for exact samples and exact marginal scores, with no claim of efficient Wilson sampling or of certification in the limit.

There is a second, uniform price when one allows fixed slack in the coefficient of (2). For $0<\rho<1$ and $u>0$, take $N\ge12/(\rho u)$ groups in each batch. For either statistic of population mean $\mu$, Chebyshev gives error at most $\rho\mu+u$ except with probability
$
             \frac{3\mu}{N(\rho\mu+u)^2}\le\frac3{4N\rho u}\le1/16.
$
Both pass with probability at least $7/8$. The same independent-batch argument gives simultaneous control on both medians. If the observed medians satisfy $B_{\rm med}\ge\eta' A_{\rm med}$ then on this event
$
 Z\ge\frac{\eta'(1-\rho)}{1+\rho}X-\frac{1+\eta'}{1+\rho}u .
$
Thus for fixed slack one can plan for $u=o(\min(1,Y))$ with order $1/u$ groups at fixed confidence independently of $w_*$. The lower bound on $p$ still has to be established separately. No finite set of observed comparisons certifies the asymptotic inputs.

For example, with uniform absolute log error at most $d$ on each entry of $M$, each $z_\sigma$ is changed within log error $3d$. Here is the sharper differential check from detcritic48. Let $v$ be the normalized Euclidean vector of the six products, let $\sigma$ here denote the vector of permutation signs and put $h_0=\sigma\cdot v$. Then
$$
 \|\nabla_{\log z} A\|_1
       =2|h_0|\sum_i v_i|\sigma_i-h_0 v_i|
       \le 2|h_0|\sqrt{6-h_0^2}\le6.
$$
Hence $A$ costs at most $18d$. With $u=\min(w,1/w)$ the small branch of $B$ has absolute logarithmic derivative $[(1/a-2)u(1-u^2)+2u^2]/(1+u^2)^2\le1$ since $u\le a$. The other branch $1-2u/(1+u^2)$ has absolute logarithmic derivative at most one as well. The branches agree at the joining point. Thus $B$ costs at most $4d$. These conservative uniform bounds do not justify fixed precision at vanishing mean.

## 4. Failures and sources

* With zero entries one can define $A=0$ at a zero denominator and use $B(0)=B(\infty)=0$, by limits. Prove (1) directly with the symmetrized densities on all assignments, since an endpoint swap need not then be absolutely continuous. For an exact Markov refresh within each of two disconnected classes both prices vanish. The separate calibration reserve is missing. On three classes $X=2/9$, $Z=0$.
* In a strictly positive nearly disconnected three-state chain, on three distinct matched diagonal draws $M$ approaches a diagonal matrix up to scalings. Then $A\to1$ and $B\to0$. Even kernels with positive fractional powers can have this property. Thus a pointwise bound by the two-circle price fails. Repeating a single circle makes all entries identical and erases both prices.
* The gapped signs at $H\to e$ in LT48 pass the original comparison at small fixed $t$, by $Q\le q$. The free massless gas without the zero mode has $p\to0$, hence $X\to1$ and $Z\to0$ at fixed $t$ by $Q\ge1-p/t^2$. It fails both tests. The hidden sign tensored with the gapped gas fails the original comparison by PM48 §5. The estimate (2) has an extra purity hypothesis.
* For the primary arithmetic determinant see the [OpenAI arithmetic tensor source, lines 7426–7534](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7426-L7534). Its column grouping retains permutation signs. Its minor of the shear is obtained by expansion on identity columns and legwise absorption of signs at fixed degrees. Here we retain both signs until squaring and normalize by **all six** assignments. The expression in (1) comes directly from the Wilson quotient. The common period and independent-copy bookkeeping are those of LT48, with the separate original Alpöge and December release readings there. No number-theory assertion enters.

[Finite controls](det48.py) · [output](DET48.txt). See [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round48.md). The next task is to bound the two **population** prices in the indicated direction at the unchanged coupling, or to exhibit a surviving sector that defeats the bound. No claim of physical matching, simplicity or a gap without the open hypotheses.
