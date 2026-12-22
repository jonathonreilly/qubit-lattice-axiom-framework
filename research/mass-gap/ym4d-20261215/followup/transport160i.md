# SC160i. Fluctuations after the cubic change of variables

22 December 2026 UTC. OpenAI Codex. Working proof on the ordinary periodic Wilson SU(2) integral, using the chart and notation of [CT158i §§1–3](torus158i.md), [PG159i (2)](patch159i.md), [FI159i §§1–3](integral159i.md) and [BP159i §2](bulk159i.md). [Choice](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round160i.md). This step concerns the integral **on** the chart. Coverage is a separate question.

## 1. Estimate

Let $J=\log\beta$, $\lambda=\sqrt\beta$, $N$ the maximum side, aspect $\le J^b$ for fixed $b$, and for fixed $0<d<1/12$ take
$$
                  \beta^{1/5}\le N\le\beta^{1/2-d}.
$$
Write $\lesssim$ for a bound up to a fixed polynomial in $1+J$, allowed to change at each occurrence. In PG (2) take $U_0=\lambda\beta^{-d/8}$. At fixed angles $a$ in that domain write $T=\lambda\|F(q)\|_2<U_0$, $W=W(g)$ for FI's Gaussian co-closed mean-zero field in standard coordinates $g$, $X(g)=\|W(g)\|_4$. Use FI's $w(g)$, the full integrand relative to this Gaussian after extracting the zero-field differential and $e^{-T^2/2}$. Thus $I_q=E[1_{X<U_0}w]$. With exactly the coefficients of FI §1,
$$
 \boxed{\quad
 \log I_q=\beta^{-1}E[J_2(W)-A_4(W)]+\tfrac12 E C(g)^2-E B(g)
                                      +o(1)(1+T^2).\quad}           \tag{1}
$$
The error is uniform. In particular the total variance of the cubic can diverge. Below we also obtain a sampling comparison for bounded $T$ and bounds for its growing tail.

## 2. Fourth powers of matrices

Put $h=\nabla C/3$, $D=Dh$ (the derivative of $h$), $Y=W(h(g))$. The three slots of the polarized cubic are symmetric. Thus $D(v)z=D(z)v$, $D(v)v=2h(v)$ and $D$ is symmetric. The first trace vanishes by translation invariance on the mean-zero space. We use $\mathfrak S_j$ for the Schatten $j$ norm. The following estimates retain one power of the field in each matrix.
$$
 \begin{split}
 \|D(v)\|_{\mathfrak S_j}&\lesssim\lambda^{-1}\|W(v)\|_j
                                      \qquad (j=2,4),\\
 \|W(v)\|_4+\|\nabla_{\rm lat}W(v)\|_2+N^{-1}\|W(v)\|_2
                              &\lesssim |v| .                       \tag{2}
 \end{split}
$$
The second line is FI (2)'s variation estimate. The only frequency bounds needed are those for $|a_i|<\pi/2+1/10$ and distance $\lesssim\sqrt{T/\lambda}=o(1)$ from a commuting tuple, from CT (4). In particular the map to $W$ has symbol $\lesssim 1/|u|$ on nonzero frequencies, $u_i=e^{ip_i}-1$.

Here is a direct proof of the first line. For a translation-invariant matrix $R$ with that symbol bound (bounded zero mode allowed), multiplication by an array $f$ satisfies
$$
                 \|M_f R\|_{\mathfrak S_j}\lesssim\|f\|_j,\quad j=2,4.
$$
The row squares are bounded by the average of $|u|^{-2}$ up to log powers. For the fourth power sum $|f(x)|^2 |(RR^*)_{xy}|^2 |f(y)|^2$. Use $2ab\le a^2+b^2$ and the row squares of $RR^*$, bounded by the average of $|u|^{-4}$ away from zero, hence at most log powers in four dimensions. Fixed component labels and shifts only change constants. In the Hessian of $C$ put the first difference from $F_1$ on a variation. If it acts instead on $W(v)$, sum by parts and difference one of the two variations, keeping the shifts. The undifferentiated coefficient of $F_1$ is $O(J^b/N)$, so that slot on a variation is also bounded in second norm. This writes the matrix as a fixed sum of bounded operators composed with the displayed products or their adjoints and the factor $1/\lambda$. This proves (2).

For the chart Jacobian write $I+\sum_{l\ge1}D_l(Z)$ in the link output basis of BP §2 at field $Z$. Each $D_l$ is a finite sum of a row multiplier of degree $l$ times such a kernel $R$, with constants costing at most $c^l$ times fixed log powers by the exponential series. The log Jacobian at $Z/\lambda$ on $\|Z\|_4\lesssim N$ obeys
$$
 \log\frac{j(a,Z/\lambda)}{j(a,0)}
    =J_2(Z)/\beta+J_3(Z)/\lambda^3+O\big(\operatorname{poly}(J)
                                        \|Z\|_4^4/\lambda^4\big).   \tag{3}
$$
Indeed the linear trace vanishes on mean-zero fields. For a single trace use the row at its diagonal. For two factors, the products of the two opposite kernels have bounded absolute row and column sums up to log powers by Cauchy. Hence a trace of bidegree $(i,j)$ costs $\lesssim c^{i+j}\|Z\|_{i+j}^{i+j}$ by Hölder in displacement and position. This also gives the bilinear bound $|J_2(Z,Z')|\lesssim\|Z\|_2\|Z'\|_2$ with polarization understood. For three factors of total degree at least four use Schatten exponents $4,4,2$, placing the last on a factor of degree at least two. With four or more use four fourth norms and bound all other factors by their operator norms. Extra powers cost at most $\|Z\|_\infty$ each. Sum the geometric tail since $N/\lambda$ beats every log loss. For the cubic specifically these computations give
$$
 |J_3(Z)|\lesssim N\|Z\|_4^3,\qquad
 |\partial J_3(Z)[W(v)]|\lesssim N\|Z\|_4^2 |v|.                    \tag{4}
$$
For the product of three linear matrices use $4,4,2$ again with $\|Z\|_2\le N\|Z\|_4$. For the terms with fewer factors use the local third norm or the two-kernel bound, then polarize.

## 3. The sizes under the original Gaussian

Use $L^p$ below for Gaussian moments, for any fixed finite $p\ge2$. The following bounds include the dependence on $N$.
$$
 \begin{array}{ll}
 \|X\|_{L^p}\lesssim N,\quad \|\|W\|_\infty\|_{L^p}\lesssim1,
             &\||h|\|_{L^p}+\|\|Y\|_2\|_{L^p}\lesssim N^2/\lambda,\\
 \|\|Y\|_4\|_{L^p}\lesssim N/\lambda,
             &\||D(g)h(g)|\|_{L^p}\lesssim N^2/\beta .              \tag{5}
 \end{array}
$$
We recall two elementary Gaussian arguments. For polynomials of fixed degree the $L^p$ norm is at most a constant times the second norm, also for Euclidean outputs by summing squares and Minkowski. For a scalar, expand in Wick monomials generated by $e^{t\cdot g-|t|^2/2}$. Each degree has squared norm the factorial times the squared symmetric tensor norm. In an even moment the generating function pairs indices between distinct factors only. Each contraction is at most the product of tensor norms by merging two factors at a time along all their common indices and using matrix Cauchy, including tensor products for disjoint factors. This proves the bound by increasing to an even exponent. The Gaussian variance bound by the expected squared gradient follows from the same orthogonal expansion since differentiation counts each positive degree with its multiplicity.

The row bound proves both $W$ estimates by Gaussian tails. The vector $h$ has mean zero by translation invariance. Its scalar projection on $v$ has derivative $D(v)g$, so
$$
                  E\,hh^*\ \le\ \operatorname{poly}(J) W^*W/\beta
$$
as forms by (2), with $W$ here the linear map. Take a trace, also after applying $W$ on the left and $W^*$ on the right. The Fourier sums of both $|u|^{-2}$ and $|u|^{-4}$ are $\lesssim N^4$. This proves the second-norm bounds. By translation invariance each component of $Y$ therefore has second moment $\lesssim1/\beta$, since $N^4/V$ costs at most log powers. Use the polynomial moment bound to sum fourth powers. Finally $D h$ is odd with derivative $D^2+D(h)$. Its squared gradient summed over the output components has expectation bounded by
$$
             2E\|D\|_{\mathfrak S_4}^4+
             2E\|D(h)\|_{\mathfrak S_2}^2\lesssim N^4/\beta^2 .
$$
This is where keeping the fourth matrix norm is essential.

Two more consequences are
$$
 \left\|\left|\nabla_g\{J_2(W)-A_4(W)\}\right|\right\|_{L^p}
             +\left\|\left|\nabla_g\{\beta\operatorname{tr}D^2\}\right|
                    \right\|_{L^p}\lesssim N^2 .                    \tag{6}
$$
All three gradients are odd. For the quadratic forms the Hessians are $W^* L W$ with $\|L\|_{\rm op}\lesssim1$ by (2) and (3)'s bilinear estimate, so their Hilbert–Schmidt norms are $\lesssim N^2$ by the two fourth norms of $W$ as a matrix. For the quartic, two differentiated local factors are maps to shifted $W$, the other two multiply them. Put one multiplier on each differentiated factor and use (2)'s matrix product estimate twice. The Hilbert–Schmidt norm is $\lesssim X^2$. Apply the preceding Gaussian variance bound.

## 4. Pull back the Wilson weight

Use the direction $g\mapsto v=g-h(g)$ on
$$
 \mathcal A=\{X(g)\le H N,\quad |h(g)|\le H' N^2/\lambda\},
$$
where $H,H'$ are sufficiently large fixed powers of $1+J$ chosen in that order. On the whole convex fourth-norm ball of twice this radius the derivative perturbation has norm $\lesssim N/\lambda=o(1)$ by (2). The image of $\mathcal A$ is in $X<U_0$. It contains $\{X(v)\le HN/2,\ |h(v)|\le H'N^2/(4\lambda)\}$ by solving $g=v+h(g)$ on the ball of radius $H'N^2/(2\lambda)$ around $v$.

Both Gaussian complements have probability at most $e^{-cN^2}$. For $X$ use the Lipschitz estimate (2) and [CW158i (5)](cubic158i.md). For $|h|$ first project its argument onto the convex fourth-norm ball to obtain Lipschitz constant $\lesssim N/\lambda$ there and globally after extension, using the chosen $H$. Its mean is $\lesssim N^2/\lambda$ by (5) and Cauchy on the exceptional set. Choose $H'$ to absorb this loss. For the actual integral on $X(v)<U_0$ the omitted part costs at most
$$
                \exp[-c'N^2+o(1)T^2].                              \tag{7}
$$
Indeed FI (3)–(4)'s proof up to that point uses $U_0/\lambda$ and $N/\lambda$ small against logs, with no requirement $N^3/\beta=o(1)$. In detail $|\log w+C|\lesssim (N^2 X^2+X^4)/\beta+T X^2/\lambda$ by CW (2),(4). Absorb the last term by $T^2/J$ plus a log factor times $X^4/\beta$. In the exponential of any fixed multiple of $-C$ insert the square root of the Gaussian density for $v\mapsto v+s h(v)$ with twice the corresponding coefficient, using $v\cdot h=C$. Its integral before the root is at most one by injectivity, with determinant cost after the zero first trace $\lesssim N^2 X^2/\beta$. Cauchy leaves squared costs including $|h|^2$. Projecting onto $X\le U_0$ now gives Lipschitz constant $\lesssim U_0/\lambda$ and mean $\lesssim N^2/\lambda$ for $|h|$. The Gaussian tail for $X$ absorbs $X^4/\beta$ above a large log power times $N$ by $X^2\le U_0^2$. Thus every fixed positive moment of $w$ on this chart costs at most $\exp[\operatorname{poly}(J)(1+N^4/\beta)+o(1)T^2]$. Cauchy gives (7) since $N^4/\beta\ll N^2$ even with logs.

Put $Z=W-Y$. On $\mathcal A$ define the following polynomial for the log density after pullback, including the Gaussian and change of volume.
$$
 \begin{split}
 R(g)={}&\tfrac52 |h|^2-\tfrac32 h\cdot D h+C(h)
             -\tfrac12\operatorname{tr}D^2-\tfrac13\operatorname{tr}D^3\\
       &+\beta^{-1}(J_2-A_4)(Z)+\lambda^{-3}(J_3-A_5)(Z)-B(v).              \tag{8}
 \end{split}
$$
Indeed $C(g-h)=C(g)-3|h|^2+3h\cdot D h/2-C(h)$, while the Gaussian adds $C(g)-|h|^2/2$. The volume contributes $\log\det(I-D)$ with fourth-order remainder $O(\|D\|_{\mathfrak S_4}^4)$. Use (3) for the chart. The background cross beyond $B$ costs $\lesssim T N^2/\beta$ since its constant slot has size $T/\sqrt V$ and $\sum |Z_e|^3\lesssim N^4$. For the local action after degree five the error $\lesssim\sum |Z_e|^6/\lambda^4$ need **not** be small uniformly by the fourth norm. We address this error just below.

For (8) use two polynomial bounds $R_\pm=R\pm c_*\sum_e |Z_e|^6/\lambda^4$ with a sufficiently large absolute $c_*$. The actual logarithm lies between $R_{-}-o(1)(1+T)$ and $R_{+}+o(1)(1+T)$. The face expansion has uniformly bounded sixth derivatives on the chart. This interpretation of (8) will be used throughout.

Both polynomials have mean
$$
             E R_\pm=\beta^{-1}E(J_2-A_4)(W)+\tfrac12 E C^2
                                      -E B(g)+o(1)(1+T).            \tag{9}
$$
Indeed every term with one $Y$ in the even polynomials or no $Y$ in the odd polynomials has zero mean by parity. Each $Y$ costs $\lesssim1/\lambda$ in any fixed component moment. Thus the summed even errors and the fifth and sixth degree contributions cost $\lesssim N^4/\lambda^4$. For $J_2$ use the second norm of $Y$ in (5), and for $J_3$ the polarized (4). The remaining background mean error costs $\lesssim T N^2/\lambda^3$. The odd terms $h\cdot Dh$ and $\operatorname{tr}D^3$ vanish in mean, and $E|C(h)|\lesssim E(|h|\|Y\|_4^2)/\lambda\lesssim N^4/\lambda^4$ using the differentiated slot of the cubic. Gaussian integration by parts and homogeneity give $E C^2=3E|h|^2$, $E\operatorname{tr}D^2=2E|h|^2$ as in FI §4. This leaves the coefficient in (9).

## 5. Exponential control of the error

For either polynomial $f=R_\pm$ we have
$$
 \big(E|\nabla f|^2\big)^{1/2}\lesssim N^2/\beta+T N/\lambda .
                                                                    \tag{10}
$$
Here are details for the terms in (8).

* Use (5) on $2Dh$. Differentiating $h\cdot D h$ gives $2D^2h+D(h)h$, whose second norm costs $\lesssim N^3/\lambda^3$ by (2),(5). The derivative of $C(h)$ uses $3D h(h)$ with $2h(h)=D(h)h$. Use (6) for the quadratic trace. A unit derivative of the cubic trace is at most $3\|D\|_{\mathfrak S_4}^2\|D(v_1)\|_{\mathfrak S_2}\lesssim X^2N/\lambda^3$, $|v_1|=1$.
* For $J_2-A_4$ first differentiate at $W$ using (6). Replacing $W$ by $Z$ in that gradient costs $\lesssim N\|Y\|_2+(X+\|Y\|_4)^2\|Y\|_4$ before division by $\beta$, by second norms or four fourth norms respectively. The inner derivative $I-D$ has bounded moments in operator norm. For $J_3$ use (4). For a local term of degree $l=5,6$ the derivative before its coefficient costs $\lesssim \|Z\|_4^3\|Z\|_\infty^{l-4}(1+\|D\|_{\rm op})$ by four fourth norms. The supremum has moments bounded by log powers by (5) and a union bound on the Gaussian linear and centered quadratic coordinates. For the latter the Wick argument of §3 gives $L^p$ growth at most $Cp$ times the second norm by counting pairings, so one can take $p$ of order $J$.
* A variation of $B(v)$ costs $\lesssim (T/\lambda)\|Z\|_4(1+\|D\|_{\rm op})$ by Hölder with the constant background slot. These bounds imply (10) using $N/\lambda\le\beta^{-d}$.

The norm of the gradient on the set $\mathcal A$ enlarged by any fixed log powers is Lipschitz there with constant
$$
                    \lesssim N^2/\beta+T/\lambda=o(1).              \tag{11}
$$
For precision, use a product space with independent arguments $g,h$ in $X(g)\lesssim N,\ |h|\lesssim N^2/\lambda$. In the formulas for the gradient **after** chain differentiation take differences in those arguments. Use $\|\Delta D\|_{\rm op}\lesssim |\Delta g|/\lambda$ and on actual pairs $|\Delta h|\lesssim (N/\lambda)|\Delta g|$. Thus $Dh$ has difference $\lesssim N^2|\Delta g|/\beta$. Each additional $D$ or $D(h)$ contributes a bounded factor with variation $\lesssim |\Delta g|/\lambda$. The quadratic trace gradient uses two Hilbert–Schmidt norms $\lesssim N/\lambda$ on unit inputs, the cubic trace one more bounded operator. For terms at $Z$ use $\|Z\|_4\lesssim N$ and $\|\Delta Z\|_4\lesssim|\Delta g|$. The first and second derivatives before composition with $v$ cost respectively $\lesssim N^{l-1},N^{l-2}$ for the local degrees $l=4,5,6$, using suprema on extra slots. For $J_2,J_3$ the costs are $\lesssim N^3,N^2$ by (3)–(4) and polarization. For $B$ they are $\lesssim TN/\lambda,T/\lambda$. Differencing the inner derivative adds the first-derivative bound times $1/\lambda$. This proves (11) without convexity of the constraint on $h$.

We give the exponential argument because an ordinary variance bound for the log density does not suffice. Let $\delta_\beta=o(1)$ dominate (10) divided by $1+T$ with enough slack that, by Gaussian variance,
$\Pr(|f-Ef|>\delta_\beta(1+T))=o(1)$.
For each fixed $g$ in $\mathcal A$, draw a fresh standard $g'$. With probability at least $1/2$, $g'$ satisfies that deviation bound, belongs to $\mathcal A$, and the entire arc
$z=g\cos u+g'\sin u$, $0\le u\le\pi/2$, lies in a single prescribed log enlargement of $\mathcal A$. Indeed
$$
 h(z)=h(g)\cos^2u+h(g')\sin^2u+D(g)g'\sin u\cos u,
$$
and $E_{g'}|D(g)g'|^2\lesssim N^4/\beta$ by (2). Use Markov with an extra log power.

For any fixed real $s$ integrate $e^{s(f(g)-Ef)}$ on $\mathcal A$, restrict the auxiliary draw as above at price two, and use $f(g)-f(g')=-\int\nabla f(z)\cdot\dot z\,du$. Apply Jensen in angle and drop the restriction except that $z$ lies in the enlargement. Before restriction $z,\dot z$ are independent standard Gaussians. This bounds the integral by
$$
        2e^{|s|\delta_\beta(1+T)}
               E\big[1_{\rm enlarged}\exp(\pi^2 s^2|\nabla f|^2/8)\big].
$$
Extend the norm of the gradient from that enlargement with Lipschitz constant (11), by the infimum of cones. Its median is $o(1)(1+T)$ by (10) and the negligible exceptional probability. CW (5) gives Gaussian tails with scale (11) about the mean, hence the mean differs from the median by at most a constant times that scale. Integrating the tail gives an upper $\le C_s\exp(o(1)(1+T^2))$. To remove the fixed constant in the logarithm, use the deviation bound for the central integral and Cauchy with the bound at $2s$ on the exceptional part. For the lower keep only the central set. Consequently
$$
     \log E[1_{\mathcal A}e^{s(f-Ef)}]=o(1)(1+T^2).                 \tag{12}
$$
This holds also when $T$ grows, by factoring out the larger of the two upper error exponentials before adding their prefactors.

Substituting (9),(12) into (8) with both error brackets gives (1) on the image. The absolute values of the first two means there are $\lesssim N^4/\beta$ and $|EB|\lesssim TN/\lambda$ by BP (4), which uses the first-order kernel estimate only. Thus (7) is negligible on the logarithmic scale of (1), including for large $T$. For bounded $T$, the pullback divided by the exponential of the main terms converges to one in Gaussian $L^p$ on $\mathcal A$ for each fixed finite $p$, by the brackets, (10) and (12). For growing $T$ the corresponding positive moments are at most $\exp(o(1)(1+T^2))$. These statements use the polynomial transformation $g-h(g)$ and retain the domain restriction. They do not give comparison to the unmodified Gaussian for all Wilson link events.
