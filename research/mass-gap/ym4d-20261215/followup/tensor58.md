# TT58. The first excited direction in a thermal square root

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor58. Research from [6e6dd66](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f) and pending [TT57](tensor57.md), [SS57](sharp57.md), [PE57](period57.md). Same-family working arguments.

The sufficient information upper on opposite full rows rises from $0.1404188\ldots$ to **0.1618 nats**. The new cost reads the first excited singular value as well as the total heat. A separate bounded estimate reduces the multiplier on the sum of conditional triangular discriminations from 9 to **4**. Both estimates retain the true thermal weighting. We also give a way to estimate the information sum itself at fixed tolerance using nearly linear expected replication in the number of pairs of positions. The needed uniform dynamical upper at growing inverse coupling remains open.

## 1. A spectral estimate beyond the top singular value

Use the ordinary isotropic four-dimensional pure Wilson SU(2) law, normalized Haar, action $\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p)$, all temporal links integrated in the symmetric transfer $T$, $R=T/\|T\|$. At even $M\ge1024$, spatial side $n=4M$, use **one** true periodic path. Take $P$ to be the joint law of its two complete opposite spatial rows, with common marginal $p$. An alternative is the two opposite Gaussian cut labels at precision $\beta$ in PE57 §1. In either case write
$$
 S(u,v)=\sqrt{dP/d(p\otimes p)},\qquad
 I=\int S^2\log S^2\,dp\,dp,\qquad
 \rho=\|S\|,\qquad y=\rho^{-2}-1,\qquad K=I-\log(1+y).
$$
Here $S$ acts on $L^2(p)$, has Hilbert–Schmidt norm one and is positive semidefinite. Indeed changing back to reference measure unitarily gives the **entrywise** square root of the density, equal to $T^{M/2}/\sqrt{\operatorname{Tr}T^M}$ on full rows. PE57 replaces $T$ by $L^*L$ with the same nonzero spectrum. Thus $y=x_M=\operatorname{Tr}R^M-1$. The positivity premise is specific to these observations. Taking a marginal of a PSD kernel and then taking an entrywise square root has no such automatic justification.

Write $\lambda$ for the second eigenvalue of $S$, zero if absent. Then $K\ge0$ and
$$
 \boxed{\displaystyle
 \frac{\lambda^2}{\rho^2}\ \le\ 2(y+K/2)^2+4(1+y)K,\qquad
 x_{2M}\ \le\ y\min\{y,\,2(y+K/2)^2+4(1+y)K\}.}                 \tag{1}
$$
The second estimate follows by summing fourth powers of all excited eigenvalues divided by $\rho^4$, retaining their total squared weight $y$. This is useful when little information remains after paying for $y$ itself.

**Proof.** Let $\Delta=\rho-\langle1,S1\rangle\ge0$ and $U=\int(S-1/\rho)_+^2\,dp\,dp$, where the positive part is entrywise. Then
$$
                  U+2\Delta/\rho\le K.                              \tag{2}
$$
Indeed $2(t^2\log t-t^2+t)\ge(t-1)_+^2$ for $t\ge0$. Below one use $t\log t-t+1\ge0$, above one the difference has derivative $4(t\log t-t+1)$. Integrate at $t=\rho S$ and divide by $\rho^2$.

For any centered real unit $h$, put $m=\int |h|\,dp$, $z=m^2$ and $d=\langle h,|h|\rangle$. Then $d^2\le1-z$. The kernel $h\otimes h+|h|\otimes|h|$ is nonnegative with mean $z$ and squared norm $2(1+d^2)$. Therefore
$$
 \langle h,Sh\rangle+\langle |h|,S|h|\rangle
                \le z/\rho +\sqrt{(4-2z)U}.
$$
On the other hand, $0\le \rho-S\le\rho$ in operator order implies $\|(\rho-S)1\|^2\le\rho\Delta$. Expand $|h|=m1+(|h|-m)$ and use positivity of the last diagonal term to obtain
$$
 \langle |h|,S|h|\rangle\ge (\rho-\Delta)z-2\sqrt{\rho\Delta z(1-z)}.
$$
Combine the bounds, using Cauchy on the two square roots with budgets $U$ and $2\Delta/\rho$ in (2). This gives
$$
 \langle h,Sh\rangle
 \le \rho(y+K/2)z+\sqrt{(4-2z+2\rho^2 z(1-z))K}
 \le \rho(y+K/2)z+\sqrt{(4-2z^2)K}.
$$
The right side is at most $\sqrt{2\rho^2(y+K/2)^2+4K}$ by Cauchy. Min-max on the codimension-one subspace orthogonal to constants proves (1). We never assumed that the constant is the Perron vector.

**Fixed threshold.** If $I\le0.1618$, then $x_{2M}\le1/44$. For $y\le s=1/\sqrt{44}$ use $y^2$. Otherwise put $k=0.1618-\log(1+y)$ and $b=y+k/2$. On the remaining interval $s\le y<0.176$ one has $0\le K\le k<0.022$. The upper $y[2b^2+4(1+y)k]$ decreases, since its derivative is
$$
 2b^2+4yb b'+4(1+2y)k-4y<0
$$
by $0<b'<1$ and $b<0.187$. At $s$ it is below $0.022696<1/44$. [Rational enclosures](tensor58.py) use the positive series for $2\operatorname{atanh}(y/(2+y))$.

Thus an actual upper below 0.1618 on the **unchanged** two-cut integral PE57 (3) would suffice. Another sufficient input is TT57's $J=\sum E\log(1+C)$ on complete opposite rows with $J\le0.1618$, by the information chain rule there. The information itself can be much smaller than $J$. The estimate in (1) makes no assumption on the size of the multiplicity or the mass of a slow state.

## 2. A bounded estimate for two prefixes

Use TT57 §1, allowing also the complete opposite rows. Write $P$ for the two-record law, $Q$ for the product of its two marginals,
$$
 G(P,Q)=\tfrac12\int (P-Q)^2/(P+Q),\qquad V=\sum_{i,j} E\,G(f,g).
$$
At a pair of positions the prefix consists of both earlier lists, $f$ is the conditional joint density of the next two letters and $g$ the product of its conditional marginals. All averaged prefixes use $P$. As in TT57 independent leading forest letters can be omitted from the cost and kept in the conditioning. For strictly positive laws,
$$
 \boxed{\displaystyle G(P,Q)\le4V,\qquad
 \mathcal D\le1-(1-8V)_+^2,\qquad
 \frac1{1+x_M}\ge e^{-a_*}\big[(1-4V)_+^2-b_*\big].}            \tag{3}
$$
The second claim uses SS57's first inequality. For the third, $1-\int\sqrt{PQ}\le G(P,Q)$ by the scalar square-root comparison. Test the kernel $\sqrt P$ on the two square roots of the marginals and apply [BS56 §2](bounded56.md). Use its wall hypotheses and costs only for this last comparison, or use zero costs for opposite rows and PE57's exact pair. With vanishing wall costs,
$$
        \limsup V < [1-(1+s)^{-1/2}]/4=0.01695035\ldots
$$
suffices. The proof does not require the PSD premise of §1 for general wall observations.

### Two different costs before the last comparison

For positive $x$ put $\phi(x)=(x-1)^2/(1+x)$,
$$
 F_{a,b}(x)=
 \begin{cases}
 a\phi(x)&x\le1,\\
 f_b(x)=x-1+(x^{-b}-1)/b&x\ge1,
 \end{cases}
 \quad F_1=F_{1,3/2},\quad F_2=F_{8/3,3}.
$$
They are convex and continuously differentiable. For $x\ge1$, $f_b\ge\phi$ when $b\ge1$, since $f_b'-\phi'=4/(1+x)^2-x^{-b-1}\ge0$. For $D_F(x,y)=F(xy)-F(x)-F'(x)x(y-1)$ the two needed comparisons are
$$
           D_{F_1}(x,y)\le F_2(y),\qquad D_{F_2}(x,y)\le4\phi(y).     \tag{4}
$$
Indeed, if $x,xy\le1$, the remainder for $\phi$ is at most $\phi(y)$ since $4x^2(1+y)\le(1+x)^2(1+xy)$. If $x,xy\ge1$, the remainder is $x^{-b}f_b(y)$. For $y\ge1$, $f_b(y)\le(b+1)\phi(y)$ by the comparison of second derivatives $y^{-b-2}\le8/(1+y)^3$. For $y\le1$, $y^bf_b(y)\le(b+1)(1-y)^2/2$ by integrating $(b+1)y^{b-1}(y-1)$. Also $f_b(y)$ increases with $b$ for $y\ge1$ by its first derivative. These prove (4) in the two cases. For $x\le1\le xy$, add $f_b(xy)-a\phi(xy)$ to the remainder for $a\phi$. In the first comparison this correction is increasing on $[1,y]$ and in the second it is at most $(4-a)\phi(y)$.

For $x\ge1\ge xy$, put $w=xy$, $v^d=1/x$ with $d=2,1$ in the two respective comparisons. Write $c=1+1/b$. The remainder is
$$
 a\phi(w)-w+c+(y-c)v^{db},\qquad y=v^d w .
$$
It is at most $(a+c)\phi(y)$ on $[0,1]^2$. For a finite certificate multiply the difference of upper and remainder by $3(1+y)(1+w)$. Expand in the basis
$v^i(1-v)^{m-i} w^j(1-w)^{3-j}$ with $m=2d+db$. The coefficient matrices in increasing order starting at zero are
$$
 \begin{pmatrix}
 0&12&24&12\\0&84&168&84\\0&228&444&216\\5&320&565&250\\
 20&260&348&116\\30&134&84&4\\20&48&4&0\\5&10&0&0
 \end{pmatrix},
 \qquad
 \begin{pmatrix}
 0&27&49&22\\0&99&164&60\\0&126&178&44\\4&70&60&0\\
 8&24&0&0\\4&8&0&0
 \end{pmatrix}.
$$
These identities follow by expansion, or by the exact interpolation in the script. Since $a+c=8/3,4$ respectively, this finishes (4).

For a reference law $B$ and sampling law $A$, the prefix density ratio $x=dB/dA$ updates to $xy$ with $E_A(y\mid\text{past})=1$. Thus only the remainders contribute in expectation. Begin with $A=P,B=Q$, revealing all of $W$ then the letters of $Z$. Use $\phi\le F_1$ and the first inequality of (4). At fixed $Z_{<j}$ the resulting $F_2$ term is exactly the divergence of the joint $(W,Z_j)$ against its product law there, integrating $F_2$ of product over joint under the joint. Reveal $Z_j$ first and then $W$ in this inner comparison. Use the second inequality of (4). At each new letter averaging over $Z_j$ at the true joint prefix gives $4\int f\,\phi(g/f)$. Divide by two. This yields (3), retaining both conditioning laws. The improvement comes from letting the first comparison charge a different amount for an upward likelihood change and a downward one.

## 3. Replication on one circle

This part uses the link observations of TT57, including complete opposite spatial rows. Let $N\ge1$ count the charged cells and $B\ge1$ be the one-link cap in TT57 §2 or a larger explicit cap, $B=O((1+\beta)^{3/2})$. If $N=0$ both sums vanish. Use the exact real draw model of [SC56](cost56.md). At a fixed prefix $H$ write
$$
 f(u,v)=p(u)k(v\mid u),\qquad g(u,v)=p(u)q(v).
$$
Every $k(v\mid u)$ and $q(v)$ is a mixture of the full single-link density at $v$. A fresh completion at $H,X=u$, respectively $H$, followed by a uniform comparison with that single-link density divided by $B$, produces a coin with success probability $k(v\mid u)/B$, respectively $q(v)/B$. These coins use one completed circle each. In particular one need not pin both links on the same trial.

* To sample the posterior sign for $G$, draw $u\sim p$ once and use the mixture of $k(\cdot\mid u)$ and $q$ with equal probabilities for $v$. At fixed $u,v$ repeatedly propose a fresh fair sign and flip its corresponding coin above, until success. Its mean sign is $a=(k-q)/(k+q)$. Expected trials are $2B/(k+q)$ at that pair and **exactly $B$** after integrating $v$ even at fixed $H,u$. Independent repetitions at the same pair have conditional product mean $a^2$. The copied sign would give one. Both initial samples can be obtained by restriction of genuine completions, sharing the prefix.
* For TT57's $C$ draw $u$ from Haar and $v$ by a fresh completion at $H,X=u$. Evaluate the full single-link density at $X=u$ on a separate completion at $H,Y=v$. Its mean is $\int k(v\mid u)f(u,v)/q(v)\,du\,dv=1+C$ and it lies in $[0,B]$. Thus one geometric logarithm for $\log(1+C)$ uses at most $B$ expected trials, refreshing both pins as well as the completions. The crossed response is essential.

Here is an estimate of the **actual mutual information**, avoiding the replacement by $\sum E\log(1+C)$. At fixed $H$ set $L=\log(k/q)$ at the two letters and $r(l)=l-2\tanh(l/2)$. Then
$$
 \int f\log(f/g)=2G(f,g)+E_f r(L),\qquad r'(l)=\tanh^2(l/2).        \tag{5}
$$
Indeed $E_f a=G(f,g)$ by subtracting $\tfrac12\int(f-g)$. The second term is signed. With the cell uniform, prefix genuine and pair drawn under $f$, write $\mu=I/N$, $\nu=V/N$. The entropy chain rule on the same two prefix orders gives $\mu=2\nu+E_f r(L)$, where now all averages include the cell and prefix. We use $\nu\le\mu$ since $G\le\int(\sqrt f-\sqrt g)^2\le D(f\Vert g)$ by comparison and Jensen, and $E_f a^2\le2\nu$.

Choose $0<\epsilon,\delta<1/2$, $0<T_0\le1$, $A=\max(T_0,I)$. With probability at least $1-\delta$, the error in estimating $I$ is at most $\epsilon A$ using
$$
 \boxed{\displaystyle
 O\left(\frac{BN}{\delta\epsilon^2 T_0}
         \log^3\!\frac{128BN}{\epsilon T_0}\right)}                 \tag{6}
$$
expected original and conditionally pinned circle draws. For $V$ alone the same claim holds with $A=\max(T_0,V)$.

**Cost proof.** For $\nu$ apply [TT56 §3](tensor56.md) to the posterior signs above, unit agreement multiplier and threshold $T_0/N$. The sign square is estimated by the thresholded differences of sample means squared at levels $h_s=2^{-s}$ through $h_s\le\epsilon\sqrt{T_0/N}/64$, using an independent validation run. That bound costs $O(N\log^3(16N/(\epsilon T_0))/(\delta\epsilon^2T_0))$ sign or outer draws for error at most $\epsilon\max(T_0,V)/(4N)$ with failure at most $\delta/2$. The level sample counts are deterministic. Integrating the preceding expected posterior cost therefore multiplies by $O(B)$, even with a shared outer record.

For the remaining mean draw $(u,v)$ from $f$ at a genuine prefix. Given the pair, use independent sequences of the two coins above and count failures $A_k,A_q$ before respective successes. If $H_j=\sum_{i=1}^j1/i$, then $H_{A_q}-H_{A_k}$ has conditional mean $L$ and variance at most four by the geometric series in TT57 §4. These draws have expected total price $2B$ after averaging under $f$ at **each** $H$, since
$$
 E_f B/k=B,\qquad E_f B/q=B .
$$
The first follows by conditioning on $u$, the second by marginalizing it. The second need not hold at fixed $u$. Also $\Pr_f(L>t)\le B e^{-t}$ and $\Pr_f(L<-t)\le e^{-t}$ for $t>0$, by $k\le B$, the $v$ marginal and $E_f e^{-L}=1$.

Put $D=\log(128BN/(\epsilon T_0))$ and $h_s=2^{-s}$ from $s=0$ through the first $J$ with $h_J\le\epsilon/128$. At level $s$ write $h=h_s$. Take a median of independent group means of the harmonic differences, each group of size $\lceil32/h^2\rceil$, with $O(D)$ odd many groups so that the conditional probability of error over $h$ is at most $h_s^2T_0/(128ND^2)$. Chebyshev bounds each group error probability by $1/8$, and the probability of at least half bad groups among $l$ is at most $2^l 8^{-l/2}$. Write $\widehat L$ for the median. Use the score
$$
 Z_s=r\left(\operatorname{sign}(\widehat L)
              \min\{D,(|\widehat L|-h)_+\}\right).
$$
On success the argument has the sign of $L$ or is zero, with magnitude at most $\min(D,|L|)$ and shortfall relative to that minimum at most $2h$. Hence the error from the clipped true score is at most $2h a^2$ by (5), and $Z_s^2\le D^2 a^2$ since $|r(l)|\le |l|\tanh^2(l/2)$. On failure the clipped error is at most $2D$ and the square at most $D^2$. The remaining clipping bias is at most $2B e^{-D}$ by the tail estimates. At the last level these give bias below $\epsilon A/(4N)$.

To avoid paying final precision on every sample, telescope this second score as well. Put $Z_{-1}=0$, $v_0=D$, $v_s=h_s$ for $s\ge1$. On one common outer sample at level $s$ compute $Z_s-Z_{s-1}$, using fresh independent trials for both quantities. The second moment is at most $80v_s^2 A/N$. At zero use the preceding square bound on success and the stated failure probability. At positive levels the difference on simultaneous success is at most $6h_s a^2$ and $E_f a^4\le2\nu$. On failure bound its square by $4D^2$ and add both failure probabilities.

Use independent sample means across levels with counts
$$
 \left\lceil\frac{2560N(D+J)v_s h_s}{\delta\epsilon^2 T_0}\right\rceil .
$$
Their sum estimates $E_f Z_J$. Since $\sum v_s/h_s=D+J$, the variance is at most $\delta\epsilon^2 A T_0/(32 N^2)$. Chebyshev gives error at most $\epsilon A/(4N)$ with failure at most $\delta/2$. The expected draw price per difference is $O(BD/h_s^2)$ and $J=O(D)$. The cost of rounding up is $O(BD/\epsilon^2)$ by the geometric sequence. This proves (6) after including twice the estimate of $\nu$.

The $B$ charge is an average price in number of fresh conditionally pinned completions. It does not make them cheap. On $n=4M$ each such draw costs at most $O(Mn^3)e^{13\beta n^3}$ in expected operations by PE57 §3's two spatial bisections followed by full bisection. Fixed pins only remove integration variables and leave the same bound on every crossing factor. Repeating until an unusually unlikely letter is accepted can have a large conditional cost. Expected work over completed draws is bounded by summing the uniform mean price on the event that each fresh trial is reached. No simulation confidence level certifies an asymptotic dynamical upper.

## 4. Controls and the physical quantifiers

Use the bit $K_t=tI+(1-t){\bf1}(1-e,e)$ as half-period transition with $0<t,e<1$, and opposite-row masses $P_{ij}=(K_t)_{ij}(K_t)_{ji}/(1+t^2)$. Its excited heats are $t^2,t^4$ at $M,2M$.

* At $e=1/2$, $t=0.29$, direct information is $0.150871\ldots$. This passes (1)'s test while missing the earlier $0.140419$ information threshold. The actual excited heat at $2M$ is $0.00707281$. At $t=0.05$ even the bounded test in (3) passes. Both are fixed positive-energy examples at fixed physical duration.
* For $t\uparrow1$, $e\downarrow0$, thermal diagonal masses tend to $1/2$ each. Thus $I\to\log2$ and the one-cell $V\to1/3$. The stationary bounded test can have cost tending to zero because it sees the disappearing mass $e$. Independent fast observations cannot lower the full mutual information. For the reverse challenge $t\downarrow0$, $e=o(t^2)$, the last bit has $C\to1$ while its information vanishes by the vanishing marginal entropy. At $t=0.001,e=10^{-12}$, $I<0.000015$ and $C>0.99999$. This is a reason to estimate (5) on real prefixes. Replacing $f$ by $g$ also in the averaging of $B/k$ could be expensive when $k$ is very small.
* The constant in $G(P,Q)\le4V$ cannot simply be replaced by $4/3$. At $e=1/1000$, $t=7/100$, split bit zero as the symbol 00 and bit one uniformly among 01, 10 and 11. Read the first letter then the second on each side. This is a genuine complete-row thermal example outside Wilson. In the symmetric representation of the reversible bit, let $J$ send each state basis vector to the normalized constant on its block of symbols. If $D$ is the symmetric representative of $K_{t^{2/M}}$, use $JDJ^*$ as the one-step transfer. It is entrywise strictly positive and PSD. Its half-period power is $JD^{M/2}J^*$, so squaring the entries and normalizing splits each endpoint independently as claimed. For the resulting $4\times4$ probability table the script sums the four conditional costs exactly and gives $G(P,Q)/V=1.335929718\ldots>4/3$. This example was selected after a search over split laws. It demonstrates a real cost of the two prefix orders.
* The joint law can be encoded as $(b,b\oplus X)$ and $(b',b'\oplus Y)$ with independent uniform pads. Every unconditioned single-symbol comparison then vanishes. The last joint prefix recovers the entire binary divergence, showing why the full prefix charge is needed. In a genuinely massless comparison oscillator of lattice frequency $1/n$ on this shape, $x_{2M}=(e^{1/2}-1)^{-1}$ and the opposite-coordinate information is $-\log\tanh(1/8)$ as in PE57. Neither upper can pass.

Choose one sequence with $a\downarrow0$, $M\to\infty$, $aM\le D_0<\infty$, on the specified shapes. A strict limiting upper on the appropriate input of (1) or (3) yields $x_{2M}\le1/44$ eventually. Under [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), enlarge first at fixed coupling. Only with a nontrivial matched limit of means and reflected Grams on a total family and a strongly continuous reconstruction on that same system would the vacuum be simple and the norm factor on its full orthogonal complement be at most
$$
                     e^{-\tau(\log44-3.775)/(2D_0)}
$$
for each increment $\tau>0$, also after arbitrary waits. The missing dynamical estimate is, for example, $\limsup\sum E[2G(f,g)+E_f r(\log(k/q))]<0.1618$ for complete opposite rows. The bound $B$ alone controls only individual replication costs. Even the entropy upper before propagation in [EN57](enter57.md) still has spatial area order. Next test (1) on the integrated low projection in [AN57](annulus57.md) using its physical duration and aspect explicitly. Its area term cannot be dropped at fixed duration. Matching remains separate.

## 5. Primary readings and failed transfers

Reused [the code calculation](reading-openai.md) and read the following original OpenAI sources at d8a83e95. The reading covers selected arguments. The complete manuscripts were not verified. No unofficial mirror or number-theoretic conclusion is a premise.

* [Euclidean geometry, intro.tex 39–97](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L39-L97) assigns the shared $q$-label the normalized mean width times $\log_2q$. [curvature.tex 195–214](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L195-L214) proves the squared midpoint inequality by taking tangent rays, using Euclidean sectors and constraining the sum of the two angle cosines by the opposite rays. Our two tests of $h$ and $|h|$ are actual Hilbert vectors. Abstract spectral prices alone cannot track their mass. Every bit matrix $\sqrt P$ in §4 has the same full rank for $t>0$ and can be taken to the identity by invertible local maps, including for the examples on opposite sides of the threshold.
* [Arithmetic tensor geometry 2373–2458](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2458) assumes a modular spectral flat. For a product of shared labels the proof projects onto the target line by independent signs with a parity constraint and a common permutation per label. A Frobenius cosine $\gamma$ at power $b$ costs $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ sampled copies at relative precision $\epsilon$. Passing to one averaged functional first pays the separate widths for each test, then takes a product, then separates a compact convex hull. We kept the overlap shortfall in (2) on one circle. Applying a large-power overlap bound alone would lose the distinction between $\lambda$ and total weight. [Lines 1330–1387](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1330-L1387) require simultaneous wire inequalities for the modular points and a dyadic expansion. Real Wilson reweighting supplies no matching divisibility data.
* [Adelic comparison 393–451](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L393-L451) pays all expected local losses using one number-field height. [The tangent entropy proof 14326–14373](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14326-L14373) bins independent words at a rate below conditional entropy and uses dyadic balance to repair a small exceptional fraction. [The swap inequality 14509–14558](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14509-L14558) subtracts the baseline squared distance before integrating tails, since not every state has a uniform quadratic tail. Applying typical-word reasoning to strongly dependent Wilson links is unjustified. Our cancellation in (5) leaves a score of small derivative near zero and both tails are paid under the original law.
* [Simultaneous comparison 218–255](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L218-L255) compares all integral placed tensors using one realization before expectation. [Lines 4790–4878](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4790-L4878) decouple independent contexts by translating a tap until all output readings agree with zeroed inputs. [Lines 10289–10353](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L10289-L10353) attach both input differences to exchange products, requiring their windows to supply the full output energy in either summand. Under the thermal law an unobserved exterior remains shared until independent completions are actually drawn. The two integrations of $B/k$ and $B/q$ in §3 depend on having one joint law before changing either marginal.
* [Dedekind zeta application 3078–3176](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L3078-L3176) encodes an $n$-word by a grid of size $d^n$. Lagrange interpolation on a larger grid leaves a fresh diagonal label after the specialization. [The assembly estimate 7290–7394](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7290-L7394) charges the global carry separately, discards it before the lower estimate and then uses congruences depending only on earlier signals, leaving fresh variation at each position. [Lines 11427–11454](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11427-L11454) apply the excess upper and lower to a single family with $\lfloor\sqrt{\log m}\rfloor$ independent extra digits. Revealing a carry depending on future digits would disrupt the prefix comparison. The pad test in §4 is the finite conditional-law counterpart. We have no comparable independent surplus of physical labels after conditioning.

For context, T. S. Jayram's [2009 lecture, slides 31–33](https://www2.cse.iitk.ac.in/~fsttcs/2009/wapmds/slides/TSJayram.pdf) uses a cut-and-paste step for squared Hilbert distances in information complexity. Yihong Wu's [2024 notes, scribed by Max Lovig, Theorem 1 and Lemma 1](https://www.stat.yale.edu/~yw562/teaching/SDS677/chainrule-H2.pdf#page=2) give the factor-four **single** Hellinger chain via hybrid conditional laws, corresponding to TT57 (3). Here (4) pays four over **both** orders for a different divergence. The nested sampling construction uses the threshold method of TT56 §3 following Michael B. Giles. Searches of the default branch and open PRs for “triangular discrimination”, “conditional covariance” with “Wilson”, “assignment” with “prefix” and “mutual information” with “square root” returned no matches. External searches covered sequential Hellinger bounds, positive square-root kernels and spectral mutual information. No novelty inference.

Run `python3 -B tensor58.py | cmp - TENSOR58.txt`. The two polynomial identities, the numerical heat threshold and the split-bit comparison use rational arithmetic. The remaining finite diagnostics use direct floating two-state sums and the oscillator formula. They do not compute the large-volume thermal law.
