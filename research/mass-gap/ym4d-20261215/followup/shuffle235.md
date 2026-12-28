# SP235. An erased assignment between full Wilson rows

28 December 2026 UTC. Working argument extending [RC214 §5](copies214.md) and [RE216](rare216.md). A fixed number of complete rows defeats the proposed contraction on Wilson itself. With more copies the assignment controls the centered heat with relative error uniform through arbitrarily late times.

## 1. Two lists

Use isotropic four-dimensional pure SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per face. Take stationary time first on periodic spatial side $s\ge6$ even, $\beta>0$. Keep both spatial half weights and integrated time links in $T$. Write $\lambda,\psi$ for its Perron value and positive unit Perron vector, $P$ for the Markov transfer, $\pi=\psi^2 dx$ for the row law. At stride $b\ge1$ put
$$
 K(x,y)=T^b(x,y)/(\lambda^b\psi(x)\psi(y)),\quad
 q_b=\|P^b|_{\mathbf1^\perp}\|,\quad
 \tau_b=\iint(K-1)^2d\pi^2=\operatorname{Tr}P^{2b}-1.
$$
Take $N\ge2$ independent stationary pairs and uniformly permute their final labels. For displayed rows $X_i,Y_j$ and true assignment $\sigma$ let $A_{ij}=\Pr(\sigma(i)=j\mid X,Y)$. The posterior weights are proportional to $\prod_i T^b(X_i,Y_{\sigma(i)})$. All endpoint and Perron factors cancel once per label. The normalizer is the permanent. Intermediate shapes are integrated out. For $\Pi_N$ the matrix of entries $1/N$,
$$
              h_b=E\|A-\Pi_N\|_F^2=E\sum_i A_{i,\sigma(i)}-1 .        \tag{1}
$$
This is the expected number of coincidences of two conditionally independent assignments minus one.

## 2. Failure at fixed copy count

Use the finite diagonal input [QR129i (1)](rigidity129i.md) as in (L4) below. At fixed $b,\beta,N$,
$$
 \lim_{s\to\infty}h_b=N-1,\qquad
  \|A-\Pi_N\|_{\rm op}\to1\quad\text{in probability}.                  \tag{2}
$$
If the inputs apply to just one subsequence use it throughout. This covers $b=m$ and arbitrarily large finite $N_m$ at each inverse spacing $m$ before taking the spatial limit. Neither spectral behavior is assumed.


Let $F$ be half the difference of a spatial $12$ plaquette half trace and its translate one step along direction 3. It is gauge invariant, $|F|\le1$ and $\int F^2 dx_\Lambda>0$ on its eight links $\Lambda$. In one stationary history use a $[0,1]$ gauge-invariant cylinder $G$ at times $\ge b+1$, $g=E[G\mid X_b]$, writing $X_t$ here for the row at time $t$. Let $\Theta$ reflect about $b/2$. With $0<c_\beta\le1$ independent of $G,b,s$,
$$
 \begin{split}
 \langle Fg,P(Fg)\rangle_\pi&\ge c_\beta\langle g,Pg\rangle_\pi,\\
 E[(\Theta G)F(X_0)F(X_b)G]&\ge c_\beta^b
             (E[(\Theta G)G])^b/(E G^2)^{b-1}\quad(EG>0).
 \end{split}                                                        \tag{3}
$$
Indeed the temporal integral in either pairing is an average of end gauge rotations invisible to these invariant readings. After multiplication by $\lambda$ use the product of kernels
$C(u,v)=\exp[-\beta(1-\operatorname{Tr}(uv^{-1})/2)]$
between the functions $a F$ or $a$, where $a=W\psi g$, $W$ the spatial half weight. On the local links
$C^{\otimes\Lambda}\ge c'_\beta |F\rangle\langle F|$
in Haar operator order. Expand $C=e^{-\beta}\sum_{d\ge0}\beta^d (u\cdot v)^d/d!$ in quaternion coordinates. Every power is a positive Gram kernel. Keep the finitely many monomials in $F$ with their positive kernel coefficients and use Cauchy.

At fixed other links, $a$ varies by a factor at most $e^{C_0\beta}$ on $\Lambda$, or vanishes identically. Indeed $\psi g$ is the first crossing applied to $\psi$ times a nonnegative continuation at time $b+1$, divided by $\lambda$. Changing eight links at its starting end touches only boundedly many plaquettes, also including $W$. Thus
$\int F^2 a\,dx_\Lambda\ge e^{-C_0\beta}\int F^2 dx_\Lambda\int a\,dx_\Lambda$.
Use the operator lower on the local links tensored with the positive semidefinite remaining kernel. Then apply these pointwise bounds at both ends against that nonnegative kernel. For the comparison without $F$ use $C\le1$ on local links. For instance $c_\beta=\beta^4e^{-168\beta}/2048$ suffices. Each real quaternion product of four links has 64 unit monomials since three coordinate choices fix the last. The coefficient norm squared of the difference divided by two is 32, the common kernel coefficient at these degrees is $e^{-8\beta}\beta^4$, and $\int F^2 dx_\Lambda=1/8$. The variation bill for $a$ is at most $80\beta$ from four spatial faces and one forward temporal face per changed link. This proves the first line. The second left side is $\langle Fg,P^b(Fg)\rangle$ by reflection and the row Markov property. Apply spectral Jensen using $\|Fg\|^2\le EG^2$, the first line and $\langle g,Pg\rangle\ge\langle g,P^b g\rangle=E[(\Theta G)G]$.

[The finite line argument below](#appendix-a-finite-line-recovers-the-planted-assignment) applies (3) with the same translated test at all centers. By (L3), the optimal posterior rule recovers the permutation with vanishing error even at $N=o(\log\log s)$ for fixed $\beta,b$. Thus the maximum posterior probability tends to one in mean, as does its square. The two assignments of (1) agree with probability tending to one. This proves (2), and $h_b/(N-1)\to1$ also for the growing counts since every centered singular value is at most one. This obstruction concerns whole rows. It leaves the separate link lists of RC214 open.


## 3. What survives a growing number of copies

If $M\ge2$ and $1/M\le K\le M$, then
$$
 \frac{(N-1)^2}{N(N-1+M)}\tau_b\le h_b\le(1+C M^2/N)\tau_b
                      \qquad(N\ge C M^2\log(2M)).                    \tag{4}
$$
The lower holds at every $N$. For $C_{ij}=K(X_i,Y_j)-1$,
$E\langle A-\Pi_N,C\rangle_F=(N-1)\tau_b$ by conditioning on the displayed data, since true pairs have mean score $\tau_b$ and all other pairs have mean zero. Also $E\|C\|_F^2\le N(N-1+M)\tau_b$. Use Cauchy. The upper is (O1) below. A direct swap of two matched pairs would use a ratio of four kernels. Deleting one endpoint first and restoring it by a second swap pays for the random divisor without an additive error near the vacuum.

Use [RE216 (1)](rare216.md) with all its inputs. At large $\beta$, integer $m\ge32\lceil\sqrt\beta\rceil$, $s\ge4m$, the same choice
$$
 M=\max\{2,\exp[C_\epsilon s^3(\beta^{-1/2+\epsilon}+\beta^{3/2}/m)]\}
$$
works for **every** $b\ge m$ at $0<\epsilon<1/2$. Thus $N=\lceil C M^2(\log(2M)+1/\eta)\rceil$ suffices for relative heat tolerance $\eta\in(0,1/4)$ at every such wait. At $\beta_m\asymp\log m$ the log count divided by $s^3$ tends to zero for fixed $\eta$ through spatial growth then refinement. The full count may still be enormous. On $2b/m\sim C_*\log(s/m)$ the condition of [GA30.5](activation30.md#limits-and-discrimination) transfers to $\log(1+h_b)$ up to bounded error. That condition needs its separate matching and zero-sector inputs.

There is a direct loss experiment without subtracting two measured heats. Keep each assignment fixed while continuing each displayed final row independently by the true Markov law for $m$ steps. Call the extended posterior using **only** the first and last lists $A'$. Then
$$
 E\|A-A'\|_F^2=h_b-h_{b+m}.                                         \tag{5}
$$
Indeed given the first two lists the final one is independent of the assignment, so $A'$ is the conditional mean of $A$ given the retained lists. For $h_b>0$, (4) gives
$$
 1-\frac{E\|A-A'\|_F^2}{h_b}
     \le\frac{1+\eta}{1-\eta}\,q_m^2 \qquad (b\ge m).
$$
Conversely a lower $\delta h_b$ on (5) with any fixed $\delta>0$ at all sufficiently late strides gives $q_m^2\le1-\delta$. Iterate at each fixed cylinder with the same $N$ and use $\tau_b\ge q_1^{2b}$ and (4). In fact the converse holds even with $N=2$ by the lower alone. Hence the large-list test discriminates at physical stride uniformly in the wait, up to arbitrarily small relative slack. If $q_m^2\le1-\delta$, the full transfer has $\|P^{w+m}f\|^2\le(1-\delta)\|P^w f\|^2$ for every centered input and every $w$. A uniform estimate along the required volumes and refinement would pass on a common total strongly continuous match by fixed-time Grams and density. It would imply a simple vacuum and lower edge at least $-\log(1-\delta)/2$ in these units. Neither the estimate nor that identification is proved.

At any fixed finite cylinder the very late limit is exact for **any fixed $N\ge2$**,
$$
              h_b/\tau_b\longrightarrow1,\qquad
              h_{b+m}/h_b\longrightarrow q_m^2 .                    \tag{6}
$$
For the nontrivial case, $K\to1$ uniformly by smoothing both ends with the bounded one-step kernel and using the compact Perron gap at fixed parameters. Relative to two independent iid lists the displayed density is $1+O_N(\|K-1\|_\infty)$ by averaging products over permutations. Taylor expansion of the posterior gives
$$
 A-\Pi_N=(I-\Pi_N)C(I-\Pi_N)/(N-1)
                  +O_N(\|K-1\|_\infty\|C\|_F)
$$
in Frobenius norm. Differentiate under the uniform permutation using the conditional mean of the score sum given one matched entry, minus its unrestricted mean, divided by $N$. The remainder follows by bounded second derivatives near the all-ones table. Under the reference law the entries of $C$ are pairwise uncorrelated by the two marginal conditions and have variance $\tau_b$. The leading square therefore has expectation $\tau_b$. The spectral theorem on the centered trace gives the last ratio. In particular the fixed-copy and spatial limits in (2) cannot be interchanged with this late test.


## 4. Price, controls and decision

The bounded read $Z=\|A-\Pi_N\|_F^2$ has $0\le Z\le N-1$ and variance at most $(N-1)h_b$. Given $h_b\ge h_0>0$, $\lceil(N-1)/(\epsilon^2\zeta h_0)\rceil$ independent batches suffice for relative error $\epsilon$ at failure probability $\zeta$ by Chebyshev. For (5) use $4(N-1)$ as the range bound, the same mean upper $h_b$ and target absolute tolerance $\epsilon h_b$. Each batch needs $N$ independent stationary passages, with independent continuations for (5) and the **same** permutation of the two later lists. Exact integrated entries and permanents are assumed. A draw of two independent assignments has a noisier coincidence statistic. These prices do not cover obtaining the stationary law, exact integration, searching for a late enough stride or pricing a disappearing $h_0$.

For a fair binary chain with correlation $r$ at the first stride, both unordered pairs of rows show opposite signs with probability $(1+r^2)/4$ at $N=2$. Only then does the posterior transmit a label, with strength $2r/(1+r^2)$. Thus $h_b=r^2/(1+r^2)$. In the very late test with stride $m$ the surviving ratio tends to $e^{-2g}$ for physical rate $g>0$. A massless mode with rate $2\pi/L_{\rm phys}$ violates the uniform loss as $L_{\rm phys}\to\infty$. A reversible bit of arbitrary mass $p>0$ and nonconstant eigenvalue $e^{-1/(m L_{\rm phys}^2)}$ per step also violates it by (6), independently of how fast $p$ shrinks. A static bit retains its label forever and has no drop. Independent gapped signs with fixed one-stride correlation $0<r<1$ already allow recovery of every pairing at fixed $N$ by matching empirical correlations over many coordinates, by the law of large numbers. So recovery in (2) cannot decide the edge. The actual free massless oscillator heat of GA30 also fails the logarithmic test, which (4) preserves whenever the finite density comparison applies. No bounded density for the continuous oscillator is presumed.

[Finite checks](shuffle235.py) use exact rational weights for (1), (4)'s lower and (5) and count the local quaternion coefficients. On the one-site Wilson torus at $\exp\beta=2$ they use central spatial triples, for which the temporal integration drops out. Row and column scalings cancel and replacing permutations by separate row normalizations fails. That example tests only the crossing, outside the size range of (3).

**Decision.** Retire whole-row assignment contraction in the regime of (L3). Spatial information alone recovers all labels, even when each end is kept anonymous and every intermediate shape is summed out. At the larger width (4) test the posterior loss (5) on the same $N$ for all $b\ge m$, especially with $h_b\ll1$. At small width use the late test only with volume-dependent waits. The two limits in (2) and (6) permit different behavior. Neither transfer of labels nor a calibration by packet counts bounds the late ratio. Keep the distinct unselected AP233 vacuum cut and UV235 totality test. No proof of a uniform lower on (5), physical gap or total matching.

## 5. Source comparisons

Compared GA30, RC214, RE216, MT200, QR129i, AP233 and AT234 on the branch starting at 015ff497, including the recovered [CR59](critic59.md) and [MA59](match59.md). Main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR searches for Wilson shuffled permutation posterior, Wilson shared assignment and Yang Mills matching permutation gave no corresponding estimate in the displayed material. Ruiqi Wang and Jingtong Hu, [Shared information governs multi-view planted matching](https://arxiv.org/abs/2611.32892), Gaussian exchange comparison, [PDF p. 41](https://borowiecki.dev/pdf/2611.32892#page=41), compare a true assignment to a transposition with a uniform permutation prior. Here the posterior swap after deleting one row needs neither Gaussian coordinates nor a product law within a row. There is no import of a recovery threshold.

Reused [the OpenAI record](reading-openai.md) and read the [original TeX tree at d8a83e9](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) in the respective build directories. Euclidean intro.tex 58–123 prices a common triangle index differently from independent edge indices and displays the direct-sum failure of paired cut ranks. Arithmetic main.tex 430–510 deletes inconsistent labels to expose identity blocks, then separates squared norm and divisible errors by expanding a minor. Adelic main.tex 410–460 subtracts a product inequality to price the sum of expected local gaps. Simultaneous main.tex 940–1018 uses different estimates at opposite off-diagonal entries, taking a copy limit before each coefficient reduction. Dedekind main.tex 6064–6150 takes a minimizing clause after lowering and a maximizing facet before lowering, with uniform errors before a supremum and one common characteristic-zero sector. Here the same permutation is retained through (5), (O3) controls the missing index and a different swap prices the normalization in (O4) before squaring. The comparisons keep the true coincidences even at vanishing total heat. No divisibility, arithmetic height or product formula is available for this law.

Separately read [Levent Alpöge's original outline](https://alpo.ge/remark.pdf) p. 3 note 4 and p. 4 items 8–10, 12, 14–16. Iterated theta lifts at square-root depth, multiplicity, normalization, divisibility, the common Bessel period and averaging over integral structures are separate steps. The [December source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's check](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern the separate Alpöge–Anonymous–Claude release. Following [the saved record](reading-alpoge.md), read the [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M62381 lines 36–115 on ceiling, admissible prime range and displacement, M98999 lines 40–119 on bounding a positive tail and a shifted argument separately, and M71675 lines 42–85 on simultaneous arithmetic and metric constraints. In (O2)–(O5) restoring the omitted row requires two separate tail estimates, each retaining a factor of the centered variance. Multiplicity in (1) costs $N$ independent passages at one common stride. No arithmetic theorem, archive equivalence or Lean replay is used. Same-family derivation and adversarial review only.

## Appendix. A finite line recovers the planted assignment

Fix $0<\beta<\infty$. Use the ordinary isotropic SU(2) Wilson law with probability Haar and action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, stationary time on a periodic spatial cube of side $s$. Let $t=e_0$, $u=e_3$, $f$ the spatial $12$ plaquette half trace at the origin, and $F=(f-\tau_u f)/2$. Write $F_i=\tau_{it}F$. For integer $b\ge1$ take the two actual rows at times $0,b$.

Use (3) of the main argument, with $\Theta$ time reflection about $b/2$, for all spatial translates of $F$. With $0<c_\beta\le1$ and $\delta=c_\beta^b$, the input is
$$
 E[(\Theta G) F_0 F_b G]\ge
       \delta\,\frac{(E[(\Theta G)G])^b}{(EG^2)^{b-1}}              \tag{L1}
$$
for local gauge-invariant $0\le G\le1$ supported after time $b+1$, $EG^2>0$. The denominator matters. We also use [QR129i (1)](rigidity129i.md) as specified below. No assumed gap, selected phase or convergence rate of an infinite-volume law is used.

For integer $L\ge 10(b+4)$ define
$$
 H=F_0F_b,\quad A=L^{-1}\sum_{k=0}^{L-1}\tau_{ku}H .
$$
Write $A'$ for the same statistic between rows from independent samples. For sufficiently large $L$ depending on $\beta$, with $s\ge 4L$ and $C_\beta(L+b+1)\le\log\log s$,
$$
   P(A\le\delta/4)\le C(b+1)^2\delta^{-2}/L,\qquad
   P(|A'|\ge\delta/4)\le C\delta^{-4}/L^2 .                         \tag{L2}
$$
Consequently for $N$ independent full pairs with uniformly permuted second labels, thresholding the $N^2$ scores at $\delta/4$ recovers the whole assignment except with probability at most
$$
             C\big((b+1)^2N/(\delta^2 L)+N^2/(\delta^4 L^2)\big).              \tag{L3}
$$
Indeed all true scores and all mismatches have the indicated marginal laws. No joint independence among scores is required. Choose the unique permutation if the displayed edges give one, with arbitrary fallback otherwise. The optimal posterior rule has error at most (L3). At fixed $\beta,b$ take $L$ a sufficiently small multiple of $\log\log s$, rounded down. This permits $N=o(\log\log s)$. Where (L1) holds with the same $c_\beta$ as $b$ varies, it even permits $b=o(\log\log\log s)$ with $N=O(L^{1-\epsilon})$, fixed $0<\epsilon<1$. This concerns volume growing first. It supplies no uniform coefficient as $\beta$ grows.

### A diagonal comparison for a spatial average

Here is the precise input from QR129i. On an ordinary four-torus with minimum side at least $s$, for all sufficiently large $B$ depending on $\beta$ and $\log\log s\ge C_\beta B$, the lifted raw marginal in $[-B,B]^4$ is within total variation $e^{-B^6}$ of the corresponding marginal of an infinite-link law invariant and reflection positive across $x_0=x_3$. Use the map on links including reversal. After integer translation this applies about any plane $x_0-x_3=c$ with integer $c$, in the corresponding translated box. The comparison law need not be translation invariant. Apply the result first with ordinary time period at least $s$ and then send that period to infinity at the given fixed $s$. Local expectations pass by the positive Perron limit. Only inequalities on bounded local expectations need to pass. We never impose exact diagonal reflection positivity on a torus.

Let $r$ interchange axes 0 and 3 about the origin. For a real mark $D$ of modulus at most one, $rD=-D$, supported in a box of radius $R\le 2b+8$ at the origin, write
$$
 d(h)=E[D\,\tau_{h(u-t)}D],\qquad e(k)=E[D\,\tau_{ku}D] .
$$
For $2R+2<h\le 2L$ we have
$$
             d(h)\le C\eta,\qquad |e(2h)|\le -d(h)+C\eta ,
       \qquad \eta=\exp(-B^6),\quad B=10(L+R+1).                  \tag{L4}
$$
In fact use the plane $x_0-x_3=-h$. The marks $D$ and $\tau_{h(t+u)}D$ are on the same side, and their reflections are $-\tau_{h(u-t)}D$ and $-\tau_{2hu}D$. The two diagonal pairings in the reflected Gram matrix equal $-d(h)$ up to $O(\eta)$ by comparison with the ordinary law and translation invariance of that law. One off-diagonal pairing equals $-e(2h)$ up to $O(\eta)$. All four supports fit in the translated comparison box. Positivity and Cauchy give (L4).

Positivity of the ordinary square gives
$$
 0\le E\Big|\sum_{i=0}^{2L}\tau_{i(u-t)}D\Big|^2
      =(2L+1)d(0)+2\sum_{h=1}^{2L}(2L+1-h)d(h).
$$
Use the bound one through $2R+2$. In the remaining sum move the nonnegative terms with $-d(h)+C\eta$ to the other side. The weights through $L$ are at least $L$, hence
$\sum_{2R+2<h\le L}|e(2h)|\le C(R+1)+CL\eta$.
Splitting the line into its two parity classes and applying Cauchy gives, for $\mathcal A=L^{-1}\sum_{k<L,\ k\ge0}\tau_{ku}$,
$$
                   E|\mathcal A D|^2\le C(R+1)/L .                \tag{L5}
$$

Split $H=S+D$ into its even and odd halves under $r$. For $a=b+2$ the mark $(\tau_{at}S-\tau_{au}S)/2$ is odd under $r$ too. Both odd marks satisfy the support requirement above. The spatial shift changes $\mathcal A S$ by at most $2a/L$ pointwise by telescoping. Apply (L5) to both odd marks and ordinary translation invariance to the shifted average of $D$. This proves
$$
             E|A-\tau_{\pm at}A|^2\le C(b+1)/L .                  \tag{L6}
$$

### A lower on true scores

Choose a piecewise linear $\chi$ equal to one below $\delta/4$, zero above $\delta/2$, taking values in $[0,1]$ with Lipschitz constant $4/\delta$. Put $Q=\chi(A)$ and $G=\tau_{at}Q$. Its time support begins at $b+2$, and $\Theta G=\tau_{-at}Q$ since $\Theta A=A$. Write
$$
 \lambda=E Q^2=E G^2=E(\Theta G)^2,\qquad
 D_0=C(b+1)/(\delta^2 L).
$$
By (L6), both $E|G-Q|^2$ and $E|\Theta G-Q|^2$ are at most $D_0$. If $\lambda=0$ the true-score bound is immediate. Otherwise $E[(\Theta G)G]\ge\lambda-2D_0$ by the squared difference. Average (L1) over the entire line with this **same** $G$. Nonnegativity and Bernoulli's inequality give
$$
 \delta(\lambda-2bD_0)
 \le E[A(\Theta G)G]
 \le (\delta/2)\lambda+C\sqrt{(b+1)\lambda/L}.
$$
For the upper bound, on $G>0$ we have $\tau_{at}A\le\delta/2$. Replace $A$ by this shifted score, using (L6) and $E[(\Theta G)^2G^2]\le\lambda$ for the Cauchy error. Also $E[(\Theta G)G]\le\lambda$. Absorb the square root to get $\lambda\le CbD_0+C(b+1)/(\delta^2 L)$. This proves the first bound of (L2).

### Fourth moment on mismatches

Use the ordinary spatial transfer in direction $u$ on a finite time circle first, as in [GA30](activation30.md). The half trace $f$ is multiplication on a single transverse row with norm at most one. The transfer $T$ is positive semidefinite and Hilbert–Schmidt. Indeed each crossing convolution before vertex averaging has positive kernel in the operator sense by the power series of $\exp(\beta q\cdot q')$ on unit quaternions. The vertex gauge projection commutes with this product convolution and the two spatial half weights act by the same multiplication on either side. The compact finite-row integral kernel is bounded. The periodic divisor is $\operatorname{Tr}T^s$.

For ordered $0\le k_1\le k_2\le k_3\le k_4<L$ put $d_1=k_2-k_1$ and $d_4=k_4-k_3$. We claim
$$
       \big|E\prod_{i=1}^4\tau_{k_i u}F\big|
                       \le C(1+d_1)^{-1}(1+d_4)^{-1}.              \tag{L7}
$$
Keep an endpoint difference active only when its $d_i\ge8$. Expand all other differences into the two possible integer shifts of $f$, grouping coincident factors as a single multiplication. For an active endpoint insert the unshifted $f$ and allow a complex displacement $z_i$, $|z_i|\le d_i/4$, through the empty gaps of the rotated trace. Each gap power becomes $T^{g+z_{\rm next}-z_{\rm previous}}$ with inactive displacements zero. The interior gaps next to active points are originally at least $d_i-1$ and the outer wrap gap at least $s-L$. Thus all real gap lengths stay positive and sum to $s$ when there are active points. The normalized trace has modulus at most one by Schatten Hölder with exponents $s/(\text{real gap})$. Imaginary powers on the support preserve these norms. Equivalently one can first truncate the spectral resolution to finite rank, apply the estimates with the original divisor and pass at the integer shifts by Schatten convergence. Cauchy bounds for the mixed first derivatives at displacements in $[0,1]$ cost $8/d_i$ per active point. Integrate in those variables. The inactive endpoint costs are absorbed in the absolute constant, proving (L7) also for repeated positions. These bounds survive the stationary-time limit.

Independence of the two fields of a mismatch squares the left side of (L7) in the fourth moment expansion. For each choice of $k_2,k_3$ the sums over $k_1,k_4$ of the squared bound cost a constant by summability. Allow the $4!$ orderings. This gives $E|A'|^4\le C/L^2$ and proves the second part of (L2). The high recovery probability as the spatial side grows uses many readings at one lag. It does not imply an absence of a physical spectral gap.

## Appendix. Removing the first row before estimating the assignment

Let $K$ be a kernel relative to a probability $\pi$, with both marginals one and $M^{-1}\le K\le M$ almost everywhere, $M\ge2$. Draw $N$ independent pairs of law $K(x,y)\pi(dx)\pi(dy)$ and uniformly permute the second labels. Write $\sigma$ for the hidden assignment, $A_{ij}$ for its posterior probability of $\sigma(i)=j$ given the two observed lists, and $\Pi_N$ for the constant matrix with entries $1/N$. Put
$$
 \tau=\iint(K-1)^2\,d\pi\,d\pi,\qquad
 h=E\|A-\Pi_N\|_F^2 .
$$
There are absolute constants such that
$$
             N\ge C M^2\log(2M)
        \quad\Longrightarrow\quad h\le(1+CM^2/N)\tau .              \tag{O1}
$$
No positive spectrum or atomlessness is needed. Keep the labels even if some readings coincide. The point of deleting one row is that a swap then requires just a ratio of **two** kernel values. Restoring the row requires separate control of a random denominator.

### The law with a missing row

Hide $X_1$ and write $\mathcal D=(X_{2:N},Y_{1:N})$ for the remaining displayed data, $J=\sigma(1)$ and $q_j=P(J=j\mid\mathcal D)$. In this law $Y_J\sim\pi$ is independent of the $n=N-1$ planted pairs $(U_l,V_l)=(X_l,Y_{\sigma(l)})$, $2\le l\le N$. Write $D_l=K(U_l,V_l)$. The displayed $Y$ are iid and $E[q_j\mid Y_{1:N}]=1/N$ since the permutation is independent of that list. In this appendix $E_0$ integrates this missing-row experiment and, when present, a fresh independent $x\sim\pi$.

We use the following elementary tail estimate. For iid variables $0\le Z_i\le M^2$ of mean one and variance $v$, let $\bar Z$ be the average of $n$ of them. For $n\ge C M^2$,
$$
 E[(\bar Z-1)^2\mathbf1_{\{|\bar Z-1|\ge1/4\}}]\le
                         C v e^{-cn/M^2}.                          \tag{O2}
$$
Bound the square by the average of individual squared deviations. In each term the remaining $n-1$ variables must have average differing from one by at least $1/8$, since one summand costs at most $M^2/n$. They are independent of the deleted term. The tail follows by using
$E e^{t Z_i/M^2}\le 1+(e^t-1)/M^2$
from the chord on $[0,1]$, with small fixed positive and negative $t$. This proof retains the variance factor even when it is arbitrarily small.

For each fixed missing index $j$, swap row 1 with each possible row, including itself. This maps assignments with $\sigma(1)=j$ bijectively, with the chosen swap recorded on the input only, to all assignments. The inverse locates the row currently holding column $j$. Conditional weights are proportional to $\prod_{l\ge2}D_l$, so
$$
 q_j^{-1}=1+E_0\left[\sum_{l=2}^N K(U_l,Y_j)/D_l
                              \,\middle|\,\mathcal D,J=j\right].
$$
Thus $N E_0\sum_j q_j^2=N E_0 q_J\le E_0 B^{-1}$ by conditional Jensen, for
$B=(1+\sum_l K(U_l,Y_J)/D_l)/N$. Given $Y_J$, the ratios are iid with mean one and lie in $[M^{-2},M^2]$. Their conditional variance averaged over $Y_J$ is bounded by
$$
 \iiint\frac{(K(u,y)-K(u,v))^2}{K(u,v)}\,d\pi(u)d\pi(v)d\pi(y)
                           \le 2M\tau .
$$
Expand $B^{-1}=1-(B-1)+(B-1)^2/B$. The linear term averages to zero. On $B\ge1/2$ the last term costs at most twice the variance. On $B<1/2$ use $B^{-1}\le M^2$ and (O2) on the $n$ random terms, conditional on $Y_J$. Consequently
$$
 E_0 N\sum_j(q_j-1/N)^2
       \le C M\tau/N+C M^3\tau e^{-cn/M^2}\le C M\tau/N.            \tag{O3}
$$

### Restoring the missing row

For the fresh $x$ put $K_j=K(x,Y_j)$, $\bar K=N^{-1}\sum K_j$,
$\overline{K^2}=N^{-1}\sum K_j^2$, $S=\sum q_j K_j$. Relative to the missing-row data and independent $x$, the full displayed law has density $S$. The full posterior is $A_{1j}=q_jK_j/S$.

Set
$$
        T=n^{-1}\sum_l D_l^{-1},\qquad
        X=n^{-1}\sum_l K(x,V_l)/D_l .
$$
A second swap gives
$$
 E_0[X\mid\mathcal D,x]=E_0[K_J T\mid\mathcal D,x].
$$
Indeed in each summand the factor $1/D_l$ cancels the row-$l$ likelihood, so swapping labels $J,\sigma(l)$ preserves the remaining weight. In particular
$$
 S-1=E_0\left[n^{-1}\sum_l
       \{(K(x,V_l)-1)/D_l+(K_J-1)(1-1/D_l)\}
                         \,\middle|\,\mathcal D,x\right].
$$
Given $x,Y_J$ the summands are iid centered. Averaging the second moment of the first piece over $x$ costs at most $M\tau$ because the planted density cancels one denominator. For the second piece, $E_0(1-1/D_l)^2\le M\tau$ and $E_0(K_J-1)^2=\tau\le M-1$. This last bound alone would lose a factor. Instead use
$$
 E_0(1-1/D_l)^2=E_0(1/D_l^2)-1
                    =\iint K(u,v)^{-1}d\pi(u)d\pi(v)-1\le M-1 .
$$
Independence and conditional Jensen therefore give
$$
                       E_0(S-1)^2\le 4M\tau/n.                    \tag{O4}
$$

For the lower tail, on $S<1/2$ the swap identity gives
$$
 3/4-E_0[(3/4-X)_+\mid\mathcal D,x]
 \le E_0[X\mid\mathcal D,x]
 \le (5/4)S+M E_0[(T-5/4)_+\mid\mathcal D,x].
$$
The difference $3/4-5/8$ is positive. Each positive part is at most four times the squared deviation from one on its event. Conditional on $x$, the summands of $X$ are iid of mean one, bounded by $M^2$, with variance averaged in $x$ at most $2M\tau$ by the same subtraction as for $B$, now in the other coordinate. Those of $T$ have variance at most $M\tau$. The $K_j$ are iid conditional on $x$ with integrated variance $\tau$. Apply (O2) separately, with no independence between the three averages required. This yields
$$
        P_0(S<1/2\ \text{or}\ \bar K>2)
                  \le C M^2\tau e^{-cn/M^2}.                      \tag{O5}
$$

### The quadratic remainder

By row symmetry and the full density,
$$
 1+h=E_0 N\sum_j K_j^2 q_j^2/S,\qquad
 \frac{q_j^2}{S}=\frac{2q_j}{N}-\frac{S}{N^2}
                              +\frac{(q_j-S/N)^2}{S}.
$$
Conditioning the first two terms on $x,Y_{1:N}$ gives in total $E_0[(2-\bar K)\overline{K^2}]\le1+\tau$. Indeed given $x$, the sample means of $K_j$ and $K_j^2$ have nonnegative covariance by monotonicity, and the first mean has expectation one.

On the good event of (O5) the remaining integrand is bounded by
$$
      4N\sum_j K_j^2(q_j-1/N)^2+4\overline{K^2}(S-1)^2 .
$$
Drop the restriction in the first term and integrate $x$ first, using $\int K_j^2\,d\pi(x)\le M$. In the second term use $\overline{K^2}\le M\bar K\le2M$. Equations (O3) and (O4) price the result at $CM^2\tau/N$. On the bad event use $\sum_j (K_j q_j)^2\le S^2$, so the remainder is at most $2NS+2S\overline{K^2}\le4NM$ since $N\ge M^2$. Its expectation is bounded by $C NM^3\tau e^{-cn/M^2}\le C M^2\tau/N$ on increasing the absolute threshold in (O1). This proves (O1), including $\tau=0$.
