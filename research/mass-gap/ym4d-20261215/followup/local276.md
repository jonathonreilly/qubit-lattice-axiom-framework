# LM276. Memory of the initial field under local Wilson updates

29 December 2026 UTC. Same-family working argument from d141ca10. [Exact controls](local276.py). The finite comparison in §1 is elementary. The application at physical separations uses the unverified inputs and choices of [UV235 §§1–2](outside235.md), [HM273 §1](match273.md) for fixed test coefficients only. No phase or empirical premise. The time below counts changes of the sampled configuration.

## 1. A polynomial bound for an ordered sequence

Use four-dimensional isotropic Wilson SU(2) on the periodic cube, probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ once per positive face. Write $W$ for its normalized law. Use maximum distance of positive-link bases on the torus. A layer redraws a union of disjoint blocks given its complement, with each block of diameter $<b$, $b\ge1$ integral, no face meeting two blocks. This is an orthogonal projection $P$ on $L^2(W)$ and its blocks are conditionally independent. The eight classes of [WM275 §3](match275.md) on even sides have $b=1$.

Use any ordered product $P_n\cdots P_1$ of layers acting on functions, or a field-independent mixture of such lists, and call its mean $K$. Reversing each list gives the physical order of the redraws. Pad shorter lists with identities. For real $f,g$ supported at distance $d>k b$, $k\ge0$ integral, there is a $v$ with $\|v\|_2\le\|g\|_2$ and
$$
 \langle f,v\rangle=\langle f,g\rangle,\qquad
 |\langle Kf-f,v\rangle|\le \frac{\sqrt n}{k+1}\|f\|_2\|g\|_2.       \tag{1}
$$
When $g$ has mean zero, so does $v$. If every layer keeps a fixed record and $g$ has conditional mean zero on that record, so does $v$.

Indeed $P$ enlarges support by at most $b$. Only blocks hit by the support matter, and each of their incident plaquettes adds at most one further step. While the supports are farther apart than $b$, no block meets both. Conditional independence gives $\langle f,Ph\rangle=\langle f,h\rangle$ there. For $n\ge1$ set $D=n^{-1} E\sum_{i=1}^n P_i$. Hence $\langle f,D^l g\rangle=\langle f,g\rangle$ through $l=k$, by peeling one layer at a time. With $x=(1+\cos\theta)/2$ put
$$
 q_k(x)=\frac{|\sum_{l=0}^k e^{il\theta}|^2}{(k+1)^2},
 \qquad v=q_k(D)g .
$$
This is a degree $k$ polynomial with $q_k(1)=1$, $0\le q_k\le1$ and $(1-x)q_k(x)^2\le(k+1)^{-2}$ on $[0,1]$ by the geometric sum. The moment identities give the first equality. The spectrum of $D$ lies in $[0,1]$, so
$$
 E\sum_i \|(I-P_i)v\|_2^2=n\langle v,(I-D)v\rangle
             \le n\|g\|_2^2/(k+1)^2 .
$$
Put $f_0=f$, $f_i=P_i f_{i-1}$. The differences $f_{i-1}-f_i$ pair only with $(I-P_i)v$ and the sum of their squared norms is $\|f\|_2^2-\|f_n\|_2^2$. Cauchy over layers and lists proves (1). For $n=0$ take $v=g$. No reversibility of a sweep was used.

## 2. A separation on the actual large torus

Use $m=m_N$, $\beta=x_N\asymp\log m$ from UV235, $s=8\lceil m^5/8\rceil$, $V=s^4$. Fix one sufficiently late stage $j$, $i=i_j$, $r=m/m_i$, $a=k_jr$. Use UV235's conditional mean $F$ of $\exp(-b_N|\operatorname{Im}U_{12}|^2)$ at level $i$ with the same auxiliary history at $p_N$. Here $b_N$ is the output coefficient. Then $0\le F\le1$, its support has radius $d_jr$ and $k_j/d_j\ge j$. For $C_t=\operatorname{Cov}_W(F,\tau_{te_0}F)$ and all large $N$,
$$
              C_a\ge c_j,\qquad C_a-C_{3a}\ge c_j>0.              \tag{2}
$$

To check the volume change in [GL143i §§5–6](gaussian143i.md), let $H=mL_{p_N}$, $y=\beta(N,p_N)$. Split each auxiliary fine axis into lengths $s$ and a possible nonzero remainder. In each rectangular piece keep the internal links from an independent restriction of $W$, filling joins with independent Haar. The relative entropy against the auxiliary fine periodic law at $y$, divided by the number $(H/r)^4$ of level-$i$ sites, is at most
$$
 C\big[(x_N+y)r^4(1/s+1/H)+r^4|x_N-y|\big].
$$
Condition on the removed links in each source. Only $O(H^4/s+H^3)$ incident or joining plaquettes change apart from the coupling difference, including wraps when an axis fills the source. Compare normalizers too and use convexity. Under the same blocking the cost cannot increase. The fraction of centers affected by joins is $O_j(r/s+r/H)$ by counting level-$i$ points in the strips, without divisibility of $s$ by $r$. The additional entropy term $O((x_N+y)r^4/s)$ tends to zero at fixed $j$. The others are precisely UV235 (2), with its choice of $p_N$, tolerances with slack and [PN144 §3](wp144a.md)'s rectangular comparison. This uses the selected thresholds at a fixed stage, with no assertion that its Gaussian error vanishes as $N$ grows.

Off the joins translation invariance gives the desired one- and two-point expectations. Disjoint history neighborhoods make the product of conditional means exact there. By the two-site determinant and symbol estimates in UV235 (4) and [MS143i §1](signal143i.md), with $D_0=1+2v_0\le 1+2/a_j$ for the one-color variance $v_0$ and direct coefficient $a_j$, the Gaussian value of $k_j^8D_0^5 C_{ha}$ is within the UV235 tolerance of $6h^{-8}/\pi^4$, $h=1,3$. The selected comparison includes both lags and their means. Taking the combined scaled error below $1/100$ for sufficiently large fixed $j$ proves (2), for example with $c_j= [50 k_j^8(1+2/a_j)^5]^{-1}$. On a further HM273 subsequence where $b_N$ converges (available at fixed stage by compactness), one may use the **fixed** limiting output coefficient in the test in place of $b_N$, since this changes the conditional means uniformly by $o(1)$. Decrease $c_j$ if necessary.

## 3. Actual widths, even when one row is retained

Apply (1) to $f=F_z-WF$, $g=F_{z+ae_0}-WF$, with $d\ge a-2d_jr=\delta_j m$, $\delta_j>0$, $k=\lceil \delta_j m/b\rceil-1$. Every translate satisfies
$$
 \|K F_z-WF\|_2\ge c_j-b\sqrt n/(\delta_j m).                       \tag{3}
$$
Thus the norm is at least $c_j/2$ when $n b^2\le(c_j\delta_j m/2)^2$. This includes $T=O(m^{5/4})$ sweeps of eight classes with $n=8T$ and all fixed block widths with $n=o(m^2)$.

Realize the terminal field with an exact initial $W$ input and fresh independent tapes (including schedule choices), using any coupling across starting fields. For fixed tapes the essential width $w_z$ over initial inputs bounds twice the conditional standard deviation. Minkowski after centering separately over starts at each tape gives $Ew_z\ge2\|K F_z-WF\|_2$. Retaining fewer tapes cannot reduce this mean width. If $h$ independent inputs jointly generate the initial field and each occurs in at most $k_0$ of the retained sets, at most $hk_0$ sites retain any such input. Thus $hk_0=o(V)$ still forces a positive mean width. This covers WM275's single initial input. It rules out a uniform test by **one** fixed reading, with its physical support as small as desired by the choice of $j$.

For an optional stronger version freeze the tangential spatial links $R$ at time zero throughout. Even if $R$ is supplied, for all except an $O_j(m/s)$ fraction of sites,
$$
 \|K F_z-E_W[F_z\mid R]\|_2\ge c_j-b\sqrt n/(\delta_j m).
$$
Indeed exclude centers within $2a$ of time zero or the antipodal time. Use $f=F_z$, $g=F_{z+ae_0}-\theta_R F_{z+ae_0}$, reflection in that row. Then $E[g\mid R]=0$ and $|g|\le1$. The image center has cyclic time distance $D'\ge3a$ from $z$. By time evenness $W(fg)=C_a-C_{D'}\ge C_a-C_{3a}$. For the covariance inequality enclose the mark symmetrically in a slab of width $w=2d_jr+2<a$. Its marked transfer $A$ is self-adjoint. The two-mark trace in an eigenbasis of the ordinary positive transfer with both spatial halves and time links integrated sums $|A_{il}|^2\lambda_i^{t-w}\lambda_l^{s-t-w}$. Pairing $(i,l)$ with $(l,i)$ gives a nonincreasing function up to $s/2$ for $w<t\le s/2$, by convexity and symmetry for positive levels, with zero levels absent. The common normalizer and mean subtraction are fixed. Now (1) has $E[v\mid R]=0$, proving the bound. Conditional on $R$, Minkowski as above bounds half the mean width given $R$ and tapes from below by $E_R\operatorname{sd}(K F_z\mid R)$, itself at least $E_R\operatorname{Var}(K F_z\mid R)$ since $0\le KF_z\le1$. This version uses full Wilson starts conditional on the row. A test on Gaussian displays on circles of side $2M\asymp m$ has neither this input nor the volume comparison in §2.

## 4. The signed four-field cost

Let $S=\sum_z Q_z$ be [GP274 §4](match274.md)'s score on four independent samplers with the same $K$, each using $h$ independent inputs for its start. All tapes and start coordinates are separate between replicas. Include the fixed test above with positive weight or approximate it in the uniform norm by a fixed finite combination of GP274 tests on the same output list. For the uniform version take the subsequence with the fixed coefficient, with positive-time support allowed by a fixed translate. For the latter, conditional averaging preserves the approximation, centering costs at most twice its error and $K$ is contractive. Cauchy with the finitely many positive weights then gives, from (3) in its stated range,
$$
 \sum_{i,z}p_i^2\operatorname{Var}_W(K F_{iz})\ge c V
$$
eventually for a fixed $c>0$. All these fixed tests are eventually included. Individual fixed shifts of tests can be reindexed in the sum over $z$.

In the comparison [WS275 (1)](adaptive275.md), keep the reference input $X$ independent throughout. Form a second point $Y$ by changing only the starts of replicas 3 and 4. Draw those starts independently conditional on matching the finite partition cells of starts 1 and 2 respectively, with the same source distribution. One can use identical start maps, or partition the actual initial fields and sample their generating inputs conditionally. Then the law of $Y$ is absolutely continuous against the reference and both points lie in the required full-measure set. For a partition $\mathcal A$ of the initial field, independent tapes and conditional draws give
$$
 E S(Y)=2\sum_{i,z}p_i^2\operatorname{Var}_W(E_W[K F_{iz}\mid\mathcal A]),\qquad E S(X)=0 .
$$
Use increasing finite generating partitions and take their limit at **fixed** cutoff by second-norm approximation. This avoids applying WS275 on a duplicated continuous input, which could be exceptional. At each partition the one-sided price at $X$ bounds the change by $E_0 e+\sqrt{2h B}$ by Cauchy, $B=E_0\sum c_i^2$. Consequently
$$
                     E_0 e+\sqrt{2h B}\ge 2 c V .                    \tag{4}
$$
With one initial input per replica and $E_0 e=o(V)$ this forces $B\gtrsim V^2$, defeating both $B=o(sV/\beta)$ and $uB=o(V)$ at $u=m^{-9/2}$ for this signed score. More generally the respective sufficient budgets are excluded when $h=O(\beta V/s)$ or $h=O(uV)$. This does not bound $J_m$ from below. The coupling is used only to test the sensitivity inequality.

## 5. Checks, sources and decision

For independent fair inputs the one-field mean can have zero sensitivity even if the four-field score retains a variance signal. For example, take independent pairs, each given by one fair sign and its negative, and leave those pairs unchanged. Their one-field sum vanishes identically. Coupling the third field to the first and the fourth to the second gives expected signed score four per pair. A hidden slow sign of amplitude $\epsilon$ has squared overlap of order $\epsilon^2$, so (3) alone gives no uniform exclusion as the amplitude tends to zero. In physical time, stationary products of signs with rates $1/l$, $l\ge1$, have the constant as unique invariant on the closure of finite words and no positive edge. A single rate one has a positive edge. In the finite checks the corresponding rates are $\log(1+1/l)$, again decreasing to zero. Either can accompany the same observed covariance with the slow factors omitted. These are controls outside Wilson theory. The exact finite script tests a positive nearest-neighbor law, polynomial locality and its failure one step beyond separation, the signed comparison and the two distinct spectral behaviors.

Read David Gosset and Yichen Huang, [Correlation Length versus Gap in Frustration-Free Systems, p. 3, (10)–(14)](https://arxiv.org/pdf/1509.06360#page=3), where a low degree polynomial in a positive product preserves the distant pairing. Rintaro Masaoka, Tomohiro Soejima and Haruki Watanabe, [Rigorous lower bound on dynamical exponents in gapless frustration-free systems, v3, (37)–(41), (115)–(121), Appendix B.1](https://arxiv.org/html/2406.06415v3), use local detailed balance for the generator and a gap-dependent Chebyshev multiplier. Here a Fejér polynomial controls the sum of losses on the actual ordered list without a gap premise. The telescoping step is related to [GE272 §4](match272.md). Default-branch and open-PR searches for Masaoka, Gosset Huang, Wilson detectability lemma and diffusive heat bath Wilson gave no hits. Compared WM275 §3 and WS275 §§1–2. No outside theorem or numerical trajectory is used.

**Decision.** Retire short local sweeps with a shared start for the WM275 uniform width and for the indicated signed four-copy sensitivity bound. Keep the signed single-field sum, many-input initial samplers and genuinely nonlocal redraws open. At the same sizes one can test the single-field sum after sweeps on a start tilted by a spatially coherent reading, keeping the actual law of all tapes. No lower on that sum follows from (4). The total interacting identification, unselected simplicity and physical gap remain open.

## 6. An exponential bound on the original pairings

In §1 one can retain $g$ itself and get an exponential error. Write $k=\min(n,\lceil d/b\rceil-1)$ and $R_*=\prod_{j=0}^k(n-j)/(n+j+1)$. Then
$$
 |\langle (K-I)f,g\rangle|
 \le \sqrt{R_*/(1-R_*)}\,\|f\|_2\|g\|_2,\qquad
 R_*\le\exp[-(k+1)^2/(n+1/2)].                                         \tag{5}
$$
This also holds for arbitrary positive self-adjoint contractions that enlarge supports by at most $b$ and leave the pairing of marks farther apart than $b$ unchanged. For each list set $p(t)=\langle\prod_i[P_i+t(I-P_i)]f,g\rangle=\sum_{r=0}^n a_r t^r$ with factors in actual operator order, extending the pairing linearly in its first entry. On $|t|=1$ the factors are contractions, hence $\sum|a_r|^2\le\|f\|^2\|g\|^2$. Expanding about $t=1$, every term with $1$ through $k$ differences vanishes by §1, even with all other layers omitted. Thus $\sum a_r Q(r)=p(1)Q(0)$ for polynomials $Q$ through degree $k$. If $Q(0)=1$, Cauchy bounds $|p(1)-p(0)|$ by the product of norms times $(\sum_{r=1}^n Q(r)^2)^{1/2}$.

On $0,\ldots,n$ with counting measure use $J_l(r)=\Delta^l[\binom rl \binom{r-n-1}l]$, $\Delta h(r)=h(r+1)-h(r)$, polynomial binomials. At zero $J_l(0)=(-1)^l\binom nl$. Summation by parts $l$ times gives orthogonality to all lower degrees since the bracket vanishes at $0,\ldots,l-1$ and $n+1,\ldots,n+l$. The leading coefficient is $\binom{2l}l/l!$, so the same summation against $J_l$ gives $\|J_l\|^2=\binom{2l}l\sum_{r=0}^n \binom rl\binom{n+l-r}l=\binom{2l}l\binom{n+l+1}{2l+1}$ by counting the middle element. The projection of the point indicator at zero onto degrees at most $k$ has both value at zero and squared norm $\sum_{l=0}^k J_l(0)^2/\|J_l\|^2=1-R_*$, by telescoping the successive differences of the prefix products. Divide that projection by $1-R_*$ to obtain $Q$. Finally each product factor is $(1-u)/(1+u)\le e^{-2u}$ for $u=(j+1/2)/(n+1/2)$. Average over lists. By taking the supremum over all unit $g$ on any exterior record at distance $d$, (5) bounds $\|E_W[(K-I)f\mid\text{exterior record}]\|_2$ by the same factor times $\|f\|_2$. With the odd $g$ of §3 this gives a lower on $\|K F_z-E_W[K F_z\mid R]\|_2$ even if the layers change the row. This does not directly estimate a postprocessing which projects the full starting field back onto just one display before pairing it with another field.

Compared Edward Lockhart's [discrete Rodrigues calculation, lines 351–526](https://github.com/cslib-community/cslib-frontier/blob/57deffba5aa1438aa6968467c097315681bf5033/CslibFrontier/Foundations/Analysis/DiscreteChebyshev/GridsAndRodrigues.lean#L351-L526), with his grid count set to $n+1$ and degree $l<n+1$. No formal replay. Default-branch and open-PR searches for discrete Chebyshev Wilson, Gram polynomials and endpoint leverage returned no hits.
