# BF186i. Low spectral weight of a Wilson force at a pinned row

23 December 2026 UTC. OpenAI Codex. Working proof, independent check requested. [Search and tests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round186i.md). We change the update of [WM185i §4](modes185i.md) to one uniformly chosen colour. This preserves its polynomial locality and permits an explicit spectral calculation. All estimates below are for the actual Wilson law. The relaxation parameter is auxiliary.

## 1. The estimate

Take pure isotropic SU(2) on an even $s^3\times n$ torus, $s,n\ge8$, probability Haar, plaquette weight $\exp(\beta\operatorname{Re}U_p)$ in unit quaternions, $\beta\ge1$, $\epsilon=\beta^{-1/2}$. Retain every temporal link. Condition on the spatial row $X$ at time zero. Colour positive links by direction and parity of the base coordinate sum. Write $P_c$ for conditional averaging of the **free** links of colour $c$ given all other links. Put
$$
 M=\tfrac18\sum_c P_c,\qquad A=48(I-M)=6\sum_c(I-P_c).
$$
These act fibrewise over $X$ and on the joint space. They preserve functions of the pin under $M$ and kill them under $A$. $0\le A\le48$ by orthogonal projection. Write $C_X f=f-E[f\mid X]$.

Fix one spatial link at the origin in direction $i$ and one unit imaginary coordinate. Take $U$ to be $C_X$ applied to that component of $\epsilon^{-1}\operatorname{Im} U_{0i}(0)$, traversing time first. This equals the centered forward starting score divided by $\sqrt\beta$ up to sign, since the spatial half weight is fixed. Use the positive measure
$$
 \nu_X(D)=\|\mathbf1_D(A)U\|_{2,X}^2,\qquad \nu=E\nu_X
$$
where the norm at $X$ uses its conditional law.

For $1\le R\le\min(s,n)/32$ with $R^7\le\beta$,
$$
 \boxed{\qquad \nu([0,R^{-2}])\le C R^{-4}.\qquad}                  \tag{1}
$$
More precisely, whenever $R\to\infty$, $R^7/\beta\to0$ and $\min(s,n)/R\to\infty$, for each fixed $u>0$,
$$
 \boxed{\quad R^4\nu_X([0,u/R^2])\ \longrightarrow\
                 \frac{u^2}{32\pi^2}\quad\text{in }L^1(dP_X).\quad}  \tag{2}
$$
The limit also holds for the spatial average by translation and the triangle inequality. For the three-component unscaled score the corresponding mean weight is multiplied by $3\beta$. These assertions distinguish weight on typical actual pins from mere slow eigenvalue counts. For the loss $I-M$ the threshold is $u/(48R^2)$. They do not assert the same coefficient for a deterministic sweep.

## 2. Transport and a bound on sums of electric faces

Use a box of radius $H$ from the origin with $1\le H\le\min(s,n)/4$, $H\le\beta$, on the nonnegative time side, leaving unit margins for any incidence used. Take as paths to bases the forward temporal line at the spatial origin followed by signed spatial coordinate runs in a fixed order. Bring all imaginary parts to the origin by adjoint transport on these paths. Let $F$ be the resulting two-form of scaled imaginary plaquettes, and let $S_e$ be the three scaled left derivatives of the **action** $-\beta\sum\operatorname{Re}U_p$ at a free link, transported by the path to its base. Scale derivatives by $\epsilon$.

Here are moment details. In any crossing direction, temporal gauge on a proper interval leaves the unprojected step
$$
 K(x,y)=D(x)e^{\beta x\cdot y}D(y)
$$
with the spatial half weights $D$, and the complementary transfer power uses the commuting vertex projection $\Pi$. Indeed transform successive rows by the accumulated time links, integrate the closing gauge and use invariance of the side faces. $K$ is positive trace class by the exponential feature series. In particular $K$ times any positive kernel obtained by the following feature pairing can be tested in the trace against $(K\Pi)^{n'-1}$ at that axis length $n'$.

For a real vector polynomial $q_x(y)$, use the positive kernel $K(x,y)B(x,y)$ with
$$
 B=\sum_{l\ge0}\frac{\epsilon^{2l}}{l!}
             \sum_I\partial_I q_x(y)\cdot\partial_I q_y(x).
$$
The indices are ordered ambient coordinates, differentiating only the argument. As in [JP176i (2)](paths176i.md), apply $q_x(\partial_x/\beta)$ before multiplication by $D$ to the exponential feature at $x$ and likewise at $y$. The paired derivatives hitting one another give this sum by Leibniz. The feature series converges with all fixed derivatives on compact sets. Thus $E B\ge0$ on that crossing.

For a simple spatial word $f$ of length $h\le C\beta$, use quaternion conjugation for inverse letters and $q_x(y)=((f(y)-f(x))/(\epsilon\sqrt h))^{\otimes a}$ with fixed odd $a$. If $v=|f(y)-f(x)|/(\epsilon\sqrt h)$ then $B=-v^{2a}+O_a((1+v^2)^{a-1})$. Indeed a differentiated word at order $l\ge1$ has squared derivative sum at most $(4h)^l$ by distinct links. The sum of its scaled squared derivatives of positive order with weights $(a\epsilon^2)^l/l!$ is bounded after division by $\epsilon^2 h$. For a tensor product use Cauchy over the $a^l$ derivative assignments and then the multinomial formula. Each positive order leaves at most $a-1$ undifferentiated factors, and the reverse derivatives have the same bound. Absorption proves $\|f(y)-f(x)\|_p\le C_p\epsilon\sqrt h$ in every fixed finite moment by increasing $a$. This includes $\|1-U_p\|_q\le C_q\epsilon$ for a single face.

Consequently two adjacent base paths, completed by the joining link, differ by $O_p(\epsilon\sqrt H)$ in every fixed moment. Slide the extra link past at most four later runs using these unit-width rectangles and cancel the common pieces. The same holds for bounded offsets with local connecting paths. The symbol $O_p$ here denotes an $L^p$ bound. With $d$ the forward cubical coboundary and $d^*$ its counting adjoint, we get
$$
       (d^*F)_e=S_e+O_2(\epsilon\sqrt H),\qquad
       (d F)_b=O_2(\epsilon\sqrt H)                                  \tag{3}
$$
at free links and elementary cubes, respectively. The first follows by cycling the six incident products to the link, with signs. For the second, attach the five faces of the open cube successively along boundary paths, cancel reverse links and close with the last face. The product of the six transported oriented holonomies is one. Its linear imaginary part gives the signed sum up to products of two chord deviations. Use the fourth moments before division by $\epsilon$ and again when changing the short routes to the chosen paths. This estimates the error on the joint law, even for tests depending on $X$.

For a **single** electric component $0i$ in one fixed colour coordinate and scalar array $a$ supported in this box, put $G(a)=C_X\langle a,F\rangle$. Then
$$
             \|G(a)\|_2\le C(\|a\|_2+\epsilon\sqrt H\|a\|_1).          \tag{4}
$$
The array norms use counting measure. To see the four-dimensional square sum, first take one time step in temporal gauge. Without centering write its spatial sum in the frame at the root of this step as $q_x(y)$. This is linear in $y$, and its ambient gradient has squared length at most $\beta\sum a_e^2$ because each argument link occurs once as a measured link and the transports use $x$ only. Moreover $\|q_x(y)+q_y(x)\|_2\le C\epsilon\sqrt H\sum |a_e|$. Interchanging rows reverses the electric face exactly and changes the spatial paths by the rectangle estimate. The feature inequality says $E q_x(y)q_y(x)\ge-\sum a_e^2$. The sum of squares of the symmetric and antisymmetric parts is therefore controlled by $C\sum a_e^2+C\epsilon^2 H(\sum|a_e|)^2$.

Across time keep the antisymmetric parts first. For **the same spatial profile** at distinct steps their correlation is nonpositive. In temporal gauge along their common interval their root coordinates are already identified. With $L$ the real skew kernel $K(x,y)(q_x(y)-q_y(x))/2$, the numerator is
$\operatorname{Tr} L K^{l-1} L (K\Pi)^{n-l-1}$ at separation $l$ with a projected complementary step. This is minus a squared Hilbert–Schmidt norm, since both powers are positive. For general profiles the following extra argument is needed. At each pair of steps the negative bilinear form is symmetric positive semidefinite on profiles, by the same squared-norm representation. For all steps in the box its row sum on a **fixed** profile is at most a constant times the diagonal variance. Indeed use a string of $\lfloor n/2\rfloor$ identical insertions, meaning the variance of their sum. Each lag $1\le l\le H$ occurs at least $\lfloor n/2\rfloor/2$ times there. Nonnegativity of this variance gives the bound. Now dominate the absolute mixed form by half the sum of its two diagonal forms and sum over lags. Add back the symmetric parts by the triangle inequality and center by contraction. This proves (4). The single temporal line in the frame matters for the sign.

## 3. The equation seen by the update

Use relative cochains on the half space $t\ge0$, omitting tangent cells in $t=0$ or extending their components by zero. Write $d_0$ for this coboundary in the appropriate degree. On electric arrays the relative Hodge Laplacian $L_0=d_0d_0^*+d_0^*d_0$ acts by the ordinary positive scalar Laplacian with the value at time index $-1$ copied from $0$. Indeed the spatial differences commute with the time differences and their adjoints, cancelling cross terms. In time the difference from spatial links is $v_{t+1}-v_t$ with $v_0=0$, so the product with its adjoint starts with $a_0-a_1$. The omitted magnetic plaquettes are functions of $X$ in the chosen frame. Thus (3) after centering applies to the relative equations, including cubes against the pin.

For scalar arrays as in (4), $b=d_0^*a$, and any joint square integrable $f$, we have
$$
 \begin{split}
 |\langle A G(a)-G(L_0a),f\rangle|
  &\le C\epsilon\sqrt H\big(\|a\|_1\|A^{1/2}f\|_2+
                 (\|b\|_1+\|d_0a\|_1)\|f\|_2\big),\\
 E_X\left|\,\|A^{1/2}G(a)\|_{2,X}^2-\|b\|_2^2\,\right|
  &\le C\delta(\|b\|_2+\delta),\qquad \delta=\epsilon\sqrt H\|a\|_1 .
 \end{split}                                                        \tag{5}
$$
In the first pairing use $C_X f$ if necessary. We give details because a pointwise drift approximation at the same scale would cost an extra power of length.

Conditional on the other colours all free links $e$ of $c$ are independent spherical tilts with fields of length at most $6\beta$. The vector $S_e$ has zero conditional mean even given the entire exterior of $e$. The path to its source either omits it or ends in that inverse link, in which case the transported derivative is a fixed rotation of a right derivative. Both have zero mean by Haar integration. Write $B_c=I-P_c$.

Resample all free links of $c$ to obtain a primed field. A path of length $O(H)$ changes by $O_4(\epsilon\sqrt H)$. Indeed each changed link differs by $O_4(\epsilon)$ by comparing both draws to a common three-link staple using the plaquette moment. Reveal the active letters in spatial or time path order given the other colours. The martingale for the path product has differences bounded in fourth norm by the single-letter resampling costs by conditional Jensen. For clarity, in each real coordinate, if the previous sum has fourth norm $w$ and the next difference norm $v$, expansion gives at most $w^4+6w^2v^2+4wv^3+v^4\le(w^2+4v^2)^2$ for the next fourth moment. Sum the squared costs. Apply also to the primed copy.

Each face contains at most one such active link. If this is $e$ with incidence $\sigma$, then
$$
         F_p-F'_p=(\sigma/6)(S_e-S'_e)+O_2(\epsilon\sqrt H).
$$
In fact base every affected face at $e$ and orient it to traverse $e$ first. The primed product is $U'_e U_e^{-1}$ times the old one. Its imaginary change divided by $\epsilon$ differs from $\epsilon^{-1}\operatorname{Im}(U'_e U_e^{-1})$ by $O_2(\epsilon)$ by fourth moments. All six terms of the score have this same leading change. Use (3)'s path comparison and the resampling bound to return to the required frames. With no active link only the frame changes. Taking conditional expectation over primes gives, componentwise,
$$
        B_c G(a)=\tfrac16\sum_{e\in c} b_e S_e+E_c,\quad
        P_c E_c=0,\quad \|E_c\|_2\le C\delta .                       \tag{6}
$$
Thus the error pairs with $B_cf$, whose norm is at most $\|A^{1/2}f\|_2/\sqrt6$. Sum and apply (3) with $b,d_0a$ to prove the first line of (5).

For the second line, in the score sum replace all paths by those of the independent primed colour, **keeping the untransported derivatives at their old values**. The change costs $C\epsilon\sqrt H\|b\|_1\le C'\delta$ in second norm on the enlarged space. Given the other colours and the primes these derivatives are now independent and centered. Each has conditional covariance $h_e I$ with
$h_e=\epsilon^2 E[U_e\cdot v_e\mid\text{exterior}]$ for tilt vector $v_e$ in the real four-space. Indeed each unit left direction squares to minus identity on that coordinate, so integration by parts gives the identity in every direction. $0\le h_e\le6$ and $E|6-h_e|\le C\epsilon^2$ by the six face moments. Conditional variances therefore add with expected absolute error at most $C\epsilon^2\|b\|_2^2$ from $6\sum_{e\in c} b_e^2$, also after retaining only $X$. Undo the replacements using Cauchy for the difference of squares, apply (6), and sum $6\|B_cG(a)\|_{2,X}^2$. This proves (5).

## 4. Propagation of the measured face

Let $a_t=e^{-tL_0}\mathbf1_{0i,0}$ on the half space. It is the full lattice heat kernel plus its image from time index $-1$, restricted to nonnegative times. Here $t$ denotes update time. Cut it by a smooth sampled function $\chi_H$ supported within the box with unit margins, one up to radius $H/3$, vanishing beyond $2H/3$, symmetric about time index $-1/2$, with first and second differences bounded by $C/H,C/H^2$. Use $H\ge12$. Set $g_t=G(\chi_H a_t)$, $z_t=e^{-tA}U-g_t$, so $z_0=0$.

We detail the heat bounds used here. At $l=\sqrt{1+t}$ the full lattice kernel and any difference of order $j\le2$ are at most $C_m l^{-4-j}(1+|x|/l)^{-m}$ for each fixed $m$. Indeed the Fourier integrand is $e^{-t\sum(2-2\cos q_i)}$ times the difference multiplier. At $t\ge1$, each frequency derivative costs at most a factor $C l$ after integration in absolute value, by the Gaussian majorant, the first derivative of the symbol being $O(|q|)$ and higher ones bounded. The multiplier vanishes to order $j$ and each derivative loses at most one order. Integrate by parts $m$ times in a largest coordinate using periodicity. Bounded times follow in the same way. The reflected kernel has the same estimates with distance from the source on the half space.

In particular $\|\chi_H a_t\|_1\le1$ and its first differences in (5) have first norm $O(l^{-1})$ for $l\le2H$. The commutator $[L_0,\chi_H]a_t$ has first and second norms bounded respectively by $C_m l^{-2}(l/H)^m$ and $C_m l^{-4}(l/H)^m$, by the difference product rule on the outer annulus. No extra jump occurs on the reflecting plane. Combining (4) and (5), for $t\le H^2$,
$$
 |\langle(\partial_t+A)z_t,f\rangle|
 \le C\epsilon\sqrt H\|A^{1/2}f\|_2+
 C_m\{\epsilon\sqrt H/l+l^{-4}(l/H)^m\}\|f\|_2 .
$$
Integrate against $e^{-(t-v)A}f$ at time $v$ using the bound $C(t-v)^{-1/2}$ for its half derivative. For $1\le T\le H^2$, $m>4$, this gives
$$
 \sup_{0\le t\le T}\|z_t\|_2+
 \left(\int_0^T\|A^{1/2}z_t\|_2^2dt\right)^{1/2}
 \le C_m\left\{\epsilon\sqrt{HT}+
             T^{-1}(\sqrt T/H)^m\right\}.                            \tag{7}
$$
For the integrated term pair the equation with $z_t$ and absorb half its energy. The second error coefficient integrates to the same right side and multiplies the supremum just proved.

At $T=R^2$, $H=\lfloor 4R\rfloor$, (4) and (7) give $\|e^{-R^2 A}U\|_2\le C(R^{-2}+\epsilon R^{3/2})$. Small $R$ use the face moment. The spectral theorem proves (1).

## 5. Computing the coefficient without assuming a free covariance

For (2) take $H/R\to\infty$ sufficiently slowly that $\epsilon\sqrt H R^3\to0$, with the size and coupling restrictions above. For every fixed $0<a<b<\infty$, (7) has right side $o(R^{-2})$ at $T=bR^2$. By (4) the limiting upper bound on $R^4 E\|e^{-bR^2 A}U\|_{2,X}^2$ is at most $C/b^2$.

For $t=\tau R^2$, $\tau\in[a,b]$, the limit of $R^6\|d_0^*(\chi_H a_t)\|_2^2$ is
$$
 2\int_{\mathbb R^4}(q_0^2+q_i^2)e^{-2\tau |q|^2}
                          \frac{d^4q}{(2\pi)^4}
                 =\frac1{64\pi^2\tau^3}.                             \tag{8}
$$
Indeed the cutoff can be removed by the heat tails. The two differences are the time and $i$ differences, with zero time difference across the reflecting plane. Their summed squares on the half space are half the extended sum, and the image multiplier has squared modulus tending to four at zero. Rescale the Fourier integral and use Gaussian domination uniformly on this compact interval. Equation (5) gives this same limit for $R^6\|A^{1/2}g_t\|_{2,X}^2$ in first mean since $\delta=o(R^{-3})$. By (7) and Cauchy the integrated limit in $\tau$ is unchanged on replacing $g_t$ by $e^{-tA}U$.

Differentiate the squared semigroup norm in each fibre and integrate from $aR^2$ to $bR^2$. Multiplying by $R^4$ gives the difference of $1/(64\pi^2\tau^2)$ at $a,b$ in first mean. Send $b$ to infinity **after** the limit, using the upper bound at $b$. Thus the measures $\rho_X=R^4(R^2\cdot)_*\nu_X$ have Laplace transforms at $2a$ converging in first mean to that of $x\,dx/(16\pi^2)$. To recover intervals, push $e^{-x}\rho_X$ forward by $e^{-x}$ into $[0,1]$. All polynomial moments including mass converge in first mean, hence so do continuous integrals by uniform approximation and the expected mass bound. Sandwich the indicator of $[e^{-u},1]$ times the inverse coordinate by continuous functions. The limiting measure has no atom at either endpoint. This proves (2), including any contribution tending to the origin faster than $R^{-2}$.

The factor two in (8) comes from the fixed row. Using bulk heat throughout would miss it. This proof gives no positive lower bound on the physical transfer energy. At larger scales the error term $\epsilon R^{3/2}$ in (7) reaches the size of the smoothed force, and after that point (1) at the last controlled radius leaves unresolved weight near zero.
