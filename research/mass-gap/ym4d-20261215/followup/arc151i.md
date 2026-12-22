# AC151i. A volume lower bound for the balanced ratio by two row measurements

22 December 2026 UTC. OpenAI Codex. Working argument, independent check open. Inputs are the actual Wilson law, the face bound [TM138 (1)](tails138.md) and the local quaternion calculations in [MP151i §2](packet151i.md). The proof uses no assumed thermal approximation. It includes the spatial and temporal holonomies in the ordinary periodic measure.

## 1. Statement and the two periods

Use the four-dimensional isotropic pure SU(2) Wilson torus with probability Haar and cost $\beta(1-\operatorname{Re}U_p)$ in unit quaternions. At integer spatial side $s$ let $Z(t)$ be the partition function of period $t$. Put $R=B$ even, $r=\lfloor s/R\rfloor$, $T=rR$, $u=R/2$, $c=T-u$, $v=2c$. There are absolute positive constants $b_0,C_0$ such that
$$
 \boxed{\displaystyle
  \log A=\log\frac{Z(R) Z(v)}{Z(T)^2}
         \ \ge\ b_0(s/R)^3
   \quad\text{if}\quad R\ge C_0,\quad s/R\ge C_0,\quad
                           \beta\ge C_0 R^8 .}                       \tag{1}
$$
The constant in front is not optimized. The power condition and constants are simultaneous. In particular for $s=mL$, $B/(m\log L)\to C\in(0,\infty)$ as in [round 145 §1](sources145.md), no selected pairs satisfying this growth condition eventually can obey the proposed polynomial upper for $A$. This does not place the fixed interacting witness in the failure regime.

Here is the exact comparison also used in [OP149i (5)](train149i.md). Let $p_l(x,y)$ be the kernel of the **projected** transfer to power $l$ against row Haar, using the same scalar normalization at each step. Compare the two endpoint laws $\mathbb P,\mathbb Q$ of the arc of length $c$ in the periods $T$ and $v$. Their densities are $p_u p_c/Z(T)$ and $p_c^2/Z(v)$ respectively by symmetry, using raw normalizations. The kernels are strictly positive. By squaring and integrating, and then Jensen,
$$
 \log A=\log E_{\mathbb Q}(d\mathbb P/d\mathbb Q)^2
 \ \ge\ D(\mathbb P\Vert\mathbb Q)
 \ \ge\ \theta E_{\mathbb P}F-\log E_{\mathbb Q}e^{\theta F}.         \tag{2}
$$
The last inequality is Jensen after change of density. We construct a bounded score per spatial cell. Its total $F$ will change in mean by order the cell count even after a small fixed positive tilt of $\mathbb Q$.

## 2. Probes and a face budget under tilt

Choose once a real annular test $f=f_R$ as in [MP151i §3](packet151i.md). For example project a smooth real even profile of $Rk$ supported in $1<|Rk|<2$ in the 12 component by $dd^*/r_k^2$ where $r_k=|\xi(k)|$ and $\xi_j=e^{ik_j}-1$. Take the profile nonzero where the projection is nonzero. Use a grid of centers $z_i$ with periodic distances at least $R$ and count $N\asymp (s/R)^3$, for instance $0,R,\ldots,(r-1)R$ in each coordinate. For each center use (2) of MP **based at that center**, summing over all relative lifts and taking coordinate paths from it. Write $Q_{i,l}(g)$ for the resulting three-vector at time $l$ with test $g$. All lifts are used even on a finite box. The sums are smooth at fixed cutoff.

Take the two observed rows $a,b$ in either circle at shortest separation $d_0$ ($u$ or $v/2$). Define
$$
 X_i=(Q_{i,a}(f),Q_{i,b}(f))\in\mathbb R^6,\qquad
 h(X)=e^{-|X|^2},\qquad F=\sum_{i=1}^N h(X_i).
$$
This uses no frame relating the two rows in the observable. Each norm is invariant. Write $E_\theta$ for expectation under the whole ordinary circle of period $t=T$ or $v$ multiplied by $e^{\theta F}/E e^{\theta F}$, $0\le\theta\le1$. Its relative entropy from the original law is at most $\theta N$. For any fixed face translated to the $N$ centers at the same relative displacement and time, the faces $p_i$ are distinct modulo the periods. By (2)'s entropy inequality and TM138 at $1/4$,
$$
       \frac1N \sum_i E_\theta (1+\beta h_{p_i})\le C,\qquad
                          h_p=1-\operatorname{Re}U_p.               \tag{3}
$$
This is valid for **any** relative displacement, including a lift far outside the box. One can use the sum for each individual occurrence in a path. There is no assertion about individual tilted cells. For times in a proper arc use temporal gauge on its bonds, leaving at least one layer unfixed. This is a Haar change of variables with the remaining temporal return integrated. Face costs in (3) are unchanged. It does not flatten the spatial connection.

Use below tests $g$ supported on a fixed annulus $c_1/R\le |k|\le C_1/R$ containing the chosen support. Require $dd^*g=r_k^2g$ and measure their size by the maximum of $R^{-j}$ times the sup norms of Fourier derivatives through order 20, including zero. Denote this size by $|g|_R$. We use smooth tests, and the cutoff in time below does not enlarge this annulus. For unit size, position coefficients are bounded by $C R^{-3}(1+|z|/R)^{-18}$, with an extra $1/R$ for a difference. These bounds follow by Fourier integration by parts. Put $\epsilon=1/\sqrt\beta$.

## 3. Interior spatial variation

Fix a color and suppress it on the left of the identities. In an arc in temporal gauge put
$$
 Z_{i,l}(e)=\epsilon^{-1}\operatorname{Ad}_{W_e(l)}
                \operatorname{Im}(U_e(l)\overline{U_e(l+1)}),
 \qquad Y_{i,l}(g)=R^2\langle d^*g,Z_{i,l}\rangle ,
$$
using the coordinate path from $z_i$ to the base of the lifted link. Define $w_{i,l}(g)$ by
$$
 Q_{i,l}(g)-Q_{i,l+1}(g)=Y_{i,l}(g)+w_{i,l}(g).
$$
Let $D_{i,l}(g)$ be the derivation $\mathcal D_R(d^*g)$ of MP §2 on row $l$ with the same root and color. For bounded smooth tests $\Phi_i$ of absolute value at most one on the rows in the gauge-fixed arc (only spatial differentiation is needed), Haar integration by parts gives
$$
\begin{aligned}
 E_\theta[(Q_{i,l}(r_k^2g)+Y_{i,l}(g)-Y_{i,l-1}(g))\Phi_i]
  &= E_\theta[D_{i,l}(g)\Phi_i+
                  \theta\Phi_i D_{i,l}(g)F+e_{i,l}(g)\Phi_i],\\
 \frac1N\sum_i E_\theta |w_{i,l}(g)| &\le C\epsilon R^3 |g|_R,\\
 \frac1N\sum_i E_\theta |e_{i,l}(g)| &\le C\epsilon R^2 |g|_R .        \tag{4}
\end{aligned}
$$
Here and below the same bounds hold with separate tests of unit size per center. The row $l$ is interior with both adjoining time bonds fixed. The spatial action has its full weight on this row, giving $Q_{i,l}(dd^* g)$. The temporal contributions have opposite signs from varying the first and second arguments of a crossing. Use the frame at $l$ for both and then change the incoming one back to $l-1$. The error includes the Haar divergence of $D_{i,l}$.

For detail on (4), the local expansions of MP §2 are pointwise before taking norms. The face difference less its transported curl has absolute value bounded by $C\epsilon$ times a sum of at most $C(1+|z|)$ terms $1+\beta h_p$ at fixed relative offsets for the face based at $z$. A second chord times a scaled chord is bounded by $\epsilon$ times the sum of their scaled costs. Extra chords cost at most two. A real correction is a squared chord divided by two. A frame mismatch contributes one such product per elementary face in the coordinate strip or per time bond along the path. These estimates also give the bound for the spatial force less its incident sum and for the incoming frame change. They hold for repeated lifts by counting occurrences. Now sum (3) at each offset against the coefficient bounds, costing $O(R)$ for the length factor. This gives the $w$ bound. The force and temporal frame errors have the extra $1/R$ from $d^* g$, and even the pointwise divergence is at most $C\epsilon R^2 |g|_R$ by counting differentiated path links. This gives the $e$ bound. The use of (3) here costs no factor in $N$.

## 4. Contacts and the time Green function

For another unit test $q$ at the same row define the matrix of color derivatives
$K_{ij}=D_{i,l}(g)Q_{j,l}(q)$, with derivative colors as rows. Then
$$
\begin{aligned}
 \frac1N\sum_i E_\theta\big|K_{ii}
             -R^4\langle d^*g,d^*q\rangle I_3\big|
      &\le C |g|_R\{R^{-1}(R/s)^6+\epsilon R\},\\
 \frac1N\sum_{ij} E_\theta |K_{ij}|
      &\le C |g|_R(R^{-1}+\epsilon R).                            \tag{5}
\end{aligned}
$$
Use any fixed matrix norm. To check this, first differentiate the face as in MP §2. In its leading incidence term sum over faces before taking absolute values. At the lifted link $e$ from center $j$ the rotation multiplying each incidence is the same. The resulting factors are $(d^*q)(e)$ and all $(d^*g)(e')$ from $i$ at this same physical link, with a relative rotation. At $i=j$ the identical lift gives the displayed scalar. A displaced copy by $su$ costs at most $C R^{-1}(1+s|u|/R)^{-9}$ by the two coefficient bounds and summation over $e$. For the full sum use
$$
 \sup_{\text{physical bond}}\sum_{i,\ \text{lifts at }i}
                      |(d^*g)(e')|\le C R^{-4}|g|_R ,              \tag{6}
$$
where the lifts in the sum represent that bond. The centers and all their periodic translates are $R$-separated in the cover. This yields the leading second bound of (5) because $\|d^*q\|_1\le C/R$.

For the differentiated-face error sum over actual links at a face with relative base $z$ at $j$. The prefix errors and derivatives of its coordinate frame cost $C\epsilon$ times at most $C(1+|z|)$ translated terms as in (4). For a frame derivative this uses $\epsilon$ times the scaled marked chord for each occurrence. Multiply by $R^4$, (6) and the envelope on $q$. Sum and average over $j$ by (3). This is at most $C\epsilon R |g|_R$, proving both errors. The same estimates allow bounded tests multiplying these terms. They do not require comparing colors at distinct centers.

For a row $l_0$ take a smooth even cutoff $\chi$ equal to one on $[-1/16,1/16]$ and zero outside $(-1/8,1/8)$. Use the test sequence on the lift of time
$$
 g_j=\chi(j/t)G_j f_0,\qquad G_j(k)=\frac{e^{-|j|\omega(k)}}{2\sinh\omega(k)},
 \qquad \omega=2\operatorname{arsinh}(r_k/2),                       \tag{7}
$$
where $|f_0|_R\le1$. Use (4) at $l=l_0+j$ with $g=g_j$ and the **same** $\Phi_i$ for all $j$. The gauge can cover the whole window with its immediate neighbors. With $H_t$ the positive second difference in the lifted time index, one has
$$
\begin{aligned}
  (H_t+r_k^2)g_j&={\bf1}_{j=0}f_0+b_j,\qquad
       \sum_j |b_j|_R\le C e^{-c_2 t/R},\\
  |g_j|_R&\le C R e^{-c_2 |j|/R},\qquad
  |g_{j+1}-g_j|_R\le C e^{-c_2 |j|/R}.                             \tag{8}
\end{aligned}
$$
In fact the uncut identity follows from $2+r_k^2=2\cosh\omega$ and the jump at zero. Fourier derivatives on the annulus after rescaling preserve the exponential bounds with a smaller exponent. In the commutator with the cutoff, a first difference of the cutoff costs $C/t$ times a first difference of $G_j$, and a second difference costs $C/t^2$ times $G_j$. Sum on the transition region to get (8) for $t/R$ sufficiently large. A zero extension makes the identities exact also at the edge.

Use $Y=Q_l-Q_{l+1}-w_l$ in (4), and sum by parts in $j$. The $e$ error costs $C\epsilon R^2\sum |g_j|_R$, and the $w$ error costs $C\epsilon R^3\sum |g_{j+1}-g_j|_R$. Thus
$$
 \begin{aligned}
 E_\theta[Q_{i,l_0}(f_0)\Phi_i]
  ={}&\sum_j E_\theta[D_{i,l_0+j}(g_j)\Phi_i+
                      \theta\Phi_i D_{i,l_0+j}(g_j)F]\\
     &-\sum_j E_\theta[Q_{i,l_0+j}(b_j)\Phi_i]+\delta_i ,
       \qquad \frac1N\sum_i|\delta_i|\le C\epsilon R^4 .            \tag{9}
 \end{aligned}
$$
The notation $b_j$ in (8)–(9) is a test, unrelated to the observed row $b$. Taking absolute values before summing the first differences of $w$ would lose a factor of $R$. The terms with $F$ occur only on the two observed rows. By (5), bounded derivatives of $h$, and $\sup|g_j|_R\le C R$, their entire contribution in mean absolute value over the centers is at most $C\theta(1+\epsilon R^2)$.

## 5. Removing the window boundary and comparing a single cell

Assume $\epsilon R^4\le1$. Let $M$ be the supremum, over row, color and tests of unit size, of the average over $i$ of $E_\theta|Q_{i,l}(f_0)|$ in that component. This is finite at each cutoff by (2) of MP and the coefficient bound. To make the absolute value independent of a gauge choice one may take the Euclidean norm of the three-vector in this supremum. Take in (9) $\Phi_i=x/\sqrt{1+x^2}$ with $x$ the chosen scalar component of $Q_{i,l_0}(f_0)$. Then $x\Phi_i\ge |x|-1$, the test and its derivative are bounded by one, and its derivative term in (9) costs at most $C$ in the average by (5) at zero lag. The boundary costs $C e^{-c_2 t/R}M$. Sum the component inequalities, then take the supremum using the vector version. The norms are gauge invariant so any interior window can be used, even if it crosses the time origin. For sufficiently large $t/R$ this proves $M\le C$ by absorption. This argument avoids a bound on the full density of the tilt or a factor growing with the cutoff in the boundary error.

Now choose one common temporal gauge window containing both observed rows and all layers within $t/8+2$ of them along the shorter arc. Its length is at most $3t/4+4<t$ for large $t$. Gauge fixing changes no value of $F$. Apply (9) to each of the six entries of $X_i$ using as $\Phi_i$ any smooth function of $X_i$ with sup norm and first derivatives at most one. The first line of (5) identifies the scalar derivative contacts. In the period $T$ both measured rows lie within the plateau for a window centered at either one, when $T/R$ is large. In period $v$ the second row is outside that window. Define the covariance matrix
$$
 \Sigma=\begin{pmatrix}\sigma_R&\tau_R\\ \tau_R&\sigma_R\end{pmatrix}
                       \otimes I_3,\quad
 \sigma_R=G_R(f,f),\quad
 \tau_R=\begin{cases}
       G_R(f,e^{-u\omega}f)& (t=T),\\
       0 &(t=v),
       \end{cases}                                                  \tag{10}
$$
where $G_R(f,g)$ is the **spatial covariance** of MP §4. Indeed $R^4\langle d^*G_j f,d^* f\rangle=G_R(f,e^{-|j|\omega}f)$ for the multiplier in (7). The boundary term of (9) was bounded above. Hence for each component $a'$,
$$
 \frac1N\sum_i\left|
    E_\theta\left[X_{i,a'}\Phi_i-\sum_h\Sigma_{a'h}\partial_h\Phi_i\right]
                 \right|
 \le C\{\theta+\epsilon R^4+(R/s)^6+e^{-c_2t/R}\}.                  \tag{11}
$$
Only the common gauge for these six entries enters the proof. No unprojected trace replaces the periodic measure.

## 6. A fixed separation of the tilted means

Let $Z$ be an independent Gaussian vector of covariance $\Sigma$. To compare the mean of $h$, interpolate $E_\theta E_Z h(\sqrt w X_i+\sqrt{1-w} Z)$ from $w=0$ to 1. Differentiating for $0<w<1$ and using ordinary Gaussian integration by parts on $Z$ gives the residuals on the left of (11) with
$\Phi_i(x)=E_Z[\partial_{a'} h(\sqrt w x+\sqrt{1-w}Z)]$, summed over $a'$ and divided by $2\sqrt w$. These functions and their derivatives have absolute bounds, independent of $w$. Integrate the bound and use bounded continuity at the endpoints. It follows that
$$
 \left|N^{-1}E_\theta F-
           [(1+2\sigma_R)^2-4\tau_R^2]^{-3/2}\right|
       \le C\{\theta+\epsilon R^4+(R/s)^6+e^{-c_2 t/R}\}.            \tag{12}
$$
The determinant follows by diagonalizing the two-row covariance in each color. Under $p=Rk$, $\sigma_R$ has a strictly positive finite limit, and the short-lag $\tau_R$ has the same limiting integrand with the factor $e^{-|p|/2}$, by MP (14) or direct substitution on this annulus. The projected profile converges since the support avoids zero. Thus for all large $R$ the Gaussian answer in period $T$ exceeds that in period $v$ by at least a fixed $\Delta>0$.

Choose $\theta_0>0$ small, then require $t/R,s/R$ sufficiently large and $\epsilon R^4$ sufficiently small, all by **absolute** choices, to make each error in (12) at most $\Delta/4$ for $0\le\theta\le\theta_0$. In (2) use the unweighted short law and integrate the log moment generating function of $F$ under the long law from zero to $\theta_0$. Its derivative is precisely the tilted mean. This gives $\log A\ge \theta_0\Delta N/2$, proving (1). In particular the argument never pays an error proportional to $\exp(\theta_0 N)$.

One can replace the middle period $T$ by **any** integer at least a sufficiently large fixed multiple of $R$ and still take $v=2T-R$. The two lengths only enter (8), the two placements in (10) and the choice after (12). Consequently the bound holds even for a fixed large ratio $T/R$ at arbitrarily large spatial aspect. Also $\log\operatorname{Tr}(T_s/\lambda_0)^R\ge\log A$ by positivity of the transfer, monotonicity of normalized traces and their lower bound one. Here $T_s$ denotes the spatial transfer, distinct from the integer period.

**Limits of the result.** Equation (1) directly separates the ordinary circles, including the cancellation of an arbitrary common energy shift or constant multiplicity. It is a lower bound in a fast weak-coupling regime. At fixed physical period first, $\beta/m^8\to\infty$ would suffice for its use with the specified logarithmic wait. Neither that tuning nor a superpolynomial obstruction to $A$ at a fixed interacting witness has been proved. In (9) the remaining error is a **signed** sum of temporal differences and spatial force errors tested in a tilted law. Its absolute estimate grows as $R^4/\sqrt\beta$. Extending the argument requires controlling those correlations or changing probes. The second shape cost, total continuum matching and the interacting gap are open.
