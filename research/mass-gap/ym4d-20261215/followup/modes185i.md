# WM185i. Many slow directions after pinning a typical row

23 December 2026 UTC. OpenAI Codex. Working argument, including use of earlier unverified estimates. Consider the actual conditional laws in [SP185i §3](speed185i.md). Use the ordinary four-dimensional isotropic SU(2) Wilson torus with half trace, probability Haar, even spatial side $s$, even period $n$, $N=3s^3$. Take a deterministic subset of the spatial links of row zero, possibly all or none, and condition on its **ordinary values** $z$. Gradients use free links with their unit round metrics.

## 1. A lower on multiplicities

Fix $0<\eta<1$, $1/2<\xi<1/2+25/849$. Take large $\beta$, $J$ the dyadic floor of $\beta^\xi$ and $s,n\ge64J$. Use the short motion and score inputs specified in §2. With probability at least $1-\eta$ over $z$, there is a subspace of centered gauge invariant readings of dimension at least $c\,s^3 n/J^4$ on which **both** inequalities hold:
$$
 \boxed{\begin{aligned}
 E_z\sum_e|\nabla_e F|^2&\le C_\eta(\beta/J^2)E_z F^2 ,\\
 \sum_e E_z\operatorname{Var}_e F &\le C_\eta J^{-2} E_z F^2 .
 \end{aligned}}                                                       \tag{1}
$$
Here $E_z$ is expectation with the pins held fixed, $\operatorname{Var}_e$ conditions on all links other than $e$, and constants can depend on $\xi$. The uncentered local functions producing the space are invariant even before the pinning. The conclusion is for each choice of subset with a uniform probability estimate. It does not require a simultaneous good event for all subsets.

The first bound gives at least that dimension of nonconstant eigenfunctions below or at $C_\eta\beta/J^2$ for the negative continuous Langevin generator of the free links, by elliptic compactness and min-max. The second gives at least that rank below $2C_\eta/J^2$ in the spectral projection off constants for $\sum_e(I-P_e)$, $P_e$ the exact conditional averages. For positive single-site short diffusion updates the same form bound follows from the first line and $1-e^{-x}\le x$. Thus the small relaxation rate cannot be attributed just to conditioning on exceptional rows or to one nonlocal winding. At $\xi=9/17$ the two thresholds have orders $\beta^{-1/17}$ and $\beta^{-18/17}$. These are auxiliary operators. Section 4 tests the part actually seen in the physical endpoint.

## 2. Enough local witnesses

Use [PE173i §§2,4](edge173i.md)'s $Q,D_\alpha,s_\pm$ and the changes to their estimates in [FS181i §4](score181i.md) and [TR181i §§1,5](thin181i.md), on these **finite tori**. Here are the precise inputs and where they enter.

* Use a box away from the pins, with central time called 0 locally. The starting motion $D_\alpha$ has zero divergence. Its height-$J$ extension has total action-minus-divergence score $s_\alpha=s_{+,\alpha}+s_{-,\alpha}$ with $E|s|^2\le C$ by [JM173i (1)](adapt173i.md) in the extended range. The moved links and coefficients fit in the enlarged box of PE §4, allowing margins $o(J)$ and including the affected faces. All estimates in this list use the original **unconditional** law.
* The one-row three-vector $Q$ satisfies $|D_\alpha Q_0|\le C$, $E\|D Q_0-I\|=o(1)$, and $E|Q_l-Q_0|^2\le Cl/J$ in the common temporal frame for $0\le l\le J$, by [LM173i (1)–(2)](motion173i.md) with the extended path bounds. Only radial scalar differences are used below.
* We use also $E\|\nabla Q_0\|_{\rm HS}^2\le C\beta/J$ on the spatial row. Indeed the first-derivative calculation of LM173i §§2–3 for $\epsilon Q_0$, $\epsilon=\beta^{-1/2}$, gives $C(J^{-1}+\epsilon^2 J^{1-1/8})$ with the averaging length $\lfloor J^{1/8}\rfloor$ specified in TR §5. The squared loads of the inner words sum to $O(1/J)$. The outer connector derivative retains the difference $A_z$ in [LM152i (7)–(8)](motion152i.md) with squared second norm at most $C\epsilon^2 J^{1-1/8}$ from that averaging. The three error powers $3/2+2/8,1+2/8,2-1/8$ in FS §4 are all below $1/\xi$. Thus $\epsilon^2 J^{2-1/8}\le C$. At any field the derivative norm is polynomial in $\beta,J$ by the word lengths $O(J)$ and bounded total absolute weights before scaling.

Pack $M\ge c_0s^3 n/J^4$ disjoint boxes with spacing $16J$ in all four directions, leaving the pinned row outside. For example take centers $8J+16Jk$ through each side minus $8J$ and boxes of side $12J$, using only the central time window and the enlarged PE supports. No face meets two boxes. In each, put $w(q)=q/\sqrt{1+|q|^2}$ and take the two scalar functions
$$
 f_1(q)=\cos\sqrt{1+|q|^2},\qquad f_2(q)=\sin\sqrt{1+|q|^2}.
$$
Define the two multiplied scores
$$
 B_a=\nabla f_a(Q_0)\cdot s
              -\sum_\alpha D_\alpha(\partial_\alpha f_a(Q_0)).
$$
They are centered even conditional on the exterior of their box, by integration by parts. Their unconditional second moments are bounded. Crucially, the same integration by parts holds **given the pins**, with no derivative of the pin law.

For a constant $K$ to be fixed, call a box admissible at $z$ when $E_z|s|^2\le K$ and $E_z\|D Q_0-I\|\le\epsilon_0$, with $\epsilon_0$ sufficiently small depending on $K$. At this pin value,
$$
  E_z[w(Q_0)\cdot s]= E_z\operatorname{div} w(Q_0)+O(\epsilon_0)
  \ge 2(1-E_z|w(Q_0)|^2)-C\epsilon_0 .
$$
Use the ordinary Euclidean divergence in the middle. The lower follows from $(3+2|q|^2)/(1+|q|^2)^{3/2}\ge2/(1+|q|^2)$. Cauchy now forces $E_z|w|^2\ge c_K>0$. Since the squared lengths of the two gradients sum to $|w|^2$, integration by parts gives for one $a$
$$
 E_z B_a f_a(Q_0)=E_z\sum_\alpha
             \partial_\alpha f_a(Q_0)D_\alpha f_a(Q_0)\ge c'_K>0.
$$
Indeed the sum over $a$ on the right differs from $E_z|w|^2$ by at most $C\epsilon_0$. Also $E_z B_a^2\le C(K+1)$.

Average each $f_a(Q_l)$ over $0\le l<\lfloor\delta J\rfloor$ for fixed small $\delta>0$, obtaining $F_a$. Its unconditional squared difference from $f_a(Q_0)$ is at most $C\delta$. Its expected squared gradient is at most $C_\delta\beta/J^2$ by disjoint rows and the third input. Section 3 gives expected summed conditional variance at most $C_\delta/J^2$. These last quantities average over $z$ exactly, since only free links in the box contribute and their full conditionals are unchanged.

Choose $K$ large so the first admissibility failure probability is at most $\eta/12$. Fix $\epsilon_0$ as above and take $\beta$ sufficiently large for the second to have probability at most $\eta/12$. Next choose $\delta$ sufficiently small for both conditional squared differences to be at most $(c'_K)^2/(4C(K+1))$ outside probability $\eta/12$, by Markov. Increase the size threshold if necessary. The conditional gradient and variance costs for both choices are bounded by the displayed orders with enlarged constants outside probability $\eta/12$, again by Markov. With probability at least $1-\eta$ at least half the boxes meet all tests, by applying Markov to the fraction failing. No independence of the pins in different regions was used.

In these boxes select the indicated $a$. Each centered average pairs with its own score by at least $c'_K/2$. It pairs to zero with every other selected score by conditional integration by parts. Likewise the scores are mutually orthogonal given $z$. Bessel's inequality against the normalized scores bounds the squared norm of any linear combination of centered averages below by $c''_K$ times the sum of squared coefficients. The two energies add exactly by disjoint supports. This proves (1).

## 3. Paying for one exact refresh

At tilt length $H$ a single spin has Poincaré constant $\le C/(1+H)$. To see the large-field improvement in [SG184i §2](sphere184i.md), use its radial derivative and angular reductions to $-L_5+3+bHz$ with $b=2,1$ respectively, $z$ here the axial coordinate. In place of the positive function in SG (3) take
$$
 v(z)=\exp[-H(bz/5-z^2/20)],\qquad r=b/5-z/10 .
$$
Then
$$
 \frac{(-L_5+bHz)v}{v}
     = H(1-z^2)(H r(1-r)-1/10)+Hz^2/2\ge H/2
$$
for $H\ge7$, since $1/10\le r\le1/2$. The positive function comparison in SG proves the claim, using its original bound for $H<7$.

For an ordinary full link the event $H<3\beta$ forces some incident half trace below $1/2$, since the field dotted with the link is $\beta$ times their sum. Its probability is $\le C e^{-c\beta}$ uniformly. For detail, for one face in an ordinary time crossing halve its coupling, taking either face axis as time. The single-link kernel $e^{t(x\cdot y-1)}$ at $t=\beta/2$ is bounded above as a positive operator by an absolute multiple of the same kernel at $\beta$. The Haar integral ratio is bounded by integrating in polar angle, both integrals comparable to $\beta^{-3/2}$ for $\beta\ge2$. The normalized eigenvalues $I_{l+1}(t)/I_1(t)$ on degree $l$ increase with $t$ since each successive ratio is the mean of an exponential tilt by [CT21 §2](continuous21.md), with derivative a variance. Tensor on the other links, insert the same spatial half weights and gauge projections and pair with the positive complementary transfer power. The ratio of partitions is exactly the moment of $\exp(\beta H_p/2)$ for $H_p$ the face cost without coupling. This gives the probability bound by Markov and a union bound.

Use the tilted inequality pointwise when $H\ge3\beta$ and bound the exceptional conditional variance of these bounded averages by one. There are at most $C J^4$ contributing links. Thus the expected sum of the variances is at most $C_\delta J^{-2}+C J^4 e^{-c\beta}$, as required. No tail estimate at a prescribed pin was assumed.

## 4. Which slow directions see the actual force?

Take $n=4d=2B$ and condition on the whole row $X=X_0$. Put $Y=X_d$, $Z=X_{2d}$. Use either scan of SP with $X$ frozen and write $M_X=S_X^*S_X$. At each spatial link $e$ write $u_e$ for the forward starting score of [FL64 §2](flow64.md) and $U_e=u_e-E[u_e\mid X]$. The conditional spectral weight averaged over actual pins is
$$
 \nu([0,r])=\frac1N\sum_e E_X
       \|\mathbf1_{[0,r]}(I-M_X)U_e\|_{L^2(\mu\mid X)}^2 .
$$
Use the three real components in an orthonormal frame at the pin. This is a measure for the **scan**, distinct from the gauge transfer energy measure. Its mass is $\le C\beta$ for $\beta\ge2$. Indeed the half spatial score is fixed and the other term's squared length is at most $2\beta^2 H_p$ for the first temporal face. Use §3's exponential moment.

For $0<r<1$ and $k=\lfloor(d-2)/16\rfloor$ the physical endpoint obeys
$$
 j(0)\le 2\nu([0,r])+C\beta\operatorname{sech}^2
                  (k\operatorname{arcosh}((1+r)/(1-r))).             \tag{2}
$$
In fact FL (3) gives $Nj(0)/2$ as the sum of the squared norms of $E[U_e\mid X,Y]-E[U_e\mid X,Z]$. The second term is the projection of the first onto $(X,Z)$ by separation along the forward path. Bound by the sum of the squared norms of the first. Conditional on $X$, pair with functions of $Y$ and insert the polynomial of SP §2 using $1-r$ in place of $q$. This preserves all such pairings because the score support is at distance at least $d-1$. The polynomial is bounded by one up to the spectral endpoint one and by the displayed hyperbolic secant on $[0,1-r]$ in the $M_X$ variable. Orthogonality gives (2).

Consequently for some fixed $D,C,c>0$, all sufficiently large $\beta$, all these even sides $s\ge64J$ and **every** $B=2d\ge D J\log J$,
$$
         \boxed{\qquad \nu([0,D/J^2])
                     \ge c\beta J^{-4}e^{-CB/J}.\qquad}               \tag{3}
$$
Use [FS181i (2)](score181i.md) with TR to lower-bound $j(0)$ by this order. Since $\operatorname{arcosh}((1+r)/(1-r))\ge2\sqrt r$, choose $D$ sufficiently large that the error of (2) is below half the lower throughout this range, absorbing the four powers of $J$ by the logarithmic wait. This keeps the side limit first. It is a weighted lower, with no assertion that each typical row has this much force overlap. The many-dimensional lower (1) alone would give no such projection estimate.

These results exclude a faster uniform conditional relaxation in the tested range. Even (3) is compatible with exponential pressure decay at a much longer matched length. Neither positive physical edge nor masslessness follows. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round185i.md), extended to the earlier Langevin, low-mode, multiplicity and pin calculations. Independent checks requested.
