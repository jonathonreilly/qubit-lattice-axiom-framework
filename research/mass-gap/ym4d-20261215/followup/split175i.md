# SW175i. Put half the transverse walk on the other factor

23 December 2026 UTC. OpenAI Codex. Working proof on [DS174i](stencils174i.md), [XR174i](range174i.md), [LT174i](late174i.md) and their imports. Independent check needed. The gradient remainder in XR (5) is a smoothed field. Its **products** in the signed sum can be smaller than its fourth norm.

## 1. Range and two lengths

Use ordinary isotropic periodic Wilson SU(2) tori as in LT §2. At fixed coupling take all even sides sufficiently large, allowing the unknown threshold of LT, or their thermodynamic limits. Use LT (3) for lengths up through $C J$ with exponent $\nu=1/2+\rho$, $0<\rho<0.01$. For fixed multiples the compactness proof there applies verbatim. Require the same bound up through $C K$ for §2, automatic here. Put
$$
 \epsilon=\beta^{-1/2},\quad K=\lfloor\epsilon^{-1/18}\rfloor,\quad
 L=K^2,\quad M=H=K^4,\qquad
             1/\epsilon\le J\le C K^{18+\lambda},
             \quad 0\le\lambda<1/2-\rho .                              \tag{1}
$$
Use the bulk construction [JM173i (5)](adapt173i.md) with the following changes.

* Smooth the **parallel** frame by $L$ covariant steps. Its comparison field is $c=-2V a_L$, where $a_L=G_{3,L}d_\perp^*B$ and $G_{d,n}=\tau\sum_{l<n}(I-\tau\Delta_d)^l$.
* The transverse velocity remains $\epsilon h V U_K$ with **both** its Green sums of length $K$. Keep the cap of [FH173i §1](four173i.md) when using finite flows. Leave strips of thickness $10L$ uncorrected in place of $10K$ in the two half construction. Use the original uncorrected motion throughout for $r<1/\epsilon$.

As in XR set $d_r=(\epsilon r)^{-1}$. Denote by $\mathcal E$ the sum of the squared mask differences divided by $\epsilon^2$ on transverse bonds, with the half weights of XR (6). For $1/\epsilon\le r\le J$ we prove the replacement for XR (6), in second probability norm,
$$
   \boxed{\quad \frac{\|-T/\theta^2-\mathcal E\|_2}{J^3 r}
       \le C\left[K^{-1+2\rho}\log(2K)+ d_r K^{-1/2+\rho}\right],
       \qquad\theta=\epsilon/J .\quad}                                  \tag{2}
$$
Here $T$ is the second log derivative including log Jacobian on one side. Use the corresponding full sum for the seam-free compact masks of [MX175i §2](mixed175i.md), with $r=J$ and the support volume replaced by $O(J^4)$. Fixed multiples and bounded $d_r$ are harmless. By (1) the right side is $o(d_r^2)$. The mask term on the right of the estimate cannot simply be bounded by $O(K^{-1/2+\rho})$ over all heights.

## 2. More accurate comparison on a small block

For $F,a_L,U_K$ in place of the three lists in DS (1), the pair error in DS (2) is $O(K^{-2})$ and the four-slot error is $O(K^{-2}\log(2K))$. This includes fixed differences and convex combinations of translates within distance $O(H)$ in the common frame. Here $F$ denotes any scaled elementary face, including the parallel ones. Use ordinary embedded boxes of sufficiently large fixed multiples of $H$ to leave room for all four walks and the marginal offsets. In particular the number of steps $M$ need not be little-oh of the block side.

Indeed the absolute coefficient sums are $O(1),O(\sqrt L),O(K)$ by the first-difference walk bound in [CU173i §3](curl173i.md). Thus path changes and the telescoped contact error of DS (3)–(4) cost at most
$$
        C K^4(1+M)\epsilon H^2=O(K^{-2}).
$$
Here and in DS a walk acts on the scalar list **before** transporting each input to the common vertex. For a face with a fixed positive fraction of $M$ steps applied, the fourth norm is $O(K^{-1})$. Use CU §3's square average at side $K$. The shift cost is $O(K/\sqrt M)$ in fourth norm by the bounded face moments, and the boundary costs $O(K^{\nu-2})$ by the assumed rectangle bound. The product error is $O_4(\epsilon K^2)$ by eighth face moments, and path changes cost $O_4(\epsilon H^2)$ by the same moments. This also holds for the free comparison by the bounded projection multiplier.

For $a_L$ put the difference onto half of the final $M$ steps, at total coefficient cost $O(L/\sqrt M)=O(1)$, and use the smoothed face for the other half. For $U_K$ move both differences onto two separate fractions at cost $O(K^2/M)$ and still leave a fixed fraction on the face. Thus every final slot is $O_4(K^{-1})$. Telescope from zero to $M$ steps in each slot as in DS §3. The last pair or quadruple now costs at most $O(K^{-2})$. In the four-slot contact terms the pair error multiplies a free pairing bounded by $C\log(2K)$ by JM §5. This proves the assertions. The cap has smaller error than any prescribed inverse power by FH §1.

Write $Q_3=I-\tau\Delta_3$, $n=\lfloor L/2\rfloor$ or $\lceil L/2\rceil$ (the two roundings of $L/2$). In this same frame,
$$
     \|Q_3^n Z\|_4\le C K^{-1/2}\log(2K)^{1/4},
            \qquad Z= F,\ a_L,\ (T_1-I)U_K .                            \tag{3}
$$
Indeed in the free comparison their variances after smoothing are $O(K^{-2})$. For $F$ use the bounded multiplier. For the other two the integrand is at most $C e^{-cL\omega}/(\omega+4\sin^2(k/2))$, with $\omega=4\sum_{j\ne1}\sin^2(q_j/2)$ and $k$ longitudinal. For the last field use the difference on $U_K$ to cancel its extra infrared power as in JM §5. Integrating first in $k$ costs at most $C/\sqrt\omega$. The remaining integral in three dimensions is $O(1/L)$. Use the four-slot error just proved. In (3) the columns acting on these fields may be random orthogonal contractions **outside** the convolution. They must first be held common over the walk.

## 3. Preserve the remainder as a convolution

Use $c^0=d_L u/\epsilon$ in the notation of JM, where the subscript on this differential means the link transport, not the step count. Work away from boundary strips, in blocks of side $H$ with a collar for all local comparisons. In a common coordinate frame on the block use the single unit column $u_*$ transported to the block base and $V y=u_*\times y$. The column error of XR (4) is at most
$$
              \eta=C(\epsilon J^\nu+\epsilon H^2)\le C K^{-8.5}.
$$
The scaled gradient of the smoothed column, without mask, admits
$$
       d_L u^L/\epsilon=-2 V a_L + R + O_4(K^{-1}),
       \qquad R=Q_3^L c^0,\qquad
       \|Q_3^l c^0\|_4\le C K^{-1/2+\rho}
                       \quad (L/3\le l\le L).                          \tag{4}
$$
In the convolution, $c^0$ at each input is transported as a vector to the common block frame. To verify (4) first use a radius $O(L)$ frame at the output. The covariant walk identity of JM §3 gives the ordinary walk and the curl term, at cost $C\epsilon^{1/2}L^4=O(K^{-1})$ in fourth norm by the shift comparison of XR (5). This uses $\|c^0\|_8\le C\epsilon^{-1/2}$. The elementary curl and column substitution cost at most $C L(\epsilon L^2+\eta^{1/2})=O(K^{-2})$. For $Q_3^l c^0$ use the same line summation there at interval length comparable to $K$. The bound is
$$
                   C(K^{\nu-1}+\epsilon^{1/2}L^2).
$$
This follows by telescoping a length-$b$ transported line at cost $O_4(b^\nu)$ from the frame interpolation and allowing $C b\epsilon^{1/2}L^2$ for the path changes. The interval endpoints and variations have total weight $O(1/K)$ across the lines. Rotate the result to the large block **after** this estimate. Changing individual paths on the remaining probability average of $c^0$ costs at most $C\epsilon^{1/2}H^2=O(K^{-1})$. For $a_L$ use its coefficient sum $O(K)$ and face moments. Charging the large block path error on every intermediate covariant walk step would not work.

In the gradient with mask retain the parallel mask difference times the common column as in XR §3. Its norm is $O(d_r)$, with replacement error $O_4(d_r(\eta+\epsilon L))$. In JM (7) with expectations removed, the additional terms from $R$ are its square and products with this mask difference, and terms of the form
$$
                \sum_x h_x^2\,(Q_3^L c^0)_x\cdot D_* Z_x ,               \tag{5}
$$
with $Z$ on the list (3) and bounded matrices $D_*$ fixed over the block. This enumeration follows by inserting $c+R$ into $|c|^2$, $2(Vc)\cdot F$ and $-2c\cdot(T_1-I)W$. The remaining gradient error of (4) costs $O(K^{-1}\sqrt{\log(2K)})$ in second norm per base by Hölder. The square and mask products cost the two respective terms of (2).

For (5) restrict $x$ to the portion of the block in the bulk. In each transverse plane transpose $n$ of the $L$ steps onto $h^2 D_* Z$ with the block indicator included, using symmetric convolution in counting measure. The replacement by $h^2 D_* Q_3^n Z$ on the same portion costs at most $C(L/r+L/H)\sqrt{\log(2K)}$ per unit total volume in second norm. Indeed inside the block $|h_y^2-h_x^2|\le C L/r$ on the walk. Across the cuts, use the triangle inequality and bounded fourth norms in (4) and of the unaveraged $Z$ (at worst $C\sqrt{\log(2K)}$). There are at most $O(L/H+L/r)$ times the total volume of affected sites including the outer collar. One can extend the input $c^0$ by zero outside the frame domain, using the crude fourth norm in that collar. Interior comparisons use full convolutions only. The transferred term now costs per unit volume at most
$$
             C K^{-1/2+\rho} K^{-1/2}\log(2K)^{1/4}
$$
by (3)–(4) and Hölder, without decorrelating the column from the inputs. All these bounds fit (2). Moving the whole walk would leave an unsmoothed $c^0$.

## 4. Remaining bulk terms and edges

We give the checks on changing only the parallel smoothing length. Use XR §3 with the following bounds.

* Products in the three quadratic lines have at most two scalar filters of absolute coefficient sums $O(K)$, including nearest translates. The derivative of the transverse correction on a face is unchanged. For the scalar plaquette error on the gradient square use $|1-\operatorname{Re}U_p|\le C|1-U_p|^2$, the deterministic gradient bound $C/\epsilon$ and the bounded fourth norm in (4). On $|1-U_p|\le\epsilon^{1/2}$ the second-norm price is $O(\epsilon)$, and on the complement the deterministic bound and arbitrarily high scaled face moments give any required power. This argument applies throughout the bulk.
* In a boundary layer the crude fourth norm of the scaled difference is $O(L+d_r)$ by the walk identity, including at a change of prescription. The $O(L)$ layers, including the removed mask square, cost at most $C L(L^2+K^4+1)/r$. For all other local rotations, mask and incidence replacements the XR bound is $C K^2(\eta^{1/2}+K/r+\epsilon H^2)$, with an additional $C K^2\epsilon L$ allowed for the parallel walk. The nonlocal derivative estimates of XR still hold with $R_0=\sqrt{J\log(2J)}\le C K^{9.3}$, since adding $L$ steps costs $O(L)$ and changes no active parallel derivative. In particular $C\epsilon K^3 R_0$ and $C\epsilon K^4(K+R_0)$ are $O(K^{-1})$ and likewise for the square of the derivative remainder. On-link and reverse trace estimates are the same as XR. These bounds use no mask lower bound.
* Remove columns before centering quadratic tensor entries as in FH §4. For one block normalized by $H^4$, the variance about the free mean is at most $C(K^{-2}\log(2K)+K^4 H^{-4})$ by §2 and the two free cross pairings in XR §3. For the latter expand the scalar coefficients only after comparison and sum paired projection columns by squared summability. This also holds with bounded weights and partial blocks normalized by full volume. Reinsert the same bounded columns, then sum over the blocks. For the free mean in JM (7) the parallel factor now uses $f_{3,L}$ while $W$ and its derivative still use $f_{3,K}f_{4,K}$. Each multiplier can be set to one **inside the quadratic integrals** at total cost $O(K^{-1})$. As in JM §5 the dominating integrand for the discarded terms is $C e^{-cK\omega}/(\omega+4\sin^2(k/2))$. Integrate in $k$ first as for (3), gaining $K^{-1}$ instead of $K^{-1/2}$. The resulting three lines and trace sum to zero by JM (8).

This proves (2). No assertion of a uniform conditional score bound at prescribed pins enters the argument.
