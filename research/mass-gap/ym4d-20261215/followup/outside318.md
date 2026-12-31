# SH318. A short heat integral for the signed Wilson exchange

31 December 2026 UTC. Working argument on [HS300](switch300.md), [SH300](sharp300.md), [CF300](frame300.md), [WT300](ward300.md) and their [PR176i (1)](perimeter176i.md) inputs through order sixteen. [Exact local and exponent checks](outside318.py). The improvement concerns the **whole centered space** at finite side. The exponent remains extensive.

## 1. Statement and source of the method

Take the ordinary four-dimensional isotropic SU(2) action $\beta|1-U_p|^2/2$ once per positive face, probability Haar, both spatial half weights and all temporal integrations. Take stationary time first on an even spatial torus of side $s$. Write $V=s^3$, $P$ for the Markov conjugate of the transfer divided by its actual top, $\rho_1$ for its centered invariant norm. Set
$$
 k=\lfloor\beta^{.21}\rfloor,\qquad W=\lceil\beta^{.14}\rceil,\qquad
 r=\lceil\beta^{.06}\rceil,\qquad L=2^{\lceil\log_2\sqrt{\beta k}\rceil}.
$$
On the listed inputs, for sufficiently large $\beta$ and $s\ge128L$,
$$
               \boxed{1-\rho_1\ge\exp(-C V\beta^{-.42})}.              \tag{1}
$$
In particular every centered survivor normalized after any earlier wait has squared loss at least $1-(1-\exp(-C V\beta^{-.42}))^{2M}$ over any $M$ further steps.

Paul Dario and Wei Wu, [Parallel spin wave for the Villain model, Proposition 2.19](https://arxiv.org/pdf/2507.04098#page=16), express covariance of smooth compactly supported tests under their interface measure by pairing a derivative with a solution for the other derivative. [Proposition 4.3 and §4.1.2](https://arxiv.org/pdf/2507.04098#page=31) use an integrated parabolic kernel for the Green matrix with a square-integrable source along the Langevin dynamics and differentiate the equation in (4.8), retaining the coefficient derivative. Here we use only that strategy. We stop an elementary heat integral early, use the true Wilson action derivative on interior links and retain the derivative on the curvature test. The antisymmetric color contraction kills its constant part. No Villain representation, convexity or estimate on random elliptic coefficients is assumed.

Use the HS300 pair of independent open paths in temporal gauge and real invariant centered unit $f$ in the band $P\ge1-\beta^{-12}$. The density of each path is $\lambda^{-k}\Omega(X_0)\Omega(X_k)\prod_{j<k}T_0(X_j,X_{j+1})$ of HS300 §2. Weight their product by $w=|f(X_0)-f(Y_0)|^2/2$ of mean one. Keep the start-dependent corrected frames of CF300, writing $x_j,y_j$ for the two rows, $A_j=\operatorname{Im}x_j$, $a_j=\operatorname{Im}(x_j-y_j)$, $h_j=H_j a_0$ for the HS300 harmonic extension with $h_k=0$. Write $[B]_p=(V^{-1} E_w\sum|B|^p)^{1/p}$ on sites, links or faces. The symbol $\lesssim_*$ allows fixed powers of $1+\log\beta$. Constants may absorb bounded multiplicities and adjacent shifts. All such norms include the frame randomness.

## 2. The harmonic boundary term

We first justify extending the scale used in CF300 and WT300. In CF300 §1 the sixteenth moment argument still fits since $s\ge128L$, the inverse-band factor stays bounded and the exceptional probability $O((L/\beta)^8)=O(\beta^{-3.16})$ suffices for the fourth norm. The bound $R/L\le\sqrt{R/\beta}$ holds through $R=k$. In CF300 (3) and (5) the error $O_*(k/\beta)$ fits $1/\sqrt{\beta k}$ since $k^3\ll\beta$ by a power. Thus
$$
 [1-x_0]_4\lesssim_*\beta^{-1/2},\quad
 [U_R A_0]_2\le C/\sqrt{R\beta}\quad(1\le R\le k),
 \qquad [x_j-x_0]_8\le C\sqrt{j/\beta}.
$$
Here $U_R$ is the three-axis forward average, $S_R=U_R^*U_R$. The last estimate is HS300 (2) at order eight as in WT300 §2, with replacement cost $O(\sqrt{k}\beta^{-6})$ in the moment. For spatial plaquette chords $F$ and temporal differences the bound $[F]_8\le C/\sqrt\beta$ follows as in WT300 §5. The same bounds apply to $y$. For $n=j+1$, $0\le j<k$, write $c$ for $dh_j$ or $h_{j+1}-h_j$ up to sign, $d$ the spatial curl. Then
$$
 [h_j]_4\lesssim_*\beta^{-1/2},\quad [h_j]_2\le C/\sqrt{n\beta},\quad
 [c]_2\le C/(n^{3/2}\sqrt\beta),\quad [c]_4\lesssim_*1/(n\sqrt\beta).
                                                                    \tag{2}
$$
The first three use HS300 (5) and the same dyadic summation as CF300 (7) with the initial bounds above. For the last one use the walk in HS300 (5) with exit time $\tau$, $D=d^*d$. The operators $d e^{-uD}, D e^{-uD}$ have fourth-norm bounds $C(1+u)^{-1/2}, C(1+u)^{-1}$ since the derivatives remove gradients and scalar heat suffices. For $p=1/2,1$,
$$
 E_j[1_{\{J_\tau=0\}}(1+\tau)^{-p}]\le C_p(1+j)^{-2p}.
$$
Indeed integrate $t^{p-1}e^{-t}/\Gamma(p)$ against the Laplace transform on exit at zero. The latter is bounded by $e^{-j\operatorname{arcosh}(1+t/2)}$ by removing the upper barrier and solving the two-neighbor recurrence. Split at one. Thus $dH_j$ has norm $O(1/n)$ and $DH_j$ has norm $O(1/n^2)$. Telescope the second differences $DH_i$ from the terminal difference, whose norm is $O(\log(2+k)/k)$ by WT300 §5.

For the other end improve CF300 (6). For each prefix of length $i\le R\le k$, write $B_i(j)$ for its product at row $j$. By SH300 (3) with the actual time-by-prefix rectangle,
$[B_i(k)-B_i(0)]_4\le C\sqrt{k/\beta}$. The proof there only requires the disjoint alternating rectangles, the stated band replacement and the period margins. The same proof at times $0\le j\le k$ and run lengths $l\le W$ gives $[B_l(j)-B_l(0)]_4\le C\sqrt{k/\beta}$, using the longer of $j,l$ for PR176i and treating $j=0$ separately. In the telescoping product expansion, after subtraction the error per link in replacing the product difference by the sum of link differences is
$$
 (B_i(k)-B_i(0))(x_{k,e}-1)+(B_i(0)-1)(x_{k,e}-x_{0,e}),
$$
where $i$ is the length before that link. Its second norm is $O_*((k+R\sqrt{k})/\beta)$ by $[B_i(0)-1]_4\le C_* R/\sqrt\beta$. Average in the link direction first. This proves
$$
 [U_R a_k]_2\le C\left((R\beta)^{-1/2}+\sqrt{k/\beta}/R\right)
                     +C_* k^{3/2}/\beta .
$$
The last term is $o(1/\sqrt{k\beta})$ since $k^4\ll\beta$ by a power. Hence
$$
             (\beta/V) E_w|\langle h_{k-1},a_k\rangle|\le C k^{-2}.   \tag{3}
$$
To see this, first separate the initial frame error in CF300 (5) for both paths. On the transverse ball of frequency size at most $2^i/k$, the second norms of the leading initial term and $a_k$ are at most $C 2^{i/2}/\sqrt{k\beta}$ and $C 2^i/\sqrt{k\beta}$ by the averaging multiplier in CF300 §3. The terminal multiplier on successive shells costs $C e^{-c2^i}/k$ and on the initial ball $1/k$. On gradients factor $S_k$ between the two fields as in CF300 (5)–(7). The initial frame error in CF300 (5) costs $O_*(\beta^{-1/2})$ here. Indeed before the correction the potential has second norm $O(\sqrt{k/\beta})$ by the ball summation of WT300 §5. Thus the error has $L^{4/3}$ norm $O_*(\sqrt{k}/\beta)$, its image under $H_{k-1}$ costs another $O_*(1/k)$ and $[a_k]_4\lesssim_*\sqrt{k/\beta}$. This explains why the full error was separated before the longitudinal split.

## 3. Separating the two spatial projections

Use $P_L$ for the spatial gradient projection, zero on constants, $\nabla$ for tail minus head and $\Delta$ for the positive scalar spatial Laplacian. Put
$$
 Q=P_L(I-S_W)=\nabla\mathcal K,\quad
 \mathcal K=\Delta^{-1}\nabla^*(I-S_W),\qquad
 B=(I-P_L)(I-S_W).
$$
The inverse vanishes on constants. WT300 §2 gives $\|\mathcal K\|_{p\to p}\le CW$, $\|Q\|_{p\to p}+\|B\|_{p\to p}\le C\log(2W)$ for $1\le p\le\infty$. These operators are scalar in color. For $0\le j\le k$,
$$
 \begin{split}
 [(I-Q)A_j]_4 &\lesssim_* \beta^{-1/2},\\
 [S_W A_j]_{8/3}+[Q A_0]_{8/3}
     &\lesssim_*\beta^{-1/2}(W^{-1/4}+k^{-1/4}+\sqrt k/W+Wk/\sqrt\beta),\\
 [e^{-r^2\Delta} B A_j]_{8/3}
     &\lesssim_*\beta^{-1/2}(r^{-1/2}+W\beta^{-1/4}).
 \end{split}                                                       \tag{4}
$$
The following estimates justify the three lines.

* For $Z=A_j-A_0$ repeat WT300 (4)–(5) with $W$ in place of its $R$. The product difference has per-pair fourth-norm error $e\lesssim_*\sqrt k\,\beta^{-3/4}$ using the eighth-norm increment above and $[1-x_j]_8\lesssim_*\beta^{-1/4}$. Thus $[S_W Z]_4\lesssim_*\sqrt{k/\beta}/W+W e$. The heat recurrence there gives $[B Z]_4\lesssim_*\beta^{-1/2}+W e$, using $W\sqrt k\le C\beta^{.245}$. Together with the initial fourth norm this proves the first line.
* The initial $[S_W A_0]_2$ is bounded by $C/\sqrt{\beta W}$ and $[Q A_0]_2$ by $C/\sqrt{\beta k}$ from CF300 (5) and (3) there. Interpolate with the fourth bounds at equal weights. For $S_W Z$ in order $8/3$, use the eighth-norm increment against the **fourth** norm of the other factor. This replaces $W e$ by $C_* W k/\beta$. Consequently the middle line gives $O_*(\beta^{-1/2-.035})$.
* For a spatial square of side $l\le W$ the ordered chord has fourth norm $O(\sqrt{l/\beta})$ as in WT300 §2. Linearize its boundary at row $j$ directly. The error divided by area has $L^{8/3}$ norm at most $C[1-x_j]_{16/3}^2\lesssim_* \beta^{-3/4}+k/\beta$, by boundedness and the initial fourth norm, then the eighth-norm increment. The boundary sum is the sum of $d A_j$ on the square. As in WT300 (5), average this curl on squares of side $\lfloor c\sqrt u\rfloor$ in each face plane, at least one, and telescope the remaining shifts after half the heat time. This bounds $g(u)=[e^{-u\Delta}d A_j]_{8/3}$ by $C_*((1+u)^{-3/4}/\sqrt\beta+\beta^{-3/4})+g(u/2)/4$ for $1\le u\le W^2$ by taking $c$ small. At smaller times use the unit square. Iterate and use contraction past $W^2$. In the integral $B A_j=\int_0^\infty d^*(I-S_W)e^{-u\Delta}d A_j\,du$ retain the extra heat $r^2$. Up to $2W^2$ integrate $C(1+u)^{-1/2}g(r^2+u/2)$, thereafter integrate $C W^2 u^{-3/2}g(W^2)$. This proves the last line.

## 4. The cubic terms of the true switch

Use HS300 §4, keeping both starts, exchanging the two paths after zero and translating them on the left by $\exp(\pm h_j)$. The weights at the starts are unchanged, as are the two terminal Perron factors together. Write $J$ for the new action less the old on the pair. Carry out the calculation in the two frozen frames. For each translated path compare to the original path it translates, using the prescribed opposite start on the first bond. After the harmonic boundary term of (3), use the exact WT300 §3 remainder for each squared chord,
$$
             2(F-L_f)\cdot c+2F\cdot E'+2c\cdot E'+|E'|^2,            \tag{5}
$$
where $F$ is the original chord, $L_f$ its first-order imaginary expression, and $E'=F'-F-c$. Among the first, third and fourth terms, only the first on **spatial** faces needs a new argument. On a temporal bond $F-L_f$ is real. Put $U$ equal to the local sum of link chords to one, $D_h$ the local sum of shift lengths, and include both starts where needed. The temporal chord is the raw difference of the two link quaternions. Then $[U]_4\lesssim_*\sqrt{n/\beta}$, $[D_h]_4\lesssim_*1/\sqrt\beta$, $[D_h]_2\lesssim_*1/\sqrt{n\beta}$ and $[E']_2\lesssim_*\sqrt n/\beta$ by the product bound of WT300 §3. All costs are per unit volume after multiplying by $\beta$ and summing the times.

* The last two terms cost $O_*(\beta^{-1/2}+k^2/\beta)$ by (2). For $F\cdot E'$ on temporal bonds, the initial crossing costs $O_*(\beta^{-1/2})$. On later bonds use WT300 §3. The shift times the temporal difference is orthogonal to that difference. What remains is bounded by $C|F|(|c| U+D_h^2)$.
* On spatial faces $F-L_f$ paired with $c$ gives signed terms $c\cdot(A_{j,e}\times A_{j,e'})$ with fixed coefficients, plus $O(|c| U^3)$. The error costs $O_*(k^{3/2}/\beta)$ by (2) in order four. In $F\cdot E'$ keep the terms $\operatorname{Im}F\cdot(h_{j,e}\times A_{j,e'})$. Indeed the first variation of each ordered factor has linear imaginary part in the shift, then products of a shift with an imaginary link. The imaginary quadratic products are cross products. The real part of $F$ has magnitude $|F|^2/2$. The remaining cost is bounded by
$$
 C\big(|F|D_h^2+|F|D_h U^2+|F|^2D_h U\big).
$$
Taylor's formula gives these bounds uniformly on unit links, since the second translation derivatives are bounded by $C D_h^2$ and the deviation of each real link part from one is quadratic. The three displayed terms and the later temporal terms together cost $O_*(k^{1/4}/\sqrt\beta+k^2/\beta)$. For $|F|D_h^2$ use orders $8,8/3,2$ with $[D_h]_{8/3}\lesssim_* n^{-1/4}/\sqrt\beta$, for $|F|D_h U^2$ use $4,4,2$, for $|F|^2D_h U$ use $4,2,4$ on the three factors, and for $|F||c|U$ use $4,2,4$.

For each remaining type single out one factor $A_j$, so the pairing is $\langle G_j,A_j\rangle$. In type I the coefficients of $G_j$ are bounded local sums of $c\times A_j$, and in type II of $h_j\times\operatorname{Im}F$. Signs and the order of the factors are immaterial for the estimates, but antisymmetry is necessary.

### The gradient part in both types

For $Q(A_j-A_0)$ set $\chi=\mathcal K G_j$. By self-adjointness the pairing uses $\nabla\chi$ against $A_j-A_0$. Apply WT300 (7) to the rotation of all rows strictly after $t$ for each $0\le t<j$. Since $w,h,c$ only use the starts, this identity holds with the full weight including on rare starts. In the tangent replacement of the two copies of $x_{t+1}$ by one the cost per $t,j$ is at most
$$
 C\beta[\chi]_p[x_t-x_{t+1}]_q[1-x_{t+1}]_4
 \quad\text{with}\quad (p,q)=(2,4)\text{ or }(8/5,8).
$$
For type I, (2) gives $[\chi]_2\lesssim_* W/(\beta\sqrt n)$ by orders $4,4$. For type II, $[\chi]_{8/5}\lesssim_* W/(\beta\sqrt n)$ by orders $2,8$. Thus both tangent errors together cost $O_*(W k^2/\beta)$.

In the derivative of the test in WT300 (7), each entry of $\mathcal K$ is at most $CW$ in magnitude. Only boundedly many terms at the rotating vertex vary. For type II the face varies by conjugation at its base, giving $C W[F]_2[h_j]_2$ per $t,j$. In type I, for generator $b$ at a vertex the derivative of the nearby imaginary link is $\pm b+O(|1-x_{j,e}|)$ when incident. Its constant part vanishes in the $b$ component of $c\times(\pm b)$. Thus the cost is at most $C W[c]_2[1-x_j]_2$ per $t,j$. The derivative costs already include the action scaling since WT300 (7) includes the factor $\beta$. The sum is $O_*(W k^{3/2}/\beta)$.

In type I, pairing the remaining $(I-Q)A_j+Q A_0$ costs $O_*(\beta^{-1/2})$ by orders $2,4,4$ for $c,A_j$ and this remainder, with (2), (4) and a harmonic sum. In type II, $[G_j]_{8/5}\lesssim_*1/(\beta\sqrt n)$. The middle estimate of (4) bounds the $S_W A_j+Q A_0$ cost by $O_*(\sqrt k\,\beta^{-.535})$. It remains to pair $G_j$ of type II with $B A_j$.

## 5. An interior Wilson derivative in place of the unsmoothed transverse link

Let $\mathcal D=\Delta+\Delta_t$, where $\Delta_t$ is the positive scalar time Laplacian on the integer line. Extend $A$ by zero outside $[0,k]$. Keep the true endpoints. At times of distance at most $8r^2+2$ from either end, pay for $B A_j$ directly by (4) and $B=I-Q-S_W$. The total cost is $O_*(r/\sqrt\beta)$ by summing $n^{-1/2}$. At the other times use
$$
          BA_j=(e^{-r^2\mathcal D}BA)_j+
                     \int_0^{r^2}(e^{-u\mathcal D}B\mathcal D A)_j\,du .
                                                                    \tag{6}
$$
The first term costs $O_*(\sqrt{k/\beta}(r^{-1/2}+W\beta^{-1/4}))$ by the last line of (4) and time averaging. In the integral the total time weight at indices outside $1,\ldots,k-1$ is $O(e^{-c r^2})$ for each $u$ by the Poisson jump count of mean $2u$. Even after all polynomial factors its cost is negligible by boundedness of $A$ and the operator bound on $B$.

At an interior link $e$ of time $i$, let $D_{i,e,b}$ be left differentiation by a unit imaginary basis vector $b$. Define the three components of $Y_{i,e}$ by differentiating the original action on that path divided by $\beta$. Its linearization is
$$
        Y=(\Delta_t+d^*d)A+E,\qquad [E_i]_2\lesssim_* k/\beta .
$$
Indeed the time differences give $2A_i-A_{i-1}-A_{i+1}$, and a face derivative gives its signed linear curl, since the derivative of the face product at identity is $\pm b$. The remaining error is bounded by $C$ times the sum of squared neighboring link chords, by expanding the fixed products and using $1-\operatorname{Re}x=|1-x|^2/2$. In particular $B\mathcal D A=B(Y-E)$ there since $B$ annihilates gradients. The error in (6) costs at most $C_* r^2 k^{7/4}/\beta$ by $[G_j]_2\lesssim_* n^{-1/4}/\beta$ from orders $8/3,8$.

For the $Y$ term use the exact integration identity
$$
      \beta E_w\big(Y_{i,e}^b\, G_{j,e'}^b\big)
                       = E_w D_{i,e,b}G_{j,e'}^b.                     \tag{7}
$$
Condition on starts and frame choices. Haar measure is invariant and no endpoint, shift or Perron factor is differentiated. The intervening kernel is deterministic and scalar in color. The derivative vanishes unless $i=j$ and the edge enters the indicated plaquette. At such an edge $D_{j,e,b}\operatorname{Im}F=\pm b+O(U)$, including inverses. The $b$ component of $h\times b$ vanishes identically. The remainder in (7) therefore costs at most $C_*[D_h]_2[U]_2\lesssim_* 1/\beta$ per time $j$ and per unit of the heat integral. We used bounded multiplicity of incidents and the $O(\log(2W))$ entry bound on the spatial kernel. This gives $O_*(r^2 k/\beta)$ in total. Skipping differentiation of the curvature would give an unjustified zero.

All terms other than (3) are $O_*(\beta^{-.425})$ or smaller. For example the tangent cost $W k^2/\beta$ has exponent $-.44$ and $\sqrt{k/\beta}\,r^{-1/2}$ has exponent $-.425$. Thus $E_w J/V\le C k^{-2}$ by (3), (5)–(7) and HS300 (6). HS300 (8) yields
$$
   1-\langle f,P^k f\rangle\ge \tfrac12\exp(-C V k^{-2}).
$$
Use $1-z^k\le k(1-z)$ for $0\le z\le1$, absorb $2k$ using the lower bound on $s$, and split spectrally at $1-\beta^{-12}$. The other band already loses at least $\beta^{-12}$. This proves (1) on the stated inputs.

## 6. Discrimination and decision

A two-state transfer $P_0+(1-g)(I-P_0)$ with $P_0$ the projection on the square root of any strictly positive probability has gap $g$. A sign with $g=\exp(-V\beta^{-.41})$ fits WT300 (9) but violates (1) eventually. The choice $g=\exp(-V/\sqrt\beta)$ still fits (1) and survives every fixed physical increment on $\beta\asymp\log m$, $s\ge c m$. Both a gapped sign of ratio $e^{-1/m}$ and a free massless oscillator of ratio $e^{-2\pi/s}$ fit (1). At $M/m\to A>0$ and $s/m\to\infty$ their norm ratios tend to $e^{-A}$ and one respectively. Thus even at physical sides the improved exponent supplies no spatially uniform loss.

**Decision.** Retain the full signed derivative on the exact law. A longer open interval needs control of the low transverse contribution and of the terminal frequencies in (3), and the shared exchange still charges every spectator. Test conditional exchange of the two *readings* with all other terminal data integrated out, keeping the square of the initial difference. Neither [GA30.5](activation30.md), the physical purity seed, vacuum simplicity nor an interacting total match follows. Main and open PR searches for covariant curl infrared Wilson, gauge harmonic exchange and stochastic homogenization gradient field returned no matching result. The Villain paper is method background only. These arguments and the imported estimates await independent examination.
