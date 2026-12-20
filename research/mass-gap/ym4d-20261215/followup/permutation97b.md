# PM97b. Common-period permutations can miss a uniform increase of every excited energy

Working argument from d055f73fe14b7c01db420f705ab38d7bf120ee89, December 2026. No independent verification. The estimate applies to the original Wilson transfer. Its comparison transfer has a nonlocal spatial reset, so it gives an obstruction to specified observations, without contradicting a Wilson gap or establishing one.

## 1. Which experiment

Take ordinary isotropic pure four-dimensional SU(2) Wilson theory on an even spatial torus of side $s\ge8$, $\beta>0$, probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$. Use [PE97a §1](period97a.md), full symmetric transfer $T$ with spatial half weights and temporal links integrated. Put $R=T/\|T\|$, $1=r_0>r_1\ge\cdots\ge0$, and $P=|\psi\rangle\langle\psi|$ the unit Perron projection. Use even $B\ge4$, spacing $a>0$, $A=R^{B/2}$, $Z_B=\operatorname{Tr}A^2$, $G_B=\log Z_B$.

For $m\ge1$ take **any** fixed nonzero complex coefficient list on permutations of $m$ slots. Write $W=\sum_\pi b_\pi U_\pi$ for the corresponding sum of tensor permutations. Observe $2m$ rows with density proportional to the squared modulus of the kernel
$$
 F=A^{\otimes m} W,\qquad
 F(x,y)=\sum_\pi b_\pi\prod_{i=1}^m A(x_i,y_{\pi(i)})
$$
using the corresponding permutation convention. Divide by $\|F\|_{HS}^2$. This includes independent ordinary circles with opposite pins, [AL27](alpoge27.md)'s permanent, determinants, character sums and arbitrary cancellations. Each law pays its own normalization. Coefficients must be independent of the rows being drawn.

For $g>0$ compare against
$$
 R_g=e^{-ag}R+(1-e^{-ag})P,\quad t=e^{agB},\quad
 D_m=2m(t-1)/Z_B.
$$
Its top, vacuum and commuting spatial symmetries persist. Every excited physical energy increases by $g$. For every centered nonzero surviving wait, the next $u$-step return of the normalized vector acquires exactly $e^{-agu}$, since on the complement $R_g^j=e^{-agj}R^j$. In particular it is at most $e^{-agu}$. The reset generally breaks spatial locality and four-axis symmetry.

If $(m-1)t/(Z_B+t-1)\le1/4$, then
$$
 \boxed{\quad \operatorname{TV}(\mathcal L_R,\mathcal L_{R_g})\le\sqrt{D_m}.\quad} \tag{1}
$$
For nonnegative coefficients the stronger bound $D_m$ covers also both permutation records and all intermediate rows of every arc in the positive expansion. The same comparison holds for jointly retaining the reset flags, setting all flags to zero in the original law. TV is half the first norm of the density difference. A common stochastic processing of the records cannot increase TV. This does not supply law-specific kernel values to an observer.

## 2. Multiplicity with all cancellations retained

Put $c_j=r_j^B/Z_B$, counting multiplicities. In the tensor eigenbasis, with $N_j(i)$ the number of slots of index $j$, set
$$
 w(i)=\|W e_i\|^2,\qquad
 \nu(i)=\frac{w(i)\prod_{k=1}^m c_{i_k}}{\sum_{i'} w(i')\prod_{k=1}^m c_{i'_k}} .
$$
The denominator is $\|F\|_{HS}^2/Z_B^m$ since $W$ commutes with equal tensor powers. It is finite by boundedness of $W$ and positive for at least $m$ positive eigenvalues by using all distinct indices. The hypothesis of (1) ensures that rank by the largest normalized eigenvalue. This distribution is an algebraic device, with no assumed measurement of spectral labels.

Condition on all slots except $k$. Filling $k$ with any previously unused index gives a common value $w_*$ of $w$. Indeed $w$ sums the squared moduli of coefficient sums grouped by the output word. Replacing this fresh index by $j$ already used $n_j$ times merges classes in groups of $n_j+1$, according to which occurrence originally marked slot $k$. Cauchy gives $w\le(n_j+1)w_*$ even for signed coefficients. When $w_*=0$ the conditioning has zero mass. Otherwise the conditional normalizer is at least $w_*[1-(m-1)c_0]$. Sum the conditional probabilities for label $j$ over $k$, using $\sum_k n_j=(m-1)N_j$. This gives
$$
 E_\nu N_j\le\frac{m c_j}{1-(m-1)(c_0+c_j)}\le2m c_j
 \qquad((m-1)c_0\le1/4).                                      \tag{2}
$$

The exact half-power is $R_g^{B/2}=e^{-agB/2}[A+(\sqrt t-1)P]$. After dropping the scalar, each word is multiplied by $t^{N_0/2}$. The squared norm ratio after removing the scalar is $J=E_\nu t^{N_0}$ and $\nu_g=t^{N_0}\nu/J$. The normalized kernel inner product is $E_\nu t^{N_0/2}/\sqrt J\ge1/\sqrt J$. The affinity of the two squared-modulus laws dominates its absolute value. Factoring the difference of squares and using Cauchy bounds TV by $\sqrt{1-1/J}$. By (2) applied to the new list whose largest share is $t/(Z_B+t-1)$,
$$
 1-J^{-1}=E_{\nu_g}(1-t^{-N_0})\le (1-t^{-1})E_{\nu_g}N_0
 \le 2m(t-1)/(Z_B+t-1)\le D_m .
$$
For nonnegative coefficients expand both boundary permutations, then expand each step as original plus reset after taking out $e^{-ag}$. The unchanged term has normalized probability $1/J$ and conditional law exactly the original expanded experiment, proving the stronger bound. With one ordinary circle the reset probability is exactly $(t-1)/(Z_B+t-1)$.

Deleting $d$ specified eigenvectors from $A$ instead changes the endpoint law in TV by at most $\sqrt{2md/Z_B}$ for $(m-1)/Z_B\le1/4$ and $2md<Z_B$. Indeed the squared normalized inner product is the probability under $\nu$ of avoiding all deleted indices. Apply (2). The deleted kernel may change sign. This also covers a single hidden level, independent of its overlap with any chosen local probe.

### A posterior that depends on the transfer

For nonnegative coefficients $d_\pi$ with $|b_\pi|\le d_\pi$, write $F_b,F_d$ for the kernels. Under the $d$-experiment the conditional matching probabilities at fixed endpoints are proportional to $d_\pi\prod_i A(x_i,y_{\pi(i)})$. The conditional mean of $b_\pi/d_\pi$ is $F_b/F_d$, omitting zero weights. The two matching labels in the positive expansion are independent given the endpoints. Use their product with one factor conjugated to estimate $|F_b/F_d|^2$ conditionally. Reusing one matching would give one for determinant against permanent. Averaging over the true squared-$F_d$ endpoint law gives $\|F_b\|_{HS}^2/\|F_d\|_{HS}^2$. For nonzero $b$ and $D_m<1$, the reset multiplies this mean by
$$
 J_b/J_d\in [1-D_m,(1-D_m)^{-1}],
$$
by the two separate norm estimates. Thus the conclusion includes [AL27 (2)](alpoge27.md) despite its transfer-dependent readout. More generally, for $K$ independent new posterior matchings at these same endpoints, joint TV is at most $(1+2K)D_m$. The one-matching conditional TV averaged at the original endpoints is at most joint TV plus marginal TV by the triangle inequality. Apply the product coupling conditionally and then charge the change of marginal once.

## 3. Repeats, conditioning and scale tests

For independent batches (possibly different $m,B,W$) the squared affinities multiply. Thus replace $D_m$ by $\sum_i D_{m_i}$ inside the root of (1), or outside for the positive expansion by the union bound. For a finite adaptive experiment one may use a deterministic bound on the sum along every history, with the same choice rule in both laws and fresh batches given the past. Indeed if the remaining budget is $d\le1$ and the next price is $e\le d$, the continuation has squared affinity at least $1-(d-e)$ on every next record by induction. Integrating its affinity against the two next-record square roots gives joint squared affinity at least $(1-e)(1-d+e)\ge1-d$. For positive histories couple successively with the same budget. For $K$ independent repeats of the same signed law the bound is $\sqrt{K D_m}$. Repeating a read on one stored batch is common processing. For conditioning on a common event of probability at least $b>0$ in both laws, TV increases by at most $2/b$ by subtraction of the normalizers. A fresh posterior in each law supplied by an oracle need not be common processing.

In particular take $L=as\to\infty$, $a\downarrow0$, $aB\sim C_*\log L$. Given [VH45 (1)](visible45.md) with spacing the reciprocal of its calibration integer, positive MC35 signal, support margins and parameter $\zeta$, set $\alpha=\min(1,3-C_*|\log\zeta|)>0$. The full heat dominates the neutral heat. Hence $G_B\ge L^{\alpha+o(1)}$, while $t=L^{g C_*+o(1)}$. For any fixed $g>0$ even total replica budget $\exp(L^{\alpha-\epsilon})$ with $0<\epsilon<\alpha$ has vanishing distinguishing advantage, including at all shorter even periods by heat monotonicity. This includes a range $0<\alpha\le\delta<1$ where that lower alone is compatible with the GA30 allowance. At $C_*|\log\zeta|\ge3$ this deduction stops. The estimate also applies with [EH44 (1)](exterior44.md) under its different hypotheses. A failed experiment has no implication that a hidden Wilson state actually exists.

For a massless Bose control, omit the zero oscillator and use frequencies $2\pi|j|/L$. At $T_*=aB\sim C_*\log L$, counting $0<\|j\|_\infty\le L/(12T_*)$ gives $G_B\gtrsim (L/T_*)^3$, while one quantum of energy $2\pi/L$ survives every normalized wait. The shifted control has a uniform gap despite almost identical records. These controls can use finitely many oscillators with cutoff $\|j\|_\infty\le\lceil L\rceil$ and their positive oscillator kernels. For frequencies $\sqrt{M^2+(2\pi|j|/L)^2}$ with $MC_*>3$, $G_B=o(1)$ by bounding each frequency below by $M$ on this cutoff. The small-price premise fails. The shift changes heat exactly to $1+(Z_B-1)/t$, so a uniform shift need not cure excessive log heat. Conversely even a single independent bit at energy $L^{-2}$ adds at most $\log2$ to $G_B$ and defeats uniform physical decay after every wait on its eigenvector.

These observations obstruct inference by the declared normalized records. Longer periods, inserted observables that change the sampling law, exact transfer-dependent readouts and use of the local Wilson action to exclude a reset remain distinct tests. The actual GA30 upper and total nontrivial continuum match remain open.

### Changing the heat exponent

The same observation obstruction applies to **GA30 itself** across a class allowing resets. For $h\to\infty$, $h<G_B$, take $g=(G_B-h)/(aB)$. Then
$$
 G_B(R_g)=\log(1+e^h(1-e^{-G_B}))=h+o(1).
$$
For all even periods from 4 to $B$ combined, TV is at most $\sqrt{2e^{-h}\sum_i m_i}$ for the signed observations or $2e^{-h}\sum_i m_i$ for positive histories whenever $e^{-h}\sum_i m_i\le1/4$. Indeed $e^{ag b}/Z_b\le e^{-h}$ for $b\le B$. For $B=2u$, $u\le(\sqrt\beta)^{37/36-\eta}$, $0<\eta<1/100$, $s\ge K_\eta u$, under EH44 (1) at $aB\sim C_*\log L$, the original full log heat is at least $c(L/\log L)^3$. Taking $h=L^\delta$ with $0<\delta<1$ produces the opposite GA30 heat verdict despite vanishing TV at total replica count $\exp(o(L^\delta))$. Here $g$ diverges. The shifted transfer is a comparison on the same row space, with neither the Wilson dynamics nor an established nontrivial continuum match.

## 4. Primary source steps and limits

Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 and p. 4 items 8–10, 12, 14–16, separates iterated theta lifts of length of order $\sqrt X$, their norm, level and divisibility costs, a Bessel period independent of the Hecke characters, further averaging and approximate orthogonality. The source's Bessel period is an automorphic integral. The repeated Wilson time in (1) is a different object. Here the attempt to amplify multiplicity by changing coefficients still pays the unused-index normalization in (2).

Separately, Andrew Sutherland's [December source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening, whole build and ERH entry, describe the Alpöge–Anonymous–Claude archives received 12 December and checks against 7 December statements. I read selected Lean source in the [unofficial mirror at e4d4ff2f][mirror]. A concrete regrouping step beyond the earlier [reading](reading-alpoge.md) is [M96684.lean][repeats], blob 89bdf932c02c85adeccfcb94ee8ae78361552995.

* M71675 lines 18–48 specify w354439's hypothesis on the entire family and the simultaneous rational, distance and weighted-place bounds. M96684 lines 76–82 and 94–99 set up regrouping and w617316 given w416668. Lines 203–231 build the bijection regrouping $(X,Rx)$ indexed by $\sigma\times\mathrm{Fin}\ N$ by repeat, transport the joint hypothesis and regroup both the local terms and the target. Lines 243–256 apply v467792 with errors $\varepsilon\sqrt k$, $2k\sqrt T$ and $1/(NT^5)$. Lines 262–294 compare each local budget using nonnegative weights before summing for the same $y$.
* M56340 lines 317–372 use both signs of the share bounds to control two different prime sums. M62381 lines 21–56 and 141–181 take $m=\lceil\sqrt{x}\rceil$ and use $\delta<1/2$ to absorb the logarithmic losses. M98999 lines 48–129 split off the finite-set tail and displacement. M13249 lines 22–38 join those comparisons. The final statement wrapper Statements/ExtendedRiemannHypothesisProvedB calls M80051's w012975.

No official archive comparison, local Lean replay, identification of November's theta mechanism with this December regrouping or import of OpenAI's distinct tensor methods. The proof here uses elementary finite permutations, positive transfer powers and Hilbert-space identities. Targeted searches covered the working notes, selected branch sources including L24, AL27, TT56 and PE97a, default-branch code, open PRs and literature on permanental processes and kernel trace estimates. No priority claim.

The [exact finite diagnostic](permutation97b.py) enumerates equality patterns of six endpoints and separately all three-slot spectral words for a 41-state reset chain. It tests the two normalizations, occupancy bounds, amplitudes, TV and deletion for five choices of coefficients. It also checks the AL27 read. The controls reject a copied sign, discarded cross terms and reuse of the old normalizer. These are author checks of finite instances, without any Wilson simulation.

[mirror]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src
[repeats]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M96684.lean

[Diagnostic output](PERMUTATION97B.txt). At the same $m,B$, the bound also allows a finite list of coefficient systems with an observed index drawn with probability proportional to a fixed nonnegative weight times its own squared normalization. Use the direct sum of the kernels multiplied by the square roots of those weights. The merging estimate for $w$ still holds by summing the componentwise inequalities. This does not grant fresh independent histories to each term.

For explicit sampling with access to exact marginalized arcs use $A_0=T^{B/2}$ with shifted action, so $0<A_0\le1$. Draw independent Haar endpoints and accept with probability $|F_0|^2/(\sum |b_\pi|)^2$, using the kernel built from $A_0$. The mean number of attempts is $(\sum |b_\pi|)^2/\|F_0\|_{HS}^2$, possibly very large. For positive coefficients one can instead draw two matchings independently with weights proportional to those coefficients, both sets of endpoints and all free interior links by Haar, and accept using the product of the shifted plaquette weights on all arcs. Both methods need fresh proposals. A bound on the distinguishing advantage at given replica count makes no efficiency assumption about generating one normalized sample.
