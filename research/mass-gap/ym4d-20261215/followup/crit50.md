# CR50. A single stationary overlap and a resolvent test for visible states

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-critic50. Same-family exploratory work against [c92d246f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/c92d246f27bd8d1a933d499e611f6dedc613b6d1). The one-lag test only needs the lower tail of an overlap of two independent stationary rows. We get a stronger exponent at that lag than in [ZM49](zero49.md), without counting distinct levels. At bounded projected heat, a different test using a resolvent is equivalent to the existence of bounded ultra-slow witnesses at the indicated scale. Neither Wilson lower-tail estimate is known.

## 1. A sufficient test at one log period

Keep the isotropic pure four-dimensional Wilson SU(2) hypotheses of [ZM49 §§1–2](zero49.md), stationary time first, half trace, probability Haar, the true Perron normalization, even periodic side $n$, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$, even $j$ with $j/m\sim C_*\log L$, $0<C_*<\infty$. In applying this at the positive [MC35 §4](matching35.md) calibration keep the coupling and all input and matching hypotheses unchanged. Write $\pi$ for the stationary one-slice law, $P$ for the exact zero spatial momentum projection, $\Pi_0$ for flat neutrality, and
$$
 S=P\Pi_0 R^{j/2},\qquad T=S^2,\qquad B=\operatorname{Tr}T,\qquad
 d_x=T(x,x),\qquad h(x,y)=\frac{T(x,y)}{\sqrt{d_xd_y}} .
$$
Kernels here are against $\pi$. Both operators are self-adjoint positive semidefinite Markov kernels. At fixed cutoff their kernels are strictly positive. Thus $d_x=\int S(x,y)^2\,d\pi(y)\ge1$ and $0<h\le1$. This is [LT48 (2)](lift48.md)'s row overlap on the exact sector. It is also the same diagonal-normalized quotient using the **Haar** kernel at period $j$, since both the Perron factors and the scalar top power cancel. Composition and entrywise squaring are different operations.

Assume $\log B=O(\log L)$. A sufficient test for a simple vacuum in the specified matched completion is
$$
 \boxed{\quad U=L^2/(\log L)^2,\qquad
   \forall b>0,\qquad
      \liminf_m(\pi\otimes\pi)\{h\le e^{-bU}\}=0 .\quad}             \tag{1}
$$
No constraint on the sum of distinct projected levels is needed. Positive-time Gram matching, strong continuity, inclusion of the constant and generation by the matched bounded local predictions are as in ZM49. With the [RR46 (1)–(2)](rows46.md) input this gives
$$
 \|e^{-(w+\tau)\mathcal H}v\|\le e^{-3\tau/C_*}\|e^{-w\mathcal H}v\|,
 \qquad v\perp1,\quad w\ge0,\quad\tau>0 .
$$
This concerns every vector and every wait in that limiting system. It does not address appended sectors or a disappearing cutoff norm divided out before the limit.

**Proof of the implication at any scale.** Let $F$ be a real gauge-invariant mark of modulus at most one with endpoints in $[0,d]\times[-d,d]^3$, even $d\asymp m$, and $g=V(F)$ its initial prediction. Average its translates over the full spatial torus on a single field to get $\bar F$. Suppose that for every fixed $0<\delta<1/4$, uniformly at the stated support bounds,
$$
 \Pr(|\bar F-U_0^{d+j}\bar F|\ge\delta)\le e^{-c_\delta U} .          \tag{2}
$$
Here $U_0$ shifts time by one step and $U\to\infty$ can initially be arbitrary. For separated Borel value sets $A_1,A_2$ of distance at least $\delta$, let $a(x),b(y)$ be respectively the final and initial slice predictions of their slab indicators. They are in $[0,1]$. The indicators are invariant under translations and flat twists because the average is formed first and each local mark is neutral. By [SL47 (6)](lag47.md), retaining the shared boundary links, the two-slab probability equals $\langle a,Tb\rangle$. In particular
$$
 \Pr(\bar F\in A_1)\Pr(\bar F\in A_2)
 \le (\pi\otimes\pi)\{h\le e^{-c_\delta U/2}\}
           + e^{c_\delta U/2}\langle a,Tb\rangle .                  \tag{3}
$$
Indeed integrate $a(x)b(y)$ under the independent slices. Outside the exceptional set $T\ge h>e^{-c_\delta U/2}$. The last term is at most $e^{-c_\delta U/2}$ by (2).

Partition the range into finitely many intervals of diameter at most $\delta$. If two independent copies differ by more than $3\delta$ their intervals are separated by at least $\delta$. Sum (3), using a common subsequence for this one threshold in (1). The liminf of $\operatorname{Var}\bar F$ is at most $9\delta^2/2$ and therefore zero. The prediction of $\bar F$ is $Pg$ so $\|Pg-\pi g\|_2^2\le\operatorname{Var}\bar F$. Since $Z_j\le8 n^3 B$ and $n\le L^2$ eventually, $D=1+\log Z_{n/2}=O(\log L)$. By [ZM49 (1)](zero49.md) the contribution of $(1-P)g$ at delay $L^2$ is $o(1)$. By [ZC46 (1)](zcritic46.md) the full return converges to the limiting zero atom because $L^2=o((L/D)^3)$. Subtract the matched squared constant pairing. The excess of the limiting atom is nonnegative and bounded by the above liminf, hence zero. This is why no one subsequence needs to work for every threshold, or even for every mark. Density gives simplicity. RR46 excludes $(0,3/C_*)$ under the same log-heat bound.

## 2. The larger exponent for the first lag

Use [RP47 §3](rect47.md)'s placement and [PC47 (4)](rpcritic47.md)'s short difference, before clipping. Take an even pitch $p_0\asymp m$ sufficiently large compared with $d$, and a dyadic side $r\asymp L$ small enough that $rp_0\le n/2$ and the cube including the support has all spatial spans below $n/2$. As in ZM49, no low-frequency multiplier is needed for the cube, since the final average will be over every translate. Write $\ell=d+j$. Eventually $d+\ell\le n$ and $\ell$ is even. On the ordinary rectangle with periods $(2n,2n,p,2n)$, $p=6j$, let $G$ be the mean of one $r\times r$ plane at fixed second spatial coordinate. Write $B'=(2n,p,2n)$ and $\mathcal D=Z_n(B')^2/Z_{2n}(B')$, using the true top on this rectangle.

For $h_0=8d$ every even stride in $[h_0,2h_0]$ has even-part increment and odd-part endpoint tails at height $v>0$ bounded by $C\mathcal D e^{-crv}$ by PC47 (4). Split $\ell$ into $\lfloor\ell/h_0\rfloor-1$ strides $h_0$ and the remaining even stride in $[h_0,2h_0)$, valid eventually. Telescope the even part and retain the two odd endpoints. There are $O(\log L)$ terms. Thus under this ordinary rectangular law,
$$
 Q(|G-U_0^\ell G|\ge\delta/2)
       \le C\log L\,\mathcal D\,\exp(-c_\delta L/\log L).            \tag{4}
$$
No temporal samples are independent here. RP47 (4) bounds the logarithm of $Z_p(2n,2n,2n)\mathcal D$ by $(8+o(1))\log Z_j$. The bracket inside RP47 (7), before taking the square root, is consequently at most $\exp(-c'_\delta L/\log L)$.

Partition the planes in the cube into $O(\log L)$ residue classes as in RP47 (7), each of size $M\asymp L/\log L$ with gaps at least $4j$ cyclically. A cube change of size $\delta$ entails at least $\delta M/4$ bad planes in one class. That product bound on the actual joint event gives exponent $-c''_\delta L^2/(\log L)^2$ after the $2^M$ choices, the one trace gap and the class count. The enlargement and stationary comparison RP47 (6) cost a fixed root $1/32$ and $\exp(O(\log Z_j))$. Apply this with threshold $\delta/2$ to each translated cube. Their average is $\bar F$, so a change by $\delta$ needs at least a $\delta/4$ fraction of these cube changes. Averaging their probabilities costs at most $4/\delta$. This proves (2).

The estimates (2)–(4) also work for $\log Z_j=o(L/\log L)$. For the same return argument additionally require $D=o(L^{1/3})$. If $\log Z_j\le L^{\gamma+o(1)}$ for $0\le\gamma\le1$, RR46 then gives the edge $(3-\gamma)/C_*$. These upper bounds are open at the positive crossing. The exponent in (2) was obtained only for a short lag. It cannot be inserted in the long-wait interpolation on that basis.

## 3. What the fixed resolvent detects at bounded heat

Here is a separate finite-kernel result and converse. Suppose $B\le B_*<\infty$ uniformly and let $W\to\infty$. Choose $0<r<1$ with $\log(1/r)=O(\log W)$ and $\log(1/(1-r))=o(W)$, in particular any fixed $r$. For either $M=S$ or $M=T$ put
$$
 G=(1-r)M(I-rT)^{-1}=(1-r)\sum_{i\ge0}r^i MT^i .                   \tag{5}
$$
This is a Markov kernel. Along any specified sequence, the following are equivalent with possibly different fixed positive constants, for all sufficiently late cutoffs.

* There is a real centered projected unit vector $v$ with $\|v\|_\infty\le A$ and $\langle v,(I-T)v\rangle\le e^{-cW}$.
* $(\pi\otimes\pi)\{G\le e^{-bW}\}\ge p_0>0$.

The exceptional set in the second statement may change at every cutoff. For $M=T$ one can also normalize $G(x,y)$ by $\sqrt{d_xd_y}$ as in (1). The factor is at least one and exceeds $e^{bW/2}$ with probability at most $2B e^{-bW/2}$, by Markov on $d_x,d_y$.

**Witness to small entries.** The spectral inequality $I-MT^i\le(i+1)(I-T)$ gives $\langle v,(I-G)v\rangle\le e^{-cW}/(1-r)$. On the other hand
$$
 1=\tfrac12 E_{\pi^2}(v(x)-v(y))^2
    \le 2 A^2\Pr_{\pi^2}(G\le e^{-bW})+e^{bW}\langle v,(I-G)v\rangle .
$$
Use any $0<b<c$. This also works for a single power $M$ without a converse.

**Small entries to a witness.** Fix $b,p_0$ from the second statement. Take $k=\lceil a W/\log W\rceil$, $q=\lceil e^{\eta W}\rceil$. First choose $a>0$ sufficiently small that $k\log(1/r)\le bW/4$ eventually. Then choose $\eta>0$ so that $B_*\eta<\min(a,b)/8$. The interpolation of [SL47 (7)](lag47.md) applied to $T$ yields a polynomial $P$ of degree less than $k$ with
$$
 \|P\|_{\ell^1\ {\rm coefficients}}\le 2k e^{B_*+A(q)},\qquad
 \|T^q-P(T)\|\le e^{A(q)}(B_* /(k-1))^{k-1},\qquad
 A(q)\le B_*(1+\log q).
$$
Indeed use the vacuum and $k-1$ largest excited nodes with repetitions allowed. The complete homogeneous sums excluding the vacuum cost at most $\prod_i(1+z_i+\cdots+z_i^q)\le e^{A(q)}$ for $A(q)=\sum_i\sum_{\ell=1}^q z_i^\ell/\ell$ on the excited eigenvalues $z_i$ of $T$. An omitted point uses one more actual node, and the remainder product is bounded by the arithmetic mean bound displayed above. The estimate includes the sector's zero eigenvalues by padding. This use of interpolation does not assume a spectral separation.

Multiplication by $M$ makes the operator error an $L^2(\pi^2)$ kernel error of size at most $\sqrt{B_*}\exp[(-a+B_*\eta+o(1))W]$. By kernel positivity every $MT^i$ with $0\le i<k$ is bounded entrywise by $r^{-k}G/(1-r)$. Thus $MP(T)$ tends uniformly to zero on the exceptional set, up to null sets. Consequently
$$
             \|MT^q-1\|_{L^1(\pi^2)}\ge p_0-o(1) .
$$
The constant $1$ here is the stationary product density. Put $s=2\lfloor(q-1)/2\rfloor$ and $\rho_s=\sup_{|f|\le1}\langle f,(T^s-\Pi_1)f\rangle$ with $\Pi_1$ the projection onto constants. As in [VS47 (5)](visible47.md), testing with the sign of each real normalized excited eigenfunction $\psi_i$ gives $z_i^s\|\psi_i\|_1^2\le\rho_s$. With $M=T^\theta$, $\theta=1/2$ or $1$, the spectral expansion gives
$$
 \|MT^q-1\|_{L^1(\pi^2)}
    \le \sum_i z_i^{q+\theta}\|\psi_i\|_1^2
    \le B_*\rho_s
$$
since $q+\theta-s\ge1$. Take $|f|\le1$ reaching at least $p_0/(2B_*)$ in this quadratic form. Then $T^{s/2}(f-\pi f)$ has squared norm at least that constant, sup norm at most two and $T$-loss at most $\sup_{0\le z\le1}z^s(1-z)\le1/(s+1)$. Normalize to obtain the first statement with any fixed $c<\eta$. The positive power puts it in the projected space.

For $W=L^{4/3}/\log L$, bounded $B$ and [NE49 (10)](noise49.md)'s full matching hypotheses, an extra invariant implies such a witness. Thus a zero liminf of these lower tails for each $b>0$ suffices for simplicity. More generally use any $W$ for which the witness implication has been shown. The converse here returns a full-slice bounded witness. It need not be visible to **local** marks. The scale $U$ of §2 alone has not been justified for this witness implication.

## 4. Two populations at the same parameters

Take $M=S$ in (5). Use two independent **stationary** pairs $(x,y),(u,v)$ with law $J_1=S\,d\pi^2$ each. Set
$$
 W_r=\frac{G(x,v)G(u,y)}{S(x,y)S(u,v)} .
$$
The second condition in §3 is equivalent to $\Pr_{J_1^2}(W_r\le e^{-aW})\ge p_1>0$ with changed constants. Each crossed pair has marginal $\pi^2$, each native pair has law $J_1$. For $t>0$,
$$
 \Pr_{\pi^2}(G>e^t)\le e^{-t},\quad
 \Pr_{J_1}(S<e^{-t})\le e^{-t},\quad
 \Pr_{J_1}(S>e^t)\le Be^{-t}.
$$
If $G(x,v)\le e^{-bW}$ take $t=bW/6$ for the other numerator and the two small denominators. Conversely if $W_r\le e^{-aW}$ take $t=aW/4$ for the two large denominators, forcing one crossed entry below or equal to $e^{-aW/4}$. Union bounds suffice, irrespective of dependence inside the four-slice sample. For $2<B\le B_*$ with $\log[B/(B-2)]=o(W)$ one can take $r=2/B$ exactly. The unclipped [PR49 §5](reserve49.md) score then equals $2 W_r/(1-r)^2$. The prefactor has log $o(W)$. Its population there is different.

* The projected thermal roots $J_2=S^2\,d\pi^2/B$ use the **pointwise** square. To compute a $J_1^2$ mean from them, multiply the pair-of-pairs score by $B^2/[S(x,y)S(u,v)]$. The multiplier has mean one and second moment $B^2$, exactly, by cancellation. Thus bounded scores cost $O(B^2/e^2)$ independent groups at fixed confidence and absolute tolerance $e$ by Chebyshev, plus at most $n^3$ expected neutral proposals per accepted projected thermal pair by [ZM49 §3](zero49.md). This reweighting needs stationary normalization, including Perron data. Direct stationary draws would instead use the true lag-$j/2$ chain and independent orbit projections. Reusing a pair or resampling a selected terminal shift changes the test.
* For (1) stationary **single** slices suffice. From independent thermal first endpoints $\nu(dx)=d_x\,\pi(dx)/B$, the exact multiplier is $B^2/(d_xd_y)$, bounded by $B^2$ with mean one. Without this multiplier an upper $o(B^{-2})$ on the $\nu^2$ tail is sufficient by domination but can fail on invisible states. Normalization of $h$ in Haar coordinates does not generate independent stationary slices.
* These are population comparisons. The outer cost excludes generating exact draws and computing marginalized kernels. In (5) truncating at $i=k-1$ leaves mean entry error $r^k$ under $\pi^2$, and $E_{J_1^2}W_r=1$ by cancellation. The truncated ratio has mean $(1-r^k)^2$, so its mean error is at most $2r^k$. Truncating gives a conservative larger lower-tail probability. To transfer thresholds up to an additive $e^{-aW}$ with vanishing error by Markov alone, take $r^k=o(e^{-aW})$. This may cost very long arcs. The conditional auxiliary-circle sampler of [CP49 §4](period49.md) has its own cost and bias. Its second-moment calculation under thermal roots does not automatically hold under $J_1^2$.

## 5. Failure tests

**A gapped family can fail the thermal resolvent inequality.** At $j/m=C_*\log L$ take $\lambda=L^{-1}$, $S=\lambda I+(1-\lambda)\Pi_1$ on one common and $M=2L^2$ rare states for integer $L$. Give the rare states mass $e^{-W}/M$ each and the common state the rest, with $W=L^{4/3}/\log L$. These kernels have positive time subdivisions and fixed physical gap $2/C_*$. All states can be translation invariant in this comparison. Then $B=3$, $p=\operatorname{Tr}T^2/B^2\to1/9$ and $c_3=\operatorname{Tr}T^3/B^3\to1/27$. Under $J_2$ a diagonal pair at state $i$ has probability $[\lambda+(1-\lambda)\pi_i]^2/B$. The total diagonal probability tends to one and the common diagonal probability to $1/3$. Thus two distinct diagonal states, at least one rare, have probability tending to $8/9$. On them the crossed unnormalized resolvent entries at $r=2/3$ are at most three, whereas the native rare entry is at least $\lambda/\pi_i$. The clipped loss in PR49 §5 tends to one there and vanishes on equal diagonal states. Hence its mean tends to $8/9$ against a proposed upper tending to $4/27$. Under $J_1^2$ the common diagonal event tends to probability one and the stationary lower-tail test passes. The two populations genuinely differ, even with a gap and bounded heat.

**One short lag does not give the resolvent converse.** Let $L=m^2$, $D_0$ the nearest even integer to $L^{5/3}$, and take a nearest-neighbor walk $Q$ on $0,\ldots,D_0$ with $\pi_i\propto2^{-\min(i,D_0-i)}$. Along each edge the probability toward the nearer endpoint from the higher-distance vertex is $1/4$, the reverse $1/8$. At the midpoint both moves have probability $1/4$. Complete by holding. This is reversible and lazy, hence positive semidefinite. Use the one-step kernel $R=(1-e^{-U})Q+e^{-U}\Pi_1$, $U$ as in (1), and $T=R^j$ for even $j\sim m C_*\log L$. In symmetric coordinates the interior compression of $Q$ has diagonal at most $5/8$ and adjacent entries $\sqrt{1/32}$. Its norm is at most $5/8+2\sqrt{1/32}<1$, so by the codimension-two bound all but two eigenvalues contract uniformly. Thus $B\le2+o(1)$. The endpoints have stationary masses tending to $1/4$ each. They cannot communicate in $j<D_0$ steps without a reset, so $h(0,D_0)\le j e^{-U}$. A normalized position reading $2i/D_0-1$ changes by $o(1)$ over $d+j$ steps unless there is a reset, giving (2) for this mark. Yet $R^{D_0}\ge16^{-D_0}\Pi_1$ pointwise by following any chosen path padded by holds. Subtract this minorant and divide by the remaining mass to get a Markov contraction. Thus the gap of $T$ is at least $16^{-D_0}/D_0=e^{-o(U)}$. There is no witness on scale $U$ despite the single-lag obstruction. No Wilson geometry is attributed to this walk.

**Missed states and conditioning.** For a two-state kernel $S=\lambda I+(1-\lambda)\Pi_1$ with $1-\lambda=e^{-W}$ the stationary test detects both signs at fixed nonzero masses. If one mass tends to zero, its normalized eigenvector becomes unbounded and the test permits it. The opposite-momentum pairs of the removed-zero massless gas already violate the polynomial heat premise as in ZM49. For the Gaussian read of [NE49 (12)](noise49.md) a different failure occurs if the mask is selected using the latent input. In a symmetric sign pair with two identical coordinates on each slice and weight proportional to $e^{2\beta xx'}$, erase the first coordinate just when $x\ne x'$. On the erasure event the conditional cross covariance of $x,x'$ is $-1$, although it was positive before selection. In the notation of (12), for $v(x)=x$ the retained cross covariance remains negative at zero precision. The covariance majorization there would have a nonnegative left side and negative right side. This does not contradict [RD49 §3](random49.md), which chooses the masks independently and uses an unconditional estimate for each fixed experiment. In NE49 the raw seam remains unprojected and only the long arc changes. Replacing it by two closure samples, or conditioning on a selected event before the positivity argument, is unsupported.

[Finite checks](crit50.py) · [output](CRIT50.txt). These compare exact finite probabilities, resolvent powers, independent and reused roots, masks and a planted normalization error. The gapped finite examples use $e^{-W}=2^{-L^2}$ for rational arithmetic. The same asymptotic calculation applies. All displayed decimals are rounded. These examples do not verify the Wilson input estimates. The proof reuses [the prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round49.md), [LP25 §2](lift25-phase.md)'s distinction between thermal and stationary weights and [VS47](visible47.md)'s absolute overlap. Main connector searches for “Wilson reverse relative entropy”, “Wilson projected energy resolvent” and “Wilson swap rare Markov overlap” returned no files. Open Wilson PR hits included #10114, #10133 and #10135, already scoped in the prior search. A targeted literature search on reversible hitting times, conductance and reverse information found [Cattiaux, Guillin and Zitt](https://www.numdam.org/item/AIHPB_2013__49_1_95_0/), whose abstract concerns reversible diffusions. No outside theorem is imported. Next try to bound the probability in (1) on actual independent stationary slices at the positive crossing. Neither a physical construction nor independent review is supplied here.
