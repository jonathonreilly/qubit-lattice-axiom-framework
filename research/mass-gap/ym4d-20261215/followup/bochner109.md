# BP109. Mixing common pins for simultaneous holes

20 December 2026 UTC. Working argument, OpenAI GPT-6.3 Astra max. Use the true stationary normalization of [SG34 §1](score34.md), the scales and local geometric estimates of [RH108a](growing108.md) where indicated, and no empirical or continuum premise. Independent checks remain open.

## 1. What to estimate on one neighboring row

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, half trace, periodic spatial side $n\ge 4$, infinite stationary time first. Write $X$ for row zero. In temporal gauge, the two transported neighbors $Z=(Y,W)$ are conditionally iid with law per neighbor
$$
 p_x(dy)=\frac{\exp(\beta x\cdot y)h(y)\,dy}
                  {\int\exp(\beta x\cdot v)h(v)\,dv},\qquad h=M\psi
$$
where $M$ is the spatial half weight and $\psi$ the normalized positive Perron vector. This follows by multiplying normalized transitions in the reversible chain with stationary law $\pi=\psi^2dx$. Write $P$ for the transition on invariant readings, $d(f)=\langle f,(I-P)f\rangle$. Independent changes of temporal gauge are unnecessary. Restoring temporal rails gives the same transported rows and the same invariant readings by [KT28 §1](kinetic28.md).

Take finitely many disjoint sets of spatial links called holes, with no face meeting two. Initially retain the row outside the holes. One may also reveal a separate cell label in each hole, determined by that hole and the initially retained exterior. The label may reveal the entire hole on failure. Write $S$ for the resulting record, $i$ for an unrevealed hole, $X_i$ for its links and $X_{-i}$ for the rest of the row. At fixed $S,Z$ the remaining $X_i$ are independent. Indeed the conditional density before labels is proportional to
$$
 M^2(x)\exp(\beta x\cdot(Y+W)).
$$
After labels each factor is restricted separately. At fixed $X$, the law of $Z$ is unchanged. These two conditionings will be used in different parts of the argument.

At each $x$, let $U_i$ embed centered functions of $Y_i$ isometrically in $L^2_0(p_x)$. Put
$$
 G_x=(U_i^*U_k)_{i,k},\qquad
 \Lambda(x)=\|G_x\|=\sup_{v_i}
 \frac{E_{p_x}|\sum_i v_i(Y_i)|^2}{\sum_i E_{p_x}|v_i(Y_i)|^2}.       \tag{1}
$$
The supremum is over centered functions with nonzero denominator. Use zero for an empty family. This is a signed covariance test on one actual arm. With two holes $\Lambda=1+\rho$, where $\rho$ is their maximal correlation on **that arm given the full row**. This follows by optimizing the cross term and taking equal norms. In general $1\le\Lambda\le\#\{i\}$ for nonempty nontrivial blocks. One may bound $\Lambda$ by one plus the top eigenvalue of the matrix of pairwise maximal correlations with zero diagonal. This loses cancellations.

Suppose at fixed $S$, for each hole and all admissible row functions $g$,
$$
 D_i(g):=E[\operatorname{Var}(g\mid S,Z,X_{-i})\mid S]
 \ \ge\ a_i E[\operatorname{Var}(g\mid S,X_{-i})\mid S],\qquad 0<a_i\le1. \tag{2}
$$
All functions suffice. For the growing-hole application use the closed subspace invariant under the interior vertex gauges of the unrevealed holes, with labels invariant under these gauges. Write $a_*=\min_i a_i$. If
$$
             (1-a_*)\operatorname*{ess\,sup}_{x\mid S}\Lambda(x)
                               \le 1-\eta,\qquad \eta>0,             \tag{3}
$$
then
$$
 \boxed{\ \eta\operatorname{Var}(f\mid S)
             \le E[\operatorname{Var}(f\mid S,Z)\mid S]\ }.           \tag{4}
$$
With no remaining hole the left side vanishes. Under a common margin for almost every record, integrate and predict by $f(Y)$ to get $E\operatorname{Var}(f\mid S)\le 2d(f)/\eta$ on the physical space. A failure set **measurable from the record** can instead be charged by $E[1_{\rm fail}|f|^2]$ on the right of this last upper. A failure set selected after seeing the missing values may change the product law.

## 2. Integrated Bochner calculation

All norms here are conditional on $S$. Let $J$ include row functions into joint functions of the row and pins, $Q_i=I-E[\cdot\mid S,Z,X_{-i}]$, $A=\sum_i Q_i$, $B_i=J^*Q_iJ$ and $L=\sum_i B_i$. The $Q_i$ commute by the product property. If using interior invariants, first define these operators on the full spaces. Simultaneous transformations at these interior vertices on all three rows preserve the joint law at fixed record, commute with the conditional projections in the sense of their pullbacks, and preserve each hole. Thus $B_i$ and $L$ preserve the admissible subspace, while $J^*$ on the full space still conditions on the raw row. This last point keeps both arms independent. Each $G_x$ is unitarily conjugated under a simultaneous coordinate change.

For $D=\langle g,Lg\rangle=\sum_i D_i(g)$, expansion gives
$$
 \begin{aligned}
 \|AJg\|^2&=D+\sum_{i\ne k}\|Q_iQ_k Jg\|^2,\\
 \|Lg\|^2&=\|AJg\|^2-E\operatorname{Var}(AJg\mid X).
 \end{aligned}                                                       \tag{5}
$$
At fixed $X=x$, $Q_iJg$ depends on $Z$ only through $Y_i,W_i$. For the centered part on two arms the Gram norm is at most $\Lambda(x)$. Indeed, decompose each local centered function into its two single-arm parts and the remainder centered in both variables. The three kinds are orthogonal also across holes. The mixed Gram matrix has blocks $U_i^*U_k\otimes U_i^*U_k$. It is the compression of $G_x\otimes I_{L^2_0(p_x)}$ by the direct sum of the isometries $I\otimes U_i$. This argument works on the Hilbert tensor products by density.

The operator $B_i$ kills functions of $S,X_{-i}$, and (2) gives $B_i^2\ge a_i B_i$ by spectral calculus on their orthogonal complement. This splitting preserves interior invariance, since the conditional projection commutes with those gauges. Hence
$$
 E\operatorname{Var}(AJg\mid X)
 \le E\big[\Lambda(X)\sum_i\operatorname{Var}(Q_iJg\mid X)\big]
 \le \|\Lambda\|_\infty\sum_i(D_i(g)-\|B_i g\|^2)
 \le (1-\eta)D .                                                     \tag{6}
$$
It is enough to verify the first and last expressions of (6) directly for the actual $g$ space. In particular, no worst-case maximal correlation of arbitrary pin functions is logically required.

Equations (5)–(6) give $\|Lg\|^2\ge\eta\|AJg\|^2\ge\eta\langle g,Lg\rangle$. The kernel of $L$ consists of constants at fixed record. Indeed each $Q_iJg=0$ implies that $g$ ignores that coordinate almost surely in each conditional product, so $g$ is constant on that product. The products for different pins have equivalent measures because Wilson densities are strictly positive and the row restrictions are common. Equivalently use (2) and the full support relative to the product of the restricted Haar factors. Thus $L$ has a bounded inverse on the centered subspace by the spectral theorem. Solve $Lg=f-E[f\mid S]$. Then
$$
 \operatorname{Var}(f\mid S)
   =\langle AJg,Jf-E[f\mid S,Z]\rangle
   \le\eta^{-1/2}\sqrt{\operatorname{Var}(f\mid S)}
                   \sqrt{E[\operatorname{Var}(f\mid S,Z)\mid S]} .
$$
Every summand of $AJg$ is centered at fixed pins. This proves (4). Subtracting the mixed squares in (5) when checking (6) would require retaining them in the last Cauchy bound as well.

## 3. Growing holes without paying for the union

Use [RH108a §§1–4](growing108.md) with its constants and assumptions, including [BG107a (9)](bulk107extra.md). Place $k$ holes of side $m$ with disjoint radius-$R$ row neighborhoods including their collars. In a neighborhood that passes the good-exterior test based only on initially retained links, use its chosen gauge and distributed-bridge cap from RH108a §4. Reveal whether the hole belongs to the cap. Keep the whole hole if the exterior fails or the cap fails. Thus an unrevealed hole has a good exterior and lies in its cap. This is a record containing flags and exceptions. The bare exterior carries less information.

Conditioning on all other raw row coordinates at a successful hole, their labels are already determined. Before restricting this hole to success its cap mass is at least $1-e^{-c\beta R^{-\gamma}}$. RH108a §4, equation (5), compares against a conditional variance before the cap restriction. For (2) the right-hand pin variance must itself be **restricted**. The following argument makes this change.

In the notation of that proof let $T$ be the interior vertex gauges at this hole and $y$ the axial variables, so the integrand for invariant $g$ is independent of $T$. For a set of $(Z,T)$ of original conditional mass at least $1/2$, the conditional density of $y$ is at least $\ell=\exp(-C\beta m^2R^{-\gamma})$ throughout the cap against probability Haar. The original marginalized density is at most $u=\exp(Cm^3\log\beta)$. Both assertions concern a fixed exterior and use the same changes of variables as RH108a. Transporting the two neighbors to temporal gauge leaves the incident face costs unchanged. Let $p$ be the original cap probability and $p_z$ its conditional probability given the pins and $T$. The good pin restriction after success is weighted by $p_z/p$. Its density of $y$ on the cap is at least $\ell/p_z$, whereas the cap marginal has density at most $u/p$. In the variance comparison the two new factors cancel. Integrate over the original good pins, then remove $T$ from the conditioning by total variance. This proves (2) with
$$
             a_*=\tfrac12 \exp(-C\beta m^2R^{-\gamma}-Cm^3\log\beta). \tag{7}
$$
There is no division by the probability that every hole passes. The integrated expected number revealed is at most $Ck e^{-c\beta R^{-q}}$ by the face implication and stationary tail of RH108a §4. The comparison (4) incurs no union error because the values on failures remain visible.

For instance, $\|\Lambda\|_\infty\le 1+a_*/2$ on each such record would give $\eta\ge a_*/2$. Even this one-arm estimate on the indicated Wilson law remains unproved. The packing above allows a vanishing spatial fraction as $m/R\to0$. The general comparison also permits a fixed density of separated individual links, but (7) then lacks the prescribed buffers. For arbitrary noninteracting blocks of at most $b$ links one always has (2) with $a_*=\exp(-4\beta b)$ by comparison to their common normalized spatial weights. Indeed the two temporal factors together lie between $e^{-2\beta b}$ and $e^{2\beta b}$. Every conditional distribution of the block therefore contains that fraction of the common probability. For the claimed variance inequality with the **mixture** on the right, use the return kernel from the block to the pins and back. Its rows contain that same fraction of the common probability. Iteration contracts oscillation by $1-a_*$ per step. Self-adjointness and density of bounded tests give the same norm bound on the centered subspace by the spectral theorem, proving (2).

## 4. An unconditional resolution bound on the whole row

Here no pin Gram estimate or geometric input is required. Let $N=3n^3$, $\beta\ge1$. Partition every spatial link into finitely many Borel cells of chord diameter at most $r\le1$, and let $C$ be the whole row's cell list. Write $R_C(f)=E\operatorname{Var}(f\mid C)$. Then for every physical reading
$$
 R_C(f)\le 4\exp(C_0\beta^2Nr^2)\,d(f).                              \tag{8}
$$
There is a more economical exponent if one refines an exceptional set of cell lists to diameter $r/\sqrt\beta$ on each link. For $t\ge 1$ and $r^2\le1/\beta$ there is such a record $C'$ with
$$
 \begin{aligned}
 \Pr(\text{list refined})&\le C_1 e^{-c(N+t)},\\
 R_{C'}(f)&\le C_1\exp[C_1\beta r^2(N+t)]\,d(f)
                      +C_1 e^{-c(N+t)}\|f\|^2.                     \tag{9}
 \end{aligned}
$$
The selection in (9) uses the stationary law and is independent of $f$. It can be costly to compute. The first estimate keeps only the cells in every case.

**Comparison inside a cell.** At each list choose a representative $x^0$ and write $v_i=x_i-x_i^0$. Multilinearity over the reals of the half trace of a spatial plaquette, with quaternion conjugation on reversed links, gives
$$
 \log M^2(x)=\text{constant}+\sum_i b_i\cdot v_i+O(\beta Nr^2).
$$
Indeed every term with at least two increments costs at most $r^2$ before the coupling and there are boundedly many per face. Thus at fixed pins the normalized conditional density is within multiplicative factors $e^{\pm C\beta Nr^2}$ of the product of the cell restrictions of Haar tilted by $(b_i+\beta(Y_i+W_i))\cdot v_i$. For two choices of pins $z,z'$ the affinity (integral of the square root of the product of densities) is bounded below by
$$
 \exp\big[-C\beta Nr^2-C\beta^2r^2\sum_i
            |Y_i+W_i-Y'_i-W'_i|^2\big].                            \tag{10}
$$
For the products, take the difference between the midpoint log normalizer and the average endpoint log normalizer. On each segment the second derivative is the variance of the corresponding difference of linear tilts, at most $\beta^2r^2|Y_i+W_i-Y'_i-W'_i|^2$. The normalization comparison above gives the other term.

An affinity at least $b$ gives overlap at least $b^2/2$ by Cauchy applied to the square roots of the lesser and greater densities. For any prior on those pins the pin-to-row-to-pin return then contracts oscillation by $1-b^2/2$, since the second step is a common channel. As at the end of §3 this controls the centered second norm. The reverse row-to-pin-to-row return has the same norm on centered functions, being the other order of a conditional expectation and its adjoint. Thus the mean conditional variance given the pins is at least $b^2/2$ times the variance of the mixture. Use $\sum_i|Y_i+W_i-Y_i'-W_i'|^2\le16N$ and predict by $f(Y)$ to prove (8).

**Price of restricting the pins.** In each list require both $\sum_i|Y_i-x_i^0|^2$ and its $W$ counterpart to be at most $K(N+t)/\beta$ for a large absolute $K$. Call failure $B$. Since $Nr^2\le N/\beta$, failure implies for at least one neighbor the symmetric event
$$
 F(x,y)=\{\beta\sum_i |x_i-y_i|^2>K(N+t)/4\}.
$$
For the stationary pair,
$$
 E[1_F|f(X)|^2]\le d(f)+e^{-c_2(N+t)}\|f\|^2.                       \tag{11}
$$
Indeed the symmetric event gives the half squared difference plus the real marked cross term. Normalize the temporal kernel here as $e^{-\beta\sum_i|x_i-y_i|^2/2}$ and spatial half weights by cost, so $M\le1$. On the event the kernel is bounded by $e^{-K(N+t)/16}$ times the kernel at half temporal coupling. The latter has Haar row integral at most $(C\beta^{-3/2})^N$ by the round three-sphere volume bound. The true Perron root is at least $(c_3\beta^{-3/2})^N$ by the unit normalized indicator of all links within $\beta^{-1/2}$ of identity. Its support has at least this order of Haar volume and both spatial and temporal costs in the exponent are $O(N)$ there. Divide the marked operator norm by that root and take $K$ large. This proves (11), also for unbounded second-norm tests. In particular $\Pr(B)\le 2 e^{-c_2(N+t)}$ by the constant test.

Refine every link to a finite partition of diameter at most $r/\sqrt\beta$ on any list with $\Pr(B\mid C)>e^{-c_2(N+t)/2}$. This gives the probability in (9). On the refined lists apply the proof of (8) within each new cell, with $\beta^2N(r/\sqrt\beta)^2=\beta Nr^2$. The integral of the pin-conditional variance over those lists is at most $2d(f)$ by prediction from $f(Y)$. On every other list test the variance at the mean of $f$ given the list and good pins event $B^c$. Its contribution on $B$ is at most twice the conditional second moment on $B$ (with indicator), plus $4 e^{-c_2(N+t)/2}$ times the full conditional second moment, enlarging $K$ if needed. On $B^c$ use (10) with the sum bounded by $16K(N+t)/\beta$. This event uses only the list and pins, so the conditional row law at each fixed pin is unchanged. Multiplying the restricted mixture variance bound by the good probability cancels its normalization. Integrate, use (11) twice and predict by $f(Y)$ to prove (9).

For $aj\to D_0>0$, $a\downarrow0$, $an\to\infty$, every unit vector of $P\ge e^{-H/j}$ has $d(f)\le H/j$. This applies to any nonzero output in that band renormalized after any wait. In (9) take $t=\log j$ and $\beta r^2(N+\log j)\le c_4\log j$ with $c_4$ sufficiently small. The prediction error tends to zero uniformly. Except on the refined lists the cells can have diameter of order $\sqrt{\log j/(\beta N)}$, which still retains substantial information at every link. For unrestricted outputs use their actual normalized Dirichlet cost. Neither estimate prices the retained coarse data.

## 5. Exact gapless test of the pin estimate

As a distinct model take the real free scalar on an even periodic spatial torus of side at least four, stationary time and positive mass parameter $\mu$. Use action $\beta/2$ times the sum of squared nearest-neighbor differences plus $\beta\mu^2/2$ times the sum of squared fields. Set $K=(8+\mu^2)I-\mathrm{Adj}_{\rm space}$ and let $R$ have Fourier multiplier $r(k)=e^{-\omega(k)}$ with $2\cosh\omega(k)=2+\mu^2+4\sum_{\ell=1}^3\sin^2(k_\ell/2)$. Then $R+R^{-1}=K$. The stationary chain is
$$
 Y=RX+\xi,\qquad \xi\sim N(0,R/\beta),\qquad
 \operatorname{Cov}(X)=\beta^{-1}(R^{-1}-R)^{-1}.
$$
The stationary covariance equation verifies this law. Expanding the conditional transition squares on adjacent steps gives diagonal precision $\beta K$ and off-diagonal $-\beta I$, as required.

Delete any nonempty independent set $I_0$ of sites, for example the entire even checkerboard, retaining its complement. Put $r_0=R_{ii}$. Given $X$, the normalized one-arm covariance on the deleted sites is $H=R_{I_0 I_0}/r_0$. In (1) the full Gram norm is exactly $\|H\|$. The normalized Hermite polynomials give orthogonal degree blocks with matrices $H^{\circ l}$ (entrywise powers) for $l\ge1$, by expanding the Gaussian exponential generating function. Each higher power is a compression of the preceding power tensored with an identity via unit Gram vectors of $H$. Thus the first degree attains the norm. Also (2) holds sharply with
$$
 a_i=\frac{(R^{-1}-R)_{ii}}{K_{ii}}
     =1-\frac{2r_0}{8+\mu^2}.
$$
In fact the conditional variances of $X_i$ before and after both pins are $1/[\beta(K_{ii}-2r_0)]$ and $1/(\beta K_{ii})$. The conditional regression of this scalar onto both arms has squared correlation $1-a_i$. The same Hermite identity gives powers of this number for all higher centered degrees. Hence
$$
 (1-a_*)\Lambda=\frac{2\|R_{I_0 I_0}\|}{8+\mu^2}\le\frac14 .         \tag{12}
$$
This verifies the simultaneous comparison with $\eta\ge3/4$ even at positive density. Nevertheless the normalized spatial sum is an eigenfunction with eigenvalue $e^{-\omega(0)}$. Taking $\mu=j^{-2}$ gives $j\omega(0)\to0$ and physical return tending to one after any wait. Its residual variance on deleting the independent set is at most $2\sinh\omega(0)/(8+\mu^2-2\|R\|)$ by the restricted stationary precision. It survives because the retained sites still predict it.

**Decision.** The full Wilson test still needs control of the signed term in (6) or another comparison. Even successful positive-density deletion would need an estimate forcing a change of the remaining prediction. For example, for a distribution of records, a lower $E_S E\operatorname{Var}(f\mid S)\ge b_j\|f\|^2$ on all centered directions with a common margin in (4) and $\liminf j b_j\eta>0$ would imply a strict physical contraction by spectral calculus. Here the outer expectation denotes the independent choice of record rule. The Gaussian control fails that rate. No matched total theory, unique vacuum or physical Wilson edge follows.

## Source and scope

The outside method is the integrated Bochner expansion in Xiaoyu Chen and Kuikui Liu, [Spectral Gap of Down-Up Walks via Trickle-Down, arXiv:2609.19514v1](https://arxiv.org/pdf/2609.19514v1), Lemma 1.3 on p. 4, Corollary 3.2 and the proof of Theorem 1.2 on p. 6, and §3.1, equation (3) and Lemma 3.3 on pp. 6–7. Their finite partite comparison controls cross terms of heat-bath residual projections using a matrix of influences of two-coordinate links. Their p. 3 and Remark 3 on p. 7 discuss related independent work. Here $B_i$ need not be projections. The compression in (5), two-arm calculation, inverse test and Wilson hypotheses are derived above. The source supplies no Wilson estimate. See also [finite checks](bochner109.py) and [output](BOCHNER109.txt). The checks use a finite latent pair and exact arithmetic. They supply no physical input.

