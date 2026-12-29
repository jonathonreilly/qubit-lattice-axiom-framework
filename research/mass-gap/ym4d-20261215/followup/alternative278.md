# SP278. A signed product on distinct blocks and a lower bound at the proposed tilt

29 December 2026 UTC. Working argument on [GP274 §§1,4](match274.md) and [HM273 §§1–2](match273.md) for the matched vacuum. The pressure lower uses [UV235 §§1–2](outside235.md) and the ordinary-torus comparison in [LM276 §2](local276.md). [Exact controls](alternative278.py). No empirical, phase or framework input. Same family as the lead, without independent verification.

Write $m=m_N$, $\beta=x_N$, $s=8\lceil m^5/8\rceil$, $V=s^4$. Use the ordinary periodic four-dimensional SU(2) Wilson law $W$, probability Haar and cost $\beta(1-\mathrm{Tr}\,U_p/2)$ once per positive face. No displacement in the coupling. Marks on the torus use the same selected history as on the unselected volume-first law. Its order is stationary time with both spatial half weights, integrated time links and each cylinder's own Perron divisor, then the spatial limit through multiples of eight at fixed depth, then the HM273 depth subsequence.

## 1. A single order without repeated sites

For $B$ real random readings $a_j$ on any common probability space, $|a_j|\le L$, put
$$
 M=B^{-1}\sum_j a_j,\quad
 D_k=\binom Bk^{-1}\sum_{|S|=k}E\prod_{j\in S}a_j,\qquad
 R=4L\sqrt{k/B}.
$$
For every even $2\le k<B$,
$$
              |D_k|^{1/k}-R\ \le\ \|M\|_k\ \le\ |D_k|^{1/k}+3R.       \tag{1}
$$
The signed average precedes the absolute value. There is no independence assumption here.

**Proof.** For each realization take $p(x)=\prod_{j=1}^B(x-a_j)$. All roots of $p^{(B-k)}$ lie in $[M-R,M+R]$. Here are the barrier details, following Mohan Ravichandran, [Proposition 3.1, pp. 7–8](https://arxiv.org/pdf/1609.04187#page=7), on the method of Batson, Marcus, Spielman and Srivastava. Above the largest root write $\Phi=p'/p=\sum_j (x-a_j)^{-1}$. For degree at least two, $h=1/\Phi$ is positive and concave since $(\sum r_j^2)^2\le(\sum r_j)(\sum r_j^3)$ for $r_j=(x-a_j)^{-1}$. Then $y=x-h(x)$ is still above the largest root, and concavity gives $h(x)-h(y)\le h(x)h'(y)$. Hence
$$
 \Phi_{p'}(y)=\Phi(y)+\Phi'(y)/\Phi(y)=(1-h'(y))/h(y)\le\Phi(x).
$$
By Rolle's theorem and monotonicity this step can be repeated with the same displacement $1/\Phi_p(x)$. The largest final root is at most $x-(B-k)/\Phi_p(x)$. Set $x=M+t$ with $t>2L$. The chord bound on $[-2L,2L]$ for $z\mapsto1/(t-z)$ gives $\Phi_p(x)\le Bt/(t^2-4L^2)$. Thus the upper excess is at most $tk/B+4L^2/t$. Choose $t=2L\sqrt{B/k}$ and repeat on the negatives. Zero $L$ is trivial.

The product $A$ of the $k$ final roots equals the sample average of the products on distinct $k$-subsets, by differentiating the coefficients and dividing by the leading coefficient. Thus $EA=D_k$, $|A|\le(|M|+R)^k$. If $|M|>R$ the roots all have the same sign and $A\ge(|M|-R)^k$. Otherwise $A\ge-(2R)^k$. Consequently $E(|M|-R)_+^k\le D_k+(2R)^k$. The triangle inequality gives (1). Already for independent fair signs $D_k=0$ but $\|M\|_2=B^{-1/2}$.

## 2. One ordinary field for the static comparison

For a fixed GP274 mark $F_i$, with endpoints within radius $d_i m+1$ around its origin, at a depth where this test is included, set $h_i=F_i-WF_i$. Choose pitch $P_i=2(d_i m+2)$, $q_i=\lfloor s/P_i\rfloor$, and $B_i=q_i^4$ grid points with coordinates $P_i/2+P_i j$, $0\le j<q_i$. Use
$$
 D_{i,k}=\binom{B_i}k^{-1}\sum_{|S|=k} W\prod_{z\in S} h_i(z).
$$
On **one field**, take a uniform subset of the grid, and keep the signed product. For each even $2\le k<B_i$ and every translation-invariant Wilson Gibbs law $\mu$ at the same cutoff,
$$
 |\mu F_i-WF_i|
   \le \exp(C\beta s^3/k)\,\big(|D_{i,k}|^{1/k}+24\sqrt{k/B_i}\big). \tag{2}
$$
Indeed restrict $\mu$ to the links based in the box and identify periodic coordinates. Conditional on exterior links only $O(s^3)$ faces differ, each in $[0,2\beta]$. Comparing normalizers too bounds the density against $W$ by $e^{C\beta s^3}$. All marked neighborhoods avoid the seam. Apply Jensen to the grid mean under that restriction, then (1) with $L=2$ under $W$.

Take $k=2\lceil\beta s^3/2\rceil$. Then $k/B_i=O_i(\log m/m)$ for each fixed $i$. Thus $\liminf |D_{i,k}|^{1/k}=0$ along the same HM273 subsequence for each fixed test suffices for a simple vacuum on the HM273 match. Indeed conditioning the cutoff law on invariant events preserves the Gibbs specification, since such events are exterior measurable modulo null sets by translating local approximations. Two positive limiting tails separated by continuity thresholds of a nonconstant profile coordinate would contradict (2) even on the further subsequence of good orders for that one coordinate. Equation (1) of HM273 or GP274 §3 then gives simplicity. No lower bound on a phase probability is used.

## 3. Two ordinary fields for the GP274 upper

Here $u=m^{-9/2}$, $U=uV$ and $k=2\lceil U/2\rceil$. On the included list let
$$
 A_{i,k}=\binom{B_i}k^{-1}\sum_{|S|=k}
                \left(W\prod_{z\in S} h_i(z)\right)^2,\qquad
 r=4\sum_i p_i^2\left(A_{i,k}^{1/k}+48\sqrt{k/B_i}\right).
$$
The same subset is used on two independent fields. Now $k/B_i=O((1+d_i)^4/\sqrt m)$, uniformly small since $d_i\le\log m$. With $J_m(u)$ the four-field normalized log moment of GP274 §4,
$$
               0\le J_m(u)\le e^5 r+e^{-U}/U .                        \tag{3}
$$
In fact (1) for $h_i(z)h'_i(z)$ with independent fields gives the parenthesis as an upper on the $k$-norm of that grid mean. Averaging over all torus shifts gives the full mean with the same bound, without any divisibility premise. Expand the product of the two differences using the centered $h_i$ on four fields. By the triangle inequality the full GP274 score divided by $V$ has $k$-norm at most $r$. Its absolute value is at most four. Outside an event of probability at most $e^{-5k}$ it is at most $e^5r$. Splitting the exponential mean gives (3), including the zero-norm case by continuity.

Vanishing $A_{i,k}^{1/k}$ for every fixed test suffices by summability and the trivial bound four. This implies the signed condition of §2. In fact, writing $M$ for the grid mean of $h_i$ and $N$ for that of $h_i h_i'$, Cauchy on all ordered $k$-tuples with replacement gives $(E M^k)^2\le E N^k$. Thus $\|M\|_k^2\le\|N\|_k$, and (1) applies again at the smaller order by monotonicity of norms. The larger order pays for excursions at probabilities on the scale $e^{-uV}$ even when the density cost in (2) is much smaller. The upper in (3) need not be sharp in rate.

## 4. A physical fluctuation on the actual four-torus

On the GP274 list with the stated UV235 inputs there exists $c>0$ such that for **every** $u>0$ and all sufficiently large depths
$$
                J_m(u)\ \ge\ c\min\{u m^4,1\}.                     \tag{4}
$$
In particular $J_m(m^{-9/2})\ge c/\sqrt m$. A zero limit requires $u m^4\to0$, strengthening [RS277 (7)](signed277.md) at bounded $um^4$. The lower itself tends to zero at the proposed tilt. We give the Wilson step first.

Choose a sufficiently late **fixed** UV235 stage $j$, $a=k_jm/m_{i_j}$ and the local conditional reading $F$ there with fixed limiting output coefficient as in LM276 §2. For $v=(2,1,1,1)$ in coordinate order $(0,1,2,3)$,
$$
                 \operatorname{Cov}_W(F,\tau_{av}F)\ge c_j>0.        \tag{5}
$$
Indeed UV235 §2 includes the pair $0,v$ in its enumeration of rational lists. Its one-color kernel is $(|v|^2-2(v_1^2+v_2^2))/(\pi^2|v|^6)=3/(343\pi^2)$, giving strictly positive normalized two-point limit $(3/343)^2$. Use the same finite-stage comparison with fixed slack as in LM276 §2. To recall the volume cost, tile the fine auxiliary side $H=mL_{p_N}$ by intervals of length $s$ and possible remainders. In each rectangle take internal links of an independent restriction of $W$, with independent Haar joins. At auxiliary coupling $y=\beta(N,p_N)$ the entropy cost per level-$i_j$ site is at most
$$
 C\big[(\beta+y)(m/m_{i_j})^4(1/s+1/H)+(m/m_{i_j})^4|\beta-y|\big].
$$
The new $1/s$ term tends to zero at fixed $j$. The other terms, the auxiliary selection and tile estimates are precisely the UV235 inputs. The fraction of windows lost at joins is $O_j(m/s+m/H)$ also for this off-axis pair. Off the joins, translation invariance and disjoint histories give the same two-site test. Choose the stage with combined raw scaled error below half of $54/(343^2\pi^4)$, using UV235 (4) and the fixed-stage variance normalization there. The $o(1)$ change to the limiting output coefficient does not exhaust the slack. The off-axis pair supplies the four buffers required below.

All four coordinates of $av$ have a positive buffer beyond the support width $w=2d_jm/m_{i_j}+2$. A one-step change of any coordinate $t$ in the separation, with the other coordinates arbitrary, changes the raw pairing by at most
$$
               (t-w+1)^{-1}+(s-t-w)^{-1},\qquad w<t<s-w-1 .        \tag{6}
$$
Use that axis as time. With row transfer $T$ divided by its own Perron value, both spatial half weights, integrated temporal links and $Z_s=\mathrm{Tr}(T^s)$, the numerator is $\mathrm{Tr}(A T^{t-w} B T^{s-t-w})$ for the two marked slabs. Entrywise in row variables $|A|,|B|\le T^w$. For eigenvalues $x,y$ of $T$ set $p=t-w$, $q=s-t-w$. The absolute eigenbasis summands with weights $x^p y^q$ sum to at most $Z_s$ by Cauchy on $A_{yx}B_{xy}$ and the two traces with the adjoint slab, bounded by the empty trace through the entrywise bounds. The same holds at $p+1,q-1$, or any nonnegative split. To compare terms at the two lags, on $x\le y$ use $(x/y)^p(1-x/y)\le1/(p+1)$ against weight $y^{p+q}$. On $x>y$ use $(y/x)^{q-1}(1-y/x)\le1/q$ against $x^{p+q}$. Terms with $x=y=0$ vanish. This proves (6), without any parity of the mark in that axis or finite-torus momentum cone.

Telescoping shows (5) with a smaller constant throughout a cube of radius $\eta m$ about $av$ for some fixed $\eta>0$. Approximate $F$, moved to a common positive-time placement, uniformly by a fixed finite linear combination $G=\sum_i b_i F_i$ as in GP274 §1. Uniform approximation of the output test survives conditional averaging. The covariance lower persists with slack. For every cell $C$ of side $\lfloor\eta m\rfloor$ and volume $b$, the average $G_C=b^{-1}\sum_{z\in C} G_z$ has variance at least $c_0>0$. Pair it with $G$ translated by $av$ from a corner, then apply Cauchy and boundedness. Each coefficient used in $G$ is fixed before increasing depth.

## 5. Keeping the even powers on each cell

Set $X_{i,z}=p_i(F_i^1(z)-F_i^2(z))$, with $X'$ an independent copy. The total score is $S=\langle X,X'\rangle$. Tile as much of the torus as possible by disjoint cells of §4, with count $n\asymp V/b$. Use one orthonormal direction per cell with entries $b_i/(p_i\sqrt b H_0)$ there, zero elsewhere, where $H_0^2=\sum b_i^2/p_i^2$. Its coordinate is
$$
       T_C=\sqrt b\,(G_C^1-G_C^2)/H_0,\qquad
       |T_C|\le2\sqrt b,\qquad E T_C^2\ge c_2 b .
$$
The bound on its magnitude uses $\sum_i p_i^2\le1$. For any integer $l\ge0$, $ES^l=\|E X^{\otimes l}\|^2$. Project the tensor onto the cell coordinates in every slot, then kill the entries with any coordinate of odd multiplicity. These orthogonal projections only decrease its squared norm. The second projection averages independent sign changes, with the **same** sign for all slots of a given cell. Thus by the exponential series
$$
 E e^{uS}\ \ge\ E\prod_C\cosh(u T_C T'_C).
$$
No independence between cells is used. Taking logs and applying Jensen, then $\log\cosh x\ge x^2/[4(1+|x|)]$ and independence of the two field pairs, gives
$$
           \log E e^{uS}\ \ge\
             \frac{u^2}{4(1+4ub)}\sum_C(ET_C^2)^2 .
$$
The scalar inequality follows from $\cosh x\ge1+x^2/2$ for $|x|\le1$ and monotonicity of $(\log\cosh x)/x$ for $x>0$ beyond one. This proves (4). Using only the second moment in the exponential series would give a logarithm instead of an extensive lower.

For the original GP274 bound on squared phase differences the sum of this pressure and a fixed positive multiple of the seam allowance $\beta/(su)$ is therefore at least of order $\sqrt{\beta/m}$, uniformly over $u$, since $s\asymp m^5$. Balancing these two terms alone suggests $u\asymp m^{-9/2}\sqrt\beta$. This is a floor on that certificate, without a matching upper or a positive lower on any phase difference.

## 6. Independent trials and controls

With exact centering, one trial for $D_{i,k}$ uses one uniform subset and one field, and a trial for $A_{i,k}$ uses one subset and two independent fields. One may replace each conditional mark by an actual output with fresh histories at every occurrence. Independent histories use the same underlying field within each product. If $WF_i$ is unavailable use a fresh independent reference field for **each** subtraction, costing $1+k$ and $2(1+k)$ fields respectively. Sharing one random subtraction over a product changes its expectation. Absolute values per trial are at most $2^k$ and $4^k$. To estimate the signed numbers to absolute accuracy $\epsilon^k$ with failure probability $\eta$, Chebyshev suffices with $\lceil(4/\epsilon^2)^k/\eta\rceil$ and $\lceil(16/\epsilon^2)^k/\eta\rceil$ independent trials respectively. The estimates exclude the cost of generating exact fields.

For (4) there is an additional obstruction to reusing a sample. Replacing the pair law of $X$ by a probability on $n_0$ samples with weights $w_j$, and then using its **full** product with itself, gives
$$
 \sum_{j,l}w_jw_l e^{u\langle X_j,X_l\rangle}
 \ge \sum_j w_j^2 e^{u\|X_j\|^2}
 \ge n_0^{-1}\exp\big(u\sum_j w_j\|X_j\|^2\big).
$$
This is Cauchy followed by Jensen. For an empirical law retaining average squared norm $\ge c_3V$, an $o(1)$ normalized pressure requires $\log n_0\ge(c_3-o(1))uV$. Such a positive mean energy holds for the true law by §5 and $\|X\|^2\le4V$ gives concentration of the mean for growing independent samples with equal weights. This restriction does not apply to a statistic dropping the diagonal or two independently sampled lists. Ordinary independent four-field trials have the sufficient bound $\lceil e^{4uV}/(\epsilon^2\eta)\rceil$ for relative tolerance $\epsilon$ at failure probability $\eta$ for the exponential mean, as in GP274. Repeating the whole experiment $l$ independent times and multiplying the weights multiplies both the log moment and its extensive normalization by $l$.

* On $n$ independent cells of volume $b$ with one fair sign per cell and unit weight, the pressure is $\log[(3+\cosh(4ub))/4]/(ub)$. Thus the orders in (4) can occur without a static bias. On one point per cell the distinct centered products vanish exactly.
* Independent stationary fair signs at each spatial site refreshed at rate $\lambda>0$ have return $e^{-\lambda t}$. For samples at integer times on a $q^4$ grid a sign or the product of two independent copies has correlation ratio $\rho=e^{-\lambda}$ or $e^{-2\lambda}$. The $k$-norm of the grid mean is $O((1-\rho)^{-1}\sqrt{k/q^4})$. Indeed expose each spatial column in time order. For the sum, each martingale difference has conditional range at most $2/(1-\rho)$ by the geometric series of future conditional means. The conditional log moment bound by range squared times tilt squared over eight follows by integrating the tilted variance. Multiplication gives a Gaussian tail by exponential Markov, then integration gives the stated moment. On periodic columns normalized by their own trace the density relative to the stationary open path is at most two per column, from the closing transition divided by the stationary weight and the trace $1+\rho^q$. For a product use at most four per column. The resulting norm factor $4^{q^3/k}$ stays bounded at both orders here. Thus the distinct tests pass for each of these readings by (1).
* A single rate one has gap one. Independent layers of rates $1/l$, $l=1,2,\ldots$, have unique invariant constant and no positive gap, since finite products form a total family and their rates add. Every fixed sign still passes. For **any** wait the further unit interval has squared-norm ratio $e^{-2/l}$ on layer $l$, approaching one. Adding an observed fair static sign gives $D_{i,k}=1$ for every even $k$ on that sign. An invisible factor cannot be detected. A static bit of positive mass $p_m=\exp[-\sqrt{(\beta s^3)(uV)}]$ on $+1$ and remaining mass on $-1$, at the proposed tilt, has centered $|D_{i,k}|^{1/k}\to0$ at the smaller order since $|\log p_m|/k\to\infty$. Yet placing two positive and two negative copies in the appropriate order gives $J_m(u)\ge4+2\log(p_m(1-p_m))/(uV)\to4$ at unit weight. This distinguishes the two demands on the reference law. No Wilson realization or Gibbs comparison for this varying bit is assumed.

## 7. Sources and decision

Compared Yan Shuo Tan, [Lemma 2.4 and Theorem 2.7, pp. 2–4](https://arxiv.org/pdf/1612.06343#page=2). Independent copies turn an inner product moment into a squared moment tensor, and orthogonal averaging removes its noninvariant part. The theorem assumes finite moments of the required order for the lower. Our arrays are bounded at each cutoff. Full rotations would lose the separate coordinate bounds used in §5. Andrew Salmon, [The linear programming exponent of spherical designs, Lemma 2.2 and Proposition 2.5, pp. 5–6](https://arxiv.org/pdf/2612.00830#page=5), uses harmonic squared means and the diagonal weight for finite positive cubatures. In §6 only the diagonal argument survives, with the actual nonconstant radial weights. There is no cubature, harmonic vanishing or spherical design exponent for the Wilson readings. The derivative proof in §1 uses the real-rooted case of Ravichandran's barrier step. Independence of polynomial roots would be inapplicable.

Compared [OpenAI's arithmetic tensor source, lines 432–514](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L514). Its cut requires shared indices, a dyadic array, an integral divisible error and a relative norm error. The kernel dimension charges squared perturbation on one identity block before estimating a minor. Here unused tensor coordinates in §5 contribute squared norms, and the actual retained mass is certified by (5)–(6). No arithmetic minor bound is available. Separately [Levent Alpöge's outline, p. 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4) uses repeated lifts, level costs and one common period. The distinct December Alpöge–Anonymous–Claude [unofficial source mirror, M62381 lines 73–147](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L73-L147) compares a displaced square scale and absorbs logarithms under its growth hypotheses. No formal replay or archive verification. In (2) the order is set by the seam, and in (3) by the full tilt. A square-root order in the number of cells would give $\beta s^3/\sqrt{B_i}\asymp_i\beta m^7$, losing (2).

Searches of main code and open PRs on Wilson elementary symmetric moments, Wilson sparse signed products pressure, Wilson without replacement static, Wilson real roots derivatives, Wilson spherical replica pressure and Wilson Welch bound overlap found no corresponding proof. A frame-potential query also returned an unrelated chirality PR. Compared [LN215](line215.md), [RS277](signed277.md), [LM276](local276.md) and [GA30](activation30.md). No novelty inference.

**Decision.** Drop any positive lower cutoff on $um^4$ for the vanishing pressure test. First estimate the signed $D_{i,k}$ at $k=2\lceil\beta s^3/2\rceil$ separately for every fixed joint test. Products at the $k$ sites now have disjoint supports, and only their average needs control. For the stronger four-field estimate keep (3) at $u=m^{-9/2}$. The required product upper, simplicity on the unselected match, interacting identification and totality, GA30.5 and uniform relative contraction on the whole complement after all waits are open. GA30's spatial differences do not test the invariant atom.
