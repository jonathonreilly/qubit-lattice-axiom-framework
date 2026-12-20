# PF100. Where the full Wilson common-field integral accumulates

20 December 2026 UTC. Working argument from 71f722725. Independent review open. No physical or empirical calibration.

Use the supplied isotropic four-dimensional SU(2) Wilson torus with probability Haar, action $\beta\sum(1-\operatorname{Re}U_p)$ in quaternion notation, even spatial side $s$ and **full** transfer $R=T/\|T\|$ with temporal gauge integration. In [CG98 (1)](comparison98.md) keep the true coupling. Write $I_u$ for its integral through precision $u$, so
$$
 I_0=0,\qquad I_\beta=2\log\operatorname{Tr}R^B-\log\operatorname{Tr}R^{2B}.
$$
Take $s\to\infty$ first at fixed $\beta,B,u$ as in [OC99 §1](opposite99.md). Suppose $\beta,B\to\infty$, even $6\le B\le\beta^{1/500}$, $0\le u\le\beta$, $Bu/\beta\to a\in[0,\infty]$. Then
$$
 \boxed{\displaystyle
 B^3\lim_s s^{-3} I_u \ \longrightarrow\
 P(a)=\frac{3}{2\pi^2}\int_0^\infty x^2
 \log\frac{1+(2a/x)\coth(x/2)}{1+(2a/x)\tanh(x/2)}\,dx .}       \tag{1}
$$
At infinity use the pointwise limit. Thus $P(0)=0$, $P(\infty)=\pi^2/8$ and **every** finite positive $a$ gives a strictly intermediate fraction. This resolves the two different powers of $B$ in [AF99 (2)](anchors99.md) on a smaller growing window. It gives the limit on intervals by subtraction. Neither the rate at fixed coupling nor a spectrum in physical units follows.

## 1. The diagonal integral

Let $M$ be the unnormalized Wilson measure of period $2B$. At seams $0,B$ from row $j$ to $j+1$, transport the latter by the crossing temporal links to the former. Write $A_i$ for the two sums of adjacent spatial rows in their respective frames. Apply an independent Haar vertex gauge $F_i$ at each seam, acting by $(F A)_{xy}=F_x A_{xy} F_y^{-1}$. Use a single array $y$ of four real readings per spatial edge. With $\phi_v$ the density of $N(0,vI)$ on that array, put
$$
 Y=\int dy\ \sqrt{\int M(d\omega)\,dF_1\,dF_2
       \prod_{i=1}^2 \phi_1(y-\sqrt u F_i A_i)} ,
 \qquad I_u=2\log Y-\log Z_{s,2B}.                                \tag{2}
$$
This is [EH98 §1](entropy98.md) after standardizing the Gaussian, including the likelihood normalization. At zero it holds directly. Different $y$ on the two seams would change the problem.

Use open spatial tiles of side $L=\lfloor\beta^{1/100}\rfloor$, $V=L^3$, retaining the whole time circle, first on multiples of $4L$. Put $J=\log(2\beta)$, $\lambda=\sqrt\beta$, $t=u/\beta$. We use [TP65 §§1–4](pressure65.md) in its **ordered axial tree** coordinates. On one tile, scaled free spatial logs extended by zero on the tree are $a_j$, and temporal links are $g(v_{j,x})h_j$ with $g(z)=\exp(z/\lambda)$, $v$ zero at the root, $h_j$ the root link and $O_j=\operatorname{Ad}(h_j)$. Write $z$ for all free triples and $A$ for the forward gradient on rooted functions. The linear reference energy is
$$
 Q_O=\tfrac12\sum_j\big(\|\operatorname{curl}a_j\|^2+
                  \|a_j+A v_j-O_j a_{j+1}\|^2\big).
$$
The tree variables integrate to one by gauge invariance, also in (2) by absorbing the frame change into the $F_i$. Links between tiles retain product Haar reference. Let $J_I$ be the one-tile integral for identity roots including the constant densities $c_\beta=(2\pi^2\lambda^3)^{-1}$ per free triple. By TP65 (6),
$$
 \left|\lim_s s^{-3}\log Z_{s,2B}-V^{-1}\log J_I\right|
   \le C B(J/L+L/\lambda+L^2/\beta)=o(B^{-3}).                    \tag{3}
$$

Let $\Pi$ project imaginary edge arrays off gradients and vanish on real parts. Write $q_j=\Pi a_j$. Integration of the $v_j$ leaves transverse modes with energies
$\frac12\sum_j(\mu|q_j|^2+|q_j-O_jq_{j+1}|^2)$
as in TP65 (4)–(5). For $p=\pi l/L$ with $l\in\{0,\ldots,L-1\}^3$ the spatial multiplicity is $n_l=(\#\{i:l_i>0\}-1)_+$ and $\mu=4\sum\sin^2(p_i/2)=4\sinh^2(\omega/2)$. There are three colours and no transverse zero mode.

## 2. The linear diagonal integral

For identity roots observe $\sqrt t(q_j+q_{j+1})$ at $j=0,B$ with separate unit noises. Denote their joint centered density by $p(r_1,r_2)$. For such a centered Gaussian symmetric under interchange, let $C_\pm$ be the covariances on the normalized sum and difference. Orthogonal change of variables gives
$$
 2\log\int \sqrt{p(r,r)}\,dr
     =\tfrac12\log(\det C_+/\det C_-)=:D_L(t).                     \tag{4}
$$
Here $D_L$ uses the unpenalized reference. On each transverse scalar mode
$$
 C_+=1-t+t\coth(\omega/2)\coth(B\omega/2),\qquad
 C_-=1-t+t\coth(\omega/2)\tanh(B\omega/2).
$$
Indeed the inverse of $2\cosh\omega$ minus the two time shifts on the line has entries $e^{-\omega|j|}/(2\sinh\omega)$ by substitution. Sum the images at period $2B$ for the two adjacent-row sums. Their lag zero covariance is $\coth(\omega/2)\coth(B\omega)-1$ and at lag $B$ it is $\coth(\omega/2)/\sinh(B\omega)$. Other directions have unit noise only.

The sum (4) is increasing in $t$. Each term is bounded by $\log\coth(B\omega/2)$. On scaling $x=B|p|$, mesh $\pi B/L\to0$, this majorant has an integrable logarithmic singularity and exponential tail. The number with $B\omega\le r$ is at most $C(Lr/B)^3$ by the lower linear bound on $\omega$ and omission of zero. Dyadic shells below any small $r$ have normalized total $O(r^3(1+|\log r|))$ and unit shells above a large $r$ have exponentially small total. On the remaining annulus the sums are Riemann sums with multiplicity two off the coordinate planes. Thus $B^3D_L(t)/V\to P(a)$, with six scalar components and the half in (4). At infinity expand $\log\coth(x/2)=2\sum_{m\ {\rm odd}}e^{-mx}/m$ to get the stated value. These limits are unchanged if $t$ is divided by $1+o(1)$.

## 3. Removing the longitudinal mean

Suppose all triples have length at most $R_0=\beta^{1/12}$. On one seam the linear imaginary part of the sum before the common gauge, in scaled coordinates, is $b=a_j+O_j a_{j+1}-A v_j$. Choose $k$ rooted by $2Ak=(1-\Pi)b$. Multiplication on the left at the tail by $g(k_x)$ and on the right at the head by $g(-k_y)$ removes precisely that gradient at first order. This changes no common gauge integral because the same shift is absorbed by Haar at every vertex, conditional on all links. Apply the shift on crossing edges too, using the two tiles' endpoint values. The bound
$\max|k|\le C\sqrt L\|b\|_2\le C L^2 R_0$
uses paths of length at most $3L$.
By telescoping unit products and Taylor's bound, before the remaining common gauge the standardized internal means are
$$
       2\sqrt u\,{\bf1}+\sqrt t(q_j+O_j q_{j+1})+e_j,\qquad
       \|e_j\|_\infty\le C L^4 R_0^2/\lambda=:\epsilon.             \tag{5}
$$
The constant array here is the identity quaternion on every edge. The sup norm is over edges. In the lower bound below we use $O_j=I$ in **both** $k$ and the linear comparison when $|h_j-1|\le\beta^{-1}$. The additional $O(R_0/\beta)$ term fits (5). Interior action errors per face are $O(R_0^3/\lambda+R_0^4/\beta)$ by TP65 (8), also allowing those small rotations. The absolute log Haar density relative to $c_\beta$ is $O(R_0^2/\beta)$ on the chart.

## 4. Upper bound including the winding

Delete crossing faces from the action. For each crossing observation replace both densities by the envelope $\sup_{|m|\le 2\sqrt u}\phi_1(y_e-m)$ in four dimensions. Its integral is at most $C(1+\sqrt u)^4$ by radial integration. This costs $O(L^2J)$ in log per tile, then the remaining integrals factor over tiles.

On a tile call any internal plaquette with $\beta h_p>\beta^{1/15}$ bad. The square-root integral of the part with at least one bad face is at most $\exp(-\beta^{1/15}/2+CVJ)$ by the envelope on **all** internal observations and total prior mass one. This is negligible even relative to $\sqrt{J_I}$, which is at least $\exp(-CBVJ)$ by integrating all triples in unit balls. Here $BVJ=o(\beta^{1/15})$. We used subadditivity of the square root before taking logs. Otherwise every scaled coordinate is bounded by $CL\beta^{1/30}<R_0$ by closing a tree path or transporting a temporal link past the coordinate runs, using at most $3L$ plaquette chords as in TP65 §3.

Apply (5), replacing each internal noise variance by $1+\epsilon$ with log price $O(\epsilon)$ per edge. Indeed the ratio of the shifted unit Gaussian to the broadened one is bounded by $(1+\epsilon)^2\exp(|e|^2/(2\epsilon))$. Use the upper density and action bounds of §3 and extend the Gaussian integral to all coordinates. The total log error so far per tile divided by $V$ is
$$
 O(J/L+B R_0^3/\lambda+\epsilon)=o(B^{-3}).
$$
After integrating temporal deviations the linear observation uses only $q_j,O_jq_{j+1}$. The longitudinal integration factor does not depend on any $O_j$. The likelihood at fixed $y$ averaged over the remaining common vertex gauge is symmetric in the two transverse inputs and invariant under simultaneous global colour rotation. Indeed conjugation of the imaginary parts also fixes the identity and can be absorbed into the vertex variables.

Rotate successive rows to place all winding on one unobserved step. Write $T_0$ for the identity-root Gaussian transverse transfer (including half spatial energy at each end), $A_y$ for its kernel multiplied by the averaged observation density, and $H_y=T_0^{(B-1)/2}A_yT_0^{(B-1)/2}$. The transfer is positive by Gaussian convolution and trace class by the spatial potential with $\mu>0$. The averaged kernel is symmetric Hilbert–Schmidt. Both commute with the common colour rotations. The unnormalized integral at fixed winding is proportional to $\operatorname{Tr}(U H_y^2)$ for a unitary colour rotation $U$, with the same constant for every winding. It is bounded by $\operatorname{Tr}H_y^2$ by positivity of the square. **The bound precedes normalization by a twisted partition.**

Taking the square root at identity now costs the Hilbert–Schmidt norm. By its triangle inequality the integral is at most the average of the norms with one fixed common gauge. Each gives the same integral by rotating $y$. Remove the constant mean, rescale the readings by the broadened noise standard deviation and use (4). Thus the per-tile upper apart from the listed errors is $\sqrt{J_I}\exp[D_L(t/(1+\epsilon))/2]$. Equations (2)–(4) give the upper in (1).

## 5. A lower bound with the same boundary cost

For $a=0$ the upper and nonnegativity suffice. Otherwise $u\ge\sqrt\beta$ eventually. We give details because the tensor norms in §4 can lose an extensive amount under averaging.

In the tree coordinates restrict all root links and all spatial inter-tile links to chord $\beta^{-1}$ of identity. At both seams use the shift in §3 with identity rotations. Restrict the remaining vertex gauges at **all boundary vertices** of every tile to the same balls, separately on each seam. These restrictions cost $O(BL^2J)$ in negative log mass per tile by the three-dimensional Haar ball bound. On each crossing edge integrate $y$ only in the unit ball about $2\sqrt u\,{\bf1}$. The crossing likelihoods and crossing-face weights are then bounded below by a product over tiles of
$$
                \exp[-C B L^2-\|P z\|^2/2].                        \tag{6}
$$
In fact for a crossing spatial face the scaled product chord is bounded by a constant plus the lengths of the incident internal spatial logs, and for a mixed face by a constant plus the two temporal deviations. The crossing observation error before noise is at most a constant plus both endpoint lengths $|k|,|v|$, since $\sqrt u/\lambda\le1$. Squaring and using bounded incidence gives (6). Here $P$ lists all internal boundary logs entering these faces, the temporal deviations there, and both sets of boundary $k$ values. Include their shifts by $B$ with identical coefficients and a large common multiplier. These are **linear** functions of $z$, at most $C B L^2$ scalars. In particular (6) does not charge a free boundary deviation at every interior site. Fixed observation ball volumes cost at most another $O(L^2)$ in log.

In each resulting tile use the Gaussian $Q_I+\|Pz\|^2/2$, with the same constant densities, and denote its mass by $J'$ and its centered joint linear observation density by $p'$ (unit noise). Write $C'_\pm$ for its two blocks. The shift by $B$ preserves this law. We have
$$
 \left|\log(J'/J_I)\right|+
 \sum_{\pm}\left|\log(\det C'_\pm/\det C_\pm)\right|
                      \le C B L^2 J .                              \tag{7}
$$
Here is a direct size check. The linear face vector under $Q_I$ has covariance a projection by the injective face map in TP65 §4. Every coordinate $z_i$ is a signed sum along at most three thin strips of total length $O(L)$, by the linear version of the tree transport, so $\operatorname{Var} z_i\le C L$. The path estimate in §3 therefore gives polynomial variances for the boundary $k$ values. The determinant lemma applied to the added squares gives the first bound. Conditioning by these squares decreases the covariance by rank at most $C B L^2$, hence changes the observed covariances by at most that rank. The unpenalized blocks have norm at most $C L^2$ by §2 and both penalized blocks are at least identity. Apply these bounds to the eigenvalues of the relative covariance to get the second claim. No joint diagonalization of the two blocks is used.

### Compatible readings of the same field

Let $d=\beta^{1/40}$ and, for either of the residual gauges $F$, set
$r_F=F^{-1}y-2\sqrt u\,{\bf1}$
on internal edges. Retain only pairs of gauges $F,H$ for which both residuals have sup norm at most $d$. For each boundary gauge restriction use its normalized Haar law after paying its mass. For these pairs
$$
 \|\Pi(r_F-r_H)\|_2^2
        \le C V L^4 d^4/u,\qquad
 p'(r_F,r_H)\ \ge\
 e^{-C V L^4 d^4/u}\sqrt{p'(r_F,r_F)p'(r_H,r_H)} .                \tag{8}
$$
Indeed put $w_x=H_x^{-1}F_x$. Comparing $w_x(2\sqrt u+r_{F,e})w_y^{-1}$ with $2\sqrt u+r_{H,e}$ gives $|w_x-w_y|\le C d/\sqrt u$ on adjacent vertices. The root is a boundary vertex, so $|w_x-1|\le C Ld/\sqrt u$ throughout. In the difference of residuals, the linear imaginary term from the constant is a gradient $2\sqrt u\,\operatorname{Im}(w_x-w_y)$. The remainder per edge costs $C L^2 d^2/\sqrt u$ by product expansion. Project in the **total squared norm**. For the density comparison, the logarithm of the ratio to the geometric mean of the two diagonals is
$$
 \tfrac14\langle r_F-r_H,[(C'_+)^{-1}-(C'_-)^{-1}](r_F-r_H)\rangle.
$$
Both inverses are contractions, identical off the transverse space. This proves (8) even for a penalty mixing modes.

### Validity of the chart under the two readings

For fixed compatible readings, the posterior Gaussian variance of each scalar $z_i$ is at most $CL$. Its squared posterior mean is at most
$CL(\|r_F\|^2+\|r_H\|^2)$
by the Gaussian regression formula, Cauchy and joint covariance at least identity in the observation space. Hence each mean is $O(L^2d)=o(R_0)$. Gaussian tails and the union bound over $O(BV)$ coordinates give conditional probability at least $1/2$ of the chart $\max|z|\le R_0$ for all sufficiently large $\beta$. Within this chart the likelihood cost in log to restore (5) is at most
$$
            C V\epsilon(d+L^{3/2}R_0+\epsilon).
$$
This follows by expanding the two squared residuals and using the projection norm for each $q$. Restore the action, Haar densities and small root rotations as in §3.

For each $y$, insert (8) with the two separate fit indicators under the square root in (2). The right side factors in the two independent residual gauges. Its square root, apart from the loss, is precisely
$$
        \int dF\,1_{\{\|r_F\|_\infty\le d\}}\sqrt{p'(r_F,r_F)} .
$$
Integrating in $y$ gives the diagonal integral with its sup cutoff, by an orthogonal change and translation for each $F$. The normalized square root of the diagonal is a Gaussian with covariance $C'_+$ by (4). Its lost mass is at most $C V e^{-c d^2/L^2}=o(1)$. Thus each tile contributes at least $\sqrt{J_I}\exp(D_L(t)/2)$ times an exponential loss whose negative logarithm divided by $V$ is at most
$$
 C\left[BJ/L+1/V+B R_0^3/\lambda+
       L^4d^4/u+\epsilon(d+L^{3/2}R_0+\epsilon)\right]=o(B^{-3}).
$$
This includes (6), (7), the posterior and observation cutoffs and all boundary masses. For example $B^4J/L=O(\beta^{-1/500}J)$ and $\epsilon=O(\beta^{4/100+1/6-1/2})$. Equations (2)–(4) prove the reverse bound in (1).

## 6. Discrimination and checks

The limit is also the profile of six real nearest-neighbour Gaussian fields with the spatial zero mode omitted on each slice. Indeed use the same mode sum (4) on a periodic spatial lattice with nonzero Fourier modes. The consistency check at $a=\infty$ uses the full signed coefficient in [WP99](winding99.md). Any proposed early estimate giving $o(s^3/B^3)$ at fixed $Bu/\beta>0$ would fail on Wilson itself in this window. A small terminal estimate at $Bu/\beta\to\infty$ allows a massless field. To test a hidden level, append an independent two-state factor $T(x,y)=e^{K(xy-1)}$ for signs $x,y$, with its own independent common Gaussian coordinate at the same fraction of its coupling. The square-root integrals factor and the added $I_u$ lies between zero and its endpoint, at most $\log 2$ for every size, by the same positive comparison as CG98. Yet the normalized nonconstant eigenvalue $\tanh K$ tends to one as $K\to\infty$. This example changes the model. For a gapped Gaussian with dimensionless mass bounded below, $\omega$ is uniformly positive, so the majorant in §2 gives exponential decay in $B$. None of this calibrates the physical lattice spacing.

[Exact tests](profile100.py) and [output](PROFILE100.txt) compare the diagonal integral with rational cyclic precision matrices, a signed twist, the ordinary-circle posterior and a penalty with noncommuting covariance blocks. They also test changes which lose the asserted identities. They do not control the Wilson remainders or confer independent verification.
