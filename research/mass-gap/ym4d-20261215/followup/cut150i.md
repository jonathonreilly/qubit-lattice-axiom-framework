# LC150i. One full inverse below a linear Wilson energy cutoff

22 December 2026 UTC. OpenAI Codex. Working finite-volume proof. Use [RC150i §1](caps150i.md)'s ordinary isotropic SU(2) law, $s\ge6$, $\beta\ge1$ and $t$ an integer at least three or infinity. The only previous estimates used in the upper are [TM138 (1)](tails138.md) and the elementary ball calculation in RC §2. Independent verification open.

## 1. Statement

Take $n\ge1$ spatial plaquettes whose four-link sets are mutually disjoint, with no spatial plaquette touching two such sets in links. Use the product
$$
              g=\prod_p\beta h_p,\qquad h_p=1-\operatorname{ReTr}U_p/2 .
$$
Write $\mu_{t,g}=\sum_{i,j}p_j|g_{ij}|^2\delta_{E_i-E_j}$ with the true thermal weights on the full invariant space. Absolute constants $c>0,C<\infty$ suffice for
$$
 \boxed{\quad \int_{u\le c\beta}e^{2u}\,d\mu_{t,g}(u)\le C^n,\qquad
               \mu_{t,g}\{u>c\beta\}\le C^n e^{-2c\beta} .\quad}       \tag{1}
$$
This includes all multiplicities, all negative differences, and the vacuum input at every side. It permits a full inverse in lattice time at a cost per mark bounded as $\beta$ grows. Even for $n=1$ one cannot allow every constant in the linear cutoff, by RC (1). For one unscaled $h_p$ the bounds on the right both gain $\beta^{-2}$.

We prove the following approximation with a real multiplication cutoff $\chi$ on the row. With $B\psi_j=T^{-1}gT\psi_j$ put $B_0=\chi B$. Then
$$
 \sum_j p_j\|B_0\psi_j\|^2\le C^n,\qquad
 \sum_j p_j\|g\psi_j-\lambda_j^{-1}T B_0\psi_j\|^2\le C^n e^{-\tau\beta}          \tag{2}
$$
for some absolute $\tau>0$. In the transfer basis the approximation is $g_{ij}=e^{-u}(B_0)_{ij}+\text{error}_{ij}$. Thus the error norm squared costs at most $C^n e^{(2c-\tau)\beta}$ on multiplying by $e^u$ below the cut. Above it the approximant has squared norm at most $C^n e^{-2c\beta}$. This proves (1) for $0<c\le\tau/2$.

For each patch let $V_p$ be half the sum of the thirteen incident spatial face costs without $\beta$, as in RC (5). Write $V=\sum_p V_p$. Use the same fixed smooth function $0\le\chi_p=\chi_*(V_p)\le1$ equal to one at $V_p\le b$ and zero at $V_p\ge 2b$, for a sufficiently small absolute $b>0$. Put $\chi=\prod_p\chi_p$. On each active set use $F_p=C_{\rm act}^{-1} f_p C_{\rm act}$ for $f_p=1-h_p$, and $G_p=\beta(1-F_p)$. Thus
$$
                      B=e^{\beta V}\left(\prod_p G_p\right)e^{-\beta V}        \tag{3}
$$
on smooth inputs. No active derivative sees another patch's action or cutoff. The vertex projection commutes with the complete operators. We first work at finite $t$. Both estimates (2) then pass to infinity by retaining the Perron term and taking the limit at fixed cutoff.

## 2. Short displacements for the boundary derivative

Use $\mathcal D$ of RC (2), $\nu=\mathcal D1$, with $|\nu-\beta|\le C$. This bound follows from the degree-zero formula there since $1-I_2/I_1$ is the mean of $1-z$ for density proportional to $e^{\beta z}\sqrt{1-z^2}$ on $[-1,1]$, hence at most $C/\beta$ by direct integration.

Here are details of a useful estimate for $\mathcal D-\nu$. For fixed $x\in S^3$ let $\pi_{\epsilon,x}$ represent evaluation of the screened extension at $(1-\epsilon)x$, a positive measure of mass at most one by the maximum principle. Put $J_{\epsilon,x}=\epsilon^{-1}\pi_{\epsilon,x}$. Then
$$
 (\mathcal D-\nu)h(x)=\lim_{\epsilon\downarrow0}
           \int(h(x)-h(z))\,J_{\epsilon,x}(dz),\qquad
 \int d(x,z)^2 e^{(1-\eta)\beta d(x,z)}\,J_{\epsilon,x}(dz)
                         \le C_\eta/\beta,\quad 0<\eta<1.             \tag{4}
$$
The estimate holds for $\epsilon$ sufficiently small at each $\beta$. Indeed the proof of RC (3), evaluated before the derivative, gives tail mass at distance $r$ or more at most
$C_\eta r^{-1}e^{-(1-\eta/2)\beta r}$ for $r\ge C_\eta\epsilon$. Use continuous majorants with the support threshold increasing to $r$. For smaller $r$ use $1/\epsilon$. Integrate the tail against the derivative of $r^2 e^{(1-\eta)\beta r}$ and use $\beta\epsilon\le1$. Smooth convergence in the first formula follows by the harmonic expansion in RC, or by rotation derivatives and the smooth radial derivative up to the sphere.

In (4) directions at a fixed angle are uniform by rotations fixing $x$. Taylor along the great circle from $x$ to $z$ cancels the linear term on averaging. At the antipode use an independent uniform direction. What remains is a signed average of second covariant derivatives at intermediate points, with absolute weights bounded by the angle squared times $J_{\epsilon,x}$, using Taylor's integral remainder. The angle is at most $\pi d/2$. Every intermediate chord is at most $d$. For uniform starting $x$, at fixed angle and fraction along the geodesic the new point is uniform too, by rotation invariance. These facts apply independently on distinct links. In products one may take the limits successively on smooth functions at fixed parameters. Only the uniform estimates on the remainders are used.

## 3. Thermal derivatives on an unaltered circle

For a multi-index of orders at most two on each active variable, write $k$ for its total order, and use the norm of the resulting tensor of covariant derivatives. For each fixed integer $q\ge0$,
$$
 \sum_j p_j\int \prod_p(1+\beta V_p)^q
                   |\beta^{-k/2}\nabla^{\mathbf k}\psi_j|^2\le C_q^n.            \tag{5}
$$
To verify, take the indicated derivatives in the two endpoint rows of $T^t/\operatorname{Tr}T^t$, then identify them, contracting the indices. These are derivatives in separate variables before identification. The kernel of $T^t$ includes the full vertex average. Smooth convergence at fixed box follows by factoring off one smoothing step on each end and using the spectral expansion in the middle. Equivalently differentiate the two endpoint kernels in their Hilbert space inner product. In local frames the number of components and product-rule terms is at most exponential in $n$, since each link touches boundedly many faces and a face receives boundedly many derivatives. A first derivative on a face exponent costs $C\beta\sqrt{h_f}$ by tangency on the sphere. Any higher derivative used here costs $C\beta$. Thus after the $2k$ derivatives and the factor $\beta^{-k}$, only bounded powers of $1+\beta h_f$ per incident face remain, with at most $C n$ faces. Temporal links in this differentiation are held fixed. Identifying the rows gives exactly the original periodic Wilson law. Apply TM138 (1), absorbing each fixed polynomial in $C_q e^{\beta h_f/4}$. This also proves the corresponding bound for
$e^{\beta V}\beta^{-k/2}\nabla^{\mathbf k}(e^{-\beta V}\psi_j)$,
by the same product rule. Constants can change between inequalities.

## 4. Cost on the retained set

Expand $F_p$ by its quaternion multilinear form using on each edge the vector operator in RC (2),
$$
 A=\frac{3+\nu}{\beta}x-\frac1\beta\nabla+
                       \frac1\beta(\mathcal D-\nu)(x\,\cdot).
$$
Here $x$ denotes the current link as a four-vector. In a jump term use the second-derivative average of §2. The derivatives then also act on $x$ in the displayed product. All coordinate factors and their first two covariant derivatives are bounded. The ratio of exponential factors between the original position $y$ in (3) and a shifted position $z$ arising from the jumps satisfies on the support of $\chi$
$$
 e^{\beta(V(y)-V(z))}\le
       \exp\left(C\sqrt b\,\beta\sum_e d(y_e,z_e)\right).                     \tag{6}
$$
Indeed $\sqrt{V_p}$ is the norm of a list of plaquette chords divided by two, Lipschitz in the sum of the four link chords by telescoping. On a decrease of $V_p$ use $\sqrt{V_p(y)}\le\sqrt{2b}$. Choose $C\sqrt b<1/2$ in (6).

For precision, measure each derivative on the input including its exponential in units of $\sqrt\beta$, as in (5). Charge the exponential in (6) to each separate jump. Before the outer factor $\beta$ in $G_p$, an ordinary gradient costs $\beta^{-1/2}$ in these units. A jump costs at most
$C\beta^{-1}\cdot\beta^{-1}(1+\sqrt\beta+\beta)\le C/\beta$
by (4) with $\eta=1/2$. This pays for every term with a jump or at least two ordinary gradients in that patch. Two cancellations matter for the rest.

* The term with no derivatives or jumps in $G_p$ is $\beta(1-[(3+\nu)/\beta]^4 f_p)$, bounded by $C(1+\beta V_p)$.
* With one ordinary gradient and no jump the coefficient contracted with it is proportional to the tangent gradient of $f_p$ in that link. Its norm is bounded by $C\sqrt{h_p}$. After counting the derivative in the stated units the cost is at most $C\sqrt{\beta V_p}$.

In both cases the links of this patch have not moved. The powers of $1+\beta V_p$ are therefore evaluated on the same row as the differentiated input, even if other patches have moved. More explicitly, bound derivative components by their tensor norms, take the $L^2$ norm in the original row and column weights $p_j$, and use Minkowski in the angle and fraction averages. For the directions use Jensen **inside** this norm at fixed angles and fractions. The Haar-preserving averaged displacement of §2 then leaves exactly the bounds in (5) on the new row. The scalar angle costs factor over distinct links as in (4). There are only a fixed number of contributions per patch before multiplication. This proves the first estimate of (2).

## 5. What is lost after a forward step

Set $\zeta_p=1-\chi_p$. Expand $1-\chi$ by inclusion-exclusion over nonempty subsets $S$ of the patches using $\prod_{p\in S}\zeta_p$. The error in (2) before squaring is obtained from
$$
     T(1-\chi)B=D C(1-\chi)\left(\prod_p G_p\right)D .                        \tag{7}
$$
The factors of $D$ outside $V$ commute through the active operators. This is an identity on invariant vectors. For its kernel before vertex projection use temporal gauge for this one step, writing $x,y$ for its output and input.

Off $S$ the unaltered patch gives exactly $\beta h_p(x) C_{\rm act}(x,y)$ by convolution cancellation. On $S$ the corresponding factor, with outside row $y_o$ fixed, is
$$
       G_p^*\big[\zeta_p(\cdot,y_o) C_{\rm act}(x,\cdot)\big](y_{\rm act}).
$$
Write $H=\sum_{e\ {\rm active\ in}\ p}(1-x_e\cdot y_e)$ for these four crossing costs. For some small fixed $b'>0$ and $\sigma>0$, and **any** sufficiently small $\varepsilon>0$, the absolute ratio of this factor to $C_{\rm act}(x,y)$ is at most
$$
 C_\varepsilon(1+\beta)^k
 \left(e^{-\sigma\beta}+e^{\varepsilon\beta}\mathbf1_{\{H+V_p(y)\ge b'\}}\right)       \tag{8}
$$
with fixed $k$.

To see this use $A^*\phi=\beta^{-1}(\nabla\phi+x\mathcal D\phi)$ and (4). In each term the data or its derivatives at an intermediate position $z$ vanish unless $V_p(z,y_o)\ge b$. Apart from fixed powers of $1+\beta$ their absolute value relative to the original convolution costs
$\exp(\beta[H-H(x,z)])$,
where $H(x,z)$ is the same crossing sum with the active $y_e$ replaced by $z_e$. By linearity this exponent divided by $\beta$ is at most the sum $R$ of the four displacement chords used in (4), zero on unmoved links. Absorb $(1-\eta)R$ by (4), leaving at most $8\eta$ in the exponent per $\beta$. Choose $8\eta\le\varepsilon$ and $\eta\le1/2$. When $H+V_p(y)< b'$ choose $b'\le b/4$. The Lipschitz bound on $\sqrt{V_p}$ forces $R\ge c_b>0$ on the support. Since $H-H(x,z)\le b'$, decreasing $b'$ below $c_b/4$ leaves a strictly negative exponent. This proves (8), including all terms with no jumps.

For one subset let $S_0$ be its operator in (7). Its squared contribution to the second norm in (2) is
$$
              \operatorname{Tr}(S_0^* S_0 T^{t-2})/\operatorname{Tr}T^t .
$$
The complement has a positive kernel with both vertex projections. Consequently the two consecutive altered steps can be read in temporal gauge, retaining all the other time links. This also follows by gauging those two steps in the periodic integral, a forest since $t\ge3$. The costs $H$ are then the genuine crossing-face costs. Taking absolute values after (8) leaves an expectation on that very $t$-circle, with two copies of the displayed ratio bounds and the unchanged mark factors. Each exceptional indicator is at most
$\exp(\lambda\beta(H+V_p(y)-b'))$.
Choose $\lambda>0$ so small that even with both steps and incident faces the coefficient of any plaquette cost is below $1/8$ in units of $\beta$. This is possible since patch incidence is bounded. Use $\varepsilon<\lambda b'/2$ in (8). The powers of $1+\beta$ on $S$ can be absorbed by decreasing the strict exponential saving and paying a constant per marked patch. On unmodified patches absorb the fixed powers of $\beta h_p$ into another $1/8$ per face. TM138 (1) now gives $C^n e^{-\sigma_1\beta |S|}$ for some $\sigma_1>0$. Sum the square roots by the triangle inequality over the at most $2^n-1$ nonempty subsets and square. This proves (2).

The cutoff in (1) is on energy **differences**. Even in the vacuum the estimate gives no exclusion of weight at arbitrarily small positive energies. Iterating (7) would require controlling the powers and errors of the new mark through the next inverse. A bounded physical delay requires a growing number of lattice steps on the intended calibration.
