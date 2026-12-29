# EX270. A partial swap loses exponentially even with only one Wilson input

29 December 2026 UTC. Working proof. [Rational checks](swap270.py). No empirical assumption or external arithmetic hypothesis. Use [RC270 §§1–2](roots270.md) and the elementary quaternion estimate [TR270 §2](spin270.md). The ST227 face comparison is not required here.

## 1. A one-step bound with no coefficient restriction

Take the same isotropic pure Wilson SU(2) transfer $R=T/\|T\|$ with temporal links integrated, both spatial half actions, Haar probability, $V=s^3$, $8\mid s$, $\beta_0\le\beta$, $\log\beta\le V$, $s\ge s_0$. Use the fixed tree and $q=2V+1$ triangular coordinates in TR270 §1. The estimate is about this tensor decomposition. It is not intrinsic spatial entanglement. Use the entire product Haar space with zero transfer off the invariant sector. Keep all winding variables.

On two copies let $S_A$ exchange coordinates in $A$ and $S_{A^c}$ the others. Let $D=R^{1/2}\otimes I$. There is an absolute $c>0$ such that
$$
                  \boxed{\ \|D S_A D\|\le e^{-cV}.\ }              \tag{1}
$$
This holds for the explicit alternating choice below, and for all but an $e^{-cV}$ fraction of **all** $2^q$ choices. The second copy needs no spectral restriction. In particular for each such split, every unit amplitude $w$ of Schmidt rank at most $r$ across $A\mid A^c$, with no bound on any coefficients of its representation,
$$
 \|R^{1/2}w\|^2\le r e^{-cV},\qquad
 \|1_{[\rho,1]}(R)w\|^2\le r e^{-cV}/\rho \quad(0<\rho\le1).         \tag{2}
$$
This excludes ill-conditioned signed sums as well as orthogonal ones, for example any sum of $e^{o(V)}$ fully separated products. It is also uniform for overlap with **every** normalized surviving band unit after any wait. It suppresses exactly the same trials against the Perron state.

## 2. A test against every fixed replacement

Let $S(x)$ be total spatial action. With $H$ a sufficiently large absolute constant, put $E=\{S(x)\le HV\}$, $F=E^c$. The diagonal integral of $R$ on $F$ is at most
$$
        e^{C V-HV/2}\beta^{9/2}\le e^{-cV}.                         \tag{3}
$$
Indeed the temporal tree integration and Perron trial of RC270 §3 give $R(x,x)\le e^{CV}\beta^{3q/2}e^{-S(x)}$. Keep half the spatial weight for RC270 (2). Thus $\|\mathbf1_F R^{1/2}\|^2\le e^{-cV}$ by the trace bound and the thermal probability $p_j(F)$ is at most this same upper for every $j\ge1$, using $R^j\le R$ and $Z_j=\operatorname{Tr}R^j\ge1$. The diagonal trace formula follows also from the Gram factorization in TR270 §5.

Write $x=(a,b)$ for $A,A^c$ and fix **arbitrary** replacement coordinates $a_*$. Define $G_{a_*}=\{x:(a_*,b)\in E\}$. We show uniformly for the splits in (1) that
$$
       p_j(G_{a_*})\le e^{-cV}\quad(8\mid j),\qquad
       \|\mathbf1_{G_{a_*}}R^{1/2}\|^2\le e^{-cV}.                    \tag{4}
$$
Constants in exponential bounds may decrease. In particular a typical row is very unlikely to stay typical on substituting an independent block, regardless of its law.

### The masks and their cost

Index the vertical increments of a horizontal direction-one link by its column and its **upper** layer $i=1,\ldots,s-1$. In the chosen tree the left multiplier is $X_i X_{i-1}^{-1}$, the inverse of the triangular square based below it. Use columns at even-even horizontal bases. The explicit $A$ consists of just the even-indexed increments of those columns.

Take $\delta$ small enough that a chord ball of radius $\delta/\sqrt\beta$ has conditional probability at most $1/4$ for any one raw link given the rest, by the $6\beta$ field bound of TR270 §3. Set $\alpha=1/192$, choose $L$ large with $\alpha L^2/32>H$, then an even constant $K$ large enough that $\lfloor K/32\rfloor\ge2048 L^2/\delta^2$. Increase the fixed lower thresholds for $\beta,s$ as necessary. In each column take every terminal horizontal $12$ square at layer $z=K,\ldots,s-1$ with its $K$ consecutive increments $z-K+1,\ldots,z$. A window is good if it has at least $\lfloor K/32\rfloor$ internal pairs $i,i+1$ with $i$ odd, the odd slot outside $A$ and the even one inside $A$. Require that for **each** residue of $z$ modulo $K$ at least half of its windows are good.

The explicit split works. Under independent fair mask bits, at least $K/2-1$ candidate pairs per window are disjoint with success probability $1/4$ each. By the binomial tail the failure probability is below $1/4$ for $K$ large. Within each residue the windows are disjoint and number at least $c_K V$. A second binomial tail and union over $K$ residues prove the asserted exponential exception. Masks on unrelated links may be arbitrary.

### Conditioning without changing the transfer

Use the ordinary thermal path of period $8\mid j$. For any $l$ distinct even time rows, even allowing separate fixed replacements, require $G$ on all of them. At a row satisfying $G$ some residue must have at most an $\alpha$ fraction of misses among its good windows, a miss being a recombined terminal square at chord greater than $L/\sqrt\beta$ from identity. Otherwise across residues there are at least $\alpha (s/2)^2(s-K)/2$ misses among distinct squares, contradicting the action bound for $s\ge2K$. Paying $K^l$ possibilities, fix one such residue per row.

Restore all raw links before tree fixing. Leave free just the upper direction-one edges at the selected odd slots of good windows in those residues. Freeze everything else, including all temporal links and the spatial tree. These edges are nontree, separated by horizontal parity, odd height and even time, so no two share a face, also through the periodic seams. They are conditionally independent. Their gauge changes are fixed. Varying one such link changes its two adjacent vertical increments. In the recombined column the second is replaced, so exactly the odd multiplier depends on this link, by fixed left and right isometries. There are no other dependencies in the terminal square. Indeed layer-zero horizontal links are reconstructed using only layer-zero data. The other three edges use separate columns. Vertical wrap links are not needed. An earlier recombined starting value can be random and is known on processing windows upwards.

Thus at each good window, given the earlier free links, the terminal chord misses with probability at least $1/96=2\alpha$ by TR270 §2 on the independent diffuse multipliers with fixed interleaved factors. This argument uses only the first-copy Wilson conditional. For $n$ tested windows across the rows, the probability of at most $\alpha n$ misses is at most
$[e^\alpha(1-2\alpha(1-e^{-1}))]^n$ by successive conditioning. Since $n\ge c_K Vl$, the total including the residue choices is at most $e^{-cVl}$. This gives the first part of (4). For the second, use the same replacement on all rows and bound
$\operatorname{Tr}(\mathbf1_G R\mathbf1_G)^j\le Z_j e^{-cVj/2}$
by imposing only the even-row constraints. Take trace roots at fixed cutoff along multiples of eight. The ordinary $Z_j^{1/j}\to1$. This argument never identifies a repeated swapped transfer integral with the unswapped Wilson law.

## 3. From events to all signed amplitudes

Use $Q=\mathbf1_E\otimes I$. The conjugate $S_A Q S_A$ acts fiberwise over the second copy as multiplication by $\mathbf1_{G_{a_*}}$. Thus
$$
 \|D S_A D\|\le \|D(S_A Q S_A)\|+\|(1-Q)D\|\le 2e^{-cV/2}
$$
by splitting immediately to the right of $S_A$, using (3)–(4). Reduce the exponent. No assertion that the swap itself preserves the physical subspace.

For a unit $v$ put $f=R^{1/2}v$. Test (1) on $v\otimes(g\otimes h)$ for unit $g,h$ on the two factors of copy two. The resulting expectation equals $\|(\langle g|\otimes I)f\|^2$. Hence every squared Schmidt coefficient of $f$ is at most $e^{-cV}$. Project its first factor to the span of the at most $r$ left vectors of $w$ and use Cauchy. Taking the supremum over $v$ proves (2). The same computation works for separable Hilbert spaces by finite tensor approximation. In particular applying the estimate to $u=R^{1/2}v$ on a normalized band costs $\|v\|^2\le1/\rho$, even if the observed overlap with any prescribed operator is tiny.

There is also an event version with arbitrary within-block dependence. Given any proposed law $\xi\otimes\eta$ on $A,A^c$, let $b\mapsto h(b)=\int\mathbf1_E(a_*,b)\,d\xi(a_*)$. Replace $E$ by $E'=E\cap\{h\le e^{-cV/2}\}$ using the exponent of (4). Its proposal probability is at most $e^{-cV/2}$. The complementary projection compressed by $R^{1/2}$ has norm exponentially small by (3) and (4), since $\mathbf1_{\{h> e^{-cV/2}\}}\le e^{cV/2}h$. The same holds for the thermal probability at $8\mid j$. Intersect the events $E'$ for up to $e^{c'V}$ product components, with $c'$ sufficiently small. The operator and thermal bounds on the bad union add by positivity. Thus the sampling failure of TR270 (3)–(4) applies to these mixtures with a reduced exponent. This also covers the unblocked full products without ST227 on the stated coupling range.

## 4. The obstruction to using partial swaps for the physical heat

Let $\sigma=R^M/Z_M$, $\tau=\sigma\otimes\sigma$, $8\mid M$. The uniform mean of $\operatorname{Tr}\tau S_A$ over all masks is the product-test acceptance
$$
 2^{-q}\sum_A \operatorname{Tr}[(\operatorname{Tr}_{A^c}\sigma)^2]
   =\operatorname{Tr}\left[\tau\prod_{i=1}^q (I+S_{\{i\}})/2\right]
   \le e^{-cV}.                                                     \tag{5}
$$
For each good mask, insert $Q$ and $1-Q$ to the right of $S_A$ and use Hilbert–Schmidt Cauchy against $\tau^{1/2}$. The latter term costs at most $\sqrt{p_M(F)}$. The former costs at most $(\operatorname{Tr}\tau S_A Q S_A)^{1/2}$ since $S_A Q=(S_A Q S_A)S_A$. This is bounded by (4) integrating the independent second row. The exceptional masks cost at most their fraction. The identity follows by expanding the commuting product and contracting two copies in an orthonormal basis, first for finite tensor spaces then by trace-norm approximation. Compare Aram Harrow and Ashley Montanaro, [Appendix B, Lemma 2 and its proof, pp. 29–30](https://arxiv.org/pdf/1001.0017#page=30), for the finite-dimensional identity.

The complete swap $J=S_A S_{A^c}$ gives instead $\operatorname{Tr}\tau J=Z_{2M}/Z_M^2$. For an absolute $a>0$ sufficiently small and $P=1_{[e^{-aV},1]}(R)\otimes I$, every good mask satisfies
$$
 \boxed{\quad \frac{Z_{2M}}{Z_M^2}
   =\operatorname{Tr}\tau S_A(I-P)S_{A^c}+O(e^{-c'V}).\quad}         \tag{6}
$$
Indeed
$$
 |\operatorname{Tr}\tau S_A P S_{A^c}|
 \le\operatorname{Tr}\tau S_A P S_A
 \le e^{aV}\|D S_A\tau^{1/2}\|_{\rm HS}^2 .
$$
The first inequality uses $[J,\tau]=0$ and bounds the trace of a positive sandwich against $J$. In the last norm split between $D$ and $S_A$ by $Q,1-Q$. The $1-Q$ term costs at most $\|D(1-Q)\|$ by (3). The $Q$ term costs at most $(\operatorname{Tr}\tau S_A Q S_A)^{1/2}$ as above. This proves (6). The discarded levels in $I-P$ include the null space. There is no identified energy on those directions.

In particular at $s=2M$ on [UV235](outside235.md), $M/m\to A_0>0$, the complete swap is at least $\exp(-o(V))$ by the finite cube bound of [SH170i §4](heat170i.md) on its inputs. The exponentially small terms cannot even give a fixed fraction of this lower bound. Any attempt to factor the full swap through intermediate transfer levels above $e^{-aV}$ loses essentially the **whole** answer on these masks. Inserting an actual positive-time Wilson smoothing step there has the same failure by the last norm estimate. This applies even if the desired $41/50$ purity holds.

## 5. Costs and discrimination

* Repeating the experiment on $k$ genuinely independent pairs of copies multiplies the fixed-mask expectations and raises the operator norm bound to its $k$th power for the tensor product. Repeating one mask or sample gives no such independent evidence. The average in (5) uses one shared subset on both copies. If sampling a Bernoulli success of mean $p>0$, $1/(p\epsilon^2\zeta)$ independent trials rounded up suffice by Chebyshev at relative error $\epsilon$ and failure probability $\zeta$. Obtaining even one success with probability at least $1/2$ requires at least $1/(2p)$ trials by the union bound. These statements do not supply a preparation algorithm.
* Adjoin a two-state transfer of eigenvalues $1,r$ on the unswapped side, with independent stationary law. For the partial exchange acting only on the original selected slots, (1) persists by tensoring with a contraction, while full purity is multiplied by $(1+r^{2M})/(1+r^M)^2$. For $r=e^{-1/m^2}$ this tends to $1/2$ even with arbitrarily small positive stationary weight. A static bit gives exactly $1/2$. For $r=e^{-g/m}$, $g>0$, the factor tends to one as the fixed aspect is increased after the scaling limit. Similarly tensoring with the six zero-mode-deleted massless modes of [CR266 §1](crit266.md) leaves the partial norm upper intact and forces failure of the full purity test. These are controls on the inference. No auxiliary sector was introduced into the Wilson proof.

**Decision.** Retire the low-rank trial and the intermediate smoothing for these splits. The adverse term in (6) remains large even in the vacuum. Approach the full exchange directly with no intermediate projection, or subtract a reference while controlling the resulting signed difference on the entire complementary space. The physical upper on heat, unselected simplicity, total interacting match and physical edge remain open.
