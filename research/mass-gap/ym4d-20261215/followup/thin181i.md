# TR181i. Thin rectangles and an eighth moment reach 9/17

23 December 2026 UTC. OpenAI Codex. Working extension of [CW181i](walk181i.md), [FS181i](score181i.md) and [FL181i](fraction181i.md). This is the strongest finite-size range in this cycle. No additional long packet hypothesis or infinite-volume comparison. Independent checks needed.

## 1. Estimate

For every fixed
$$
             \frac12<\xi<\frac12+\frac{25}{849}
$$
FS (1)–(2) and its three finite-torus estimates PE, DM, NL hold at all the sizes in FS §1 with this $\xi$. In particular **$\xi=9/17$ is included**. Use the same four-dimensional isotropic Wilson SU(2) tori, Haar probability and half trace. In FL (1)–(4) the same extension applies. Thus for example at $L=O(\beta^{9/17})$ the mean maximal fractional loss in FL (2) vanishes uniformly over the stated late intervals, choosing a strictly larger $\xi$. Likewise each proposed rate of FS §1 must be $o(\beta^{-9/17})$, by the same choice. The improvement of range comes from three changes.

1. For the first-order equations compare the adjacent transports by **thin rectangles** after proving the short rectangle estimate with the old route count.
2. Only bring the columns to one block value **after** filtering the faces. In the curl the required nearby comparisons are all transverse. An eighth moment suffices for the later products.
3. Lower the cap to control the mixed derivative in the finite map. The crude mixed trace estimate also needs to be replaced.

Here are the details and the strict margins. Set
$$
 A=849/100,\quad \epsilon=\beta^{-1/2},\quad K=\lfloor\epsilon^{-1/A}\rfloor,\quad
 H=\lceil K^{2.01}\rceil,\quad M=\lceil K^{2.8}\rceil,\quad L=K^2,
 \quad \lambda=2A(\xi-1/2)<1/2 .
$$
Keep $H_0,M_0$ from CW §2. Use $J\le C K^{A+\lambda}$ and the strips and block arrangement of FS. All lengths introduced in the short comparisons are $o(1/\epsilon)$. Use the cap of [FH173i §1](four173i.md) at $\sqrt K$ in place of $K$, including its doubled saturation radius and bounded first derivative. This changes expectations at zero by less than any fixed inverse power for all the polynomial counts here. The scaled raw faces have every fixed moment by [TM138 (1)](tails138.md). The cap itself acts only on the transverse correction.

## 2. Rectangles first

Repeat CW §2 through $R\le C H$ using only its original $O(\epsilon H_0)$ neighboring comparisons. In the estimate of $\|(Q^{M_0}F)_p\|_4$, the two powers of $K$ are $-3.025$ and $-3.39$, allowing the square-root logarithm on the first. After multiplication by $R^2$ and division by $\sqrt R$ the added power is at most $3.015$.

In the closing inequality there, compare the $u^3$ coefficient directly to $\sqrt R$ and the $u^2$ coefficient to $R$. The powers in the ratios are bounded respectively by
$$
 -8.49+3.015+2.45+2.5=-0.525,\qquad
 -8.49+2.01+2.45+2.5=-1.53,\qquad
 -8.49+6.03+2.45=-0.01 .
$$
The last term uses the one-occurrence bound on the measurement paths. Recovering the quaternion chord costs after division at most $C\epsilon(R^{7/2}+R^{3/2}H_0^2)$, with both exponents strictly negative. Thus CW (2) holds through any fixed multiple of $H$.

Now for any one move of a coordinate path in the **smaller** block of side $O(H)$, commute the new edge backwards through each later straight run as a whole. Each commutation is one rectangle with one side one, longer side at most $C H$. Conjugation is isometric. The fourth-norm neighbor error is therefore at most $C\epsilon\sqrt H$. This comparison in (1) of CW suffices even with a total of eight slots. Pair the error with the bounded moments of the other raw faces by Hölder. The route derivatives still cost $C\epsilon$ by the same occurrence count. The corresponding short rectangle comparison was not assumed in its own proof.

## 3. Moments on the ordinary scalar lists

Use CW §3's **unchanged coordinate paths**, including when averaging and shifting. For $j=2,4,6,8$ slots the new contact error after the walk summation and all coefficient sums costs at most
$$
                C K^j\sqrt{M}\epsilon\sqrt H=O(K^{j-6.085}).
$$
For the last-slot term the small summation box there still gives the fourth bound $C K^{-2.05}$ for the smoothed face. In particular the two extra costs inside the rectangle bound before summation by parts are $O(K^{6-A})$ and $O(K^{3+4.02-A})$. Hence a fully smoothed filtered slot costs at most $C K^{-1.45}$ in fourth norm, using $L/\sqrt M$ for the largest derivative price.

To handle more than four slots also use the crude bound $C_p K$ for each such slot in every fixed $p$-th norm from the coefficient sum. Interpolate to the eighth norm using $p=32$. The exponent is at most
$$
                    \tfrac37(-1.45)+\tfrac47=-0.05 .
$$
In the telescoping of [DS174i (4)](stencils174i.md) each contracted pair is a free covariance of the filtered lists, bounded by $C\ell$, $\ell=\log(2K)$, including slots already averaged. Indeed all extra Fourier multipliers from averages have modulus at most one and the differenced average costs at most two. The terminal term with all slots smoothed is bounded by the product of their eighth norms for six or eight factors. For two and four use the better fourth norms. It follows first that CW (3) holds, then that the six-factor moments are $O(1+\ell^3)$ and the eight-factor moments are $O(K^{1.915}+\ell^4)$. The contraction argument is applied to raw slots before summing the scalar coefficients, with the remaining moments unchanged under the summation in the two paired slots. In particular
$$
 \boxed{\quad \|Z\|_4\le C\sqrt\ell,\qquad \|Z\|_8\le C K^{1/4}
             \quad (Z=F,a_L,U_K\ \text{and their unit translates}).\quad}  \tag{1}
$$
The squared coefficient estimate at the end of CW §3 remains unchanged. The half-walk estimate [SW175i (3)](split175i.md) still follows from CW (3).

## 4. Keep the varying column outside the scalar filters

The coarse interpolation and short-mesh recurrence of FS §2 apply with the new lengths. In its notation $\eta=O(K^{-1.70})$ since $-A/4+3\lambda/4<-1.7475$. Thus $K\eta$ alone would no longer suffice. In (4) of FS keep $V_z y=u_z\times y$ at the **output site**, expressed in the block coordinates, in place of the constant $V$. To justify this version use the common-frame shift error as there,
$$
                  C L\epsilon^{9/10}H^2=O(K^{-1.621}).
$$
The elementary curls in $G_{3,L}d_\perp^*d_\perp c^0$ are in the same plane of fixed longitudinal coordinate as the output. The discrepancy between their original columns and the output column in block coordinates costs $C\epsilon(L+H^2)$ in fourth norm. Telescope the unit transported differences of the original columns over $O(L)$ steps, then change this entire route by the area estimate. There is no need to compare two planes here. Pairing with a raw face costs $C(\epsilon H^2)^{9/10}$ in fourth norm by boundedness of columns and face moments. The curl discrepancy after multiplication by $O(K)$ is $O(K^{-1})$, also including the single-face error $O(\epsilon)$ and the error $O(\epsilon^{9/10}H^2)$ for comparisons on $c^0$. Thus
$$
     d_L u^L/\epsilon=-2V_z a_L+R+O_4(K^{-1}),\qquad R=Q_3^L c^0 .
$$
The prefix and half-walk bounds on $R$ are unchanged, since $\epsilon^{9/10}H^2=O(K^{-3.621})$. The transverse velocity divided by $\epsilon$ uses its own $h_z V_z U_K$. In its individual shifted terms compare just masks, transports and caps at this stage. The cost $C K(K/r+\epsilon H^2)$ in fourth norm suffices.

For the signed quadratic products now replace each remaining original column by $u_*$, **even in a longitudinal difference by first separating its two values**. Every changed monomial without $R$ involves at most two of the lists (1), times bounded columns and masks. In second norm each replacement costs at most $C\eta K^{1/2}=O(K^{-1.2})$ by Hölder with exponents $4,8,8$. This includes the signed terms with an explicit raw face. For a product of $R$ and one filter use $\|R\|_4\le C K^{-1/2}\sqrt\ell$, $\|u_z-u_*\|_8\le C\eta^{1/2}$ and (1), at cost $C K^{-1.10}\sqrt\ell$. The mask difference times the column has error $C d_r(\eta+\epsilon L)$ as in FS. The remaining gradient errors pair with bounded fourth or $O(\sqrt\ell)$ fourth norms. This returns to FS §3's common-column calculation. The half-walk commutation now costs $C K^{-1.01}\sqrt\ell$ at the block boundaries. Use CW (3) on the centered tensors, then reinsert the common column. None of these substitutions requires an eighth norm for the unsmoothed $c^0$ uniformly in $K$.

## 5. Trace, cap and scale return

Use $R_0\le C K^{4.51}$. In the mixed trace the parallel row has Euclidean norm $O(R_0)$ before the global scaling. Only the derivative of transverse **local transports** in active parallel columns pairs with it. Its fourth norm in row length at zero is at most $C\epsilon K^2$ by the $O(K)$ absolute coefficient sum, $O(K)$ path length and bounded face moments. The capped face itself is transverse and the original column reads no active parallel link. Thus the mixed trace costs $C\epsilon K^2 R_0=O(K^{-1.98})$ after the volume division. The entire transverse nonlocal remainder row has fourth norm at most $C\epsilon K(K+R_0)$ by the same argument including the original column derivative. Its product with the $C K$ local row bound and its square both fit. The local reverse trace error costs $C\ell(K/r+\eta+\epsilon H^2)$ by FS §3. Boundary strips cost $C K^6/r$, and the on-site term $C\epsilon K^4$. These checks complete FS (3), with its $o(d_r^2)$ since $\lambda<1/2$.

For FH (7) on the whole configuration space the new cap gives the row bound $C\epsilon K^{3/2}(K+R_0)$ on nonlocal terms before scaling, and $C\epsilon K^{5/2}$ in active parallel columns. The deterministic face derivative rows still have squared sum $O(\ell)$ by the raw coefficient estimate of CW §3, with row and column sums $O(K)$. Consequently the three lines of FS (5) are bounded respectively by
$$
 O(K^{1+4.51-8.49+2.5})=O(K^{-0.48}),\qquad
 O(K^{1/2}\sqrt\ell),\qquad O(K^{1/2-8.49+1.5+4.51})=O(K^{-1.98}).
$$
The cubic term after removing the Schur product costs $O(K^{-0.98}\ell)$. The two exponential differential corrections and the direct action terms in FS §4 still vanish or stay bounded by substitution. The LM averaging length $\lfloor J^{1/8}\rfloor$ works since $2A/(A+1/2)>1.875$. The likelihood and spectral calculations of FS therefore apply without a large-side threshold beyond their stated $64J$.

With $\xi=9/17$ the exponent $\lambda$ is $849/1700$, strictly below $1/2$ by $1/1700$. This is a small power margin, with no claim about a computationally accessible onset. For the little-oh rate statement one may use $\xi=9/17+1/40000$, still in the strict range. This rules out the indicated force and heat rates at those tunings. It is compatible with a positive gap at a much longer matched length.
