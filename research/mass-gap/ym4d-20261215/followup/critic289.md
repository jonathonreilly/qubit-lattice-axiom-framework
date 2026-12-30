# TC289. A Wilson bound uniform in the shift and a cost of the ordinary experiment

30 December 2026 UTC. Working extension of [JS289 (1)–(2)](joint289.md), [CE287 §1](critic287cube.md), [DA33.1](divergence33.md) and [DP266 §§2–3](patch266.md), on their stated inputs. [Finite checks](critic289.py). Same lineage. The statistical lower in §3 is on positive transfer controls.

## 1. Each fixed gluing

Take JS289's ordinary isotropic pure SU(2) Wilson transfer $T$, probability Haar, both spatial half actions and integrated time links. Put $H_p=\beta(1-\operatorname{Tr}U_p/2)$ for each positive face, $n=4t$, $V=n^3$, $N=8V$, $W=tV$, $t\asymp m$, $\beta\asymp\log m$, $m\to\infty$, and $B_*=\lfloor\beta^{1/29}\rfloor$. Use even $t$. For **any** translation and electric flip $g$ in JS289 use $U_g f(x)=f(g^{-1}x)$, let $Z_g=\operatorname{Tr}(T^t U_g)$ and use its normalized positive path law. Uniformly in $g$, for a unit four-cell $c$ and fixed $0<\theta<1$,
$$
 E_g\tfrac14\sum_{p\subset c}H_p\le 9/2+O(B_*^{-4}),\qquad
 \Pr_g(H_p>v)\le\frac{6\beta/t+\exp(C_\theta-\theta v)}{\log 2}.       \tag{1}
$$

All face readings use the gluing at the seam. A spatial translation commutes with $g$ up to a vertex gauge. One can move the time seam by changing variables, translating and flipping the intervening rows. On lift to full links use the same translation on temporal links. A flat sign change on both ends preserves the intervening temporal plaquettes. Thus each fixed orientation has constant expectation over the $W$ sites and the cell expectation is the mean total action per site.

We have $0\le\log(Z_0/Z_g)\le6\beta V$. The first inequality follows by positivity of $T$ and unitarity. For the second, twisting just the last endpoint changes at most $3V$ temporal terms, each by at most $2\beta$, and preserves the spatial sum. By convexity the mean per site is at most
$$
 \frac{\log Z_0((1-h)\beta)-\log Z_0(\beta)+6\beta V}{hW},
 \qquad h=B_*^{-4}.
$$
Integrate the ordinary six-orientation mean of DA33.1 in negative log coupling on this interval. The result is at most $(9/2+O(\beta^{-0.55}))[-\log(1-h)]/h+6\beta/(ht)$, proving the first bound.

For a set $D$ of faces of one orientation, mark by $\exp(\theta\sum_{p\in D}H_p)$ and let $D_s$ be the marks in layer $s$. The unnormalized integral is $\operatorname{Tr}(U_g\prod_s A_s)$ in cyclic order, with positive semidefinite $A_s$. For temporal marks use the crossing with the indicated coefficients changed to $(1-\theta)\beta$, positive by the quaternion expansion and gauge projection in CE287 §1. For spatial marks take $A_s=T^{1/2}M_s T^{1/2}$ with $M_s$ multiplication by the layer mark, using cyclicity and commutation with $T$ for $U_g$. Schatten Hölder gives
$$
 Z_g E_g e^{\theta\sum_{p\in D}H_p}
 \le\prod_s(\operatorname{Tr} A_s^t)^{1/t}
 \le Z_0 e^{C_\theta|D|}.
$$
Indeed each power repeats precisely one layer's marks at all $t$ times of the ordinary torus, so [CE287 (1)](critic287cube.md) applies. Let $K$ count exceedances of $v$ among the $W$ faces. Expanding $2^K$ over subsets gives $E_g 2^K\le e^{6\beta V}(1+e^{C_\theta-\theta v})^W$. Jensen and translation invariance prove (1). This avoids a pointwise tail estimate with a multiplicative $e^{6\beta V}$.

## 2. An omitted part of the joint experiment

Write $H(x,y)$ for the two-copy kernel of JS289 with common averaged shift, in its Perron normalization. Record the two independent fresh shifts and the permutation of JS289 (swap with probability $4/15$), and write $A y$ for their action on the terminal pair. Under hypotheses 0 and 1 use, respectively, the two row densities $H(x,y)^2/S$ and $H(x,Ay)^2/S$ given that record. Their affinity is
$$
 z=\frac{11 h_0^2+4 C}{15 S}.
$$
The JS289 (1) threshold is $z\ge9/10$. Omit $k$ terminal patches of radius $a=o(B_*)$ of the form in DP266 §1, deterministic centers in the displayed $y$ rows at mutual distances at least $4l$ within each row, $l=\lfloor\sqrt{a B_*}\rfloor$. Keep $x$, the entire transformation record, and every other terminal link. Write $z_c$ for the resulting affinity. Then
$$
                         0\le z_c-z\le C'\sqrt{k}\,a/B_*.              \tag{2}
$$

To check selection, expand the two factors of $H$ with separate common shifts. Given the shifts the two circles have independent interiors and rows with a common net twist $g$ (the relative shift) after relabeling. The net shift has probabilities proportional to $Z_g^2$. For hypothesis 1 make the extra terminal changes on both adjacent arcs. In displayed terminal coordinates one can move all gluings to distance at least $t/8$ from these rows, undoing the permutations, translations and flat flips in the local neighborhoods. This leaves ordinary Wilson conditional filling inside the patches and puts the $x$ rows outside. Conditional on the shifts the estimates in (1) still apply to the local cells. In particular $\Pr(H_p>L\log\beta)=O(\beta^{-30})$ for large fixed $L$.

These are exactly the two local inputs [LL247 (3)–(5)](local247.md) uses for the box comparison. Use the specification with temporal links restored and no extra tilt. As in [CQ266](overlap266.md), [DP266 (3)](patch266.md) follows on the local graph, and its collar argument gives the same raw predictor $q_C^2$ in displayed coordinates for either hypothesis. The mean squared Hellinger cost with the complementary row and radius-$l$ wall pinned is $O((a/l)^4+(l/B_*)^4)$. Given the exterior of all those disjoint four-boxes and the displayed complements, the fillings factor. Product subadditivity and then discarding excess pins by concavity give cost $O(k(a/B_*)^2)$ in each law for restoring all omissions by the product of these predictors. The restored coarse laws have affinity exactly $z_c$ because the predictor is common. Cauchy on the two changes of square roots gives the upper in (2), and marginalization the lower.

In general one cannot drop even one bit per terminal row for free. On $V$ fair bits with translation permuting sites and trivial flips use half kernel $1+r\chi(x)\chi(y)$ against uniform probability, $\chi$ the full parity, $0<r<1$. This is a positive power of the analogous kernel with parity eigenvalue $r^{2/t}$. Here $z_c=1$ after those two omissions, while $z=[11+4(1+r^4)/(1+r^2)^2]/15\to13/15$ as $r\uparrow1$. This nonlocal transfer does not have the Wilson collar estimate.


### A relative bound for projected amplitudes

Keep the same patch and collar dimensions but now project on the **initial** two-copy row $x$ before squaring. Let $Q_i$ be the corresponding orthogonal projections of [DP266 §4](patch266.md) acting on one initial row at a time. The patches may overlap and the order is fixed. Write $F=Q_k\cdots Q_1$ and $P=P_{00}(11I+4\,\mathrm{Swap})/15$, where $P_{00}$ independently averages each copy over $G$. The initial row is shared by the two hypotheses. Comparing $FH$ with its transformed terminal kernel, the averaged normalized inner product is
$$
 z_F=\frac{\operatorname{Tr}(F^*F H^2 P)}{\operatorname{Tr}(F^*F H^2)}
      =(1+O(k(a/B_*)^2))z\quad\text{if }k(a/B_*)^2=o(1).              \tag{2a}
$$
Here $H^2$ denotes operator composition. Indeed the terminal action is unitary and averages to $P$. This positive semidefinite operator commutes with $H$, since its support already lies in the diagonal invariants and the swap preserves the equal factors. Hence both $D=H^2$ and $D=H^2P$ are positive semidefinite.

For either choice, $\operatorname{Tr}((I-Q_i)D)\le C(a/B_*)^2\operatorname{Tr}D$. To see it expand the unmodified trace. For $H^2$ it gives two circles with one common twist. For $H^2P=(R^t\otimes R^t)P$ the identity term gives two independently twisted circles and the swap term one twisted circle of length $2t$. The proof of (1) works at $2t$ with the same $n$. Move all gluings away from the row of insertion, keeping that row in its own coordinates. On each such ordinary local box the trace ratio with the single projection inserted is bounded below by the expectation of $1-\mathsf H^2(\mu,q_C^2)$, by the two half-integrals in DP266 §4. The preceding local estimate bounds its cost. Finally use $I-F^*F\preceq4\sum_i(I-Q_i)$ from [CQ266](overlap266.md) on the two unmodified traces. This proves (2a) even for very small $z$. It does not upgrade the raw marginalization bound (2).

## 3. A sharp lower with unlimited conditional comparisons

In [JS289 (2)](joint289.md) give the statistician all $k$ ordinary paired endpoints. Allow arbitrarily many adaptive shift and assignment trials on these endpoints, even their exact first-power odds. Give no individual kernel values, internal paths, rejection counts or additional roots. On the following family of unknown strictly positive transfers, distinguishing opposite signs of the JS289 margin with both errors at most $\delta$ requires, uniformly for sufficiently large $V$,
$$
 k\gtrsim \sqrt N\,\epsilon^{-2}\log(1/\delta),
 \qquad 0<\epsilon\le1/12,\qquad 0<\delta\le1/3 .                    \tag{3}
$$

Add one fixed state $\star$ to the $V$ sites permuted by translations. Electric flips act trivially. In counting measure use an unnormalized half kernel $L_\xi$ with the block
$$
 K_\xi=\begin{pmatrix}\xi&r\sqrt\xi\\r\sqrt\xi&2r\end{pmatrix},
 \qquad r=\frac{1}{\sqrt3(V-1)^{1/4}},
$$
on $\star$ and the uniform unit on the sites, and $r I$ on the other momenta. Take $3/4\le\xi\le5/4$. For large $V$, $K_\xi>rI$ by its two principal minors after subtracting $rI$. The one-step transfer $L_\xi^{2/t}$ is strictly positive entrywise. The off-diagonal of $K_\xi^{2/t}$ is that of $K_\xi$ times the positive divided difference of the power on its two eigenvalues. Between distinct sites the entry is $((K_\xi^{2/t})_{22}-r^{2/t})/V>0$. Common Perron normalization cancels from all probabilities and the relative margin.

In these units $h_0=\operatorname{Tr} K_\xi^2$, $C=\operatorname{Tr}K_\xi^4$ and $S=h_0^2+(V-1)r^4=h_0^2+1/9$. Thus
$$
 \Phi_V(\xi)=\frac{8C+22h_0^2-27S}{S}
 \longrightarrow f(\xi)=\frac{3(\xi^4-1)}{\xi^4+1/9}
$$
uniformly with the first derivative by the explicit matrices. Take a zero $\xi_*\to1$ of $\Phi_V$, which exists by the sign change. Since $f'(\xi)=(40/3)\xi^3/(\xi^4+1/9)^2$ decreases on $[5/6,7/6]$ with minimum greater than five, eventually $\Phi_V'>5$ on $[\xi_*-1/6,\xi_*+1/6]$. At $\xi_\pm=\xi_*\pm2\epsilon$ the signs are opposite and $|\Phi_V|>10\epsilon$.

Now $L_\xi=D_\xi L_1 D_\xi$ with $D_\xi(\star)=\sqrt\xi$ and all other entries of this diagonal multiplier one. Every proposed matching uses each endpoint once, including after shifts which preserve $D_\xi$. Hence **all assignment odds are identical** for all parameters at fixed endpoints. This holds even for averages of alternatives before comparison. Conditional observations add zero relative entropy.

One ordinary root has density proportional to $L_1(x,y)^2\xi^{J(x,y)}$ with $J$ the number of stars in the two endpoints. Its log partition in $\log\xi$ has second derivative $\operatorname{Var}_\xi J=O(V^{-1/2})$, since the mass before normalization touching the star is $\xi^2+2r^2\xi$ and the total is $h_0+(V-1)r^2\asymp\sqrt V$. Relative entropy is the Taylor remainder between the two parameters. Thus total relative entropy is $O(k\epsilon^2/\sqrt V)$. Mapping to the binary decision bounds it below by $(1-2\delta)\log((1-\delta)/\delta)$, proving (3). The independent repetitions of JS289's constant-confidence bound match this order up to absolute constants. This is a lower only for the stated observation model on positive transfer controls.

Compare Maciej Skórski, [Birthday Estimators Are Uniformly Optimal for Renyi Entropy](https://arxiv.org/abs/2610.28581), Theorem 5 and [§4.2, pp. 9–11, (3)–(5)](https://arxiv.cnoctave.top/pdf/2610.28581#page=9). His fixed-spike calculation squares a likelihood under independent observations, then the mixture proof separates coincident spike locations from different ones. Here the rare state is visible. Diagonal rescaling protects the sampling lower even when the additional pair observations are supplied.

**Decision.** Test $z_c$ with the error in (2) on the same physical boxes. A strict limiting margin above $9/10$ for $k a^2=o(B_*^2)$ would suffice. The unobserved patches are sparse, and no such lower, interacting total match, unselected uniqueness or physical gap has been established.
