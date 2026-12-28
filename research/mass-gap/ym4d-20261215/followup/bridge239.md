# PB239. A strict improvement over the quadratic bridge threshold on Wilson rows

28 December 2026 UTC. Supplied four-dimensional pure isotropic SU(2) Wilson model, probability Haar, plaquette cost $\beta(1-\operatorname{Tr} U_p/2)$ once per face. No empirical or framework inputs. The correction below is unconditional. Its use to obtain a physical gap still needs a lower bound on growing bridges.

## 1. A test below the flat threshold

Let the spatial torus have even side $s\ge8$ and $\beta\ge4$. Take the true Perron-normalized transfer with both spatial half weights and integrated temporal links. Let $e^{-E}$ be its largest ratio off the vacuum, with $E=+\infty$ if the complement is killed. No symmetry selection beyond gauge invariance, overlap floor or restriction to bounded probes is imposed on this ratio.

Write $x_i$ for a spatial row of unit quaternions, $V(x)$ for its spatial action. With arbitrary fixed $x_0,x_{n+1}$, use the probability density on $n\ge1$ interior rows proportional to
$$
 \exp\left(-\sum_{i=1}^n V(x_i)-\frac\beta2\sum_{i=0}^n |x_i-x_{i+1}|^2\right).
$$
All norms sum over links without volume division. Set $w_i=i(n+1-i)$ for $1\le i\le n$, zero elsewhere, $S=\sum w_i$, $Q=\sum w_i^2$. Define $\gamma_n$ as the infimum over these pins and nonconstant smooth real $F$ of
$$
 \frac{\sum_i w_i E_{\rm pins}|\nabla_i F|^2}{\operatorname{Var}_{\rm pins}F}.
$$
These are round spatial-link derivatives, with no division by $\beta$. The pinned test includes noninvariant functions. Then
$$
 \boxed{\quad 4\beta\sinh^2(E/2)\ \ge\
 \frac{5}{(n+1)^2+1}\left(\gamma_n-2\beta+\frac1{25}\right).\quad} \tag{1}
$$
The gain $1/25$ is absolute. In particular with inverse spacing $m$, $\beta\asymp\log m$ and $n=\lfloor m/\sqrt\beta\rfloor$, it suffices to prove
$$
                  \gamma_n\ge 2\beta-1/50.                         \tag{2}
$$
It would give $\liminf m E\ge1/\sqrt{10}$, since $S/Q=5/((n+1)^2+1)$. Thus the squared norm of **each** centered signal over one physical unit would fall by a factor at most $e^{-2/\sqrt{10}+o(1)}$ after every prior wait. One can instead seek $\gamma_n\ge(2+c)\beta$ at $n\asymp m$. Neither estimate has been obtained. Apply the test uniformly on the relevant sides, e.g. all sufficiently large $s$ at each large cutoff for a spatial-first bound. For a joint sequence $s/m\to\infty$ it only concerns that sequence. A simple vacuum and physical edge in a limit require a total unselected strongly continuous match of the fixed-time Grams on that same limit. This does not construct or identify the fields.

## 2. A cost that cannot disappear in adjacent slices

Use the auxiliary **temporal-gauge** circle of length $L\ge 2n+3$, with the same density as above cyclically, including each row action once. It is the trace for the unprojected kernel
$$
 T(x,y)=e^{-V(x)/2-\beta|x-y|^2/2-V(y)/2}.
$$
It is not obtained by deleting a holonomy from an ordinary physical circle. Its stationary open limit is used below. On this circle let $A_i=\nabla_i^*\nabla_i$, $A=\sum A_i$, $D=\langle F,AF\rangle$, $U_i=\nabla_iF$ in ambient coordinates. For $i\ne j$ integration by parts first at $i$ and then at $j$ gives
$$
 \langle A_iF,A_jF\rangle=\|\nabla_j U_i\|^2
         -1_{\{i,j\ {\rm adjacent}\}}\,\beta E(U_i\cdot U_j).
$$
Indeed different row derivatives commute and the mixed Hessian of the negative log density is the indicated bilinear pairing. Write $B_z=\sum_i w_i A_{i+z}$ with cyclic translations. For distinct rows the coefficient of the cross term in the sum of squares is an autocorrelation of $w$, at most $Q$ by Cauchy. At lag one it is $Q-S$ by $2w_i-w_{i-1}-w_{i+1}=2$ on the support. Consequently
$$
 S\gamma_n D\le \sum_z\|B_z F\|^2\le Q\|AF\|^2+2\beta S D
 -S\sum_i\left[\beta\|U_i-U_{i+1}\|^2+2\|\nabla_{i+1}U_i\|^2\right].   \tag{3}
$$
For the lower use the conditional spectral inequality $B_z^2\ge\gamma_n B_z$ and integrate out the exterior. In particular the same $F$ is used at every location.

The final sum is at least $D/25$. Fix a link, put $x$ equal to its value at $i+1$ and let $u$ be the corresponding four-vector in $U_i$. Given all other variables, $x$ has density $p\propto e^{h\cdot x}$ on $S^3$ with $|h|\le6\beta$. The field $u$ may depend arbitrarily and smoothly on $x$. In conditional second norms let
$$
 a=\|u\|,\quad b=\|x\cdot u\|,\quad c=\|D_xu\|,\quad
 M=\|\,|u|\,|\nabla\log p|\,\|,\qquad d^2=\beta b^2+c^2.
$$
Use the round differential into the fixed ambient space. Integrating the divergence of $(x\cdot u)\Pi_x u$ against $p$, with $\Pi_x=I-xx^t$, gives
$$
 a^2\le 4b^2+ac+\sqrt3\,bc+b M,\qquad M^2\le18\beta a^2+2c M .
$$
In an orthonormal tangent frame $e_j$ the first divergence is
$|u|^2-4(x\cdot u)^2+x\cdot D_{\Pi_xu}u+(x\cdot u)\sum_j e_j\cdot D_{e_j}u$.
For the second inequality integrate the divergence of $|u|^2\nabla\log p$ and use $\Delta\log p=-3h\cdot x$. Thus $M\le\sqrt{18\beta}\,a+2c$ and
$$
 a^2\le\sqrt{19}\,ad+(4/\beta+2/\sqrt\beta)d^2 .
$$
This implies $d\ge a/5$ for $\beta\ge4$. The neighboring gradient component is perpendicular to $x$, so the $b^2$ term is paid by the squared difference in (3). The $c^2$ terms use only the diagonal link blocks of the mixed derivative, each once. This proves the assertion without conditioning on a small total row displacement.

Hence $A^2\ge (S/Q)(\gamma_n-2\beta+1/25) A$. At fixed size the smooth positive density and ellipticity on a connected compact product give the corresponding Poincaré inequality when the coefficient is positive. Passing $L\to\infty$ at fixed $s,\beta,n$ gives that inequality for every fixed smooth open-block function on the stationary temporal-gauge chain. Indeed $T$ is continuous, strictly positive and positive semidefinite by its Gaussian factorization. The normalized powers converge to the simple top projection, uniformly in the kernel after reserving one step at both ends. This gives convergence of both variance and energy on each fixed block.

## 3. From the auxiliary circle to the actual slowest ratio

The top unit vector $\psi$ of $T$ is gauge invariant by uniqueness. $T$ commutes with simultaneous spatial gauge transformations. Its restriction to the invariant subspace equals the time-link integrated transfer there, and their top eigenvalues agree. Hence a real centered unit physical eigenfunction $f$ in $\pi=\psi^2\,dx$ with ratio $r=e^{-E}>0$ is an eigenfunction of the unprojected stationary Markov chain too.

Here is a direct check of the cost in [TP212c §2](tensor212c.md). On a stationary bond $(X,Y)$ put $W=(X+Y)/2$, $Z=W+G/(2\sqrt\beta)$ with an independent standard ambient normal. Given $Z$, the ends are identically and independently distributed since the joint density factors into the two copies of $\psi(X)e^{-V(X)/2-\beta|Z-X|^2}$. Write $g(Z)=E[f(X)\mid Z]$, $u(W)=E[g(Z)\mid X,Y]$. Then
$$
 E g^2=r,\qquad E[u\mid X]=rf(X),\qquad
 E u^2\ge 2r^2/(1+r).
$$
Use conditional independence and project on $f(X)+f(Y)$ for the last inequality. Differentiating the Gaussian convolution and projecting on its first linear coordinates gives
$E|\partial_W u|^2\le4\beta E(g-u)^2\le4\beta r(1-r)/(1+r)$.
The finite-parameter eigenfunction is smooth and bounded by the kernel equation. For the sum of $b$ consecutive bond readings $u$, the energy is at most $b$ times this bound by the two half derivatives per row. Its variance divided by $b$ has lower limit at least
$2r^2/(1+r)+2\sum_{k\ge1}r^{k+1}=4r^2/(1-r^2)$
as $b\to\infty$, since the covariance at bond lag $k\ge1$ is $r^{k+1}$ by conditioning. The limiting quotient is at most $\beta(1-r)^2/r$. This proves (1). No comparison at a growing physical time was passed through the cutoff limit.

## 4. Tests and source of the method

For the flat scalar Gaussian chain of precision diagonal $2\beta\cosh t$ and off-diagonal $-\beta$, the weighted pinned gap is the lowest eigenvalue of $\beta\sqrt w\,(\Delta_D+2(\cosh t-1)I)\sqrt w$, with $\Delta_D$ the positive Dirichlet second difference. This follows by whitening and Gaussian Poincaré, attained on a linear function. At $t=0$ the finite bridge has lowest eigenvalue exactly $2\beta$, with strictly positive eigenvector $\sqrt w$. In units of $\beta$ the eigenvalues are $(j+1)(j+2)$, $0\le j<n$, by the similar map $p\mapsto \Delta_D(wp)$ on polynomial values. It preserves degree with these leading coefficients since $w$ vanishes at the two ends.

For $t>0$, testing the same vector gives an excess at most $2\beta(\cosh t-1)Q/S$. It is at least $c\beta\min(1,n^2t^2)$. Indeed if the unit trial has squared distance from the lowest line larger than a small constant the unperturbed excess already suffices by the second level. Otherwise the trial has a positive fraction of its mass on the middle half of the sites where $w_i\ge c n^2$, since the normalized $\sqrt w$ does. Use the central site for $n=1$. Thus at $n\asymp m$ the massive $t=c_0/m$, $c_0>0$, passes a fixed relative excess and $mt\to0$ fails it. The sphere correction in (1) would be false on this flat model. For Wilson itself, on the collapsing trajectory $\beta=m^3$, $s/m\sim(\log\beta)^A$, $A>0$, [UC237 §4](unequal237.md)'s energy inputs give $mE\to0$. Hence at $n\asymp m$ even the improved numerator in (1) is at most $o(\beta)$. That trajectory is outside the logarithmic tuning of (2).

Independent tensor powers do not amplify the quotient in (1). The pinned generator is a sum on independent factors, with lowest positive level the minimum of the individual ones by expansion in product eigenfunctions. The physical transfer is a product, with largest nonconstant ratio the maximum. Its $d$-fold normalization costs $\|T\|^d$ and each stationary draw uses $d$ independent paths. The $L$ translations in (3) cost the overlaps $Q,Q-S$ and are not $L$ independent samples. No sample bound uniform over the unknown minimizing functions follows.

Compared [KB190](critic190.md), [ML212c](martingale212c.md) and TP212c. Consulted Marius Lemm and David Xiang, [Theorem 2.2 and (3.5)](https://arxiv.org/pdf/2112.07756), and the full-text version of Hao Tan, Qimin Zhang and Yinsheng Liao, [§II, especially (1)–(3), Theorems 1–2 and the operator comparison](https://arxiv.org/pdf/2612.35848). Their box estimates concern finite-dimensional frustration-free nearest-neighbor projections. They separate equal, nearby and commuting pairs in the translated square. Here there is one translation direction and the generators are unbounded. The mixed derivative and the compact tangent constraint replace the projector comparison. Main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR searches for Wilson Knabe, parabolic bridge, weighted Poincare Wilson and Wilson bridge tangency returned no matching result. No novelty claim.

**Decision.** Test (2) on long bridges, including adversarial ends. The large-$L$ threshold in ML212c is unnecessary here but (2) requires uniform pins. Small bridges can fail on the actual law. Keep the signed test [CF238](uc238.md) and the unselected [WM238](match238.md) questions alive. [Finite checks](bridge239.py) cover the coefficients, a broken comparison and the controls. Same-family working argument, pending independent review. No construction, physical edge or general-group result is claimed.
