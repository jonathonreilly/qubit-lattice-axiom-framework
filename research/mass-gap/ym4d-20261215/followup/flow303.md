# AF303. Summing all late Wilson returns by an angular comparison

30 December 2026 UTC. Working argument, same family in separate contexts. [Rational checks](flow303.py). No independent verification. The quantitative input is [PC301 (1)](slab301.md), conditional on the tile and frame estimates there. The comparison itself does not need those estimates.

## 1. One period and the full resolvent

Use the ordinary four-dimensional isotropic pure SU(2) Wilson transfer at finite periodic spatial side $s\ge4$, probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, $0<\beta<\infty$, both spatial half weights and integrated time links. Take stationary time first. As in [VE301](edge301.md), let $K=P^b$ be the true Perron transform at any integer $b\ge1$, $k$ its kernel against the invariant row probability $\pi$, $1,\lambda_1,\ldots$ its decreasing positive eigenvalues with multiplicity. This compact positive semidefinite transfer has continuous strictly positive kernel, simple top and finite trace. Define
$$
 u(x)=\sqrt{k(x,x)},\quad A=\pi u,\quad dQ=u\,d\pi/A,\qquad
 c(x,y)=\frac{k(x,y)}{u(x)u(y)},\qquad D=\max_{x,y}\frac1{c(x,y)}.
$$
Thus $0<c\le1$. All Perron factors cancel in $c$. For exact maximum absolute log cross ratio $U$, $D=e^{U/2}$, by taking the two diagonal pairs and using $1/D\le c\le1$ on all four entries. An upper on $U$ works throughout.

Write $S=\operatorname{Tr}K-1$ and $G=\sum_{j\ge1}(\operatorname{Tr}K^j-1)$. Then
$$
\boxed{\quad
 G=\sum_{i>0}\frac{\lambda_i}{1-\lambda_i}
 \ \le\ E_{Q^2}\frac{1-c}{c}
 \ \le\ D\frac{S}{1+S}\ \le\ D-1 .\quad}                         \tag{1}
$$
Here $Q^2$ means two independent draws. This costs a single power of $D$ for the entire sum. In particular, at any $q>1$,
$$
 \operatorname{Tr}K^q-1\le (D-1)\frac{(q-1)^{q-1}}{q^q}.           \tag{2}
$$
This improves the $O(D^2/q^2)$ estimate of VE301 (3) when $q\ll D$. The pointwise diagonal in VE301 need not have the same improvement.

**Proof.** For centered real $h$, bounded $w$ of mean one and real $g$ in the row Hilbert space,
$$
 \langle h,g\rangle=\tfrac12\int(g_x-g_y)(h_x w_y-h_y w_x)\,d\pi_x d\pi_y.
$$
Use Cauchy with weight $k$ on the first difference, then $g=(I-K)^{-1}h$ on the centered subspace. The first quadratic form is $\langle g,(I-K)g\rangle$. Thus
$$
 \langle h,(I-K)^{-1}h\rangle
   \le\tfrac12\int \frac{(h_x w_y-h_y w_x)^2}{k(x,y)}\,d\pi_x d\pi_y .
$$
Use $h=\sqrt{\lambda_i}f_i$ for each centered orthonormal eigenfunction and sum. The full Gram is $k$ by Mercer's theorem on a compact space with full support. Summing the right side including the constant and then subtracting its contribution gives
$$
 G\le \int\frac{u_x^2w_y^2}{k(x,y)}\,d\pi_xd\pi_y-1
       -\tfrac12\int\frac{(w_x-w_y)^2}{k(x,y)}\,d\pi_xd\pi_y .       \tag{3}
$$
Use monotone convergence on the squares. The choice $w=u/A$ gives the first bound of (1). Now $E_{Q^2}c=1/A^2$ by the Markov normalization, $A^2\le\pi u^2=1+S$, and $(1-c)/c\le D(1-c)$. Since $G\ge S$, necessarily $S\le D-1$, including $S=0$. Maximizing $(1-\lambda)\lambda^{q-1}$ proves (2).

## 2. A tilted comparison and the sharp heat curve

For $D>1$ one has
$$
 \boxed{\quad
 \sum_{i>0}\frac{\lambda_i}{D-1-D\lambda_i}\le1,\qquad
 \operatorname{Tr}K^q-1\le
 \max_{m\in\mathbb N,\ m\ge1}m\left(\frac{D-1}{D+m}\right)^q
 \quad(q>1).\quad}                                                   \tag{4}
$$
Every denominator is positive. The first inequality gives the ordered bound $\lambda_i\le(D-1)/(D+i)$ and in particular worst norm survival $(D-1)/(D+1)$. For $D=1$, $c=1$ and the Markov condition gives $K=\Pi$, the projection onto constants.

**Proof.** Put $H=u_x u_y$. Since $K-\Pi$ is positive semidefinite with continuous kernel, $u\ge1$. The Markov operator
$$
 L=(DK-\Pi)/(D-1)
$$
has strictly positive continuous kernel. Indeed $Dk\ge H\ge1$ and $H=1$ implies $k=1$ by Cauchy for the kernel $k-1$. On centered functions it is $DK/(D-1)$, so simplicity of its top gives $D\lambda_i<D-1$. Apply the proof of (3) using the Dirichlet form of $L$ but **the original** vectors $h_i=\sqrt{\lambda_i}f_i$ and $w=u/A$. Dividing by $D-1$ gives
$$
 \sum_{i>0}\frac{\lambda_i}{D-1-D\lambda_i}
 \le A^{-2}\int\frac{H(H-k)-(u_x-u_y)^2/2}{Dk-1}\,d\pi_x d\pi_y .
$$
Drop the negative term. Add $0<\epsilon<1$ to the denominator and then bound the regularized integral from above by replacing $Dk$ by $H$ since $H-k\ge0$. With that replacement the $H(H-1)$ part of the numerator contributes at most $A^2$ before division. The $H(1-k)$ part contributes at most zero. Indeed
$$
 \frac{H}{H-1+\epsilon}
 =\sum_{n\ge0}(1-\epsilon)^n u_x^{-n} u_y^{-n},
$$
and each term paired with $1-k$ is nonpositive by $K-\Pi\ge0$ in operator order. Let $\epsilon\downarrow0$ in the regularized integral before the replacement, using monotone convergence. This proves the first half.

Set $x_i=D\lambda_i/(D-1-D\lambda_i)$, so $\sum x_i\le D$. For any finite sublist maximize the sum of $f(x)=(x/(1+x))^q$ at this budget. A maximizer spends the budget. If two positive entries satisfy $a<b$, stationarity forces $f'(a)=f'(b)$, or
$$
 \frac{q-1}{q+1}=\frac{s_1}{s_0},\qquad s_j=\log((b+j)/(a+j)).
$$
This ratio is strictly greater than
$[(1+a)^{-1}+(1+b)^{-1}]/[a^{-1}+b^{-1}]$, since
$$
 \frac{s_j}{(a+j)^{-1}+(b+j)^{-1}}=\frac{(b-a)s_j}{2\sinh s_j}
$$
increases from $j=0$ to $j=1$. Thus $f''(a)+f''(b)>0$ by the log derivative of $f'$, impossible on the line of constant sum. All positive entries equal $D/m$ for some integer $m\ge1$. Multiplying by $((D-1)/D)^q$ and increasing the finite list gives (4). The continuous maximum in $m$ is at $D/(q-1)$, so compare just floor and ceiling with each clipped below by one.

**Sharpness.** On $m+1$ labels with uniform probability take $K=\lambda I+(1-\lambda)\Pi$, $\lambda=(D-1)/(D+m)$. Its angle off the diagonal is $1/D$. Both the tilted bound and $G=D S/(1+S)$ are equalities. It attains the heat upper for an optimizing $m$, including the single excited level at sufficiently late periods. As $m\to\infty$ at fixed $D$, $G\to D-1$. These are positive controls, not Wilson realizations.

## 3. The Wilson budget and its limitation

Under PC301, for every $\epsilon>0$ at sufficiently large $\beta$, $s\ge8\lceil\sqrt\beta\rceil$, take
$$
 D\le \exp\!\left(\frac{C_\epsilon s^3\beta^{1+\epsilon}}
                         {2\min(b,\lceil\sqrt\beta\rceil)^3}\right).
$$
For example $\log\operatorname{Tr}P^{bq}\le\log(1+(D-1)/q)$ for $q\ge1$. At fixed log cross budget this halves the leading log cost from VE301 for $\log q=o(\log D)$. It does not improve the power of $\beta$ with an unspecified constant. The sharper integrated quantity $B=E_{Q^2}(1/c-1)$ in (1) gives worst norm survival at most $B/(1+B)$ per period. This includes every centered unit left after any previous wait and renormalization. It sees a single level $\lambda\uparrow1$ however small its original overlap. A zero-energy sign approached by a sequence of positive transfers makes $G$ diverge. An exact extra invariant would break strict positivity and the centered inverse.

On the logarithmic [UV235](outside235.md) running, $m$ links per physical unit, $M/m\to A_0\in(0,\infty)$, a uniform $B=O(1)$ at $b=M$ over all large sides would suffice for physical loss. But even independent gapped signs with fixed interval ratio $r\in(0,1)$ have $G\ge(1+r)^N-1$ at $N$ bits. The full trace is excessive on growing volumes. Use the **single** side $s=2M$ of [OR263 (1)](orbit263.md) instead. There $B\le1/9$ at $b=M$ or $B(q-1)^{q-1}/q^q\le1/9$ at $b=M/q$, integer $q>1$ dividing even $M$, suffices by (1)–(2). A massless oscillator of frequency $2\pi/s$ violates uniform all-side loss at $M$ as $s/M\to\infty$. The even massless Bose control of OR263 §5 also fails these compact sufficient bounds since its ordinary excited heat already exceeds $1/9$. The PC301 budget allows such slow levels. At the growing logarithmic period it remains much too large for [GA30.5](activation30.md#limits-and-discrimination).

**Decision.** Keep (1) for simultaneous control of the entire late trace. Retire the worst angle alone as a way to improve the power in the current budget. Attack the integrated comparison at one compact size, in particular how to bypass extremely small angles between otherwise well-connected rows. A total nontrivial interacting match and uniqueness in the required limiting construction remain separate obligations. No physical gap or result for general gauge groups follows.
