# EX197. What remains of a Wilson magnetic reading after disclosure of the whole exterior

26 December 2026 UTC. Working deduction on [SQ160i](pressure160i.md), [SC160i](transport160i.md), [LS160i](signal160i.md) and their chart, gauge and concentration inputs. We use the ordinary four-dimensional pure SU(2) Wilson action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ with probability Haar. No conditional Gaussian approximation of the full link law is assumed. The result concerns the scaling below and a specified family of readings.

## 1. Statement and use

Let $m\to\infty$ be inverse spacing in fixed units, $m^{2+\epsilon}\le\beta\le m^5$ for fixed $0<\epsilon\le3$, $J=\log\beta$ and $\lambda=\sqrt\beta$. Use periodic rectangles $n=(H,s,s,s)$ with $s\ge H$, $H/m\to\infty$. There is no upper growth restriction on either side. Let $f_m$ be any fixed real product of bounded Lipschitz invariant functions of the **first** slot of [LS160i (1)](signal160i.md), with fixed smooth two-form tests, placements and reflections in a fixed physical box. Finite linear combinations follow by linearity and the triangle inequality. Each reading uses its own free co-closed frame, the small fourth-norm condition and the zero value on infeasibility there. Invariance is under a common color rotation within that reading. Denote the corresponding common three-color infinite Maxwell expectation by $b_f$.

Let $\mathcal E_a$ reveal all links except the links strictly inside a concentric box of physical radius $a$ in maximum norm. Then
$$
 \boxed{\quad
 \lim_{a\to\infty}\limsup_m
 E_n\left|E_n[f_m\mid\mathcal E_a]-b_f\right|=0 .
 \quad}                                                            \tag{1}
$$
The statement includes unconditional convergence. It holds for **all** exterior links, with no regularity of the predictor, in this averaged sense. It is not uniform over boundary values. The smaller conditional sigma fields can vary with $m$. The proof gives a bound by the error in approximating finitely many Maxwell smears by curls of compactly supported divergence-free variations in the interior.

For [MW197](maxwell197.md)'s time difference (1) gives $e=o(1)$ for **any** list of its translates with mutual distances and distance from the prediction row tending to infinity in physical units. Indeed the earlier signs are functions of exterior links and independent private randomness, and the Maxwell difference has zero mean. Jensen for each sign predictor gives a uniform upper by the left expectation at fixed $a$ times a constant, then let $a$ increase. No sum of errors over the list is required.

In particular take $H=2j$, $j/m\sim C_*\log L$, $L=s/m\to\infty$ at **any** rate. Use the TS196 positions with $D/m\to\infty$, $D/H\to0$, $u/m\to\infty$, $u/W\to0$ and $W/H\to0$. The proofs of [MW197 (3)–(4)](maxwell197.md) now give the same lower exponents $6,3,3$ for $P_2,M_N,\mathcal D$, respectively. The matching and (1) replace the tilt and pressure-based predictor steps there. The upper exponents follow from $N=L^{3+o(1)}$ and boundedness. This includes $H/m=O(J)$, where [CP197 (2)](pressure197.md) rules out the spatial pressure premise. The sharper logarithmic upper of MW197 concerns its own calibration. None of these statements uses a match at a moving time.

## 2. Why a local mask suffices

Scale the product to $|f_m|\le1$. At fixed $a$ use
$$
 B_m=\operatorname{sgn} E_n[f_m-b_f\mid\mathcal E_a].
$$
The conditional integral is over interior links only. All exterior-only plaquettes cancel and the remaining plaquettes touch at most a fixed number of further link layers. Thus $B_m$ is a bounded gauge invariant on the boundary layers, including the outside ones. We only use this local version of the mask. The left side before limits in (1) is $E_n B_m(f_m-b_f)$. A Gaussian comparison that moves the boundary by an unknown small amount would not suffice for this mask.

Take $\ell=\lceil C_a m\rceil$ large enough to contain this enlarged box with spare margins, $K=2\lceil J^4\rceil$, $M=K\ell$. Shorten each side at least $M$ to $M$, keeping shorter sides unchanged. Call the resulting periods $n'$, maximum side $N$, minimum side $l$, and volume $V$. For each shortened direction use $K$ cells, reflected successively as in [TP158i §3](tile158i.md). In an unchanged direction use one placement only. Write $k$ for the product of the counts, hence $k=K^4,K^3$ or $1$. All comparison periods have aspect bounded by a fixed power of $J$ and $N/\lambda$ beats every inverse log power. The maxima meet the range of SC160i, including $N\ge\beta^{1/5}$. Let $S$ be the sum of the $k$ copies of $B_m(f_m-b_f)$ with these orientations.

For $k>1$ put $\tau=J^2/k$. We have
$$
        J^2 E_n B_m(f_m-b_f)\le \log E_{n'}e^{\tau S}+O(J).         \tag{2}
$$
The tilted transfer comparison in MW197 §2 uses only the shortened directions, each with covered fraction at least $1/2$. The pressure charge is at most $16V[p(n')-p(n)]$. For four shortened directions use the sixteen corners there. For three, apply [AX158i (4)–(5)](extend158i.md) with time $H\le M$ fixed on the eight spatial corners of lengths $M,2M$. By SQ160i (1) the common pressure is $b_\beta+\kappa/\beta+6I(H)/H$ up to $O(J/V)$. The possibly large thermal term cancels. This proves (2). These are many placements on one field. For $k=1$ we work directly on the unshortened measure.

## 3. The linear coordinates on the comparison rectangle

Here $\lesssim$ allows fixed powers of $J$ and fixed test and box constants. Use [CT158i (2)](torus158i.md)'s constant links $q_i=\exp(a_i/n'_i)$, bounded angles, wrap signs, vertex gauge and ordinary co-closed mean-zero slice. Write $\mathcal L_q$ for the derivative of the plaquette difference $F_{ij}=U_i U'_j-U_j U'_i$ in left increments at $q$, $T=\lambda\|F(q)\|_2$, and $W$ for the isomorphism from Euclidean standard coordinates to this slice with energy $\|\mathcal L_q W(z)\|_2^2=|z|^2$. Use a real standard Gaussian $g$. In SC160i §§3–5 the actual scaled slice is
$$
          W(v),\qquad v=g-h(g),\qquad h=\nabla C/3                 \tag{3}
$$
for the cubic $C$ there. These variables refer to the retained chart. Its weight after factoring out the common bulk term has a bounded integrated second moment for $T\le J^2$, against Gaussian and the remaining angular reference with its quartic decay. More precisely the conditional second moment costs at most $C_0\exp(o(1)(1+T^2))$, integrated as in SQ160i §3 and LS160i §2. The signed chart sum divided by the actual integral has bounded total reference cost. The omitted ordinary mass is $O(e^{-cJ^4})$ using SQ160i (5)–(6), the angular tail and SC160i (7). This is enough even before the tilt of size at most $e^{2J^2}$. For $k=1$ first retain $T\le T_0$ fixed and finally let $T_0\to\infty$ using the same angular tail. No uniform estimate after an arbitrary rare conditioning is invoked.

We record the modifications of LS160i §2 for unequal sides. Remove wraps on each free box. In the ordered powers gauge $Q$ based at a corner, write $O=\operatorname{Ad} Q$ and the corrected constant links as $\exp(b/\lambda)$. Commuting one step past $O_a(m)$ factors pays the chord of one constant plaquette per interchange. Thus
$$
 \|b\|_\infty\le C_a T m/\sqrt V,\qquad
 \|O-I\|_\infty\le C_a m/l .
$$
Use a box-local initial rotation, discarding an overall color rotation. In the LS160i expansion the log errors after scaling cost $\lesssim N\|b\|_\infty/\lambda$ in fourth norm. The free potential bound uses the row $4/3$ norm of the inverse gradient and SC160i (2). Indeed $W(g)$ against a rotated row has standard deviation at most a log power, $\|W(h(g))\|_4\lesssim N/\lambda$ off the Gaussian exception by SC160i (5) and the quadratic moment bound there, and $\|b\|_4\le C_a T m^2/\sqrt V$. The same contraction as LS160i (4) absorbs $\lesssim N/\lambda$ times the unknown potential supremum. This gives the specified feasible frame and replaces its scaled logs by the free co-closed projection of $O W(g)+b$ at fourth-norm cost $\lesssim N/\lambda$. All events here hold except for Gaussian probability $O(e^{-cJ^4})$ using the log powers in LS160i §2, uniformly over the polynomial number of links and placements. The projection leaves the curl unchanged. For a smear $w$ use $\|d^*w\|_{4/3}=O(1)$ and $\|d^*w\|_1=O(m)$. The deterministic background costs at most $C_a Tm^2/\sqrt V=o(1)$, since $V\ge M^3H$ when three sides are shortened, $V=M^4$ when four are shortened, and $T$ is fixed in the last case.

For a face with endpoints $x,y$ put $\mathcal U F=Q(x)FQ(y)^{-1}$, a real isometry. With the placement's ordinary pullback understood, the linear replacement for each vector is
$$
            Z(g)=\langle w,\operatorname{Im}\mathcal U
                                     \mathcal L_q W(g)\rangle .     \tag{4}
$$
Indeed by endpoint covariance this derivative is the derivative at the corrected links on the rotated variations. Replacing those links by identity costs $O(\|b\|_\infty/\lambda)$ in operator norm by the explicit four-link formula in CT §2. On $\|W(g)\|_4\lesssim N$ the resulting second-norm error is $\lesssim N^2 m/(\lambda\sqrt V)=o(1)$. One may take the reflected linear test in the original orientation after taking the ordinary curl, since incidence commutes with pullback. Integer offsets of faces are retained. The replacement errors are uniform $o(1)$ per placement. In these bounds a fixed log power can multiply $N/\lambda$. It cannot multiply $m/l$, which may tend to zero arbitrarily slowly.

The map to the full list of (4) has operator norm bounded by a constant depending only on the fixed tests, since $\mathcal L_q W$ is an isometry and the tests from distinct cells have disjoint supports. Its single-cell covariance tends uniformly in the retained angles to the Maxwell covariance of LS160i §1. To see this, $\mathcal L_q W(\mathcal L_q W)^*$ is an orthogonal projection even on a thin rectangle. Endpoint rotations in the tests cost $O_a(m/l)$. At frequencies $|u|\le(ml)^{-1/2}$, $u_i=e^{ip_i}-1$, there are at most $CV/(ml)^2$ modes and the squared norm of a normalized test coefficient is $\le C_f m^4/V$. At other frequencies $\|(\mathcal L_q-\mathcal L_1)/|u|\|\le C\sqrt{m/l}$ in symbol, since each link differs from identity by $O(1/l)$. On the slice the identity symbol divided by $|u|$ is isometric, so its range projector changes by $O(\sqrt{m/l})$ by the Gram inverse formula. The identity-link sums converge by the same rescaled Riemann sums as [LC158i §4](local158i.md), with every mesh at most $2\pi m/l$ and smooth-test tails uniform by summation by parts. This proves the covariance claim without a fixed-aspect inverse estimate at small frequencies.

## 4. Keeping exact exterior information

Fix $\zeta>0$. On each cell choose a fixed finite list of real smooth compactly supported coexact one-forms in the interior of the radius-$a$ box. Choose $a$ large enough that their curls approximate the Maxwell projections of all test profiles in second norm to within $\zeta$. Indeed for a test $\varphi$ the projection has Fourier formula $dd^*(-\Delta)^{-1}\varphi$. Remove a shrinking ball at zero and smoothly truncate high frequencies in the potential. Its inverse transform is then Schwartz. Cut it off in space at increasing radii in the second Sobolev norm. This proves the assertion by taking $d^*$ and then $d$, including for pulled-back tests. Retain an independent basis of the finite curl span. Include all three colors.

For each compact potential $\chi$ sample $\chi(x/m)$ in cell coordinates and take the ordinary lattice $d^*$ to obtain $z$. It has mean zero and is co-closed exactly, with support strictly inside the box including an extra layer. Thus it belongs to the slice. Use $W^{-1}z$ as a direction in the standard coordinates. Its squared norm is $\|\mathcal L_q z\|_2^2$, tending to the squared curl norm by finite differences and $\|(\mathcal L_q-\mathcal L_1)z\|_2=O_\chi(m/l)$. Indeed $z$ is of size $O_\chi(1/m)$ and $\|z\|_2=O_\chi(m)$. The same statement holds for all inner products and for testing against (4), accounting for the endpoint rotations. Distinct cells give orthogonal subspaces by disjoint support of the linearized faces. Denote by $P$ the orthogonal projection onto their sum and $Q_0=1-P$. Then for every cell
$$
        E_g|Z(Q_0 g)|^2\le C_f\zeta^2+o(1) .                       \tag{5}
$$
This follows by subtraction of the finite Gram projection from §3's full covariance. It applies component by component, with the $o(1)$ at fixed approximation. The common standard Gaussian makes $Z(Pg)$ independent across cells. The masks can still depend on those coordinates through $h(g)$ in (3). The next step removes this dependence in a comparison of measures, without perturbing the observed boundary.

Use the convex open set
$$
 \mathcal B=\{\|Wg\|_4<J^{b_1}N,\quad |Pg|<J^{b_2}\}
$$
with sufficiently large fixed powers. The Gaussian complement costs $O(e^{-cJ^4})$ by SC160i (2),(5), Gaussian concentration and the polynomial-in-$J$ rank of $P$. This set can be used after Cauchy against the retained density. Put $D(z)=Dh(z)$, linear in $z$. By SC160i (2) and symmetry of the cubic,
$$
 \|D(z)\|_{\rm op}\lesssim \|Wz\|_4/\lambda,\quad
 \|D(z)\|_{\rm HS}\lesssim N|z|/\lambda,\qquad
                  \|Wz\|_4\lesssim |z|.
$$
The first uses the fourth Schatten estimate. Solve in the range of $Q_0$ for $y$ by
$$
          y-Q_0h(y)=Q_0(g-h(g)),\qquad
          S_0(g)=Pg+y=g+\delta(g).                                 \tag{6}
$$
Writing $y=Q_0 g+\delta$, the equation is $\delta=Q_0(h(y)-h(g))$. On the unit ball for $\delta$, all intermediate fourth norms are $\lesssim N$ and $|y-g|\le1+|Pg|$. The right side maps the ball strictly inside itself and is a contraction. Thus $|\delta|\lesssim N/\lambda$. Differentiating,
$$
     D\delta=Q_0[D(y)(D\delta-P)+D(y-g)] .
$$
Here $D\delta$ denotes the Jacobian of the correction. Since $\|D(y)P\|_{\rm HS}\le\sqrt{\operatorname{rank}P}\|D(y)\|_{\rm op}$, absorption gives $\|D\delta\|_{\rm HS}\lesssim N/\lambda=o(1)$. The same small Lipschitz bound holds on the convex set. Both $I+\delta$ and $I-\delta$ are injective there.

For standard Gaussian measure $\gamma$ the restricted pushforward $\nu=(S_0)_*(1_{\mathcal B}\gamma)$ satisfies
$$
 \int (d\nu/d\gamma)^2\,d\gamma
 =\int_{\mathcal B}\frac{\exp(g\cdot\delta+|\delta|^2/2)}
                          {\det(I+D\delta)}\,d\gamma(g)
 \le \sup_{\mathcal B}\frac{\exp(|\delta|^2)}
                             {\det(I-(D\delta)^2)}\le 1+o(1).       \tag{7}
$$
For the first inequality change variables by $g-\delta(g)$, retaining its Jacobian. All determinants are positive by the small operator bound, and the log of the last determinant costs at most $2\|D\delta\|_{\rm HS}^2$ by the power series. This avoids any trace-norm estimate for the first derivative. All estimates are uniform over the retained backgrounds.

A boundary link in the chart uses $W(v)$ there, and $W(Pv)$ vanishes there **exactly**. By (6) it therefore uses only $W(y-Q_0h(y))$, the original angles, signs and vertex variables. In particular every bounded measurable mask can be evaluated from these data with no continuity estimate. Under a new standard Gaussian for $S_0(g)$ this function of $y$ is independent of the preserved $Pg$. Extend it by the same boundary prescription to all $y$, with any bounded measurable value if needed. The comparison concerns the expectation of a tilt. It does not assert conditional independence under Wilson.

## 5. The transfer of the masked product

Let $F$ be the bounded Lipschitz function of the vector list in each orientation giving the product. Scale it to the same unit bound. Since on the good set all frames are feasible, use §3's replacement of $f_m$ by $F(Z(g))$. Set
$$
      S_0'=\sum_i B_i\,[F_i(Z_i(Pg))-b_f],\qquad
      R_0=\sum_i |Z_i(Q_0g)| .
$$
Here $B_i$ are the actual boundary masks from the chart. On the retained good set $S\le S_0'+C_f R_0+k\,o(1)$. By (5) the Gaussian mean of $R_0$ is at most $k(C_f\zeta+o(1))$. The Lipschitz constant is at most $C_f\sqrt k$ by the collective operator norm in §3. For any fixed $c>0$, Gaussian concentration gives
$$
        \log E_g e^{c\tau R_0}
        \le c\tau k(C_f\zeta+o(1))+C_{f,c}k\tau^2 .
$$
Under the new standard Gaussian for $S_0(g)$, condition on $y$. The absolute value of each conditional mean in $S_0'$ is at most $C_f\zeta+o(1)$ by (5), §3 and the unit mask bound. The centered terms are independent across cells and bounded by four. The same exponential upper thus holds for $S_0'$ using the elementary bounded-variable moment bound, uniformly in $y$. Cauchy and (7) transfer it to the original Gaussian restricted to $\mathcal B$ with at most an additional $o(1)$ and a fixed multiple on the quadratic term. This step uses the full mask, including any common dependence across the cells.

For $k>1$ apply Cauchy first to the chart density, then to the two exponential factors on the good set. The discarded contributions are negligible by §3 because the original marked product in the exponent is bounded. Integrating the uniform bounds gives
$$
       \log E_{n'}e^{\tau S}\le
          O(1)+J^2(C_f\zeta+o(1))+O_f(J^4/k).
$$
Use (2), then take the cutoff limit. For $k=1$ work directly. The mean absolute residual from (5) costs $O_f(\zeta)+o(1)$ by Cauchy and the bounded second moment on $T\le T_0$. The normalized chart density at bounded $T$ differs from its Gaussian reference by $o(1)$ in first norm on the retained domain by SC160i §5, SQ160i §3 and LS160i §2. More explicitly the inner angular domain with disjoint signed charts has asymptotically full probability, and on each such background the normalized conditional density of $g$ tends to one in first norm. Masked functions are bounded. Also (7) and $\gamma(\mathcal B)\to1$ imply $\|d\nu/d\gamma-1\|_2=o(1)$. Thus the new independent-coordinate expectation of $S_0'$ applies up to $o(1)$. Integrate, let $T_0$ increase and use the integrable angular tail. This gives the same bound, with the residual's integrated second-moment constant uniform by §3. The choices of approximation only affect the vanishing errors at fixed $\zeta$. Let $\zeta\downarrow0$ and use nesting of the exterior sigma fields to obtain (1).

**Decision.** The global compact pressure term of CP197 (2) can dominate the spatial estimate even though the full exterior predictor vanishes for these readings. Retain the direct conditional test for probing a candidate matched branch. Its proof here relies on $N/\sqrt\beta$ beating fixed log powers and on the identified curl covariance. At logarithmic growth of $\beta$ in $m$ neither input has been obtained. In particular low relative entropy of one global chart, by itself, would not protect an arbitrary exterior mask. The sector identified here defeats every proposed uniform late contraction through its power tail. It leaves additional sectors, the interacting identification and the general problem open.

[Finite diagnostics](exterior197.py) test the coordinate separation, transformed determinant, low-mode projector and failure of discarding the nonlinear mask dependence. Same-family working checks only.
