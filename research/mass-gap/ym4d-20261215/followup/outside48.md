# OU48. A two-score estimate on one Wilson chart

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external48. Working argument at [1442c56c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6), same family, conditional on the local chart estimates specified below. No independent verification or empirical input.

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, half trace, $B_p=\lambda^2(1-\operatorname{Re}U_p)$, $\lambda=\sqrt\beta$, $g=1/\lambda$. All tori have even periods. For fixed $0<\eta<1/100$, on the inputs in §1 I get
$$
 |(\mathbb E_1-\mathbb E_2)B_p|\lesssim M^{-4},
 \quad \lambda^{3/4}\le M\le\lambda^{1-\eta},                     \tag{1}
$$
for one orientation on any two such tori at the same coupling with minimum period divided by $M$ tending to infinity. Here $M$ is dyadic, $\lesssim$ allows fixed powers of $\log(2\lambda)$ and dependence on $\eta$. Consequently, for the physical transfer $R_n$ on the periodic spatial cube divided by its actual Perron top, even $n,j\ge4$ on those inputs and the terminal estimate OS40 (2),
$$
 \boxed{\qquad
 0\le\log H_j(n)\le\log\operatorname{Tr}R_n^j
       \lesssim \left(\frac{n}{\min(n,j,\lambda^{1-\eta})}\right)^3 .
 \qquad}                                                         \tag{2}
$$
Here $H_j=\operatorname{Tr}\Pi_0R_n^j$ includes the vacuum. This extends the length $\lambda^{3/4}$ of [OS40](oneside40.md) but still gives an extensive bound. No period is shortened at a retuned crossing.

## 1. What is used inside a chart

Use an identical open chart of a sufficiently large fixed multiple of $M$ about $p$ in both tori. All test kernels below are central and use the same cutoffs in both. Use [SH40 §§2–3,5](shield40.md), [MW44 §§1,3,4](matching44.md), [MW46 §§2–4](matching46.md) with the fixed moments of [MC46 §1](mwcritic46.md) as in [MW47 §2 and (8)](matching47.md). In particular the following inputs are required.

* In the open chart with a corner anchor $q$, each link is $\sqrt{1-g^2|A_e|^2}+g A_e$ in the chosen vertex frame. The auxiliary projected normal supplies the divergence term. With vertex parameters fixed, the negative log density for interior variations is
$$
 U=\tfrac12\mathcal E(A)^2+gP_3(A)+g^2 P(A)+J(A),\qquad
 \mathcal E(v)^2=\|dv\|_{\ell^2}^2+\|d^*v\|_{\ell^2}^2 .
$$
Here $P_3$ is the local homogeneous cubic of the plaquette action, $P$ starts at degree four and includes all higher terms with their powers of $g$. $J$ is the negative log of both Jacobians in SH40 (10). Exterior terms are unchanged. The restricted law is invariant under a common color rotation, in particular each link component has mean zero. This follows by conjugating all links and rotating the auxiliary normals, keeping the anchored gauge anchored. Integration by parts uses the actual chart cutoff at polynomial cost on a negligible transition. All identities with expectations suppress errors smaller than every inverse power. On the retained chart derivatives used below cost at most a polynomial, and except on negligible events the maximum link amplitude is polylogarithmic. Expansions and derivative bounds on this latter event are used for estimation only.
* On a central region there is a coupling to a color-symmetric reference $V$ satisfying Poincaré in the open energy metric with bounded constant. The energy of a cutoff of $A-V$ equal to the difference throughout this region is bounded up to logs in every required fixed moment. Both amplitudes satisfy the same maximum convention. These are averaged statements with the actual exterior weighting. For any deterministic central linear form $f$ its norm on $A$ in fixed probability moments is thus $\lesssim\|f\|_{\mathcal E^*}$ by Poincaré and the coupling. For fixed higher moments one applies Poincaré to powers and Hölder, or uses MC46. Probability norms below are unmarked. The open inverse satisfies $|G(x,y)|\le Ck_2(x-y)$ with $k_a(x)=(1+|x|)^{-a}$ and first differences costing $Ck_3$.
* For any central color-link index $i$ use the componentwise infinite scalar Green column cut off smoothly at radius $cM$ about it, $h_i$, with $|h_i(x)|\le C k_2(x-i)$ and $\Delta h_i=\delta_i+O(M^{-4})$ on the annulus for the error. Write $D_i=D_{h_i}$, $\rho_i=A_i-D_iU$. [MW47 (8)](matching47.md) gives
$$
 \mathbb E A_iG=\mathbb E[D_iG+\rho_iG],\qquad
 \|\rho_i\|_4\lesssim M^{-1}.                                   \tag{3}
$$
The multiplier may be a smooth polynomially bounded chart function with polynomially bounded derivatives, by the same cutoff argument. All iterated uses differentiate the actual $U$ before applying estimates. The supports needed by further scores fit by choosing a small fixed $c$. No derivative of a bound for $\rho_i$ is used.

The quadratic estimate used below follows directly from these inputs. Any sum of local color cross products on the central region with deterministic coefficients $a_x$ has second norm $\lesssim\|a\|_{\ell^2}$. Its Hessian in energy coordinates has squared Hilbert–Schmidt norm bounded by $C\sum_{x,y}|a_xa_y|k_2(x-y)^2\lesssim\|a\|_{\ell^2}^2$, including fixed stencil offsets. On $V$ its mean and the mean gradient vanish. Apply Poincaré twice, also to the gradient for its fourth norm by applying the inequality to its squared norm. The exact quadratic expansion in the cutoff discrepancy transfers the second norm to $A$ by Hölder. All color cross products here are between neighboring link variables or fixed signed sums of them.

## 2. Keep the anchor and differentiate the residual

We give some details for derivatives of $J$ to specify the power costs. On any segment with polylogarithmic maximum, [MW44 §4](matching44.md) bounds the rooted inverse $(d^*T_A)^{-1}d^*$ by $C_{\log}p(x,z)$, $p(x,z)=k_3(x-z)+k_3(q-z)$. Thus a derivative of $J$ at $l=2,3,4$ link positions is bounded by $C_{\log}g^l$ times the sum over cyclic orders of the products of $p$ around that cycle. Indeed differentiating the log determinant gives traces of alternating inverse and local matrix derivatives. Each differentiation of the local matrix costs $g$, and coincident arguments can repeat the position in the cycle at unit cost. The single-site Haar term obeys the same estimates.

For fixed central first position the absolute row sums over all remaining positions are $O_{\log}(1)$ after removing $g^l$, also for $l=4$. For the direct cycle use $k_3*k_3\le C k_2$, $k_3*k_2\le C k_1$ and $\sum_{|z|\le CM}k_3(z)k_1(z)\lesssim1$, by splitting shells at the endpoint distance. If a kernel uses the anchor, follow the cycle from the last such reset before arriving at the fixed $x$. This portion with $b$ factors is bounded by the $b$-fold convolution from $q$ to $x$, costing $O_{\log}(M^{b-4})$ for $1\le b\le4$. The remaining $l-b$ free sums each cost $O(M)$ since both parts of $p$ have this row bound. For central $x,z$ the second derivative kernel costs $C_{\log}g^2 k_3(x-z)^2$. With central $x$ and all $z$ a distance $\gtrsim M$ away the row tail costs $O_{\log}(g^2/M^2)$ by summing $CM^{-3}(M^{-3}+k_3(q-z))$. These estimates retain the subtraction in [OA40 (3)](annulus40.md).

Consequently for any central $i,j$,
$$
 D_j\rho_i=g L_{ij}(A)+O_{L^2,\log}(M^{-2}),\qquad
 L_{ij}=-D_jD_iP_3 .                                               \tag{4}
$$
The free error costs $M^{-4}\|h_j\|_{\ell^1}=O(M^{-2})$. The local higher terms cost $O_{\log}(g^2)$ by $\|h_i\|_{\ell^2},\|h_j\|_{\ell^2}\lesssim1$, as does the Jacobian by the row estimate and symmetry. $L_{ij}$ is a deterministic linear form with absolute coefficient sum $\lesssim1$. For neighboring $i,j$ the individual coefficients are bounded by $C k_4(x-i)$. These assertions follow by differentiating the cubic stencil.

Two successive uses of (3) give, with the cutoff convention of §1,
$$
 \mathbb E A_i A_j G
 =h_i(j)\mathbb E G + \mathbb E\big[
 D_jD_iG+\rho_jD_iG+\rho_iD_jG+(D_j\rho_i+\rho_i\rho_j)G\big].       \tag{5}
$$
In particular $|\mathbb E\rho_i A_j|\lesssim M^{-2}$ by (3)–(4) and centering. This gives common second moments up to $O_{\log}(M^{-2})$, with leading term $h_i(j)$. Every fixed product of three or five central coordinates has expectation $O_{\log}(M^{-1})$ by (3), reducing the odd degree by two at each step. Products of four agree in the two laws to $O_{\log}(M^{-2})$ by (5) with a quadratic $G$. Indeed its first derivatives are linear and $\mathbb E L_{ij}G=O_{\log}(M^{-1})$. None of these fixed-product errors can be summed freely over the entire chart.

## 3. The curl score and its three terms

Fix a color component $F=\lambda\operatorname{Im} U_p(A)$ in the local frame, with linear part $f=(dA)_p$ in this component. Let $h$ be the infinite scalar inverse applied componentwise to the coefficient vector of $f$, multiplied by a common smooth cutoff about $p$ at radius $cM$. Thus $|h(x)|\le C k_3(x-p)$ by the first difference, and the annular Laplacian error is $O(M^{-5})$ by the second difference. Set $D=D_h$. Write
$$
 F-DU=N+gQ+g^2 R,\qquad
 N=f-\langle\Delta h,A\rangle,\quad Q=F_2-DP_3,\quad
 R=F_{\rm rem}-DP-g^{-2}DJ,                                       \tag{6}
$$
where $F=f+g F_2+g^2 F_{\rm rem}$ and $F_2$ is quadratic. Here $R$ denotes a scalar remainder only in §§3–4. For dyadic $s$ group $Q_s$ at radii $1+|x-p|\asymp s$ by the stencil center. Each term is a component of a cross product by quaternion multiplication and differentiation of the scalar triple product. Its coefficient costs $O(s^{-3})$ hence the absolute coefficient sum is $O(s)$. We have
$$
 \|N\|_2\lesssim M^{-2},\quad |D_iN|\lesssim M^{-3},\quad
 \|Q_s\|_2\lesssim s^{-1},\quad \|R\|_2\lesssim1 .                  \tag{7}
$$
For $N$ use the linear estimate or MW46 (2) with its $O(M^{-5})$ coefficients. For $D_iN$ sum $k_2$. For $Q_s$ use the quadratic estimate in §1.

For $R$ the local $F_{\rm rem}$ costs at most logarithms. The gradient of $DP$ on the maximum event has coefficients bounded by $C_{\log}k_3(x-p)$, with energy dual square bounded up to logs by $\sum_x k_3(x-p)k_1(x-p)$ using the inverse and convolution above. Its reference mean is zero by color symmetry, since the direction is linear in the chosen color. Apply Poincaré and the coupling along the segment, using smooth color-equivariant extensions with polynomial bounds beyond a sufficiently large polylogarithmic maximum as in MW44 §3. For $DJ$ expand at zero. The first derivative there vanishes by color. The quadratic kernel acting on $h$ has the same $k_3$ bound after removing $g^2$ on central positions by convolution with $k_3^2$. Outside a central region extending past the support by order $M$, its pairing costs $O_{\log}(M^{-1})$ by the row tail and $\|h\|_{\ell^1}\le CM$. The Taylor remainder costs $O_{\log}(gM)$ after scaling by $g^{-2}$, by the third derivative row bound. This proves (7).

For neighboring $i,j$ at radius $s$ we also have
$$
 \|D_iR\|_2\lesssim 1/s,\qquad
 |\mathbb E D_jD_i R|\lesssim g/s.                                \tag{8}
$$
Indeed the local first derivative costs $\sum k_3(x-p)k_2(x-i)\le C/s$. In the second derivative the degree-three part of $R$ from the local Taylor terms leaves a centered linear form. The other terms there have an extra $g$, and $h_j$ is bounded. The first derivative on $g^{-2}DJ$ uses the central second derivative estimate. For the next one, summing the third derivative cycle in the $h_j$ position against its bounded kernel leaves, at the two central positions $x,z$ of $h,h_i$, a bound $C_{\log}g^3 k_3(x-z)k_2(x-z)$. All three arguments are central so every anchored kernel is bounded by a constant times the direct one. Convolution with $k_5$ preserves the $k_2$ bound, proving (8).

## 4. Apply both derivatives on the cheaper member of a pair

Write $\Delta_{12}=\mathbb E_1-\mathbb E_2$. We claim
$$
 |\Delta_{12} Q^2|\lesssim M^{-2},\qquad
 |\mathbb E QN|\lesssim M^{-3},\qquad
 |\mathbb E QR|\lesssim M^{-1}.                                   \tag{9}
$$
The last two are absolute in either law. In (5) the term $h_i(j)$ vanishes for every coordinate pair in $Q$ because their colors are distinct.

**Two quadratic terms.** For $s\le r$ use (5) on the coordinate pair of $Q_s$, with $G=Q_r$. The second derivative is deterministic and identical in both laws. The coefficient sum of the linear form $D_i Q_r$ is at most $C/r$ since $r^{-3}$ multiplies an absolute $k_2$ sum on a radius-$Cr$ box. Hence each first derivative paired with a residual costs $O_{\log}(M^{-2}/r)$ by §2. The product of residuals and the error in (4) have this same cost by (3), (7) and Hölder. For every coordinate $z$ in $L_{ij}$,
$$
 |\mathbb E A_z Q_r|=|\mathbb E\rho_z Q_r|\lesssim M^{-1}/r ,
$$
since $D_z Q_r$ is centered. Thus $gL_{ij}$ obeys the required bound too. The $Q_s$ coefficient sum costs $O(s)$, giving $|\Delta_{12}(Q_sQ_r)|\lesssim M^{-2}s/r$. Sum dyadically, including ties. Using the more distant pair for both extractions would give the wrong ratio.

**Annulus.** For $G=N$ the second derivative vanishes, the first derivatives cost $O_{\log}(M^{-3})$, and products with the error in (4) and the two residuals cost $O_{\log}(M^{-4})$ in expectation. The linear term uses $|\mathbb E A_z N|\lesssim M^{-3}$ by (3) and (7). This gives $O_{\log}(M^{-4})$ for each coordinate pair in $Q$, sufficient after summing $O(M)$ absolute weight.

**Higher terms.** For $G=R$ the second derivative and both first derivative terms of (5) cost $O_{\log}(1/(Ms))$ in expectation by (8). The two residuals and the error of (4) cost $O_{\log}(M^{-2})$. For the linear form use
$$
 |\mathbb E A_z R|\lesssim k_1(z-p)+M^{-1}
$$
by (3), (7)–(8). Its sum against $k_4(z-i)$ is $O_{\log}(1/s)$ by splitting at half the distance from $i$ to $p$. Multiplication by $g$ then gives the required $O_{\log}(1/(Ms))$ per pair. These estimates prove (9). The remaining terms of the square in (6) use (7) directly, yielding
$$
                 |\Delta_{12}(F-DU)^2|\lesssim M^{-4}.             \tag{10}
$$

## 5. The contact terms and the pressure

Two applications of integration by parts give
$$
 \mathbb E F^2=\mathbb E[(F-DU)^2+2DF-D^2U].                       \tag{11}
$$
The sign of the final term uses $\mathbb E(DU)^2=\mathbb E D^2U$. To compare $2DF-D^2U$, first omit $J$. The constant terms agree, the order-$g$ terms are centered linear forms, and the order-$g^2$ terms are quadratic. Their two-law difference after weighting is $O_{\log}(g^2/M^2)$ by §2. The order-$g^3$ terms are cubic with expectation $O_{\log}(g^3/M)$ including the power of $g$. The remainder costs $O_{\log}(g^4)$ by local Taylor on the maximum event. Indeed the derivatives of $F$ are local at $p$ and those of the action have two $h$ factors with bounded product sum. For $D^2 J$ its value at zero is the same in both charts and the linear term has mean zero. By §2 the fourth derivative with two $h$ positions and two background fields costs $O_{\log}(g^4)$ by the row sum and $2|h_x h_y|\le |h_x|^2+|h_y|^2$. This verifies the same estimate for the full contact.

Finally sum over colors in (11). The true face action equals
$$
 B_p=\tfrac12|\lambda\operatorname{Im}U_p|^2+
                 \tfrac18 g^2 |\lambda\operatorname{Im}U_p|^4+O_{L^1,\log}(g^4)
$$
by the positive real part on the maximum event and polynomial bounds elsewhere. In the fourth power the leading quartic has difference $O_{\log}(M^{-2})$ by §2, the next term is $g$ times a quintic of mean $O_{\log}(M^{-1})$, and the remainder costs $O_{L^1,\log}(g^2)$. This proves (1) after removing the negligible chart restriction.

For (2) take $w$ the largest even integer at most $\min(n,j,\lambda^{1-\eta})$ and $M$ the dyadic floor of $w/\log(2\lambda)$. If $w<2\lambda^{3/4}\log(2\lambda)$, [OS40 (2)](oneside40.md) already gives (2) at a logarithmic cost. Otherwise $M\ge\lambda^{3/4}$. Use temporal periods $w,kw$ on the same $n^3$, $k$ a positive integer. Write $p_t(z)=\log Z_t(z)/(tn^3)$ for the ordinary unnormalized pressure with square-root coupling $z$. Then
$$
 \frac{d}{d\log z}(p_w-p_{kw})=-2\sum_{p\ {\text{types}}}
       (\mathbb E_w-\mathbb E_{kw})B_p(z).
$$
Here the sum is over the six orientations. Integrate to $z_*=M^{4/3}$, using (1) at each intermediate $z$ with fixed $M$, since $z^{3/4}\le M\le z^{1-\eta}$ and $w/M\to\infty$. The error is $O_{\log}(M^{-4})$ uniformly in $k$. At $z_*$, [OS40 (2)](oneside40.md) gives $p_w-p_{kw}\le O_{\log}(1/(wM^3))$ since $p_{kw}$ dominates the Perron pressure. Send $k$ to infinity at the original coupling first for each fixed cutoff. This subtracts the log of the actual top per spatial site. Thus
$$
 \log\operatorname{Tr}R_n^j\le\log\operatorname{Tr} R_n^w
     \lesssim n^3 (M^{-3}+ w M^{-4}).                              \tag{12}
$$
Since $w/M\le 2\log(2\lambda)$, this gives (2). The projection commutes and contains the Perron vector. No derivative of an asymptotic remainder or assumption on an unnormalized top has entered.

## 6. Discrimination and outside methods

In the [MC35 §4](matching35.md) setting take $m$ dyadic, $L=n/m$, $n/m^2\to\infty$, $j/m\sim C_*\log L$, the actual unchanged $\beta_m$ and stationary time first. On the crossing inputs of [MW47](matching47.md), $\lambda_m=\sqrt{\beta_m}\to\infty$ and $\lambda_m=o(m^{3/4+\epsilon})$ for every $\epsilon>0$. Hence (2) applies, but even the scale $\lambda_m$ is much smaller than $m$. The bound allows log heat of order $(L/\log L)^3$ from the nonzero massless oscillators of [GA30](activation30.md). For comparison, replacing $|k|$ by $\sqrt{|k|^2+\mu^2}$, $\mu>0$, gives $\log H\lesssim (1+L/T)^3 e^{-\mu T/2}$ at large $T=j/m$ by $\sqrt{|k|^2+\mu^2}\ge (|k|+\mu)/2$ and summing the momentum grid. This vanishes for sufficiently large fixed $C_*$. Appending a two-level factor of energy $e^{-L^2}$ changes either log heat by at most $\log 2$. Even in an abstract transfer with that factor assigned arbitrarily small stationary weight, its trace cost remains the same. No local visibility or uniqueness conclusion follows. The open estimate is suppression **beyond** the chart scale on the actual coupling, to the logarithmic-time budget of RR46 or the stronger bounded-heat test. Matching and independent review remain separate.

**First attempt, sparse information.** Vishesh Jain, Huy Tuan Pham and Thuy-Duong Vuong, [Entropic independence via sparse localization](https://arxiv.org/pdf/2604.10902), Theorem 1.5 and Lemmas 5.4–5.5. Their quadratic stability uses bounded influence under the indicated sparse sign pinnings. The dual step optimizes linear tests on a chosen support, then uses the share of squared norm captured by the largest coordinates. That step cannot be applied backwards to upper-bound the entire opposite-slice information by sparse tests. Consider the following strengthening of the parity control of [EX46](external46.md). For large $N$ choose $k=\lfloor N/4\rfloor$ binary rows whose every nonempty binary sum has weight above $N/10$. Such rows exist by choosing them independently and uniformly. Each nonempty sum is uniform, and the number of low-weight vectors is at most $9^{N/10}(1+1/9)^N$ by weighting by $(1/9)^{\rm weight}$. The union bound is less than one.

Let $C_a$ be the corresponding signs on the uniform $N$-bit slice, one parity per row, and $0<r<1$. The symmetric Markov density
$$
 K(x,y)=\prod_{a=1}^k(1+r C_a(x)C_a(y))
$$
has positive entries and nonnegative spectrum. Orthogonality of the distinct product characters gives $K_t$ by replacing $r$ with $r^t$ and $H_j=(1+r^j)^k$. For even $j$ the genuine opposite-pair density $K_{j/2}(x,y)^2/H_j$ has the same product form with coefficient $2r^{j/2}/(1+r^j)$. Fixing all of $y$ leaves every sublist of at most $N/10$ bits of $x$ exactly uniform. Indeed averaging any nonconstant product character over the omitted bits annihilates it. This includes adaptive reads up to that count by partition into transcripts. Thus even an extensive log heat at $r^j\ge c>0$ is invisible to all such reads. This defeats the reverse inference, outside the Wilson model. It does not contradict the sparse localization theorem.

**Second attempt, products in the equation.** Paul Bourgade and Jiaoyang Huang, [Loop Equations Characterize Random Matrix Statistics](https://courant.nyu.edu/~bourgade/papers/Loop_eq_characterization2.pdf), §2.4.4 proof of Proposition 2.10, (2.73)–(2.80). The random regular graph argument inserts the product of the other transforms into the test before switching, with the local law and switching remainder retained. The displayed regime there includes $(\log N)^{24}\ll d\le N^{1/2}$ and fixed microscopic spectral parameters in the specified compact set. Here the operative replacement is the two-derivative identity (5) on a continuous chart, used on the smaller member against the whole other shell. The key costs are (4) and the three different multipliers in (9). No random matrix universality or sparse localization result is imported. Compared SH40, OS40, MW44, MW46, MC46, MW47, [EX47](external47.md), [XC47](excritic47.md) and [previous readings](sources47.md). A limited main code search and open PR search for Wilson thermal pressure returned no direct match. [Exact controls](outside48.py) with [output](OUTSIDE48.txt) check finite algebra and hidden modes only.
