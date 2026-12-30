# AS283. Recovering the closing permutation on a Wilson circle

30 December 2026 UTC. Working argument using [PA283 (1),(5)](pair283.md), with a second derivation at shorter lengths from [RT280 (1)](threshold280.md). The selected version uses [UR282 (1), (3), (4)](unmask282.md). [Exact checks](assign283.py) and [source readings](sources283.md). Same family, separate contexts. No empirical premise or independent verification.

## 1. Recoverable labels

Take the ordinary isotropic four-dimensional SU(2) Wilson action with probability Haar and $\beta(1-\operatorname{Tr} U_p/2)$ per positive face. Integrate the temporal links and keep both spatial half weights. Write $R=T/\|T\|$ on a periodic spatial cube of side $s$, $V=s^3$. In fixed physical units take inverse mesh $m\to\infty$ and $\beta\sim (11/(3\pi^2))\log m$. Use either

* $s=2M$ with $M$ even, $M/m\to A_0\in(0,\infty)$, or
* $L=s/m\to\infty$, $M$ even, $M/m\sim C_*\log L$, $C_*>0$.

Use $B=R$ in both cases. On the first geometry also allow $B=K/\|K\|$ for the single selected lift of UR282 with fixed $P>3$. Write $Z_j=\operatorname{Tr}B^j$, with the **same** normalized transfer throughout each experiment.

Partition the time circle into $N$ blocks of integer lengths $1\le b_i\le b_*\le\beta^u$, $\sum_i b_i=M$, for fixed $0<u<1/44$. Set $W=V/b_*^3$. For $r\ge2$ sheets and a block of length $b$ form the following kernels on ordered tuples of rows:
$$
 A_\pi(x,y)=\prod_{i=1}^r B^b(x_i,y_{\pi(i)}),\qquad
 D_b=\frac1{r!}\sum_{\pi\in S_r} A_\pi,\quad
 E_b=\frac1{r!}\sum_{\pi\in S_r}\operatorname{sgn}(\pi)A_\pi,\quad
 C_b=|E_b| .
$$
The absolute value is **pointwise**. Use the probability law proportional to the cyclic product of $D_b$ with its own trace normalization. Conditional on the rows draw an assignment at each block independently with probabilities proportional to the $A_\pi$ of that block. Let $\sigma$ be their ordered composition on going once around. Gauge representatives can be restored on every selected row.

There are positive constants $c,c'$ for fixed parameters such that, for all large $m$ and $r\le e^{cW}$, a deterministic rule on the displayed rows recovers **all** conditional assignments with failure at most
$$
                   C N r^2 e^{-c' W}.                                  \tag{1}
$$
Take $c<c'/6$. In particular this holds for a maximizer of the product at each block with any deterministic tie rule. Exact input draws and access to the kernels remain assumptions for sampling.

* Replacing each alternating kernel by its modulus before integrating gives
$$
 1-2 C N r^2 e^{-c'W}\le
 \frac{\operatorname{Tr}\prod C_{b_i}}{\operatorname{Tr}\prod D_{b_i}}\le1 .
                                                                         \tag{2}
$$
For two sheets write $\mathcal P=Z_{2M}/Z_M^2$. The signed trace divided by $Z_M^2$ is $(1-\mathcal P)/2$ and the absolute bound gives $(1+\mathcal P)/2-o(1)$. Thus this bound cannot certify $(1-\mathcal P)/2<9/100$. This applies to the integral of squared minors of $B^{M/2}$ expanded into shorter determinants by Cauchy–Binet. Taking absolute values **after** each full half remains a different operation.
* Keeping the composition gives a bounded test for [OR263 (1)](orbit263.md), and an integer test for [GA30.5](activation30.md#limits-and-discrimination). The tests use no vacuum vector inside the assignments. They still require a probability or moment estimate under the symmetrized law. The law itself contains long-range correlations.

## 2. An operator estimate for a missed pair

In this section superscript $o$ denotes the ordinary heat, even when testing $K$. Use $u<v<1/44$, $H=\lfloor\beta^v\rfloor$ as in PA283,
$$
 h(x)^2=R^{M-H}(x,x),\quad Z'=Z^o_{M-H},\quad \mu=h^2/Z',
 \qquad a_b(x,y)=R^b(x,y)/\sqrt{\mu(x)\mu(y)} .
$$
Use raw row Haar, or tree-gauged coordinates for the invariant kernels. By convexity and the cap bound $\log Z_2^o\le CV\log\beta$ of RT280,
$$
                    0\le\log(Z'/Z_M^o)\le C V H\log\beta/M=o(W).
                                                                         \tag{3}
$$
The same ratio with denominator $Z_M$ is $\exp(o(W))$ by UR282 (3).

There is $c_0>0$ such that for $F_b=\{\log a_b<c_0 W\}$ and $l=\lfloor(H-b)/2\rfloor$, $j=H-l-b$,
$$
     \left\|R^l(R^b 1_{F_b})R^j\right\|\le e^{-c_1 W}.                  \tag{4}
$$
The mask multiplies a kernel entry. To see this take arbitrary nonnegative unit ends $u_1,u_2$ and let $z=\langle u_1,R^H u_2\rangle$. If the bound fails for every $c_1>0$ there is a sequence with the matrix element at least $e^{-o(W)}$, so $-\log z=o(W)$ also. Nonnegative ends suffice by taking absolute values. By PA283 (1) and (5) with $r_1=r_2=\sqrt\mu$, the missed event has probability $e^{-\Omega(V/b^3)}$ for sufficiently small fixed $c_0$. This contradicts the lower $e^{-o(W)}$ on the same probability obtained by dividing the marked element by $z\le 1$. The proof works for **any** common positive probability density $\mu$.

There is a separate route using only RT280 for $b_*+1\le\beta^{1/240}$, $H=\lfloor\beta^{1/160}\rfloor$, $W=V/(1+b_*)^4$. Apply RT280 on the open segment with $t=b+1$ and $l=\lfloor(H-t)/2\rfloor+1$. Its triple $X,Y,Z$ is at times $l-1,l,l+b$. The two-row information density $i(Y,Z)=\log[p(Y,Z)/(p(Y)p(Z))]$ satisfies $i(Y,Z)=J+i(X,Z)$ since $X,Z$ are conditionally independent given $Y$. The lower tail of $i(X,Z)$ below $-w$ is at most $e^{-w}$ by integrating the product density. The positive infimum of $t^4d_t$ follows from RT280 (1) and its positive integral for each $t$. Thus $i(Y,Z)\ge4c_0W$ outside probability exponentially small in $W$. The elementary reciprocal bounds of PA283 (5) now give (4) with these choices.

For the selected kernel, use on the ordinary space the lift of its normalized transfer
$$
 B=\frac{2^d G_* R G_*}{\|2^d G_* R G_*\|},
$$
where $d$ denotes the number of UR282 checks. The denominator lies in $1\pm m^{-P}$. Nonzero spectra and assignment probabilities agree after identifying the supported space, including the Haar fraction of the single lift. In a length-$H$ path for (4), retain the two endpoints and the two tested rows, drop their selection indicators, and enlarge every other internal selection to its mask. Given all other links, including the temporal links, UR282 (4) bounds the probability of each integrated mask by $2^{-d}(1+m^{-P})$. Apply successively since no remaining event reads the active links of that row. Counting $H$ factors of $2^d$ and $H-3$ masks costs at most $2^{3d}e^{O(Hm^{-P})}=\exp(o(W))$. Thus (4) persists for $B$ with the **ordinary** score $a_b$. The same argument at a fixed diagonal, retaining just the common endpoint of $M-H$ steps, gives
$$
                B^{M-H}(x,x)\le e^{o(W)}h(x)^2.                        \tag{5}
$$
The prefactor here is at most $2^d e^{O(Mm^{-P})}$. For the ordinary kernel (5) holds with unit prefactor. No conditioning on a fixed arbitrary exterior throughout the time circle is required.

## 3. Removing labels costs a polynomial, even on joined circles

Expand the symmetrized trace. For any fixed list of block permutations, relabel the internal rows successively so the only permutation left is the composition $\sigma$. The resulting factors are ordinary traces on circles of lengths $kM$ for its cycles of length $k$. Thus the law of $\sigma$ is proportional to
$$
               w_\sigma=\prod_{\text{cycles }C} Z_{|C|M}.             \tag{6}
$$
Each composition has the same number of lists. Conditional on a list, different cycles use independent paths, and labels in one cycle use the **same** path. The factor $(r!)^{-N}$ in the expansion is indispensable. The cyclic product of $D_b$ integrates to $(r!)^{-1}\sum_\sigma w_\sigma$.

For any one block, call the labels of its actual connections $i=1,\ldots,r$, temporarily writing $y_i$ for the **assigned** output of $x_i$. Test the score on all input-output pairs. If every direct entry is at least $e^{c_0 W}$ and every other entry is below that threshold, matching by threshold succeeds. We may rotate the start of the list to this block, which only conjugates the closing permutation. The score is only a witness for this decoder. Maximizing the actual conditional probability succeeds at least as often.

* A missed direct entry on a $k$-cycle replaces $Z_{kM}$ in its integrated mass by at most $e^{-c_1 W}Z_{kM-H}$ by (4), cutting the short window out and using trace duality on the remainder. By (3) and (5), $Z_{kM-H}\le Z_{M-H}\le e^{o(W)} Z_M$. This is bounded up to the indicated factor by the weight of the cycles obtained by deleting that label and restoring it as a singleton. Any remaining cycle has trace at least one.
* If the wrong entry $x_i,y_j$, $i\ne j$, is above threshold, cut at these two rows. For distinct cycles their joint unnormalized density has two diagonal factors. For the same cycle it has two connecting kernels of lengths at least $M-b$ since the label starts are separated by multiples of $M$. Each kernel of length $q\ge M-H$ is bounded by $[B^{M-H}(x,x)B^{M-H}(y,y)]^{1/2}$ by spectral Cauchy. In either case the unnormalized joint density, omitting unaffected cycles, is at most $e^{o(W)}h(x)^2h(y)^2$ by (5). Under independent $\mu$ inputs the score has mean $\langle\sqrt{\mu},R^b\sqrt{\mu}\rangle\le1$. The cost of the wrong pair is therefore at most $e^{-c_0 W+o(W)}Z_M^2$ by (3). Compare with the weight after deleting both labels and making them singletons.

For fixed deleted labels each resulting permutation has at most $r$ or $r^2$ preimages respectively. Reinsert in reverse deletion order, either as a singleton or immediately after a present label. Sum over the choices of one or two marked labels and divide by $\sum_\sigma w_\sigma$. This gives the version of (1) with $r^4$ by a union over the blocks. No loss of $r!$ or of the full-period pressure per replica occurs. In fact the full range of PA283 improves the bound to (1). Choose $u<u'<v$ and apply PA283 (1) to the ordinary circle of period $M-H$ at separation $b'=\lfloor\beta^{u'}\rfloor$. The same $v$ is allowed and this period exceeds the auxiliary box length. Thus $\log Z'\le O(V/(b')^3)=o(W)$. By (5), $\log Z_{M-H}=o(W)$ too. **Conditional on each fixed list** of hidden permutations, divide each direct or wrong entry bound above by the affected cycle traces, all at least one. The remaining $Z_{M-H}$ or $(Z')^2$ is absorbed without deletion. A union over $r^2$ pairs per block proves (1). The original deletion proof also works with the shorter RT280 argument and its corresponding signal scale, with $r^4$.

Given the displayed rows, $E_b/D_b$ is the conditional mean of the sign. Their product is the conditional mean sign of the composition. Its absolute value is at least one minus twice the conditional error of guessing the sign by the decoded list. Integrate to prove (2). The two-sheet trace formulas follow from (6) with and without the sign.

## 4. A bounded reading of the whole heat

Let $F$ count fixed labels of $\sigma$ and $\widehat F$ count those in the decoded composition. Denote $p_i=\lambda_i(B)^M/Z_M$ in decreasing order with multiplicities, $p_0=1/Z_M$, and $s_k=\sum_i p_i^k$. For $r\to\infty$ in (1),
$$
 \boxed{\qquad
 \Pr\{\widehat F=0\}=\exp(-Z_M)+o(1),\qquad
 \frac{1}{p_0+(1-p_0)/r}\le E F\le \frac{1}{p_0},
 \qquad \operatorname{Var} F\le E F .
 \qquad}                                                               \tag{7}
$$
The additive error is uniform over spectra, including arbitrarily large heats. For the decoded count its mean differs by at most $r$ times (1). There is no assumption of independent fixed points.

Divide (6) by $Z_M^r$ and put $h_0=1$ and
$$
 h_r=\frac1{r!}\sum_{\sigma\in S_r}\prod_{C}s_{|C|},\qquad
 \sum_{r\ge0} h_r t^r
 =\exp\left(\sum_{k\ge1}s_k t^k/k\right)
 =\prod_i(1-p_i t)^{-1}.
$$
The first equality for the series counts permutations with $n_k$ cycles of size $k$ by $r!/\prod_k k^{n_k} n_k!$. All identities at each finite degree follow by monotone approximation or absolutely convergent series. Designating $j$ ordered fixed points gives $E[(F)_j]=h_{r-j}/h_r$ for falling factorials. The first ratio $h_r/h_{r-1}$ is at least $p_0$ by the product. Moreover
$$
 r h_r=\sum_{k=1}^r s_k h_{r-k}
 \le h_{r-1} + p_0(r-1)h_{r-1}
$$
by $s_k\le p_0s_{k-1}$ for $k\ge2$. These prove the mean bounds. Also $h_{r-2}h_r\le h_{r-1}^2$. Indeed each lower triangular matrix with entries $1_{i\ge j}p^{i-j}$ has all order-two minors nonnegative by inspection. Products preserve this by Cauchy–Binet and multiply the generating series. Take finite truncations then pass to the limit. This proves the variance bound.

For bounded $Z_M$, the factorial moments differ from $Z_M^j$ by $o(1)$ at every fixed $j$, uniformly on each bounded interval, by the consecutive ratio bounds. They are always at most $Z_M^j$. Thus the exact sum $\sum_{j=0}^r(-1)^j E[(F)_j]/j!$ for the probability of zero differs from $e^{-Z_M}$ by $o(1)$ there, by summable domination. For large heats $\Pr(F=0)\le1/E F\le p_0+1/r$. Splitting at an arbitrarily large fixed heat proves uniformity. This argument never discards a level on the basis of small stationary overlap.

### Costs and sampling

Each of the $r$ sheets pays one period. On forgetting all assignments the common partition is $Z_M^r h_r$ after Perron division. Estimating it by a uniformly chosen permutation can be expensive since the mean normalized weight is $h_r\in[1/r!,1]$. These positions are not $r$ independent trials for (7). With exact **independent** draws of the entire symmetrized path, the empirical zero probability has variance at most $1/(4n)$ for $n$ trials. For the actual count the relative variance of its empirical mean is at most $1/(n E F)$. For a decoded coupling of all $n$ draws the union bound costs $n$ times (1). There is no efficient starting sampler here. For two sheets a common character is enough for the sign. With more sheets the permutation order matters and a sign alone loses the fixed points.

## 5. Physical discrimination and limits

For the first geometry take for instance $r=\lfloor\sqrt m\rfloor$. A strict lower with fixed slack
$$
                       \Pr(\widehat F=0)>e^{-10/9}+\xi                   \tag{8}
$$
on the same interacting tuning would imply $Z_M^o<10/9$ eventually. This follows from (7), using the relative trace comparison if $K$ is used. Conversely a limsup heat strictly below $10/9$ gives such slack. OR263 then gives $\|R_l^h v\|\le e^{-ch/M}\|v\|$ on the entire Perron complement at every integer cube side $l\ge2M$ and every integer $h\ge0$, including after arbitrary earlier waits. Use stationary time first then the spatial limit at each mesh. Taking $h=\lfloor mT\rfloor$ at each fixed positive physical $T$ would give simplicity and edge at least $c/A_0$ on a total match including means, the constant and translated positive-time Gram functions. No match of this strength is assumed in (1).

On the second geometry fix $0\le\delta<\eta<1$ and $r=\lceil\exp(L^\eta)\rceil$. For every fixed $\alpha>0$ the following condition suffices for GA30.5:
$$
              \Pr\{\widehat F\le\exp(L^{\delta+o(1)})\}\ge\alpha .          \tag{9}
$$
Indeed (1) is negligible. If $X$ is the threshold and $EF>2X$, Chebyshev gives $\Pr(F\le X)\le4/EF$, so $EF=O_\alpha(1+X)=o(r)$. Equation (7) then gives $Z_M\le EF/(1-EF/r)$, as required. Conversely GA30.5 gives (9) for each $0<\alpha<1$ after increasing the threshold by a suitable constant. This is a bounded-event test even for stretched exponential heat. The extra locality, bounded-probe or integrability, totality and reconstruction assumptions of GA30 still enter its conclusion. A second zero can pass (9).

* The massless even control in OR263 §5 has heat $>1+23/200>10/9$ on the first geometry. The massless Bose shell in GA30 has log heat at least $c (L/\log L)^3$ on the second. Their **true** composition laws fail (8) and (9) respectively. For the second control $EF/r\to1$, so Markov on $r-F$ suffices. No Wilson likelihood asymptotic is presumed for a Gaussian. The same failures apply to experiments decoding those laws with vanishing error.
* One extra level of ratio $e^{-1/m^2}$ makes the zero probability at most $e^{-2}+o(1)$ on the first test however small its overlap. A second invariant does the same. A fixed finite list with positive physical energies passes at a sufficiently large fixed $A_0$. Many fast levels can still defeat this sufficient test as in OR263. Perfect recovery of the assignments has no implication for the heat by itself.
* In fact tensoring a Wilson path with **any** independent auxiliary normalized positive semidefinite transfer with nonnegative path kernel and finite heat at $M$ preserves the recovery argument. Use only the Wilson score. Each product cycle introduced in (6) has the extra auxiliary trace. On removing one or two labels, the trace of each affected auxiliary cycle can only increase when it shortens. If it disappears, its trace is paid by the new singletons. Thus the bounds after deletion still hold. This also supplies joint controls where actual decoding succeeds and (8) or (9) fails. Using only the identity assignment in a trace average would miss the entire distribution (6).

**Decision.** Retire the modulus bound (2) at these block lengths. Retain the maximizing assignment around the full period. For (9) attack the probability that at most $\exp(L^\delta)$ tracks close individually, under the positive symmetrized path itself. A local loss of assignment accuracy at the scale of (1) is much too small to decide that question. Neither (8) nor (9), vacuum uniqueness, an interacting total match nor the general Yang–Mills gap has been proved.

## 6. An obstruction to sampling the physical test

Return to the unit-step display $D_1$ on the $M$-circle. Take any stationary sequence of such displays, in the sense that every marginal has this exact law. There is no Markov or independence assumption. Suppose between consecutive displays there is a set of times with cyclic gaps at most $b_*$ on which the whole tuple of rows is unchanged. These times may vary arbitrarily by update, even as a function of both displays. With a common deterministic maximizing rule at each pair of times, the probability that the **cycle type** of the decoded composition ever changes in $J$ transitions is at most
$$
             C (J+1) M b_* r^2 e^{-c'W}.                             \tag{10}
$$
This includes simultaneous redraws of many disjoint short intervals. It concerns artificial sampling of the symmetrized trace. It gives no upper on the physical transfer gap.

Indeed, in a fresh sample with its conditional labels, the product of the labels on any one interval of length $b$ has exactly the joint law with the visible endpoints obtained by collapsing it to $D_b$. Integrating the interior rows gives $B^b$ on each strand and $(r!)^{b-1}$ factorizations for its prescribed net assignment. Thus the one-block error proof of (1) costs $C r^2 e^{-c'W}$ at this particular interval, also for the unit intervals. By union, except with probability $C M b_* r^2 e^{-c'W}$, the short-interval decoders all agree with the corresponding products of unit decoders. This consistency uses only the display. When both displays are consistent, compose at the unchanged times instead. Every factor agrees. Changing the starting time only conjugates the composition. Union over the path gives (10).

For $r\to\infty$ under (8), the probability $p$ of no decoded fixed labels stays bounded away from both zero and one by (7), (8) and $Z_M\ge1$. Independent endpoint displays disagree on this event with probability $2p(1-p)$. Thus any such stationary sampler still has joint endpoint law at total variation distance at least $2p(1-p)-o(1)$ from independence after $J=e^{o(W)}$ transitions. The same obstruction holds on an example with both outcomes of positive limiting probability even if its physical edge collapses. For instance if a base passes (8), append the collapsing bit above. The new heat remains bounded but is at least $2-o(1)$.

**Next comparison.** Attack the cycle weights by changing the composition over intervals with no surviving short mesh of common rows. A proof based on independent repetitions of a stationary local sampler would have to defeat (10) first. The remaining physical obligation is (8) or (9) with the stated limits and separate matching hypotheses.
