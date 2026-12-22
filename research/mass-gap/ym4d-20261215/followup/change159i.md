# CV159i. A relative Gaussian comparison on sparse Wilson patches

22 December 2026 UTC. OpenAI Codex. Working proof. This needs the periodic chart [BG158i](gauge158i.md), the determinants [CT158i §§2–3,5](torus158i.md) and the density estimates [CW158i](cubic158i.md). We change the size of the exceptional set and replace the entropy step of [GF158i](gaussian158i.md) by a change of variables with high moments in **both** directions.

## 1. The estimate

Let $0<\eta<1/4$, $\lambda=\sqrt\beta$, $J=\log\beta$, $K$ the least power of two at least $J$, $k=K^4$. For an integer $4\le n\le C\beta^{1/4-\eta}$ take
$$
        \ell=\lceil J^5 n\rceil,\qquad M=K\ell .
$$
On the periodic four-cube of side $M$ take the ordinary SU(2) Wilson probability $\tau$, product probability Haar before weighting, positive face cost $\beta(1-\operatorname{ReTr}U_p/2)$. Use at most one box of side $n$ in the central third of each $\ell$-cell. Compare to independent copies, one per occupied cell, of the restriction of the infinite Gaussian experiment $\nu$ of [GF (1)](gaussian158i.md). Each positive link has value $\exp(G_i(x)/\lambda)$ with twelve independent real scalar free fields indexed by direction and color, covariance the inverse positive lattice Laplacian on $\mathbb Z^4$. Let $Q$ be the resulting product law. For every event $E$ of these links invariant under vertex gauges, and **any fixed** $0<a<1$,
$$
 \tau(E)\le C_a Q(E)^a+e^{-\beta^{1-\eta}},\qquad
 Q(E)\le C_a \tau(E)^a+e^{-\beta^{1-\eta}} .                         \tag{1}
$$
Constants can depend on the fixed size bounds and $\eta$. The result is uniform in the event, for all sufficiently large $\beta$. No continuity, probability floor or product structure of $E$ is assumed. Reflection of a box is allowed by pulling the event back. The cost of independent Haar gauges is zero for such tests.

Here and below a finite chain of comparisons with powers arbitrarily close to one is composed by substitution, taking each power sufficiently close to one. An error $C\exp(-c\beta^{1-\eta/2})$ stays below the displayed error after any fixed number of such substitutions. We write $P_0$ for an increasing polynomial allowance in $1+J$ with fixed powers. Constants in small quantities may depend on fixed moment orders.

## 2. Change of variables at Gaussian cost

Let $g$ be standard Gaussian on a finite Euclidean space with law $\gamma$, $D$ an open ball about zero of radius $r$, and $F(g)=g+h(g)$ smooth there. Suppose $\sup_D\|Dh\|_{\rm op}=o(1)$, $|h(0)|=o(r)$. Suppose for every fixed $b>0$
$$
   \int_D \exp\{b(|h|^2+\|Dh\|_{\rm HS}^2)\}\,d\gamma
                  \le C_b\exp(o(1)T^2) .                             \tag{2}
$$
A nonnegative parameter $T$ is allowed. Then
$$
 \Pr(g\in D,F(g)\in A)\le C_a e^{o(1)T^2}\gamma(A)^a,\qquad
 \gamma(A)\le C_a e^{o(1)T^2}\Pr(g\in D,F(g)\in A)^a+
                     \Pr(|g|\ge r/2).                               \tag{3}
$$
Indeed, for each fixed real $s$ use $F_s=I+s h$ on $D$. Once $|s|\sup\|Dh\|_{\rm op}<1/2$ this map is injective by the segment bound. Its pulled-back density ratio is
$$
 L_s=e^{-s g\cdot h-s^2|h|^2/2}\det(I+s Dh),\quad
 \log L_s=s(-g\cdot h+\operatorname{tr}Dh)+
                       O_s(|h|^2+\|Dh\|_{\rm HS}^2).
$$
Use the absolutely converging matrix log series after the first trace. In particular $\int_D L_s\,d\gamma\le1$. For any fixed real $v$, bound $L_1^v$ by $L_{2v}^{1/2}$ times the exponential of the squared costs with a fixed coefficient. Cauchy and (2) give the moment bound, including negative $v$. On $D\cap F^{-1}A$ the integral of $L_1$ is $\gamma(A\cap F(D))$. Hölder gives the second inequality of (3) with $v=1/(1-a)$ since $F(D)$ contains the ball of radius $r/2$ by contraction. For the first write $1=L_1^a L_1^{-a}$ and use $v=-a/(1-a)$. Keeping the signed first trace together with the linear Gaussian term is essential.

We also use the following linear version. If the relative covariance matrix is $I+H$ with $\|H\|_{\rm op}=o(1)$, Gaussian probabilities compare both ways to power $a$ with factor $\exp(C_a\|H\|_{\rm HS}^2)$. For covariance eigenvalue $1+t$ the density moment of order $v$ against the standard normal equals
$(1+t)^{(1-v)/2}(1+(1-v)t)^{-1/2}$.
Its log is $O_v(t^2)$ for small $|t|$. The reciprocal comparison follows by replacing $t$ by $-t/(1+t)$. A sufficiently small fixed bound depending on $a$ also suffices.

## 3. How far the periodic chart can be used

Write $R=\beta^{1/2-\eta/4}$. For the upper chart discard $\|\lambda F(U)\|_2>R$ in CT's face notation, at probability $\le e^{-cR^2}$ by its cap bound since $M^4 J=o(R^2)$. In BG use $E_0=R/\lambda$, so $P_0 E_0=o(1)$. In the notation of CW take
$$
 U_i=e^{W_i/\lambda}q_i,\quad q_i=e^{a_i/M},\quad
 T=\lambda\|F(q)\|_2,\quad \xi=(L_q^* L_q|_S)^{1/2}W ,
$$
omitting the vertex gauge. The angle vectors $a_i$ lie in CT's fixed ball, unrelated to the power $a$ in (1). The upper images with all wrap signs cover the retained set with $T,\|dW\|_2\le P_0 R$. Signs may be removed locally on each patch. The smaller angle region $|a_i|\le1$ with the same fluctuation cutoff is injective for each sign. Use rectangular cutoffs enlarged by fixed log powers if necessary.

For fixed background, let $\gamma_q$ have precision $\|L_q W\|_2^2$ on the co-closed mean-zero space $S$. The correction to the Gaussian integral, apart from its deterministic commuting factor and $e^{-T^2/2}$, has both signs of every fixed log moment in the following precise sense. If the multiplicative correction is $w$, then on the fluctuation cutoff $\mathcal D$,
$$
        E_{\gamma_q}[1_{\mathcal D} w^{\pm b}]
                          \le C_b e^{o(1)T^2},\qquad b>0.             \tag{4}
$$
Here the change from CW is only the radius. For clarity, (2)–(4) there still apply since $P_0 R/\lambda=o(1)$. In (6) there the typical fourth norm is at most $P_0 M$ and $P_0 M^4/\beta=o(1)$. Above the typical range the largest quadratic coefficient extracted from the quartic is $P_0 R^2/\beta$, below every inverse log power. In the cubic estimate the cutoff Hessian costs $P_0 R/\lambda$, the mean squared gradient costs $P_0 M^4/\beta$ plus a polynomial times $e^{-cR^2}$. Thus CW (5)–(7) apply for either sign and every fixed coefficient. The $T$ terms in CW §4 still cost $O_b(T^2/J)$ in the exponent. These are the bounds in (4). The omitted Gaussian tail is $\le e^{-cR^2}$ since $\|\xi\|_2\asymp\|dW\|_2$ and the dimension is $O(M^4)$.

After division by the ordinary partition, the background integral with the extra factor $e^{o(1)T^2}$ is bounded by a constant. Use CT (8)–(12) with $e^{-T^2/4}$ and CW (1). For a lower bound restrict to $T\le1$, $|a_i|\le1$. This retains a fixed positive fraction in the reference normalization. In CT §5 take the longest length from 2 to $\beta^{1/4}/J$, the three $|y_j|\le1/2$ and all $|w_j|$ sufficiently small fixed. This contributes order $J$ and stays inside the restrictions. The commuting determinant is bounded below there. Hence it suffices to compare the $\gamma_q$ observation to $Q$ with upper factor $C_a e^{o(1)T^2}$ for all retained backgrounds and reverse comparison for $T\le1$. Indeed apply Hölder with (4) on the upper integral. On the lower integral use the negative moments as in (3) and subtract the Gaussian cutoff error before integrating. Equivalently, on the restricted backgrounds bound $Q(E)$ by a constant times the corrected conditional integral to the desired power plus the tail error, and average by concavity.

## 4. Restore the missing gradient directions

Use [GF §2](gaussian158i.md). Write $c$ for the commuting projection of the angles, $\delta=|a_{\rm angles}-c|\le C\sqrt{T/\lambda}$ by CT (4). Add independent standard mean-zero vertex noise $\zeta$. Solve
$$
        B=W-D_q\psi,\qquad D_c^*B=\zeta .
$$
This is an invertible linear change from $(W,\zeta)$ to all mean-zero link fields. The requisite symbol inverses use only $\delta=o(1)$, which holds here. Write $H$ for the precision of $B$, $g=H^{1/2}B$, a standard normal. For nonzero frequencies $u_i=e^{ip_i}-1$, $H\asymp |u|^2 I$. Replacing $H$ by the scalar twisted precision $H_c$ costs $\exp(C_a M^2\delta^2)$ in the linear comparison of §2. Indeed the relative block errors are $O(\delta/(M|u|))$ by the two projection formulas of GF, with maximum $O(\delta)$ and sum of squares $O(M^2\delta^2)$. Since
$$
                  M^2\delta^2\le C(M^2/\lambda)T=o(1)(1+T^2),       \tag{5}
$$
this is affordable. Make the replacement **after** the following nonlinear change, on the unperturbed $B$ probabilities only.

In each patch choose integer coordinates $y$ from a local origin and put $Q_a(y)=\prod_{j=1}^4\exp(y_j a_j/M)$ in that order. As in GF §4 define
$$
 b_i(y)=\lambda\log(Q_a(y)q_i Q_a(y+i)^{-1}),\qquad
 z_i(y)=\operatorname{Ad}_{Q_a(y)}^{-1} b_i(y).
$$
Cut $z$ off smoothly on disjoint doubled boxes, keeping its values on the patches. By the single-step commutator estimate there, $|z|\le C T n/M^2$, $|\nabla z|\le C T/M^2$ including the cutoff. In particular with ordinary first differences and counting norms,
$$
        \|\nabla z\|_2+\|z\|_4+M^{-1}\|z\|_2
                         \le C\sqrt{k}(n/M)^2 T=o(1)T .             \tag{6}
$$

Gauge by $e^{\psi/\lambda}$, then by $Q_a$. Before the final adjoint rotation the exact new scaled log is
$$
 B+z+e=\lambda\log\left(
 e^{\psi_x/\lambda}e^{W_i/\lambda}
 e^{-(\psi_x+(D_q\psi)_i)/\lambda} e^{z_i/\lambda}\right) .           \tag{7}
$$
The right side is used on the entire torus, with $\psi_x$ at the start of the link. On each observed patch the rotated exponential is gauge-equivalent to the original links. For mean compensation set $\mathcal C f=f-\omega\bar f$ with $\bar f$ the componentwise mean and $\omega$ a smooth array of mean one zero on all patches, bounded by a constant with differences $\le C/\ell$. Such a function is obtained by repeating a bump in each cell, supported away from its central third. Then $\|\mathcal C\|_{2\to2}\le C$ and
$$
 \|\nabla\mathcal C f\|_2\le\|\nabla f\|_2+C\ell^{-1}\|f\|_2.
$$
Use $h=H^{1/2}\mathcal C(z+e)$ in §2. By (6), $|h(0)|\le C(1+K)\sqrt{k}(n/M)^2T=o(1)T$. We prove (2) on the ball $|g|<r=\beta^{1/2-\eta/8}$, which dominates $P_0 R$.

Write $p=\psi_x$ and $v=(W_i,(D_q\psi)_i,z_i)$ for the slots in (7). From the Fourier symbols, $\psi$ as a map of $g$ costs $C|u|^{-2}$ and the random slots in $v$ cost $C|u|^{-1}$. Thus on the ball, using BG (2) on scalar components and first differences,
$$
 \|p\|_\infty+\|\nabla p\|_4+
 \|v\|_\infty+\|v\|_4+\|\nabla v\|_2+M^{-1}\|v\|_2\le P_0 r .         \tag{8}
$$
For the $p$ supremum use the row bound $C\sqrt{1+\log M}$ from summing $|u|^{-4}/M^4$. The order minus one slots have bounded row norms. The same left side for a unit input variation is bounded by $P_0$, with zero variation of $z$. All angles divided by $\lambda$ are small throughout the ball.

The pointwise error $e$ has zero constant and first jets at the origin and $e(p,0)=0$. Hence $|e_p|\le C|v|/\lambda$, $|e_v|\le C(|p|+|v|)/\lambda$, $|e_{pp}|\le C|v|/\lambda^2$ and the other second derivatives cost $C/\lambda$. One ordinary difference of $e_p$ has second norm at most
$C(\|\nabla v\|_2/\lambda+\|v\|_4\|\nabla p\|_4/\lambda^2)$.
One difference of $e_v$ has fourth norm at most $C(\|\nabla p\|_4+\|\nabla v\|_4)/\lambda$. These estimates use segment integration, including both ends of each difference. Apply the product rule to $\dot e=e_p\dot p+e_v\dot v$ and (8) to both inputs. This gives
$$
   \|\nabla\dot e\|_2+M^{-1}\|\dot e\|_2\le P_0 r/\lambda,\qquad
                  \|Dh\|_{\rm op}\le P_0 r/\lambda=o(1).            \tag{9}
$$
For the last inequality the mean correction costs at most the additional factor $K$. Using the second norm of $\nabla p$ in place of its fourth norm here would lose a power of $M$.

Let $X$ be the maximum absolute size of all random slots. By the row bounds and a union bound, $\Pr(X>x)\le C M^4 e^{-c x^2/(1+J)}$. Since $H^{1/2}$ is bounded and $\mathcal C$ is bounded on second norms, summing the squared row derivatives gives
$$
             \|Dh\|_{\rm HS}\le P_0 M^2(X+T)/\lambda .
$$
Its squared exponential integral on the ball has bound (2) since $P_0 M^4/\beta=o(1)$ for every fixed polynomial. Also $E[1_D|h-h(0)|]\le P_0 M^2(1+T)/\lambda$ by the pointwise Taylor bound $|e|\le C(X^2+X|z|)/\lambda$ (the error vanishes for $W=\psi=0$). Extend the nonnegative function $|h|$ from the ball by composing with radial projection onto its closure. Its Lipschitz constant is $o(1)$ by (9). The Gaussian probability outside is at most $e^{-c r^2}$ by dimension, and the extension there is bounded by $|h(0)|+o(1)r$. Its mean is thus $o(1)(1+T)$. The angular Gaussian inequality CW (5) gives (2) for $|h|$ by integrating the tail, hence for the sum by Cauchy. This proves (3) with the required errors. The observation on the complement of the ball is only charged its probability.

## 5. Compare all patches at once

After (3) and (5) it remains to compare the restrictions of $\operatorname{Ad}_{Q_a} B$ under $H_c$ to independent unrestricted free fields. First use $Q_c$ instead. The relative covariance against independent restrictions has Hilbert–Schmidt difference from identity at most
$$
                             C k (n/\ell)^2=o(1).                    \tag{10}
$$
For a diagonal block the untranslated kernel difference after local untwisting has $j$ differences bounded by $C M^{-2-j}$ for $j=0,1,2$ by GF (3). For an off-diagonal block the corresponding bound for the kernel itself is $C\ell^{-2-j}$. Indeed in simultaneous colors the two rotations supply the twist phases up to constants from the two local origins. Extend each argument by a collar of size $O(n)$ in its cell. The least separation modulo periods is still $\ge c\ell$. Integrate the image sum of GF §3 to time $M^2$, using the heat bound there on the nearest images and summing the order-eight tail for farther ones. The deleted mode and remaining times cost $O(M^{-2-j})$. Any endpoint rotation differences of order $1/M$ obey the same bound by the product rule. Cut off in each argument on the collars. The mixed first differences then have Hilbert–Schmidt norm at most $C n^4 n^{-2}\ell^{-2}$ per block. Whiten by the restricted infinite covariance on each side using the gradient contraction proved in GF §3. Sum squares over at most $k^2$ blocks. This proves (10).

Now apply the residual rotations $\operatorname{Ad}_{Q_a Q_c^{-1}}$ to the independent fields. On the doubled boxes they differ from identity by $C\delta n/M$ with differences $C\delta/M$. Extend by cutting off their small logarithm as in GF §4. In finite Dirichlet approximations the relative covariance error has operator norm $O(\delta n/M)$. In fact multiplication by the rotation minus identity in gradient norm has this bound by the product rule and
$\|f\|_{2,\mathrm{box}}\le C n\|\nabla f\|_2$.
The latter follows by duality from the row sums of the restricted infinite covariance, $\le Cn^2$ by the heat bound. The inverse rotation satisfies the same estimate. Its total relative entropy cost is $\le C k n^4\delta^2/M^2$ by summing squared rotation differences as in GF §4. To see the cancellation, the determinant is one and the expected energy difference per neighboring pair is the single-color covariance times $3-\operatorname{tr}(O_x^t O_y)$, bounded by $C\|O_x-O_y\|^2$. For relative eigenvalues near one, entropy bounds the sum of squared deviations by the scalar log formula. The linear comparison of §2 thus costs at most $\exp(C_a M^2\delta^2)$ by $k n^4\le M^4$. Let the Dirichlet boxes exhaust the lattice at each fixed cutoff. Their nonsingular finite restrictions converge in density and total variation by convergence of the finite covariance matrices. Apply (10) to the preimages of the events under the rotations before this last comparison.

Finally apply the common exponential observation map. Equations (3)–(10), then §3, give (1). All the estimates are for actual probabilities of events, including those changing with the cutoff. Independence is only imposed in $Q$. In particular the deterministic shift in (6) and the covariance comparison in (10) both use the empty space between patches.
