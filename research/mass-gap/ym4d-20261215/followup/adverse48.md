# AD48. Signed coordinate permutations and reflection positivity after selection

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic48. Same-family exploratory argument from [1442c56c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). Inputs are [TR42 (1)](tensor42.md), [NT39 §1](tensor39.md), [DT40 §2](diagonal40.md) and [GA30.3](activation30.md). No empirical input or independent verification.

## 1. Statement

Use the pure isotropic Wilson SU(2) model with half trace, probability Haar, common positive coupling and stationary time first on the even spatial cube of side $n$. Take $m\to\infty$, $L=n/m\to\infty$. Write $P$ for the stationary path law, $Q$ for the ordinary $n^4$ torus, $\lambda$ for the physical time Perron top, $R$ for the full physical transfer divided by $\lambda$, $Z_s=\operatorname{Tr}R^s$. Assume $Z_{n/2}=O(1)$, supplied for example by $H_j=O(1)$ in [LW47](long47.md) via $Z_{n/2}\le 8H_j$.

Take a slice event $A=A_m$ of stationary probability $p_A\ge p_*>0$ and write $P_A=P(\cdot\mid X_0\in A)$. Suppose
$$
 \epsilon_m=\sup_{0\le s\le n}P(1_A(X_s)\ne1_A(X_0))=o(1).
$$
For bounded gauge-invariant marks of modulus at most one with endpoints in $[-h,h]^4$, $h\asymp m$, suppose the change of their $P_A$ means under any spatial translation is at most $\eta_m(h)=o(1)$ for each such support bound. It suffices to test translations by multiples of a fixed positive integer $q$ along each axis, with a uniform error. No spatial symmetry of $A$ itself is assumed. Macroscopic cells from [SP48 (4), (6)](select48.md) satisfy these hypotheses at bounded logarithmic-time heat. Below the displayed errors use a sufficiently enlarged $h$ and
$\varepsilon=3\eta_m(h)+\epsilon_m/p_A$. By stationarity this also covers joint space and time shifts with $|s|\le n$ and those spatial translations.

For every real mark $F$ as above and any signed permutation $J$ of all four coordinate axes, including a swap with time,
$$
             |P_A F-P_A JF|\le C\big(\varepsilon+1/(p_A\sqrt L)\big).       \tag{1}
$$
For any coordinate reflection or reflection swapping two axes, take $F$ in its positive half, with both link endpoints on that side. With $\theta$ denoting the geometric reflection, for complex $F$ one has
$$
      \operatorname{Re}P_A[(\theta\overline F)F]
             \ge -C\big(\varepsilon+1/(p_A\sqrt L)\big).                    \tag{2}
$$
The imaginary part tends to zero by (1). These conclusions hold uniformly for the whole bounded class on each fixed physical support bound. They pass to any joint limiting local law with these geometric operations represented. Products and bounded normalized linear combinations within the support are allowed. Coordinate-site reflections and their translates suffice for (2). In (1) the same proof for reflection about the half-link plane on a spatial axis and composition with its site reflection give invariance under a single spatial step. At most $q-1$ further steps per axis then cover every residue. This does not accumulate errors over $n$ steps.

## 2. The diagonal seam and the odd part

Let $v=e_i-e_j$ for a swap and $v=e_i$ for an axial reflection. In the first case levels are $z=x_i-x_j$, one transfer step is $v$, and the ordinary trace has $b=n/2$ steps and a unitary tangential translation $U$ by $\pm(n/2)(e_i+e_j)$. In the second case $b=n$, $U=I$. Denote the unnormalized positive semidefinite transfer by $S$, the plain trace by $W=\operatorname{Tr} S^b$, and the actual denominator by $\mathcal Z=\operatorname{Tr}U S^b=\lambda^n Z_n$. The seam commutes with $S$.

Here are details of the swap. On the unrolled normal cylinder the reflection about $z=l$ is $x\mapsto x+(l-z)v$. Put $a=e_i$, $a'=-e_j$. For a split plaquette with low corner $x$ at $l-1$, its high corner is $x+v$. The two intermediate vertices $x+a,x+a'$ are each fixed. Order these endpoints once. The two paths between them through the low and high corners have SU(2) transporters $s,t$ in unit quaternion coordinates. Reflection interchanges them in that same order, with reversed links inverted. The half trace of the loop is $s\cdot t$. For a private standard four-normal $N'$,
$$
 e^{\beta s\cdot t}
      = e^{-\beta}\mathbb E\exp(\sqrt\beta N'\cdot s)\exp(\sqrt\beta N'\cdot t).
$$
Retain the original action constant separately. Keep the feature on the cut fixed, and split tangential weights symmetrically. This gives the half-transfer times its adjoint under reflection through a middle level. It also gives $K_{\theta F}=K_F^*$ for real reflected slab insertions on symmetric slabs, and $|K_F|\le S^w$ pointwise in width $w$. The symmetric outer cuts may be put strictly beyond the support. Tangential translations permute the features and commute with empty powers. For a coordinate half-link reflection take a symmetric odd width, using the ordinary time-reversal identity for the insertion.

In the plain diagonal trace the periods in the two axes are $n(e_i+e_j),(n/2)v$. Reading along $i$ gives time $n/2$ with spatial translation at closure and transverse length $2n$. Drop that unitary in a positive trace and bound the double length by the squared single-length trace in the transverse direction. By isotropy of the ordinary torus,
$$
               W\le\lambda^n Z_{n/2}^2,\qquad W/\mathcal Z=O(1).            \tag{3}
$$
The same inequality holds axially. No rotation of the stationary law or its conditioning has entered.

Take $F$ real and odd under the reflection, normalized by $|F|\le1$. Choose a common symmetric slab of width $w\asymp m$ in transfer steps. Let $s$ be a multiple of $q$ in $[4w,4w+q)$ and $N=\lfloor n/(16s)\rfloor\asymp L$. Use $F_i$ at translates $isv$, $0\le i<N$, and $G=N^{-1}\sum_i F_i$. All fit in one ordinary time half. The marked transfer $K$ satisfies $K^*=-K$. For any distinct pair, with the two empty gaps $c,d$, the seam is outside the occupied arc and
$$
  |\operatorname{Tr} U S^c K S^d K|
       \le -\operatorname{Tr} S^c K S^d K.                              \tag{4}
$$
Indeed the right side is the trace of the positive operator $S^{c/2}K S^d K^* S^{c/2}$. The left side inserts a commuting-with-$S$ unitary in that trace, up to sign. It need not have the plain sign before taking its modulus.

In the plain law all off-diagonal correlations are nonpositive. Nonnegativity of the square of the sum bounds the sum of their magnitudes over ordered distinct pairs by $N$. By (4) and the diagonal bound $|F_i|\le1$,
$$
  Q(G^2)\le(1+W/\mathcal Z)/N,\qquad
             P|G|\le\sqrt{Z_n Q(G^2)}\le C/\sqrt N .                     \tag{5}
$$
The second step is TR42 (1) on $|G|$. Thus $|P_A F|\le\varepsilon+C/(p_A\sqrt N)$. Apply this to $(F-\theta F)/2$ for each generating reflection, then compose the bounded number of generators. This proves (1).

## 3. A product test for positivity

For real $F$ supported in the positive half of the plane put $B=(\theta F)F$. Its symmetric insertion is $K_B=K_F^*K_F\ge0$ with $K_F$ now denoting the positive half-slab insertion. At the shared cut keep all common links and, for the diagonal, the private features described above. Enlarge the outer cuts so the full width $w\asymp m$ is even. Use the same separated normal translates $B_i$ and let $\bar B$ be their mean.

Take the largest dyadic $p\le b/w$, $r=b/p-w\in[0,w)$. For $0<t\le1/2$ pad the insertion $1-t B$ symmetrically to obtain
$$
 V=S^{b/p}-tC,\qquad C=S^{r/2} K_B S^{r/2}\ge0,\qquad
                   \operatorname{Tr} C^p\le W .
$$
The last inequality follows by cycling the $p$ factors, Schatten Hölder and GA30.3 on $K_B S^r$. Equivalently split the padding by interpolation. Integer domination of $K_B$ is sufficient for GA30.3. Fractional powers need no pointwise sign. The positive eigenvalues of $V$ are bounded term by term by those of $S^{b/p}$ by the min-max principle. The absolute values of the negative eigenvalues are bounded by the eigenvalues of $tC$. Thus
$$
                   \|V\|_p^p\le(1+t^p)W .
$$
The use of both signs matters even though the path mark $1-tB$ is nonnegative.

There is room for all the padding since each empty gap is at least $3w$. A remaining power of real length $u$ costs $W^{u/b}$ in Schatten $b/u$ norm. The reciprocals, including $N/p$ from the padded slabs, sum to one. With the seam retained, Hölder gives
$$
 Q\prod_i(1-tB_i)\le(1+t^p)^{N/p}\,W/\mathcal Z\le2 W/\mathcal Z.
$$
On $\bar B\le-x$ for $0<x\le1$, choosing $t=x/2$ and using $\log(1-y)\ge-y-y^2$ for $|y|\le1/2$ makes the product at least $e^{Nx^2/4}$. By TR42 on the indicator,
$$
          P(\bar B\le-x)\le \sqrt{2Z_n W/\mathcal Z}\,e^{-Nx^2/8}.
$$
Integration bounds the stationary mean negative part by $C/\sqrt N$. Conditional expectation costs at most $1/p_A$ and translating the mean back costs $\varepsilon$. This proves (2) for real $F$. The real part for complex $F$ is the sum for its two real components. The proof also works at fixed physical offsets by translation wherever the reflected lattice geometry is defined.

## 4. Adverse cases, readings and scope

I found no failing step in the stated conditional LW47 or [VS47](visible47.md) conclusions on reading [CH47 §§2–4](chunk47.md), [PC47 §§2–4](rpcritic47.md), [SC47 §§1–2](scalecritic47.md), [SW47 §§2–3](scale47.md), [SL47 §§3–4](lag47.md), [ZC46 §§2–3](zcritic46.md) and [RR46](rows46.md). In VS47 (1) with the LW47 scale, a bad sequence at decreasing $c$ must choose cutoffs late enough for the retained-side error $2L^2 e^{-c\mathcal V_0}/T$ to vanish. Its additional wait indeed has log ratio $o(\mathcal V_0)$. At bounded fixed $c$ the argument gives approximation in the ordered limit, without uniformity over normalized small signals. Macroscopic labels can coexist. For example an independent fair bit of energy $e^{-L^2}$ added to a gapped bit has bounded logarithmic-period heat and a second invariant if the slow bit is read. Omitting that bit from all local probes leaves the same full heat and a simple local vacuum. The comparison is outside Wilson theory. No full-spectrum conclusion on restricted observations follows.

[Exact controls](adverse48.py) with [output](ADVERSE48.txt) use periods eight and nine in transfer steps with a four-state positive circulant kernel, a commuting half-turn and both commuting and noncommuting skew insertions. The twisted pair can be strictly positive in (4) while the plain pair is strictly negative. The constant even reading violates (5) for this grid. Direct enumeration agrees with the reflected tilt trace even when the tilted matrix has a negative quadratic direction. Omitting the adjoint changes the answer. An ordered crossing plaquette with rational unit quaternions detects reversing only one path. These controls do not estimate Wilson probabilities.

Searches of main and open PRs used “Wilson metastable partition” and “Wilson diagonal [skew] reflection [transfer]”. Returned PRs for the broader query concerned other topics. A literature screen included James R. Lee, Shayan Oveis Gharan and Luca Trevisan, [multi-way spectral partitioning](https://arxiv.org/pdf/1111.1055), pp. 1–3, and the abstracts of Martin Lüscher, [positive lattice transfer](https://doi.org/10.1007/BF01614090), and Konrad Osterwalder and Erhard Seiler, [lattice gauge theories](https://doi.org/10.1016/0003-4916(78)90039-8). No outside theorem enters the estimates. The macroscopic selection, thermal upper at the actual calibration, existence of a nontrivial matched law, its coverage and continuous rotations are separate obligations. These estimates do not establish simplicity of the unconditional vacuum.
