# SP161i. Relative probabilities on sparse sets through the cubic change

22 December 2026 UTC. OpenAI Codex. Working proof using [SC160i](transport160i.md), [SQ160i](pressure160i.md), [CV159i](change159i.md) and [GF158i](gaussian158i.md), including the chart inputs there. The measure is ordinary periodic SU(2) Wilson, cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face and probability Haar. Verification open.

## 1. How many links

Use $J=\log\beta$, $\lambda=\sqrt\beta$, $K$ the least dyadic integer at least $J$, $k=K^4$, $\ell=\lceil J^5 n\rceil$, $M=K\ell$, $V=M^4$. Fix $0<\eta<1/40$. Use the torus of side $M$ and one box of side $n$ in the middle third of each $\ell$-cell as in CV. In the union select a deterministic list of distinct positive links, $L$ real coordinates counting three per link. Assume
$$
       4\le n\le C\beta^{1/2-\eta},\qquad L\le C\beta^{1-2\eta}.
$$
Only the selected links are tested. For $\tau$ the torus probability and $Q$ the restriction of CV's independent infinite free experiments (one per occupied cell, twelve real scalar Green fields $G$, links $e^{G/\lambda}$), every invariant Borel event $E$ and every fixed $0<\alpha<1$ satisfy
$$
 \tau(E)\le C_\alpha Q(E)^\alpha+e^{-\beta^{1-\eta}},\qquad
 Q(E)\le C_\alpha \tau(E)^\alpha+e^{-\beta^{1-\eta}} .               \tag{1}
$$
Constants can depend on the fixed margins. In particular one can use a bounded number of complete cube surfaces per patch at $n\le C\beta^{1/3-\eta}$, since $k=O(J^4)$. The link budget matters. [OB158i](odd158i.md) prevents this assertion for unrestricted four-volume observations at the latter endpoint.

Write $\lesssim$ for fixed powers of $1+J$ and constants. All occurrences of little $o$ are uniform for fixed powers in probability and moment comparisons. If $n\le\beta^{1/5}$ use CV (1) directly with margin $\eta/2$. Otherwise $M\le\beta^{1/2-\eta/2}$ eventually. Put
$$
 d=\eta/4,\qquad L_*=\lambda\beta^{-d/4},\qquad
 R=\lambda\beta^{-d/6},\qquad U_0=\lambda\beta^{-d/8}.
$$
Thus $M\ll L_*\ll R\ll U_0\ll\lambda$ with power margins. We keep errors $\le C e^{-c\beta^{1-\eta/2}}$ until composing a fixed number of probability powers close to one.

## 2. Both signs of the density up to the larger cutoff

Use SQ (6) for the upper integral. Except on probability $\le e^{-c\beta^{1-3d/4}}$, a signed chart of [PG159i (2)](patch159i.md) exists with $T,X\le L_*$. Here $q_i=e^{a_i/M}$ are the constant links, $T=\lambda\|F(q)\|_2$, and $X(v)=\|W(v)\|_4$ for SC's linear Gaussian field in standard coordinates. Wrap signs are removable on each patch. Keep $T\le L_*$ and allow $X<U_0$ in the upper integral. For the lower take one injective chart with $|a_i|\le1$, $T\le1$.

Use SC's notation $v=g-h(g)$, $h=\nabla C/3$, $D=Dh$, $Y=W(h)$, with $g$ standard Gaussian. Set
$$
 \mathcal A=\{X(g)<R,\quad |h(g)|<H R^2/\lambda\}
$$
for a sufficiently large fixed log power $H$. The map is injective, with image inside $X<U_0$, containing the analogous set with $R/2$ in place of $R$. Indeed on $X<2R$ the derivative of $h$ is $\lesssim R/\lambda$ by SC (2). Iterate $g=v+h(g)$ in the ball of radius $H R^2/(2\lambda)$ about a point of the smaller set. Both Gaussian complements cost $\le\exp(-R^2/\operatorname{poly}(J))$. Use SC (2),(5) and [CW158i (5)](cubic158i.md) for $X$. For $|h|$ extend its restriction on the fourth-norm ball with that Lipschitz bound. Its median is $\lesssim M^2/\lambda$ by (5), so the Gaussian tail gives the assertion. The omitted Wilson integral on $X<U_0$ costs at most
$\exp(-R^2/\operatorname{poly}(J)+o(1)T^2)$
relative to the Gaussian factors even after extracting $\exp(\kappa V/\beta)$. Use SC §4's original second moment bound and $V/\beta\ll R^2$.

Let $w$ be the remaining density against $g$ on $\mathcal A$ after the change, including its Jacobian and extracting this same exponential, the zero-field differential and $e^{-T^2/2}$. Then for **each fixed real** $s$,
$$
                   E[1_{\mathcal A} w^s]\le
                            C_s\exp(o(1)(1+T^2)).                    \tag{2}
$$
We detail the enlargement of SC §§4–5, because the smaller set used for SC (7) would lose rare events.

* The fourth-order determinant remainders in SC (3),(8) are $\lesssim R^4/\lambda^4=o(1)$ by the same Schatten estimates with $\|W-Y\|_4\lesssim R$. For the background remainder with $Z=W-Y$ use
$$
 \frac{CT}{\sqrt V\beta}\sum |Z_e|^3
            \le T^2/J+C'J\sum |Z_e|^6/\lambda^4 .
$$
This follows by Cauchy including the fixed face multiplicity. Enlarge the coefficients of **both** sixth-power brackets of SC (8) by this log factor. A uniform bound with $M^2$ replaced by $R^2$ in the old background estimate need not follow by counting sites.
* The unconditioned mean and gradient computations (9)–(10) of SC still use $M$ for the side, with the extra log absorbed. By SQ (3) and §3 the mean after subtracting $\kappa V/\beta$ is $o(1)(1+T^2)$. For the Lipschitz bound on the gradient norm in SC (11) use $\lesssim R^2/\beta+T/\lambda$. Indeed the products there use $\|Z\|_4\lesssim R$, $|h|\lesssim R^2/\lambda$, and differences of $h$ cost $\lesssim R/\lambda$ times the input distance. All explicit side factors in the trace estimates are $\le R$. Along the interpolation arc the mixed term has conditional second moment $\|D(g)\|_{\rm HS}^2\lesssim M^2 R^2/\beta$ by (2) of SC. Hence a fixed log enlargement suffices throughout the arc with conditional probability at least $1/2$ as there.
* Apply the angular Jensen bound of SC §5 to each bracket with the specified sign of $s$. The extended gradient norm has median $\lesssim M^2/\beta+TM/\lambda$ by SC (10) and Lipschitz constant $o(1)$. Its squared exponential moments at any fixed coefficient are bounded by the right side of (2). This gives (2), including the harmless $T^2/J$ term.

## 3. Change only the observed output

Restore the gradient with an independent standard mean-zero vertex variable $\zeta$, exactly as in CV §4, using the **linear** $W(g)$. Put $t=(g,\zeta)$, $c$ the commuting projection of the angles, $\Delta=|a-c|\le C\sqrt{T/\lambda}$. Solve
$$
                  B=W(g)-D_q\psi,\qquad D_c^*B=\zeta .
$$
The linear map onto all mean-zero link fields has inverse norm on $B$ given by the square root of the precision form $H_q$, with symbol comparable to $|u|^2 I$ on nonzero modes, $u_i=e^{ip_i}-1$. Write $A t=B|_{\rm obs}$ and $A^+=A^*(AA^*)^{-1}$. This right inverse exists and has bounded norm. Indeed $H_q$ is bounded above, and removing the constant mode from an array supported on the observations loses at most $O(k n^4/V)=o(1)$ of its squared norm. The norm of $A^+ f$ is the minimum precision norm among mean-zero extensions of $f$.

Use the local products $Q_a(y)=\prod_i e^{y_i a_i/M}$, $O_a=\operatorname{Ad}_{Q_a}$, and the cut-off field $z_i=O_a^{-1}\lambda\log(Q_a(y)q_i Q_a(y+i)^{-1})$ of CV (6). Its gradient second norm plus fourth norm plus $M^{-1}$ times its second norm is $\le C\sqrt k(n/M)^2T$. Gauge first by $e^{\psi/\lambda}$ then by $Q_a$. Before the rotation $O_a$ the exact scaled log on the observation is
$$
 \lambda\log(e^{\psi_x/\lambda}e^{(W-Y)_i/\lambda}
          e^{-(\psi_x+(D_q\psi)_i)/\lambda}e^{z_i/\lambda})
                   =B_i+z_i-Y_i+e_i .                              \tag{3}
$$
Here $e$ denotes the Taylor error after all linear terms. Define
$$
                \delta(t)=A^+(z-Y+e)|_{\rm obs}
$$
where restriction precedes the right inverse. Thus (3) is exactly $A(t+\delta(t))$. Let $\Pi$ be orthogonal projection onto the rows producing $W,\psi_x,D_q\psi$ on the observed list. Its rank is $\le C L$. Work on
$$
            \mathcal D=\{g\in\mathcal A,\quad |\Pi t|<R\}.
$$
The extra exception, also for radius $R/2$, costs $e^{-cR^2}$ since $L\ll R^2$.

On this set $\delta$ has Lipschitz constant $\lesssim R/\lambda=o(1)$ and
$$
             |\delta(t)|\le C(1+K)\sqrt k(n/M)^2T+
                                             \operatorname{poly}(J)R^2/\lambda.
                                                                    \tag{4}
$$
For $z$ and other extensions use CV's mean subtraction off all patches, costing $\le C(\|\nabla f\|_2+\ell^{-1}\|f\|_2)$ in precision norm. For $Y$ use its full mean-zero extension at cost $\lesssim |h|$ by SC (2). For $e$ extend the slots $p=\psi_x$, $v=(W-Y,D_q\psi,z)$ using $\Pi t$ for the linear random slots and the original $h(g)$ in $Y$. This preserves the observed values. Then
$$
 \|p\|_\infty+\|\nabla p\|_4+\|v\|_4+\|\nabla v\|_2+M^{-1}\|v\|_2
                                                   \lesssim R
$$
by CV (8) and SC (2). Slot differences between two points satisfy the same estimate with the input distance on the right. Integrate on the segment **in the extended slots**. Since $e(p,0)=0$, $|e_p|\le C|v|/\lambda$, $|e_v|\le C(|p|+|v|)/\lambda$, the product differentiation of CV (9) gives $\|\nabla\dot e\|_2+M^{-1}\|\dot e\|_2\lesssim (R/\lambda)|t-t'|$ along that segment. In particular this does not require convexity of the condition on $h$. Take the segment from zero slots for the size estimate. These bounds prove (4).

The image under $I+\delta$ contains the set with $R/2$ in all defining inequalities for $\mathcal D$. Every point of the smaller set has a ball of radius $R/\operatorname{poly}(J)$ inside $\mathcal D$ by SC (2) and the fourth-norm Lipschitz bound. Choose a sufficiently large denominator. By $T\le L_*$ and the power margins, (4) is smaller than this radius. Iterate the inverse there. All fixed $I+s\delta$ are injective on the full set for large $\beta$ by the pairwise Lipschitz bound.

## 4. The cost in Gaussian probability

For all fixed $b>0$ we have
$$
 E[1_{\mathcal D}\exp(b(|\delta|^2+\|\partial\delta\|_{\rm HS}^2))]
                    \le C_b e^{o(1)(1+T^2)} .                        \tag{5}
$$
First take the norm of $\delta$ on $\mathcal D$. Its conditional median is $o(1)(1+T)$. The $z$ term uses (4)'s first term. The observed $Y$ contribution has second norm $\lesssim\sqrt L/\lambda$ by SC (5) and translation invariance. In (3) the error vanishes when the random slots vanish. Write $U$ for the maximum of the absolute random slots including $Y$. Then $|e_i|\le C U(U+CT)/\lambda$ on the domain, by Taylor and $|z_i|\le CT n/M^2$. The maximum has fixed moments $\lesssim1$ by the row bounds and SC's quadratic moment estimate with exponent of order $J$. Thus the observed error costs $\lesssim\sqrt L(1+T)/\lambda$ in second norm. Since $\|A^+\|$ is bounded this proves the median claim, also for the Lipschitz extension by the infimum of cones since the domain has mass tending to one (use Markov at a fixed larger multiple). Apply CW (5) to that extension with (4)'s Lipschitz bound.

Next $\partial Y|_{\rm obs}$ is linear in $g$. Its expected squared Hilbert–Schmidt norm is twice $E|Y|_{\rm obs}^2\lesssim L/\beta$ by the centered quadratic identity. Its Lipschitz constant into Hilbert–Schmidt space is bounded by the square root of that expectation, since the operator norm is bounded by the Hilbert–Schmidt norm of the linear map. Finally
$$
               \|\partial e|_{\rm obs}\|_{\rm HS}
                         \lesssim (\sqrt L/\lambda)(U+T).
$$
Indeed each row of the random slots has derivative norm $\lesssim1$ by CV (8) and SC (2), also for $Y$ on this set. Their maximum $U$ is Lipschitz there with the same allowance by the pairwise bound on $h$ and has median $\lesssim1$. Extend it and apply CW (5) again. The power saving in $\sqrt L/\lambda$ absorbs every fixed log loss. Hölder gives (5).

Now CV (3) applies on $\mathcal D$. Its proof only uses injectivity for each fixed multiplier, the signed first trace with the Gaussian linear term, (5), and coverage of the smaller set. Its omitted probability is $\le\exp(-R^2/\operatorname{poly}(J))$. Thus the probabilities for the gauged observation and for $O_a B$ followed by exponentiation compare in both directions to every fixed power below one, with factor $C_\alpha e^{o(1)(1+T^2)}$ and this exception. The same argument permits the density (2) by Hölder, using negative powers in the reverse direction. In the upper direction the omitted $\mathcal A\setminus\mathcal D$ mass uses Cauchy with (2).

## 5. Compress the two linear comparisons as well

For a covariance $\Sigma$ and full relative error $E_0$, the relative error on an output $P$ is the compression by the isometry $\Sigma^{1/2}P^*(P\Sigma P^*)^{-1/2}$. Its squared Hilbert–Schmidt norm is at most the sum of the first $L$ squared singular values of $E_0$ for an output of rank $L$, by the variational principle. Replacing the precision by its commuting counterpart as in CV §4 has full relative covariance errors $\le C\Delta/(M|u|)$ per nonzero block. Thus their ordered singular values are $\le C\Delta j^{-1/4}$ by counting modes. On the observed list the squared cost is at most
$$
                   C\Delta^2\sqrt L\le C T\sqrt L/\lambda=o(1)T.     \tag{6}
$$
The operator error is $o(1)$. Use the linear comparison of CV §2. For $O_c$ the passage to independent free fields costs $o(1)$ in relative Hilbert–Schmidt norm even before restriction by CV (10). Apply it to preimages under the residual rotations.

For clarity the rotations $O_a O_c^{-1}$ on independent fields also admit (6) up to fixed log powers. Extend them as in CV §5 on doubled boxes with difference bound $C\Delta/M$. In a finite Dirichlet exhaustion, restriction of a scalar function in gradient norm to this support has singular values $\le C n j^{-1/4}$. Indeed the local second norm is bounded by $Cn$ times gradient norm by the Green row sum in CV §5. The map to the free rectangle norm with squared form $\|\nabla f\|_2^2+n^{-2}\|f\|_2^2$ therefore costs a constant. Its embedding into second norm has the claimed bound by the cosine eigenvalues $4\sin^2(\pi l/(2N))$ on coordinate intervals of $N\asymp n$ vertices. This works for a one-step collar as well.

Expand the rotated energy with $\nabla(Of)=O_{\rm end}\nabla f+(\nabla O)f_{\rm start}$. The first squared term is unchanged. In gradient coordinates the second operator has singular values $\le C\Delta (n/M)j^{-1/4}$. The two cross terms and its square obey this same bound up to constants by rank approximation. Use the inverse rotation for the precision of the rotated law. Inverting $I+$ this perturbation preserves the bound since the operator error tends to zero. Compress on each patch and sum to get squared cost $\le C k\Delta^2\sqrt L=o(1)T$. The bounds are independent of the exhaustion. Finite nonsingular restrictions converge in total variation, proving the comparison on the required fields.

Finally apply the same exponential observation to the Gaussian comparisons. The upper angular integral divided by the ordinary partition remains bounded with the factor $C_\alpha e^{o(1)(1+T^2)}$ by SQ §§1,3, since the extracted $\exp(\kappa V/\beta)$ cancels. The lower angle restriction retains a fixed positive fraction of the reference normalization by CV §3 and SQ §3. Average the reverse inequality there by concavity. This proves (1). No control of the log probability on all links of a full cell was used.
