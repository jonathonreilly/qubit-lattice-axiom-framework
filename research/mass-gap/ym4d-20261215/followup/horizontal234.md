# HH234. A forced horizontal derivative in the slow Wilson field

28 December 2026 UTC. Use the supplied isotropic pure SU(2) law, probability Haar, product of unit quaternion spheres, $V=\sum_p(1-\operatorname{Tr}U_p/2)$ and density proportional to $e^{-\beta V}$. Keep [RG233 (3)](resolvent233.md)'s arbitrary pinned interior windows or growing tori, $\beta\asymp\log m$, update band through $A_0/m^2$ for fixed $A_0>0$, interior share $X\ge cD>0$ and small deficit $F=o(X)$. Keep [GF233](green233.md)'s $G,C,K,L,v,W,d,I$, with $a=\nabla u/(6\sqrt\beta)$, $K=\nabla a$, $v=qa$, $L=qK=\nabla v$ and $W=\|v\|^2=X/6+o(D)$. Write $B=\operatorname{Hess}V$. Then
$$
 \boxed{\ \|\nabla v\|^2\ge(24I-2-o(1))W,\qquad
              E B[v,v]\le-(4I-o(1))X/\beta .\ }                      \tag{1}
$$
Here $I=\int(8-2\sum_{\nu=1}^4\cos k_\nu)^{-1}\,dk/(2\pi)^4>23/150$ as in GF233. The additional cost $(12I-3/2)W$ over GF233 comes from the derivative with both slots perpendicular to the infinitesimal gauges at flat fields. Its vanishing there is incompatible with the differentiated diffusion equation. No assumption on the sign of $B$ or on the inverse of the covariant Laplacian is made.

## 1. Differentiate before taking the limit

Normalize $D=1$. Work on any subsequence on which $\|L\|=O(1)$, which suffices for the liminf since $W$ stays between two positive constants. Write $A$ for the positive scalar diffusion generator and $\mathcal H=\nabla^*\nabla+2+\beta B$ for the weighted Hodge operator on one-forms. All differential adjoints include the Wilson weight. By RG233 (5) with $b=\beta/\sqrt m$,
$$
 Q(a)=\langle a,\mathcal H a\rangle=\|Au\|^2/(36\beta)=O(b),\qquad
 \|a\|=O(1),\qquad \|K\|=O(\sqrt\beta).
$$
The last inequality uses $\|B\|_{\rm op}\le24$. Truncate $u$ to $A\le1$ for this proof, retaining the notation. By $\mathcal H\nabla=\nabla A$ the omitted gradient in $a$ has squared norm and Hodge form $O(b)$, hence squared derivative norm $O((1+\beta)b)=o(1)$. Also $\|\nabla\mathcal H a\|^2\le(1+24\beta)Q(a)$ after truncation. This gives smooth invariant functions at each size. The fixed-radius transport and weighted flatness estimates of GF233 §2 survive by second-norm approximation. In particular
$$
                 E\sum_i |\nabla_i V|^2 |v_i|^2=o(1)                 \tag{2}
$$
since each force has norm bounded by the sum of the six incident face chords. We return to the original field in (1).

Put $J(y)=\nabla_y B$. In weighted second norm over all matrix entries the differentiated equation is
$$
 \beta^{-1}\nabla^*\nabla L+B L+L B+J(v)=o_{2}(1).                  \tag{3}
$$
Here is the commutation argument with the volume dependence made explicit. In a normal orthonormal frame differentiate $\mathcal H a$ in slot $j$. Commuting that derivative through the unweighted negative trace of two derivatives gives the negative trace on $K$ and contractions of the curvature tensor with $K$. Indeed the two interchanges commute the derivative first across the outer derivative on $\nabla a$, then across the inner one on $a$, and $\nabla\mathrm{Rm}=0$. The trace includes the input-slot Ricci contraction. These terms have total second norm at most $C\|K\|$ since each Ricci block is $2I$ and each nonzero Riemann block lies in a single three-dimensional factor. The derivative of $2a$ costs $2\|K\|$. In the drift $\beta\nabla_{\nabla V}a$ the derivative on the direction gives $\beta K B$, and switching the two derivatives gives the drift on $K$ and $\beta\mathrm{Rm}(e_j,\nabla V)a$. Differentiating $\beta B a$ gives $\beta B K$ and $\beta(\nabla_j B)a$. Replacing the latter unscaled tensor by $J(a)$ costs a curvature contraction with $\nabla V$ and $a$ by interchanging two derivatives on $\nabla V$ using symmetry of its Hessian. Both curvature errors after multiplying by $q$ on the output and dividing by $\beta$ are $o_2(1)$ by (2). The weighted rough Laplacian commutes with the deterministic product weights. Finally
$$
 \|[q,B]K\|\le C\delta\|K\|,\quad
 \|qJ(a)-J(v)\|\le C\delta\|a\|,\quad
 \|J(v)\|\le C\|v\|,
$$
where $\delta=O(m^{-1/2})$ allows all cofacial pairs. Every derivative of one face cost involved here is bounded and reads only that face, with bounded incidence. This proves (3) without any norm bound on the total force.

Pairing (3) with $L$ yields $\|\nabla L\|=O(\sqrt\beta)$. For every fixed finite-range matrix $\Phi$ linear in nearby $v$ with smooth bounded local coefficients of bounded first derivative and uniformly bounded multiplicities, $\|\Phi\|+\|\nabla\Phi\|=O_\Phi(1)$ by the bound on $L$. Therefore
$$
 \langle L,B\Phi+\Phi B\rangle=-\langle J(v),\Phi\rangle+o_\Phi(1).
                                                                    \tag{4}
$$
This is a weak equation. Discarding the rough term in (3) in second norm has not been justified.

## 2. The horizontal symbol

At flat identity links and constant velocities $z_\nu$ the infinite-lattice Fourier symbols are
$$
 G_\nu=1-e^{ik_\nu},\qquad d=G^*G,\qquad H=1-GG^*/d,\qquad B=dH .
$$
Scalar matrices here act identically on the three colors. The last identity follows by taking the squared linear curl in the second variation of the face cost. Write $C_z r=r\times z$. To evaluate $J$ use the gauge path with generators $r_x=-\sum x_\nu z_\nu$. This gives link velocity $z_\nu$ at identity. Parallel comparison of the pushed-forward link frames has infinitesimal generator
$$
  (\Omega Y)_{x,\nu}=\big(2\sum_\mu x_\mu C_{z_\mu}+ C_{z_\nu}\big)Y_{x,\nu}.
$$
Indeed the change of the left velocity is the adjoint at the source, while projecting the derivative of $Y U$ on the sphere adds $Y\times z_\nu$. The potential is gauge invariant and this action is isometric, so $J(z)=[\Omega,B]$. This local computation uses no periodic gauge with nonperiodic generators. The position commutator gives $i\partial_k B$ with the displayed symbols. The commutator of the direction-diagonal term with $B$ vanishes between two $H$ factors. Hence with $S=2i\sum_\nu\sin k_\nu C_{z_\nu}$,
$$
 H J(z) H = 4i\sum_\nu\sin k_\nu C_{z_\nu} H =2SH,\qquad
 M_h=-H J(z)H/(2d)=-S H/d.                                        \tag{5}
$$
All identities with $1/d$ are almost everywhere in the normalized Fourier integral.

## 3. Extracting the cost at fixed radius

Use $p_N$ and $P=G p_N(G^*G)G^*$ of GF233 on the actual field, with $0\le P\le1$. For the same fixed $N$ set
$$
 R_N=B\,p_N(B)^2,\qquad
 \Phi=-R_N J(v) R_N/4,\qquad T=B\Phi+\Phi B .
$$
These are polynomials of fixed range and satisfy the requirements of (4) for $\Phi$. No bound on $p_N(B)$ uniform in $N$ is needed. With $r=d\,p_N(d)=1-(1-d/16)^N$, at flat constant velocities $T=r^4 M_h$ and $PT=TP=0$. On the actual field,
$$
             \|(1-P)T(1-P)-T\|=o_N(1).
$$
Indeed the squared norm is a fixed-range sum quadratic in $v$ with smooth gauge-equivariant matrix constructions. As in GF233 §2, transport any second velocity to the first base, preserving orientation, at cost $o_N(1)$ by the fixed-displacement square estimate. On a tree trivialization of the fixed neighborhood every loop error costs at most a fixed multiple of the surrounding face chords. Weighted flatness and Cauchy give $o_N(1)$ after summation. This also evaluates $\langle J(v),\Phi\rangle$ and $\|T\|^2$. The support is interior by a distance tending to infinity. We never freeze transports against an uncontrolled $L$.

The square left over in GF233 (3) satisfies
$$
 \begin{aligned}
 \|\sqrt{1-P}\,L\sqrt{1-P}\|^2
 &\ge \|(1-P)L(1-P)\|^2\\
 &\ge 2\langle L,T\rangle-\|T\|^2+o_N(1)\\
 &= -2\langle J(v),\Phi\rangle-\|T\|^2+o_N(1).
 \end{aligned}                                                       \tag{6}
$$
The last line equals the sum over bases, with expectation, of the normalized integral of $(2r^4-r^8)|M_h|_{\rm F}^2$ at $z_\nu=v_{x,\nu}$, up to $o_N(1)$. Take the sequence liminf first. The integral is a scalar multiple of $\sum_\nu |z_\nu|^2$ by parity and permutation, dominated by $C\sum|z_\nu|^2/d$. As $N\to\infty$ its coefficient tends to
$$
  24\int \sin^2 k_1/d^2\,\frac{dk}{(2\pi)^4}
        =12I-3/2 ,
$$
using the three direction dimensions of $H$, $\|C_z\|_{\rm F}^2=2|z|^2$ and GF233 §2. Add GF233 (4)'s $12I-1/2$. This proves the first bound in (1), including after removing the truncation. Apply RG233 (3) on the **original** resolvent to get the second.

## 4. What a stronger estimate must see

The relaxed local constraints now saturate together. For $C_\nu=(1+e^{ik_\nu})C_{z_\nu}$ take
$$
                 M=(CG^*+GC^*-S\,1)/d .                              \tag{7}
$$
Here $S$ acts on each direction and $G^*C=C^*G=S$. Thus $MG=C$, $M=M^*$ and $HMH=M_h$. Moreover $J(z)G=-BC$ by differentiating the zero action of $B$ on each gauge along the flat gauge path, since $\nabla_z G=C$. Together with (5) this gives $BM+MB+J(z)=0$. The norm cost is exactly the sum just computed, with square integrability at zero. This is a relaxed kernel, without a claim of a finite-size Wilson gradient realizing it.

**Decision.** The zero horizontal block in GF233 (5) is excluded for finite limiting cost. Further local linear constraints of the same two kinds cannot raise (1). Test whether the signed term can attain $-24I W/\beta$ on an actual regular flat family with transverse Wilson fluctuations. A fixed lower surplus on the RG233 sequence would exclude its small-deficit alternative. Keep [GV233 (6)](gauge233.md) for other deficits. Both scalar controls in RG233 §5 lack this color commutator. The lighter one still defeats the fixed-interval return after all waits. A uniform physical loss, unique unselected vacuum and nonzero total match remain open.

[Finite controls](horizontal234.py) test the flat face derivative, both slots and the failed zero horizontal block. Same-family derivation and adversarial reading only. Reused the searches and premises of RG233 and GF233. Searches of main de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PRs for Wilson horizontal Hessian returned no hits. A targeted literature search on Wilson lattice Hessian, Witten Laplacian and diffusion Hessian estimates gave no further input. [The recovery record](reading228.md) and the active part both retain CR59 and MA59.
