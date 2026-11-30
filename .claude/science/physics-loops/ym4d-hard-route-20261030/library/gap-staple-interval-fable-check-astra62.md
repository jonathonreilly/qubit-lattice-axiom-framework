## Repo search

Row 1946. Codex research check of Claude Fable's row 1944 at `da1c1c639`, on the requested Astra 6.2 xhigh runner. This report grants no status.

- The lead's 8 November digest covered main and PRs 10114, 10133, 10134 and 10141. It concerned earlier RG questions. Its closest soft-route hit, PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149, gives a one-step plaquette witness. `MASS_GAP_TARGET.md` 79–109 leaves a uniform infrared estimate open. I checked both. The target-specific prior file is absent. I found no owner of this check in `open-registry.md`.
- Main at `8b11ae2bb`, `research/mass-gap/library/gap-crux-restate.md` §§3.1, 3.4, supplies the thermal-sum comparison and its propagation. Row 1941 supplies (8)–(12). Row 1943 already checks the Wilson fold, the point where the circle slope exceeds one, and the narrow-well comparison. Row 720 and its Z3 check supply the arbitrary-side estimate. I use those results with their original hypotheses.
- Rows 839/849, 1013 and 1072 already use a flat three-dimensional spin layer and the infrared bound. The even-torus proof by bond reflection is also on main in the 24 September vacancy-law note, Theorem T2 (Claude Opus, following Fröhlich, Simon and Spencer). It applies here with all sites occupied and four components. Those hits supply inputs. They do not compare the ordinary cubic spin pressures in (4.2). [Main, Theorem T2](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb/docs/ADMISSIBILITY_RULE_RECORDS_THAT_MOVE_WITH_VACANCIES_THE_INFRARED_STIFFNESS_IS_SET_BY_THE_BINDING_SCALE_LONG_RANGE_ORDER_ABOVE_THE_NEUTRAL_SCALE_AND_NO_FULL_BOUND_AT_IT_BOUNDED_THEOREM_NOTE_2026-09-24.md)
- I checked the outline index, including its obligation rows, and the CA-I 4.12–4.19 index for the staple, spin, fold and pressure statements. Outline 26947–26965, 26987–27001 gives a stability bound and a reflected trace bound. Outline 31871–31882 and CA-I 2697–2713 give the limit of the mass-gap claim. None supplies the signed upper bound here. Credit Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, at `31a47c543775`.

Line numbers below refer to [row 1944](gap-staple-interval-fable.md). The spin cutoff in §4.2 is $B=1/7$. The Wilson cutoff in §5 is the different number $b_*$ from row 1854.

## 1. The spin test, §4.2

**SPIN(i), (ii) and the Wilson identities in §§2–3 — HOLDS (53–116, 149–163, 186–192).** On the spin torus of side $n\ge3$, the six neighbours are distinct. Conditioning one site gives the tilted uniform law on $S^3$ with field $sS_x$. Each undirected bond has two ends. Thus $p'_s(n)=\tfrac12\mathbb E h_s(R)$. In the Wilson model each of the six plaquettes per site has four links and there are four links per site. This gives $p'_s(n)=-6+\mathbb E h_s(R)$. Integration of $h'_s(r)\mathbf1_{R>r}$ and then of the pressure derivative gives (9S) with $N^3/2$, and (9) with $N^4$. Both start at zero defect.

The slopes are identical. For $x=sr$, put $g=x(1-A)$, where $A$ is the mean tilted coordinate. The sphere integration by parts gives $g'=3-2g+(g^2-2g)/x$ for $x>0$. At a first hit of $3/2$ the derivative would be negative. At a first zero of $g'$, its derivative would be $g(2-g)/x^2>0$. Since $g(0)=0$, $g'(0)=1$, and $A<1$, neither event can occur. Also $(xA)'=A+x\operatorname{Var}_x(t)>0$ for $x>0$. This proves $0<h'_s(r)=1-g'(sr)<1$ there. The slope is zero at $sr=0$.

**SPIN(iii), fold — HOLDS (165–166, 194–200).** Here is a finite comparison which also covers the discontinuous tail test. When one neighbour changes, the log tilt changes by a function of oscillation at most $4s$. The likelihood ratio has maximum to minimum ratio at most $e^{4s}$. For a likelihood ratio in $[m,M]$ of mean one, the chord bound for $(u-1)_+$ gives TV at most $(M-1)(1-m)/(M-m)$. Maximizing at fixed $M/m$ gives $(\sqrt{M/m}-1)/(\sqrt{M/m}+1)$. Thus one neighbour costs at most $\tanh s\le s$. Telescoping over neighbours gives row sum at most $\theta=6/7$.

Place the same box $[-a,a]^3$, $a=\lfloor(N-3)/2\rfloor$, in each torus. Its nearest exterior sites fit without identifications affecting its bonds. Condition on the exterior in each torus. Couple the two interior Gibbs laws by visiting every site in a fixed order. At each visit maximally couple the two conditional draws. Each marginal stays at its Gibbs law. Let $d(x)$ be the distance to the exterior. After $m$ complete sweeps the disagreement probability at $x$ is at most $\theta^{\min(m,d(x))}$. For the induction, each neighbour at a visit has distance at least $d(x)-1$ and has either the old bound or the improved one. Sum its disagreement probability times the one-neighbour cost. Exterior discrepancies cost at most one. The initial bound is one.

For $a\ge1$ the six spins in $R$ all have distance at least $a$. After $a$ sweeps their joint mismatch costs at most $6\theta^a$, for every exterior pair. Average the exteriors. Every tail difference is bounded by this cost, uniformly for $0\le r\le6$, $0\le s\le B$ and $q\ge2$. The left side of (iii) is at most $36 B N^3\theta^a\to0$. The calculation concerns the spin model only.

The same comparison of the *integrated* tails extends to the Wilson endpoint $b_*<2/3$ if an argument needs the endpoints to agree. Use the existing chord estimate in [V1, DC and INF](gap-vmf-lip.md). Changing one neighbour costs at most $s/4$ times its chord distance. The test $\psi(R)$ has sum of coordinate Lipschitz constants at most six for every 1-Lipschitz $\psi$. Fold each period in turn. Only the two end layers can have the wrong site kernel. DC bounds the mean difference in each fold by $12(3b_*/2)^d/(1-3b_*/2)$, where the support is at distance $d\ge\lfloor N/2\rfloor-2$ from those layers. Take $\psi(r)=\int_0^r\operatorname{sign}(H_{N,s}(u)-H_{qN,s}(u))\,du$ in the sum of the three fold estimates. Its mean difference is the absolute tail integral. This uses the earlier comparison as an input.

**SPIN(iv), infrared input — HOLDS (265–280).** Let $V=M^3$, $M=2N$, $p=2\pi k/M$, $G(x)=\langle\sigma_0\cdot\sigma_x\rangle$, and $\widehat G(p)=\sum_x e^{ip\cdot x}G(x)$. With the probability measure on the unit sphere, no field, and weight $\exp(\beta\sum_{\langle xy\rangle}\sigma_x\cdot\sigma_y)$, count each unordered nearest-neighbour bond once. The finite-volume Fröhlich–Simon–Spencer inequality used here is

$$
 0\le \widehat G(p)=\frac1V\sum_{a=1}^4
  \left\langle\left|\sum_x e^{ip\cdot x}\sigma_x^a\right|^2\right\rangle
 \le \frac{4}{2\beta E(p)},\qquad
 E(p)=\sum_{i=1}^3(1-\cos p_i),\quad p\ne0 .
$$

FSS use $J=\beta>0$ and permit rectangular periodic lattices with a common one-site measure having all Gaussian moments. Uniform measure on $S^3$ meets this condition by compactness. On p. 81 their (2.1) gives the quadratic test bound by differentiation. The proof of Theorem 2.3 on p. 82 gives $\langle\sigma(h)\sigma(-\Delta h)\rangle\le\|h\|_2^2/J$, where $\sigma(h)=\sum_x h_x\cdot\sigma_x$. The printed right side of (2.3) retains an extra direction index. The identity $\sum_i\|A_i h\|^2=\|h\|^2$ on the mean-zero subspace in its proof fixes the factor, as does (3.4) on p. 85. One component therefore has numerator one, and summing gives four. Unit spin length gives $G(0)=1$. [Fröhlich, Simon and Spencer, *Infrared Bounds, Phase Transitions and Continuous Symmetry Breaking*, §2](https://math.caltech.edu/SimonPapers/65.pdf)

Here is the application of the repo proof of T2. Shift $\sigma_x$ to $\sigma_x-h_x e$ in the squared-gradient form of the action, for a real test $h$ and a unit component $e$. At zero shift this changes the original action only by a constant per bond. The crossing kernel $\exp(-\beta|u-v|^2/2)$ is positive definite on the shifted vectors in $\mathbb R^4$, by its norm factors and the tensor-power series for $\exp(\beta u\cdot v)$. Identical site measures and the two bond mirrors on each even period thus give the positive-form Schwarz inequality $Z(h)^2\le Z(h_+)Z(h_-)$, with either half copied. A maximizer exists modulo constants because the spins are bounded and the gradient penalty is coercive there. Choose a maximizer with the fewest unequal adjacent test values. Cutting through an unequal pair gives two maximizers whose mean count is the old count less the unequal cut bonds. This contradiction gives $Z(h)\le Z(0)$. Even periods suffice. The original $N$ can be odd.

Twice differentiating at zero along $h$ gives $\beta\langle(\sum\nabla h\,\nabla(\sigma\cdot e))^2\rangle\le\sum|\nabla h|^2$. The graph Laplacian has symbol $2E(p)$. Apply this to cosine and sine and add, including the case when the sine vanishes. This proves the displayed normalization and checks reflection positivity at the mirrors the argument needs. The use of the existing proof adds a fourth component at the final sum only.

Choose one representative per residue with $|k_i|\le M/2$. The shell $\|k\|_\infty=j$ has at most $24j^2+2$ sites even at the Nyquist face. From $\sin u\ge2u/\pi$ on $[0,\pi/2]$, $E(p)\ge8|k|^2/M^2$. Each shell therefore contributes at most $26M^2/8$ before division by $V$. Summing $M/2$ shells gives $J=V^{-1}\sum_{p\ne0}E(p)^{-1}\le13/8$. Subtracting the nonzero modes in Fourier inversion gives $\widehat G(0)/V\ge1-13/(4\beta)\ge3/4$.

**SPIN(iv), transfer and numerical constant — HOLDS (202–264, 282–284).** The layer transfer is a positive operator. Its interlayer kernel is a product of tensor Gram expansions. Multiplication on both sides by the within-layer half weight preserves positivity. The positive continuous kernel has finite diagonal integral, hence finite trace. Integration around the periodic time circle gives $\operatorname{Tr}T^a=Z(a;b,c)$. The decrease of the $\ell^a$ norm of its spectrum, applied one axis at a time, gives $d_q\ge d_2\ge0$. Doubling the axes gives three nonnegative brackets with weights $4,2,1$. The last, on the $(2N)^2$ layer, is $\log((1+s_N)^2/(1+s_{2N}))\ge\log(1+s_N)$, where $r_i=\lambda_i/\lambda_0$ and $s_t=\sum_{i>0}r_i^t$. Thus $8d_2\ge\log(1+s_N)$.

Write $s=s_N$. For $s<1$ the top slot is simple. Inversion of all spins commutes with $T$, so each spin component has zero diagonal element on that slot. In the two-insertion trace, split the indices into top/top, top/excited, excited/top and excited/excited. For each fixed row or column the sum of squared matrix elements over components and the other index is one, since $|\sigma|^2=1$. Apply $2|ab|\le |a|^2+|b|^2$ to the two insertions. In vacuum units the four contributions in absolute value are bounded by $0,r_1^t,r_1^{2N-t},s$, with $1\le t\le N$. The trace denominator is at least one in these units. For cyclic distance at least $N/2$, use $r_1^N\le s$ to obtain $|G|\le3\sqrt{s}$. Axis exchange extends this to any far coordinate. At most $N^3$ sites have all coordinates close. Their fraction is at most $1/8$, for either parity of $N$. If $3\sqrt{s}\le1$, the mean is therefore at most $(1+21\sqrt{s})/8$. Otherwise $\sqrt{s}>1/3$ already suffices. Together with the infrared lower bound this gives $s\ge25/441$, also true for $s\ge1$. It follows that for **every** $N\ge3$, integer $q\ge2$ and $\beta\ge13$,

$$
 d_q(N;\beta)\ge c_{\rm spin}:=\tfrac18\log(466/441)>17/2500 .
$$

For the strict comparison, $\log(1+x)\ge2x/(2+x)$ by integration or differentiation. At $x=25/441$ this gives $c_{\rm spin}\ge25/3628>17/2500$.

A shorter check uses one antipodal correlation. Since $0\le1-\cos(p\cdot x)\le2$, Fourier inversion gives $1-G(x)\le4J/\beta\le1/2$. Put $t=N$ in the trace estimate. Both mixed terms are now at most $s$, so $G(N,0,0)\le3s$ when $s<1$. Hence $s\ge1/6$ and $8d_2\ge\log(7/6)$. This uses the same infrared input and avoids the spatial counting step.

**After (4.2) — HOLDS WITH CORRECTION (173–184, 286–304).** Write $I^S$ for the spin integral with its $N^3/2$ factor. Parts (iii) and (iv) give

$$
 I^S_{[B,\beta]}=d_q(N;\beta)-d_q(N;B)
       \ge c_{\rm spin}-\epsilon_N^S,\qquad
 0\le\epsilon_N^S=\sup_{q\ge2}d_q(N;B)\longrightarrow0 .
$$

Thus the fixed lower floor on the **whole** interval holds at every size. The obstruction on the **remaining** interval holds uniformly for all sufficiently large sizes, including every sequence $N\to\infty$, $\beta\ge13$. The claim of a positive lower bound on the remaining interval at every size is a **GAP** at line 173. The fold leaves the finitely many early values uncontrolled. In the convention without the factor $1/2$, double the signed integral. Also $4G_3$ is a sufficient infinite-volume ordering threshold from FSS. Neither its equality to the critical coupling nor the validity of (4.2) down to that threshold follows. Row 1072's [threshold check](gap-bridge-exercise-check-astra.md) makes the distinction.

**SLAB — HOLDS (299–304) for the stated conditioning.** In [row 1013, lines 220–226](gap-invent-selective-max.md), the timelike links $g_y$ between two fixed spatial slices have mixed plaquette half-traces $\tfrac12\operatorname{tr}(A_\mu(y)g_{y+\mu}A'_\mu(y)^{-1}g_y^{-1})$. With both slices fixed to identity, this is $g_y\cdot g_{y+\mu}$. Spatial plaquettes are constant for these variables. The six oriented staples of $g_y$ are exactly its six neighbours in this law. Use periodic spatial slices for (4.2). A single such layer, or the law of that layer after all spatial links are fixed flat, has this identification. The unconditional Wilson expectation still averages over the spatial links.

## 2. The circle slope, §4.1

**Bound 2 — HOLDS (127–140).** On $S^1$, integration of $(\sin\phi\,e^{x\cos\phi})'$ gives $x(1-\mathbb E\cos^2\phi)=A$. It follows that $(xA)'=x(1-A^2)=g(1+A)$ and $g'=1-2g+g^2/x$. Pairing the two signs of $\cos\phi$ gives $0<A<1$ at $x>0$. Hence $g<1$ through $x=1$. A first later hit of one would have $g'=-1+1/x<0$. Thus $0\le h'_s(r)<2$, including zero field. Row 1941 gives the strict failure of slope one at $x=2$ by the positive remainder in $7I_0(2)-10I_1(2)$. The bound 2 is sufficient. There is no claim of sharpness for 2.

**Group comparison — HOLDS WITH CORRECTION (121–125, 138–145).** The circle has the same layer-cake formula with its *own* $h_s$. Imposing $N^4\int J^{U(1)}\,ds\le c_b/2$ pays the threshold for that model. A Wilson SU(2) estimate on its own $J$ supplies no such estimate for the circle. Also an argument could require a Lipschitz constant at most one, for example to make a contraction. The claim that no argument can distinguish the groups using this constant exceeds the bound. The spin twin shares the actual function $h_s$. The circle shares the form of the calculation. The weak-coupling failure cited at lines 143–145 is a separate literature claim. The circle calculation does not establish it.

## 3. The Wilson interval, §§5.1–5.3

**Equality up to $o(1)$ — HOLDS (330–350).** Set $D_B=d_q(N;B)$, with $B=b_*$. For every $q\ge2$, $0\le D_B\le\epsilon_N\to0$ uniformly by row 1941 (1), (8), (9), (11). Then the exact threshold is

$$
 I_{[B,\beta]}\le c_b-D_B\quad\Longleftrightarrow\quad d_q(N;\beta)\le c_b .
$$

At the unshifted threshold $I\le c_b$ yields $d_q\le c_b+\epsilon_N$ on the **same** passing indices. A pass at $c_b$ on that pair needs slack, or a change to any fixed $b'\in(b,1)$ for all sufficiently late passes. A vanishing error permits equality of lower limits. Alone it cannot preserve an infinitely-often non-strict inequality at the boundary. The comparison here uses (2) of row 1941. The original CUB-SEED has a different threshold and enlargement condition. Row 1941 §2 supplies the passage with an allowed change of physical side.

**Sign claim — FAILS as an inference (352–354).** The lower bound $I_{[B,s]}\ge-\epsilon_N$ holds for every $s\ge B$. It bounds a primitive, and allows a negative derivative before a positive derivative. For example the nonnegative curve $d(B+t)=\eta(1-t+t^2)$, $0\le t\le1$, $0<\eta\le\epsilon_N$, obeys both bounds and its derivative changes from negative to positive. This tests the inference. No sign change for the actual Wilson law is needed or established.

**Precision through (10) — HOLDS WITH CORRECTION (356–379).** Put $T_j=\beta_{K_j}-B>0$, $\overline J_j=T_j^{-1}\int_B^{\beta_{K_j}}J_q\,ds$. A pass of (10) requires

$$
 \overline J_j\le
 \frac{c_b-N_j^4\int_0^B J_q\,ds}{N_j^4T_j}
 \le\frac{c_b}{N_j^4T_j}.
$$

The difference in the first numerator is the remaining budget for this interval. The release gives $T_j/K_j\to 11\log L/(3\pi^2)$ for the fixed witnesses. The required order for this average is therefore $n_0^{-4}L^{-4K_j}/K_j$. A constant upper bound on the distance between the laws, even exponentially small in fixed $n_0$, cannot certify the budget by itself.

The lower bound in row 1941 (12) is for $q=2$, eventually along the specified witnesses, with $c>0$ the lower limit bound in (3). For any $q_j\ge2$, use $d_{q_j}\ge d_2$ at the final coupling and the *uniform* early bound. Eventually $d_{q_j}(N_j;\beta_{K_j})-d_{q_j}(N_j;B)\ge c/2$. Since $0\le h_s'\le1$ and $0\le r\le6$, this gives both

$$
 \sup_{s,r}(H_{N_j,s}-H_{q_jN_j,s})\ge\frac{c}{12N_j^4T_j},
 \qquad \overline J_j\ge\frac{c}{2N_j^4T_j}.
$$

Thus the order matches from both sides **for the averaged one-sided cost on a subsequence passing (10)**. The supremum has only a lower bound. Neither (9) nor a passing signed seed forces a pointwise or total-variation upper bound of this order. Discarding negative differences in (10) can be costly. The interpretation in 5.2(c) in terms of relative change, a dimension-four operator and loss at each RG step is a **GAP** if used as a necessary scaling theorem. An additive bound on this one average gives none of those identifications.

**Replacing the weight by one — HOLDS WITH CORRECTION (381–391).** Write $\Delta H=H_{N,s}-H_{qN,s}$. The signed error is **minus** $N^4\int_0^6g'(sr)\Delta H(r)\,dr$. Since $g'\ge0$ and $\int_0^6g'(sr)\,dr=g(6s)/s\le3/(2s)$, the displayed absolute bound is correct. Its factor $1/(4s)$ is relative to the envelope $6N^4\|\Delta H\|_\infty$. Cancellations can make the actual mean difference or derivative zero. Dropping the weight in a proof still requires an integrated error budget.

## 4. WINDOW, §5.4

**Z3 and exponent (5.1) — HOLDS (395–405, 412–414).** Fix the old coupling $\beta_k$. Put $n=n_0L^k\ge3$, $H=n_0L^K\ge2n$, and $s=S(n;(2n)^3)$. Row 1941 (1) and Theorem D(b) give

$$
 5041s\le5041\{\exp(16d_{q'}(n;\beta_k))-1\}\le b<1 .
$$

In [row 720, lines 283–294](gap-phys-seed.md), the integer $j$ is fixed by $2^{j+1}n\le H<2^{j+2}n$. Its four doubling terms cost at most $30\cdot512$ times $(5041s)^{2^j}/5041$. The pressure telescope has weights summing to $1/15$. This gives $D(H)\le(1024/5041)b^{2^j}$ on that entire size interval, including $s=0$. At its left endpoint the coefficient is $128/5041$. These are the constants of [the earlier Z3 check, §6](gap-zd-astra.md).

Since $p_{\beta_k}(qH)\ge\inf_{v\ge3}p_{\beta_k}(v)$, $d_q(H;\beta_k)\le D(H)$ for every $q\ge2$. The strict upper end of the dyadic interval gives $2^j>H/(4n)=L^{K-k}/4$. Because $0<b<1$, replacing $2^j$ by this smaller exponent gives a valid upper bound. The exponent is $L^{K-k}/4$, with the division *outside* the power of $L$.

**Constants — HOLDS for $b=1/2$ (416–420).** At $L\ge68$,

$$
 \delta_L=\frac{1024}{5041}\,2^{-L/4}\le\frac1{128\cdot5041}
 =\frac1{645248},\qquad
 c_b=\tfrac1{16}\log(1+1/10082)\ge\frac1{161328}.
$$

Here $\log(1+x)\ge x/(1+x)$ and $3\cdot161328<645248$. This proves $\delta_L<c_b/3$. A version uniform in all $0<b<1$ **FAILS**. As $b\uparrow1$ the left side tends to $1024/5041$ for each fixed $L$, while $c_b/3<1/(48\cdot5041)$.

At $L=64$ put $x=1/10082$. The printed envelope gives $\delta_{64}=x/32$ and $c_b/2=\log(1+x)/32$. The excess is strictly positive. Integration of $t/(1+t)$ from zero to $x$ bounds it between $x^2/[64(1+x)]$ and $x^2/64$. For the “fifth digit”, multiplying by $10^{10}$ gives $30995<10^{10}\delta_{64}<30996$ and $30994<10^{10}c_b/2<30995$ by $x-x^2/2<\log(1+x)<x-x^2/2+x^3/3$. These are significant digits. At the actual dyadic side $64n=2^6n$, Z3 gives the much smaller $(128/5041)b^{32}$. Also the fixed-observable release requires sufficiently large **odd** $L$. The even values 64 and 68 check the arithmetic envelope. Only admissible values apply to that release. [Stage 0, fixed-observable theorem](../lean/gapchain/GapChain/Stage0.lean)

**(5.2) — HOLDS, with a scope correction to the reading (407–428).** Fix the tested $q$, let $d_-=d_q(N;\beta_{K-1})$, and write $I$ for the signed integral from $\beta_{K-1}$ to $\beta_K$. Exactly $d_q(N;\beta_K)=d_-+I$, with $0\le d_-\le\delta_L$ given the previous seed. Thus $I\le c_b-\delta_L$ suffices for a pass, and $I>c_b$ forces a failure for that $q$. In the intervening range the exact test is $I\le c_b-d_-$. A failure for one $q>2$ need not rule out another $q$. Both terms here use the same *new* lattice side $N$. The old coupling sees physical side $Ln_0$ at its calibrated endpoint.

If notation $I_{[a,b]}$ requires $a\le b$, assume that ordering or use the oriented integral. The witness states a slope limit and strict increase of cutoff *indices*. These facts alone give neither the sign of each adjacent coupling difference nor a physical interpolation between endpoints. For the integral starting at $B$, the discarded piece equals $d_- - d_q(N;B)\in[-\epsilon_N,\delta_L]$. The exact induction needs a base seed and a response bound at each step where it is used. Infinitely many passing cutoffs need not be consecutive. A response bound uniform in the steps remains open.

## 5. What the comparison rules out

**Spin corollary, dimensional remarks and §4.4 — HOLDS WITH CORRECTION (173–184, 289–304, 318–326).** SPIN rules out a dimension-independent argument that uses only the listed common features and tolerates the displayed change of normalization and the fold rate. Its floor exceeds every Wilson $c_b<1/(16\cdot5041)$. It leaves open arguments using the four-dimensional incidence pattern, identities between different links, conditioning probabilities, or dimension-dependent constants. A new assumption on the six-staple marginal is one possible input. The example does not establish its necessity as the only possible input.

In four spin dimensions the changes are eight neighbours, support $[0,8]$, derivative factor $N^4/2$, and doubling factor 16. The TV row-sum proof $8s<1$ misses $B=1/7$. The cited chord proof gives $8s/4<1$ there. The qualitative obstruction, even the same numerical floor, can be recovered. On the four-dimensional shell $j$ there are at most $64j^3+16j\le80j^3$ points. The preceding sine bound gives $J_4\le(5/4)(1+2/M)<2$ for $M=2N\ge6$. Hence $G(N,0,0,0)\ge1-4J_4/\beta\ge5/13$. The antipodal trace bound gives $s_N\ge5/39$. Now $16d_2\ge\log(44/39)>2\log(466/441)$ since $466/441<18/17$ and $(18/17)^2<44/39$. In two dimensions only the conditional identity and slope carry over by this proof. A statement about a two-point gap at fixed coupling does not give the prescribed calibrated pressure seed by itself.

The narrow-well obstruction lacks the scalar reduction. Row 1941 §5 gives two configurations with $R=0$ and different conditional energy responses, by a strict variance difference. This applies to the weight used for TWIN and K2-TWIN. In five Wilson dimensions the eight staples still give the same radial function. “Shares (9)” needs a coefficient change: there are ten plaquettes per site and eight per link, so $p'_s=-10+(5/4)\mathbb E h_s(R)$. The defect identity has $5N^5/4$ and support $[0,8]$. The proposed five-dimensional failure remains a guide.

**Short loops in §4.3 — FAILS for scalar Wilson loops (308–316).** Gauge transformations at the ends of a staple act by common left and right unit-quaternion multiplication. These maps preserve orientation on $\mathbb R^4$. Thus $\det(v_1,v_2,v_3,v_4)$ is gauge invariant. Four staples $1,i,j,k$ and their quaternion conjugates give opposite determinants, while all pairwise real traces agree.

This example also works for short scalar Wilson loops in the original lattice. Take period greater than six, set all transverse links and the test link to identity, and realize the chosen staples with their distinct parallel links, as in row 1941. Set the other links to identity. Compare with the configuration in which every such quaternion is conjugated. A closed walk of length at most six with at most two parallel steps uses at most two of the chosen quaternions. If it has more parallel steps, it has at least four, so at most two transverse steps. Its closed transverse projection then visits at most two columns. For any two quaternions one spatial rotation reverses both imaginary parts: rotate by $\pi$ about an axis normal to their span. It realizes simultaneous quaternion conjugation of this pair by an inner automorphism. Every real trace of every such walk therefore agrees across the two configurations. The determinant changes sign. For *untraced*, jointly based holonomies there is a different true statement: the relative products $v_i v_1^{-1}$ describe the tuple modulo common right multiplication, with one common conjugation still to quotient. The scalar $R$ needs only pair traces, since $R^2=6+2\sum_{i<j}v_i\cdot v_j$.

**Conditioning in §4.3 and §6.5 — HOLDS WITH CORRECTION.** SLAB obstructs uniform mixing of the full conditional spin system over a class that includes flat periodic slabs. At those pins it also tests a proposed direct bound on precisely the same signed $R$-tail integral: for a temporal link the conditional tails are the spin tails, so $N^4\int h'_s\Delta H=2N I^S$ on the same interval. Such a small upper budget fails along large sides. The Wilson identity for the derivative of the *unconditional* pressure averages over all links. Generic pins break its axis symmetry. A pin-uniform bound on a different conditional observable, on a compensated sum, or a bound averaged over pins is outside this counterexample. In particular, order in a vector spin field alone need not imply slow mixing of each invariant scalar.

**Failed attacks, §6 (430–470).**

1. **HOLDS WITH CORRECTION.** Trace positivity gives the stated Schwarz inequality for positive powers. The reverse estimate is near-unit purity of the normalized $T^N$, hence concentration of its trace on one eigenvalue. This is a seed-type condition on that rectangle. The spin trace on the $(2N)^2$ layer fails any sufficiently tight uniform version. Exact equivalence of a general one-rectangle test to the calibrated cubic seed would require a transport argument.
2. **HOLDS WITH CORRECTION.** The two sets of crossing plaquettes give a linear one-link field $S(t)$. Its conditional response is $A(|S(t)|)\,S(t)\cdot S'(t)/|S(t)|$ away from zero, with value zero at zero. This needs the direction of the change as well as the field length. The claimed absence of smallness *at any single* $t$ **FAILS** for the total signed derivative. In the specified block gluing, at $t=0$ a big crossing plaquette has an unpaired link end for the small-torus gauge groups. At $t=s$ a small wrapping plaquette has an unpaired end for the big-torus group. In either case a centre flip at that vertex gives mean zero. The matching-system plaquettes have strictly positive mean for $s>0$: the derivative of their homogeneous log partition function starts at zero and its second derivative is the positive variance of their nonconstant sum. Thus the derivative of the interpolated log partition function is negative at zero and positive at $s$. Continuity gives a zero between them. This yields no upper bound on the integral.
3. **GAP** for the cutoff-uniform rate or the simple sheet identification on periodic boxes. With only $(0,1)$ plaquettes active, the planes decouple. The character ratio for one fundamental plaquette can approach one as $\beta_K$ grows (the fundamental ratio is $A(\beta_K)\to1$). A flat periodic plane can also have two nontrivial commuting cycle holonomies. The free-boundary sheet identification in [row 1053, Lemma FACE-LIM](gap-wall-vectors-max.md) needs these sectors included on a torus. The attempted path supplies no crossover bound.
4. **HOLDS WITH CORRECTION.** Where $0<d<1$, the proposed differential inequality gives $-\log d(s)\ge[-\log d(B)]e^{-\kappa(s-B)}$. With an exponential initial size bound this supplies the stated exponential length scale. To pay at a fixed physical size by that estimate one needs an upper bound on $\kappa\beta_K-K\log L$, including its offset. A leading slope limit gives no bounded offset. The comparison is a sufficient route under its extra inputs. No converse from a seed to the differential inequality is shown.
5. **HOLDS WITH CORRECTION.** The flat-slab obstruction has the scope above. Neither typical conditioning nor a loss-free estimate at *every* scale is shown necessary for all methods. The proposed scale-by-scale coupling has no proved final error estimate.

**§§7–8, summary and RESULT (472–565) — HOLDS WITH CORRECTION.** The whole spin defect has the all-size lower bound. The remaining spin interval has the uniform large-size obstruction. For the Wilson theory, the old integral costs $o(1)$, the one-sided cost has the precision stated above on passing cutoffs, and WINDOW gives two tests conditional on a previous seed. None supplies a Wilson pass. The suggestions in §7 are possible routes. The §8 floating-point run was skipped. All checks here are written inequalities with hand arithmetic. No new Lean computation or trusted evaluator enters the argument.

VERDICT: HOLDS WITH CORRECTION. SPIN's full defect floor holds at every stated size. The remaining spin interval has a proved floor for sufficiently large sizes. The circle bound and conditional WINDOW tests hold. The short scalar-loop characterization fails. The calibrated Wilson window bound and seed remain open.
