# SW186i. A signed test at every late period, without a logarithmic wait for the two weights

23 December 2026 UTC. OpenAI Codex. Working proof using the stated short-slab estimates of [JM173i](adapt173i.md), [PE173i](edge173i.md) as extended by [FS181i](score181i.md) and [TR181i](thin181i.md). This part does **not** use the short-period limits of BF, AR, SF or GP. It concerns the actual two predictions and the measured force in [WM185i §4](modes185i.md), including its ordered exact scan.

## 1. Result

Use the ordinary four-dimensional isotropic pure SU(2) Wilson torus with all temporal links, probability Haar and plaquette half trace. Use the scaled centered force vector $U$, quarter minus half prediction $V$, the per-coordinate norm $\|\cdot\|_*$ and $H_X$ of [GP186i](gauge186i.md). Thus $6\beta\|V\|_*^2=j(0)$. Fix $1/2<\xi<1/2+25/849$, for example $9/17$, and take
$$
  \sqrt\beta\le J\le\beta^\xi\quad\text{dyadic},\quad
  n=4R,\quad s\ \text{even},\qquad \min(s,n)\ge64J
$$
at sufficiently large $\beta$. Let $B$ be either the loss $I-S^*S$ of **any fixed order** of the eight exact colours given $X$, or $A/48$ of BF, the loss for one uniform colour. Both have spectrum in $[0,1]$. Write $E_t=\mathbf1_{[0,t]}(B)$. All expectations include the ordinary pin law. For fixed positive constants $c,C,D$ independent of sizes and $\beta$,
$$
 \boxed{\quad
 \min\left\{\|E_{D/J^2}U\|_*^2,\ \|E_{D/J^2} V\|_*^2\right\}
        \ \ge\ c J^{-4}e^{-Cn/J}.
 \quad}                                                              \tag{1}
$$
In particular this removes the $J\log J$ wait of WM (3) for its exact scan and includes the positive weight of the **prediction difference**. Multiply the first bound by $3\beta$ for WM's convention. No assertion about the short diffusion scan.

There is a signed conclusion for the **whole** force once $n\ge D' J\log J$. With a probability density $\rho$ supported in $[d/J^2,D/J^2]$ for fixed $d>0$,
$$
 \boxed{\quad
 \left|\int\rho(t)\langle E_t H_X U,V\rangle_*\,dt-\|V\|_*^2\right|
       \ \le\ e^{-n/J}\|V\|_*^2 .
 \quad}                                                              \tag{2}
$$
Here $H_X$ can be removed by GP (1). In particular at **some** hard threshold in this interval the pairing is at least $(1-e^{-n/J})\|V\|_*^2$. The density depends on $n,J$ and fixed constants only. It is a truncated polynomial specified below. For the individual directions used to prove (1) a corresponding signed conclusion holds already at $n\ge64J$. They need not be gauge tangents or orthogonal to the gauge tangents. A signed statement averaged over thresholds is weaker than a pointwise statement at a prescribed cutoff.

## 2. Low spectral weight of a directional derivative

In one spatial box of [PE §§2–3](edge173i.md) take a starting motion $D_\alpha$ in the three root directions of JM. It depends only on $X$. Write
$$
       u=\sqrt\beta\, D_\alpha\cdot U,\qquad
       v=\sqrt\beta\, D_\alpha\cdot V .
$$
These are scalar random variables, with the dot summing all link and colour labels. Up to a common orientation, $u$ is the derivative of the forward log weight with its prediction given $X$ subtracted. The starting spatial half weight drops out. The two successive conditional predictions of $u$ differ by $v$. Consequently $\langle u,v\rangle=\|v\|_2^2$. Indeed the prediction at $2R$ of the one at $R$ is the former endpoint prediction by the Markov property at fixed $X$.

We use the following precise inputs from that earlier work.

* In each box there is a choice of $\alpha$ with
  $c_0 e^{-C_0 n/J}\le\|v\|_2^2\le C_0$. This is PE §3's bound on $A$ at $a=k=R$, $j=2R$, before summing the boxes, together with the upper there. The choice is deterministic. The starting directions satisfy $\beta |D_\alpha|^2\le C J$. At least $c s^3/J^3$ boxes with disjoint starting supports fit.
* The starting motion has a forward extension of any height $1\le l\le J$ in [JM (1)](adapt173i.md) with $L^2$ cost at most $C\sqrt{J/l}$ for the log derivative including divergence. Use [SW175i §1](split175i.md)'s two lengths, [FH173i §§1,5](four173i.md)'s capped choice with the smaller cap of TR, and [FS §§1,4](score181i.md), [TR §§1,4–5](thin181i.md) for the extended range. The starting direction has zero divergence, the extension does not move the top row, and the velocity is evaluated before differentiating. The same hypotheses give the preceding PE input. These are working estimates inherited from the lane.

The needed extra control is
$$
                 \|E_t u\|_2^2\le C(1+J\sqrt t),\qquad 0\le t\le1 .    \tag{3}
$$
A bound only on $\|u\|_2^2$ would cost $O(J)$ at the transition.

Write $s_l$ for the complete extended log derivative and $z_c$ for the part from moving just the free interior links of colour $c$, including their divergence. Then $P_c z_c=0$ by conditional Haar integration by parts. All fixed parameters in that integration are legitimate even if the velocity depends on other active links. The interior action derivative uses exactly the ordinary law, since the variable links meet only faces in the forward slab. With $C_X$ the centering given $X$,
$$
                u=C_X s_l-\sum_c z_c,\qquad
                \|z_c\|_2^2\le C J l .                              \tag{4}
$$
To verify the extra inequality let $w$ be the restricted scaled velocity. The score identity JM (2), applied just to this vector field on the full finite torus, bounds its squared score by
$$
       C E\left[\beta\sum_e |w_e|^2+
                  \|\partial_{\rm active} w\|_{\rm HS}^2\right].
$$
Indeed the frozen Hessian is bounded by $C\beta$ by bounded face incidence. The trace of the square uses only active rows and columns and is bounded by their squared Hilbert–Schmidt norm. The on-site commutator term is bounded by Cauchy. This use does not require any cancellation between different colours.

There are $O(J^3 l)$ output links. In units before the factor $\theta=\epsilon/J$, $\epsilon=\beta^{-1/2}$, speeds are bounded by a constant. Derivative rows in the active columns have length at most $C/\epsilon$. Here are the crude bounds to check this in the enlarged range. With $K=\lfloor\epsilon^{-1/8.49}\rfloor$, $L=K^2$, the original frame path derivative has row length bounded by $C R_0$, $R_0=\sqrt{J\log(2J)}$, from length and multiplicity in JM §4. Convex transported walks add $C L$ for a parallel output. For a transverse output the scaled faces are capped at $2\sqrt K$ with bounded differential of the cap. Its scalar stencil has absolute coefficient sum at most $CK$ with paths of length $O(K)$, as in TR §5. Before $\theta$ this speed is at most $C\epsilon K^{3/2}$, and the derivative row costs at most $C(K+\epsilon K^{3/2}(K+R_0))$ by the product rule, the differentiated face before capping costing $C/\epsilon$. All these bounds suffice since $R_0=O(K^{4.51})$. In uncorrected strips or smaller heights the original frame bound suffices. This proves (4) by multiplying the row count by $C\theta^2/\epsilon^2$. A determinant estimate for the **combined** motion alone would not justify splitting the scores.

By GP §3 or its elementary increment proof,
$\sum_c\|(I-P_c)f\|_2^2\le64\langle f,Bf\rangle$ for either choice of $B$. Pair (4) with a unit vector in the range of $E_t$. The result is bounded by $C(\sqrt{J/l}+\sqrt{tJl})$. Taking $l$ comparable to $\min(J,t^{-1/2})$ proves (3), including $t=0$ by $l=J$.

## 3. A nonnegative average of sharp cutoffs

For any polynomial $p$ of degree $k$ with $16k<R-1$ and $p(0)=1$,
$$
                  \langle p(B)u,v\rangle=\|v\|_2^2.                 \tag{5}
$$
The same holds for $U,V$ in the vector pairing. This is [SP185i §2](speed185i.md) at the actual pins. The forward force reads through time one only in free variables. Each colour action propagates at most one time step. Until contact with $R$ or $2R$, the active links on those rows are separate from the other active links and independent given the other colours. Thus the pairing is preserved for each power of $I-B$ through degree $k$. Dependence on $X$ is unrestricted.

Choose a large constant $M$, then a small constant $\delta>0$, and take
$$
   q=\lceil M n/J\rceil,\qquad m=\lfloor\delta J\rfloor,\qquad
   F_m(t)=\left(\frac{\sin(m\arcsin\sqrt t)}{m\sqrt t}\right)^2,
   \qquad w(t)=\big[m^2 t F_m(t)^2\big]^q .
$$
Use the continuous value at zero. $F_m$ is a polynomial of degree $m-1$ by the cosine multiple-angle formula. Normalize $w$ on $[0,1]$ to density $\rho_0$ and take $p(x)=\int_x^1\rho_0(t)\,dt$. Its degree is $(2m-1)q+1$. Taking for example $\delta=1/(1024(M+1))$ ensures (5) for all sufficiently large $J$. In particular
$$
       \int_0^1 \rho_0(t)\langle E_t u,v\rangle\,dt=\|v\|_2^2 .       \tag{6}
$$
This step retains signs before estimating either factor.

Put $z=m^2 t$. On $1\le z\le5/4$ the base of the $q$-th power is at least $1/4$ for large $m$ by uniform convergence to $\sin^4(\sqrt z)/z$. Everywhere the base is bounded by $\min(z,1/z)$ by the elementary multiple-angle bound and $|\sin|\le1$. Consequently outside $I=[1/(32m^2),32/m^2]$,
$$
       \int_{I^c}\rho_0(t)(1+J\sqrt t)^{1/2}dt\le C_\delta\,8^{-q}
                         \qquad(q\ge3).                              \tag{7}
$$
Indeed the normalizing integral in $z$ is at least $4^{-q-1}$. At small $z$ integrate $z^q$, and at large $z$ integrate $z^{-q}(1+z^{1/4})$ with $J/m\le2/\delta$. The constant grows at most polynomially in $1/\delta$.

Let $\rho$ be $\rho_0$ conditioned on $I$, contained in the interval of (2) by choosing $d,D$ depending only on $\delta$. By (3), (6), (7) the relative error for $\rho$ in the scalar version of (2) is at most
$$
                  C_\delta 8^{-q}(1+\|v\|_2^{-1}).
$$
For the selected direction in each box choose $M$ so large that this is bounded by $e^{-n/J}$ using the first input of §2 and $n/J\ge64$. This is the same choice in all boxes. For the full vector, $\|U\|_*\le C$ by the single-face moment in BF §2. The analogous bound uses $\|V\|_*^{-1}\le C J^2 e^{C n/J}$ by PE (1) at this split. Increasing $M$ and taking $n\ge D' J\log J$ proves (2). All these choices are independent of the side.

For each selected direction take one threshold in $I$ with pairing at least $(1-e^{-n/J})\|v\|_2^2$. By Cauchy, (3) and the scalar bounds on $v$, **both** $\|E_{D/J^2}v\|_2^2$ and $\|E_{D/J^2}u\|_2^2$ are at least $c e^{-Cn/J}$, enlarging the constant in the exponent. Their positive measures allow a common upper threshold even if the signed tests used different points in $I$. Finally, $D_\alpha$ is a multiplier at $X$, so either scalar projection is the corresponding vector projection contracted with $\sqrt\beta D_\alpha$. Sum over the disjoint boxes, paying $C J$ for the squared length of each multiplier. Divide by $9s^3$. This proves (1).

**What is excluded.** At any proposed length $O(\beta^{9/17})$ the projection at a fixed positive multiple of its inverse square cannot be uniformly discarded at weak coupling in an endpoint rate argument. Indeed take a slightly larger $\xi$ in the allowed range so that the entire window is below that cutoff for large $\beta$. The positive weights obey (1), and the integral of the signed **cumulative** pairing over this smaller window still detects the endpoint by (2) with its wait. This does not give a sign for the extra interval up to the proposed cutoff. It does not exclude a much longer matching scale, and provides no physical exponential upper. The expectation over actual pins cannot be replaced here by a statement at every pin.
