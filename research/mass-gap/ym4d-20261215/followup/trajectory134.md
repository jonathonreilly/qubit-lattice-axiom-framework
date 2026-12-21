# TR134. Where the first Wilson phase lies and what a jump costs

21 December 2026 UTC. Working implications on the named inputs at 76935b7a8. Pure isotropic four-dimensional Wilson SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$. No empirical input or independent verification.

Use the dyadic inverse spacing $m$, original gate, shifts, thresholds and **two first-point definitions** of [MP112 (1)](match112.md), [CQ111 (5)](calibrate111.md) and [RL111 §2](refine111.md). Write them as $\beta_{\rm ph},\beta_{\rm per}$, suppressing $m$. Use $q_m(\mu)=\sup_f\mu D(F(f))$ on the stationary ergodic family $K_\beta$ of MP112. Write $G_b(t)$ for the log trace of the full gauge-invariant Wilson transfer to power $t$ on the ordinary spatial cube of side $b$, divided inside the power by its own Perron top.

## 1. Escape at the original thresholds

Use the nonempty closed graph, continuity and endpoint bounds in MP112 §§1–3. For each sufficiently large **fixed** $m$ there exist $\mu_-,\mu_+\in K_{\beta_{\rm ph}}$ with
$$
             q_m(\mu_-)\le\delta\le q_m(\mu_+).                       \tag{1}
$$
Indeed take any admissible phases along couplings increasing strictly from below to the positive first point. Every value is below $\delta$. Extract a graph limit at this $m$ for the left inequality. The right is the definition. These phases can differ.

Let $L_a(\beta)=\beta^{17/36}/\log^a(2\sqrt\beta)$ for a common sufficiently large fixed log power in [RE71](rate71.md) and [GX71 (1), §3](gibbs71.md). On the latter's finite-list magnetic inputs,
$$
 \frac{m}{L_a(\beta_{\rm ph})}\longrightarrow\infty,\qquad
 \beta_{\rm ph}=o\!\left(m^{36/17}\log^{36a/17}m\right).                \tag{2}
$$
Thus [MW133 §1](window133.md) does not by itself rule out the proposed comparisons at this calibration. The exponent uses the magnetic argument alone. MP112 (3a) gives a stronger power on the separate MW47 and MA56 chart inputs.

**Proof.** Suppose $m\le C L_a(\beta_{\rm ph})$ on a subsequence with $C$ fixed. Work on $\mu_-$ there. We need a fixed numerical margin at the prescribed $\xi,\delta$, beyond merely detecting a nonzero magnetic return. Take RL111's product bump $a_0(t-1/2)b_0(x)$ and put $b=\partial_3^{32}b_0$. Use a fixed dyadic midpoint quadrature in $t\in[0,1]$ of mesh $h$, nodes $t_j$, weights $w_j=h a_0(t_j-1/2)$. Discard zero weights. For each remaining plane take
$$
 M_{m,j}=\sum_x m^{-1} b(x/m)\sqrt\beta\,
              \operatorname{Ad}_{P_{j,x}}\operatorname{Im}U_{12}(mt_j,x),
 \qquad f_m=\operatorname{sinc}\left|\sum_j w_j M_{m,j}\right|.
$$
Nodes are integral in lattice units eventually. Use paths from one root in the support subbox with coordinatewise monotone continuations, for instance the lower corner and coordinate runs. This gives one bounded real invariant reading on the allowed unit box. All components within one sinc use the same frame. For products prepend a deterministic connector to each root, preserving each norm. Apply the gate and the prescribed shift average to this reading as in CQ111 §2.

In the Gaussian limit of [MF70 (2), §3](field70.md), the covariance in one color of the unshifted magnetic row $M(t)$ is $c(|t-u|)$, where
$$
 c(v)=\int e^{-v|p|}(p_1^2+p_2^2)|\widehat b(p)|^2
                         \frac{d^3p}{2|p|(2\pi)^3}.
$$
Since $0\le c(0)-c(v)\le C v$, the three-color sum $\sum w_j M(t_j)$ differs in second norm by $O(\sqrt h)$ from the time integral with weight $a_0$. Use the increment bound and smoothness of $a_0$ on each interval. The same bound holds after every translation and time reflection. That integral is precisely RL111's continuum packet, by $\widehat b=(ip_3)^{32}\widehat b_0$ in the tangential covariance. The sinc of a norm is one-Lipschitz by sphere averaging. Thus even the doubly shifted product expectations differ by $O(\sqrt h)$, uniformly. RL111 gives smoothed difference at least $d_1/2>4\delta$ in the limit. Choose $h$ **once** so the quadrature difference exceeds $3\delta$.

GX71 applies to this fixed finite list at each delay, including both translated packets. MF70 §3 allows translated positions tending to prescribed points. Equivalently sample each smoothing displacement by a uniform point in a fixed cube rounded to the prescribed discrete uniform law, then use bounded convergence. The ungated difference therefore tends to the quadrature value. The lost probability in each shifted gate is $O(m^4e^{-\beta/2})=o(1)$ by [MA53 §3](match53.md) and the supposed scale. This contradicts (1). The log power is chosen once for all fixed factors $C$, as in GX71. The second conclusion follows by the polynomial upper in MP112. No growing-list limit, optimizer, coupling monotonicity or continuity of a selected phase in $\beta$ was used.

**Periodic variant.** The same conclusion holds for $\beta_{\rm per}$ using the finite-torus plane comparison. One can work at trial couplings $L_a(\beta)=m/C$ on the increasing large-$\beta$ branch for each fixed $C>0$. These satisfy $\log\beta/\log m\to36/17$, so $\lambda^{79/100}\le m$ for $\lambda=\sqrt\beta$. Choose the common power $a$ strictly above the fixed exponent in PS71 (1), so the trial with any fixed $C$ satisfies its upper endpoint. Use [PC71 (2), §4](plane71.md) and [PS71 (2)](phase71.md) with the finite parallel-plane extension in GX71 §3. In that extension all the direct and path derivative counts in PS71 §1 add over the finitely many rows. The Green sum is logarithmic on each. Use the ordinary monotone grid, no electric source and no join. The rest of PS71 uses only those bounds and the phase of modulus one. At fixed enlargement the period $s=m^{12}$ admits the whole lift. The annulus error vanishes on sending the enlargement to infinity after refinement. Use [S11.2](stokes11.md) for the gates. For each fixed $k$, the first two moments of the $k^3$ block mean in MP112 §3 use at most four packets per term. In the Gaussian limit their cross entries vanish at large spatial separation by the integrable tangential majorant of MF70 §3 and Fourier decay. Hence the limiting variance of that block mean tends to zero as $k\to\infty$. Tile each image by the blocks and use the second-norm triangle inequality as in MP112, with leftover fraction $O(k/\lfloor s/(64m)\rfloor)$. The full periodic mean exceeds $2\delta$ by a fixed margin and its variance tends to zero. Consequently $E_P\Phi(Y)\to1$ at the trials. Continuity of the finite supremum puts the first crossing no later than each trial. Eventual monotonicity of $L_a$ and divergence of $\beta_{\rm per}$ give (2) for this crossing as well. These arguments give no Gaussian comparison at either selected coupling.

## 2. Any jump obstructs the finite seed

This section and the next require no magnetic limit. Use [HD54 §3](hard54.md), [PE55 (1)](period55.md) and [PV109 (1), (3a)–(5)](phase109.md). Write $A(b,t)$ for the log partition integral minus $b^3t$ times the infinite-volume log pressure per site. For even $b,t\ge8$,
$$
 G_b(t)\le A(b,t)\le G_b(t)+14(t/b)G_b(b/2).
$$
The variation distance on the strict half-cell interior between the periodic law and **each** stationary Gibbs restriction is at most $\sqrt{1-e^{-A(b,t)}}$.

At a fixed coupling a single seed $G_{2M}(M)\le\log(45/44)$, $M\ge1024$, forces uniqueness among all stationary Gibbs laws. Indeed with $c_*=\log44-3.775>0$, HD54 gives
$$
                 G_{2n}(n)\le e^{-3.775-c_* n/M}\qquad(n\ge M).       \tag{3}
$$
Use $A(2n,2n)\le15G_{2n}(n)$ and take $n\to\infty$ on each fixed cylinder. In particular if **any** admissible phase at $\beta_{\rm ph}$ has $q_m\ne\delta$, (1) forces
$$
           G_{2M}(M)>\log(45/44)\qquad\text{for every }M\ge1024 .       \tag{4}
$$
This holds even for arbitrarily small nonzero differences at a cutoff. Along such cutoffs [DL133 (1), (5)](delay133.md) then gives $\max_{j<6} x_{j+1}/x_j^2\ge m^{31/693-o(1)}$. A successful seed at the phase point would force the exact value $\delta$. Equality alone gives no seed.

For a quantitative comparison let $\Delta>0$ be the spread of $q_m$ on two admissible phases at the same coupling. Use even $M\ge64m$ and $J=\lfloor M/(32m)\rfloor$. Choose a common $g=D(F)$ giving a mean difference at least $\Delta/2$, by approximating the larger supremum. In a half cell of $(2M)^3\times M$ let $U$ average $g$ at $J^3$ spatial placements. The two standard deviations are $\le C/J$ by PV109 (4). For square roots $v_i$ of the two phase densities relative to the torus interior and $z=\langle v_1,v_2\rangle$, Cauchy against $(U-\mu_i g)v_i$ gives $z\Delta/2\le 2C/J$. Each $v_i$ has inner product at least $e^{-A/2}$ with the unit constant by PV109 (3a)'s entropy bound. Thus $z\ge 2e^{-A}-1$ by splitting off that direction. Consequently
$$
        8G_{2M}(M)\ge\log 2-\log(1+C'/(J\Delta)).                    \tag{5}
$$
The use of two different phases does not require either to have positive weight in a prescribed mixture.

## 3. A test of the ordering, and a minimum separation

Return to $s=m^{12}$, $J=\lfloor s/(64m)\rfloor$. At $\beta_{\rm per}$ use any $\mu\in K_\beta$ with $q_m(\mu)\le r\delta$, $1\le r<2$. If $\beta_{\rm per}\le\beta_{\rm ph}$, such a phase exists with $r=1$ by the definition and (1). Take a near optimizer for CQ111 (5) with $E_P\Phi(Y)\ge1-\epsilon-\eta$, and put $c=\mu D(F)$. Put $x(y)=|y-c|/\delta$ and $B(y)=2x(y)+J x(y)^2$. Then
$$
 e^{-A(s,s)-C_\delta/J}\le E_P e^{-B(Y)}
    \le\epsilon+\eta+(r-1)+e^{-J/4}.
$$
For the lower bound apply PV109 (3) to $-B(U)/16$ with $U$ one spatial image average, using convexity of $B$ across the sixteen images and $\mu B(U)\le C_\delta/J$ by PV109 (4). For the upper, $\Phi(y)\le(r-1)+x(y)$. When $x\le1/2$ we have $e^{-2x}\le1-x$ by convexity and the endpoints, so $e^{-B(y)}\le1-\Phi(y)+(r-1)$. Otherwise $e^{-B(y)}\le e^{-J/4}$. Sending $\eta\downarrow0$ gives
$$
 \beta_{\rm per}\le\beta_{\rm ph}
 \quad\Longrightarrow\quad
 15G_s(s/2)\ge A(s,s)\ge\log(1/\epsilon)-O_{\delta,\epsilon}(J^{-1}). \tag{6}
$$
In particular this ordering precludes every seed with $1024\le M\le s/2$ at the periodic coupling for large $m$. With such a seed, (3) gives $A(s,s)\le15/44$, so even $r=3/2$ is impossible since $e^{-15/44}>1/2+\epsilon$.

In fact, given that seed at $\beta_{\rm per}$,
$$
      \log(\beta_{\rm per}/\beta_{\rm ph})\ge
                          c_\delta\,\max(m,M)^{-4} .                 \tag{7}
$$
Take a separate even cube of side $b=2\lceil C_\delta\max(m,M)\rceil$ in all directions, with $C_\delta$ large enough to contain the entire $D(F)$ strictly inside a half cell and make $A(b,b)\le(\delta/64)^2$ by (3). On this cube at $\beta$ between $\beta_{\rm per}/2$ and $\beta_{\rm per}$, the expected total action including $\beta$ is $O(b^4)$ by S11.2, since $b\ge\log\beta$ eventually by MP112. Thus the log partition function and every expectation of a reading bounded by two have derivative $O(b^4)$ in $\log\beta$, by differentiation and the covariance formula. The same Lipschitz bound per site holds for the infinite pressure by taking limits of even cubes. Hence $A(b,b)$ varies by at most $C b^4|\Delta\log\beta|$.

Decrease $\log\beta$ by $c/b^4$ with $c>0$ sufficiently small depending on $\delta$. At both ends $\sqrt A\le\delta/32$ and the change of the fixed periodic expectation is at most $\delta/8$. Take a reading giving phase mean above $3\delta/2$ at the starting coupling and hold it fixed. Each transfer between the torus and a stationary phase costs at most $4\sqrt A$ in expectation. At the decreased coupling every admissible phase therefore has mean above $\delta$. This proves (7) without any assumption on how the phases move. With a delayed seed $M\asymp m\log m$ the relative separation is at least of order $(m\log m)^{-4}$. No unconditional ordering, uniqueness or successful delayed comparison follows.

**Decision.** Check (1) against both sides of the admissible phase graph before inferring continuity of the chosen phase. A discrepancy already rules out the proposed seed mechanism at that cutoff. After (2), seek a heat upper on the longer scale. The scale separation does not give such an upper, an interacting match or a positive spectral edge.

[Finite checks](trajectory134.py) test the quadrature, phase spread and the threshold penalty, including a counterexample to omitting the linear penalty.
