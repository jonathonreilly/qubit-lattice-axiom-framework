# HC53. Resampling both whole spatial slices under the true tilt

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, hostile53. Same-family exploratory proof at the [starting handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/29b3d43015b5cd771f594332a80aa457aef812df). This removes the spatial color restriction in [PO52](posterior52.md) for the ordinary gauge projection. The common prediction from **temporal** neighbors remains a serious obstruction.

## 1. Full slices

Take the four-dimensional isotropic pure Wilson SU(2) theory of [CR52 §1](critic52.md), half trace, probability Haar, $\beta\ge1$, even spatial side $n\ge4$, $N=3n^3$, $L=na$, stationary time first, actual raw Perron normalization and all gauge invariants alone. Use either parity $j\ge3$, $\tau=0$. Use PO52 version B with **all** spatial links free. Thus $W=\sqrt\beta(X+\widehat X)$, $X=X_0$, $V=W_1$, and retain as $Z$ only
$$
               V,\quad X_{-1},\quad \widehat X_{-1},
$$
where the last is the extra Perron neighbor of the private slice. Work in temporal gauge with the seam away from $X$. Discard the old target, redraw $Y$ from $R(dy\mid W)$ independently given $W$ and take the fresh independent observation $U=W+G'/\sqrt2$ of CR52. Write $J=I(W;Y\mid Z)$, $\mathcal L=I(W;Y\mid U)$.

For each $K>11/3$ there exist $C,c>0$ depending only on $K$ such that
$$
 \boxed{\quad J\le K\mathcal L+
 C\left[N e^{-c\beta}+\min\{c_j,\ N e^{-c\beta+c_j/2}\}\right].\quad}       \tag{1}
$$
Here $c_j$ is CR52's single heat cost, $\mathcal L\le c_j$. In particular at bounded $c_j$ the additive cost is $O(N e^{-c\beta})$. The same statement for the actual slice with the whole private slice also revealed holds for $K>5/3$ with just $CN e^{-c\beta}$ added. No good-event selection is imposed on $R$.

Given $Z$ the two whole slices are independent, each with density against product Haar proportional to
$$
 \exp\!\left(\beta \sum_p \mathrm{Re}\,x_p+
       \beta\sum_e (V_e/\sqrt\beta+z_e)\cdot x_e\right),               \tag{2}
$$
where $p$ indexes spatial faces, real part is quaternion scalar part, and $z$ is its own preceding neighbor. Indeed the Gaussian at $V$ cancels the actual crossing. Given $V$ the private completion has density proportional to $h_0(\widehat x)e^{\sqrt\beta V\cdot\widehat x}$ by [LB51 §2](labels51.md). Its own one-step Perron extension produces the full spatial weight in (2). All other factors, including its normalization and the opposite integer arc, integrate to a function of $Z$. In particular no ordinary torus marginal is assumed for the private slice.

## 2. Cost of the private displacement

Before replacing the target the marginal $(W,V,Y_{\rm old})$ has density
$$
 G(W,y) H(V,y)/B_j
$$
against $\rho_0(dw)\,\gamma_1(dv-w)\,\pi(dy)$, by the expanded path in [HS51 (1)](static51.md) and CR52 §1. Thus for **any** real test $f$ of $V-W$, Cauchy and CR52 (3) give
$$
 \log E_R e^{f(V-W)}\le c_j/2+\tfrac12\log E_{\gamma_1}e^{2f}.
                                                                    \tag{3}
$$
Here $R$ denotes the corresponding path extension. Square the factor $G e^f$ against the reference and use independence of the increment there. Redrawing the target preserves the $(W,V)$ marginal used in (3). The displayed triple concerns the old target only. In particular no Gaussian assumption about the tilted increment was made.

Fix small $d>0$, let $M$ count links with $|V_e-W_e|>d\sqrt\beta$. A standard four-vector exceeds this threshold with probability $\le C e^{-d^2\beta/4}$ by its exponential square moment. Applying (3) with $f=d^2\beta M/16$ bounds $\beta EM\le C_d(c_j+N e^{-c_d\beta})$. Alternatively apply Cauchy separately to each event, giving $\beta EM\le C_d N e^{-c_d\beta+c_j/2}$ after reducing $c_d$.

For the actual path the expected number of failures is $\le C_d N e^{-c_d\beta}$ for the tests below.
$$
 |V_e/\sqrt\beta-2X_e|\le d,\qquad
 |X_{-1,e}-X_e|\le d,\qquad |1-X_p|\le d .
$$
Use $V=\sqrt\beta(X+X_1)+G^V$ given the integer path and the incident-face exponential moment in the [PO52 addendum](postsharp52.md), valid at either parity. Since $\widehat X-X=(W-V)/\sqrt\beta+(V/\sqrt\beta-2X)$, these estimates control the simultaneous cap failures.

## 3. The curvature and the cost of conditioning

Fix a sufficiently small cap radius $r>0$, then $d\ll r$. Set $u_e=V_e/|V_e|$, choosing any unit vector at zero. From $Z$ alone flag edges for which $||V_e|/\sqrt\beta-2|>r$ or $|X_{-1,e}-u_e|>r$ and every edge of a plaquette with $|1-u_p|>r$. In addition flag any edge where either variable falls outside its geodesic radius-$r$ cap about $u_e$. Record the two cap indicators per edge. Freeze both variables on flagged edges and on all edges cofacial with them. Let $D$ denote these flags and exact frozen values, and $m$ the number of frozen edges. By bounded degree and telescoping a product of unit quaternions,
$$
 E m\le C_r(E M +N e^{-c_r\beta}).
$$
Every face touching an unfrozen edge now has **all** its variables in their caps and its center product close to one. Given $Z,D$ all remaining variables vary over the product of their caps with (2) restricted accordingly. The two copies are still conditionally independent. The same reasoning for the actual-only version omits the private cap tests and $M$.

In Euclidean normal coordinates on each cap the negative log density has Hessian at least $\beta(3-\epsilon)$ on the actual copy and $\beta(1-\epsilon)$ on the private copy for any fixed $0<\epsilon<1$ if $r$ is small enough. Indeed at the origin the field contribution divided by $\beta$ is $(V_e/\sqrt\beta+z_e)\cdot u_e$ times identity, at least $3-O(r)$ or $1-O(r)$ respectively, even for arbitrary private $z_e$. Smoothness makes the error uniform since the field is bounded on free links. Each negative real plaquette has nonnegative Hessian at any center array with product one, a global minimum. By compactness and smoothness its Hessian anywhere on the indicated caps is bounded below by $-o_{r\downarrow0}(1)$ times the sum of the four squared tangent norms. Frozen variables have zero variations. Each spatial link is in four faces. The negative log Jacobian $-2\log(\sin t/t)$ is convex increasing in the radius. This proves the bounds with no volume loss.

For clarity, transfer the synchronous coupling in [Caputo and Salez, Theorem 6, proof §3.5 (73)](https://arxiv.org/pdf/2407.13457#page=33) to this domain. On the product $B$ of closed balls of one copy, let $P$ be its negative log density and $h$ the stated Hessian lower bound. Extend to the whole Euclidean space by
$$
 \sup_{y\in B}\{P(y)+\nabla P(y)\cdot(z-y)+h|z-y|^2/2\}
        +m'\operatorname{dist}(z,B)^2 .
$$
This equals $P$ on $B$ and remains $h$-convex. Mollify with a smooth symmetric compact probability kernel of radius tending to zero at fixed $m'$. Each resulting potential has Hessian bounded above and below by a positive constant times identity with lower bound $h$. Indeed the supremum minus the common quadratic is Lipschitz and squared distance has Lipschitz gradient. For the Langevin semigroup $S_t$ (generator Laplacian minus drift by the potential gradient), shared Brownian noise contracts distances by $e^{-ht}$ by differentiating squared distance, giving $|\nabla S_t f|\le e^{-ht} S_t|\nabla f|$. For smooth bounded positive $f$ with bounded derivatives and positive infimum, Cauchy and invariance bound its evolving Fisher information by $e^{-2ht}$ times its initial value. The invariant density is proportional to the exponential of minus the potential. Integration by parts gives entropy derivative minus Fisher information and the coupling against a stationary start gives convergence to equilibrium. Integrating and testing $f=g^2+\delta$ as $\delta\downarrow0$ gives $\operatorname{Ent}(g^2)\le (2/h)E|\nabla g|^2$. Pass first through mollification and then $m'\to\infty$ by dominated convergence using a fixed quadratic minorant, with smooth tests extended off $B$. Thus corners cost nothing. An empty free set is deterministic.

The spherical exponential maps are 1-Lipschitz. Tensorizing the two inequalities and scaling the sum gives log Sobolev constant
$$
                 A=(3-\epsilon)^{-1}+(1-\epsilon)^{-1}
$$
for $W\mid Z,D$, omitting the second term in the actual-only version. By PO52 §2 fresh Gaussian contraction,
$$
 I(Y;W\mid Z,D)\le(1+2A) I(Y;W\mid U,Z,D).
$$

**Exact frozen values require care.** They can convey information through adjacent plaquettes. By the conditional chain rule and the redrawing,
$$
 J\le I(U;D\mid Z)+ I(Y;D\mid U,Z)
        +(1+2A)I(Y;W\mid U,Z,D)
   \le I(U;D\mid Z)+(1+2A)\mathcal L .
$$
The flags cost at most $C(\beta E m + N e^{-\beta})$ in entropy given $Z$, by comparison of each binary cap flag to a Bernoulli of mean $e^{-\beta}$. Given $Z$ and all flags, frozen variables and free variables have mutual information at most $C\beta m$. To see this delete only mixed spatial plaquettes from (2). The restricted domain is still a product and the log density ratio to that product is bounded above by twice $\beta$ times the number of deleted factors. Therefore free noisy readings cost at most this by data processing. The remaining noisy readings, even given the free readings, cost at most $4\beta m$ by comparison with centered Gaussian noise since $|W_e|\le2\sqrt\beta$. This pays $I(U;D\mid Z)$ and proves (1).

## 4. Adverse controls and the remaining comparison

Use the **same** two-neighbor experiment on a standardized real Gaussian mode of [DS52 §§5–6](discrimination52.md), $x=e^{-aE_a}$, crossing $x/(1-x^2)$, tilted variance $v_R$ and correlation $b$ there. Take $j\ge4$ so the preceding and opposite slices are distinct. Each input given $V$ has stationary variance $1-x$ before adding its other neighbor. That neighbor adds precision $x^2/(1-x^2)$ and the remainder of the circle depends only on $V$ and the preceding actual neighbor once the latter is fixed. Thus
$$
 v_* = \operatorname{Var}(W\mid Z)=2x/(1+x+x^2),\qquad
 J=\tfrac12\log\left(1+\frac{v_* b^2}{v_R(1-b^2)}\right).
$$
The fresh loss has $v_R/(1+2v_R)$ in place of $v_*$. At fixed physical period $t=aj>0$ and fixed box and mode, $J/\mathcal L\to4/3$ while $J/I(W;Y)\to0$, **even at fixed positive mass**. Full resampling therefore need not pay a fixed fraction. These limits for the first ratio also hold on the DS52 totals after refinement since $v_*\le1$, $v_R\ge 2x/(1-x)$ and the exponential summability argument there applies. In the order refinement, large side, large $t$, $I/(jJ)$ tends to one for the family with the extra light species, and to zero for the massive family, by DS52 §6. For a fixed physical increment $T>0$ after arbitrary wait the massive complement contracts in squared norm by $e^{-2T}$ in the continuum, while the fixed positive light overlap of DS52 §3 gives ratio tending to one however small its weight.

A separate obstruction for a conditional variance on a temporal slab is useful. At $j=2s$, let $P_X$ project onto the normalized column $K_s(X,\cdot)$, and $C=E[P_X\mid X_{-k},X_k]$ on the thermal circle, $1\le k<s$. For the reversible two-state transfer of [CR52 §4](critic52.md), $\pi(+)=p$, $x=e^{-aE}$, the squared Hilbert–Schmidt prediction error satisfies
$$
 E(1-\operatorname{Tr}C^2)\le E\|P_X-P_{X_k}\|_{\rm HS}^2
 \le \frac{4p(1-p)(1-x^k)(1-x^{j-k})}{1+x^j}.
$$
Use the best predictor and count the two mismatches on the two arcs. Yet $1-\operatorname{Tr}(E P_X)^2=2x^j/(1+x^j)^2$ by the thermal column normalization. Even after multiplication of the conditional error by $j/k$ it vanishes as $p\downarrow0$ at fixed $aj,E>0$. With $p$ fixed and $E\downarrow0$ the same failure gives a surviving invariant, whereas the rare sign disappears from bounded stationary predictions as $p\downarrow0$. These comparisons are outside Wilson theory.

**Next obligation.** Bound the part predicted from the two temporal neighbors and $V$ on the actual matched trajectory. For example a bound $I(W;Y)\le u_j J+e_j$ with nonnegative coefficients and $K u_j\le 1+2\alpha j$, $0<\alpha<1/3$, would suffice in the bounded-drop refinement of [CR52 §3](critic52.md) with its other hypotheses, provided the normalized total charges, including $C u_j N e^{-c\beta}$, vanish. For $u_j=O(j)$ the latter price at fixed $t$ is $O((t/a)^4e^{-c\beta})$ after multiplication by $(t/L)^3$. General logarithmic running need not pay this estimate. The control above tests precisely the need for a period-dependent comparison. The uniform heat, matching, volume order and simplicity inputs remain separate.

**Method search and test.** Followed the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md) with entropy factorization by block updates. Pietro Caputo and Justin Salez, [Entropy factorization via curvature, §1.2 Theorem 1 (16)–(21)](https://arxiv.org/pdf/2407.13457#page=7), use the variational entropy inequality with a weighted sum of log conditional densities and the reverse exponential trial. Here a generic contraction of all exterior predictors would need their inequality (14) or another input. Their [Theorem 2 (23), §2.2 (47)–(49)](https://arxiv.org/pdf/2407.13457#page=9) uses an almost-everywhere reverse $W_\infty$ estimate and forward averaged $W_1$ contraction, then iterates the linearization for variance. An exceptional cap argument alone cannot supply those hypotheses. Indeed a lifted projection retaining $V$ fixes every function of $V$, violating any strict variance contraction on the full lift. Section 3 uses the coupling step on convex extensions of the two copies. Equation (3) controls the increment under the actual tilt. [Finite diagnostics](hostile53.py) test formulas and adverse substitutions. No independent check, field simulation or continuum conclusion.
