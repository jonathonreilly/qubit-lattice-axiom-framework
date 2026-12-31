# UB318. A common unital polynomial map and relative Wilson tests

31 December 2026 UTC. Working argument on [LC317](critic317.md), [PC317](positive317.md) and the ordinary geometry of [PS317](score317.md), with [finite controls](unital318.py). We remove the cap on the positive score and the additive error in the odd Gram residual. The comparison applies even when the tested probability is exponentially small. It gives no physical lower on that probability.

## 1. Completing the local map

Use four-dimensional pure SU(2) Wilson weight with probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face. Fix $k$ levels of PC317 at a single link. Write $A$ for the entire positive sub-Markov operation there, $p=e^{-c_0\beta}$ as in LC317, $d=1-A1$, and $H$ for exact conditional filling off the tangential boundary of the cube of radius $r_k+3$. Given that boundary and every exterior link, write $\nu_x$ for the conditional law of the filled variables $u$, where $x$ lists the boundary quaternion coordinates. Use $A^*$ in this fiber. By PC317 (2)–(3), iterating the integrated deficit in this same fiber,
$$
     0\le d\le1,\qquad A^*1\le1,\qquad Hd\le(3p)^k .
$$
Indeed each smaller conditioning can be averaged under the larger Gibbs conditional. The last bound is uniform in the boundary, although $d$ itself can be large.

Extend the face polynomials of the action involving filled links to all $x\in[-1,1]^D$, using conjugation for a reversed quaternion. The dimension $D$ depends only on $k$. Retain the same normalized exponential density on the genuine interior groups for every extended $x$. This is just a family of coefficient measures. The unscaled action $S(u,x)$ summed over incident faces has a uniform bound $L_k$ on the absolute partial derivatives in $x$, by compactness. For all such $x,y$,
$$
        d\nu_y/d\nu_x\le \exp(2\beta L_k\|y-x\|_1).
$$
The factor two pays for the normalizer as well.

Independently in the $D$ coordinates take $Y_i=2B_i/n-1$, $B_i\sim\mathrm{Bin}(n,(1+x_i)/2)$. Define the Markov operation
$$
       W_0f(u,x,\eta)=E_Y\int f(v,x,\eta)\,\nu_Y(dv)
$$
with the actual boundary $x$ and exterior $\eta$ kept in the reading. Its weights are products of the binomial probabilities. Each weight is a polynomial of degree at most $n$ per coordinate, nonnegative on the cube, and all weights sum to one. For any real $t$, $\log E e^{t(Y_i-x_i)}\le t^2/(2n)$. The second derivative is a sum of $n$ tilted variances of summands in intervals of length $2/n$, and the value and derivative at zero vanish. Taking the sum over all choices of signs gives, in order of nonnegative kernels,
$$
 W_0\le 2^D\exp(2D\beta^2 L_k^2/n) H \le e^{c_0\beta/2}H .
$$
Take $n=\lceil C_k\beta\rceil$ with $C_k>8D L_k^2/c_0$ and $\beta$ sufficiently large for this fixed $k$. Average the conjugates of $W_0$ over Haar changes of gauge at all local vertices to obtain $W$. The exact kernel $H$ commutes with these changes, so the same order holds. On each boundary link gauge changes are linear in its four coordinates and preserve total degree per link. They preserve Haar on the integrated links. The unchanged exterior and boundary arguments of $f$ still carry their original values after conjugation.

Put
$$
    U=A+M_d W,\qquad M_d f=df.
$$
Then
$$
 \boxed{\quad U1=1,\qquad 0\le U^*1\le1+\gamma,\qquad
              \gamma=e^{c_0\beta/2}(3p)^k .\quad}                       \tag{1}
$$
Indeed, for any nonnegative $f$, $\nu_x(d Wf)\le e^{c_0\beta/2}\nu_x(d)\nu_x(f)$. This only needs domination for the added operation. Replacing $A$ outright by the Bernstein operation would lose the small factor.

**Degree.** As in LC317 §4, allow old polynomial factors with arbitrary coefficients in the remaining unresolved links. In $W_0$ integrate the entire interior against one of finitely many coefficient measures at fixed grid points. Each surviving old outside polynomial factor keeps its degree and the weight adds at most $4n$ per boundary link. After gauge averaging one can expand the rotated weights in the same finite polynomial space and integrate the rotated coefficient measures. No polynomial assumption on a density in the new link variables is needed. In $M_d W$, $d$ is the polynomial obtained from the constant by PC317, with per-link degree $O_k(\beta)$. Thus this term eliminates at least the unresolved variables eliminated by $A$, adds only $O_k(\beta)$ degree and is confined to the fixed larger cube. Bounded readings suffice for the formulas. For integrable ones use truncation, (1), and closedness of the final finite-dimensional polynomial space at fixed cutoff.

## 2. Composite map and matching

Fix $a,D_0,M>0$, $\beta\ge a\log m$. Compose these operations on at most $C m^{D_0}$ distinct links, using an order common to corresponding records. Take
$a c_0(k-1/2)>2M+D_0+1$. Each old variable meets only $O_k(1)$ supports. The resulting $V$ is positive and unital and removes all unresolved dependence if the original reading uses only those links. It has degree at most $C'\beta$ per link and fixed lattice width, independent of $m$. In any enclosing Wilson filling $\mu$ holding an arbitrary exterior, (1) gives
$$
       \mu V\le(1+\epsilon)\mu,\qquad
       (1+\gamma)^{C m^{D_0}}\le1+\epsilon,\qquad \epsilon=m^{-2M}     \tag{2}
$$
for large $m$. This follows by composing the column inequalities, with every local operation integrating inside the enclosing region. In the cube application one may first condition off the tangential surface as in PC317 §2, and then update just its links. In the four-window application take the central links directly. Choose the window half width $w>r_k+4$ and embed all local cubes. The paired and crossed window laws have densities equal to the same product of internal weights multiplied by different connector functions of the end rows alone. Every required interior conditional is therefore the Wilson specification. The same is true after tilting by any integrable nonnegative function of the end rows, with positive total mass.

For $1\le t\le\infty$ and conjugate $t'$ the raw bounds are
$$
 \|Vf\|_t\le(1+\epsilon)^{1/t}\|f\|_t,\qquad
 |\mu(g(Vf-f))|\le(2\epsilon)^{1/t'}\|g\|_{t'}\|f\|_t                \tag{3}
$$
for any exterior $g$ and any Wilson DLR law. Apply Jensen and (2). In each exterior fiber the density of the pushed probability minus one has absolute value at most one, mean zero and first absolute moment at most $2\epsilon$. Apply Hölder inside the fiber and then outside. For bounded readings in $[-1,1]$ the map preserves that interval, and replacing $N$ such readings in disjoint enlarged boxes costs at most $2N\epsilon\,\mu|g|$ against a common exterior mark, by telescoping. Treat overlapping words as whole readings.

On the stationary buffered matching inputs of LC317 §5, exterior invariants and separated predictions cost at most $\sqrt{2\epsilon}\|f\|_2$ in second norm. For a box strictly in positive time after enlargement, (3) with the reflected error gives
$$
       \|[Vf]-[f]\|^2\le
       \sqrt{2\epsilon}\,(1+\sqrt{1+\epsilon})\|f\|_2^2.
$$
The same bound applies after Hilbert projection, including centering. At each fixed matching stage sum the column bounds in squares before taking a square root for the operator error. Take stationary time, spatial limit at fixed cutoff, then the indicated positive-delay Gram limits, before increasing the stage. This retains the fixed-stage comparisons of [FM311](match311.md) under their premises. Neither an identification with a prescribed total interacting field algebra nor division by a vanishing survivor norm follows.

**Why the column allowance matters.** At a fixed positive finite coupling and finite periodic spatial side at least five, no fixed finite-dimensional window span can reproduce the conditional means of every bounded invariant central row reading $f$ for *all* exterior fillings by one representative per $f$. Fix bounding rows $x,y$ at distances $j$ on either side strictly outside the window. Under this bridge the central mean is the kernel of $T^j M_f T^j$ divided by $T^{2j}(x,y)$, for the full Wilson transfer with both spatial half weights and integrated time links. If these means had a common finite-dimensional representation, multiply through by the denominator and integrate $y$ against the positive Perron vector $\psi$. The range of $f\mapsto T^j(f\psi)$ would be finite dimensional.

In fact $T$ is injective on the invariant space. Its positive spatial half factors preserve invariants. Integrating the temporal links inserts gauge averaging on one row of the product convolution with kernel proportional to $\exp(\beta\sum_e x_e\cdot y_e)$, by a Haar change of spatial variables. On invariants that averaging acts as identity. Expanding the exponential in coordinate monomials gives a sum of squared polynomial moments with strictly positive coefficients, converging by the bounded finite product domain. Vanishing forces all moments to vanish, hence the function vanishes by polynomial density. The powers of a single plaquette trace are linearly independent, and multiplication by $\psi>0$ is injective. This proves the contradiction. Exact second-norm contraction in all such fibers together with unitality would force exact means by testing $1+t f$ for both signs near zero. The restriction does not address a specified single law, for which [PC317 (6)](positive317.md) gives exact completion.

## 3. A single matrix geometric mean measures the affinity

Take two independent ordinary circles of even period $b$ on the same periodic spatial cube of side $s$. Assume $s$ grows at most polynomially in $m$, is large enough to embed the local cubes and $b>4w$. Keep the four windows of [PS317 §1](score317.md) at the midpoint. Write $P$ for their law, $Q=P^\tau$ for the exchange of the second windows, $P_0,Q_0$ for the corresponding central rows, using the same letters for densities. Write $\mathcal A(P,Q)=\int\sqrt{PQ}$, $A_w=\mathcal A(P,Q)$ and
$$
          A_0=\mathcal A(P_0,Q_0)=Z_{2b}/Z_b^2,
          \qquad Z_j=\operatorname{Tr}(T/\|T\|)^j.
$$
Use the entire real span of gauge-invariant polynomials of degree at most $C'\beta$ per link on the four windows. Take $C'$ and $w$ sufficient for (2) on $12s^3$ central links. Choose the same local operations and within-window order on exchanged records. The disjoint operations commute between windows, so $V$ commutes with $\tau$ on joint readings.

Use any basis modulo null functions. Let $G_P,G_Q$ be its two raw second-moment matrices. Only one law is required since $G_Q$ uses the exchanged basis. For a polynomial $h$ with coefficient column $c_h$ put
$$
 \mathcal C(h)=\max_{X=X^\top}
 \left\{c_h^\top Xc_h\ \middle|\
       \begin{pmatrix}G_P&X\\ X&G_Q\end{pmatrix}\succeq0\right\}.
$$
Then
$$
       \boxed{\qquad A_w\le\mathcal C(1)\le(1+\epsilon)A_0 .\qquad}    \tag{4}
$$
There is no pointwise constraint on any polynomial and no independent repetition of the two circles. A feasible symmetric block is enough for a lower certificate. The comparison uses the entire polynomial span, including all mixed terms and directions of arbitrarily small nonzero norm.

Symmetry of $X$ is essential. If the bottom left block could be $X^\top$ with unrestricted $X$, the choice $X=G_P c_1 c_1^\top G_Q$ would always give value one. Both constant norms are one, so $|v^\top X z|\le\sqrt{v^\top G_Pv}\sqrt{z^\top G_Qz}$ by Cauchy, exactly the required block inequality. This relaxed test would pass even with a collapsing level.

**Matrix identity.** Write $D=G_P$, $E=G_Q$, both positive definite by full support on the same records. Then
$$
 \begin{aligned}
 \mathcal C(h)
 &=c_h^\top D^{1/2}(D^{-1/2}ED^{-1/2})^{1/2}D^{1/2}c_h\\
 &=\frac1\pi\int_0^\infty
     \min_F\left(E_P F^2+t E_Q(h-F)^2\right)\frac{dt}{t^{3/2}} .
 \end{aligned}                                                       \tag{5}
$$
Here $F$ ranges over the full span. Indeed, putting $Y=D^{-1/2}XD^{-1/2}$ and $B=D^{-1/2}ED^{-1/2}$, the Schur complement is $Y^2\preceq B$. This implies $Y\preceq\sqrt B$, since a positive eigenvalue $\lambda$ of $Y-\sqrt B$ with eigenvector $v$ would give $\|Yv\|^2=\|(\sqrt B+\lambda I)v\|^2>\|\sqrt Bv\|^2$. Equality is feasible. In the coordinates scaled by $D^{1/2}$, diagonalizing $B$ gives minimum coefficient $tz/(1+tz)$ at each eigenvalue $z>0$. Its integral against $dt/(\pi t^{3/2})$ is $\sqrt z$ by substituting $\sqrt{tz}$. The same block optimization works with redundant lists after quotienting, since block positivity forces the off-diagonal block to annihilate the common null space.

**Proof of (4).** The pointwise minimum in (5) allowing all functions is $h^2 t P Q/(P+tQ)$, hence $\mathcal C(h)\ge\int h^2\sqrt{PQ}$. For the upper with $h=1$ take the central optimum $f_t=tQ_0/(P_0+tQ_0)$ and $F=V f_t$. Positivity and unitality give $F^2\le V(f_t^2)$ and $(1-F)^2\le V((1-f_t)^2)$. Use (2) on each law and then integrate. This proves (4) including arbitrarily small $A_0$. The optimizers are used to prove a bound on the matrix. Their evaluation is unnecessary in the block test.

**An exact upper without overshoot.** Keep the original sub-Markov operation $V_-$ of PC317 on the same central links, increasing $k$ if needed so its integrated deficit is at most $\epsilon$ uniformly with the end rows held. Let $h=V_-1$ in the same span. Then
$$
              (1-\epsilon)^2 A_w\le\mathcal C(h)\le A_0.              \tag{6}
$$
Use $F=V_-f_t$, $h-F=V_-(1-f_t)$ and the exact column inequality. Jensen uses unused mass at zero. For the lower use the probability with density $\sqrt{PQ}/A_w$. Its internal specification is the same since both densities have the common product of internal weights and the remaining factors use only end rows. PC317 (3) on each interior cube and the product bound there give mean of $h$ at least $1-\epsilon$ in this law. Jensen gives the lower. This variant requires coefficients of the known polynomial $h$.

**Relation to the odd Gram and positive score.** Choose even and odd bases orthonormal for $(P+Q)/2$. In this basis
$$
       G_P=I+S,\quad G_Q=I-S,\qquad
       S=\begin{pmatrix}0&B_1\\B_1^\top&0\end{pmatrix}.
$$
Write $e$ for the coordinates of one in the even part. Then
$$
 \mathcal C(1)=e^\top\sqrt{I-B_1B_1^\top}\,e,\qquad
       1-J=e^\top(I-B_1 B_1^\top)e,\qquad
       1-J\le \mathcal C(1)\le\sqrt{1-J}.
$$
Indeed the two matrices commute, and $B_1^\top e$ is the odd mean vector in [PS317 §4](score317.md). The inequalities follow on the spectrum in $[0,1]$ by scalar comparison and Cauchy. With $\mathcal H(P,Q)=\int 2PQ/(P+Q)$, the argument of (5) at $t=1$ gives
$$
        A_w^2\le\mathcal H(P,Q)\le 1-J
              \le(1+\epsilon)\mathcal H(P_0,Q_0)\le(1+\epsilon) A_0.
$$
The factor two comes from restricting $F$ to $(1+\text{odd})/2$, allowed by averaging $F$ with $1-F^\tau$. A simpler sufficient lower on $\mathcal C(1)$ is $1-(J+J_2)/2$, where $J_2=\|B_1B_1^\top e\|^2$. Use $\sqrt{1-x}\ge(1-x)(1+x/2)$ for $0\le x\le1$, by squaring. On a two-point exchange with probabilities $(1\pm\sqrt{.30})/2$ and all functions, $J=.30$ and $J_2=.09$, so this lower exceeds $.80$ even though $1-J=.70$. This shows a strict improvement in the comparison class.

For the positive score one may drop both caps $K,K^{-1}$ in PS317. The infimum of $E_P H$ over positive polynomials in the same span with $H H^\tau\ge1$ lies between $A_w$ and $(1+\epsilon)A_0$. Use arithmetic-geometric mean for the lower, and $H=V\sqrt{Q_0/P_0}$ for the upper. The central ratio is positive and bounded at each fixed finite cutoff. Unitality and Cauchy preserve the product constraint, with no uniform cap or uniform sampling guarantee.

## 4. Physical reading and controls

Write $D(b)=-\log A_0(b)$ at the same spatial side and coupling. From [CW318 (1)](window318.md), for $u=b/2-2w$ and integer $1\le r<u-w$,
$$
 D(b)-\log(1+\epsilon)\le -\log\mathcal C(1)
         \le (1+8w/r) D(b-6w-2r).                                  \tag{7}
$$
For (6) omit the subtracted term on the left and add $-2\log(1-\epsilon)$ on the right. At $b/m\to B>0$, $r=\lfloor\sqrt b\rfloor$ changes the time by $o(m)$. This does not by itself control the earlier purity. At the logarithmic period of [GA30.5](activation30.md), $\log Z_b\le D(b)\le2\log Z_b$ since $1\le Z_{2b}\le Z_b$. Thus a lower on $\mathcal C(1)$ or $\mathcal C(h)$ of $\exp(-L^{\delta+o(1)})$ supplies the logarithmic heat premise for $0\le\delta<1$ within the volume regime here. The matching, totality and vacuum qualifications there remain.

At $s=2b$ a symmetric feasible $X$ attaining $c_1^\top X c_1\ge .79(1+\epsilon)$ or $c_h^\top X c_h\ge .79$ respectively suffices on [SD311](drift311.md) and [UD311](unique311.md). This gives their full all-wait contraction and stationary uniqueness conclusions conditionally. A hidden two-state sector with ratio $e^{-1/m^2}$ gives $A_0\to1/2$ at the physical period regardless of how fast either stationary mass vanishes. With ratio $e^{-1/m}$ its $A_0$ instead tends to $(1+e^{-2B})/(1+e^{-B})^2$, approaching one at large $B$. Under (7) both limits are recovered by the matrix. On these discrete controls identity replacement and all functions suffice. The six massless oscillators of PS317 have $A_0=\tanh(\pi/2)^6<.61$. For their compact coordinates, bounded central $f_t$ can be approximated by product Bernstein polynomials at each fixed $t$ in both second norms, by the interior convergence argument there. The minimum in (5) is at most $\min(1,t)$, integrable with the indicated weight, so the central matrix tends to that failing affinity. No identification with Wilson oscillators is used. The early-lag Wilson failure in PS317 (3) also persists via the same upper in (4) at those lags, with their own central affinity.

**Sources and checks.** Etienne de Klerk and Monique Laurent, [§1.3 (16), (19)–(20)](https://homepages.cwi.nl/~monique/files/hypercube_approx_paper_ML5.pdf#page=6), use the tensor Bernstein basis for polynomial optimization on the cube. The binomial theorem gives its positive weights and unit sum here. We need the separate density estimate in §1 for a changing family. Xiao-Li Meng and Wing Hung Wong, [Theorem 1 (3.2)–(3.4)](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/NormConstants/MengWongStatSin1996.pdf#page=6), optimize a leading independent-sampling relative error for two densities with overlap and both asymptotic sampling fractions positive. Their Cauchy factors use the sum of the fraction-weighted densities and its reciprocal, giving the harmonic integral at equal fractions. We use the exact quadratic minimum for every weight and make no sampling approximation.

Hamza Fawzi and James Saunderson, [2020 corrigendum §1 (1)–(2)](https://www.damtp.cam.ac.uk/user/hf323/corrigendum_lieb.pdf), correct the converse in [the earlier Lemma 4](https://api.repository.cam.ac.uk/server/api/core/bitstreams/d3a00d27-3a92-4c02-9590-a28af40ac0db/content#page=15) for positive definite input matrices and a Hermitian test matrix. The block condition implies the geometric-mean upper and attains it. An arbitrary smaller matrix can fail the block condition. For example $D=E=I$ and $X=-2I$ fail it. The optimization in (5) uses only the proved directions.

Main and open PR searches for Wilson harmonic overlap affinity, Wilson geometric mean Gram, Wilson matrix square root affinity and Pusz Woronowicz found no matching proof in the displayed results. The geometric mean search also returned the unrelated records consolidation PR 10124. The runner checks a nonconstant normalized boundary law, a rare failure, the common column price, the matrix mean against a direct affinity, and a missing odd direction. These are finite controls, with no independent verification claimed.

**Decision.** Seek a feasible symmetric block on the entire span with a lower at the indicated scale. A proof using a reduced list alone could miss a direction that decreases (5). The physical Wilson lower, the nontrivial interacting total match and unconditional vacuum simplicity remain open.
