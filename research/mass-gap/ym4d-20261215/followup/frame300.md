# CF300. Correcting the initial gauge before the harmonic exchange

30 December 2026 UTC. Working argument on [HS300](switch300.md), [SH300](sharp300.md), [SG296](shift296.md) and [PR176i (1)](perimeter176i.md) at powers 8 and 16. [Finite checks](frame300.py). Same-family readings only. No empirical premise.

Use HS300's supplied isotropic four-dimensional pure SU(2) Wilson transfer, with both spatial halves, Haar probability, time links integrated and the true Perron divisor. Take stationary time first, $V=s^3$. For sufficiently large $\beta$, $k=\lfloor\beta^{1/6}\rfloor$, $L$ the least dyadic integer at least $\sqrt{\beta k}$ and even $s\ge128L$, on the whole centered invariant row space
$$
                \boxed{\quad 1-\rho_1\ge e^{-C V\beta^{-1/3}}.\quad}    \tag{1}
$$
This uses a larger minimum side and a higher fixed rectangle moment than SH300. The side restriction still holds eventually for every $s\ge2M$ on logarithmic running at $M/m\to A>0$. Only even sides are asserted here.

Use the two independent open paths, $P\ge1-\beta^{-6}$, the centered unit $f$, weight $w$, $[\,\cdot\,]_p$ and conditional frames of HS300 §§1–2 and SH300 §1. All shifts still depend only on the starts and independent frame randomness. The calculations through §4 also apply for integer $\tfrac12\beta^{1/6}\le k\le\beta^{1/5}$ with $L$ defined using that $k$. Put $J_0=1+\log\beta$.

## 1. Long open products at time zero

First use the **uncorrected** SG296 frame at this larger $L$. Write $U$ for the initial link array in that frame. For any straight positive coordinate run of $1\le R\le k$ links starting at any site, let $W_R$ denote its ordered product. Then
$$
 \|1-W_R(U)\|_{L^2(w)}\le C\sqrt{R/\beta},\qquad
 \|1-U_e\|_{L^4(w)}\le C J_0/\sqrt\beta .                              \tag{2}
$$
To prove the rectangle input on the weighted starts, in SG296 §1 replace the two fourth powers by eighth powers, $h$ by $\lceil\sqrt{16L}\rceil+2$ and the repeated power by 16. Every thickening fits and the inverse power of $P$ on this band is bounded since $h\beta^{-6}\to0$. Thus each rectangle of maximal side $b\le16L$ has chord of sixteenth norm $\le C\sqrt{b/\beta}$ both under $f^2\pi$ and under $\pi$, enough by domination of $w$. This argument uses no conditional estimate at prescribed bad starts.

For clarity, improve the sorting in SG296 §2. In the dyadic path with a common shift, first replace the suffix from the ancestor at level $j$ to its endpoint by the three direct coordinate runs in a prescribed order. Do this inductively from the smallest scales. One more level prepends at most three runs to the already sorted three. At most fifteen adjacent transpositions followed by exact mergers and cancellations suffice. At scale $i$ the rectangles have sides at most $2^i$. Summing the sixteenth norms of the errors through $j$ costs $C\sqrt{2^j/\beta}$ by a geometric sum. At the first shared ancestor for two endpoints of the $R$-run, cancel the common prefix. The two shortened suffixes and the run itself now form a loop of at most seven runs, sortable at the same order of cost since $R<2^j$. When there is no shared ancestor, include the two fixed-root prefixes and use scale $L$. All swaps stay within the lifted charts or their embedded extensions, with individual run lengths $\le16L$.

The fraction first meeting at $j$ is at most $\min(1,R/2^{j-1})$, since the endpoints differ on just one axis. The fraction still separated at the top is at most $R/L$. Thus the two **averaged** path quaternions $F(u),F(v)$ across the run satisfy
$$
       \|F(u) W_R-F(v)\|_{16}\le C\sqrt{R/\beta}
$$
by summing below and above $2^j=R$ separately. Comparing to one direct root path by the same sorting bounds the probability of a bad local normalization by $C(L/\beta)^8=O(\beta^{-16/5})$. After local normalization the run discrepancy still has second norm $O(\sqrt{R/\beta})$ and for one edge fourth norm $O(1/\sqrt\beta)$.

Use the SG296 Gaussian combination of the local frames. On a patch with both bump coefficients positive the discrepancy of its two raw terms is bounded by the previous chord plus $C R/L$. With just one positive coefficient the latter alone suffices. Thus the conditional standard deviation in the Gaussian numerator difference has second norm $O(\sqrt{R/\beta}+R/L)$ and for an individual edge fourth norm $O(1/\sqrt\beta)$. The second moment argument of SG296 §3 and the fourth moment regression of SH300 §1 give (2) since $R/L\le\sqrt{R/\beta}$. This step keeps the order of averaging before normalization.

## 2. Project out the rapid gauge gradients

Let $U_R$ now denote the **averaging operator** obtained by composing length-$R$ forward averages on the three spatial axes. Set $S_R=U_R^*U_R$, $A=\operatorname{Im} U$. Applying the average in the link direction first, telescoping the product $W_R$ as in SH300 §2 and using (2) gives
$$
 [U_R A]_2\le C\{1/\sqrt{R\beta}+R J_0^2/\beta\}
            \le C/\sqrt{R\beta}.                                    \tag{3}
$$
The remaining averages are contractions even on spatially nonstationary fields in the summed norm.

Write $\nabla$ for tail minus head, $\Delta=\nabla^*\nabla$ on vertices and $P_L$ for orthogonal projection onto gradients (zero at zero frequency). The same symbols for scalar convolution act componentwise. With the inverse taken on mean zero, put
$$
 \phi=\Delta^{-1}\nabla^*(I-S_k)A,\qquad
 \nabla\phi=P_L(I-S_k)A .
$$
The letter $L$ in $P_L$ denotes longitudinal. In any spatial $\ell^p$, $1\le p\le\infty$,
$$
       \|\phi\|_p\le C k\|A\|_p,\qquad
       \|\nabla\phi\|_p\le C\log(2+k)\|A\|_p.                          \tag{4}
$$
Indeed use the heat integral of the inverse. At derivative order $j=1,2$ the first norm of the differentiated kernel at time $u$ is bounded by $C(1+u)^{-j/2}$ by splitting heat as in HS300 (5). The symmetric probability kernel $S_k$ is supported on displacements of length at most $3k$ in lattice steps. The difference $I-S_k$ averages half of $(I-\tau_v)(I-\tau_{-v})$ for shifts $\tau$. Telescope each into at most $3k$ unit differences. Splitting heat into $j+2$ parts gives the other upper $C k^2(1+u)^{-1-j/2}$. Integrate the smaller upper, splitting at $k^2$. In particular there is no factor $s$ at the smallest nonzero frequency.

Make one more exact vertex change of frame by $q_v=\exp(-\phi_v)$, carrying it unchanged to time $k$. From here on $x_j$ denotes the first path in this **corrected** frame and $y_j$ the second in its own corrected frame. For $e=vu$ the new initial link is $q_v U_e q_u^{-1}$. The identity
$$
 q_v q_u^{-1}-1=\int_0^1 e^{-t\phi_v}(\phi_u-\phi_v)e^{t\phi_u}\,dt
$$
bounds its linearization error by $(|\phi_v|+|\phi_u|)|\nabla\phi_e|$. The error on $U_e-1$ from these two rotations is at most $(|\phi_v|+|\phi_u|)|U_e-1|$. Thus Hölder, (2) and (4) give
$$
 \operatorname{Im}x_0=(I-P_L+P_L S_k)A+E,\qquad
 [E]_2\le C k J_0^3/\beta,\qquad [1-x_0]_4\le C J_0^2/\sqrt\beta .      \tag{5}
$$
The last estimate uses $|q_v-q_u|\le|\nabla\phi_e|$. In particular the error involves one **difference** of potentials in the first product. A separate quadratic remainder for each rotation would be larger.

## 3. Spatial frequencies at both ends

Set $a_j=\operatorname{Im}(x_j-y_j)$ as in HS300. Then
$$
 [U_R a_0]_2\le C/\sqrt{R\beta},\qquad
 [U_R a_k]_2\le C\left(\frac1{\sqrt{R\beta}}+
              \frac{\sqrt{k/\beta}}{R}+\frac{Rk}{\beta}\right).         \tag{6}
$$
For the first inequality commute the contraction in (5) with $U_R$ and absorb $kJ_0^3/\beta$. Do **not** apply (2) directly to a corrected run. Instead apply [SH300 (3)](sharp300.md) to the difference of the two products on the same path at times zero and $k$, now on the $k$ by $R$ rectangle. Both end rotations cancel in the chord. The same even and odd replicated intervals work for every $R\le k$ with the prescribed margins. Linearize the **difference**, dividing by $R$. The error is bounded in second norm by $C R(k+J_0^4)/\beta$ by (5) and HS300 (2) for the transported fourth moment. This proves (6).

Use Fourier frequency size $z=(\sum_i|1-e^{ip_i}|^2)^{1/2}$. The multiplier modulus of $U_R$ is bounded below by an absolute constant for $z\le c/R$ by the finite geometric sums. On the ball $z\le 2^i/n$, for $i\ge0$, $1\le n\le k$, take $R=\max(1,\lfloor c n/2^i\rfloor)$ with small fixed $c$. At one the multiplier is identically one. Thus the ball-restricted second norm of $a_0$ is at most $C\sqrt{2^i/(n\beta)}$. For $a_k$ and $n=k$ it is at most $C(2^i/\sqrt{k\beta}+k^2/\beta)$.

For $h_j=H_j a_0$ with the HS300 extension, these bounds give
$$
 \begin{split}
 [h_j]_2&\le C/\sqrt{(1+j)\beta},\\
 [d h_j]_2+[h_{j+1}-h_j]_2&\le C/((1+j)^{3/2}\sqrt\beta)
                           \qquad(0\le j<k),\\
 \frac{\beta}{V} E_w|\langle h_{k-1},a_k\rangle|
        &\le C(k^{-2}+J_0^3\sqrt{k/\beta}).                           \tag{7}
 \end{split}
$$
On the transverse complement use the ball $z\le1/n$ followed by dyadic shells up to $2^i/n$, with $n=j+1$. The multipliers of $H_j$ and the indicated derivatives are bounded by $C e^{-cjz}$ and $C(z+1/k)e^{-cjz}$ from the hyperbolic formula, including $z=0$. The exponential on shells absorbs the powers of $2^i$ when $j\ge1$, and bounded spectrum handles $j=0$. For the terminal pairing use $n=k$, the two ball estimates and the extra prefactor $C/k$ in $\|H_{k-1}(z)\|\le C e^{-ckz}/k$ on this complement. Cauchy on each shell gives $C(k^{-2}+\sqrt{k/\beta})$ in total. On gradients $H_j=1-j/k$ and $d$ vanishes. Here (5) gives $[P_L a_0]_2\le C/\sqrt{k\beta}$ by (3). In the terminal pairing factor $S_k=U_k^*U_k$ in the leading term in (5), using (3) on one factor and (6) on the other. The error costs at most $C(\beta/k)(kJ_0^3/\beta)\sqrt{k/\beta}$ by (5) and HS300 (2). All estimates retain the absolute value in (7).

## 4. The nonlinear cost

Repeat the exact Haar switch and use (5)–(6) of [SH300 §3](sharp300.md). For one row index $j<k$ put $n=j+1$. In that section's **face** notation $A,B,c,F,E'$ (now $A$ is the chord sum), the averaged norms satisfy
$$
 \sqrt\beta[A]_4\le C(J_0^2+\sqrt n),\quad
 \sqrt\beta[B]_4\le C J_0^3,\quad
 \sqrt\beta[B]_2\le C n^{-1/2},\quad
 \sqrt\beta[c]_2\le C n^{-3/2},\quad
 \sqrt\beta[F]_4\le C .
$$
Use (5), HS300 (2) and (5), and the present (7). The last bound concerns *actual* plaquettes and temporal differences, unchanged in norm by the corrected frames. In particular $[E']_2\le C J_0^4(J_0^3+\sqrt n)/\beta$ including the initial real discrepancy.

For clarity the absolute errors per volume after multiplying by $\beta$ have the following upper bounds, up to absolute constants.

| Term of SH300 (6) | Bound at $n$ |
|---|---|
| $A^2\vert c\vert $ | $(J_0^4+n)n^{-3/2}/\sqrt\beta$ |
| $\vert F\vert \vert E'\vert $ | $(1+J_0^3/\sqrt n+1_{\{n=1\}}J_0^4)/\sqrt\beta$ |
| $\vert c\vert \vert E'\vert $ | $J_0^4(J_0^3+\sqrt n)n^{-3/2}/\sqrt\beta$ |
| $\vert E'\vert ^2$ | $J_0^8(J_0^6+n)/\beta$ |

The second row uses orders $4,2,4$ for $|F| B(A+B)$, hence the leading $1$ carries no logarithm. Sum from one to $k$. The total is at most $C k/\sqrt\beta$, since each fixed power of $J_0$ is smaller than any positive power of $k$ eventually. With (7) and $J$ the full action change this gives
$$
                E_w J\le C V(k^{-2}+k/\sqrt\beta).                   \tag{8}
$$
Set $k=\lfloor\beta^{1/6}\rfloor$. HS300 (8) proves (1) upon absorption of $2k$ and treatment of the remaining spectrum there. Thus the squared loss for every normalized centered unit, also after an arbitrary earlier wait, is at least $1-(1-e^{-CV\beta^{-1/3}})^{2M}$ over $M$ steps.

## 5. Discrimination and decision

The estimate excludes even a sign of vanishing stationary weight with one-step loss $e^{-V\beta^{-1/4}}$ as $\beta\to\infty$ in these sizes. Such a sign fits SH300. A hidden sign with loss $e^{-V/\sqrt\beta}$ still fits (1), and the independent gapped signs and zero-mode-deleted massless Bose law of HS300 §6 both fit. These controls test the strength of the conclusion. The latter massless law fails [GA30.5](activation30.md#limits-and-discrimination). On $\beta\asymp\log m$ the lower in (1) vanishes in the space-first limit and the guaranteed loss tends to zero even at fixed $M/m$ on the smallest physical seed cubes. No nontrivial total interacting construction, vacuum uniqueness in the limit or positive physical lower follows.

**Decision.** The frame change controls all three colors, including longitudinal high frequencies, without conditioning on favorable starts. The next large charge is the second row of the table. Retain the actual sign of that pairing, challenge its longitudinal part with a conditional vertex rotation and its transverse part with spatial rectangles. For a uniform result seek a way to avoid switching every spectator. The product test of HS300 still forbids assuming that a bounded full-exchange cost is necessary for a gap.
