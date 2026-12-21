# CR123. A slow closed boundary with no physical return

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic123. Working derivations, no independent or formal verification. Section 1 concerns ordinary four-dimensional isotropic SU(2) Wilson on the laws of [GW122](gradient122.md). The other sections are controls. No empirical or framework input.

## 1. Restricting the tests to clipped outputs

Write $b=1+\beta$, $D$ for the raw total link gradient form and $K,B_t$ for the exact redraw and polynomial in [GW122 §1](gradient122.md). For every real local Sobolev reading $h$,
$$
 \begin{aligned}
 Q(h)&=\langle h,(1-K)h\rangle\le C D(h)/b,\\
 \|h-B_t h\|_2^2&\le Ct^2 Q(h),\qquad
 D(B_t h)\le C b\min\{Q(h),t^{-2}\operatorname{Var}h\}.             \tag{1}
 \end{aligned}
$$
Indeed $Q(h)=E\operatorname{Var}(h\mid\mathcal A)$ for the full auxiliary field of [MB122 §2](match122.md). Tensorize the one-sphere estimate of [SC119 §1](singular119star.md) in that conditional product. This costs $C/(1+|H_e|)$ on derivative $e$. Given the **original** links, MB122's shift bound before (3) gives $|H_e|\ge c\beta$ except with probability $Ce^{-c\beta}$. Thus its inverse price averages to $C/b$ pointwise in those links. This order of integration works even for gradients supported on rare original configurations. At bounded coupling use the constant sphere cost.

On $x=\cos\theta\in[0,1]$, $B_t(x)$ is the average of $\cos((t-1-2j\pm1)\theta)$ over $0\le j<t$ and both signs. Thus $(1-B_t(x))^2\le 2t^2(1-x)$ by telescoping the unit phases. Apply integrated GW122 (2) and use $(1-x^2)U_{t-1}(x)^2/t^2\le\min(2(1-x),t^{-2})$. This proves (1), including $t=1$.

In particular, **the existence of some common finite coefficient in GW122 (3) is equivalent to its existence on the very first clipped outputs** for all bounded centered local inputs, $t/m\to c\in(0,\infty)$ fixed. One fixed clipping threshold $M\ge1$ suffices after normalizing $\|h\|_\infty\le1$. Put $g=\operatorname{clip}_M B_t h$. Then
$$
 \operatorname{Var}h\le 2\operatorname{Var}g+2\|g-h\|_2^2
 \le 2\operatorname{Var}g+Ct^2 D(h)/b,\qquad D(g)\le CD(h).
$$
Apply the proposed estimate to $g$ in a box enlarged by a fixed physical amount. The defect still vanishes, since $M$ is fixed. Centering and normalizing any initial bounded test costs at most a factor four on its squared supremum. The converse is restriction. The same argument works on $Kh$ alone. This equivalence concerns existence, with changed constants. It does not apply to a restricted class of inputs obtained by conditional projection.

## 2. Fundamental SU(2) Wilson on the plane

Use probability Haar and weight $e^{\beta\chi(U_p)}$, $\chi(U)=\operatorname{ReTr}(U)/2$. First take infinite volume at each cutoff by free rectangles. Link integration over an exposed plaquette edge removes that plaquette for the normalized law on the rest. On any nested pair of rectangles of areas $n\le N$ in plaquettes, let $V,W$ denote the inner and outer loops. Peeling off the annulus one cell at a time gives
$$
 E[\chi(W)\mid\text{inner rectangle}]=a^{N-n}\chi(V),
 \qquad a=E\chi(X),\quad X\sim e^{\beta\chi}\,dU/Z.                 \tag{2}
$$
Indeed the exposed edge integrated against its plaquette weight is the complementary three-link path times $a$, in its boundary orientation. The outer word reduces to the new boundary by adjacent cancellations. Rectangular strips can be removed successively from their ends. More generally the loop class has the law of a product of area-many independent $X$'s. In (2) one can couple the outer word, up to conjugation, to the inner one times $N-n$ independent $X$'s. At each removal transport the fresh plaquette to the chosen base by the other links. Its central law is unchanged conditional on them. These arguments also give consistent free rectangle marginals. Equivalently, fix the bottom horizontal and all vertical links to identity on a tree. The remaining horizontal links change triangularly to the independent plaquettes by Haar invariance.

Every centered future local invariant reading strictly off the reflection line is null in the reflected space. The past and future are conditionally independent given that spatial line, and the conditional mean on the line is constant. For finite rectangles this follows by gauging away all line links on the open chain. Then take the volume limit on each fixed support. Thus all centered buffered correlations across time vanish, including for arbitrary bounded local families in refinement.

Let $m$ tend to infinity with $\beta/m^2\to\infty$. For a square of side $L\sim Rm$, $R>0$ fixed, put
$$
 X_L=\frac{\beta}{L^2}(1-\chi(W_L)),\qquad h_L=1-e^{-X_L}.
$$
For every such $R$,
$$
 X_L\Rightarrow |G|^2/2,\qquad E X_L^2\le C,\qquad G\sim N(0,I_3).           \tag{3}
$$
Here are details. In polar angle $r$, the density is proportional to $e^{\beta\cos r}\sin^2 r$. Scaling by $\sqrt\beta$ and using quadratic bounds on $1-\cos r$ gives $1-a=O(1/\beta)$, $E|X-1|^k\le C_k\beta^{-k/2}$ and $\sqrt\beta\operatorname{Im} X\Rightarrow G$ with all moments. For $P_n=X_1\cdots X_n$ and $n=L^2$, subtract $1+\sum_{i=1}^n\operatorname{Im}X_i$. The residual consists of $\sum(P_{i-1}-1)\operatorname{Im}X_i$, with squared norm in expectation at most $C(n/\beta)^2$ by martingale orthogonality and $E|P_i-1|^2=2(1-a^i)$, and $\sum P_{i-1}(\chi(X_i)-1)$, with the same bound by triangle inequality. The independent sum scaled by $\sqrt{\beta/n}$ has the stated Gaussian limit by the bounded fourth moments. Use $2(1-\chi(P_n))=|P_n-1|^2$. For the moment bound set $d=E[(4\chi(X)^2-1)/3]=1-8(1-a)/3+O(\beta^{-2})$. Isotropy of the imaginary part gives $E\chi(P_n)^2=(1+3d^n)/4$ by conditioning on the last factor. Thus $E(1-\chi(P_n))^2=1-2a^n+(1+3d^n)/4\le C(n/\beta)^2$ by cancellation of the linear terms. These constants do not grow with fixed $R$ once $n\le\beta$.

### Closed exterior predictions

Center $h_m$ and let $f_j$ be its conditional mean given the exterior including the boundary of the concentric square of side $L=m+2j$. The farther boundary alone is measurable there. By (2), (3) and Cauchy,
$$
 \|f_j\|_2^2\ge
 \frac{a^{2(L^2-m^2)}(m/L)^4\operatorname{Cov}(h_m,X_m)^2}
 {\operatorname{Var} X_L},\qquad
 \liminf_m\|f_{\lfloor Rm\rfloor}\|_2^2\ge c_0(1+2R)^{-4}.           \tag{4}
$$
The covariance is bounded below by testing two independent copies on two separated positive-probability intervals in (3), using strict monotonicity. The constant $c_0>0$ is common to all fixed $R\ge0$.

The two-dimensional redraw has (1) and GW122 (2) with absolute constants. There are now two incident plaquettes per link, so MB122's shift still has dot product at least $c\beta$ before noise. The DLR property places $f_j$ on the boundary. Given the auxiliaries, disjoint link sets are independent, so conditioning $Kf_j$ on the farther exterior gives $f_{j+2}$. Consequently
$$
 \|f_{j+2}\|_2^2\le\|Kf_j\|_2^2,\qquad
 D(Kf_j)\le C b(\|f_j\|_2^2-\|f_{j+2}\|_2^2).                     \tag{5}
$$
A variance estimate $\operatorname{Var}(Kf_j)\le A(m/b)D(Kf_j)+o(1)$ with a common $A$ and error uniform for $j\le Rm$ at each fixed $R$ would give exponential decay in $R$. Indeed with $v_j=\|f_j\|_2^2$, $(1+CAm)v_{j+2}\le CAm v_j+o(1)$. Iterate before refinement, then increase $R$. This contradicts (4). Requiring the upper on $f_j$ in place of $Kf_j$ on the left with the same derivative only strengthens it. Conditioning onto a **past line** instead removes the example exactly. Treating the two conditionings as interchangeable loses a real distinction.

### A single boundary after polynomial smoothing

Even requiring the input itself to live on a closed boundary need not help GW122 (3). Take $h_L$ there. Pick rectangles inside the square by moving each of its four sides independently and uniformly through $0,\ldots,\lfloor\eta L\rfloor$ links, $0<\eta<1/4$. Average the same function with the original denominator $L^2$ on those loops to get $H$. The scalar function of a quaternion is $C\sqrt\beta/L$-Lipschitz in chord distance by its Gaussian profile. By the coupling in (2), $E|W_L-W_{\rm inner}|^2$ in common frames is at most $2(1-a^{4\lceil\eta L\rceil L})$. Each link lies on at most $C/(\eta L)$ of the rectangle probability, with $O(L^2)$ possible links. Therefore
$$
 \|H-h_L\|_2^2\le C(\eta+1/L),\qquad D(H)\le C\beta/(\eta L)^2.
$$
By (1) applied separately to $H$ and $h_L-H$, for $t/m\to c>0$,
$$
 \limsup_m\left[\|B_t h_L-h_L\|_2^2+
             (m^2/b) D(B_t h_L)\right]
 \le C_c\big[\eta+(\eta R)^{-2}\big].                              \tag{6}
$$
Center before filtering and clip at any fixed $M\ge1$. Neither term increases, using the centered original for comparison. Set $\eta=R^{-2/3}$ for large $R$. The variance stays bounded below by (3), whereas the scaled gradient tends to zero in this order. Translate the square far enough into the future for all enlargements. The inner boundary projection of a reading already on that boundary leaves it untouched.

## 3. Logarithmic Abelian control

On the free U(1) Wilson plane the plaquette angles are independent with density proportional to $e^{\beta\cos\theta}$. Choose an odd smooth periodic $q$ equal to $\theta$ on $|\theta|\le r<\pi$. For a nonzero smooth weight $w$ compactly supported in the unit square, set
$$
 g=\sin\left(\frac{\sqrt\beta}{L}\sum_p w(p/L)q(\theta_p)\right).
$$
The bounded fourth moments of $\sqrt\beta q(\theta)$ and its variance tending to one give a Gaussian limit of the argument, of variance $\int w^2$. The variance of $g$ thus stays positive. A link differentiates the two adjacent angles with opposite signs. Except on their tails only an adjacent difference of $w$ remains. Therefore
$$
 D(g)\le C\beta\left[L^{-2}+\sqrt\beta\exp(-\beta(1-\cos r))\right].
$$
For $\beta=C_*\log m$ with any $C_*>1$, choose $C_*(1-\cos r)>2$. This again violates the static bound as $R\to\infty$ after refinement. The time projection still vanishes. This is a bulk test, without the closed-shell conclusion (4) in this logarithmic regime.

## 4. A moving, strictly gapped test of the row version

A noncompact planar Abelian comparison also tests positive delays. Use a simply connected spatial square with free boundary and quotient by vertex gauges at each time. Real plaquette fluxes $F=CA$ are coordinates on this quotient, with $C$ the oriented curl from spatial links. This follows by axial elimination. In infinite space use the consistent laws on finite flux lists. The raw gradient on a flux function is $C^*\partial_F$, so its form uses $Q_s=CC^*$, the square-lattice Dirichlet Laplacian on faces, of norm at most eight. Use action
$$
 (b/2)\langle F,P F\rangle,\qquad P=-\Delta_{\rm time}+(\mu/m)^2,\qquad \mu>0.
$$
This local action couples two neighboring times through **plaquette fluxes**. It differs from a nearest-plaquette Wilson action. Each independent spatial flux has stationary Gaussian covariance $\sigma^2\rho^{|j|}$ with $\rho=e^{-\omega}$, $2(\cosh\omega-1)=(\mu/m)^2$, $\sigma^2=(2b\sinh\omega)^{-1}$ by the scalar difference equation. Its time evolution has simple vacuum and physical gap $m\omega\to\mu$. Indeed the conditional Gaussian moment generating function sends Hermite degree $k$ to $\rho^k$ times itself. Products on finite lists are dense. Uniform decay on the entire centered space passes to matched bounded buffered limits. A bounded sine below retains the first level.

Choose a unit spatial vector $w$ sampling a fixed nonzero smooth compactly supported profile on scale $m$ with $\|C^*w\|^2=O(m^{-2})$. Write $Z_j=\langle w,F_j\rangle/\sigma$. For $h=\sin Z_0$, the actual prediction on row $j\sim cm$, $c>0$, is
$$
 f_j=e^{-(1-\rho^{2j})/2}\sin(\rho^j Z_j).
$$
It has variance bounded below but $D(f_j)\le\|C^*w\|^2/\sigma^2=O(b/m^3)$. Thus even $mD(f_j)/b\to0$. This persists on the exact local stationary redraw
$$
 F'=(I-\delta Q_sP)F+\xi,\qquad
 \operatorname{Cov}\xi=(\delta/b)Q_s(2I-\delta Q_sP),
$$
where $\xi$ is independent centered Gaussian and $0<\delta<1/[8(4+\mu^2)]$. The covariance and cross-covariance of the pair are $(bP)^{-1}$ and $(bP)^{-1}-(\delta/b)Q_s$ respectively. These commute, and the latter is positive. Thus conditioning from $F$ to $F'$ is a positive self-adjoint contraction $K$ (use two independent residuals around a shared Gaussian). The cross-covariance agrees with the original one for distinct times, preserving separated pairs. The conditional mean uses adjacent times. Its gradient cost on $Kf_j$ obeys the same bound by commutation and contraction of $I-\delta Q_sP$. Moreover $E|Z_j'-Z_j|^2=2\delta\|C^*w\|^2/(b\sigma^2)$, so $Kf_j-f_j\to0$ in second norm. The Gaussian score even gives $D(Ku)\le (b/\delta)E\operatorname{Var}(u(F')\mid F)$ by diagonalizing the commuting operators on finite spatial boxes and infinite time, then taking local limits. Indeed the update covariance is at least $(\delta/b)Q_s$ and one tests the mean derivative on directions $Q_s^{1/2}v$ for unit $v$. A dimension-free score bound and the correct physical gap can coexist with failure of this raw row price.

Tensoring with §2 leaves this gap and the closed-boundary obstruction together. To give the bad central input nonzero overlap, add any fixed small nonzero multiple of $h$ from this section. The closed exterior projection still has the lower bound (4) by pairing with the original outer loop alone. The planar factor contributes only constants to the physical Hilbert space, by conditional independence across the reflection line. In the row control, fixing arbitrarily small $\mu>0$ tests a slow surviving state. Taking $\mu_m\downarrow0$ with the same normalization creates an additional stationary variable in the matched limit. Taking countably many independent factors with $\mu_k=2^{-k}$ gives a gapless control without a zero oscillator in its ordinary continuum tensor completion. Indeed every finite product has a simple constant sector, the centered finite products are dense in its complement, and the sine at $k$ carries positive degree-one weight even if given a fixed nonzero coefficient as small as desired. These controls make no assertion about extra sectors of a larger unmatched completion.

## Reading and limited tests

Compare Jack Piazza and Hao Shen, [Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings](https://arxiv.org/abs/2610.35286), Theorem 1.1, Remark 1.2, (3.1)–(3.2) and §7, read in the [available text](https://borowiecki.dev/pdf/2610.35286). Their fixed-coupling estimate permits coupling dependence. Their argument integrates a dual tree down to a boundary convolution. Remark 1.2 excludes U(1) from that argument, and §7 studies a rare critical orbit for multiples of four. Here the bounded SU(2) tests have nonvanishing variance, with volume first and then growing coupling and size. We derive the needed planar identities directly. Main and open PR searches for “Wilson Poincare plaquette”, “gradient axial gauge SU(2)” and “Wilson static gap” supplied no matching estimate. Compare [SC119](singular119star.md), [MB122](match122.md), [GW122](gradient122.md) and [GA30](activation30.md) on the missing zero sector after differencing.

[Finite tests](critic123.py) exercise the low-degree inequalities, noncommuting loop regression, the second moment and the Gaussian row normalizations. No finite test verifies the continuum claims or establishes a four-dimensional physical gap.
