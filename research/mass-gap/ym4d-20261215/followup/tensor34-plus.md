# UT34+. Coherent products of the elementary cube action

16 December 2026 UTC. Same-family exploratory follow-up to [UT34](tensor34.md) and [AN34](scalar34.md) on ordinary normalized Wilson SU(2). Sections 1–3 use the angular idea of AN34 §2 and give the needed growing-order proof directly. They use **none** of AN34's estimates on the mean, the time-odd sum, the tail divergence or the local limit. Section 4 separately prices the gain from an additional fourth norm in AN34 §5.

Use the stationary cylinder, $\lambda=\sqrt\beta$, $J=\log(2\lambda)$ and original lower margin $n\ge1024\lceil\sqrt\lambda\rceil_{\rm dyadic}$ of UT34. We assume H17.3, positive ordinary transfer and gauge projection, the local Green and tree algebra W10.5, W11, QW21.1 and W33 (4) as specified in UT34. All mixed derivatives below use the actual finite-circle law with the long time limit taken last at fixed parameters. Use $\lesssim$ to allow fixed powers of $J$.

Set $R=\lfloor\lambda^{1/3}\rfloor_{\rm dyadic}$. At each site of the **fine** spatial lattice take the centered SC33 action $F(-1,x)$, without any underlying or final difference. Use all unordered $h$-sets $X$ with pairwise cyclic spatial sup distances at least $10^4 R$. Let $Qe_X$ be the conditional mean at time zero of $\prod_{x\in X} F(-1,x)$ minus its expectation. Define
$$
 G_s=Q^*\mathcal R^s Q,\quad
 \Gamma_s(x,y)=\sum_{a\in\mathbb Z^3} C^g(s+1,y-x+na),\quad
 K_s(X,Y)=\operatorname{per}[\Gamma_s(x,y)]_{x\in X,y\in Y}.
$$
Here $C^g$ is the infinite Wick cube covariance of UT34 §4. Equivalently each of the $24^2$ face pairs contributes $(3/32)P_{ij}^2$ with its proper offsets. The shifts $s+1$ use the two reflected one-step marks.

For each fixed $0<\kappa<1/6$ there are $a,c>0$ such that
$$
 n\le\lambda^{2/3-\kappa},\qquad 1\le h\le cJ
 \quad\Longrightarrow\quad
 \sup_{s\in\mathbb Z_{\ge0}}\|G_s-K_s\|\le\lambda^{-a}.            \tag{1}
$$
The estimate holds on the whole indicated coefficient space. We give two cut normalizations in §3. In particular **all low fine characters including the isolated constant** have a uniform cut floor at $h=1$.

## 1. Growing moments on a crossing and on an annulus

Use AN34's temporal gauge across one step in any of the four directions. Denote spatial endpoints by $X,Y$ in this paragraph. The density is $K(X,Y)$ times a positive semidefinite return kernel, with $K=\exp[\beta\sum_e(\operatorname{Re}(X_eY_e^{-1})-1)]$. Indeed gauging the next slice by the intervening time links removes them from this crossing, leaving the gauge-projected return transfer with both spatial half factors, normalized by the original partition. This uses just one crossing. For a smooth array $h_e(X)$ of imaginary quaternions with Euclidean array norm at most $M$, put $Z_e=\lambda\operatorname{Im}(X_eY_e^{-1})$, $A=h(X)\cdot Z$, $B=h(Y)\cdot Z$. For $p=2j$, $j$ odd,
$$
 \|A\|_p=\|B\|_p\le C(p^2 M+p\|A-B\|_p).                         \tag{2}
$$
Differentiate $K$ at $X_e(s)=\exp(sh_e(X)/\lambda)X_e$ and $Y_e(t)=\exp(th_e(Y)/\lambda)Y_e$, to order $j$ at zero on each side. Integrated against the return kernel this is nonnegative by the Gram property, using identical finite differences on both feature lists before taking a limit. Divide the integrand by $K$ to take expectations. Singleton log derivatives are $-A,B$. Each derivative of total order $b\ge2$ is bounded by $M^b$ by Hölder over links and $\lambda^{2-b}\le1$. The all-singleton term is $-A^jB^j$. With $l$ labelled slots in nonsingleton blocks there are at most $\binom p l l^l\le p^{2l}$ possible partitions. Set $y=\|A\|_p=\|B\|_p$ by reversal. Telescope $A^{2j}-A^jB^j$ and use Hölder on every term. Thus
$$
 y^p\le j\|A-B\|_p y^{p-1}+\sum_{l=2}^p p^{2l}M^l y^{p-l}.
$$
If $y$ exceeds $4(p^2 M+p\|A-B\|_p)$, division by $y^p$ gives a contradiction. This proves (2), including the order dependence. For general finite $p\ge2$ use the next allowed order in estimates of explicit right sides.

Use embedded paths whose coordinate spans are below half the relevant period. For a straight positive line of length $a$ take a unit color transported back along its lower prefixes, zero elsewhere. Here $M=\sqrt a$. Each crossed link satisfies $\|X_e-Y_e\|_p\le C\sqrt p/\lambda$ by H17.3. Telescoping the two prefixes and using Hölder gives $\|A-B\|_p\le C p a^2/\lambda$. The strip holonomy is the reverse-ordered product of the $X_e Y_e^{-1}$ conjugated by lower prefixes. After subtracting one and the linear imaginary terms, its norm is bounded by a constant times the square of the sum of link chords, by telescoping unit products and the quadratic real defect. Applying (2) to three colors therefore gives
$$
 \|1-W(a,1)\|_p\le C p^2 \sqrt a/\lambda,\quad a\le C_0\lambda^{2/3}.
$$
For two paths of length $O(v)$ with the same ends in an embedded patch, the loop cost is $C p^2 v^{3/2}/\lambda$ when $v\le C\lambda^{2/3}$. Sort one step at a time into a coordinate-ordered prefix, crossing a bounded number of straight blocks per step and cancelling inverse segments. This argument also handles reversed edges.

For a singleton face with Green potentials cut off between $v$ and $2v$, $v$ dyadic with $1\ll v\le R$, use a dyadic tree of side $64v$ containing all active words well inside. Denote its W33 scalar row by $A_i=X_i-Y_i$, with $X_i$ a color of the rooted scaled imaginary face. We claim
$$
 \|A_i\|_p\lesssim v^{-3/2},\qquad 2\le p\le 32J .                \tag{3}
$$
No fixed-order to growing-order extrapolation is required. The bounds just proved are polynomial in $p$, also at any fixed multiple of this range.

* The local errors in W33 (4) cost $\lesssim v^{3/2}/\lambda$. Indeed the framed links at common side $s_z$ have chord cost $\lesssim s_z^{3/2}/\lambda$, the scaled elementary face costs $O(\sqrt p)$ and $\sum_z(1+|z-i|)^{-3}s_z^{3/2}\lesssim v^{3/2}$. The last sum uses at most $C(l^4/a+l^3)$ sites near seams of spacing $a\le64v$ in a ball of radius $l$, summed over dyadic $a,l$. This works for arbitrary offsets with the required margins.
* The remaining annular weight has size $O(v^{-4})$ on a box of radius $O(v)$. Treat each orientation using one of its axes as time. Compare the dyadic path to each base with a time trunk from the common root and then a coordinate-ordered spatial path in the lower slice. This changes the sum by $\lesssim v^{3/2}/\lambda$ in $L^p$ by the path bound, Hölder and bounded absolute weight. Inside one time row the changed sum, up to a common rotation and orientation sign, is read by (2) with coefficients transported back along these spatial paths. Its array norm is $O(v^{-5/2})$ since there are $O(v^3)$ faces in the row. The difference $A-B$ there costs $\lesssim\lambda^{-1}$ by telescoping prefixes of length $O(v)$ and the row absolute weight $O(1/v)$. To remove the common rotation take the vector length and bound the three components. Each row uses its own crossing gauge for its norm. Transport to the common root acts by an orthogonal map on the whole row and hence drops out of that norm. Summing $O(v)$ such norms costs $\lesssim v^{-3/2}+v/\lambda$.

As $v^3\le\lambda$, (3) follows. This is a local estimate with no temporal decorrelation assertion. In particular it does not use cancellation among distinct time rows.

## 2. Replacing close pairs and unmatched endpoints

Write $\doteq$ for UT34's replacement against arbitrary multipliers outside the local patch. In the same tree,
$$
 X_i^2\doteq A_i^2+(1/2-a_v)+D_{ii},\qquad
 \|D_{ii}\|_p\lesssim v^3/\lambda^2
$$
by QW21.1 and W33 (4), since the potential has bounded squared sum and local link errors enter quadratically. Centering removes the deterministic term. Use $B_p=|\lambda\operatorname{Im}U_p|^2/2+B_p^2/(2\beta)$ with H17.3 to sum over the three colors and then over the faces. Thus a centered cube has a local representative of $L^p$ norm $\lesssim v^{-3}$ for $2\le p\le 8J$, in a patch of radius at most $100v$. Each face can use its own tree inside the patch.

Write $d=\max(s+1,|x-y|_\infty)$, shortest cyclic spatial displacement. Match all pairs with $d\le1024 R$, a partial matching by same-side separation. The support of a matched pair stays within $1200R$ of its first endpoint. Patches of distinct pairs and unmatched endpoints are disjoint by the same separation and the threshold. Here and below use a time circle much longer than the lag and all patches at fixed cutoff.

1. For $d\le L=\lambda^{1/6}$, use the common side-$64R$ tree and radius $R$ with both faces inside each plateau, for each of the boundedly many face pairs. For color rows write $\Sigma_{ij}$ for the nearest-lift projection entry times the color delta, $M_{ij}=\mathcal L_i X_j-\Sigma_{ij}$. Then
   $$
   \|M_{ij}\|_p\lesssim\lambda^{-1/2}(1+d)^{-3}+\lambda^{-1}.
   $$
   The four direct insertions have weights $O((1+d)^{-3})$ by W10.5, up to bounded face offsets. The transported link errors are $\lesssim R^{3/2}/\lambda$. The path commutator has bounded coefficient by summing the Green kernel on a monotone path and costs $\lesssim1/\lambda$ after multiplication by a scaled elementary face. The cutoff has no error on the plateau.

   With $U_i=X_i^2-\mathbb E X_i^2$, integration by parts in the common tree gives
   $$
   \begin{aligned}
    U_i U_j&\doteq (A_i^2+D_{ii}-\mathbb E[A_i^2+D_{ii}])U_j
             +2(X_i+A_i)X_j(\Sigma_{ij}+M_{ij}),\\
    X_i X_j&\doteq \Sigma_{ij}+A_i X_j+M_{ij}.
   \end{aligned}
   $$
   Use the second only in the deterministic coefficient term $2\Sigma_{ij}X_iX_j$. Since $|\Sigma_{ij}|\le C(1+d)^{-4}$, (3) and Hölder bound the local $L^{2h}$ error from $2\Sigma_{ij}^2$ by $\lesssim\lambda^{-1}+\lambda^{-1/2}(1+d)^{-3}$. After restoring actions and cube weights we get the same error from $\Gamma_s(x,y)$, including the image cost $O(n^{-8})$. Its spatial row sum at any fixed lag is $\lesssim L^3/\lambda+\lambda^{-1/2}\lesssim\lambda^{-1/2}$.
2. For $L<d\le1024R$, use two disjoint singleton patches at dyadic floor $v$ of $d/1024$. Their representatives have product norm $\lesssim d^{-6}$ in $L^{2h}$, and $|\Gamma_s(x,y)|\le C d^{-8}$ including the images. This costs $\lesssim L^{-3}$ per row by spatial summation. The choice of patch may depend on the pair. The reference covariance is unchanged.
3. Each unmatched endpoint costs $\lesssim R^{-3}\lesssim\lambda^{-1}$ at radius $R$. Thus all possible locations for one far partner cost $\lesssim n^3\lambda^{-2}$ per row, plus the Gaussian tail $O(R^{-5})$.

All replacements are on the same normalized field. The moment orders in the first two steps include the product Hölder costs since $h\le J$. Using UT34.4 with these three budgets gives
$$
 \sup_{s\ge0}\|G_s-K_s\|
 \le 2h(C+\Delta)^{h-1}\Delta,\qquad
 \Delta=CJ^C(\lambda^{-1/2}+n^3\lambda^{-2}).                    \tag{4}
$$
Indeed the reference row is absolutely bounded by the eighth-power decay, and the two close error classes enter additively in the positive permanent difference. As in UT34, take the infinite-lag limit at fixed cutoff to charge the outer centering. This proves (1), for instance with $a=\kappa$ and $c$ sufficiently small.

## 3. What survives normalization

The unfiltered one-particle $\Gamma_s$ has nonnegative symbol. For fixed finite lists on the infinite lattice this follows by UT34.8 on any admissible sequence with vanishing error there, as a limit of true reflected Grams. Alternatively use DA33.1 for fixed lists on any sufficiently large tori followed by the time limit. Absolute summability gives positivity at every Fourier point, hence after periodization. It has norm $\le C(1+s)^{-5}$. The symbol at $s=0$ is positive near zero by the shared spatial faces. On a fixed sparse grid of step $D$ dividing $n$, $D$ sufficiently large, $\Gamma_0\ge c_1 I$ by the same diagonal and the eighth-power tail. Thus (1) gives a floor $c_0^h I$ on **all** separated coefficients of this grid after decreasing $c$.

On the full fine lattice keep the symmetric power of all per-leg characters with $|p_i|\le1/(JhR)$ and impose the geometric separation. UT34 §3 with $10^4R$ in place of $100H$ bounds the squared loss of coefficient mass by $O(h^2R^3[(JhR)^{-1}+n^{-1}]^3)=o(1)$. Tensor order gives the same cut floor up to constants. At degree one any fixed sufficiently small fine neighborhood works. On both normalized images all unit $f$ obey
$$
 \|\mathcal R^t f\|^2\le [C'(1+2t)^{-5}]^h+\lambda^{-a'}
$$
for some $a'>0$. This prices all coherent sums and the cyclic trace root as in UT34.6. A fixed lower floor on the entire fine coefficient space is not asserted.

For $T\to\infty$ with $5h\log T\le(a/2)\log\lambda$, on the fine image using the indicated shrinking band, the weight in every fixed bounded interval $TE/h\in I\Subset(0,\infty)$ of nonempty interior is at least $(c_I T^{-5})^h$ for every unit vector. Indeed UT34.10's Parseval argument gives $T^5\widehat\Gamma_s(0)\to A_0\tau^{-5}$ at $s=\tau T+O(1)$. This is the maximal eigenvalue by pointwise nonnegativity of the Wick kernel. The rescaled phase error on the band is $O(T|p|)=o(1)$ by summing $|z|(1+s+|z|)^{-8}$. Apply the same tensor order, geometric restriction and three-lag tilt as UT34.7 with $\gamma=5,m=1$. The scaled error is at most $\lambda^{-a/2}$. For bounded degrees the tilted gamma law has shape $5h$ and rate $\tau$. This gives rank at least $\binom{d_0+h-1}{h}$ for $d_0$ fine characters. The construction tests one genuine spectrum. The separation condition mixes per-leg momenta at higher degree and leaves the simultaneous fine constant.

## 4. Optional larger boxes at degree one

This part additionally assumes DA33.1 and **only the separate singleton fourth estimate** $\|A_v\|_4\lesssim\lambda^{-0.66}$ for the specific offset and power-of-four $v\asymp\lambda^{0.44}$ of AN34 §5. Impose $n\ge4096\lambda^{5/8}$ as there. At every integer $s\ge0$ the error on the full fine lattice then obeys
$$
 \|G_s-\Gamma_s\|\lesssim\lambda^{-5/8}+n^3\lambda^{-2.64}.        \tag{5}
$$
At radius $v$ the discrepancy $D_{ii}$ has second norm $\lesssim\lambda^{-2}$ by the sharper seam sum. Indeed on dyadic distance $l$ the offset gives $s_z\le C l$ and $\sum s_z^3\le C l^6$. The squared Green weights are $O(l^{-6})$, and the squared link chord costs $C s_z^3/\lambda^2$ in second norm by (2) and strip sorting. Sum the logarithmically many shells. Hence the centered action representative has second norm $\lesssim\lambda^{-1.32}$.

For $d\le\lambda^{5/24}$ use DA33.1 directly, with row cost $\lesssim\lambda^{-5/4+15/24}$. Up to $1024R$ beyond this threshold use §2's adaptive radius and the $d^{-6}$ bound, costing $\lesssim\lambda^{-15/24}$. From $1024R$ to $1024v$ use the radius $R$ representatives, at row cost $\lesssim v^3\lambda^{-2}\lesssim\lambda^{-0.68}$. Beyond that use the two radius-$v$ representatives. The Gaussian tail fits these estimates as well. This proves (5), hence the pure constant floor through $n\le\lambda^{0.88-\delta}$ for fixed $\delta>0$ whenever the margins overlap. The finite-time inverse estimates of AN34 may then be divided by this floor **if** their further hypotheses are used. None of (1)–(4) reads (5).

The angular argument is due to the concurrent AN34 investigation. The extra steps here are the polynomial moment constants, adaptive placement and simultaneous summation of the error locations, using the [primary source follow-up in UT34 §5](tensor34.md). Same-family OpenAI GPT-6.3 Astra at max. The [finite algebra checks](tensor34.py) count the mixed-derivative terms at all admissible even orders through 66 and reject the forward product for a noncommuting quaternion strip. No independent verification. The cost $n^3\lambda^{-2}$ is real for a shared scalar at the corresponding residual scale. The Wick law is massless and already has the power five in these windows. Neither a matched construction, a full low-energy comparison nor a positive physical gap follows.

**Intersection with AN34.** Under the joint hypotheses of (5) and AN34.3, take $4096\lambda^{5/8}\le n\le\lambda^{22/25-\delta}$ at fixed $\delta>0$, $T\to\infty$, $n^3T=o(\lambda^{401/100})$ and $\eta=\lambda^{-5/24}$. On the entire image of fine characters $|k|_\infty\le\eta$, including the constant, uniformly for unit $f$ in the actual cut norm,
$$
 \int_{1-r\le\eta}\min(T,(1-r)^{-1})\,d\nu_f(r)=o(1).
$$
Here $\nu_f$ is the spectral measure of $\mathcal R$ on $f$. Indeed (5) and positivity near zero give the floor there, and orthogonality across distinct fine momenta survives the spectral projections. For example $n\asymp\lambda^{4/5},\ T\asymp\lambda^{8/5}$ give $\|\mathcal R^T f\|^2=o(1/T)$ by the last estimate on the indicated interval and $e^{-2\eta T}$ off it. This statement is about degree one. The cap cannot simply be taken to infinity at fixed coupling. The integrating lead also read the argument and reran the [finite checks](TENSOR34.txt) in the same model family.
