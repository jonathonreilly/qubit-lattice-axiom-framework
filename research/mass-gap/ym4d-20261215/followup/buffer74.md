# BF74. Magnetic information through an empty slab

19 December 2026 UTC. Input d0411179f. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [RT70 §1](rate70.md), [MF70 §§1–3](field70.md), [PS71](phase71.md), [GX71](gibbs71.md) and their local moment and adjunction estimates. Independent review open.

[IB74 (9)](invariant74.md) concerns consecutive layers. Here the distance **between** the layers goes to infinity. The result still has a restriction on this distance in terms of the bare coupling. We give the conditioning argument because a weak Gaussian limit of the readings alone would be insufficient for packing.

## 1. Statement

Use ordinary isotropic four-dimensional pure SU(2) Wilson theory, probability Haar, half trace, on even tori with adequate margins as below or in any translation-invariant infinite-volume Gibbs state. Put $\lambda=\sqrt\beta$. Fix a positive multiple $a$ of four and use dyadic $m$ with
$$
 m\to\infty,\qquad \beta\to\infty,\qquad
 m\le\beta^{17/36}/\log^A(2\sqrt\beta)                              \tag{1}
$$
for sufficiently large fixed $A$. Take two parallel three-dimensional cubes of side $k$ at layers $0,am$. Use coordinates centered in the tangential directions. They and a surrounding margin must lift, say all periods at least $4(k+am)$. Write $X,Y$ for their respective lists of internal tangential links up to vertex gauge. Take as $Z$ **any** observations of links outside the prism with tangential base that cube and normal interval $[-k,am+k]$. This includes observing all the lateral walls and the entire rest of the lattice. Use only links outside for $Z$, with boundary conventions immaterial if the tests below retain their margins.

For some constants $c_a>0$ and $D_a<\infty$, at all sufficiently large sizes in (1) with $k\ge D_a m$,
$$
                       I(X;Y\mid Z)\ \ge\ c_a(k/m)^3 .              \tag{2}
$$
Moreover for every $\epsilon>0$ one can choose $D_{a,\epsilon}$ so that with $k\ge D_{a,\epsilon}m$ and sufficiently large sizes,
$$
 E\left\|\mathcal L(X,Y\mid Z)-
           \mathcal L(X\mid Z)\otimes\mathcal L(Y\mid Z)
      \right\|_{\rm TV}\ \ge\ 1-\epsilon .                          \tag{3}
$$
This bounds from below the mean conditional influence of [IB74 (8)](invariant74.md). The results require only one invariant bit per selected patch on each layer. The same stored lists giving (2) can serve for all accuracies in (3). Unprocessed labels with the accuracy of [WT74](weight74.md) at block size $k$ and no erasures also suffice. Extra data on either side are harmless if $Z$ stays unchanged.

## 2. Keeping a distant exterior in the magnetic comparison

Fix a smooth nonzero nonnegative bump supported in $(-1/16,1/16)^3$. Use the two magnetic vectors $M_0,M_{am}$ of RT70 §1 with this bump, in a spatial cell of side $4m$. Each uses the scaled imaginary $12$ plaquettes with weights $b(x/m)/m$ and only the spatial paths of its own layer. Let $\mathcal E$ be all links outside a cube centered on the pair with radius $Rm$, where $R\to\infty$ and the cube lifts. One can always decrease $R$ if needed for the period margin. For every Gaussian continuity set of the pair of lengths,
$$
 \left\|\Pr((|M_0|,|M_{am}|)\in H\mid\mathcal E)
            -\Pr((|G|,|G'|)\in H)\right\|_1\ \longrightarrow 0 .     \tag{4}
$$
The three color pairs in $(G,G')$ are independent centered normal pairs of common variance $v=c(0)$ and covariance
$$
 c(a)=\int_{\mathbb R^3} (p_1^2+p_2^2)|\widehat b(p)|^2
              \frac{e^{-a|p|}}{2|p|}\,\frac{d^3p}{(2\pi)^3}.
$$

Here are the details of what changes in the magnetic argument. Work at fixed large dyadic enlargement $K$ before taking limits. Use the full paths of RT70 §1 in the lift at that enlargement. Each reading then differs from its original by a single rotation, hence the lengths agree pointwise, even if the two rotations differ. Use a real linear combination of the two vectors in these full paths, written $U(f)$, with $Y_t=\exp(it U(f))$. Multiply the characteristic equation throughout by any fixed exterior function $W$ with $|W|\le1$, allowed to depend on the sizes. Specifically we need
$$
 \left|E[W Y_t(U(f)-\mathcal D a_h)]\right|\le C_f/K^2+o_K(1),
 \qquad
 \|\langle a_h,\partial U(f)\rangle-\langle Pf,f\rangle\|_1=o_K(1),
                                                                    \tag{5}
$$
uniform for $0\le t\le1$, with the adjoint and cut potential of RT70 (4) at $q=f$. Here $C_f$ depends on the fixed coefficients and profiles, uniformly on bounded coefficient sets. The second bound is unchanged. The first has to be proved with the multiplier present.

* In the shorter range $m<\lambda^{79/100}$ use the **first-norm** comparison RT70 (4) and MF70 §§1–2. Their small-length extension uses only local estimates on the lifts, also available on the even tori with the margin growing in units of $m$. In this range $m^{5/4}\log^j(2\lambda)\le\lambda$ eventually for every fixed $j$. At $\lambda\ge m^{151/100}$ the reduced radius in MF70 §2 avoids a log loss depending on an arbitrarily large $\lambda$. The final pairing with $W$ needs only the displayed first norm. All entries of $a_h$ are in the fixed enlarged lift.
* In the longer range use PS71 (1)–(2), with GX71 §§1–3 for the stationary case. The first error there is **inside an expectation with the phase**. Keep $W$ in that expectation. The support of the cut potential and all sites $x$ in the outer local errors lie within $C_K m$ of the pair. The annular estimate of PC71 §4 and all first- or second-norm errors in PS71 are used for the original measure, before any conditioning. An outer factor of modulus at most one is free for these. In particular none of the reflection estimates for norms is made in a modified measure.
* For the adjunction in PS71 §2 applied to the first divergence, its singleton is within $O(\lambda^{3/4})$ of $x$. In §3 through the cut the extra centers are within $O(\lambda^{1/2})$ of $x$ and have radii of that order. Beyond the cut the retained sweeps have side at most $O(\lambda^{2/3})$, with new singletons at radius $O(\sqrt\lambda)$, including those used when the derivative hits the rotated color. The derivative of the original outer remainder there is taken before changing its paths just as in PS71. All these radii are $o(m)$ in this range. Consequently every derivative moved onto the phase has zero derivative on $W$. This is literal adjunction in the finite varied coordinates with the rest fixed, even for measurable $W$. PS71 (4) with $W$ in the expectation has exactly the same proof since the estimates there bound the sums of products of second norms on the direct links and the paths. Thus the phase costs in §2 and (9) of §3 stay unchanged. The norm estimates for unpaired divergences, in particular (8) there, require no derivative of $W$ either. This gives (5) at the same powers.

Finally the adjunction of $a_h$ itself acts only on the enlarged lift. With $V_m=\langle Pf,f\rangle$,
$$
 |(\partial_t+tV_m) E[W Y_t]|\le C_f/K^2+o_K(1).
$$
The initial value is $E W$. Integrate to 1 using the nonnegative variance, then take the supremum over $W$. The limiting quadratic form is the one above by MF70 §3. For clarity about the two limits, use a smooth compactly supported test on the two vectors invariant under their **separate** rotations. Its conditional expectation is the same for every choice of the enlarged paths. Fourier invert first with the coefficient frequencies restricted to a fixed ball. The omitted integral costs at most twice the integrable transform tail. Take the size limits and then $K$ large on the fixed ball before removing that tail. This gives first-norm convergence for the invariant smooth test. Smooth invariant upper and lower approximations on compact sets and arbitrarily large smooth cutoffs give (4), since the limiting law has total mass one. No convergence for the untransported vector pair with separate roots is needed.

## 3. A bit and its conditional entropy

Take the bit that the length is below its limiting median, on each layer. Denote the two bits by $S,T$. In the limiting pair both are fair and
$$
                   \rho_a=E[(2S-1)(2T-1)]>0 .                     \tag{6}
$$
Indeed $0<c(a)<v$. Represent both vectors by a common Gaussian vector of variance $c(a)$ plus independent noises of variance $v-c(a)$ per coordinate. The conditional probability of the ball given the common vector is continuous, positive at zero and tends to zero at infinity. Thus (6) is four times its strictly positive variance. In the WT74 case using representatives changes each vector by $O(m^3/k^6)$ or less, by telescoping paths of length $O(m)$ over $O(m^3)$ summands of weights $O(1/m)$ and multiplying by $\lambda$. This changes a bit with probability tending to zero, so (4) still holds for the bits.

For every $\delta>0$ there is a fixed margin $M_\delta m$ so that the conditional table of the two bits given everything outside that box differs from the limiting table in expected total variation by at most $\delta$ for all sufficiently large sizes with room for the box. Otherwise take diverging margins and sizes contradicting (4). By Jensen the same holds for any coarser outside data. Thus also the mean conditional entropy of $S$ is at least $\log 2-o_\delta(1)$, by continuity on the two-point simplex. The unconditional probability of disagreement approaches $(1-\rho_a)/2$ within $\delta$.

Fix a sufficiently small $\delta$ depending on (6). Pack $J\ge c_\delta(k/m)^3$ translated cells in the central half on a regular grid with their $M_\delta m$ boxes disjoint, increasing $D_a$ to fit them. Use the entropy chain of IB74 §5. For any ordering, all preceding first bits and $Z$ are outside the current box. Per patch the lower is at least
$$
            \log 2-o_\delta(1)-H_2((1-\rho_a)/2+\delta)>0 .
$$
Choose $\delta<\rho_a/2$ here. This proves (2).

## 4. Distinguishing two draws

Let $k/m\to\infty$. Thin the fixed grid in §3 to a subgrid with spacing of order $\sqrt{k/m}$ in units of $m$, retaining $n\to\infty$ pairs. Write $P$ for the original law and $Q$ for the law with the same $Z$ and independent conditional draws of the two sides. Set $A_i=2S_i-1$, $B_i=2T_i-1$ and $D=n^{-1}\sum_i A_iB_i$ on that subgrid.

Under $P$, $D$ tends to $\rho_a$ in second norm. For the off-diagonal second moments, (4) with box radius a fixed small fraction of the spacing gives
$E_P[A_iB_iA_jB_j]=\rho_a E_P[A_jB_j]+o(1)$ uniformly for $i\ne j$, since the other pair is outside the box. Under $Q$ the off-diagonal moments are
$$
         E_P[E_P(A_i A_j\mid Z) E_P(B_i B_j\mid Z)]=o(1).
$$
Indeed the first conditional expectation tends to zero in first norm by conditioning first on the whole exterior of the box around $i$, using that $A_j$ and $Z$ are there. Both diagonal contributions are $1/n$. Hence $D$ tends to zero in second norm under $Q$. The event $D>\rho_a/2$ separates the laws with probability difference tending to one. This proves (3) along every diverging aspect, hence the stated fixed thresholds by contradiction.

The test leaves the intervening slab wholly unobserved. It rules out small absolute conditional influence for these separated layers even at some fixed positive separation-to-width ratios in (1). The constants depend on the lag. No estimate at a prescribed unit aspect, at lengths much larger than (1), or under conditioning on the intervening slab follows. In particular the number of bits available at one scale does not imply their persistence at arbitrarily many scales.
