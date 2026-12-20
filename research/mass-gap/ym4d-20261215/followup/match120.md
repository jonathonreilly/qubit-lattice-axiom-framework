# NC120. Neutral heat, rare observations and stationary cylinders

Working argument, same model lineage, independent check open. Inputs from the pinned round 119 branch. No experimental assumptions. Use ordinary isotropic four-dimensional pure SU(2) Wilson action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, probability Haar, both magnetic halves, all time links, true Perron division. Let $m$ be dyadic, $s=m^{12}$, $S=s/m$, $R$ the periodic spatial transfer, $Z_b=\operatorname{Tr}R^b$, $P_0$ the flat center average, $Z_b^0=\operatorname{Tr}(P_0R^b)$ and $r_*$ the top below one in the neutral block. Use $P$ for the ordinary four-cube, $\pi_i$ for the stationary infinite cylinder with coordinate $i$ as time, $\pi=\pi_0$ (here subscript zero on $\pi$ denotes time, not charge).

## Statement

At one coupling sequence suppose
$$
 G=\log Z^0_{2d}\le S^{\delta+o(1)},\quad 2d/m\sim C\log S,\quad
 -m\log r_*\ge c S^{-a},\quad v=m S^a,\quad C,c>0,\quad a,\delta\ge0 .
$$
Choose $K$ with $\log m\ll K$ and $K S^{\delta+\eta}=o(s/v)$ for some $\eta>0$. Here $\ll$ in this condition means little-oh. On the stationary cylinders the entire centered reflected completion of buffered local gauge-invariant families with bounded raw second norms and suprema $\le e^K$ has edge at least $(3-\delta)/C$, including simplicity. Constant factors in $K$ are harmless. This requires no lower estimate on charged leaders. The heat hypotheses remain open. Without a signal this result permits a trivial complement.

For every buffered family bounded only in raw second norm, a sufficient condition is $\beta m^3=O(K)$, by replacing a reading by its conditional expectation given the exterior of a slightly larger box still in the future. The finite Gibbs rule gives the same reflected vector as every past test is exterior, raw contraction, and supremum at most $\exp(O(\beta m^3))$ times raw norm by changing the crossing faces and normalization. Thus at $\beta\le O(m^{25/4})$ one may use $a+\delta<7/44$. At the gated CQ111 crossing the bounded motion transfers by NZ119. One can instead use the ungated finite prescribed rectangle variant of GM119 with the RL111 §2 high endpoint $m^{25/4}$ (drop the rectangle by GM119 (4), also against the bounded exterior multiplier). The gated signal has the adverse running constraint GM119 (3). At RC113 with the ungated GM119 choice and only $O(m^8)$ upper, use the statement with $K$ or a sharper clipping estimate.

This is cylinder matching across directions on bounded physical windows, including rare families at the specified amplitude. It does **not** assert relative agreement with ordinary four-tori or infinite-volume Gibbs laws for rare readings. For bounded families the volume-first assertion of NZ119 still applies. Take all fixed-delay Grams on the cylinders in one common limit before testing arbitrary waits. A hidden charged level can prevent full finite-volume relaxation.

## 1. Comparing directions by diagonal copies

Take $a>0$ by weakening it slightly if needed. NZ119 (2) bounds every charged second level by $1-(1-r_*)/4$. Retain the ground and each charged leader with $-\log\lambda_q\le c_0/v$ for small enough fixed $c_0>0$. They are simple, real, and fixed by even shifts. On the remainder
$$
 \|Q_l\|\le e^{-c_0 l/v},\qquad
 \|Q_l\|_1\le 8\exp(G-c_0(l-2d)/v),\quad l\ge2d ,
$$
where $Q_l$ is the remainder of $R^l$. At every fixed fraction of $s$ this is $O(\exp(-c' s/v))$. Write $\varepsilon$ for such errors, allowing constants to decrease. In particular $1\le Z_s\le8+o(1)$.

For any nonnegative gauge-invariant mark $H$ commuting with flat signs as below, in a common slab of width $w\le s/8$ in axes $i,j$,
$$
 \pi_i H\le \sqrt8\,\pi_j H+\varepsilon\|H\|_\infty .                 \tag{1}
$$
There is no smoothness condition. Insert two copies in $P$ separated by $s/2$ in both coordinates simultaneously. Multiply the expectation by $Z_s$. In axis $i$ it equals
$$
 \sum_q (\lambda_q^{s/2-w}h_{q,i})^2+O(\varepsilon\|H\|_\infty^2),\qquad
 h_{q,i}=\langle f_q,K_H f_q\rangle ,
$$
for orthonormal retained real eigenvectors and the usual stationary insertion kernel. Here require $H$ to commute with flat signs at the two slab ends in each used axis. This holds for all gauge-invariant marks in a contractible box with a spare cut per transverse direction, and sums of such marks. A cut can be moved off the support and slid through the slab, as in NZ119. Thus no cross-character terms occur. The same expression holds in axis $j$. The ground term is $(\pi_i H)^2$. Each $|\lambda_q^{s/2-w}h_{q,j}|\le\pi_j H+\varepsilon\|H\|_\infty$ by writing the character trace at period $s/2$ as a signed average of nonnegative twisted integrals, dominated by their all-positive average, the neutral trace. Remove the remainder on both traces by the long arc. This proves (1).

For $n$ fixed even copies use widths $\le s/(4n)$ and common even spacings near $s/n$ summing to $s$. The leading sum is $\sum_q(\lambda_q^{s/n-w}h_{q,i})^n$. Bound at the shorter integer period $\lfloor s/n\rfloor$ and use $\lambda_q\le1$. Thus (1) holds with $8^{1/n}$, with constants depending on $n$. Sending $n$ to infinity **after** refinement gives agreement of nonnegative tests of bounded expectation on one cylinder with log-amplitude $O(K)$, by both inequalities. Use squares and polarization for products, including absolute second-norm comparisons. Spatial reflection and parity images between distinct cylinders follow by signed coordinate symmetry and these comparisons.

Two useful variants for $H\ge0$ in a slab of width $\le s/4$ use the ordinary torus and CR113's tilted torus of time length $s/2$ with closing translation $V$ by $s/2$ in one spatial direction. Their *unnormalized*, Perron-divided integrals are at most $8\pi_i H+\varepsilon\|H\|_\infty$, by inserting the neutral average on the unmarked arc. No condition on charges of $H$ is needed here. For the tilted axial reflected product of $A$ with itself with total width at most $s/4$, the unnormalized integral is at least
$$
 \|[A]\|_{\pi_i}^2-\varepsilon\|A\|_\infty^2.                      \tag{2}
$$
Indeed its retained outer terms are $\lambda_q^{s/2-2w}\|K_A f_q\|^2$ since $V f_q=f_q$ for the even shift. Only the remainder can contribute negatively. This is why positivity of an arbitrary shifted partition would not suffice.

## 2. A Gram estimate and the strips

Use fixed dyadic stride $l=wm$ larger than the physical widths of a centered real $F$ of raw norm $\le1$ on $\pi$, with $\|F\|_\infty\le e^{O(K)}$. Set $J=s/l$. Take $U=b\prod_{j=1}^3(1-W_j)F$ with spatial stride shifts $W_j$ and small absolute $b$. Its raw translation Gram on **any** rectangular portion of the three-dimensional spatial stride grid of widths $\le s/32$ has norm $\le1$ on any cylinder. To see this test a coefficient array of second norm one. Transfer the squared sum by (1) to the first differenced axis. There, on each parity of $F$ in its width $l$ the conditional raw spectral law of MA63 (4) has density $\le C/\sin^2(q/2)$ off zero in this axis. This identity uses only axial stationarity, reflection and the positive contraction, so it holds also with periodic transverse labels. The atom at zero is killed. For general $F$ bound the square by twice the sum of parity squares, integrating the coordinate by Parseval. The two transverse marginals add to that of $F$ since the parity reflection commutes with transverse translations. Repeat for each difference using (1) on every remaining coefficient slice. All costs of suprema times $\varepsilon$ vanish after polynomially many terms. The final sum is bounded by a constant times the initial squared coefficient norm before choosing $b$.

In addition the raw stride law on $\pi$ gives vanishing limiting mass to every coordinate hyperplane. Here are details to handle shrinking angles and varying amplitudes. Use the dyadics of CR113 §5 with $g=J(1-r_*^l)\to\infty$, $L_*\le J/\sqrt g$ maximal dyadic, and in any coordinate $j$ put
$$
 F_L=L^{-1}\sum_{b=0}^{L-1} W_j^b F,\qquad Y_L=(1-W_j^L)F_L.
$$
The raw spectral measures of $Y_L$ at stride $Ll$ summed over $L$ are bounded by telescoping on each cylinder. Any joint weak limits across cylinders are mutually dominated within factor $\sqrt8$ by (1) on squared trigonometric polynomials at these strides followed by uniform approximation. Their supports fit because each polynomial is fixed and $L_*l=o(s)$. Errors sum over $O(\log S)$ scales harmlessly.

For the parity splits use $F_{\pm,i}=(F\pm J_iF)/2$ with $J_i$ the reflection at the midpoint of the stride cell in axis $i$. For $i\ne j$ the split commutes with the formation of $Y_L$, then translating by $(L-1)l/2$ in axis $i$ gives midpoint parity in the $Ll$ cell. For $i=j$ averaging the parity pieces into $F_L$ gives midpoint parity there by reversing the $L$ translates. The stride $l$ is even.

On the cylinder in axis $i\ne j$, the sum has conditional density in $p_i$ bounded by a constant when $p_j$ stays in a compact interval away from zero. Apply CR113 §5's filter to $Y_L$ with fixed even $N$, then let $N$ increase after taking limits. The diagonal Cauchy estimate on the tilted torus uses its raw squared norm, bounded in sum by the first variant after (1). The full-series cancellation there is unchanged and the Taylor tails cost a fixed decaying geometric factor. Use (2) to retain the ground spectral measure directly. Hence the same bound uniform in $N$ on
$\int\lambda^{6+N}|1-e^{ip_j}/2|^{2N}p_N(\lambda)^2\,d\nu$
holds, with $\nu$ the sum-limit of stationary reflected measures in axis $i$. The amplification excludes $\lambda$ near one on this interval. Use parity in $i$ to get the raw Fourier coefficients as in MA63 (3), and sum the geometric bounds. For unrestricted $F$ one may split separately into two midpoint parities in $i$, using Cauchy and the addition of their transverse marginals. Thus the claimed density upper is relative to the transverse marginal. By comparability between cylinders the same domination holds in every other cylinder with a fixed constant. Indeed on the interval in $j$, $\rho_i\le C\,{\rm Haar}_i\otimes\rho_{i,\perp}$ and mutual domination by $\sqrt8$ give $\rho_0\le8C\,{\rm Haar}_i\otimes\rho_{0,\perp}$ there. Apply the three bounds to the same $\rho_0$. Removing the three interval restrictions successively gives $O_I(\eta^3)$ on $p_j\in I$, $|p_k|\le 2\eta$ for $k\ne j$, for fixed $I$ away from zero. The single-scale argument with $F$ gives zero mass on any coordinate hyperplane away from the common origin.

For a shell $\eta/(2L)<\max|q_k|\le\eta/L$ where $j$ is largest, pass from $\pi$ to $\pi_j$ before the angular comparison. Smooth the indicator of its $\eta/(10L)$ neighborhood by product Fejér kernels of degree $\lfloor J/100\rfloor$ in each original stride angle. This is a positive mixture of squared translation polynomials to which (1) applies. On the shell the smoothed test is at least $1-O(L/(J\eta))$ and outside the twice enlarged set it is at most $O(L/(J\eta))$, by the one-dimensional sine formula. The sum of tails is $o(1)$ for fixed $\eta$. In the enlarged set $\eta/(4L)\le |q_j|\le 2\eta/L$ and all other angles have modulus $\le2\eta/L$. Split into $j$ parities first on $\pi_j$. The averaging multiplier for $F_L$ is bounded below there. MA63 (5) on that cylinder, applied at stride $Ll$ to the midpoint parity of $F_L$, costs $C/\eta$ after integration, comparing to $p_j\in I=[\pi/2,2\pi/3]$, other angles $\le2\eta$. There invert the difference of $Y_L$ at bounded cost. The summed estimate above also applies to these two parity inputs separately. Thus the total shell mass is $O(\eta^2)$ in upper limit. The remaining central cube costs $O(1/[L_*(1-r_*^l)])=o(1)$ by averaging the original centered $F$ along stationary time, using neutral endpoints and the geometric series. This proves the strips.

## 3. Even words in the ordinary trace

Repeat AP118 §2 with slabs in axis $x=1$. Take $L$ the first stride multiple above $vK\log m$, $N=\lfloor s/(128L)\rfloor$, and use $N$ slabs of width $2L$ with gaps at least $L$, all in an interval shorter than $s/16$. In each offer a constant and $D$ translates of $U$ using consecutive stride positions in the slab and intervals of width $s/64$ in both other spatial directions, maintaining margins. Thus $ND\asymp_w S^3$, $G=o(N)$ and $NK=o(s/v)$. Write $f_i$ for each product choosing one option per slab, with $r_i$ occupied slabs.

On $\pi_x$ their raw Gram has norm $\le1+o(1)$. Indeed each slab insertion commutes with flat signs, so **only neutral states occur** between the Perron endpoints. Its singleton Gram with the constant adjoined has norm at most one by §2 and centering of $U$ by translation. Expand every gap into the ground line and the neutral remainder. For $k\ge1$ remainder gaps there are at most $2k$ incident slabs. As in AP118 (5) bound each entry on these runs by the insertion suprema times the norm decays, then pay dimension $(D+1)$ per incident slab. The total is bounded by
$$
 \sum_{k\ge1}\binom Nk\big[(D+1)^2 e^{O(K)-cL/v}\big]^k=o(1).
$$
By the positive raw torus upper following (1), the Gram on $P$ has norm at most $8+o(1)$. Apply that estimate to squares of linear combinations with unit coefficient norm. Their suprema are at most $(D+1)^N e^{O(NK)}$, absorbed by the long-arc error.

Put $H=(\theta U)\tau_{2d}U$ and $c_d=\pi H$. It suffices to work on indices with $c_d\ge S^{-4}$. By ordinary axial reflection, keeping the ground outer term,
$$
 p=P H\ge c_d/Z_s .
$$
For every word with **even** $r=r_i$,
$$
 P[(\theta f_i)\tau_{2d} f_i]\ge(1-o(1))p^r                         \tag{3}
$$
uniformly. To prove this insert the $r$ translated copies of $H/p$ in axis $x$. Each occupies a width $w_0=O(m)$ and has norm bound $e^{O(K)}$. Set
$$
 a_q=\lambda_q^{-w_0}\langle f_q,K_{H/p}f_q\rangle,
 \qquad b_q=\lambda_q^s/Z_s .
$$
The $f_q$ here are the retained eigenvectors of §1. Translations transverse to $x$ preserve each diagonal entry by simplicity and translation covariance. Translation along $x$ changes the gaps only. Each insertion preserves character. The leading sum is $M_r=\sum_q b_q a_q^r$, with $M_1=1+O(\varepsilon e^{O(K)})$. Since $\sum b_q\le1$, augment by zero and use Jensen to get $M_r\ge1-o(1)$ uniformly for positive even $r$.

For clarity, the absolute expansion error is $o(1)(1+M_r)$. In a retained character divide its transfer by $\lambda_q$, extracting $\lambda_q^s$ and likewise dividing each insertion by $\lambda_q^{w_0}$. The remaining levels in that character have ratio $\le e^{-c_1/v}$ for some $c_1>0$ by choosing $c_0$ strictly smaller than the second-level loss constant in NZ119 (2). In a proper term with $k$ remainder gaps at most $2k$ insertions are nonsingletons. Their costs are $e^{O(kK)}$, the remaining diagonal product bounded by $\max(1,|a_q|)^r$. Summing the binomial estimate gives the stated error. In terms with no retained gap, including characters without any retained leader, use the original remainder norm on all gaps and trace norm once. Their total costs $O(\exp(G+O(NK)-c_0(s-rw_0-2d)/v))=o(1)$. This proves (3), also trivial at $r=0$. No positivity of the individual charged diagonal entries was assumed.

Finally use ordinary time $t$ of the four-torus. For the common slab width $w_t=O(m)$ of the words, the matrix columns indexed by words with entries
$$
 Z_s^{-1/2}(K_{f_i})_{ba} r_a^{(s-2w_t)/2}
$$
have squared operator norm at most $8+o(1)$ by the raw Gram and reflected Cauchy at zero gap. To evaluate their summed return retain only the at most eight outer indices $a$ above, costing weights $r_b^{2d} r_a^{-2d}$ and $r_a^{-2d}=O(1)$ since $a$ in the exponent of $S^a$ was chosen positive. The omitted total costs $\varepsilon(D+1)^N e^{O(NK)}=o(1)$. Thus by (3) and the bound $Z_{2d}\le8 Z^0_{2d}$,
$$
 \sum_{r\ {\rm even}}\binom Nr (Dp)^r\le O(1) Z^0_{2d}.
$$
For $N$ odd discard one slab first, so the left side is at least $(1+Dp)^{N-1}/2$. As $G=o(N)$, $c_d\le O((G+1)/(ND))\le S^{\delta-3+o(1)}$.

The stationary reflected weight of $U$ below $E<(3-\delta)/C$ tends to zero by multiplying by $e^{2dE/m}$. Divide the three differences off outside fixed strips. Inside, use raw contraction for transverse spectral projections and §2 before shrinking the strips. Include zero. Fixed-delay Gram convergence, polynomial approximation in $e^{-H_{\rm phys}}$ and density pass the bound to the whole indicated completion. Spending a fixed part of the buffer gives strong time continuity as in RL111 §4. On every nonzero centered survivor, after any wait, the norm ratio over a further $t>0$ is at most $e^{-t(3-\delta)/C}$.

## 4. Scope and checks

The neutral early bound excludes the zero-deleted massless Bose gas with trivial charges, whose retained momentum cube already costs order $(S/\log S)^3$. A massive Bose gas of mass $>3/C$ passes by the usual geometric mode sum. The NZ119 rare sign model prevents simply asserting ordinary rare agreement. Here the ordinary trace is used as a positive upper for the Gram and as an even-moment lower for the sum. Diagonal repetitions concern cylinders of the **same** spatial side. Neither method gives an infinite-volume comparison for rare marks. No interacting identification or proof of the open heat bounds is claimed.

The finite checks in match120.py concern exact inequalities for character mixtures, diagonal moments, even powers, signs, projected Grams and the exponent budgets only. They verify no Wilson limit.

## 5. Clipping and the ordinary completion

At polynomial $\beta\ge2$, LR114i (1) on the cylinders suffices for **every** buffered local family of bounded raw second norms if $a+\delta<7/11$. Indeed take $K=m^{4+\xi}$ for small $\xi>0$. The periodic proof of LR114i (2) works on even rectangles with all sides at least $s$. Repeat the layers on their actual periods. The Haar face count is still $3V-3$ by the same recursion with the base volume and normal length separate, and $\log(2+\beta)=O(V)$. All exchange annuli for a fixed large physical separation fit. Send the time period to infinity at each fixed cutoff, on finite windows by the positive transfer and long remaining arc. This gives the same fourth likelihood moment bound in norm $\exp(O(m^4))$ on each cylinder. For a raw unit reading remove the part above $e^{K/2}$, supported on a set of mass at most $e^{-K}$. At a sufficiently large fixed physical gap its reflected return costs at most $\exp(O(m^4)-K/2)$ by Hölder with two $4/3$ norms. Start with a retracted reading spending a fixed portion of the buffer. Interpolate the return by log convexity from zero gap (raw contraction) down from that large gap to the original buffer. The removed part is null in the limit. Centering also costs $o(1)$. This works on the ordinary torus too, using positive sums of powers of eigenvalue ratios for log convexity.

With the sharper RC118 (1) on these same rectangles one may use $K=m^{16/5+\xi}$ and $a+\delta<39/55$. This imports the tile and annular estimates, including the rectangle extension in the round 118 slow handoff (tile residual fraction $O(b/s)$ for $b\le m$). No charged relative comparison is used for this interpolation. In particular the elementary $7/44$ condition in the statement can be considerably relaxed.

On the **ordinary** torus the same edge and simplicity hold on families with bounded raw second norms jointly on $P$ and $\pi$, initially with the amplitude cap and then by the preceding clipping on both laws. This is a second completion, without equality of its Grams to those on $\pi$. Indeed the means differ by $o(1)$ by NZ119 §3 applied uniformly to bounded tests on the fixed window, then clipping at large fixed height using the two raw bounds. The raw weak limits on $P$ are dominated by eight times those on $\pi$ by the positive upper after (1) applied to fixed squared translation polynomials, so the same strips vanish. In §3 the argument actually gives $p\le O((G+1)/(ND))$ directly when $p\ge S^{-4}$, regardless of $c_d$. The positive ordinary return thus excludes inner energies below $(3-\delta)/C$ for $U$, as the outer inverse powers only increase the return. Remove differences using the ordinary strips and reflected Cauchy. On the zero-gap matrix columns of §3 all but eight outer indices cost $o(1)$ also at each fixed physical delay. On the retained ones $r_{\rm outer}^{-O(m)}=1+o(1)$ since the exponent $a$ was chosen positive. Hence time translation is represented in the limit by inner powers alone. More explicitly pad to a common slab for each finite list of future words. Enlarging the slab at the far end leaves the weighted columns unchanged, and advancing a word within that slab multiplies its entries by the corresponding inner to outer eigenvalue ratio to the translation power. Thus the fixed-delay Gram limit has the usual positive contraction, with continuity by retracting the buffer. This proves the ordinary assertion for the joint families. The NZ119 rare example is consistent with different norm factors between the two completions.
