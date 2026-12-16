# UT34. Undifferenced scalar tensors on the stationary Wilson cut in polynomial boxes

16 December 2026 UTC. Same-family exploratory argument for ordinary isotropic Wilson SU(2). The improvement over [SP33](symmetric33.md) is to keep all coefficients of separated products of the original radial marks, including constants. The cost is a volume ceiling. For [SC33](scalar33.md)'s elementary hypercubic scalar we obtain a genuine cut denominator for the **pure** fine constant on a smaller volume range. Both results admit a massless control.

We assume the unseeded inputs of [W33](ward33.md), [RP33](pairs33.md), SP33, [BW33](windows33.md) for the packet calculation. For the elementary scalar use [H17.3](heat17.md), the local Ward and Green identities of [W10](ward10.md), [W11](signed11.md), [QW21](matching21.md), the two-cut rectangle bound DA33.R of [DA33](divergence33.md), and the planar argument and tree geometry of [TS33 §2](tensors33.md). We rederive the needed exponents below. We do **not** invoke DA33.1 outside its period range. All occurrences of the transfer $\mathcal R$ use the ordinary stationary Perron normalization on an even spatial torus of side $n\ge1024\lceil\sqrt\lambda\rceil_{\rm dyadic}$, with $\lambda=\sqrt\beta$, $J=\log(2\lambda)$. Work first on arbitrarily long even time circles, then pass at fixed parameters to the stationary cylinder. Probability Haar throughout. Write $\lesssim$ for an upper bound allowing fixed powers of $J$.

## 1. Replacement on one field

For an insertion $U$ supported in a patch let $U\doteq V$ mean $\mathbb E[BU]=\mathbb E[BV]$ for every bounded multiplier on the exterior. We will use **local** representatives $V$ depending only on links of the patch. On pairwise disjoint patches the product of all insertions can thus be replaced by the product of their representatives, one patch at a time. A product of $b$ random errors then costs at most the product of their $L^p$ norms, $p\ge b$, by Hölder under the one law. There is no conditional moment bound on a prescribed exterior. In particular a uniform first-norm replacement of a whole product would give a different estimate.

## 2. Unfiltered products

Fix $\varepsilon=1/4$, $k>128$ and the [AR30](array30.md) smooth packet. Thus $m\to\infty$ dyadic, $m\le\lambda^{1/64}$, $r,H$ the dyadic floors of $m\lambda^{1/64},m\lambda^{1/32}$. The mark $F$ is $1/4+\exp(-|Z|^2)/2$ minus its stationary mean, with private noise integrated out. The test defining $Z$ still has its $k$ spatial differences. There is **no** difference applied to the scalar $F$. Use all unordered $h$-sets of sites on a grid of step $b$ dividing $n$, separated within each set by at least $100H$ in cyclic spatial sup distance in links. Either $b=Dm$ for a sufficiently large fixed integer $D$, or $b=1$. Put $\alpha_b=1$ in the former case, $\alpha_b=m^{-3}$ in the latter. Write $Qe_X$ for $\alpha_b^{h/2}$ times the conditional mean at time zero of the product of the past marks at $X$, centered once more by its product expectation. For nonnegative integer $s$ let
$$
 G_s=Q^*\mathcal R^s Q,\qquad
 \Gamma_s(x,y)=\alpha_b\sum_{a\in\mathbb Z^3} B_s(y-x+na),\qquad
 K_s(X,Y)=\operatorname{per}[\Gamma_s(x,y)]_{x\in X,y\in Y}.
$$
Here positions are in links and $B_s$ is the infinite Gaussian probability covariance of SP33 §2 with **no** stencil, periodized after the radial channel. In particular the reflection is $t\mapsto s-t$. The permanent is the sum over bijections with coefficient one. It represents the compression of $\Gamma_s^{\otimes h}$ to the orthonormal symmetrized basis of distinct labels followed by the geometric restriction.

For some $a,c>0$ and every $1\le h\le cJ$, $n\le\lambda^{5/4}$,
$$
 \sup_{s\ge0}\|G_s-K_s\|\le\lambda^{-a}.                         \tag{UT34.1}
$$
On the $Dm$ grid every coefficient is free and $G_0\ge c_0^h I$ for some $c_0>0$. The excluded fraction of the degree-$h$ labels is $O(h^2(H/n)^3)=o(1)$ by a union bound. There is no removal of coordinate planes, polynomial moments or an additional factorial in the estimate. The fine-grid cut normalization will be specified in §3.

### Two local costs

Use $p=\max(2,2h)$, with $h\le J$. A single centered mark, past or reflected, admits a patch of diameter $O(r)$ and
$$
 F\doteq R,\qquad \|R\|_p\le d=C p^2 m^8/\lambda^2.              \tag{UT34.2}
$$
Indeed W33 (3) applies against any exterior multiplier because the varied links miss it. Take the same seam-avoiding side-$32r$ tree, expand the patch by a bounded number of links if needed, average over the unit color, include the factor $1/2$, and center the resulting right hand side. For every $l\ge2$, the local link deviation $\Delta_x$ of W33 (4) has $l$-norm at most $C\sqrt l\, s_x^2/\lambda$ by sorting at most $C s_x^2$ elementary swaps and H17.3. The scaled face bound is $C\sqrt l$. The deterministic sums in W33 §A give
$$
 \|A\|_l\le C l[m^2(m/r)^k+m^4/\lambda],\qquad
 \|D_X\|_l+\|D_Y\|_l\le C l m^5/\lambda^2 .
$$
Use powers $2$ for the first weighted sum and $4$ for the two Hessian sums. The deterministic tail $a_r$ there is $O((m/r)^{2k+4})$. At $l=2p$, the $A^2$, $A D_X$ and other terms in W33 (3), with bounded solution derivatives, give (UT34.2). The estimates also bound the difference of the true and Gaussian one-mark means by $d$ up to an absolute factor. All terms are finite at each cutoff. In applying these identities on circles take the corresponding circle centering first.

Call a pair close when $\max(s,|x-y|_\infty)\le H/64$, using shortest cyclic distances. For a close pair use RP33's joined tree, including the backward-edge generator there. In a patch of diameter at most $10H$ about the pair,
$$
 F_x F_y^{\rm refl}\doteq\sum_{a\in\mathbb Z^3}B_s(y-x+na)+R_{xy},
 \qquad\|R_{xy}\|_p\le e=C\lambda^{-3/4}.                     \tag{UT34.3}
$$
Here is the extra moment argument. Use just the **first** Green row of AR30 with cutoff $r$ for each of the six scalar variables $Z_i$. Write $A_i=Z_i-\lambda D_i H_W$, $M_{ij}=\lambda^{-1}D_i Z_j-\Sigma_{ij}$, where $H_W$ is the unscaled action and $\Sigma$ uses the nearest lift of this pair. On the joined tree every relevant loop costs at most $C H^2$ elementary swaps, also across the interface. Use the original oriented lattice throughout, so no identification of a reflected temporal face with a same-base face is needed. The path sum and divergence identities hold by RP33, and the measured faces are spatial. From W33 (4) for each row, $\sum w\le C m^2r$, and the local insertion formula,
$$
 \|A_i\|_p\le C p[m^2(m/r)^k+m^2 H^3/\lambda],\qquad
 \|M_{ij}\|_p\le C\sqrt p\,m H^2/\lambda+C(m/r)^{k+2}.
$$
Indeed a generator is bounded by $C/m$, each local transport deviation has norm at most $C\sqrt p\,H^2/\lambda$, and each path has length $O(H)$. Its commutator with a scaled face after division by $\lambda$ costs at most $C\sqrt p\,H/(m\lambda)$. The target test has absolute sum $O(m^2)$. The last deterministic error follows by the $\ell^2$ tail of $dh-Pf_i$ against the bounded $\ell^2$ target test. These bounds are $O(\lambda^{-3/4})$ since $m^2H^3\le\lambda^{11/64}$.

For the smooth product $g$ of the two centered radial marks use the Gaussian integrated gradient
$$
 \psi_i(z)=\int_0^\infty e^{-v}\mathbb E_G
 \partial_i g(e^{-v}z+\sqrt{1-e^{-2v}}G)\,dv,\qquad G\sim N(0,\Sigma).
$$
Differentiating the interpolation and integrating by parts gives $g-\mathbb E_Gg=z\cdot\psi-\Sigma:\nabla\psi$, even with singular covariance. Hence $g(Z)\doteq\mathbb E_Gg+\sum_i A_i\psi_i+\sum_{ij}M_{ij}\partial_j\psi_i$. All required derivatives are bounded. Replacing the Gaussian expectation by the covariance costs the squared mean error, and periodization costs $O((m/n)^8)$ by SP33 §3. This proves (UT34.3). It does not follow merely from RP33's entrywise expectation estimate.

### Counting the errors

Close pairs form a partial matching. Use their patches and (UT34.2) at each unmatched endpoint. These patches are disjoint eventually. Distinct labels on one side are at least $100H$ apart, a close partner moves at most $H/64$, and two remaining opposite endpoints are farther than $H/64$ in space or time while $r=o(H)$. For each fixed lag the time circle can be taken long enough before the stationary limit. Let $G'_s$ denote the Gram reading before the outer product centering. By the stationary Markov property and reversal this is the expectation of the two products, with their indicated factors. Put
$$
 L_{xy}=1_{\rm close}|\Gamma_s(x,y)|,\qquad
 W_{xy}=1_{\rm close}\alpha_b e+
          1_{\rm far}(\alpha_b d^2+|\Gamma_s(x,y)|).
$$
Then entrywise
$$
 |G'_s-K_s|(X,Y)\le
 \operatorname{per}(L+W)_{X,Y}-\operatorname{per} L_{X,Y},        \tag{UT34.4}
$$
where the permanents use the indicated submatrices. If every partner is close, expanding the replacements bounds the error from the unique all-close bijection by the terms containing a close error. Otherwise complete the partial matching arbitrarily for the true term, using $d^2$ for each two unmatched endpoints by Hölder. In either case all reference permutations with a far edge are paid by the terms using at least one far $|\Gamma_s|$. These are distinct terms in the positive expansion even if they use the same bijection.

Each $L$ row costs at most $C$. Each $W$ row costs at most
$$
 \Delta=C\big[(H/m)^3 e+(m/H)^5+p^4 n^3 m^{13}/\lambda^4\big].   \tag{UT34.5}
$$
The first term counts close positions. The second sums the SP33 tail $C(1+(s+|z|_\infty)/m)^{-8}$ on all far lifts, using $s>H/64$ if needed. The third pays for every possible location of an unmatched partner. Summing over unordered $Y$ and all bijections amounts to assigning distinct images to a fixed ordering of $X$. Dropping distinctness and separation in this nonnegative difference gives $h(C+\Delta)^{h-1}\Delta$ by telescoping, also for columns. Schur proves this operator bound. At fixed cutoff $s\to\infty$ gives precisely the outer mean product on the Wilson side and zero on the reference side, so centering costs at most a factor two. The three powers in (UT34.5) are at most $-21/32,-5/32,-3/64$ respectively before logarithms. This proves (UT34.1), for example with $a=1/64$ after decreasing $c$. SP33 §3 without stencil gives $\Gamma_0\ge c_1 I$ on the $Dm$ grid. Tensor order and compression prove the asserted floor after decreasing $c$ again.

## 3. Fine constant, coherent sums and energy

On the fine grid the Fourier eigenvalues of $\Gamma_s$ are nonnegative by SP33 §3 and are bounded by $C(1+s/m)^{-5}$. For $|p_i|\le 1/(JhH)$ in physical lattice angles, the eigenvalue at $s=0$ is at least a fixed $c_2>0$. Indeed $B_0(0)$ has positive limit and the rescaled covariance at $z/m$ converges locally uniformly to a continuous function by SP33's Fourier scaling. Hence $B_0$ is positive uniformly in a small box of side proportional to $m$. It is nonnegative everywhere by the radial formula. The phase change from zero momentum costs $O(m|p|)$ by the first spatial moment of the tail.

Let $V$ be the symmetric tensor power of the span of **all** those fine characters, $P_V$ its projection. Let $P$ impose only the same-side separation of §2 on ordered coordinates. For $v\in V$,
$$
 \|(1-P)v\|^2\le\delta\|v\|^2,\qquad
 \delta\le C h^2 H^3 \big[(JhH)^{-1}+n^{-1}\big]^3=o(1).
$$
Fix all variables except one, apply Fourier Cauchy to its value at a site, and count forbidden sites for each pair. Thus $P$ is injective there and $\|P_V P v\|\ge(1-\delta)\|v\|$. Identify $Pv$ with unordered coefficients using the orthonormal symmetric basis. Tensor order gives $\langle Pv,K_0 Pv\rangle\ge c_2^h(1-\delta)^2\|v\|^2$. For $h=1$ the fine constant is literally isolated, without aliases. For $h>1$ simultaneous zero momentum is retained, but the separation mask can mix constituent momenta.

On this fine subspace and on the entire separated $Dm$ grid, for all unit vectors $f$ in the corresponding true cut images,
$$
 \|\mathcal R^t f\|^2\le [C'(1+2t/m)^{-5}]^h+\lambda^{-a'},
 \qquad t\in\mathbb Z_{\ge0},                                 \tag{UT34.6}
$$
by (UT34.1) and the floors, with some $a'>0$ after decreasing $c$. This also bounds the $j$th trace root of the whitened $2t$ Gram up to the factor $\exp(1)$ for integers $j\ge\max(1,\log d_{\rm cut})$, using its actual dimension. The trace is a cyclic contraction on this cut. Independent copies with independently traced endpoints would instead give a power of a trace.

### A lower window at the fine constant and its neighbors

Let $\gamma=2(4+2k)-3$, $T\to\infty$ with $\gamma h\log T\le(a/2)\log\lambda$. For every fixed bounded interval $I=(u,v)$, $0<u<v$, and all unit $f$ in the above fine image,
$$
 \|\mathbf 1_{\{mT E/h\in I\}} f\|^2\ge(c_I T^{-\gamma})^h,
 \qquad E=-\log\mathcal R.                                     \tag{UT34.7}
$$
A possible kernel has $E=+\infty$. The rank is at least $\binom{d+h-1}{h}$, with $d$ the number of allowed fine characters. The power gain of three over the unfiltered single-site tail comes from the coherent spatial sum.

Indeed for fixed $\tau>0$, $s=\tau mT+O(1)$, the scaled eigenvalue $T^\gamma\widehat\Gamma_s(p)$ tends to $A\tau^{-\gamma}$, $A>0$, uniformly on the band, and is bounded above everywhere by the zero-frequency value. The latter uses $B_s\ge0$ pointwise. In BW33's scaling of the one-color measure by $T^{4+2k}$, the density tends in $L^1$ to $d\zeta_\tau$ there. Thus $T^{4+2k}c_s(z)$ tends at $z/(mT)\to x$ to $\int e^{i x\cdot y}d\zeta_\tau(y)$, real and positive at $x=0$. The Green estimate there before applying any stencil bounds the scaled covariance by $C_\tau(1+|z|/(mT))^{-4-2k}$. The radial expansion starts with the positive square coefficient $(3/2)(1+2v_\infty)^{-5}$. Use dominated Riemann sums in $z/(mT)$, with $mT|p|=o(1)$ on the band since $T=o(H/m)$. Rescaling $x$ by $\tau$ gives the stated power.

For every finite list of these lags, tensor order on $P_V$ for the lower bound, the full norm for the upper, and (UT34.1) give, for $\|v\|=1$ in $V$,
$$
 T^{\gamma h}\langle Pv,G_s Pv\rangle
   =(A\tau^{-\gamma})^h \exp(o(h)).
$$
The scaled operator error is at most $\lambda^{-a/2}$ and $h=o(\log\lambda)$. Tilt the spectral measure of $QPv$ by $e^{-s E}$ at $\tau=\gamma/((u+v)/2)$, where here $u,v$ denote the interval endpoints. At $s\pm\lfloor\theta mT\rfloor$, $0<\theta<\tau$, the two log moment ratios per factor are $-\gamma\log(1\pm\theta/\tau)+o(1)$. Small fixed $\theta$ and exponential Markov give tilted mass at least $1-2e^{-c_I' h}$ inside $I$. For bounded $h$ the ratios at $s+l\lfloor mT\rfloor$ to $s$, $l=0,1,\ldots$, give the moments $(\tau/(\tau+l))^{\gamma h}$ of $e^{-Y}$ for a gamma law of shape $\gamma h$, rate $\tau$. Polynomial approximation on $[0,1]$ of a continuous test supported strictly inside $e^{-hI}$ gives positive tilted mass there, uniformly over directions. This also handles integer rounding. Undo the tilt using $e^{-sE}\le1$ and $\|QPv\|^2\le C^h$. This proves (UT34.7).

## 4. Elementary hypercubic scalar without any difference

Now use the actual SC33 mark $F(t,x)=\frac14\sum_{p\subset\partial{\rm cube}(t,x)}(B_p-\mathbb E B_p)$ with $B_p=\beta(1-\operatorname{Re} U_p)$ and $Qe_x=\mathbb E[F(-1,x)\mid X_0]$, on all fine sites. Write $C(l,z)$ for its stationary covariance, $C^g(l,z)$ for the infinite Wick comparison obtained by replacing each face covariance by $\frac32 P_{ij}^2$, $P=dd^*\Delta^{-1}$ on two-forms. For a spatial Fourier mode use the unnormalized transform, periodizing $C^g$ in space. At all integer $l\ge0$,
$$
 \sup_{l,p}|\widehat C(l,p)-\widehat C^g(l,p)|
   \le \mathfrak e=C J^C(\lambda^{-7/36}+n^3\lambda^{-14/9}).     \tag{UT34.8}
$$
In particular take $n\le\lambda^{14/27-\kappa}$ with fixed $0<\kappa<1/54$, retaining the original lower margin. Let $\phi_p$ be a unit spatial character. On a fixed neighborhood of zero in fine lattice angles, $\|Q\phi_p\|^2\ge c_3>0$. All unit vectors $f$ in the cut image of this neighborhood have
$$
 \|\mathcal R^t f\|^2\le C[(1+t)^{-5}+\mathfrak e],\qquad
 \langle f,(1-\mathcal R)^{-1}f\rangle\le\chi/(2c_3).              \tag{UT34.9}
$$
The second assertion uses just the exact SC33.1 derivation with the actual stationary susceptibility $\chi$. No upper bound on $\chi$ at a selected coupling follows from (UT34.8).

### Fourth norm of the local error

Set $u=\lceil\lambda^{7/36}\rceil_{\rm dyadic}$, $T_0=\lceil\sqrt\lambda\rceil_{\rm dyadic}$. Work with face-color rows $X_i$ of the scaled rooted imaginary plaquettes, and $Y_i=\lambda D_i H_W$, $\mathcal L_i=D_i/\lambda$ with both Green potentials cut off at radii $u$ to $2u$. Use an embedded side-$64u$ tree for one face, or a common tree of side a fixed larger dyadic multiple of $u$ for two nearby faces, keeping all tests inside with room. Extend that tree as a descendant to a side-$64T_0$ tree only for an unconditional moment bound. This is possible eventually since $u=o(T_0)$.

We claim $\|A_i\|_4=\|X_i-Y_i\|_4\lesssim\lambda^{-7/18}$. Following TS33 §2, the only delicate term of W33 (4) is the smooth annular reading $q_i\cdot F_{\rm root}$, with weights $O(u^{-4})$, first differences $O(u^{-5})$, total absolute sum $O(1)$. Indeed the other terms cost at most $C u^3/\lambda$ by elementary swaps in the small tree and $\sum w\le C u$. The common extension rotates all faces together. Bound the length of the annular vector in the larger frame, component by component.

For a smooth annular row at scale $T_0$ the initial planar fourth bound is
$$
 \lesssim T_0^{-7/9}+T_0^{11/9}/\lambda.
$$
Here DA33.R needs only conditional reflection on equal halves in each chosen axis and H17.3. Its rectangular fourth bound gives $O(l^{11/9}/\lambda)$ for a sorted dyadic boundary or discrepancy loop of scale $l$, since the sums of the $11/18$ powers of segment lengths are $O(l^{11/18})$. Interpolation with the $16J$ elementary-swap bound gives eighth norm $\lesssim l^{29/18}/\lambda$. Each scaled product in a planar merge costs $\lesssim l^{29/9}/\lambda$ in fourth norm. The TS33 four-child sum therefore bounds a planar square by $\lesssim l^{11/9}+l^{29/9}/\lambda$. Multiply by $O(lT_0^{-5})$ for each of $O(T_0^4/l^2)$ squares and sum dyadic levels. All required rectangles lie below the corresponding half-periods with the stated $T_0$ margin.

For the scale-$u$ annular component $X$ use the Green row with source $q_i$ and cutoff $T_0$, score $Y$, derivative $\mathcal L$. Its new annular weights have the preceding smooth bounds at $T_0$ by convolution and W10.5. Its potential weight is bounded by $C(1+|\cdot|)^{-3}*|q_i|$, of supremum $O(u^{-3})$. As in TS33 §2, $\sum w s_x^{11/9}\lesssim T_0^{11/9}$ by counting $O(l^4/a+l^3)$ sites near seams of spacing $a$ in a ball of radius $l$, summing over dyadic $a,l$ and convolving with $|q_i|$. Use DA33.R on transports, interpolated with the bound two to order $4/(1-1/J)$, and H17.3 at order $4J$ on elementary faces. Therefore
$$
 \|X-Y\|_4\lesssim T_0^{-7/9}+T_0^{11/9}/\lambda,\qquad
 \|\mathcal L X\|_2\le C(u^{-4}+u^{-3}T_0/\lambda).
$$
The derivative uses $\langle q_i,Pq_i\rangle\le C u^{-4}$, same-color path cancellation and the second-norm transport estimate $CT_0/\lambda$ of W10.6. The exponent in this last transport estimate needs only the second moment, also obtained by doubling chords of conditionally iid increments, whose difference has second moment at most twice the original second moment. Now $\mathbb E Y X^3=3\mathbb E X^2\mathcal L X$ implies $\|X\|_4\le\|X-Y\|_4+\sqrt{3\|\mathcal L X\|_2}$. This proves the claimed fourth norm. The larger tree is absent from the local representatives.

### Covariance on the whole spatial row

For a singleton let $D_{ii}=\mathcal L_i(2X_i-Y_i)-(1/2-a_u)$ as in QW21.1. Then
$$
 X_i^2\doteq (1/2-a_u)+A_i^2+D_{ii},\qquad
 \|D_{ii}\|_2\le C u^4/\lambda^2 .
$$
Use the same-color quadratic deviations in W33 (4), $\sum w^2\le C$ and elementary swaps on the small tree. Thus each centered action has a centered local representative of second norm $\lesssim\lambda^{-7/9}$ by summing over colors and using $B_p=|\lambda\operatorname{Im} U_p|^2/2+B_p^2/(2\beta)$ with H17.3. For faces separated by more than $256u$ in spacetime sup norm the two small patches are disjoint and §1 bounds the covariance by $\lesssim\lambda^{-14/9}$.

For closer faces use the common small tree. With $\Sigma_{ij}$ equal to the face projection entry times the color delta, the error $M_{ij}=\mathcal L_i X_j-\Sigma_{ij}$ has second norm at most $C(u/\lambda+u^{-4})$. This uses W10.6 for the four insertions, bounded path sum of the singleton kernel for the commutator, and the pointwise $O(u^{-4})$ difference of $dh_i$ from $P\delta_i$ off the plateau by W10.5. The exact product rule gives
$$
 \operatorname{Cov}(X_i^2,X_j^2)=
 \operatorname{Cov}(A_i^2+D_{ii},X_j^2)
 +2\mathbb E[(X_i+A_i)X_j(\Sigma_{ij}+M_{ij})].
$$
The first term and the $M$ term are $\lesssim\lambda^{-7/9}$. For the other use $\mathbb E X_i X_j=\Sigma_{ij}+\mathbb E M_{ij}+\mathbb E A_i X_j$. Thus the error from $2\Sigma_{ij}^2$ is $\lesssim\lambda^{-7/9}+J^C|\Sigma_{ij}|\lambda^{-7/18}$. Sum colors with factor $1/4$ and convert to actions. At fixed time there are $O(u^3)$ close positions, and the spatial sum of $|P_{ij}|$ is bounded by its fourth-power decay in three spatial directions. The omitted infinite Gaussian tail over far displacements and nonnearest lifts is $O(u^{-5})$ by its eighth-power decay. Summing the 24-face marks gives (UT34.8).

Finally $\widehat C^g(1,0)>0$ because the two adjacent cubes share faces and all Wick contributions are nonnegative. The symbol is continuous by absolute summability. Its modulus at lag $l$ is bounded by $C(1+l)^{-5}$. By the exact reflected cut identity SC33.5 at $l=1,2t+1$ this proves the floor and (UT34.9), including $p=0$ alone.

### A lower window for the pure constant

Let $f=Q\phi_0/\|Q\phi_0\|$. For $T\to\infty$, $T^5\mathfrak e\to0$, and any fixed $I$ as in §3,
$$
 \|\mathbf 1_{\{TE\in I\}}f\|^2\ge c_I T^{-5}.                   \tag{UT34.10}
$$
Indeed $\widehat C^g(l,0)\sim A_0 l^{-5}$ with $A_0>0$. To see the normalization, each of the $24^2$ face pairs contributes $3/32$ times a sum over space of a squared projection kernel, with temporal difference $L=l+O(1)$. By spatial Parseval it is enough to take the squared modulus of the temporal Fourier coefficient of $P$. With $d_j=e^{ip_j}-1$ put $B(d)_{ij,k}=d_i\delta_{jk}-d_j\delta_{ik}$ for $i<j$. The numerator of the projection is $B(d)B(\bar d)^t$. Its denominator is $w+2-2\cos p_0$, $w=\sum_{j=1}^3|d_j|^2$. For the coefficient with $e^{i L p_0}$, $L\ge2$, evaluate the Laurent numerator at $e^{ip_0}=e^{-\omega}$ and its reciprocal for $e^{-ip_0}$, and multiply by $e^{-L\omega}/\sqrt{w(w+4)}$, where $\omega=2\operatorname{asinh}(\sqrt w/2)$. This follows by the scalar recurrence of SP33 §3. The result is $O(|p|e^{-cL|p|})$. With $p=z/l$, multiplying the coefficient by $l$ gives a limit from the linear terms of the differences, nonzero for the $12,12$ entry on an open set by the numerator $|d_1|^2+|d_2|^2$. Dominated convergence with the three-dimensional Jacobian proves the asymptotic. Use (UT34.8) at $l=1+\lfloor T\rfloor+j\lfloor T\rfloor$, $j=0,1,\ldots$. The tilted moments tend to $(1+j)^{-5}$, so the bounded-degree argument of §3 with shape five and rate one proves (UT34.10).

## 5. Failure tests and sources

A common centered residual $dZ$ at every one of $M$ sites contributes $Md^2$ on the unit constant when $\mathbb E Z^2=1$. A slow reversible Gaussian coordinate can realize this covariance. Private refreshed noise can supply the rest of a Gram floor. Thus even two local norm prices do not justify dropping the location factor without more Wilson information. A scalar with large rare values also shows why one cannot multiply first moments of errors. The Maxwell comparison itself has the low-energy tails in §§3–4. A positive amount of spectral weight on these lattice windows, possibly tending to zero, permits arbitrarily soft states. There is no comparison on the full Hilbert space, matching, unique vacuum or physical edge. The next estimate of interest is on the covariance of the far representatives in (UT34.5) and (UT34.8), at volumes beyond this ceiling.

The saved [OpenAI reading](reading-openai.md) led to a targeted read of the original LaTeX in openai/math at d8a83e95f2784780115951f4e26343f0de305676 via GitHub. In [Arithmetic tensor geometry, lines 2012–2117](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2012-L2117) the correction budget includes both frequency and placement. In [The extended Riemann hypothesis for Dedekind zeta functions, lines 5813–5924](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5924) choosing the active positions has a binomial cost even when the signal is rare. Here (UT34.4) prices each choice by a positive permanent difference and sums it **before** normalization. In [Simultaneous adelic comparison, lines 1056–1085](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1056-L1085) the coefficient count for a fixed collection of parameters grows polynomially in the power. The number of Wilson sites varies, so that observation alone cannot replace the row sum. No arithmetic theorem, height or automorphic input is assumed.

Search covered the branch notes above at 2073ecad5440bb07be53679f4ed8d9d603c2a385, repository search for spatial curvature transfer, open PRs for Wilson and tensor, and web searches for lattice Wilson weak-coupling scalar transfer and Gaussian comparisons. No matching outside estimate was used. OpenAI GPT-6.3 Astra at max, same-family exploratory analysis. No independent check, formal verification or priority claim. The [finite diagnostic](tensor34.py) probes the positive error counting, the fine collision restriction, a common field and the temporal Fourier coefficient. The first swapped-label test chose an order-preserving triple and failed to generate a swap. The corrected triple includes both exchanged labels. Run `OPENBLAS_NUM_THREADS=1 python3 -E tensor34.py` with NumPy. The diagnostic does not test the Wilson Ward estimates.
