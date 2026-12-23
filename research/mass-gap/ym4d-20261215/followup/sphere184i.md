# SG184i. A uniform lattice gap from the tilted three-sphere

23 December 2026 UTC. OpenAI Codex. Working proof for the ordinary isotropic pure four-dimensional Wilson SU(2) action with probability Haar and $\beta(1-\operatorname{ReTr} U_p/2)$ per plaquette. No hypotheses on a phase, a matched system, a strip score, or thermal tails. This is **strong coupling at fixed lattice spacing**. In particular its parameter range cannot support the requested weak-coupling continuum argument.

## 1. Estimate

Let $s\ge4$ be the spatial side, $T$ the full symmetric one-step transfer with the two spatial half weights and temporal links integrated. Set $R=T/\|T\|$, $\Omega$ the positive Haar-unit top vector. For
$$
        0<\beta<\frac{\sqrt3}{7},\qquad
        \alpha=\operatorname{arcosh}\left(\frac{\sqrt{12}}{2\beta}-6\right)>0,
$$
we obtain
$$
 \boxed{\displaystyle
       \|R^t|_{\Omega^\perp}\|\le e^{-\alpha t},\qquad
       0\le s^{-3}\log\operatorname{Tr} R^t\le C_\beta e^{-\alpha t}
                 \quad (t\ge 2).}                                 \tag{1}
$$
Here $t$ is integer and the constant is independent of the side. The norm bound holds also at one step. The pressure bound includes all eigenvalues and gives the exponential of [FR62 (5),(7)](force62.md) in this range, even before taking space first. Indeed $2G_t-G_{2t}\le2G_t$ with $G_t=\log\operatorname{Tr}R^t$ and the left inequality of FR (7) applies. At $0<\beta<2$ one uses its fixed-coupling convention. Compare the finite-side norm in [SC102](strong102.md) for $\beta\le2/17$.

## 2. A single spin with arbitrary field

Use the unit round sphere $S^3\subset\mathbb R^4$ with probability proportional to $e^{h\cdot x}$ relative to Haar. Write $H=|h|$, $z$ the axial coordinate. For smooth real $g$ and $v\in\mathbb R^4$,
$$
 \operatorname{Var}_h(g)\le\tfrac13 E_h|\nabla g|^2,\qquad
 \operatorname{Var}_h(v\cdot x)\le |v|^2/4,\qquad
 |\operatorname{Cov}_h(g,v\cdot x)|\le |v|\|\nabla g\|_\infty/\sqrt{12}.
                                                                    \tag{2}
$$

For the first claim use the symmetric diffusion $\Delta+\nabla (Hz)\cdot\nabla$. Its radial part is
$$
     L_3=(1-z^2)\partial_z^2+[H(1-z^2)-3z]\partial_z.
$$
Write $L_5$ for the same formula with $5z$. In the measure $w(z)\,dz=(1-z^2)^{3/2} e^{Hz}dz$,
$$
                   -L_5+b H z\ \ge\ 0,\qquad b=1,2.                \tag{3}
$$
Indeed on $v_b=e^{-bHz/5}$ the expression divided by $v_b$ is $(b/5)(1-b/5)H^2(1-z^2)\ge0$. Testing on $v_b f$ leaves additionally the nonnegative integral of $(1-z^2)v_b^2|f'|^2 w$ by integration by parts. For a nonconstant radial eigenfunction of $-L_3$, its derivative solves the eigenvalue equation for $-L_5+3+2Hz$. Apply (3) to get eigenvalue at least three. The first nonconstant radial eigenfunction exists by compact elliptic spectral theory on the sphere restricted to the rotation-invariant subspace. Smooth radial functions there are smooth in $z$ up to the poles by rotational invariance.

For the angular complement use the $S^2$ variables at fixed $z$. The angular Dirichlet form has multiplier $1/(1-z^2)$ and the least nonconstant spherical eigenvalue is two. For a radial amplitude of a nonconstant angular harmonic write it as $\sqrt{1-z^2}\,f(z)$. For the lowest angular sector the operator conjugated by this factor is $-L_5+3+Hz$, by direct differentiation of $-L_3+2/(1-z^2)$. The conjugated measure is $w\,dz$. All higher angular eigenvalues only increase the quadratic form, so (3) proves the bound. These form calculations can first use functions supported away from the poles. Cutting out balls of radius $\delta$ there costs $O_H(\delta)$ in squared gradient for bounded smooth functions, by a cutoff of gradient $O(1/\delta)$ in volume $O(\delta^3)$. Density gives the claim.

For the linear variance, let $m(H)=E_h z$. Integration of $L_3 z$ gives
$$
          m(H)/H=(1-E_h z^2)/3 .
$$
This is the transverse variance. It decreases from $1/4$, since the law of $|z|$ is tilted by $\cosh(H|z|)$ with increasing log derivative in $|z|$. Thus the longitudinal variance $m'(H)\le m(H)/H$. Take the continuous value at zero and use rotation symmetry. Cauchy proves the last bound of (2). This uses the spherical field argument also present in [OF55 §3](outside55.md).

## 3. Removing the temporal links in the comparison

Let $S$ be the spatial half-weighted transfer **with temporal links fixed to identity**. Its coupling between consecutive rows is the product of $\exp[\beta(x_e\cdot y_e-1)]$ over spatial links $e$, with $x_e,y_e$ unit quaternions. Let $P$ be averaging over the product of spatial vertex gauge groups. The spatial half weights are gauge invariant. Left and right multiplication by unit quaternions are orthogonal, so $S$ commutes with $P$. The temporal link Haar integrals give $T=SP=PS$ by a gauge rotation of the second row. The operator $S$ is positive by the exponential series of dot products, compact, symmetric and strictly positive in its kernel. Its simple positive Perron vector is invariant by uniqueness and hence is $\Omega$. Thus both top eigenvalues equal $\lambda=\|S\|$, and $\operatorname{Tr}T^t\le\operatorname{Tr}S^t$ for $t\ge2$. This comparison keeps all sectors of the requested projected transfer. It needs no global gauge fixing on a time circle.

For $S^t(x,z)$ use the ordinary open slab of $t-1$ interior spatial rows with both ends fixed. A free link belongs to four spatial plaquettes of four spins each and to two temporal **pair** interactions. In its own variable the conditional law has exactly the form of §2. Each incidence of another variable in its field contributes derivative of operator norm at most $\beta$, by quaternion multiplication, inversion and the unit metric. Let $m_{ef}$ count such shared terms at different sites and be zero on the diagonal. The influence matrix
$$
                          C_{ef}=\beta m_{ef}/\sqrt{12}
$$
has total row sum at most $14\beta/\sqrt{12}<1$ including boundaries. The entries due to the two adjacent times are each $\beta/\sqrt{12}$.

Here is the comparison in detail. For a function $g$ let $\delta_e g$ be its uniform Lipschitz constant in link $e$ for geodesic distance. Let $P_e$ integrate that link conditionally. For $f\ne e$,
$$
           \delta_f(P_e g)\le\delta_f g+C_{ef}\delta_e g,\qquad
           \delta_e(P_e g)=0 .                                      \tag{4}
$$
Differentiate through the one-site integral. The extra derivative is the covariance of $g$ with a linear functional on the link and is bounded by (2). Equivalently compare expectations with the one-site integrand held fixed first, then vary that integrand. The bound includes a change of a boundary link.

For two choices of boundary let $R_e$ be the distances at boundary sites. On the interior set $I$ let $u=(I_{\rm id}-C_{II})^{-1} C_{I\partial}R$, with $I_{\rm id}$ the identity. For $g$ of the interior spins alone the change of expectation is at most
$$
                           \sum_{e\in I}u_e\,\delta_e g .              \tag{5}
$$
To see this use the average $K$ of the $P_e$ over the $N=|I|$ interior sites at the first boundary. By (4) the column of Lipschitz constants after $l$ steps is at most $[I_{\rm id}-(I_{\rm id}-C_{II})/N]^l\delta g$ by symmetry. Hence $K^l g$ tends uniformly to the first mean by vanishing oscillation and stationarity. Evaluate the telescoping differences in the second law, which is invariant under its own updates. The one-step boundary difference is bounded by $(C_{I\partial}R)\cdot\delta(K^l g)/N$. Sum the geometric series. No comparison of pointwise densities over the whole spatial row enters (5).

Changing only $z$ at time $t$, the vector $\pi\exp[-\alpha(t-j)]$ at interior time $j$ dominates $u$. It bounds all boundary distances at the two ends and is a supersolution since
$$
                    (\beta/\sqrt{12})(12+2\cosh\alpha)=1.
$$
Use the nonnegative inverse in (5). The same comparison applies with either boundary changed in isolation.

## 4. The heat, including its volume dependence

At a link $e$ of $x$ the derivative of $\log S^t(x,z)$ along any unit tangent $v$ is the spatial half-weight derivative plus $\beta E[v\cdot X_{1,e}]$, where $X_1$ is the first interior row. The first term cancels between two terminal pins. The second differs by at most $\pi\beta e^{-\alpha(t-1)}$ by (5). This is uniform over all pins. Integrate along geodesics at each link of $x$ to obtain
$$
        \left|\log\frac{S^t(x,z)S^t(x',z')}{S^t(x,z')S^t(x',z)}\right|
            \le 3\pi^2\beta s^3 e^{-\alpha(t-1)}=:D .                \tag{6}
$$
For $p_t=S^t/(\lambda^t\Omega\otimes\Omega)$ the cross ratio is unchanged. Each row and column integrates to one against $\Omega^2\,dx$. In the multiplicative inequality $p_t(x,z)p_t(x',z')\le e^D p_t(x,z')p_t(x',z)$ integrate both primed variables. This gives $p_t(x,z)\le e^D$. Integrate on the diagonal to bound $\operatorname{Tr}(S/\lambda)^t$ by $e^D$, proving the heat estimate in (1). For each fixed side and any excited eigenvalue $r$ of $R$, $r^t\le e^D-1$. Take $t$th roots at that fixed side and send $t$ to infinity to get $r\le e^{-\alpha}$, uniformly in side. The eigenvalue one is simple. Positivity and the spectral theorem give the norm claim after any wait.

In particular the exponential estimate here is on the actual Wilson measure at these couplings. It cannot be continued by setting $\alpha=0$ at the threshold. At zero field (2)'s variance and Poincaré bounds are both attained on a linear function. Taking a supremum on its gradient in the last step still loses information.

**Prior and checks.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md). Searched for Dobrushin, strong coupling, tilted sphere Poincaré and Gibbs concentration in the lane, plain main research, open PRs and literature. Main [Dobrushin note](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/de138ed5e845d9bce916d6c91d4e20b413fc55f6/research/mass-gap/library/gap-dob-astra.md) and SC102 are prior lane context. See [Liming Wu](https://arxiv.org/abs/math/0611635) on Dobrushin inequalities and [Hao Shen, Rongchan Zhu and Xiangchan Zhu](https://arxiv.org/abs/2204.12737) on lattice Yang–Mills at strong coupling. The [rStation paper, §§4–5](https://rstation.ai/problems/yang_mills/papers/2) treats a curvature criterion. We use neither that Hessian estimate nor any external numerical gap. No priority claim. Independent checks pending.
