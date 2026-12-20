# CP110. A whole link on one ordinary Wilson history

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family working calculation. Independent and formal verification open. Continue [BA109](balance109.md) and [HA108](agreement108.md). This uses the ordinary short circle to choose **every** imposed prefix on the longer circle. The resulting signed logarithms allow a uniform tail estimate at the first, coarse scale of each triangular link. They admit a one-parameter upper with bounded integrated second moment and expected restricted draws per such link at fixed parameter. The necessary cancellation over physical distances remains unproved.

## 1. Exact charges and a diagonal trace

Use ordinary pure isotropic Wilson SU(2) with probability Haar, quaternion plaquette cost $\beta h(U)=\beta(1-\operatorname{Re}U)$, $\beta\ge2$, spatial side $n\ge4$, $V=n^3$, even $B\ge4$. Let $T$ include temporal integration and the spatial halves, $R=T/\|T\|$, $G_j=\log\operatorname{Tr}R^j$ and $\Delta=2G_B-G_{2B}$. Positivity and the top eigenvalue one give $0\le G_B\le\Delta\le2G_B$. Set
$$
 \nu(dx)=\frac{T^B(x,x)}{\operatorname{Tr}T^B}\,dx,\qquad
 \phi_x=\frac{T^{B/2}(x,\cdot)}{\sqrt{T^B(x,x)}} .
$$
Draw a **single ordinary period-$B$ row** $X\sim\nu$. Read its links in a fixed order. At step $i$ put $v=X_{<i}$, $p(u)du=\Pr_\nu(X_i\in du\mid v)$, and define
$$
 \rho_v=E_\nu[|\phi_X\rangle\langle\phi_X|\mid v],\qquad
 c_v=\operatorname{Tr}\rho_v^2,\qquad d_v=-\log c_v .
$$
On a fresh period-$2B$ circle pin **both** opposite rows' earlier links to this same $v$. Write $Q(u,w)$ for their current joint density, $q$ for the common marginal and $K(u,w)=Q(u,w)/q(u)$, $f(u)=K(u,u)$, $\tau_v=\int f(u)\,du$. All pins use density disintegration with the unpinned links integrated, well defined by continuous strictly positive densities at finite geometry. No equality event of two independently drawn continuous rows is sampled. In particular the second law differs from selecting a pair of ordinary histories with unrelated prefixes as in [TT57 §1](tensor57.md).

For each prefix, writing $D$ for relative entropy,
$$
\begin{aligned}
 Q(u,w)&=p(u)p(w)\operatorname{Tr}(\rho_{vu}\rho_{vw})/c_v,\\
 L_v&=d_v-\int p(u)d_{vu}\,du
   =\int p\log\frac{Q(u,u)}{p^2}
   =\int p\log\frac f p-D(p\Vert q),\\
 \Delta&=\sum_i E_\nu L_{X_{<i}}
          \le \sum_i E_\nu\log\tau_{X_{<i}} .
\end{aligned}                                                       \tag{1}
$$
Here and below densities without an argument in an integral are evaluated at the integration link, with Haar understood. Indeed the opposite-row density against $\nu\otimes\nu$ is $e^\Delta|\langle\phi_x,\phi_y\rangle|^2$. Integrating both unread suffixes at the common prefix gives the first line. Taking the diagonal gives $Q(u,u)/p(u)^2=c_{vu}/c_v$. The initial $\rho$ is $T^B/\operatorname{Tr}T^B$ and the last one is pure. Thus the log increments telescope even on each realized full path before conditional averaging. Jensen gives the upper.

The dependence alone suffices in that upper. Given the two quarter rows $Z$ of the long circle, the two midpoints are conditionally independent, with the identical restriction $v$ on each. Their likelihood for $Z$ includes the **square** of the prefix density given $Z$. If $a_Z$ is their one-link density, then
$$
 \tau_v-1=\int\frac{\operatorname{Var}(a_Z(u)\mid v,v)}{q(u)}\,du\ge0.
$$
This diagonal integral also equals the nonconstant trace of the positive Markov operator on $L^2(q)$, meaning the trace after removing the constant. Indeed its kernel relative to $q$ is the Gram kernel of $a_Z(u)/q(u)$, with integrated squared norm $\tau_v$. No nonnegativity of $L_v$ is required. A second upper is $L_v\le2\log\int\sqrt{Q(u,u)}\,du\le\log\tau_v$ by Jensen then Cauchy with $\sqrt q$. For a binary split replace integrals by sums. There $\tau_v-1=\det Q/[q_0q_1]=K(0,0)-K(1,0)$, directly readable using two long circles, forcing each child in turn on the first row. There is no inverse child probability in this count. A common fair bit has unchanged marginal and unit excess.

## 2. An ordinary plaquette exponential moment

Order the $3V$ links as in [DS107x §2](openai107x.md). First take a spanning tree grown from a root. Its links have $p=q=f=1$ by independent row gauges at the new vertex, also when the opposite link is fixed. Next take three wrap seeds. Each of the remaining $2V-2$ links closes a plaquette with the other three edges already recorded. To realize the order, take all nonwrapping edges in direction one and the analogous tree in the base layer in one lower dimension. Solve the base layer recursively, starting in dimension one with the path tree and one seed. Propagate transverse links to successive layers by direction-one plaquettes. Propagate the direction-one wrap seed along the base tree using wrap plaquettes. A seed can be moved earlier since it needs no closing plaquette itself.

For a triangular link let $H(u)=\beta h(U_p(v,u))$ use this plaquette. Its Haar law is that of $\beta h(u)$ by invariance under translations and inversion. For a numerical constant $C$, put $M_0=C\beta^{6/(BV)}$. Then
$$
 E_\nu e^{H(X_i)/2}\le M_0,\qquad
 \int e^{-\lambda H(u)}du\asymp_\lambda\beta^{-3/2}
                          \quad\text{for fixed }\lambda>0 .        \tag{2}
$$
The second relation uses the Haar density $2\sqrt{h(2-h)}/\pi$ on $[0,2]$.

For the first, weaken a single specified plaquette coupling to $\beta/2$. Its partition ratio to the original $Z(\beta)$ is the expectation in (2). Replicate this change in each of the two in-plane directions first. In a direction of length $l$, let $D$ be the original transverse transfer and $A$ the transfer at the single changed step, with a possibly enlarged subset of weakened crossing faces. Both are positive semidefinite. In temporal gauge each crossing factor is a positive scalar times $\exp(\gamma x\cdot y)$ with $\gamma\ge0$, positive by the tensor power series. The product commutes with simultaneous vertex gauges even with unequal coefficients. Haar temporal integration therefore gives its compression by the orthogonal gauge projection, with the spatial half weights on both sides. Schatten Hölder gives
$$
 \frac{\operatorname{Tr}(A D^{l-1})}{\operatorname{Tr}D^l}
 \le \left(\frac{\operatorname{Tr}A^l}{\operatorname{Tr}D^l}\right)^{1/l}.
$$
In each remaining transverse direction the change is a bounded positive multiplier $M$ on a single slice. Use the same inequality with $A=D^{1/2} M D^{1/2}$. Cyclicity gives the desired one-slice and replicated partitions. Transfers have finite traces by the continuous positive kernels on compact spaces, or by the integrated feature norms in the power series. The final replicated ratio is at most $Z(\beta/2)/Z(\beta)$ since every cost is nonnegative. The combined exponent is $1/(BV)$.

For completeness, on the four-torus with $W=BV$ vertices the same tree construction leaves $3W+1$ links and four seeds. Fix the tree to identity using the root-based gauge, which leaves product Haar on the other links by successive translations. Putting them all within angle $1/\sqrt\beta$ of identity gives $Z(\beta)\ge e^{-CW}(\beta^{-3/2})^{3W+1}$ by $6W$ faces of cost at most eight. Keeping only the $3W-3$ distinct closing faces gives $Z(\beta/2)\le e^{CW}(\beta^{-3/2})^{3W-3}$ by integration in reverse order, using the second relation in (2). The quotient gives the stated exponent. This replication uses one physical torus. It does not assert independence across locations.

## 3. What can be discarded before estimating the coarse bias

With all other links fixed, any unpinned current link has density
$$
 k_A(u)=\frac{\exp(A\cdot u)}{\int\exp(A\cdot w)\,dw},\qquad |A|\le6\beta .
$$
The six incident faces are linear in the quaternion. This gives the same mixture bound for $p,q$ and each output law $K(u,\cdot)$ at its own input. Choose $b=C_0\beta^{3/2}$ large enough to majorize all these densities and $g(u)=e^{-H(u)/4}/\int e^{-H/4}$. Indeed the maximum of $k_A$ is at most $(\int e^{-6\beta h})^{-1}$. In particular $e^{-12\beta}\le p,q,f\le b$. The upper $L_v\le\log b$ holds always by (1) since Haar has mass one.

For $l\ge0$ put $A_i(v)=\{u:H(u)\le l\}$ on triangular links and use the entire group on seeds. Then
$$
 \boxed{\ \Delta\le
 \sum_{i\ {\rm off\ tree}} E_\nu
 \left[\int_{A_i(v)} K(u,u)\,du-{\bf1}_{X_i\in A_i(v)}\right]
 +C V M_0 e^{-l/8} .\ }                                           \tag{3}
$$
Indeed drop $-D(p\Vert q)$ and use $p\log(f/p)\le f-p$ on $A_i$. On the omitted set,
$$
 p\log^+(f/p)\le p\log(b/g)+g/e
                \le p(C+H/4)+g/e .
$$
Use $x\log^+(1/x)\le1/e$. The first tail integrated over the actual prefix and current link is at most $CM_0e^{-l/8}$ by (2). For the second, use $e^{-H/4}\le e^{-l/8}e^{-H/8}$ there and (2) for both normalizers. This proof also bounds each triangular $E_\nu L_v$ by $CM_0$ without any cutoff. It bounds no supremum over atypical prefixes. The localized terms in (3) can be signed. Applying the tail argument directly to the unweighted trace could lose the small probability of an imposed pin.

For a read of (3), given the short-circle history choose $u$ Haar uniformly in $A_i$ and on a fresh long circle force the first current link to $u$ with the two common prefixes. Compute the **opposite** link's local density $k_A(u)$ using its sampled neighbors. Multiplying by $|A_i|$ and subtracting the indicator gives the displayed mean, defining the first term to be zero on an empty or null set. The Haar mass of the ball is at most $C\min(1,(l/\beta)^{3/2})$ by (2)'s density. Thus the triangular read has absolute size at most $C(1+l)^{3/2}$. The seed reads cost at most $1+b$. The estimate can use $3\log b$ instead of the seed reads when the allowed budget permits that loss. A uniform random off-tree index, scaling by $2V+1$, suffices for the sum. For tolerance $\xi$ and failure probability $\eta$, a second moment bound $U$ on the scaled read permits $\lceil U/(\eta\xi^2)\rceil$ independent runs by Chebyshev. One short and one pinned long circle suffice per run. Choosing $l\ge8\log(CVM_0/\epsilon)$ reduces the deterministic remainder to $\epsilon$.

### Removing all three winding seeds for large sides

In fact, for $n\ge\beta$ the three seed terms in either (1) or (3) can together be replaced by
$$
                        C e^{-c n/\beta}.                          \tag{3a}
$$
This applies even to their first coarse readings. It uses their position **before** any triangular link. The same replacement works in the upper (4) below.

Choose the root at the origin in the recursive tree of §2. At fixed tree values each seed is in Haar-preserving correspondence with the based product along its straight coordinate loop through the root. The other $n-1$ factors are the tree path on that axis. In the two rows of the long circle separately, or in the short circle, the tree values are independent product Haar independent of the three based products. Indeed the rooted vertex gauge group acts transitively and freely on tree assignments, preserving all based products. Average over this compact group with probability Haar. The argument still holds with the two quarter rows fixed. Consequently after translating earlier seed values to their based products, one may forget the tree assignments in computing the density of the current based product. The imposed pin for $K(u,\cdot)$ in the other row is also translated to a based product there.

Now condition on all links except the $n$ factors along the one current loop in the row being read. Other conditioned products use only the exterior since the axial loops have disjoint edges. No two of the $n$ parallel collinear links occur on one plaquette, so they are conditionally independent with the densities $k_A$ of §3. In particular the product law is a convolution, for every exterior. This argument would fail if the raw tree pins were kept in this last conditioning.

Here is an explicit convolution bound. Each factor is a translate of the central density proportional to $\exp(r\cos\theta)$, $0\le r\le6\beta$, in class angle $\theta$. By the SU(2) character formula the Fourier matrix in dimension $d\ge2$ is unitary times the mean of $\sin(d\theta)/(d\sin\theta)$ under that density. Its norm is at most
$$
                    1-c\min(d^2/\beta,1).
$$
Indeed the annulus $[1/(4\sqrt{1+r}),1/(2\sqrt{1+r})]$ has mass bounded below by a numerical constant, from the sine-squared density and $\int e^{-rh}\asymp(1+r)^{-3/2}$. On this annulus when $d\theta\le2$ the character ratio is positive and equals the mean of $\cos((d-1-2j)\theta)$ for $0\le j<d$. Use $1-\cos x\ge2x^2/\pi^2$ for $|x|\le2$ and the mean squared frequency $(d^2-1)/3$. When $d\theta>2$ the absolute ratio is at most $\pi/4$ by $\sin\theta\ge2\theta/\pi$. Outside the annulus it is at most one.

Summing the Fourier inversion bound through $d\le\sqrt\beta$ costs at most $\sum_{d\ge2}d^2 e^{-cnd^2/\beta}\le C e^{-c'n/\beta}$ when $n\ge\beta$. Above that range use the norm estimate on the middle $n-2$ factors. For the two outside factors Cauchy and Peter–Weyl give a total upper $e^{-c(n-2)}\|k_{A_1}\|_2\|k_{A_n}\|_2\le b e^{-c(n-2)}$. In detail each inversion term is bounded by $d$ times the two Hilbert–Schmidt norms times the intervening operator norms, and the sum of $d$ times squared Hilbert–Schmidt norms equals the Haar squared norm. This also proves absolute convergence. Absorb $b$ using $\beta\le n$. Thus the uniform distance of the product density to one is at most $C e^{-c'n/\beta}$, also after mixing over exteriors. This bounds $|f(u)-1|$ uniformly even with the input pinned. Apply $\log\tau_v\le\tau_v-1$ or (4).

**A larger family in a different order.** With the recursive tree taken in $x,y,z$ order, read after the tree the $z$ wrap through the root, then all $n$ direction-$y$ wraps in $x=0$, then all $n^2$ direction-$x$ wraps. For each use the straight loop transported to the root along the tree path to its start and back. For $y$ loops these paths are in the $z$ line. For $x$ loops they are in the base $yz$ plane. The transported product is invariant under all rooted gauges and is a Haar-preserving function of the new wrap for fixed tree values. Each earlier transported product is exterior to the **straight** part of the current loop, even when the transport paths overlap. In the previous proof fix the transport path along with that exterior. Conjugation preserves the uniform bound. Thus the cost for all these wraps admits the upper
$$
                  C(n^2+n+1)e^{-c n/\beta}.                       \tag{3b}
$$
Keep the original relative order among remaining links. Every one still closes its assigned plaquette since wraps have only moved earlier relative to those links. Equations (3) and (4) now need only the $2V-n^2-n$ remaining triangular contributions plus (3b) and the applicable tail. Their imposed prefixes must still **contain** the measured wraps. This error is smaller than every inverse power of $n$ if $n/(\beta\log n)\to\infty$. The proof cannot remove a loop by this method if an earlier recorded product uses its free factors.

## 4. Keeping both logarithms with constant integrated work

For $1/2\le t\le1$ set $\psi_t(r)=t^{-1}\log(1-t+tr)$ and
$$
 W_i(X)=\psi_t(f(X_i)/p(X_i))+\psi_t(q(X_i)/p(X_i)),\qquad
 U_t=\sum_i E_\nu W_i .
$$
The parameter here changes only the read. No plaquette has been modified. Concavity of the logarithm along a segment from one shows that $\psi_t$ decreases to $\log$ as $t\uparrow1$. Jensen first against $p$, separately on both summands, gives
$$
 \boxed{\qquad \Delta=U_1\le U_t
   \le \sum_i E_\nu\psi_t(\tau_{X_{<i}})
   \le \sum_i E_\nu(\tau_{X_{<i}}-1).\qquad}                      \tag{4}
$$
In particular the second log keeps a nonpositive conditional mean. For fixed $t<1$ the first upper can be weaker than (1)'s log-trace upper. At each realized full path, $\sum W_i-\Delta\ge0$ because the original log ratios telescope. With $D_0=b e^{12\beta}$ both arguments lie in $[D_0^{-1},D_0]$. On this interval $0\le\psi_t(r)-\log r\le C\min(\beta,(1-t)D_0)$, by writing the difference as
$$
 t^{-1}\big[(1-t)\log r+\log(t+(1-t)/r)\big]
$$
and also bounding the two original logs. Thus the surplus is bounded by $J=C V\min(\beta,(1-t)D_0)$. The same estimate bounds the cost of varying $t$ to one. It may require exponentially close approach in $\beta$ for a prescribed error. It is separate from the discarded-link estimate (3).

### Density coins and random truncation

Fix the ordinary trajectory, $u=X_i$ and its prefix. The following coins each cost one fresh circle with the indicated exact pins. In each case accept with probability $k_A(u)/b$ using the specified link's sampled neighbors, without conditioning that link to equal $u$.

* For $a=p(u)/b$ use a period-$B$ circle pinned at $v$, and the current link of that row.
* For $q(u)/b$ use a period-$2B$ circle with both prefixes $v$, and the current link of the second row.
* For $f(u)/b$ add the first row's current pin $u$ to the preceding experiment, still using the second row's current link.

The conditional single-link formula proves the stated probabilities by averaging. Fixed-coordinate conditional sampling in ideal arithmetic can always propose product Haar on the other links, accept with the true unnormalized Wilson weight and leave the pins fixed. This costs at most $e^{12\beta j V}$ proposals in expectation per period-$j$ draw. It is still exponentially expensive. No conditional normalizing constant of a whole circle is needed.

For $z=f,q$ form the mixed coin $w_z=(1-t)a+tz(u)/b$ by choosing the second constituent with probability $t$, independently on each trial. For a coin of probability $w>0$ let $D$ be the first success time, and independently draw $N$ with $\Pr(N\ge j)=j^{-1/2}$ for integers $j\ge1$ (take the integer part of the inverse square of a uniform on $(0,1)$). Stop after $\min(N,D)$ trials and return
$$
 A(w)=\sum_{1\le j\le\min(N,D-1)} j^{-1/2},\qquad
 Y_i=\frac{2A(a)-A(w_f)-A(w_q)}{t}.                                \tag{5}
$$
Use independent experiments for the three reads. The expected sum for $A$ is $\sum_{j\ge1}(1-w)^j/j=-\log w$, so $E[Y_i\mid X]=W_i(X)$. The expected trial count is $\sum_{j\ge1} j^{-1/2}(1-w)^{j-1}\le C w^{-1/2}$ by integral comparison. Expanding the square by the larger index,
$$
 E A(w)^2\le 2\sum_{j\ge1} j^{-1}(1-w)^j\sum_{h\le j}h^{-1/2}
            \le Cw^{-1/2}.                                        \tag{6}
$$
The random cap alone has infinite mean. Only the combined procedure has the stated cost.

For $t<1$ use $w_z\ge(1-t)a$ **before** integrating. On each triangular link Cauchy and (2) give
$$
 E_\nu a^{-1/2}
 =\sqrt b\, E_v\int\sqrt{p(u)}\,du
 \le \left[b E_\nu e^{H/2}\int e^{-H(u)/2}du\right]^{1/2}
 \le C\sqrt{M_0}.                                                  \tag{7}
$$
The last integral has the same value at every prefix. For each of the three seeds use $\sqrt b$ instead. Hence both the expected number of restricted draws for $Y_i$ and its second moment are at most $C\sqrt{M_0/(1-t)}$ on each triangular link, and $C\sqrt{b/(1-t)}$ on each seed. In particular one uniformly random off-tree index from one ordinary trajectory gives an unbiased read $(2V+1)Y_i$ of $U_t$ at expected circle cost
$$
 1+O\big((\sqrt{M_0}+\sqrt b/V)/\sqrt{1-t}\big)
$$
with second moment bounded by $C V^2(\sqrt{M_0}+\sqrt b/V)/\sqrt{1-t}$. This is constant expected circle count at fixed $t<1$ with $\log\beta=O(BV)$ and $\beta^{3/4}=O(V)$. No such bound is claimed uniformly as $t\uparrow1$.

For all off-tree links on one path, run the auxiliary experiments independently conditional on that path. The total expected auxiliary cost and total variance of $\sum_i Y_i$ are respectively bounded by
$$
 C(V\sqrt{M_0}+\sqrt b)/\sqrt{1-t},\qquad
 C(V\sqrt{M_0}+\sqrt b)/\sqrt{1-t}+J(U_t-\Delta).                    \tag{8}
$$
The second term uses the nonnegative path surplus bounded by $J$. For an a priori bound it is at most $J^2$. At $t=1$ the surplus vanishes and $a,w_z\ge D_0^{-1}$ gives $CV\sqrt{D_0}$ for both cost and variance, an unbiased read of $\Delta$ with inferior worst-case cost to [BA109 (7)–(8)](balance109.md) for large $\beta$. To bound $U_t$ to additive $\xi$ with failure probability $\eta$, use $\lceil\operatorname{Var}_{\rm upper}/(\eta\xi^2)\rceil$ independent complete runs, at least one. Sharing a path across runs does not justify that estimate.

## 5. Discrimination and the unresolved sign

Any upper here, including the indicated error in (3), at most $S^{\delta+o(1)}$ for $S=an\to\infty$, $aB\sim C_*\log S$, $a\downarrow0$, $0\le\delta<1$ implies [GA30.5](activation30.md#limits-and-discrimination) with its separate hypotheses on differenced probes. [MC107 (8)](match107x.md) uses two period tests with different conditions. To invoke [round 109 (1)](sources109-slow.md), the upper on $\Delta$ itself must be at most $\log(2/(1+9(B/n)^2))$ on the specified match. Even the seed upper $3\log b$ in §3 would lose that precision. The bound $O(VM_0+\log\beta)$ proved here for the total is much too large. A concrete missing estimate is the signed mean in (3) or (4) over **all** triangles, including their first angular variations, after the three seeds on this common history. Bounding a distant response only under unrelated histories would change $K$.

For a symmetric two-state transfer with normalized eigenvalues $1,r$ put $x=r^B$. Its first and only link has $p=q=(1/2,1/2)$ relative to counting measure. The paired diagonal conditional is $f=(1+x)^2/[2(1+x^2)]$ at each state. Thus $\rho=2x/(1+x^2)$ gives $\Delta=\log(1+\rho)$, $U_t=\log(1+t\rho)/t$. For independent copies read one whole copy at a time. Untouched factors cancel out of each restricted law, so $\Delta,U_t$ and the diagonal excess sum all multiply by the number of copies. Direct testing of the purity probability $e^{-k\Delta}$ of $k$ such copies by independent indicators costs $\lceil e^{k\Delta}/(\eta\xi^2)\rceil$ groups by the relative-error variance bound. Multiplicity has a price even with a common period.

At physical period $T_*=aB$ a hidden two-level rate $S^{-2}$ has $x=e^{-T_*/S^2}\to1$. Its $\Delta$ tends to $\log 2$ and $U_t$ tends strictly above $\log 2$ at each fixed $t<1$. It passes a growing log allowance although the normalized long-wait mode has return tending to one at any fixed physical increment. At rate $8/S$ the exact shrinking purity margin passes eventually, since $2e^{-\Delta}-1=\tanh^2(4B/n)$, but the fixed-$t$ upper fails it. Conversely $\lfloor S^3\rfloor$ independent signs at fixed rate $\mu$ have $U_t\le2 S^3 e^{-\mu T_*}$ and pass for $\mu C_*>3$. The massless Bose spectrum without the zero oscillator has $G_B\ge c(S/T_*)^3$ from the nonzero momenta $|k|_\infty\le1/(4T_*)$ on $(2\pi/S)\mathbb Z^3$. This violates GA30.5. These controls make no identification of such spectra with Wilson. A fixed-volume upper is not an estimate on a nontrivial total matched algebra or an independent proof of vacuum uniqueness.

## 6. What was adapted

The probability calculation uses two outside sources. Luis Mendo, [Efficient Estimation of Relative Risk, Odds Ratio and their Logarithms for Rare Events](https://link.springer.com/article/10.1007/s44199-026-00191-w), 2026, §2 Algorithm 1 and Appendix proof of Proposition 1, (46)–(47), chooses one of two streams fairly on each trial. The stopping hazard is the arithmetic mean of the probabilities and the winning stream has law proportional to the two probabilities. The proof sums failures from the other stream before counting the selected stream. Equations (5)–(6) use the hazard with unequal weights and explicitly pay for all failures, dispensing with the winning label. Anne-Marie Lyne et al., [On Russian Roulette Estimates for Bayesian Inference with Doubly-Intractable Likelihoods](https://arxiv.org/pdf/1306.4032#page=21), Appendix A, Proposition A.1, pp. 21–22 of the preprint, weight each series term by the reciprocal survival probability and justify the sum under absolute summability. Here the extra geometric survival and the local Wilson estimate (7) are essential to the integrated price. No uniform mixing result follows from either source.

Continued the [Alpöge record](reading-alpoge.md) and [BA109 §5](balance109.md). In [Levent Alpöge's original outline with Claude](https://alpo.ge/remark.pdf#page=4), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16, the theta chain of order $\sqrt X$ seeks multiplicity with separate size, level and divisibility requirements. The common Bessel period via seesaw still leaves costs of lifts, averaging across characters and approximate orthogonality. Note 4 qualifies the compressed account. In the [November mirror][nov], under Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 first fixes a tower, then applies the bottom and Bessel steps and alternates the two rung laws, using even length at least two at the top. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 keeps the two input normalization factors, introduces the two kernel factors and a common finite translate sum, then invokes vanishing for each translate after swapping sums. The proof requires the representation-theoretic, spanning, local finiteness and decay inputs. Here common prefixes are fixed before integrating the two suffixes in (1), and it is the actual replicated partition ratio in (2) that pays for repeating a change. Reusing a period by itself gives no orthogonality or multiplicity.

The separate Alpöge–Anonymous–Claude [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) identify the checked sources and targets. In the [December mirror][dec] M40988.lean 12–16 defines the integrated fourth-power kernel, M29208 18–39 the bounded nonnegative shares and displaced and full comparisons. M56340 18–35 takes five hypotheses and a parameter package, M62381 21–49 takes an extra scale input, rounds $\sqrt x$ up and uses the strict slack $\delta<1/2$. In M17011 12–86 the difference of two positive-part cubes is bounded using $a^2+ab+b^2\le3$ for $0\le b\le a\le1$. Integration against $0\le g(v)\le\log(4)e^v$ leaves a multiple of $e^{-v}$ for the tail. M98999 12–109 uses positivity before extending the truncated set and charges $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ separately for $X=qx$. M13249 24–37 assembles the comparison with additional inputs. Our discarded region in (3) likewise needs a proved majorant before dropping values of a signed read. Moving $t$ in (4) has its own cost. The inspected Lean texts were mirror readings. No archive comparison, Lean replay or arithmetic implication for Yang–Mills.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P

A bounded default-branch search for Wilson purity prefix trace, geometric inverse binomial and Wilson common prefix returned no matches. The live branch handoffs, TT57, HA108, BA109 and DS107x supplied the comparisons above. No priority claim. [Checks](period110.py) and [output](PERIOD110.txt) exercise finite identities and controls only.
