# GT226. Opposite Gaussian features for Wilson action differences

27 December 2026 UTC. Same-family working argument. Use pure isotropic four-dimensional Wilson SU(2) with probability Haar, $\beta\ge2$, and spatial sides divisible by eight. Write $T=D C D/\rho$ on full rows and use its gauge-invariant restriction for the physical transfer. Here $D$ is the spatial half weight, $C$ the product of the temporal factors in temporal gauge, and $\rho$ the true Perron divisor. For each spatial face $p$ use its **action**
$$
     F_p(x)=\beta(1-\operatorname{Tr}U_p(x)/2).
$$
All constants below are independent of the periods and $\beta$. The input is the simultaneous estimate [OL222 (5)](link222.md#a-stronger-prefactor-from-simultaneous-face-moments) and its [CL225 (1)](cluster225.md) operator version. No number-theory or empirical result is assumed.

## 1. Bounds at the scale of the action

For arbitrary real coefficients $z_{tp}$, $\max|z_{tp}|\le c$ for a fixed $c>0$, set $L_t=\sum_p z_{tp} F_p$, $A_t=e^{L_t}T e^{-L_t}$. Then
$$
 \begin{split}
 \|A_1\cdots A_n\| &\le \exp(C_0\sum_{t,p} z_{tp}^2),\\
 \frac{\operatorname{Tr}_{\rm phys} A_1\cdots A_n}
      {\operatorname{Tr}_{\rm phys} T^n}
    &= E\exp\left(\sum_{t,p}z_{tp}(F_p(X_t)-F_p(X_{t+1}))\right)
       \le \exp(C_0\sum_{t,p} z_{tp}^2).                         \tag{1}
 \end{split}
$$
Use any $n\ge1$ for the first line, $8\mid n$ for the second. The norm holds on full rows and thus on the physical space. One can also insert unit endpoint vectors and time-dependent coefficients chosen from an **independent** second arm. The trace uses the ordinary time torus with all temporal links integrated. The gain over [RG219 (1)](gradient219.md) is removal of $\beta^2$ in the cost for these scaled observables at small coefficients. [PL220x (4)](critic220x-length.md) has the quadratic estimate at action scale. Here an exponential estimate and the whole operator are needed. Unlike RG219 the tilt is restricted.

For a fixed linear combination of finitely many spatial actions and its translates, (1) holds with changed constants by bounded overlap. At a constant array in time it yields an off-diagonal estimate. Take $G=\sum a_p F_p$ and events $E,B$ with $\inf_E G-\sup_B G\ge d>0$. Then
$$
 \|1_E T^n 1_B\|\le
 \exp\left[-c'\min\left(\frac{d^2}{n\sum a_p^2},
                               \frac d{\max |a_p|}\right)\right].   \tag{2}
$$
Optimize $z_{tp}=t_0 a_p$, using the same $t_0>0$ on every step. There is no spatial entropy factor even for arbitrary normalized boundary vectors. An estimate of the conditional probability given a specified endpoint would still have to pay for that conditioning.

## 2. A common pair of diagonal kernels

Treat one plaquette on four links. Use concatenated real quaternion coordinates in ambient dimension 16, with $x,y$ on the product of spheres. The local kernel is
$$
  C(x,y)=e^{-\beta|x-y|^2/2}=\langle k_x,k_y\rangle .
$$
The same Gram formula works on the ambient space. Take the vector of monomials $e^{-\beta|x|^2/2}\big((\sqrt\beta x)^\alpha/\sqrt{\alpha!}\big)_\alpha$. Derivatives on compact sets converge in Hilbert norm by the factorial series. Use the polynomial extension
$$
 f(x)=\tfrac{\beta}{2}|1-U_p(x)|^2
$$
with conjugation in place of inversion. On the spheres $f=F_p$. This extension matters because $|\nabla f(x)|\le C\sqrt{\beta f(x)}$ there, including at a flat plaquette. Higher derivatives at these points are bounded by $C\beta$ and vanish above degree eight.

Set $G_x(s)=e^{|s|^2/2}k_{x+s/\sqrt\beta}$ and
$$
 h_x=-\sum_{1\le|\alpha|\le8}
       \frac{\partial^\alpha f(x)}{\alpha!\,\beta^{|\alpha|/2}}
                         \partial_s^\alpha G_x(0).
$$
Indeed $\langle G_x(s),G_y(t)\rangle=C(x,y)\exp(\sqrt\beta(y-x)\cdot(s-t)+s\cdot t)$. At $t=0$ the finite Taylor formula gives
$$
 \langle h_x,k_y\rangle=(f(x)-f(y))C(x,y).
$$
For any fixed $0<\eta<1$ put $J(x,y)=e^{\eta(f(x)+f(y))}C(x,y)^{1-\eta}$ using the pointwise power. This is positive semidefinite by the same Gaussian feature construction. With $Q(x,y)=\langle h_x,h_y\rangle$ one has $|Q(x,y)|\le C_\eta J(x,y)$. The coefficients of each scaled derivative are bounded by $C(1+\sqrt f)$ at the respective end. The differentiated exponential costs a fixed polynomial in $\sqrt\beta|x-y|$ times $C(x,y)$. Absorb these three polynomials in the three positive margins of $J/C$.

Take the two features $k_x+z h_x/2$ and $k_x-z h_x/2$. Add the same extra feature in an orthogonal summand at both ends, with Gram kernel $K_\eta z^2 J$. The resulting two-by-two block Gram matrix has equal diagonal kernels $D_z$ and upper off-diagonal $M_z$, with
$$
 \begin{split}
 D_z &= C+z^2 Q/4+K_\eta z^2 J,\\
 M_z &= C+z(f(x)-f(y))C-z^2Q/4+K_\eta z^2 J .
 \end{split}
$$
For $|z|\le\eta/2$ and sufficiently large fixed $K_\eta$,
$$
   0\le D_z\le C+C'_\eta z^2 J,\qquad
      M_z\ge e^{z(f(x)-f(y))} C>0                              \tag{3}
$$
pointwise. Use $|e^u-1-u|\le u^2e^{|u|}/2$ and $|f(x)-f(y)|\le f(x)+f(y)$. The diagonal inequalities are entrywise. Positivity of the block as an operator comes separately from the features. The opposite signs give a first variation only on the crossed entry.

## 3. Tensor products and the true period

First take disjoint link sets within each step. Tensor the feature maps with one common choice of sign at the entire left endpoint, the opposite at the right. On unused links keep the original Gaussian features. Multiply by $D/\sqrt\rho$ at each end. Write $B_t$ for the resulting diagonal operator and $M_t$ for the crossed operator. A positive block with both diagonals $B_t$ gives $M_t=B_t^{1/2}U_t B_t^{1/2}$ with $\|U_t\|\le1$ by Cauchy on the two feature maps and extension from their ranges. This also holds after compression by the gauge projection. All kernels are continuous at fixed parameters and the positive diagonal kernels are trace class by their finite integrated diagonal. The projection averages over gauge pullbacks, so pointwise domination survives projection on both sides.

For the norm, dominate $B_t$ by the product of the upper kernels in (3), retaining the spatial factors and divisor. Expand in subsets $S$ using the second summand on the selected patches. Apart from $\prod_{p\in S}C'_\eta z_{tp}^2$ each term is the original transfer marked by
$$
    \exp\Big(\eta\sum_{p\in S}
       [F_p(x)+F_p(y)+\sum_{e\in\partial p} H_{e,{\rm time}}]\Big), \tag{4}
$$
where the four last actions are the genuine crossing faces. This marked full kernel has a gauge-invariant Perron vector by positivity improvement and covariance under simultaneous row gauges. On the physical space it is exactly the gauge-integrated marked transfer by the temporal change of variables. By CL225 (1) its norm is at most $e^{C|S|}$ if $\eta$ is chosen small enough. Nonnegative kernel domination bounds the original diagonal norm by the sum. The subset sum is at most $\prod_p(1+C z_{tp}^2)$. Use (3), the block contraction and submultiplicativity. This proves the first line of (1).

For the trace compress each block on the physical space. By Schatten Hölder the trace of the product of crossed operators is bounded in absolute value by
$$
           \prod_{t=1}^n(\operatorname{Tr}_{\rm phys} B_t^n)^{1/n},
$$
where $B_t$ now denotes the compression. In each factor use (3) on **all $n$ steps**, with the array from step $t$ repeated. In the subset expansion (4) a spatial face can occur twice. For $2\eta$ within OL222 (5), each choice costs at most $e^{C\sum |S_j|}$ times the unmarked trace. The sum is at most $\operatorname{Tr}_{\rm phys} T^n \prod_p(1+C z_{tp}^2)^n$. Taking the indicated roots exactly recovers the divisor. For overlapping spatial faces use a bounded coloring by shared links and ordinary Hölder on the positive path integral with coefficients multiplied by the color count, reducing $c$ in (1). For the norm first put absolute values on both unit endpoints. This proves both statements. No commutativity between different times or independent sampling of time slices has been used.

## 4. Controls and limitations

A Gaussian comparison already has an estimate of this strength. In a real massive or massless scalar torus with the constant mode regulated as in [the site-basis control](reading225.md#a-massless-control-with-a-uniform-unweighted-coefficient-at-every-site), use a field coordinate in units with kinetic coefficient one. The covariance multiplier of its time difference is $4\sin^2(p_0/2)/(\mu^2+\sum_j4\sin^2(p_j/2))\le1$. For the operator version the one-step kinetic factor is Gaussian on the whole row. Completing the square gives an extra $e^{\|z\|^2/2}$ times the convolution translated by $z$. Translation is unitary between the two convolution square roots, so the norm estimate holds with the original Perron divisor and both potential halves. This comparison uses a linear scalar observable. Its massless limit fails the late fixed-interval fraction and [GA30](activation30.md#limits-and-discrimination) while satisfying these bounds. A separate static sign is invisible to them. The estimates constrain motion of the marked quantities and do not force it.

**Decision.** Apply the tilt to averaging many signed increments before sampling a predictor. This trades the small-coefficient restriction for time resolution. Seek a lower on the actual physical loss after any wait. The positive scalar window, unselected vacuum and total interacting match remain open. [Exact feature checks](gram226.py) and [source scope](reading226.md). No independent or formal verification.
