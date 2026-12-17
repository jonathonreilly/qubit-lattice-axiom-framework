# AN57. Which diffusion modes can carry a thermal assignment?

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-lead57 and critic57. Same-family exploration, without independent review, formal standing, empirical or framework premise. [EN57](enter57.md) · [CP57](critic57.md) · [EX56 §3](external56.md) · [PE56](period56.md).

## 1. A bound with no microscopic rate prefactor

On the pure isotropic four-dimensional Wilson SU(2) thermal torus use probability Haar, half trace, $\beta\ge2$, spatial side $n\ge4$, even period $M\ge8$. Let $Y$ be the full spatial row at zero. More generally take the complete segment of even length $l$ from 0 to $l$, including all internal temporal links. Let $X_i$ be the pair of spatial rows at $-i,l+i$, $1\le i\le N\le(M-l)/2$, keeping a coincident row just once. Use $N\ge2$. Take $J_i=I(Y;X_i)$. For the full-row choice $l=0,N=M/2$,
$$
 \log\operatorname{Tr}(T/\|T\|)^M\le J_N.
$$
For two smaller records inside $Y$ and the complementary closed segment from $l+N$ to $M-N$, their information is at most $J_N$ by separation. Thus [SS57](sharp57.md) and EN57 apply to the genuine integrated assignment. The parity of $l$ matters for the proof.

At $t>0$ make one observation $D=tY+\sqrt t G$ in real quaternion coordinates with independent standard Gaussian noise. On the **entire thermal torus** at each fixed $D=d$ let $L$ be the nonnegative weighted Laplacian for the resulting law, unit three-sphere metric on each link. Its negative log density up to constants is the original action minus $d\cdot Y$, since $|Y|^2$ is fixed. Define
$$
 F_i=E[Y\mid D,X_i]-E[Y\mid D],\quad
 k=\frac{\gamma}{\gamma+\sqrt{28}\,\beta},\quad
 \cosh h(\cosh h-1)=k/2,\quad \gamma,h>0.
$$
For $1\le s<N$ use
$$
 w_i=\sinh((i-s)h),\qquad
 U=\sum_{i=s+1}^N\frac{w_i-w_{i-1}}{w_N}F_i,\qquad
 B_{s,N}=\frac12\int_0^\infty E\|\mathbf1_{(0,\gamma)}(L) U\|^2dt .
$$
The expectation integrates the conditional squared norm then the actual label law. The projection acts componentwise in the path variable. We obtain
$$
 \boxed{\displaystyle J_N\le
 \frac{\cosh h+1}{2\cosh h}\frac{J_s}{\sinh^2((N-s)h)}+2B_{s,N}.}     \tag{1}
$$
In particular $J_1\le B$ for a row and $J_1\le2B$ for a positive length segment by EN57 (3). There is **no** factor $\beta/\gamma$ on this initial area. Arbitrarily small diffusion eigenvalues are allowed if their integrated projection is small. The latter bound is open.

## 2. Derivation

Use $v_i=E[|F_i|^2\mid D=d]$ and $d_i=v_i-v_{i+1}$, setting $F_{N+1}=0$. By successive separation, $E[F_i\mid D,X_j]=F_j$ for $i\le j$. Hence the successive differences are orthogonal and all $d_i\ge0$. The Gaussian information identity of PE56 §1 gives $J_i=\frac12\int_0^\infty E v_i\,dt$. Indeed apply that argument to $I(D;X_i)$ and let $t$ increase. The normalized observation $D/t$ converges to $Y$ in probability. Data processing and lower semicontinuity of relative entropy give equality in the limit. For a direct proof of the lower bound test with the bounded continuous log density ratio of $(Y,X_i)$ versus its product, extended continuously to the ambient Euclidean space on the first argument. Integrating its exponential under the product converges to one. All these statements precede any cutoff limit.

Put even spatial rows and **all time links** in block A and odd spatial rows in block B. Let $H$ sum the two orthogonal projections subtracting conditional means when one block is updated. As in CP57 (2),
$$
 H\ge L/(L+\sqrt{28}\,\beta).
$$
Indeed a mixed derivative along an odd spatial link and another link on a common plaquette costs at most $\beta$ by quaternion multiplication. The cross matrix to even spatial links has absolute row and column degree two, the one to temporal links row degree four and column degree six. Their horizontal concatenation has norm at most $\beta\sqrt{4+24}$ by Cauchy. All added observation fields are unary. Thus the two-block integration by parts of CP57 §1 applies on the compact product, including at the periodic seam. Optimizing its (2) in the centered second argument gives this operator comparison. No gauge mode has been discarded.

For $A=w_N U$ the squared norm at this label is $\sum_{i=s+1}^N w_i^2d_i$. Within a parity update each $X_i$ changed by that update uses disjoint conditionally independent components. In block A these components are the even rows with their two sets of incident temporal links, and in block B they are odd rows. The fields preserve the factorization. Predict each changed $F_i$ by $(F_{i-1}+F_{i+1})/2$ using only unchanged rows. Variances add and the squared errors of these predictors are $(d_{i-1}+d_i)/4$. With $c_i=w_i-w_{i-1}$,
$$
 \langle A,HA\rangle\le \sum_{i=s+1}^N c_i^2(d_{i-1}+d_i)/4
 \le \tfrac k2\|A\|^2+\tfrac12\sinh^2 h\,v_s .
$$
Indeed $(c_i^2+c_{i+1}^2)/4=\cosh h(\cosh h-1)w_i^2+\sinh^2 h/2$ with nonnegative missing terms at either end. On the other hand the operator comparison gives a lower $k(\|A\|^2-\|\mathbf1_{(0,\gamma)}(L)A\|^2)$. Use $\|A\|^2\ge w_N^2 v_N$, divide and integrate to get (1). This also proves finiteness by the convex average and $J_1<\infty$.

## 3. Discrimination and next test

In (1) replace the spectral projection by $e\,e^{-L/\gamma}$ in the quadratic form for a sufficient upper. This is a stationary diffusion correlation at one auxiliary time, at the **same** $d$. Draw the two endpoints from one conditional transition and sample the indices independently with the displayed convex weights. Use fresh conditional draws of $Y$ given each endpoint's selected rows and a separate fresh conditional draw given $d$ alone for each subtraction. This estimates the covariance integrand without reusing posterior noise. It assumes exact diffusion transitions. Each product of differences is bounded by four times the number of observed links. At a finite precision cutoff $T_0$, the omitted part of $B_{s,N}$ is at most $I(Y;X_s\mid D_{T_0})$ by Jensen and data processing, at most $24\beta$ times the number of observed links divided by $T_0+4$ by the single-row replacement proof of PE56 (1). The latter uses only the six incidences and independence in the Haar proposal with unary tilts, hence also applies to the segment. No affordable exact transition algorithm follows.

Take $M=2mj,n=2M,l=0,s=1,N=mj$, $aj\le D_0$, $m/\log(2+\beta j)\to\infty$, $j\to\infty$. Set $h=\alpha/j$ with $\alpha>0$ and solve for $\gamma\asymp\beta/j^2$. The first term of (1) is at most $e^{-2\alpha m+o(m)}$. If $B_{1,N}\le e^{-2\alpha m+o(m)}$ then the full excited heat obeys this same bound. Under [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md), volume first at fixed coupling and only then matched refinement on one total strongly continuous system give a simple vacuum and norm factor $e^{-\tau\alpha/D_0}$ for any physical increment $\tau>0$, also after arbitrary waits. This implication needs the open projection estimate and nontrivial matching. At bounded $aM$ the initial area can dominate. Try (1) successively with increasing lengths before applying the fixed-duration test.

A collapsing bit with $M g\to0$ forces $J_N\ge\log2-o(1)$ even if its stationary mass vanishes. A frequency $1/n$ oscillator has $J_N\ge-\log(1-e^{-1/2})$ on this shape. Thus any such comparison obeying (1) with negligible first term must retain a nonvanishing low part. For a Gaussian oscillator with stiffness $\beta$ and lattice frequency $g$, the circle precision is $\beta(2\cosh g-2)$ at the lowest Fourier mode, while the observation adds a nonnegative diagonal. Parity cross norm is $2\beta$. Thus for $g=c/j$ with sufficiently large fixed $c$ the chosen projection vanishes, whereas for $g=1/n$ the preceding heat comparison obstructs its vanishing. The Gaussian prior uses the usual additional quadratic observation term. These are comparison systems only.

[Finite checks](annulus57.py) · [output](ANNULUS57.txt). The signed Hessian comparison and hyperbolic weights cost no per-layer volume. They give no bound on the remaining low part at large coupling.
