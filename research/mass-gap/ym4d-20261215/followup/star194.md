# IS194. Integrating the negative Wilson curvature of a one-link defect

26 December 2026 UTC. Working estimate in the supplied four-dimensional pure isotropic SU(2) model. No empirical premise or choice of running. This addresses the integrated test left by [CS193 §3](curl193.md). A scalar test is fixed as a function on the entire configuration space. It may change with the cutoff, the volume, the wait and the transfer state.

## 1. The estimate

Use probability Haar, plaquette costs $h_p=1-\operatorname{ReTr}U_p/2$ and the product of unit round metrics. First use the ordinary periodic Wilson law of density proportional to $\exp(-\beta\sum_p h_p)$ with periods at least four. Equally, use the true stationary finite interval of [GD119 §3](singular119.md), **including time links**, with the true Perron function at both ends. In this case use as centers only links with six incident full-weight faces and no dependence of the endpoint factors on the link. In particular the temporal links and the interior spatial links are eligible. For a test of a shorter interval one can extend the stationary path by one bond each way to access all its links. Extension preserves the ordinary Dirichlet form on the test. It changes the integrated iterated form as discussed below.

For a center $e$ write the sum of the six half traces as $U_e\cdot S_e=s_e x_e$ in quaternion coordinates, $s_e=|S_e|\le6$. When $s_e=0$ set $x_e=1$. Write
$$
 d_e=s_e(1-x_e),\qquad
 j_e^2=s_e^2(1-x_e^2).
$$
These are the improvement available by optimizing this link alone and the squared norm of its unscaled action gradient. Fix
$$
 (3+\sqrt{41})/4<s_0<6 .
$$
For $L\ge L_0(s_0)$ mark the centers where
$$
 (s_e\ge s_0\ \text{and}\ \beta d_e\ge4L)
       \quad\text{or}\quad \beta j_e^2\ge48L.                    \tag{1}
$$
Let $\mathcal D$ be the union of their incident faces, with no multiplicities. There exist $0<\eta<1$ and $C<\infty$ depending only on $s_0$ such that for **every** smooth real $F$, $v=\nabla F$,
$$
 \boxed{\quad
 E\,\beta\sum_{p\in\mathcal D}[-\operatorname{Hess}h_p(v,v)]_+
 \le (1-\eta) E\|\operatorname{Hess}F\|_{\rm HS}^2
          + C\beta e^{-L}E|v|^2 .
 \quad}                                                         \tag{2}
$$
This is the scalar negative part evaluated on the same gradient, not the negative spectral part of each matrix. No volume factor occurs. One may take $L=2\log\beta$ for large $\beta$, absorbing the last term into a vanishing fraction of the product Ricci term. For fixed lower cutoffs on $d_e$ at $s_e\ge s_0$ or on $j_e^2$, take $L=c\beta$ with sufficiently small $c>0$. In particular this covers the actual *ready centers and successful caps* of CS193 for small enough tolerances. A spatial witness alone need not have its two temporal staples aligned.

## 2. Proof

Conditional on every other link the law of $U_e$ is $\mu\propto e^{\kappa x}$ times Haar with $\kappa=\beta s_e$, $x=x_e$. If $\kappa=0$ the center is never marked. For a scalar $u$, integrating the nonnegative square $|\nabla_e u+a\kappa u\nabla_e x|^2$ and using $\Delta x=-3x$, $|\nabla x|^2=1-x^2$ gives
$$
 \int|\nabla_e u|^2\,d\mu\ \ge\
 \int \kappa a\left[\left(\kappa(1-a)+a'/a\right)(1-x^2)-3x\right]u^2\,d\mu.       \tag{3}
$$
Choose $1/2<A<1$ and set
$$
 a(x)=\frac A{1+\exp(L-\kappa(1-x)/2)},\qquad \epsilon=1-A.
$$
Then $\kappa(1-a)+a'/a\ge\epsilon\kappa$. The bracket can be negative only for $x>0$, $\kappa(1-x)<3/\epsilon$, where $a\le A e^{3/(2\epsilon)-L}$. Thus the multiplier is everywhere at least $-C_A\beta e^{-L}$. If $\kappa(1-x)\ge4L$, then $a\ge A/(1+e^{-L})$. Here the bracket is at least $4\epsilon L(1+x)-3x\ge3$ for large $L$. Under the second test in (1) we still have $\kappa(1-x)\ge4L$ since $s_e(1+x)\le12$. Now $\kappa^2(1-x^2)\ge48\beta L$ so the full multiplier is at least $A(48\epsilon L-18)\beta/(1+e^{-L})$. This permits even small staples when the force is large.

Let $J_e$ consist of $e$ and the eighteen other links of the six faces. Put $u^2=\sum_{i\in J_e}|v_i|^2$. By metric compatibility and Cauchy,
$$
 |\nabla_e u|^2\le\sum_{i\in J_e}\|(\operatorname{Hess}F)_{ei}\|_{\rm HS}^2 .
$$
Use $(u^2+\varepsilon^2)^{1/2}$ and pass to zero to avoid the zero set. On summing the right sides each **ordered** Hessian block occurs at most once, and $\sum_e u_e^2\le19|v|^2$.

For the local negative cost, select the $k$ incident faces with negative scalar Hessian. If $k=0$ there is nothing to pay. For $k>0$ let $y=|v_e|$ and let $z$ be the Euclidean norm of all the other velocities in those $k$ faces. The diagonal Hessian on one link of a face is its half trace times the identity, and the mixed bilinear form has norm at most one by quaternion multiplication along unit geodesics, including reversals. The sum of the negatives of the $k$ central diagonal coefficients is at most $c_k=\min(k,s_e+6-k)$, by the six-face sum. Each group of three other links contributes at most the square of the sum of its velocity lengths. Distinct groups are disjoint. Hence the sum of the scalar negatives is bounded by
$$
 c_k y^2+2\sqrt{3k}\,yz+3z^2\le D(s_e)u^2,\qquad
 D(s)=\max_{1\le k\le6}
 \lambda_{\max}\begin{pmatrix}\min(k,s+6-k)&\sqrt{3k}\\\sqrt{3k}&3\end{pmatrix}.
$$
We have $D\le9$ and $D(s)<3s$ uniformly with a strict relative margin on $[s_0,6]$. For $k\le4$ use $k+3\le7$. For $k=5,6$ it suffices respectively that $(2s-1)(3s-3)>15$ and $2s(3s-3)>18$. This explains the cutoff. It is a sufficient constant.

Choose $A$ close enough to one, then $L_0$ large enough. On a marked center the multiplier in (3) dominates $\beta D(s_e)/(1-\eta)$ for some fixed $\eta>0$, by the two lower bounds. Apply (3) to $u_e$ conditionally and sum. Each face in $\mathcal D$ is counted at least once with a nonnegative cost. The Hessian block and incidence bounds prove (2). This proof also applies to smooth vector fields with their covariant derivative in place of the Hessian.

## 3. What remains after absorption

On an ordinary torus the integrated Bochner identity of [BG193](bochner193.md) now gives, for $\mathscr L$ the full weighted gradient generator,
$$
 E|\mathscr LF|^2\ \ge\
 \eta E\|\operatorname{Hess}F\|_{\rm HS}^2+
 (2-C\beta e^{-L})E|v|^2+
 \beta E\sum_{p\notin\mathcal D}\operatorname{Hess}h_p(v,v).       \tag{4}
$$
At large $\beta$ even a tiny relative overestimate of the last term can cost the desired $\beta/m^2$ rate. Better to keep the positive Hessian on the unmarked faces. For example [HC193 §1](curvature193.md) at $\theta=\beta^{-1/4}$ has a negative direction of size $\asymp\sqrt\beta$ after scaling the potential. Its constant field extends in time with trivial temporal links. Each spatial force is $O(\theta^3)$ by cancellation of opposite staples (the two conjugations by $e^{\pm\mathbf j\theta}$ cancel the linear term on $\mathbf i$, and conversely). All staples have size near six. Thus $\beta j_e^2=O(\beta\theta^6)$ and $\beta d_e$ is of that order or smaller. No center is marked there for large $\beta$. This pointwise example leaves the integrated sign open.

For the stationary test extended at each end, the potential Hessian on the active variables includes both extra temporal face layers. To recover the integrated **marginal** iterated form subtract
$$
 E\,\operatorname{Var}(\mathscr L_{\rm ext}F\mid\text{active links}).
$$
Indeed conditional expectation of the extended generator is the marginal generator by integration by parts against arbitrary active tests. The squared norms then differ by that variance. One cannot discard this subtraction. The alternative ordinary-torus obligation is a lower bound $c\beta/m^2$ times $E|v|^2$ for the full integrated form on all invariant tests for arbitrarily long periods at each fixed cutoff and spatial size, with $c>0$ uniform along a matched sequence. By spectral expansion and [GD119 (6)](singular119.md) that would discriminate the slowest transfer level after every wait. A bound on the iterated form of only the particular averaged predictions would not suffice.

[Finite diagnostics](star194.py) test the conditional identity, the incidence constants and the weak-force example. Same-lineage working derivation and critique only. No gap, continuum construction or vacuum conclusion.
