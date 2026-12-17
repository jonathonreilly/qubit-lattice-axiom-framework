# CP49. All exchange cycles through two common circles

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, period49. Exploratory calculation at [4e8129e4](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d). No measured premise, arithmetic input or independent verification. The upper for the Wilson population remains open.

## 1. Result

Keep the [DP48](det48.md), [PM48](pair48.md) and [LT48](lift48.md) model and hypotheses. Four-dimensional isotropic pure Wilson SU(2), half trace and Haar probability, stationary time first, even spatial side $n$, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j$ with $T=j/m\sim C_*\log L$. Keep the positive [MC35 §4](matching35.md) crossing, the same coupling and the [TH47 §§1–3](theta47.md) assumptions and reserve $Y=L^3(\xi_m^{(2)})^T$. Use the flat-neutral quotient in stationary coordinates $\pi$, true Perron normalization, $S=R^{j/2}$, $H=H_j=\operatorname{Tr}S^2$ including the vacuum, $D=H-H_{2j}$, $p=H_{2j}/H^2$, $c_3=H_{3j}/H^3$, $\lambda=r^{j/2}$ for the largest nonconstant eigenvalue of $S$, $\delta=1-\lambda^2$.

On independent actual neutral circles of period $j$ take opposite pairs with law $J=S(x,y)^2\,d\pi(x)d\pi(y)/H$. Use DP48's fully marginalized kernels, closure weights and six-assignment determinant $A$ on three circles, $X=E A$. Set $W_{ik}=S(x_i,y_k)S(x_k,y_i)/(S(x_i,y_i)S(x_k,y_k))$, $c_{ik}=\min(1,2W_{ik})$ and $B=B(W_{12})$ of DP48 at $t^2=1/2$. Increase the accepted fraction $c_{12}$ to a score $C\in[c_{12},1]$. Put
$$
 B_C=B+C-c_{12},\qquad Q_C=E(1-C).
$$
Then $0\le B_C\le1$ since $B+1-c_{12}\le1$ by the two branches of DP48. Its identity gives
$$
 X-E B_C=Q_C-2(p-c_3).
$$
For **any one** of the choices below the sufficient target is
$$
                X\le E B_C+o(\min(1,Y)).                         \tag{1}
$$
All are weaker than the original upper at this same threshold. No extra purity floor is needed.

* On the same triple take $C=\max(c_{12},c_{13}c_{32})$. Then (1) implies $H=O(1)$ and $\delta\gtrsim D$.
* Use the conditional cycle average of §2, at **all** lengths. With uniform share per split, (1) implies $H\le3+\sqrt5+o(1)$ and $\delta\gtrsim D^2$.
* Include every split at full price, giving a still larger score. Then (1) implies $H=O(1)$ and $\delta\gtrsim D^{5/2}$. More generally see (8) for the exponent at polynomial weight $h$.

All bounds use $D\gtrsim Y$ after heat is bounded. Hence $-\log\delta=O(\log L)$ and the [LW47](long47.md) implication applies. With its matching and positive-band hypotheses the original strongly continuous matched local system has a simple vacuum, and for **every** vector on its vacuum complement and **every** waiting time the surviving norm decreases by a factor at most $e^{-3\tau/C_*}$ on each fixed physical increment $\tau>0$. This is the full local conclusion sought in [GA30](activation30.md#limits-and-discrimination), conditional on the estimate and matching. It gives no uniform positive physical lower bound on the whole microscopic spectrum. No construction or coverage of further sectors is asserted.

## 2. The common period and the multiplicities

Fix the two root circles with pairs $(x,y),(u,v)$. For $q\ge0$ take $q$ additional independent circles and a single cycle $\sigma$ on the $q+2$ indices. Starting at root one, put $l$ of the extra indices before root two, $q-l$ after it. Conditional on the roots write
$$
 V_{l,q-l}=E\left[\prod_i \frac{S(x_i,y_{\sigma(i)})}{S(x_i,y_i)}\ \middle|\ (x,y),(u,v)\right]
   =\frac{S^{2l+1}(x,v)S^{2(q-l)+1}(u,y)}
          {H^q S(x,y)S(u,v)}.                                    \tag{2}
$$
Each interior $J$ cancels one denominator and leaves an $S$ in the chain. Powers mean composition. For each $l$ there are $q!$ orderings, so the uniform cycle has share $1/(q+1)$ at each split. No extra factorial appears. Every split has mean $H_{(q+2)j}/H^{q+2}$ by closing the two legs. Its raw permutation ratio has second moment one by changing the pairing, *before* conditioning. The left expression is unchanged by common row and column rescalings. The right expression requires the indicated $H$ and normalization for unequal lengths.

For any fixed $h\ge0$ let
$$
 \Gamma_h=2\sum_{q\ge0}2^q(q+1)^h\frac{1}{q+1}\sum_{l=0}^q V_{l,q-l},
 \qquad C=\min(1,\Gamma_h).                                       \tag{3}
$$
Take increasing partial sums before clipping, allowing $+\infty$. The direct term is $2W_{12}$. The share at each $q$ can also be replaced by **any deterministic probability distribution** over its splits. The proof charges each one on the same two roots. For $H>2$ set $\sigma_0=2/H$. The exact mean before clipping satisfies
$$
 E\Gamma_h\le\frac{2}{H}\sum_{q\ge0}(q+1)^h\sigma_0^q
$$
because $H_{(q+2)j}\le H$. In particular $1-Q_C\le2/(H-2)$ for $h=0$. Since $p\le1/H$, (1) gives the asserted heat bound by solving $1-2/(H-2)\le 2/H+o(1)$. For any fixed $h$ the upper on $E\Gamma_h$ tends to zero as $H\to\infty$, so heat stays bounded. Truncation at any length, even a changing length, suffices if (1) holds there.

At $h=1$ and uniform shares, for $H>2$ put $P=S(I-\sigma_0 S^2)^{-1}$. Then
$$
 \Gamma_1=\frac{2P(x,v)P(u,y)}{S(x,y)S(u,v)}.                    \tag{4}
$$
The independent choices of both leg lengths factor the double series. Positivity and Hilbert–Schmidt convergence justify this kernel identity almost everywhere. In (3) one can use exclusively the original common-period integrals. Applying a resolvent to a differently normalized transfer would not compute them.

## 3. One label works at every depth

Use the PM48 normalized positive and negative parts $g_i$ of a real $\lambda$-eigenfunction. They are disjoint nonnegative unit vectors, $Sg_i\ge\lambda g_i$. Independently mark a root with probability $\min(1,2\lambda g_i(x)g_i(y)/S(x,y))$ on its sign and thin to mass $b=\lambda^2/H$ per sign. Indeed its initial density dominates $(2\lambda S g_i(x)g_i(y)-\lambda^2g_i(x)^2g_i(y)^2)/H$, of integral at least $b$. This mark remains effective at arbitrarily small stationary weight.

It suffices to work when $\delta\le D/4$. Write the eigenvalues of $S^2$ as $1,1-\delta$ and a tail of sum $s$. Then $D\le\delta+s$, so
$$
 H-2\ge D-2\delta\ge D/2,\qquad
 \epsilon=1-\sigma_0\ge D/(2H).
$$
Put $\rho=\sqrt{\sigma_0}$, and
$$
 A_i(l)=S^{2l+1}g_i,\qquad T_i=(1-\rho)\sum_{l\ge0}\rho^l A_i(l),
 \qquad c=\lambda(1-\rho)/(1-\rho\lambda^2).
$$
Every later term satisfies $A_i(l+k)\ge\lambda^{2k}A_i(l)$. Consequently
$$
 A_i(l)\le\rho^{-l}\frac{1-\rho\lambda^2}{1-\rho}\,T_i
              \lesssim \rho^{-l} T_i,\quad
 T_i=cg_i+e_i,\ e_i\ge0,\quad
 \|e_i\|^2,\ \langle T_+,T_-\rangle\le 1-c^2\lesssim \delta/\epsilon. \tag{5}
$$
Indeed $\delta/(1-\rho)=O(1)$ by bounded heat. The common operator taking $g_i$ to $T_i$ is a self-adjoint contraction. Expand the norm for the first bound and apply Cauchy to the identity minus the square of that operator for the second. For the last use $1-c\le (1-\lambda)+\rho\delta/(1-\rho)$.

Label same-sign pairs by that sign. Label a mixed pair $(u,v)$ by the larger of $T_i(u)T_i(v)$, with fixed tie breaking. Let $E_*$ be the event of different labels and at least one mark. Inclusion-exclusion gives $\Pr(E_*)=2b(1-b)$, regardless of the masses assigned to the labels. On this event the cost of one orientation, first root marked, in $E[V_{l,q-l}1_{E_*}]$ is at most
$$
 \frac{2\lambda}{H^{q+2}}\sum_i\int_{\mathrm{label}(u,v)\ne i}
    S(u,v) A_i(l)(v)A_i(q-l)(u)\,d\pi(u)d\pi(v).                    \tag{6}
$$
Exactly one $S$ at each root is canceled. For the reverse orientation exchange the legs. Apply (5). With $T_i$ in the integral, the two same-sign terms cost at most $\sum_i\langle e_i,S e_i\rangle$. The mixed term has the smaller product, at most $\phi(u)\phi(v)$ with $\phi=\sqrt{T_+T_-}$. Its cost is at most $\|\phi\|^2=\langle T_+,T_-\rangle$. Thus (6) costs $O(\rho^{-q}H^{-q-2}\delta/\epsilon)$. Summation gives
$$
 E[C1_{E_*}]\lesssim \frac{\delta}{\epsilon}
        \sum_{q\ge0}(q+1)^h\rho^q\lesssim_h\frac{\delta}{\epsilon^{h+2}},
 \qquad Q_C\ge 2b(1-b)-O_h(\delta/\epsilon^{h+2}).                   \tag{7}
$$
The series bound follows by comparison to an exponential integral. Choosing a different adverse event after each split would not yield (7).

For completeness with $F(b)=2b(1-b)$, [PM48 §3](pair48.md) gives
$$
 F(1/H)-2(p-c_3)=\frac{2}{H^3}
 \left[(H-2)D+\sum_z z(1-z)^2\right]\gtrsim D
$$
in this regime. For $H\ge9/4$ use the first term. Otherwise $D\le2(H-2)$ and $s=H-2+\delta<1/2$, so the tail in the second term costs at least $(D-\delta)/2$. The change to $b$ costs $O(\delta)$. TH47's fast-band reserve and bounded heat give $D\gtrsim Y$ and $Y=O(1)$, hence (1) and (7) imply $D\lesssim_h\delta/\epsilon^{h+2}$. Use $\epsilon\gtrsim D$. If $\delta>D/4$ the conclusion already follows from bounded heat. In particular the formal divergence of (3) at $H\le2$ creates no false positive in this implication.

### A sharper power at the threshold

The coarse estimate (7) already suffices for the logarithmic window. For $H\ge9/4$, $\epsilon$ is bounded below, so it gives $\delta\gtrsim D$. In the remaining regime $2<H<9/4$, $\delta\le D/4$, we have $D<1/2$. We can further assume $\delta\le D^2$ since the claimed exponent is at least two. Use the same $T_i$, labels and event as before.

Let $P_2$ project onto the constant and the second eigenfunction. On its complement each eigenvalue $z$ of $S$ satisfies $z^2\le1/2$ by the tail bound $s<1/2$ above, whence $z^2\le 2D$. Thus
$$
 \|(I-P_2)g_i\|^2\lesssim\langle g_i,(I-S)g_i\rangle\le\delta .
$$
On $P_2$ the operator taking $g_i$ to $e_i$ has eigenvalues $1-c,0$, and on the complement it has norm at most one. Therefore
$$
 \|e_i\|^2\lesssim\delta+(\delta/\epsilon)^2\lesssim\delta,\qquad
 \langle e_i,S e_i\rangle\lesssim\sqrt D\,\delta+(\delta/\epsilon)^2.
$$
Write $P_g$ for the projection onto the span of the two $g_i$. Then $\|P_g-P_2\|_{\rm HS}^2=2\sum_i\|(I-P_2)g_i\|^2\lesssim\delta$. As $P_g$ does not cross signs and $\|S-P_2\|\lesssim\sqrt D$, the operator from minus to plus given by the restricted kernel $1_+S1_-$ has norm $O(\sqrt D)$.

For the mixed orientation $u+$, $v-$ we need the smaller of $T_i(u)T_i(v)$. Applying Cauchy directly to the forward and backward products can lose a fourth root of $D$. First remove one explicit constant from each error. Put $d_i=(S-\lambda)g_i\ge0$. It has integral at most $\delta$, norm at most $\sqrt\delta$ by expansion, and zero projection on the chosen second eigenfunction. Telescoping each odd power gives
$$
 e_i=\sum_{k\ge0}a_k S^k d_i,\quad
 a_k=(1-\rho)\sum_{2l\ge k}\rho^l\lambda^{2l-k}\le1,\quad
 \sum_k a_k\le(1+\rho)/(1-\rho).
$$
Set $b_i=\int e_i\,d\pi=O(\delta/\epsilon)$ and $r_i=e_i-b_i1$. For opposite signs $i,j$ and each fixed positive integer $N$ we have
$$
 \int g_j |r_i|\,d\pi\lesssim_N \delta+\sqrt\delta\,D^{N/2}.
$$
Indeed for $k<N$, $0\le\langle g_j,S^kd_i\rangle\le\langle g_j,S^{k+1}g_i\rangle\le1-\lambda^{k+1}$ by Cauchy for $I-S^{k+1}$ and $S^{k+1}g_i\ge\lambda^{k+1}g_i$. Centering each such term adds at most $\delta$. For $k\ge N$ the centered $d_i$ lies outside $P_2$, where $\|S\|\le\sqrt{2D}$ and also $\|S\|\le1/\sqrt2$. Cauchy and the geometric tail give the second term. Only a fixed number of early iterates are charged in the weighted integral.

On this orientation,
$$
 T_+(u)T_+(v)\le e_+(u)e_+(v)+b_+g_+(u)+g_+(u)|r_+(v)| ,
$$
and likewise for the minus sign with $u,v$ interchanged. To bound the smaller product, add the first two terms from both bounds and take the smaller of their last terms. Integrated against $S$, the two double errors cost $O(\sqrt D\,\delta)$ by the restricted operator norm. The constant terms cost $O(\delta^2/\epsilon)$ because $\int_{+,-} S(u,v)g_+(u)\,d\pi^2\le\int d_+\,d\pi\le\delta$ and likewise in reverse. The remaining minimum is bounded by
$$
       \sqrt{g_+(u)|r_-(u)|}\sqrt{g_-(v)|r_+(v)|}.
$$
Applying the same restricted norm and the weighted integral just proved costs $O_N(\sqrt D(\delta+\sqrt\delta D^{N/2}))$. Reverse the signs for the other mixed orientation.

Use this in (6) with the sharper same-sign bound. For fixed integer $N>h+2$, $2\sqrt\delta D^{N/2}\le\delta+D^N$. Using $\epsilon\gtrsim D$, the term $D^{N+1/2}/\epsilon^{h+1}$ is $o(D)$ as $D\to0$. Away from zero (7) already suffices. Consequently
$$
 D\lesssim_h \delta + \epsilon^{-h-1}
    \big(\sqrt D\,\delta+(\delta/\epsilon)^2\big)
 \quad\Longrightarrow\quad
 \delta\gtrsim_h D^{\max\{h+3/2,\ h/2+2\}}.                         \tag{8}
$$
One of the three terms must pay a fixed fraction of $D$. Retaining the same-sign square separately matters at $h=0$.

The fractional comparison of [DP48 (2)](det48.md) also works with $E B_C$ replacing $Z$ and these same conclusions. Under its purity floor, $H$ is bounded. If (8) fails along a subsequence with vanishing ratio then $\delta=o(D)$ and every error just estimated is $o(D)$, giving $Q_C\ge F(1/H)-o(D)$. In the notation of DP48 §2 this gives $X-E B_C\ge (1-s)X/3-o(D)$ with $X\gtrsim D$ and $\limsup s\le b_0$ for its parameter $0\le b_0<1$. This contradicts the assumed fraction above $(2+b_0)/3$. For the triangle use its $O(\delta)$ estimate below against $\delta=o(D)$.

## 4. A shorter alternative and the price of conditional sampling

A different use of the same three circles needs no further marginalizations beyond the DP48 entries. For the triangle choice in §1,
$$
 E[W_{13}W_{32}\mid (x,y),(u,v)]
       =\frac{S^2(x,u)S^2(y,v)}{H S(x,y)S(u,v)}.
$$
The shared third pair cancels **both** its kernel factors. It does not give independent edges. The success mean is at most $2p+4c_3$ by $C\le2W_{12}+4W_{13}W_{32}$, yielding bounded heat under (1). If $\delta<1/2$ take $T_i=S^2g_i$ in the mark proof. It dominates $\lambda Sg_i$ and $\lambda^2g_i$. Both norm bounds in (5) are now at most $1-\lambda^4\le2\delta$. Formula (6) for the two displayed terms thus gives $E[C1_{E_*}]\lesssim\delta$. This proves $\delta\gtrsim D$ by the same charge argument. Larger $\delta$ is immediate. For uniform log-entry error $d$, the triangle score changes by at most $8d$ by telescoping its clipped factors.

For a finite cap $M\ge1$ in (3) keep $2W_{12}$ exact. Write $N_M=2\sum_{q=1}^M2^q(q+1)^h$. Draw $q$ with probability proportional to its coefficient, then the split by its shares, then $q$ **fresh** circles for the raw ratio in (2). Average $N$ such ratios with the same two roots, multiply by $N_M$, add the direct term and clip at one. The mean accepted fraction is biased **downward** by concavity, with absolute bias at most $N_M/\sqrt N$ by conditional variance, the unconditional raw second moment one, and Lipschitz clipping. Using this smaller mean in (1) is conservative even with $N=1$. Independent outer groups, each of cost at most $3+NM$ circles, give the [DP48 §3](det48.md) bounds for bounded nonnegative scores, including its fixed-slack comparison when using that separate purity hypothesis. At fixed absolute tolerance $u$ simple Chebyshev costs $O(u^{-2})$ outer groups at fixed confidence. Uniform log-entry error $d$ perturbs the clipped cycle sum by at most $2(M+2)d$ because every positive ratio has at most $M+2$ factors on each side. For $H>2$ the loss from truncation is at most $(2/H)\sum_{q>M}(q+1)^h(2/H)^q$. It is not uniform near two. These prices omit the cost of actual Wilson draws and of computing exact marginalized arcs. There is no assertion of efficient sampling.

## 5. Adverse examples and next step

### Sharp powers in two comparison semigroups

For $h=0,1$ take the uniform shares in (3) and two independent fair signs with half-period eigenvalues $\lambda=\sqrt{1-\delta}$ and $w=\sqrt{s/2}$, where $s\downarrow0$ and $\delta=\kappa s^{2+h/2}$, $\kappa>0$ fixed. Each sign is a positive Markov semigroup, with kernel $1+zxy$ for parameter $z$. This is only an algebraic comparison to (1). With $s=2e^{-ET}$ the second energy is fixed and the first tends to zero. We have $H=(2-\delta)(1+s/2)$, $D\sim s$, $1-2/H\sim s/2$, $2(p-c_3)=1/2-s/4+o(s)$ by the two spectra. On different diagonal slow signs at the two roots, an event of probability $1/2+O(\delta^2)$, the denominator $S(x,y)S(u,v)$ is $4(1+O(\sqrt s))$. For leg $l$ the crossed slow factor is $1-\lambda^{2l+1}=(l+1/2)\delta+O((l+1)^2\delta^2)$ and is at most $(2l+1)\delta$. Each fast factor is $1+O(\sqrt s)$ uniformly. The split average of $(l+1/2)(q-l+1/2)$ is $q^2/6+O(q+1)$. Hence on this event, uniformly,
$$
 \Gamma_h\sim \frac{\delta^2}{12}\frac{(h+2)!}{(1-2/H)^{h+3}}
  \sim
  \begin{cases}
   (4/3)\kappa^2 s & h=0,\\
   8\kappa^2 s     & h=1 .
  \end{cases}
$$
Here differentiating the geometric series sums each polynomial moment. The product Taylor error is bounded by $O(\delta^3(q+1)^3)$ before the weights since each exact slow factor is at most $(2q+1)\delta$, giving relative error $O(\delta/(1-2/H))$. Equal diagonal slow signs accept directly for small $s$, and the remaining pairs have probability $O(\delta^2)$. At $\kappa=1$ both tests therefore pass with slack of order $s$. Those powers of $D$ in (8) cannot be reduced on the basis of the scalar tests and Markov semigroup structure alone, even assigning an abstract reserve of order $s$. This says nothing about the Wilson geometry or its calibration.

### Other controls and open estimate


* A search with a lone two-state sign failed to separate the direct and triangle tests. In fact $X=0$ at rank two, so every nonnegative price passes. On three equiprobable states take $S=zI+(1-z)P_1$ with $z=3/4$, positive with positive time subdivisions. Then $H=17/8$. The exact direct $Q=1660/2601$ exceeds $2(p-c_3)=4329/9826$. Yet (3) gives $Q_C=0$ already at cap 12 with uniform shares and $h=0$, or cap 4 with $h=1$. At $z=7/20$ the triangle passes strictly while the direct comparison fails. These separate the finite tests only.
* Tensor the first example with a sign of stationary weights $(1-\eta,\eta)$, $0<\eta<1$, and physical energy $e^{-L^2}$. Then $H\to17/4$, $\delta\to0$ and $D$ stays bounded below. Equation (7) and the positive charge exclude (1) for every fixed $h$, uniformly even as $\eta\downarrow0$. For a lone sign without reserve this inference is unavailable. The free massless Bose comparison with zero oscillator removed has $\log H\gtrsim(L/\log L)^3$ by the mode cube of GA30. Here $E C\to0$ and the target fails. Reusing the same circle for both roots gives $W=1$ and destroys this check.
* [Exact rational controls](period49.py) and [output](PERIOD49.txt) enumerate all conditional cycle splits through two extra circles and the two raw moments, including a nonuniform law, and the shared triangle. The hidden-sign test uses the four spectral projectors in (4). All comparisons are rational, selected outputs rounded. No Wilson simulation.
* **Open estimate.** For $2<H<7$ and the unchanged Wilson crossing, first try to bound the integral of $(1-2P(x,v)P(u,y)/(S(x,y)S(u,v)))_+$ under $J^2$ by $2(p-c_3)+o(\min(1,Y))$. One must also bound heat to enter this interval or prove (1) over all $H>2$. The full split score has $E C\le2H/(H-2)^2$, already incompatible with (1) along $H\ge7$. The part $H\le2$ needs no integral estimate for the gap implication. The elementary Wilson lower $W\ge e^{-12\beta n^3}$ of LT48 §5 does not control the relevant tail. The series changes the test but does not supply that missing estimate.

## Sources and scope

Reused [reading-alpoge.md](reading-alpoge.md) separately from the OpenAI work and the [round 48 handoff](sources48.md). Searched main and open PRs for Wilson circle determinant multiplicity, Wilson swap purity and Yang–Mills mass gap. The open-gate and truncated strong-coupling hits gave no input. A literature search for Wilson replica swaps, Markov permutation overlap and iterated theta lifts located the following primary passages. No external theorem is used.

* Levent Alpöge's [original outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 n. 4 and 4 items 7–16, suggests charging every lift and comparing periods before averaging. The outline qualifies its own timeline. A distinct **rewritten compact edition** at lsernau/grh-lean 72fead102f663d5c7a407964a13dc0cf9d977207, [SeesawTheorem.lean 81–154][see], uses reciprocal cover multiplicity at each finite cut, reindexing for invariance and one scalar before the twist choice. [RowVolume.lean 23–58][vol] factors the chain's Gram determinant with an extra scalar. [LongForms.lean 19–71][long] prices completion and the index and combines opposite height ratios, [Main.lean 121–145][main] charges the missing dimensions before canceling the main term. This is a reading of the indicated steps, not a certification or a claim that the rewriting is identical to the November archive.
* Separately, the December Alpöge–Anonymous–Claude [source distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read the **unofficial mirror** Deicyde/alpoge-dec14 at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. [M01532 lines 27–152][fiber] including the rest of w171363 maps primes by contraction, identifies each fiber both ways, equalizes the residue degree by Galois symmetry and sums the resulting constant. [M48539 lines 13–64][share] normalizes the shares and the fixing-subgroup restriction. [M98999 lines 46–129][cut] prices a tail and a displacement separately. Here (2) counts the ordering fibers directly and (5)–(7) keep one choice of labels for every split. No archive comparison or local Lean replay, no imported divisibility or automorphic assertion.

[see]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Seesaw/SeesawTheorem.lean#L81-L154
[vol]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Rows/RowVolume.lean#L23-L58
[long]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Endgame/LongForms.lean#L19-L71
[main]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/New/Main.lean#L121-L145
[fiber]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M01532.lean#L27-L152
[share]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48539.lean#L13-L64
[cut]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L46-L129
