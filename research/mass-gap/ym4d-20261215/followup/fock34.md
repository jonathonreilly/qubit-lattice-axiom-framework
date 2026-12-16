# FK34. Both ends of the spectrum of a Wilson crossing

16 December 2026 UTC. Finite-volume working argument for ordinary isotropic SU(2). The upper bound complements the **earlier** lower bound [B24.4](boundary24.md) and the alternate score proof [SC33.9](scalar33.md). The [alternating calibration](alternating34.md) uses the estimate on errors which are odd under exchange of endpoints.

## A cut with an explicit norm

Use temporal gauge on the stationary cylinder, $N=n^3$, $n\ge4$, $\beta=\lambda^2>0$. Identify each spatial SU(2) link with its four real unit quaternion coordinates. For a full slice $x$ put $v=\lambda x$. The raw one-step transfer, up to an irrelevant scalar, is $M(x)\exp(v\cdot w)M(y)$ with $w=\lambda y$ and $M$ the spatial half weight. Write $\rho,\phi$ for the actual Perron value and positive unit vector. The stationary pair relative to product probability Haar has density
$$
 h(x)e^{v\cdot w}h(y),\qquad h=M\phi/\sqrt\rho .
$$
Write $\pi(dx)=\phi(x)^2 dx$ and $P$ for the resulting Markov operator. Strict positivity and compactness give a unique top at fixed cutoff. Simultaneous spatial gauge invariance makes $\phi$ invariant. The temporal link integration is gauge projection, so this chain gives the physical transfer on invariant vectors with the same top. Gauge fixing each finite time interval in the stationary law gives the same cylinder expectations for invariant marks. This representation of the law is used also in B24 §3. The full temporal-gauge $P$ is positive and injective. Indeed its exponential kernel features include every polynomial and these separate points on the compact product of spheres. We use the full $P$ before restricting to invariant vectors.

Take standard real Gaussian measure on the matching number of coordinates and
$$
 e_v(z)=\exp(z\cdot v-|v|^2/2),\quad
 Bf=\int e_v h(x) f(x)\,dx,\quad g=B1.
$$
Because $\langle e_v,e_w\rangle=e^{v\cdot w}$ we have $B^*B=P$, $\|g\|=1$ with domain norm $L^2(\pi)$. In particular $B^*u$ belongs to the form domain of $P^{-1}$ and $\|P^{-1/2}B^*u\|\le\|u\|$. This follows by writing $B=U P^{1/2}$ with $U$ an isometry. It is crucial to charge this *same* map on the two sides.

For a real polynomial $H(v,w)$, let $L_H$ be its normal ordering with $v$ replaced by $D^*=z-\partial_z$ to the left and $w$ by $D=\partial_z$ to the right. Compact support of the coherent labels at each fixed cutoff justifies Gaussian integration by parts with any fixed number of polynomial factors. Since $D e_w=w e_w$,
$$
 \langle e_v,L_H e_w\rangle=H(v,w)e^{v\cdot w},\qquad
 a_H(x):=\mathbb E[H\mid X=x]=B^* L_H g.
$$
The usual Wick product has an elementary proof here. Commuting $j$ derivatives past $k$ creators in one coordinate gives $\binom ji\binom ki i!$ choices for $i$ contractions by the product rule. Multiply over coordinates. Applied to $L_H^* L_H$, whose first symbol before multiplication is $H(w,v)$, this gives the **exact** square
$$
 \|L_H g\|^2=\mathbb E[H(w,v)H(v,w)]
  +\sum_{|\alpha|>0}\frac{\mathbb E[H_\alpha(w,v)H_\alpha(v,w)]}{\alpha!},
 \quad H_\alpha=\partial_1^\alpha H.                       \tag{1}
$$
Here $\partial_1$ differentiates the first slot *before* the exchange. No Haar derivative is used. An ambient polynomial extension is part of the choice of test.

For an antisymmetric mark define $J(H)=\sum_{|\alpha|>0}\mathbb E|H_\alpha(v,w)|^2/\alpha!$. Reversibility, (1) and the cut norm give
$$
 \mathbb E H^2+\langle a_H,P^{-1} a_H\rangle\le J(H).
$$
In the same stationary series the lag-$l$ covariance is $-\langle a_H,P^{l-1}a_H\rangle$ for $l\ge1$. The minus sign is the conditional expectation at the arriving end. Nonnegativity of the variance per slot at frequency zero gives $2\langle a_H,(1-P)^{-1}a_H\rangle\le\mathbb E H^2$. At every other frequency that variance per slot is at most $2\mathbb E H^2$ by the same summable series. Thus
$$
 \int_{(0,1)}\frac{1+r}{r(1-r)}\,d\nu_{a_H}(r)\le J(H).       \tag{2}
$$
Here $\nu$ is the unnormalized spectral measure of $P$. All series are taken first at fixed cutoff on centered vectors. By applying the estimates to each real linear combination, they hold as matrix inequalities, also for complex coefficients by polarization (for the time series, the lag matrices for odd marks are symmetric). Without antisymmetry the leading term in (1) has no such favorable sign.

## Spatial actions, all arrays and all volumes

For $H=f(v)-f(w)$ the mark variance is $2\langle f,(1-P)f\rangle$, $a_H=(1-P)f$. We get
$$
 \int(r^{-1}-r)\,d\nu_f(r)
  \le\sum_{|\alpha|>0}\|\partial^\alpha f\|_{L^2(\pi)}^2/\alpha!.
                                                               \tag{3}
$$
An arbitrary constant can be subtracted. In particular let $f=\sum_p z_p(B_p-\mathbb E B_p)$, $B_p=\beta(1-\operatorname{Re}U_p)$ on all spatial faces. For $\beta\ge2$ use the elementary uniform moment bound [H17.3](heat17.md), or simply $\sup_p\mathbb E B_p\le C$ here. Extend each $B_p$ to $\lambda^2|1-U_p|^2/2$, replacing reverse links by conjugates and evaluating at $x=v/\lambda$. Its first derivatives in $v$ have second moments $O(1)$ by $\lambda^2|1-U_p|^2=2B_p$. Derivatives of orders $2\le j\le8$ are bounded by $C\lambda^{2-j}$ on the spheres. Each nonempty coordinate list forces a common link and therefore meets a bounded number of faces. Cauchy on that list and summation prove
$$
 c\sum_p|z_p|^2\ \le\ \langle f,(1-P)f\rangle
 \ \le\ \tfrac12\int (r^{-1}-r)\,d\nu_f(r)\ \le\ C\sum_p|z_p|^2.  \tag{4}
$$
The first inequality uses B24.4, or SC33.9 at sufficiently large $\beta$. This is uniform also on the fine constant. In particular the **same** arrays satisfy $\|\mathbf1_{\{-\log P\ge L\}} f\|^2\le C e^{-L}\sum |z_p|^2$ for $L\ge1$. There is no upper estimate here for $\|f\|^2$ in coefficient norm.

An example of the gain on a true conditioning error is any sum of fixed-range skew polynomials $\lambda^2 G(x,y)$ vanishing to third order in $x-y$ in ambient coordinates, with bounded overlap of the supports. At each derivative order $j\ge1$ the local second norm is $O(\lambda^{2-j-(3-j)_+})$ by H17.3 on the temporal faces. Hence $J(H)\le C\lambda^{-2}\sum|z|^2$ for this sum with coefficients $z$. This controls its conditional mean in (2), even at arbitrarily small nonzero energies, and the unprojected alternating variance. The [application](alternating34.md) checks the needed ambient cancellation, including the sphere projection terms.

## Replication and failure test

The occupation-$j$ coherent component is $v^{\otimes j}/\sqrt{j!}$ in the symmetric tensor power. Its squared weight summed against the two half measures is nonnegative and the sum over $j$ is one. Expanding a tensor power into differentiated and undifferentiated positions is costly. For a single real slice test let $m=\mathbb E f^2$, $u=\langle f,P f\rangle$, $w=\int r^{-1}d\nu_f$ and $J$ the right side of (3). On $b$ genuinely independent chains the product has upper cost $(m+J)^b-m^b$, by collecting the nonempty derivative lists on the product, and exact left side $w^b-u^b$. Since $w\le u+J\le m+J$, one can also use $(u+J)^b-u^b$ by applying (3) before replication. Conditional expectations multiply only in the product experiment. On one crossing $b$ powers give $f^b$, and derivatives can hit the same variable repeatedly. The diagnostic separates the two laws. A direct sum over $b$ centered copies with coefficients $b^{-1/2}$ preserves the spectral measure instead of opening a gap.

For a centered scalar Gaussian chain of correlation $r$ and variance $r/(1-r^2)$ the pair has cross coefficient one. The coordinate attains equality in (3), both sides one by direct computation. As $r\uparrow1$, the one-step loss $r/(1+r)$ stays bounded away from zero while the normalized loss tends to zero. Taking $r=\exp(-a^2)$ gives a vanishing physical energy as lattice spacing $a\downarrow0$. The hard-end estimate and the two-sided coefficient bound cannot alone rule out this behavior. In particular the isolated cut norm for the *four*-cube scalar of SC33 does not follow from (4).

## Provenance and check

The lead derived (3) from the Gaussian realization of the crossing. The lead and a separate reader both obtained the odd-mark extension, and the lead added the two-ended spectral integral. OpenAI GPT-6.3 Astra at max throughout the research, same family, no independent or formal verification. See [the source and prior-work record](sources34.md) for the distinct tensor and period motivations. Run `python3 -E fock34.py` with NumPy. The [finite check](fock34.py) evaluates coherent contractions independently of the transfer matrix calculation, changes a contraction sign or deletes higher derivatives, and tests independent and repeated samples. Next seek a strictly positive fixed-energy part of the optimized spatial action in the alternating metric, or a bound on the isolated fine cube projection per unit cut norm.
