# SL319. Two short randomized records retain the Wilson spectrum at a physical period

31 December 2026 UTC. Working estimate and [finite controls](labels319.py). Compare [IP292 §1](pins292.md), [PC310 §§1–2](count310.md), [PC312 §§1–3](positive312.md), [PR318 §4](product318.md) and [EP318](sample318.md). Both records are on one ordinary circle of the actual model. They require neither stationary samples nor pointwise relative approximation of a transfer kernel. A lower certificate permits deletion of arbitrary entries provided the original normalization is kept. The required absolute margin remains open.

## 1. A common table

Use four-dimensional pure isotropic Wilson SU(2) on the periodic spatial cube of side $s\ge4$, $V=s^3$, probability Haar and $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $0<\beta<\infty$. Include both spatial half weights and integrate temporal links. Work in row Haar, with $R=T/\|T\|$ on the entire invariant space, extended by zero on the rest, and $Z_j=\operatorname{Tr}R^j$. The kernels at fixed parameters are bounded and strictly positive. The spectrum is nonnegative. Denote its decreasing levels with multiplicity by $1=\rho_0>\rho_1\ge\cdots$.

Take even integers $l\ge2$ and $b>4l$. Write
$$
 Q=R^l,\quad z=Z_l,\quad A=Q^2,\qquad H=R^{b/2-2l},\quad S=R^{b/2}.
$$
Draw $r$ independent pins $t_i$ from the **ordinary period $l$** single-row probability $Q(t,t)\,dt/z$. Freeze the list. In the proof put
$$
 a_i(x)=\sqrt{z/r}\, Q(x,t_i)/\sqrt{Q(t_i,t_i)},\qquad
 B_i=a_i\otimes a_i,\qquad B=\sum_i B_i=FF^*
$$
with $F$ the column map. On a fresh period-$b$ circle read the endpoints $x,y$ of an interval of length $2l$. Assign one label in $1,\ldots,r$ with probabilities
$$
 \boxed{\quad
 w_i(x,y)=\frac{B_i(x,y)}{B(x,y)}
  =\frac{T^l(x,t_i)T^l(t_i,y)/T^l(t_i,t_i)}
       {\sum_j T^l(x,t_j)T^l(t_j,y)/T^l(t_j,t_j)} .
 \quad}                                                               \tag{1}
$$
Repeat at the opposite interval using the **same list** and fresh independent randomness given the circle. No Perron root, $z$, marginalized long arc or fitted normalization enters (1). Let $p_{ij}$ be the joint label mass conditional on the list and $M_{ij}=\sqrt{p_{ij}}$, entrywise. This matrix is real symmetric, entrywise positive and $\|M\|_{\rm HS}=1$. We need not assume it positive semidefinite.

There is an isometry $U$ from label space into the full invariant row space such that, writing $e_b=\|\sqrt{Z_b}\,U M U^*-S\|_{\rm HS}$,
$$
 \boxed{\quad (E_{\rm pins} e_b^2)^{1/2}\le 4z/\sqrt r .\quad}          \tag{2}
$$
The isometry can depend on $b$ and the list. It is unnecessary for computing the spectrum or heat. There is also a **single** event of probability at least $1-\gamma$ on which, for every even $b>4l$,
$$
 d=z/\sqrt{r\gamma},\qquad
 e_b \le d+\sqrt{2d\sqrt{Z_b}+d^2}
      \le d+\sqrt{2d\sqrt z+d^2} .                                   \tag{3}
$$
Here $0<\gamma<1$. Formula (2) has the stronger rate in $r$ at one period. Both bounds allow arbitrary spectral multiplicity and arbitrarily small stationary masses.

## 2. Proof on the two placements

By gluing and the pin law, $E B=A$. Since $0\preceq Q^2\preceq Q$ also on the diagonal by continuity, $\|a_i\|^2\le z/r$. Independence in Hilbert–Schmidt space gives
$$
 E\|B-A\|_{\rm HS}^2\le z^2/r .
$$
Write $L_i=A w_i$ pointwise. These are the true inserted kernels, including all conditioning in (1). On a common pair of endpoints,
$$
 \sum_i L_i=A,\qquad \sum_i |L_i-B_i|=|A-B|.                          \tag{4}
$$
On the circle, with $D=F^* H F$,
$$
 Z_b p_{ij}=\operatorname{Tr}(L_i H L_j H),\qquad
 D_{ij}^2=\operatorname{Tr}(B_i H B_j H).
$$
The latter is the square of a **nonnegative** inner product entry. Replacing one placement at a time and summing absolute errors by (4) gives
$$
 \begin{aligned}
 \sum_{ij}|Z_b p_{ij}-D_{ij}^2|
 &\le 2\operatorname{Tr}(|A-B| H A H)
      +\operatorname{Tr}(|A-B| H |A-B| H)\\
 &\le 2D_0 \sqrt{Z_{2(b-2l)}}+D_0^2
 \le 2D_0\sqrt{Z_b}+D_0^2,\qquad D_0=\|A-B\|_{\rm HS}.
 \end{aligned}
$$
Absolute values inside kernels are entrywise. Use Hilbert–Schmidt Cauchy, $\|H\|\le1$, $HAH=R^{b-2l}$ and $2(b-2l)\ge b$. This bounds $\|\sqrt{Z_b} M-D\|_{\rm HS}^2$ by the scalar square-root inequality. Extend the polar partial isometry of $H^{1/2}F$ to an isometry $U$ on its entire finite domain, possible because the invariant space is infinite dimensional (powers of a nonconstant plaquette trace). Then
$$
 UDU^*=H^{1/2} B H^{1/2},\qquad
 \|UDU^*-S\|_{\rm HS}\le D_0 .
$$
Only the polar step uses the fractional power. The connectors in the probability law have integer length. A measurable extension can use Gram–Schmidt from a fixed countable dense list on the orthogonal complement. Markov on $D_0^2$ proves (3). For finite-state checks one can enlarge the ambient space by zero directions.

**Sharper second moment.** Put $u(x)=\sqrt{Q(x,x)}$ and $\eta=(\sqrt A-\sqrt B)^2$ pointwise. For all $x,y$, the pin identity and kernel Cauchy give
$$
 E\eta(x,y)\le E[(B(x,y)-A(x,y))^2]/A(x,y)
 \le \frac z{r A(x,y)}
       \int\frac{Q(x,t)^2 Q(t,y)^2}{Q(t,t)}\,dt
 \le (z/r) u(x)u(y).
$$
Use $Q(x,t)Q(t,y)\le u(x)u(y)Q(t,t)$ on just one of the two copies. Division by $A$ is harmless even at extremely small values.

In the four-row integral over $(x,y,v,w)$ use the common weight $H(y,v)H(w,x)$ and conditional label weights $w_i(x,y)w_j(v,w)$. For each $i,j$ the second norms of $\sqrt{A(x,y)A(v,w)}$ and $\sqrt{B(x,y)B(v,w)}$ with this weight are $\sqrt{Z_b}M_{ij}$ and $D_{ij}$. Apply the reverse triangle inequality, square, sum over both labels and use their conditional normalization. Expand the second product of square roots around the first and use the triangle inequality for two linear terms and one quadratic term. This gives
$$
 \|\sqrt{Z_b}M-D\|_{\rm HS}
  \le 2[\operatorname{Tr}(\eta H A H)]^{1/2}
      +[\operatorname{Tr}(\eta H\eta H)]^{1/2}.                         \tag{5}
$$
The first trace has expectation at most $(z/r)\langle u,HAH u\rangle\le z^2/r$. The second is at most $\|\eta\|_{\rm HS}^2\le D_0^2$. Taking second norms over the list and adding the polar comparison proves (2). This uses no entrywise bound on $A/B$ and no heat at the long period. Sampling pins at the shorter length $l$ and using them in a segment of length $2l$ makes the last Cauchy bound possible.

## 3. A certificate from any retained subtable

Suppose $e_b\le e<1$. By operator comparison and min–max for singular values, padding by zeros and starting at $i=0$,
$$
   1-e\le\sqrt{Z_b}\,\|M\|\le 1+e,\qquad
   |\sqrt{Z_b}\,\sigma_i(M)-\rho_i^{b/2}|\le e .                       \tag{6}
$$
For any $0\le p^-_{ij}\le p_{ij}$ let $M^-_{ij}=\sqrt{p^-_{ij}}$. An explicitly chosen pair of nonnegative Euclidean unit vectors $v,w$ gives
$$
 Z_b\le (1+e)^2/(v^\top M^- w)^2
$$
when the denominator is positive. The best pair gives $\|M^-\|$, by taking absolute values in the variational formula. It is a **product** comparison with label probabilities $v_i^2,w_j^2$. No inverse Gram, search over measures or lower bound on the smallest retained mass is needed. Deletion applies to label entries and their **unrenormalized** mass. This does not justify projecting the original polynomial Gram to a few directions.

A stronger test uses the two-cycle directly. With $P_b=Z_{2b}/Z_b^2$,
$$
 \boxed{\quad P_b^{1/4}\ \ge\
       \big[\|M^-\|_4-e\big]_+,\qquad
  \|M^-\|_4^4=\sum_{i,i',j,j'} M^-_{ij}M^-_{i'j}M^-_{i'j'}M^-_{ij'} .
 \quad}                                                               \tag{7}
$$
Indeed the fourth Schatten norm is monotone here by the displayed nonnegative expansion. The difference of the full fourth norms of $M$ and $S/\sqrt{Z_b}$ is bounded by $e/\sqrt{Z_b}\le e$. The sufficient lower for [SD311 (1)](drift311.md) is $\|M^-\|_4\ge .79^{1/4}+e$. The simpler product test needs $v^\top M^- w\ge (1+e).79^{1/4}$. On a two-state system with one additional level tending to one, the limiting full singular values are $1/\sqrt2,1/\sqrt2$ when $e\to0$. Deleting all but one diagonal and renormalizing it could falsely give one. A shared label used in both factors can likewise force unit affinity for a perfectly correlated diagonal. Neither operation is allowed.

**All waits.** Set $\widehat S=UMU^*/\|M\|$, so $\|\widehat S-S\|\le2e$ by (6). Put $g=1-\rho_1^{b/2}$. For every true centered unit $f$, any integer $a\ge0$ with $R^a f\ne0$, write $v=R^a f/\|R^a f\|$. For all integers $k\ge1$,
$$
 \left|\frac{1-\|\widehat S^k v\|^2}{1-\|S^k v\|^2}-1\right|
 \le 4e/g .                                                          \tag{8}
$$
Telescope the powers with $S^j$ on the true centered input and sum $2e(1-g)^j$ for $j<k$. Bound the difference of squared norms by twice the norm error, then divide by at least $1-(1-g)^{2k}$. This does not assume the approximate top vector is the physical vacuum. The table alone does not supply overlaps with prescribed vectors. For the rate, $\sigma_1(M)/\|M\|$ estimates $\rho_1^{b/2}$ to additive $2e$. A uniform upper below one on this ratio with a sufficient error margin would already give fixed-time contraction on the sides where established.

## 4. What can be measured at vanishing physical width

Use a second list of $n$ independent ordinary period-$b$ circles, independent of training. Generate (1) at the two opposite segments of each, conditional on the frozen list. Form the empirical mass and its transpose average $\bar p$, and put $\bar M_{ij}=\sqrt{\bar p_{ij}}$. Conditional on the pins,
$$
 E\|\bar M-M\|_{\rm HS}^2
 \le \sum_{ij:p_{ij}>0}\frac{\operatorname{Var}(\bar p_{ij})}{p_{ij}}
 \le r^2/n.                                                         \tag{9}
$$
Use Jensen for the transpose average, with zero entries always absent. Consequently the RMS bound (2) for $\bar M$ becomes $4z/\sqrt r+\sqrt{Z_b}\,r/\sqrt n$. The same upper holds when the two label coins are integrated exactly given the four endpoint rows, by conditional variance reduction. The table may be normalized by its own top as in (8). On the event that the stated error bound holds, (7) still applies to **any** entry deletions from $\bar M$, by monotonicity applied to the measured table before the full comparison. For an actual certificate based on samples one must pay the failure probability by Markov, and have justified upper inputs for $z$ and $Z_b\le z$. A finite confidence statement is not a mathematical proof of a limiting margin.

An explicit scale uses [SH170i §4](heat170i.md)'s argued **even cube** bound with $p_*>.215$,
$$
 \log Z_l\le C V\log(1+\beta)\min(l,s)^{-p_*}.
$$
Take $\beta\asymp\log m$ as a supplied running with inverse spacing $m\to\infty$, even $s\ge c_0m$, fixed $c_0>0$, and
$$
 l=2\lceil\beta^{1/4}/2\rceil,\qquad h=V\beta^{-1/20},
 \qquad r=\lceil e^{6h}\rceil,\qquad n=\lceil e^{18h}\rceil .
$$
Then $\log z=o(h)$ since $.215/4>1/20$. The population and empirical RMS bounds are $e^{-3h+o(h)}$, so error $e^{-h}$ suffices off probability $e^{-4h+o(h)}$ for each chosen period. For a simultaneous population list one may instead use (3) with $\gamma=e^{-h}$. On the inputs of [SH318b (8)](outside318b.md), including the order-32 rectangle bound, $g\ge1-\rho_1\ge e^{-o(h)}$. Thus the relative error in (8) goes to zero uniformly in earlier waits and integer multiples of the tested interval. The **width** $2l/m$ goes to zero. The log numbers of labels, independent training and validation circles, and evaluations of the length-$l$ integrals in (1) are all $o(V)$, still potentially enormous. No claim on generating independent fields, evaluating a pinned Wilson integral or representing exact coordinates. Unlike [PC312](positive312.md) there is no uniform kernel estimate at every pair of exterior rows. Unlike EP318 there is a one-sided comparison on an explicitly compressed population law.

**Two choices of scale.** More economical exponents are possible. The same conclusion for the compact or logarithmic heat alone holds with $l$ even asymptotic to $m/\log m$ and $h=V m^{-.21}$ on SH170i. This choice does not pay for (8) using SH318b. To keep (8) while reducing the log cost take $l$ even asymptotic to $\beta^{7/3}$ and $h=V\beta^{-1/2}(1+\log\beta)^{D+1}$ with $D$ from SH318b. Indeed $(7/3)p_*>1/2$ and the SH318b exponent is $o(h)$. Both choices keep $4l<b$ at the physical periods below.

**Deterministic option.** Remove the unknown heat input to the accuracy test altogether. For any list with positive weights $\alpha_i$ put
$$
 \widetilde A=T^{2l},\qquad
 \widetilde B=\sum_i \alpha_i T^l(\cdot,t_i)\otimes T^l(\cdot,t_i),
 \qquad J=\|\widetilde A-\widetilde B\|_{\rm HS}.
$$
Use each summand divided by the sum as the probability in (1). In particular $\alpha_i=\operatorname{Tr}(T^l)/(r T^l(t_i,t_i))$ reproduces (1). The square $J^2$ is exactly
$$
 \operatorname{Tr} T^{4l}
 -2\sum_i\alpha_i T^{4l}(t_i,t_i)
 +\sum_{i,j}\alpha_i\alpha_j T^{2l}(t_i,t_j)^2 .
$$
Use the finite weighted Gram for $\|\widetilde B\|$. If $c=\|\widetilde B\|-J>0$, use $d=J/c$ in (3), replacing its $\sqrt{Z_b}$ by $(\operatorname{Tr}T^{4l})^{1/2}/c$. Indeed $\|T\|^{2l}\ge c$ and $Z_b\le Z_{4l}$. The proof of (3) only needs the resulting deterministic norm bound for $B=\widetilde B/\|T\|^{2l}$. For a passing list this supplies a population error bound using only the short integrals through $4l$, whatever selected the list. Such lists with error $\le e^{-h}$ exist at the displayed scales for sufficiently large $m$. On (3)'s pin event $D_0\le e^{-5h/2+o(h)}$, so $c/\|T\|^{2l}\ge1-2D_0$ and $\sqrt{Z_{4l}}\le e^{o(h)}$. This option does not turn estimated population entries into rigorous lower bounds.

## 5. One short circle suffices at all later multiples

In fact one can dispense with long validation circles. Keep a **single** $b$, in particular $b=4l+4$ so $H=R^2$ and the polar map uses $RF$. Its columns before orthonormalization are scaled kernels of length $l+1$. The statement also applies to the symmetrized empirical matrix when its error bound holds. Define
$$
 C=M/\|M\|,\qquad
 \varepsilon_k=(1+e)^k-1,\qquad
 \Delta=\frac{5e+ e\sqrt{Z_b}/(1-e)}{g}.
$$
For every integer $k\ge1$, write $d_k=\min(\varepsilon_k,\Delta)$. For **any** nonnegative entrywise submatrix in the sense $0\le M^-\le M$,
$$
 \boxed{\quad
 P_{kb}^{1/4}\ \ge\
       \frac{\|(M^-)^k\|_4}{\|M^k\|_{\rm HS}}-2d_k .
 \quad}                                                            \tag{10}
$$
The denominator in (10) must use the full table. At $d_k<1$ the log heat satisfies
$$
 \left|\log Z_{kb}-2\log\|C^k\|_{\rm HS}\right|
 \le -2\log(1-d_k)
     + \begin{cases}
         -2k\log(1-e),&\varepsilon_k<\Delta,\\
          0,&\varepsilon_k\ge\Delta .
       \end{cases}                                                 \tag{11}
$$

First, for $Y=\sqrt{Z_b}\,UMU^*$, telescoping gives $\|Y^k-S^k\|_{\rm HS}\le\varepsilon_k$, using the single Hilbert–Schmidt difference and operator norms on its sides. Second, set $X=UCU^*$. Then $\|X-S\|\le2e$ and $\|X-S\|_{\rm HS}\le e+e\sqrt{Z_b}/(1-e)$ by scaling $Y$. Let $\Pi$ project onto the unit top $\Omega$ of $S$. On the right of the telescoping difference insert $I-\Pi$ and sum the geometric bound $\|S^j(I-\Pi)\|\le(1-g)^j$. This costs at most $\|X-S\|_{\rm HS}/g$ in Hilbert–Schmidt norm, uniformly in $k$. Choose a unit eigenvector $u$ of $X$ at $+1$, available by entrywise nonnegativity of $M$ and the absolute-value Rayleigh trial. Then
$$
 g\|(I-\Pi)u\|\le\|(I-S)u\|\le2e .
$$
The component of $\Omega$ perpendicular to $u$ has the same length as $(I-\Pi)u$. Thus $\|(X^k-S^k)\Pi\|_{\rm HS}=\|(X^k-I)\Omega\|\le4e/g$. Together these give $\|X^k-S^k\|_{\rm HS}\le\Delta$.

Take the better comparison. The fourth norm divided by the second changes by at most $2d_k$ since both norm errors are at most $d_k$, the ratio is at most one and $\|S^k\|_{\rm HS}=\sqrt{Z_{kb}}\ge1$. Common positive scalars cancel. Entrywise deletion in the numerator can only decrease it by positivity of matrix products and the expansion in (7). For (11) compare the second norms only. If using $Y$, additionally divide by $\|Y\|^k$, with $1-e\le\|Y\|\le1+e$. This proves both assertions. For finite multiples $\varepsilon_k$ alone suffices in (10) and in (11) with its extra log term, without any input on $g$.

With $b=4l+4$, $s=2t$, $t$ even, $t/m\to B_*>0$, take $k=\lfloor t/b\rfloor$. The same prescription works at $t/m\sim C_*\log(s/m)$ on growing boxes. For the scales in §4, $k e^{-h}=o(1)$ in both cases. Since $\log Z_t$ decreases and purity increases by spectral log convexity, an upper on $\log Z_{kb}$ or a lower on $P_{kb}$ passes to $t$ at this same side. On the SH318b inputs with the corresponding choices of $h$, $\Delta=e^{-h+o(h)}$ as an upper bound at $e=e^{-h}$. This controls **all** later multiples simultaneously with one list, one validation law and one finite matrix. It uses $Z_b\le z$ and the genuine small-gap input only for this uniform extension.

In particular the log heat in GA30.5 and the SD311 seed are accessible by this comparison with no sample path longer than $4l+4$ in the time direction. This is a statement about exact ordinary circles at fixed cutoff and volume. The cost of sampling those measures is unknown. It differs from the spectral pin tests in IP292 and [CY302](cycle302.md) by using a shared conditional label table from the true circle and retaining the one-sided deletion in (10). A useful sufficient inequality for that table would be
$$
       \operatorname{Tr}(M^-)^{4k}\ge
       (.79^{1/4}+2\varepsilon_k)^4(\operatorname{Tr}M^{2k})^2
$$
for a symmetric lower table at the compact aspect. Neither a separate lower on the two traces nor a large one-step purity of a **renormalized** subtable suffices.

### A sparse implementation fails even on the Wilson law

The permission to delete entries has a quantitative limit. For the equal pin weights of (1) suppose
$$
 \|\sqrt{Z_b}M-D\|_{\rm HS}\le e,\qquad e_b\le e<1.
$$
Both follow together by using the sum of the two errors in the proof of (2), with the same RMS upper, or by (3) with its displayed upper. This includes the empirical experiment with the extra error of (9). For a lower table supported on at most $j$ entries,
$$
 \boxed{\qquad
 \frac{\|(M^-)^k\|_4}{\|M^k\|_{\rm HS}}
 \le\left(\frac{z\sqrt j/r+e}{1-e}\right)^k .
 \qquad}                                                            \tag{12}
$$
Indeed $D_{ij}=\langle a_i,H a_j\rangle\le z/r$ by the individual column bound. Restrict to the retained entries before taking the second norm to get $\sqrt{Z_b}\|M^-\|_{\rm HS}\le z\sqrt j/r+e$. The numerator is at most $\|M^-\|_{\rm HS}^k$ by submultiplicativity and the denominator at least $\|M\|^k$ by symmetry. Apply (6). For arbitrary deterministic weights replace $z\sqrt j/r$ by the square root of the sum of $\|a_i\|^2\|a_{i'}\|^2$ over retained entries, using the actual normalized columns in §4.

At each of the scales in §4, $\log z=o(\log r)$. Thus for every fixed $\xi>0$ even an adaptively chosen $j\le r^{2-\xi}$ gives a ratio tending to zero, uniformly for $k\ge1$. This rules out proving the sufficient lower by retaining such a subtable even if the Wilson theory is gapped. It does not rule out a dense lower with few parameters, a different choice of weights or a direct estimate comparing complete powers. In particular, an empirical table from fewer than $\tfrac12 r^{2-\xi}$ sampled pairs cannot both obey these small errors and pass the powered test. This last statement concerns actual label draws, not exact conditional probability vectors.

Delaying deletion until **after** powering does not remove this support obstruction. Put $D'=D/(\sqrt{Z_b}\|M\|)$ and $a=e/(1-e)$. Then $\|C-D'\|_{\rm HS}\le a$ and $\|D'\|\le1+a$. For $k\ge2$, replacing just the outer two factors of $C^k$ gives
$$
 \|C^k-D'C^{k-2}D'\|_{\rm HS}\le a(2+a).
$$
Since $D'$ is positive semidefinite, each squared column norm is at most $\|D'\|D'_{ii}\le z/[r(1-e)^2]$. Hence every entry of the comparison product has magnitude at most this last bound. The second norm of any $j$ entries of $C^k$ is at most $a(2+a)+z\sqrt{j}/[r(1-e)^2]$. The full second norm is at least one. A sparse deletion at the final stage still loses the signal.

### A diagonal estimate escaping (12)

Take $k=2\lfloor t/(2b)\rfloor$, eventually positive. Then $W=M^k/\|M^k\|_{\rm HS}$ is positive semidefinite even if $M$ has negative eigenvalues. Let $J_0$ select any subset of label coordinates by orthogonal projection, and put $m_0=\operatorname{Tr}J_0 W^2$, $a_0=\operatorname{Tr}J_0 W$. Then
$$
 \boxed{\quad \|W\|_4^4\ge
 \left[m_0^4-\tfrac12(a_0^2-m_0^2)^2\right]_+ .\quad}                 \tag{13}
$$
Set $B_0=W^{1/2}J_0 W^{1/2}$. Its nonzero spectrum equals that of $J_0 W J_0$. Write $w_0=\operatorname{Tr} B_0^2\ge m_0^2$ by Cauchy applied to $\operatorname{Tr}(B_0W)=m_0$. Its eigenvalues $\lambda_i$ are nonnegative and sum to $a_0$. Therefore
$$
 w_0^2-\operatorname{Tr} B_0^4
 =2\sum_{i<j}\lambda_i^2\lambda_j^2
 \le\tfrac12(a_0^2-w_0)^2 .
$$
Use monotonicity of $x^2-(a_0^2-x)^2/2$ at $x\ge0$ and contraction of the fourth norm by compression. At $J_0=I$ the lower is exact on two levels. In particular $a_0^2\le1+\sqrt{.42}$ suffices for $.79$ at zero error. For positive error require the lower in (13) at least $(.79^{1/4}+2d_k)^4$. A collapsing sign has limiting full $a_0^2=2$ on the exact two-state comparison. The selected diagonals of powers $k,2k$ retain the full intervening sums, unlike deleting the off-diagonal entries in the matrix itself. The required Wilson diagonal bound is open.

## 6. Tests and decision

On $s=2b$ and $b/m\to B_*>0$, (7) with the compact margin would give the [SD311](drift311.md) seed. On its additional inputs and [UD311](unique311.md) this gives a fixed fractional loss for each fixed positive physical increment after every earlier wait, on all larger cubes, and the stated stationary uniqueness consequence. Take stationarity in time first, then the spatial limit at fixed cutoff, then positive-time Grams on a total nontrivial interacting match including constants. Remove initial positive delay last by strong continuity. These identification and spectral inputs are outstanding.

For $L=s/m\to\infty$ and $b/m\sim C_*\log L$, (6) gives $|\log Z_b+2\log\|M\||\le-2\log(1-e)$. Thus $-\log\|M^-\|\le L^{\delta+o(1)}$, $0\le\delta<1$, would supply [GA30.5](activation30.md#limits-and-discrimination). The dense bounded or uniformly square-integrable local probes, matching of translations, relativistic reconstruction and separate exclusion of zero-energy sectors are still needed. No approximation at growing time is assumed for a continuum field.

* In the reset-plus-persistence sign of TR319 with $\rho=e^{-1/m^2}$, even a stationary mass tending to zero arbitrarily fast cannot hide the second singular value or pass (7) as $e\to0$. A sign with $\rho=e^{-1/m}$ passes at sufficiently large $B_*$. A single collapsing sign still passes the log budget. For the six independent first nonzero massless real Bose oscillators the exact compact purity is $\tanh(\pi/2)^6<.61$ and the growing-box collection has log heat at least of order $(L/\log L)^3$ by GA30. These are comparisons of the target spectral quantities, without assuming the Wilson sampling estimates for oscillators.
* A small pin list can falsely pass. With $r=1$ every output is constant and $M=(1)$, even for the collapsing sign. With $r$ large, a repeated **common** pin in every training slot gives the same failure because all labels are conditionally uniform. In either case the approximation cannot have small error. A small value of $J$ relative to the top or the genuine independence hypothesis is essential.
* For independent validation circles conditional on one frozen list the joint law is $p^{\otimes q}$ and the entrywise root is $M^{\otimes q}$. Writing $Y=\sqrt{Z_b}UMU^*$, $\|Y^{\otimes q}-S^{\otimes q}\|\le(1+e)^q-1$ by telescoping and $\|S\|=1$. The cost in log heat from (6) is at most $-2q\log(1-e)$. One list does not multiply its success probability across validations. A repeated coin on one fixed path gives a mixture of conditional products, generally a different law. At $q\asymp\sqrt b$ there is no per-copy improvement from repetition.

**Decision.** Use the short integral check and (13) first, keeping (7) as a direct long-circle route. Test the loss from omitting diagonal labels where the first power has a disproportionately large contribution compared with the second. Keep the full second-power denominator. Seek an entrywise lower array of original total mass at most one, dense but with a controlled formula as required by (12), by comparing the two conditionally weighted segments in (1) jointly on the ordinary circle. For (10) compare its power against the full denominator at the **same** period. For (7) require the fourth norm to clear $.79^{1/4}$ with the comparison error paid. In (7) a sparse-array bound must retain at least $\sqrt{.79}$ mass since $\|M^-\|_4^2\le\|M^-\|_{\rm HS}^2$. A factor common to all pins at either placement cancels in (1). The missing estimate concerns variation **across** pins at both placements after integrating the long connectors. Neither accurate approximation nor replication supplies it. A global slow sign remains possible even with tiny error.

## 7. Source comparisons

Continue the separate [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records. Targeted readings only. No arithmetic conclusion is a premise here.

* [OpenAI, Euclidean geometry, introduction 68–121](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L68-L121) distinguishes one shared index from independent edges and tests a direct sum on two cuts. In (1) the pin list is common and the two output labels are independent **conditional on the field**. Replacing them by one common label could create a diagonal even for independent fields. [Arithmetic tensor geometry, 458–520](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L458-L520) first selects an identity block by squared error, then uses divisibility of a surviving minor. Here squared error controls the whole operator via (5) before selecting any subtable. Real entries have no such divisibility.
* [Adelic comparison, 588–678](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L588-L678) takes outer blocks as inner seeds and preserves the word tags while applying common maps at a fixed count pattern. [Simultaneous comparison, 916–1011](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L916-L1011) controls two placements of each contraction with the same normalized entries before halving an off-diagonal weight. In (4)–(5) the same weights serve for the true and comparison contractions, and their sum cancels before estimating the mixed remainder. Independently chosen denominators would lose (4).
* [OpenAI, Dedekind zeta argument, 6065–6159](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6065-L6159) selects a minimizing clause after lowering and a maximizing facet before lowering, then fixes one near-optimal sector across places. The order here is to freeze the list and control the entire table before an adaptive deletion. Normalizing afresh in the selected sector fails on the sign. There is no height or product formula for these conditional masses.
* Separately [Levent Alpöge, original outline, pp. 1 and 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) describes definite unitary theta lifts at square-root depth, multiplicity, norm and divisibility costs and a common Bessel period for averaging across Hecke characters. The common-period estimate here charges both insertions including the quadratic term in (5). There is no theta correspondence or automatic division of that cost on Wilson rows.
* For the distinct December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), the selected Lean readings use the unofficial Deicyde mirror without archive comparison or replay. [M56340, 191–255](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L191-L255) checks common prime restrictions and sums indexed log costs. [M62381, 131–180](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L131-L180) uses the positive power $1/2-\delta$ to absorb logarithms. The scale comparisons in §4 need strict slack, including the explicit extra logarithm in the comparison with SH318b. [M98999, 1–131](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L1-L131) uses nonnegative shares with sum at most one and $0<\delta\le1/2$ to charge the tail above $Z\ge X^2$ separately from endpoint displacement. Here (7) uses one-sided deletion only after comparing the full weights. Equation (9) charges sampling error separately. No prime sum estimate bounds either error.
