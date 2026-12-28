# LF236. A local divergence for the full signed Wilson term

28 December 2026 UTC. Use the model, conventions and [HH234](horizontal234.md) sequences of [FL236](lift236.md). In particular $N/\log\beta\to\infty$, $\beta\asymp\log m$, $W=\|v\|^2\asymp D$, $L=\nabla v$ and $Z=\nabla^2 h[v,v]$. Here $D$ is the scalar update energy. All statements use [SB235](bianchi235.md)'s actual four-dimensional face field $h$, derivative $J$ and operator $\mathcal A$.

For every fixed $K>0$ the original resolvent satisfies
$$
 \boxed{\quad
 \mathcal R_m(1)=
      W^{-1} E\operatorname{div}\big(J^*p_n(\mathcal B)Z\big)
                      +O_K(\beta^{-K}). \quad}                         \tag{1}
$$
The polynomial has degree at most $n-1$ with $n=O_K(\sqrt\beta\log\beta)$. In each output the coefficients, all differentiated coefficients and the slots of $v,L$ used on the right lie within lattice distance
$$
 O_K\big(\sqrt\beta (\log\beta)^{5/4}\big)                            \tag{2}
$$
when each side is at least a sufficiently large multiple of $(\log\beta)^{1/4}$. The bound is $O_K(\sqrt\beta (\log\beta)^2)$ on arbitrary growing aspect ratios. This concerns the matrix stencil. The velocity as a function of the field can depend on distant links. No averages over the full lattice enter the coefficients.

## 1. Blocks and deterministic bound

Use the product of the vertex intervals, with cyclic coordinates on tori. In a pinned cube keep the original free links and include one frozen vertex layer on each side to contain all incident faces. Complete pure pin faces inside this enlarged box as in SB235. Their action is constant, and all derivatives use only free links. Count all vertices so included in $N$. When using a torus larger than the pinned box, use this ordinary rectangular box for the pin calculation. The pins are arbitrary. All side lengths tend to infinity and no comparison between different lengths is needed.

Given a target number of sites $V_0\to\infty$ with $V_0\le N$, take the smallest integer $R$ such that
$$
 V_R=\prod_{\nu=1}^4\min(R,\ell_\nu)\ge V_0
$$
where $\ell_\nu$ are the four lengths. Thus $V_R\le16V_0$ eventually, $R\le\lceil V_0\rceil$, and $R=\lceil V_0^{1/4}\rceil$ when every length permits it. Use the full coordinate if shorter than $R$, otherwise partition into intervals of lengths $R$ to $2R$, absorbing the last remainder. The product blocks $B$ have
$V_0\le |B|\le 16V_R$ sites. Distances between blocks use maximum distance of interval indices, cyclic on tori. Include a face, with all its corner and quaternion coordinates, in the block of its positive-coordinate base. This also assigns faces crossing block boundaries.

In each block take interior targets $I_B$, at least $c_* V_0$ free links with disjoint incident stars and one selected free opposite link as in FL236 §1. Each target star, including all face bases, lies strictly inside its block and in the free region. Indeed discard a fixed number of layers at boundaries and take a fixed spaced grid, retaining a fixed fraction since each interval length tends to infinity. The count may be made the same $L_0=\lfloor c_* V_0\rfloor$ in all blocks by using a smaller $c_*$. Put
$$
 t_B=|h_B|^2/|B|,\quad
 u_B=\sum_{i\in I_B}|(\nabla V)_i|^2/|B|,\qquad
 \mathcal B=\mathcal A+\bigoplus_B
           \alpha_B(t_B I-h_B h_B^*/|B|).                           \tag{3}
$$
Use either the adaptive $\alpha_B=\beta/(1+\beta t_B)$ or a deterministic common $0<\alpha_B=\alpha\le1$. Both are smooth with $\alpha_B t_B\le24$, and the adaptive choice gives at most one. Pointwise $0\le\mathcal B\le 88 I$ and $\mathcal B h=JJ^*h$. Moreover
$$
 \langle Y,\mathcal B Y\rangle
        \ \ge\ \sum_B \frac{\alpha_B u_B}{72}|Y_B|^2.              \tag{4}
$$
Indeed write $Y_B=b_B h_B+y_B$ with $y_B\perp h_B$, ignoring blocks with $h_B=0$ where $u_B=0$. In $I_B$ all rows of $J^*$ use only that block. Thus $u_B\le24 t_B$ and
$$
 u_B|Y_B|^2\le
 2t_B|(J^*Y)_{I_B}|^2+72t_B|y_B|^2.
$$
Multiply by $\alpha_B$, sum, and use disjointness and $\mathcal A\ge JJ^*$. This argument uses no face matching across artificial block boundaries.

## 2. The local exceptional set

Call a block bad when $u_B<c_0/\beta$ for a sufficiently small absolute $c_0>0$. Let $\mathcal E_i(d)$ denote the event that any block within block distance $d$ of the base of link $i$ is bad. Then for all $d\ge0$,
$$
 E\sum_i 1_{\mathcal E_i(d)} |v_i|^2
        \le C\big((1+d)^4 e^{-c' V_0}+m^{-1/2}\big) D.             \tag{5}
$$
To prove this, assign one block $B(i)$ arbitrarily in advance to every output link. For the whole Hodge band through $\beta$, FL236 (5) and the force masks in its §1 give [CF234 (3)](field234.md) for each assigned sum of $L_0$ masks. Disjointness is only required within the list. The event $u_{B(i)}<c_0/\beta$ forces at least half the masks to equal one, by $|B|\le256V_0$ and choosing $c_0$ small. Apply CF234 §2 with the spatial weights $\exp(-\operatorname{dist}(i,j))$ and this anchor-dependent list. In detail the weighted gradient cost is bounded by $C\beta(1+r^2L_0/\eta^2)M(r)$ there, using bounded cofacial ratios of the weights. The strip bound on the weighted sections therefore gives $M(r)\le C e^{C\eta rL_0}$ for $0\le r\le\eta$. Taking $r=\eta$ small fixed gives the exponentially small mass in (5) for a single assignment. Sum over at most $(2d+1)^4$ assignments by enumerating each neighborhood with repetitions as needed. Finally use the deterministic weights $q_i\le1$ and [CF234 §3](field234.md)'s bound $O(m^{-1/2})D$ for the squared mass above the band, just once after the union.

## 3. The polynomial and the error

Use adaptive $\alpha_B$ first. Fix $T\in[0,24]$ and set
$$
 a=\frac{c_0}{72(1+\beta T)},\qquad x(s)=\frac{2s-128-a}{128-a},
 \qquad r_n(s)=\frac{T_n(x(s))}{T_n(x(0))},\qquad
 p_n(s)=\frac{1-r_n(s)}s
$$
using Chebyshev polynomials of the first kind. The quotient defining $p_n$ is a polynomial. Let $\mathcal T_m(d,T)$ denote
$$
 W^{-1}E\sum_i |v_i|^2
    1_{\{\exists B\ {\rm within\ block\ distance}\ d\ {\rm of}\ i:\ t_B>T\}}.
$$
For a sufficiently large fixed $C_0$ and $d=C_0(n+1)$, we have
$$
 \frac\beta W E\big|\langle h,r_n(\mathcal B) Z\rangle\big|
  \le C\beta\sqrt{V_0}(1+n)^2\left[
    e^{-c n/\sqrt{1+\beta T}}+
    (1+n)^4 e^{-c' V_0}+m^{-1/2}+\mathcal T_m(d,T)\right].         \tag{6}
$$

Indeed $|r_n|\le1$ on $[0,128]$, and on $[a,128]$ it is at most $2e^{-c n\sqrt a}$ by the hyperbolic cosine formula. Apply the polynomial to $h$ at a face with incident free link $i$. Every path of degree at most $n$ in the matrix entries stays in the displayed neighborhood of $i$. This follows from bounded range for $\mathcal A$ and the block diagonal addition. Consequently the result is exactly the same with $\mathcal B$ compressed to the face coordinates of that union of blocks and $h$ restricted there. This is the principal submatrix of the actual matrix at the given field. In particular keep all entries on its diagonal, the original link dependence and the original pin values. No new gauge law, dropped face cost or derivative of a boundary condition is involved. This compression argument also works when the neighborhood winds around a short torus direction.

The compressed operator has spectrum in $[0,128]$. By (4) the spectrum is in $[a,128]$ if the neighborhood is free of both exceptional events. The restricted $h$ has norm at most $C\sqrt{V_0}(1+n)^2$ by counting its blocks. Apply the two polynomial bounds, then $|Z_{p,c}|\le C\sum_{i\in p}|v_i|^2$, bounded incidence and (5) to obtain (6). The same argument for common deterministic $\alpha$ gives (6) with first exponential $e^{-c n\sqrt{\alpha/\beta}}$ and without the last term, by setting $a=c_0\alpha/(72\beta)$.

Take $T=24$, $V_0=C_K\log(2+\beta)$ and $n=\lceil C_K\sqrt\beta\log(2+\beta)\rceil$. Increasing $C_K$ makes (6) at most $O_K(\beta^{-K})$, including on the original resolvent. Wilson integration by parts gives (1) since
$$
 \beta E\langle h,(1-r_n(\mathcal B)) Z\rangle
                  =E\operatorname{div}(J^*p_n(\mathcal B)Z).
$$
This is exact at each finite size. One may approximate $v$ in first Sobolev norm by smooth fields there. All derivatives of the coefficients including the adaptive $\alpha_B$ are retained. Coefficients in the divergence depend on links in the same visited blocks enlarged by a fixed lattice radius because the entries and their derivatives have that support. Thus the distance is $O((1+n)R)$, yielding (2) and the general bound.

For $T=O(1/\beta)$, $n=C_K\log(2+\beta)$ rounded up would suffice for the first exponential. The last term in (6) would need to be $O_K(\beta^{-K-1}/(\sqrt{V_0}(1+n)^2))$ for this method to give the same accuracy. The qualitative fixed-neighborhood flatness in [GF233 §2](green233.md) gives no such rate here.

## 4. Where the derivative enters

Write $Q=J^*p_n(\mathcal B)$, $\mathcal C=Q\nabla^2h$ and
$$
 T_{\rm div}=\operatorname{div}\mathcal C,\qquad
 \Phi(v)_{kj}=\langle e_j,\mathcal C[v,e_k]\rangle .
$$
The divergence in $T_{\rm div}$ acts on the coefficients only, tracing the derivative against the vector output. Use tangent orthonormal frames and $L_{kj}=\langle e_k,\nabla_{e_j} v\rangle$. Combining (1) with [RG233 (3)](resolvent233.md) gives
$$
 \|L+\Phi(v)\|^2 +2W+\beta\|Jv\|^2+
         E\,T_{\rm div}[v,v]-\|\Phi(v)\|^2=o(W).                 \tag{7}
$$
In fact differentiating the velocity slots in $\mathcal C[v,v]$ contributes exactly $2\langle L,\Phi(v)\rangle$ after expectation. All corrections in (7) have the indicated local matrix support.

A pointwise positive lower for the terms left after dropping the square in (7) fails even with horizontal velocities. Use equal-length growing four-tori at physical sizes, the polynomial above with $T=24$, identity links and the constant velocity with one unit imaginary color in direction 1 only. Here $Jv=0$ and $Z=0$. Thus no derivative of $Q$ contributes. In the flat Fourier calculation [SC235 (6)](signed235.md) use the coefficient derivative only, with the parallel derivative of the velocity set to zero. Writing $d(k)=8-2\sum\cos k_\nu$, $u=|1-e^{ik_1}|^2$, the resulting coefficient is
$$
 \frac{T_{\rm div}[v,v]}{|v|^2}
     =-4\operatorname{av}_k (d+2u)p_n(d)
     =-6\operatorname{av}_k (1-r_n(d))\longrightarrow -6.          \tag{8}
$$
Indeed $\mathcal B$ agrees at identity with $\mathcal A$ and $Q$ is the curl adjoint times $p_n(d)$ on imaginary faces. At the lower corner SC235 gives $dZ=2A^2 R$ when the velocity slots are parallel, with $\operatorname{Tr}A^2=-2$, $\operatorname{Re}\operatorname{Tr} RT^*=d-u+3u$ in that notation. The other corners give the same traced coefficient by reflection. Permutation symmetry gives the second equality including the zero mode. The frequency fraction at $d<a$ is $o(1)$ by the product grid count, and above $a$ the polynomial residual is uniformly small. Thus after division by $|v|^2$ the remaining pointwise form is at most $-4+o(1)$.

This test persists on configurations where the velocity is realizable as a gradient at the point. At each finite size perturb the constant direction 1 links along their velocity color and the direction 2 links along a perpendicular color, using arbitrarily small angles whose winding holonomies are noncentral. The two holonomies force the stabilizer to be central. The velocity remains horizontal since it commutes with its own links. The normal tube argument of [FK235](kernel235.md) realizes it at the point, and continuity allows the perturbation small enough for the negative bound to persist. This example can lie in the exceptional force region. It supplies no counterexample for an actual Hodge band or a Wilson expectation.

**Decision.** Test (7) on the retained fields of (5), keeping the derivative slots. A fixed positive surplus over zero there after accounting for discarded terms would contradict the small-deficit alternative. No such surplus or all-wait physical transfer loss is proved. The unselected vacuum, total match and group generality remain open. Reused the searches and inputs of FL236, SB235 and SC235. [Finite controls](local236.py). Same-family working argument only.
