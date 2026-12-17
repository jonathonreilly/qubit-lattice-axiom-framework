# OU49. Moving the pressure comparison beyond the chart

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, outside49. Working proof on [4e8129e4](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4e8129e44540ef492df7e2f9791f237c0e9a410d). Same family. No independent verification, empirical premise or claim on the physical gap.

Use ordinary four-dimensional isotropic pure Wilson SU(2), half trace, probability Haar, $\lambda=\sqrt\beta$, $g=1/\lambda$, $B_p=\lambda^2(1-\operatorname{Re}U_p)$. Allow fixed powers of $\log(2\lambda)$ in $\lesssim$. My proposed implication on the inputs below is
$$
 0\le\log H_j(n)\le\log\operatorname{Tr}R_n^j
   \lesssim\left({n\over\min(n,j,\lambda^{1+\eta})}\right)^3,
 \qquad \eta=10^{-5},\qquad n,j\text{ even},\quad n,j\ge4.              \tag{1}
$$
Here $R_n$ uses the actual Perron top on the periodic spatial cube, and $H_j$ the commuting flat-neutral projection including the vacuum. No retuning at a different size. The exponent is conservative. The chart itself stays **below** $\lambda$. The two places to attack are the removal of a soft constant in §5 and the second test of the same outer shell in §6.

## 1. Inputs and the estimate inside one chart

Use [OU48 §§1–3](outside48.md), [MW44 §§1–5](matching44.md), [MW46 §§2–4](matching46.md) with [MC46 §1](mwcritic46.md), [MW47 §§2–3,5](matching47.md) for local estimates and [OC48 (A)](pressurecritic48.md) at the endpoint. These branch inputs need verification, including the actual exterior weighting, restoration and moment bounds. In particular use one open side-$CM$ chart, $M$ dyadic comparable to $\lambda^{1-\eta}$, $C$ sufficiently large fixed. The two tori have shortest periods divided by $M$ tending to infinity. Use the same chart geometry and all the same deterministic kernels. The fixed finite moments of the central energy discrepancy in MW47 are needed, as are reference Poincaré in the open energy norm, the polylogarithmic maxima, and the rooted inverse and cutoff conventions of OU48. Every derivative below uses the actual smooth expression, before estimates. Errors smaller than every power in polynomially bounded expressions are suppressed.

Write $A$ for the link coordinates, $d^* A$ the auxiliary projected standard normal, $J$ the two negative log Jacobians, $U$ the full negative log density in the chart with the vertex gauges and raw exterior held fixed. For central variations use
$$
 U=\tfrac12\langle A,\Delta A\rangle+gP_3+g^2P+J,
 \qquad P=P_4+gP_5+\cdots .
$$
Here $\Delta$ is the form Laplacian, $P_i$ are the homogeneous action terms. Use a scalar infinite lattice inverse cut smoothly at radius $cM$, $K$, acting componentwise, and $T=I-\Delta K$. It has smooth annular coefficients $|\nabla^b T|\le C_b M^{-4-b}$. Take all required enlargements central by choosing $c$ small. For a link-color index $i$ and a fixed color component $f$ of $(dA)_p$ define
$$
 h_i=K\delta_i,\quad N_i=(TA)_i,\quad
 h=K d^*\delta_p,\quad N=(T dA)_p .
$$
The last two use that color. Cutting the scalar inverse **before** differencing makes the last identity exact. Throughout, $D_i=D_{h_i}$ and $\rho_i=A_i-D_i U$. We use OU48 (3)–(5) including $\|\rho_i\|_4\lesssim M^{-1}$, $D_j\rho_i=g L_{ij}+O_{L^2,\log}(M^{-2})$, $L_{ij}=-D_iD_jP_3$ linear with coefficients bounded by $C k_2(x-i)k_2(x-j)$, $k_b(x)=(1+|x|)^{-b}$, allowing bounded shifts. In particular all raw coordinate covariances differ by $O_{\log}(M^{-2})$, odd moments of fixed degree by $O_{\log}(M^{-1})$. Linear tests have all needed fixed moments up to logs at energy-dual cost. Thus $\|N_i\|_q\lesssim M^{-1}$, $\|N\|_q\lesssim M^{-2}$, $|D_iN|\lesssim M^{-3}$.

The two laws may also differ by the auxiliary change in §5. Use $\mathcal D$ for expectation in the first minus the second. My local estimate is
$$
 \mathcal D B_p=\tfrac12\mathcal D |(TdA)_p|^2+
                O_{\log}(M^{-4}/l),\qquad l\asymp\lambda^{1/1000}
                                                               \tag{2}
$$
with $l$ dyadic. The proof first allows a term depending on the covariance of the twelve $N_i$ at the base of $p$.

## 2. A correction on each large shell

For a test $F$ and an affine vector field $v$ supported centrally, put $\delta v=D_vU-\operatorname{div}v$. Two integrations by parts give
$$
 \mathbb E F^2=\mathbb E\left[(F-\delta v)^2+2D_vF-U''[v,v]
                                       -\operatorname{tr}((Dv)^2)\right].   \tag{3}
$$
Indeed $\mathbb E(\delta v)^2=\mathbb E D_v\delta v$ and integrating the term with $D_v v$ gives the displayed trace. The transpose product would be wrong.

Use smooth dyadic pieces $a=h_s$ of $h$, $|\nabla^b a|\le C_b s^{-3-b}$ on radius $O(s)$, $1\le s\lesssim M$. One extra $s$ multiplies the bounds for pieces of $h_i$. Put
$$
 D_aP_3=\langle A,C_a A\rangle,\quad Y=K_s C_a,\quad y=Y A,
 \qquad T_s=I-\Delta K_s
$$
with symmetric $C_a$ and a smooth inverse cutoff now at radius comparable with $s$. Then $\operatorname{tr}Y=0$ by distinct colors. For $v_s=a-gy$ we have exactly
$$
 \delta v_s=\langle\Delta a,A\rangle+g Q_s^* + g^2 R_s^*,\quad
 Q_s^*=\langle T_s A,C_a A\rangle,\quad
 R_s^*=D_a(P+g^{-2}J)-D_yP_3-gD_y(P+g^{-2}J).                    \tag{4}
$$
Both legs of $Q_s^*$ have radius $O(s)$, with distinct colors and coefficients $O(s^{-8})$. Indeed in $C_a$ terms are $a\nabla$ and $\nabla a$ up to shifts. Move the first difference onto $T_s$ or $a$. Consequently $\|Q_s^*\|_2\lesssim s^{-2}$ by the quadratic Hilbert–Schmidt and coupling argument of OU48 §1, using two inverse kernels with row sums $O(s^2)$ on this support. The linear $D_i Q_s^*$ has coefficient sum $O(s^{-2})$.

Here are the other estimates used, for the $h$ normalization:
$$
 \|R_s^*\|_2\lesssim s^{-1},\quad
 \|D_i R_s^*-c_{si}\|_2\lesssim s^{-2},\quad
 |\mathbb E D_jD_i R_s^*|\lesssim g/s^2 ,                         \tag{5}
$$
where $c_{si}$ is deterministic. All $i,j$ are central. No assertion is made that a derivative of a small remainder is small without proof.

* For the first bound apply the **estimates** in MW44 (6)–(9) at side $s$ to $s^2 a$. The linear coefficients of $D_aP_4-D_yP_3$ and $g^{-2}D_aJ$ cancel to leading order by MW44 §5. This scalar identity uses the original large chart limit there. It need not be proved anew at each small $s$. To spell out the scaling, $Y$ has energy operator norm $\lesssim s^{-2}$, each row in energy dual $\lesssim s^{-3}$, and sum of squared row dual norms $\lesssim s^{-2}$ by MW44 (3). For counting norms a unit energy input costs $Cs$ on the support, by [SH40 (4)](shield40.md). The entry bound after moving differences is $C(s^{-3}k_3+s^{-4}k_2)$ within distance $Cs$, and a first output difference gains one power on the kernels. Thus both absolute row and column sums cost $\lesssim s^{-2}$, or $\lesssim s^{-3}$ after the difference. The twice centered cubic and its centered first derivative cost $\lesssim1/s$ by the Hessian argument of MW44 (6), using the preceding squared row sum. The expansion in the cutoff discrepancy $W$ there uses $\|W\|_{\ell^2(B_{Cs})}\le Cs E(W)$ and $\|Y W\|_{\ell^2}\lesssim E(W)/s$. Moving a difference off the reference field leaves either $\nabla W$ or $\nabla(YW)$. The moment bounds for $E(W)$ in §1 allow every estimate in that argument in second norm by Hölder and iteration of Poincaré on powers. The linear coefficient error in (7) of MW44 is $O_{\log}(s^{-4}+g s^{-3})$ per site here. In (8) there one uses the **full** chart for the reference covariance estimate with pole in the support, so its open-to-infinite error $O(M^{-2})$ suffices. The variation of $a$ over a stencil or convolution costs its first difference as there. Pair the coefficient error at cost $\lesssim s^{-1}+g$.
* For the determinant linear term first replace its second derivative at zero by the infinite kernel as in MW44 §4. The error on $a$ paired with the maximum costs $\lesssim s/M^2$. For the infinite kernel subtract its constant coefficient on $a$ using the finite first absolute moment. Inside a fixed enlargement the error per entry is $O(s^{-4})$, and on the exterior the $k_3^2$ tail has total cost $O(s/s^2)$. For the higher local terms $D_a(P-P_4)$ and $gD_y P$ the cost is $\lesssim g$, by MW44 §3 with the ball norm above. In the latter estimate the local gradient of $P$ restricted to the support has energy-dual second norm $\lesssim s^2$ by Poincaré on its components in energy coordinates and the local stencil Hessian. For $g^{-2}D_a J$ beyond its linear term, the $J'''$ row tail beyond distance $Cs$ costs $\lesssim g^3/s$ by the triangle estimate of MW44 §4 (the reset terms cost $O_{\log}(g^3/M)$). After multiplication by $\|a\|_1\le Cs$ this contributes $\lesssim g$. Truncate the background to a central side-$O(s)$ region with a fixed margin as there. The near gradient counting norm is $\lesssim g\|a\|_2$ by row and column bounds on the majorant, hence the cost by centering, Poincaré and the coupling is $\lesssim g$. For $g^{-1}D_yJ$ the far part costs $\lesssim g$ by the second derivative row tail $O_{\log}(g^2/s^2)$ and $\|\|y\|_1\|_2\lesssim s$. On the near region use the squared energy Hilbert–Schmidt bound $\lesssim g^4 s^4$ on $J''$ with both legs restricted there, by the squared inverse sum and counting operator bound as at the end of MW44 §4. This gives the same estimate as for $gD_yP$. All centering here is for a color vector in the symmetric reference, extended as in MW44. This establishes the first estimate of (5).
* For the second, first differentiate the cubic $D_a P_4-D_y P_3$. Its quadratic part after subtracting its reference mean costs $\lesssim s^{-2}$. Indeed terms with coefficient $a h_i$ or $Y h_i$ have counting second norm $\lesssim s^{-2}$ since $\|h_i\|_2\lesssim1$. The remaining local bilinear stencil with coefficient $h_i$ has one energy leg composed with $Y$, gaining $s^{-2}$ in the Hilbert–Schmidt estimate of OU48 §1. Transfer the quadratic by its exact expansion with $W$. The linear Jacobian gives just a constant. Other terms from $D_a$ after differentiation cost $\lesssim g/s$ by $\sum |a h_i|\lesssim1/s$ or the third derivative row and column estimate with $\|a\|_2\lesssim1/s$. For the latter all differentiated positions are central and the third position may be anywhere, using the anchored row sum at either differentiated position. Terms from $gD_y$ cost $\lesssim g$ times $1/s$ for the part with $y,h_i$ by their counting norms. The part with $Y h_i$ costs $\lesssim g$ times $\|Y h_i\|_1$. This last bound alone is insufficient. For local gradients and the linear Jacobian use centering on the reference and the coupling instead, costing $\lesssim g s\|Yh_i\|_2\lesssim g/s$. For the Jacobian truncate its linear term outside an enlarged ball at cost $\lesssim g/s^2$ and its Taylor remainder costs $\lesssim g^2\|Y h_i\|_1\lesssim g^2$.
* In the last estimate of (5) the second derivative of the cubic is centered linear. Higher local terms cost $\lesssim g/s^2$ by $\|a\|_\infty$, $\|Yh_i\|_2$, $\|y\|_\infty\lesssim s^{-2}$ on the maximum event, and the counting second norms of $h_i,h_j$. The same bounds apply to $J$ by the second and third derivative row sums with either of the two central arguments fixed. Tails of the maximum estimates have the polynomial bounds of §1.

All these proofs use the actual chart marginal for the final estimates. For use after the normal shift of §5 take the same bounds on absolute errors in fourth instead of second norm before changing measure. This uses the higher fixed discrepancy moments. The expectation of a second derivative in (5) uses centering of a linear term followed by an absolute estimate on the rest.

## 3. Local polynomial comparisons

Let $b$ be the dyadic floor of $\lambda^{1/20}$. Keep $K,T$ the same translates for all central links. For every pair of central coordinates,
$$
 \mathcal D(A_i A_j)=\mathcal D(N_i N_j)+O_{\log}(M^{-2}/b).           \tag{6}
$$
The following proof also gives $|\mathcal D(A_i A_j A_k)|\lesssim M^{-1}/b$. Spatial separations need not be bounded within the central region.

For the pair use (3) by polarization on $A_i,A_j$. For a link use direction $v_i=h_i-gY^{(i)} A$, summing the corresponding $Y$ only at $s\ge b$. The residual equals
$$
 A_i-\delta v_i=N_i+g Q_i+e_i,\quad
       \|e_i\|_2\lesssim g/b+g^2 b^2,\quad
 Q_i=-\sum_{s<b}D_{(h_i)_s}P_3,\quad \|Q_i\|_2\lesssim1 .
$$
Indeed multiply (4)–(5) by the extra $s$ at large scales and sum. Small scales cost $\lesssim g^2 b^2$ by the maximum and $J''$ row sum. $Q_i$ uses distinct colors, absolute weight $O(b^2)$, and the quadratic bound by $\|h_i\|_{\ell^2}\lesssim1$. For the cross term with $N_j$, OU48 (5) on a distinct-color pair costs $\lesssim M^{-3}$ per term. Here $D_k N_j=O(M^{-2})$ and $|\mathbb E A_kN_j|\lesssim M^{-2}$. For the product of two $Q$ use the $O_{\log}(M^{-2})$ difference of quartics in OU48 §2 with weight $O(b^4)$. These errors suffice for (6).

In the contact of (3) dispense first with the deterministic terms and centered linears. To order $g^2$ the remaining terms are quadratics or deterministic, with absolute coefficient sums $\lesssim1$. For example, the energies of $Y^{(i)}A$ paired with $Y^{(j)}A$ have this absolute bound by the difference row sums $\lesssim s^{-2}$ on $O(s^4)$ sites for a link piece. The terms with one $Y$ from $P_3''$ use its row sums $\lesssim1/s$ and the counting second norm of $h_j$ where a difference strikes $Y$. If a difference strikes $h_j$, its counting first norm in a ball of side $Cs$ is $O(s)$. If it strikes the background, move it onto one of the other two factors by summation by parts. The local fourth-order term uses $\|h_i\|_2\|h_j\|_2$. Thus OU48 §2 controls all these differences. For clarity on the Taylor remainder, each undifferentiated $Y^{(i)}A$ costs $\lesssim M$ in counting second norm by row sums, but costs $\lesssim1$ in that norm in every fixed probability moment by the row **dual** bounds $\lesssim s^{-2}$ on $O(s^4)$ sites. Use the latter with the maximum on the background for higher local terms and $J''$. For $J''[h_i,h_j]$ replacing $J''$ by its value at zero costs $\lesssim g^3$ by the third derivative row sums. All $O_{\log}(g^3)$ errors fit (6). The linear derivative terms $D_{v_i} A_j$ have common means.

For the cubic comparison use $\mathbb E A_i A_j A_k=\mathbb E D_{v_i}(A_j A_k)+\mathbb E(N_i+gQ_i+e_i)A_j A_k$. The derivative difference costs $\lesssim g M^{-2}$ by the row sums of $Y^{(i)}$, and the $Q_i$ difference costs $\lesssim g b^2 M^{-2}$. The $N_i$ term costs $\lesssim M^{-3}$ by OU48 (5), including equal colors since $\mathbb E N_i=0$. The displayed residual error suffices. The same $O_{\log}(M^{-1}/b)$ difference holds for quintics by the original link score once. Indeed in $\mathbb E\rho_i A_j A_k A_u A_v$ apply the score for $j$ once. The first derivatives on the other links use $\mathcal D(\rho_i A_k A_u)=\mathcal D(A_i A_k A_u)$, the differentiated residual contributes $g L_{ij}$ times three coordinates with quartic difference $O_{\log}(M^{-2})$, and the remaining costs are $\lesssim M^{-2}$. For any fixed degree the weaker $O_{\log}(M^{-1})$ comparison follows by ordinary score recursion.

Write $K_{ij}=h_i(j)$ here for the scalar kernel with component Kronecker factors. The improved fourth moment formula is
$$
 \mathcal D(A_i A_j A_k A_u)=
  \sum_{\{a,c\}} K_{ac}\,\mathcal D(N_d N_e)+O_{\log}(M^{-2}/b),      \tag{7}
$$
where one takes the six position pairs and $d,e$ are the other two. Apply the $i$ score, then the $j$ score to $\rho_i A_j A_k A_u$. The five terms differentiating coordinates give five pairs by (6). For the remaining terms use
$$
 \mathbb E(D_j\rho_i+\rho_i\rho_j)A_k A_u
     =K_{ku}\mathbb E(D_j\rho_i+\rho_i\rho_j)
                  +\text{error}.
$$
The difference of the errors suffices. In $D_j\rho_i$ the free error is a constant $O(M^{-2})$, the linear term uses the improved cubic comparison, the order-$g^2$ term a quadratic or constant of absolute weight $\lesssim1$ by $\sum|h_i h_j|\lesssim1$, and the rest costs $\lesssim g^3$ as in the contact above. For $\rho_i\rho_j$ apply the $k$ score to the remaining factor. Three residuals cost $\lesssim M^{-3}$ by Hölder with the fourth moments. A derivative on one residual gives $g L_{ki}\rho_j A_u$ or its counterpart up to this error. The improved cubic comparison and the linear coefficient sum bound again suffice. Finally $\mathbb E(D_j\rho_i+\rho_i\rho_j)=\mathbb E A_i A_j-K_{ij}$, proving (7).

## 4. The face

For $F=\lambda\operatorname{Im}U_p$ in one color take $v=h-gY A$ with $Y$ summed over $s\ge l$ in (4). Use $a_0=\sum_{s<l}h_s$. Then
$$
 F-\delta v=N+g(Q+Q^*)+g^2(R+R^*),\quad
 Q=F_2-D_{a_0}P_3,\qquad R=F_{\rm rem}-D_{a_0}(P+g^{-2}J),              \tag{8}
$$
where $Q^*=-\sum_{s\ge l}Q_s^*$, $R^*=-\sum_{s\ge l}R_s^*$, and $F=f+gF_2+g^2 F_{\rm rem}$. Here $Q$ has absolute coefficient sum $O(l)$, norm $\lesssim1$, distinct colors. $R$ obeys the estimates of OU48 (7)–(8) with this smaller kernel:
$$
 \|R\|_2\lesssim1,\quad \|D_i R\|_2\lesssim k_1(i-p),\quad
 |\mathbb E D_jD_i R|\lesssim g k_1(i-p).
$$
The last estimate holds also without adjacency. Bound $h_j$ by a constant in the cubic-or-higher Taylor remainder or in the third derivative cycle, as in OU48. Its linear-in-$A$ part has zero mean. In particular $|\mathbb E A_i R|\lesssim k_1(i-p)+M^{-1}$.

**Large-shell prices.** We detail which differences in the square of (8) are already $\lesssim M^{-4}/l$ including their displayed powers of $g$.

1. In either law $|\mathbb E N(Q+Q^*)|\lesssim l M^{-4}$ using OU48 (5) on each distinct-color pair. Also $|\mathbb E NR^*|\lesssim M^{-2}/l$ by (5). For $R$ expand to its cubic and linear terms of total weight $\lesssim l$, and error $O_{L^2,\log}(g l)$ by the third derivative row estimate. The linear Jacobian leg outside the central region costs $\lesssim l/M^2$ by its tail. For each central coordinate or triple paired with $N$ the cost is $\lesssim M^{-3}$ by the link score, using $D_i N=O(M^{-3})$. This suffices.
2. For $\mathcal D((Q+Q^*)Q_s^*)$ apply OU48 (5) to the first factor. Its total weight is $\lesssim l$. The two derivatives on $Q_s^*$ are deterministic. Single derivatives have coefficient sum $\lesssim s^{-2}$ and $|\mathbb E\rho_i A_z|\lesssim M^{-2}$. The two residuals and the error in $D_j\rho_i$ cost $\lesssim M^{-2}s^{-2}$ per pair. For $gL_{ij}$ use $|\mathbb E A_z Q_s^*|\lesssim M^{-1}s^{-2}$ by centering its linear derivative. Thus the total is $\lesssim l M^{-2}s^{-2}$. This uses one smooth quadratic to gain an extra $1/s$ over the original second norm.
3. For $\mathbb E(Q+Q^*)R_s^*$ again use OU48 (5) on the first factor. Its second derivative term costs $\lesssim g/s^2$ per pair by (5) here. Its single derivatives cost $\lesssim M^{-1}/s^2$ since $\mathbb E\rho_i=0$. The other costs are $\lesssim M^{-2}/s$ and $\lesssim g(s^{-2}+M^{-1}/s)$ **provided** the constant part of $D_z R_s^*$ is $O_{\log}(s^{-2})$ when testing $L_{ij}$. We justify this improvement just below. Hence summation gives $\lesssim M^{-1}/l$.
4. For $\mathbb E Q_s^*R$, replace the last estimates in item 3 by the $k_1$ bounds following (8). For the linear term in the differentiated residual use $\sum_z k_2(z-i)k_2(z-j)k_1(z-p)$, averaged over $i,j$ with weights $\lesssim s^{-8}$ in the radius-$Cs$ ball. The inner average of each $k_2$ is $O((s+|z-p|)^{-2})$. The resulting sum costs $O(1/s)$. The other $k_1$ bounds have the same gain by averaging, yielding $\lesssim M^{-1}/s$. Terms of $g^4(R+R^*)^2$ with $R^*$ cost $\lesssim g^4/l$ already.

For the proviso in item 3 one can take $c_{si}$ in (5) to be the reference mean derivative of $D_aP_4-D_yP_3$ plus $g^{-2}J''(0)[a,h_i]$. The linear coefficient cancellation of §2 bounds it by $\lesssim s^{-2}$. Indeed sum $O_{\log}(s^{-4}+gs^{-3})$ against $h_i$ at counting first cost $Cs^2$. For the infinite Jacobian outside a fixed enlargement the absolute error on $a$ is bounded pointwise by $Cs k_6(x-p)$, costing $\lesssim s^{-3}$ against $h_i$ by shells. The finite-to-infinite row error from [MW44 §4](matching44.md) also needs testing before taking a maximum. With the second position central the error kernel away from the diagonal is $\lesssim M^{-3} k_3(x-z)+M^{-6}$ plus a diagonal $O(M^{-3})$. Thus testing against $h_i$ costs $\lesssim M^{-3}$ per first position by convolution, giving $\lesssim s/M^3$. This proves the proviso. It is essential here.

**Finite coefficients left in the square.** In $g^2Q^2$ use (7) at cost $\lesssim g^2 l^2 M^{-2}/b$. In $g^3 QR$ expand $R$ through one extra order in $g$. The leading cubic and linear pieces use the quintic and cubic comparisons of §3 and the order-$g$ pieces the weak fixed moment comparison. The Taylor remainder costs $\lesssim g^2 l$ before multiplication by $g^3$, using the fourth derivative row bound on $J$. For the linear and quadratic Jacobian terms with a position outside the central region use respectively the $M^{-2}$ and $M^{-1}$ row tails of MW44 §4. In $g^4 R^2$ the leading polynomial alone and the weak comparison suffice. All coefficient sums before multiplication by their powers of $g$ are $\lesssim l^2$. Thus apart from $\mathcal D N^2$ the only terms left at the required precision are deterministic linear combinations of $g^2\mathcal D(N_iN_j)$ for positions within $O(l)$ of the face.

**Contact and the true action.** In (3) expand $2D_v F-U''[v,v]$ through $g^4$, keeping the trace term exactly. Terms of orders zero and one are common in expectation. At order two there are deterministic terms and quadratics. The coefficient sum of the quadratics involving $Y$ costs $\lesssim1/l$. Indeed $Y$ at the face has row sum $\lesssim s^{-2}$ per shell. For $P_3''[h,y]$ move any difference onto $h$ or $y$, and use $\sum_{|x-p|\le Cs}|h_x|\lesssim s$, $\|\nabla h\|_1\lesssim1$. For the free $\langle\Delta y,y\rangle$ the counting second norm of the absolute coefficient sums for each differenced $Y$ piece costs $\lesssim1/s$. These terms use just the $O_{\log}(M^{-2})$ covariance comparison. For the remaining quadratic terms the two $h$ legs give bounded weight and a tail $O(l^{-2})$ outside radius $l$. Apply (6) inside. At order three cubic and linear terms use §3. At order four even polynomials use the weak comparison. Local terms at these orders have coefficient sums $\lesssim1$ since even the undifferenced absolute-row-sum vector of $Y$ costs $\lesssim1$ in counting second norm per shell. Local Taylor remainders are $O_{L^1,\log}(g^5)$.

Here are details for the nonlocal Jacobian contact. For $J''[h,h]$ a Taylor expansion through two background positions at zero is valid at cost $\lesssim g^5$. In the cycles of OU48 §2 put $p(x,z)=k_3(x-z)+k_3(q-z)$ with $q$ the anchor. Between two fixed central positions a path of $d\le4$ such factors sums to $\lesssim k_{4-d}(x-z)$, with $k_0=1$. A path using a reset costs $\lesssim M^{d-4}$ by the last reset and the free preceding row sums. Repetitions can insert extra unit diagonal factors. Thus a fifth derivative cycle with the two $h$ positions fixed costs $\lesssim g^5 k_3(x-z)$ after summing the other positions. The sum against $|h_x h_z|$ is bounded up to logs by $k_3*k_3\le C k_2$. For the fourth derivative the same calculation gives $k_4$ and hence the weak comparison when both background positions are central. If one of them is not central, take the central region with a fixed margin beyond all $h$ supports. One of the two paths has length $d=2$ or $3$ and has an excursion of order $M$. Its contribution is $\lesssim M^{d-4}$, also for the direct path by one far edge and the free row sums on either end. The other path costs $\lesssim k_d(x-z)$. Summing against $|h_x h_z|$ gives $\lesssim M^{-1}$. For $gJ''[h,y]$ expand through one background position. The error uses the fourth derivative bound with the two indicated legs fixed, and the third derivative tail uses the same excursion bound with $d=2$ or the row tail in MW44 §4. For $g^2 J''[y,y]$ use just the value at zero and the third derivative row sums. All coefficient tests with $y$ here use the counting second norm of its absolute row sums. This handles the anchored determinant even though an unrestricted fifth derivative row could lose a power.

Finally $B_p=|F|^2/2+g^2|F|^4/8+g^4|F|^6/16+O_{L^1,\log}(g^6)$ with the three components now combined. Expand the quartic to second order and the sextic to leading order. Apply (7), the quintic comparison and the weak comparison. Thus for $N_0$ the array of all twelve link-color $N_i$ at the face base, with some common deterministic symmetric matrix $D$,
$$
 \mathcal D B_p=\tfrac12\mathcal D |(T dA)_p|^2+
        g^2\operatorname{tr}\big(D\,\mathcal D(N_0N_0^t)\big)
                      +O_{\log}(M^{-4}/l).                       \tag{9}
$$
Indeed the remaining $N_i$ in (6)–(7) are within $Cl$ of the face and can be replaced by those of the corresponding components at its base at cost $\lesssim l/M^2$ in second norm by the smooth kernel. The total weight $\lesssim l^2$ is harmless since $l^4\ll M$, $l^3\ll b$. By color invariance of the laws we may replace $D$ by its rotational average, of the form $D_4\otimes I_3$. There is no need to calculate its entries.

## 5. An exterior normal tests the coefficient

Compare **the same raw torus** with two normal laws. Let $u$ be a unit vector in the four axis coordinates, $e$ an independent uniform unit color. On the chart choose a scalar vertex function $\phi$ equal to $u\cdot(x-p)/M$ on the whole central region, smoothly cut to zero before the boundary. Take a sufficient margin so $a=d^*d\phi$ vanishes on every vertex touched by the variations, including the $Y$ terms and all iterated scores. Then $a$ sums to zero and $\|a\|_{\ell^2}\le C$. Add $a e$ to the projected normal. The likelihood ratio and its inverse under their respective laws have bounded fixed moments by the Gaussian formula. Therefore the needed fixed-moment and negligible-event estimates survive by Hölder (take doubled orders in the unshifted bounds). The extra log density is constant for each central variation. The angle average preserves color symmetry, including centering. The reference in the estimates stays the same in the following sense. First prove the high-moment estimates for true-field expressions in the original coupling, with exactly the reference constants there. Then transfer those completed estimates by the likelihood. Do not tilt the coupling and assume that its other marginal stays fixed. Use color symmetry afresh for zero means, including the linear term in the last part of (5). Thus (9) applies with **the same matrix**.

Couple the two charts using the same raw links and this additive normal shift. By [SH40 (8)](shield40.md), along the segment the variation of $A$ is
$$
                   (d\phi)e+O_{\infty,\log}(g)
$$
off negligible events. Indeed the anchored vertex variation has free part $-[\phi]_q e$ and supremum feedback $O_{\log}(gM)$ by the $k_3$ sum and the polylogarithmic maximum. Its differentiated feedback costs $O_{\log}(g)$ by the $k_4$ sum. The local $P_A$ term has the latter cost too. This also proves continuation from the original high-probability chart. Start within the maximum bound, stop at twice that bound plus one. The variation above is $o(1)$ and the entire segment lies strictly inside the chart by $M/\lambda$ power slack and the chart radii of MW46 §2. Invertibility and compactness give continuation. As $T$ has sum one, independence of $e$ from the first chart gives
$$
 \mathcal D(N_0N_0^t)=M^{-2}(uu^t\otimes I_3/3+O_{\log}(gM))
$$
when the shifted law comes first.

The $N$ on the face itself needs a better comparison. With $w=M^2 T(p,\cdot)$ on its orientation, the chart curl packet $\langle w,dA\rangle$ differs up to a common color rotation from the actual raw side-$O(M)$ corner-tree packet by $\lesssim\sqrt M/\lambda$ in second norm, by [MW47 §2 and the forest proof in §5](matching47.md), using a fixed enlargement and the same positive bases. This is an estimate of a **vector** before taking squared norms. For the shifted law transfer the difference of squared lengths directly in first norm. Apply Cauchy to the original vector difference in second norm and the sum of packet lengths times the likelihood in second norm, using the fourth moments of lengths and likelihood. The raw packet is independent of the choice of normal. Consequently $|\mathcal D |(TdA)_p|^2|\lesssim M^{-4}\sqrt M/\lambda$ here, whereas $\mathcal D B_p=0$ up to the negligible restriction.

Apply (9) to the four axis vectors and their six normalized pairwise sums. The unknown $D_4$ is the same in each test. Therefore
$$
 g^2 M^{-2}\|D_4\|\le O_{\log}(M^{-4}/l)+
                     O_{\log}(gM)g^2 M^{-2}\|D_4\| .
$$
Absorb the last term. Estimating it separately before this step would not give (2). For arbitrary original tori $\|\mathcal D(N_0 N_0^t)\|\lesssim M^{-2}$, proving (2).

## 6. Test the same annulus a second time

Let $R=K_0 M$ be dyadic, $1\le K_0\le\lambda^{3\eta}$, with shortest period divided by $R$ tending to infinity. In this section $R$ denotes a length. I claim for the $w$ of §5
$$
       |\mathcal D |\langle w,dA\rangle|^2|
                    \lesssim K_0^{-4}+\lambda^{-1/4}.              \tag{10}
$$
The multiplier on the second use of the score matters. An absolute first-moment estimate on just the shell would only give two powers.

Here are the details of a deliberately short-range version of [MW47 §3](matching47.md). It avoids the $n/r^2$ period input there. In a lift of side $O_D(R)$ use $M$ cells with **ordinary thin** positive corner trees and a common root. For each cell give its corner an incoming path of logarithmically many rectilinear runs from the common root, in this lift. Use the same incoming path for all weights on that cell. For positive faces let $P_v$ be the resulting three-vector raw packet with scalar oriented weights $v$, $|v|\le C_D M^{-2}$. Use boundedly many overlapping cell grids if needed and add weights with their signs at the actual positive bases. Signed or differently routed listings of the same array are interchangeable to second-norm cost $O_{\log,D}(\lambda^{-1/3})$ in the **common root frame**.

To verify this, any two of the paths to neighboring cell corners completed by a short connector differ by a closed path of logarithmically many runs. Sort the axes, filling each rectangle by $O_D(K_0^2)$ rectangles of sides at most $M$. Each small rectangle has second-norm chord $\lesssim\sqrt M/\lambda$ by the central straight path bound of [WB43 §4](bccheck43.md) on the MW47 inputs. One may alternatively obtain this bound by reference Poincaré on a straight product, using its derivative row energy-dual cost $\lesssim\sqrt M/\lambda$, and transfer along the discrepancy. For the reference mean use the straight path estimate there. The short open connector in the containing chart also costs $\lesssim\sqrt M/\lambda$ there by that straight-product bound on each of a fixed number of runs. Thus the frame change costs $\lesssim_D K_0^2\sqrt M/\lambda$ in second norm by telescoping unitary products. Compare the two listings on intersections in one chart per pair of intersecting cells by the second-norm forest estimate in §5. Charge a packet against a frame change by truncating its norm at $\lambda^{1/40}$ using the arbitrarily high fixed moments of MW47 §2, with arbitrarily small polynomial tail cost. Each of $O_D(K_0^4)$ cells meets boundedly many others for fixed grids, so the claimed error follows. Reversed faces use the shifted positive base and opposite sign, with the same chart linearization. These arguments never assume independence of path and packet. There is no union over all paths or arrays.

For an array $v$ on this lift use the infinite Hodge potentials $d^*\Delta^{-1}v,d\Delta^{-1}v$ cut by the same function to radius $O_D(R)$, equal to one on an enlargement of the support. Denote them by $h',l'$ and put $b'=dh'+d^*l'$. For another such array $z$,
$$
       \mathbb E P_{b'}\cdot P_z
              =3\langle dh',z\rangle+O_{\log,D}(\lambda^{-1/4}).     \tag{11}
$$
The $3$ is the color count. Here and below the amplitude bound on arrays can include fixed logarithms. For completeness, split potentials by smooth $M$-grid hats. The inverse first and second difference sums give $|h'|+|l'|\lesssim_D K_0/M$, $|\nabla h'|+|\nabla l'|\lesssim_D M^{-2}$. After division by $O_{\log,D}(K_0)$ each hat has the unit sizes of MW44 §1. Sum at most $O_D(K_0^4)$ hats, keeping the same raw packet frame on the left. A coexact hat gives zero against the local chart curl by $d^2=0$. Comparing the bounded list of intersecting cells for the whole differentiated hat with this curl costs at most $\lesssim_D \lambda^{1/40}K_0^2\sqrt M/\lambda$ in second norm by the preceding argument.

For an exact hat apply [MW44 (2)](matching44.md) as in [MW47 (5)](matching47.md) to each component with multiplier the local-to-root matrix times the **unchanged** $P_z$ component. Its second norm is $\lesssim_D K_0^4$ by subdivision. One may cut it smoothly at $\lambda^{1/40}K_0^4$ with negligible errors of any required fixed power by the individual cell moments, so its drift error is $\lesssim_D \lambda^{1/40} K_0^4/\lambda$. Integration of the divergence in the independent normals costs $\lesssim_D K_0^4/\lambda$ by [SH40 (8)](shield40.md) since the raw multiplier does not vary there. At fixed chart vertex parameters, each incoming path or frame derivative costs $\lesssim1/\lambda$ in second norm in the unit hat and its MW44 correction directions, by their per-link second norms $\lesssim M^{-1}$ on $O_{\log}(M)$ occurrences. Sum against the cell second norms. In the bounded list of cells touched by the variation, [CR45 §3](critic45.md) with unit cell amplitude as in MW47 (5) gives the signed face derivative at cost $\lesssim\sqrt M/\lambda$ in first norm for the nonlinear suffix and correction errors. The resulting deterministic pairing per cell costs $O(1)$ before the frame change, charged as above. The vertex gauges are fixed throughout these derivatives. Thus even $O_{\log,D}(\lambda^{1/20} K_0^{16}\sqrt M/\lambda)$ covers the combined errors, including changes of listings against $O_{\log,D}(K_0^4)$ second norms by the explicit listing estimate above. This is below the error in (11). This use of MW47 concerns the unit-patch calculations and local moments only. All rectangles used to compare frames were explicitly subdivided.

First bound the second norm of a single true side-$R$ corner-tree packet with arbitrary weights $\le R^{-2}$ in one orientation. Take the supremum $A_*$ over all six single orientations, placements, signs, weight choices and omissions at this cutoff. It is finite. Reflect perpendicular to a face axis in a site plane through the root or one link outward, adding the corresponding link from the plane if necessary. Let $S$ be the sum with the reflected copy. Conditional iid halves at the two tangential cuts give $\mathbb E|S|^2\ge2\mathbb E|P|^2$ for the original packet $P$, by the argument in MW47 §3. The resulting scalar array $v$ has zero sum, counting first moment $O(R^3)$, and $\|v\|_{\ell^2}=O(1)$. Use (11) with $z=v$ and a cutoff at radius $DR$, for large fixed dyadic $D$. The omitted shell $v-b'$ has amplitude $O(D^{-5}R^{-2})$ by the zero sum and the inverse difference bounds. Its second norm as a packet costs at most $C A_*/D+O_{\log,D}(\lambda^{-1/3})$ by grouping in $O(D^4)$ side-$R$ trees and adding all six possible shell orientations. The constant on $A_*$ is independent of $D$. The norm of $S$ is at most $2A_*$ by reflection. The main pairing is bounded independently of $D$ by the unit norm of the exact projection on the support. Thus
$$
         2A_*^2\le C+C A_*^2/D+o_D(1)(1+A_*) .
$$
Choose $D$ and then take the cutoff large. This proves $A_*=O(1)$. The estimate for a bounded sum of orientations follows by the triangle inequality.

Now take $v=w$ with no zero-sum requirement, cutoff at a sufficiently large fixed multiple of $R$, and $\sigma=w-b'$. Since $\|w\|_1\lesssim M^2$, the shell coefficient bound is $C M^2/R^4$. The preceding result gives $\|P_\sigma\|_2\lesssim (M/R)^2+\lambda^{-1/3}$. With the **same** $b'$ apply (11) first with $z=w$, then $z=\sigma$. Linearity in a single listing gives
$$
 \mathbb E |P_w|^2=3\langle dh',w+\sigma\rangle+
                        \mathbb E |P_\sigma|^2+O_{\log}(\lambda^{-1/4}).
$$
The first term is common to the tori. The chart-to-raw error of §5 proves (10). Using different supports for the two cuts would have lost this square.

## 7. Pressure, costs and failure at the physical scale

Together (2) and (10) give $|\mathcal D B_p|\lesssim R^{-4}$ over the range in §6, since $K_0^4/l=o(1)$. To use this at the shortest actual period let $w$ be the largest even integer at most $\min(n,j,\lambda^{1+\eta})$, $R$ the dyadic floor of $w/\log(2\lambda)$. If $w$ is small or $R\le\lambda^{1-\eta}$, OC48 (A) suffices. Otherwise integrate over square-root couplings $z\in[\lambda,z_*]$, $z_*=R^{1/(1-\eta)}$. Keep $R$ fixed and take $M$ the dyadic floor of $z^{1-\eta}$. Then $1\le R/M\le z^{3\eta}$ eventually. All fixed enlargements fit, including at the first endpoint, since $w/R\to\infty$.

For ordinary $p_t=(tn^3)^{-1}\log Z_t$ with the **unnormalized** partition, $d(p_w-p_{kw})/d\log z$ is minus twice the sum of the six oriented $B$ differences for the tori of periods $w,kw$, integer $k\ge1$. The integrated cost is $\lesssim R^{-4}$ uniformly in $k$. At $z_*$ the actual top is bounded in pressure from above by $p_{kw}$, and OC48 (A) gives $p_w-p_{kw}\lesssim1/(wR^3)$. Send $k$ to infinity first at the initial fixed cutoff. This subtracts the exact Perron pressure. Monotonicity in $j$ gives $\log\operatorname{Tr}R_n^j\lesssim n^3(w/R^4+R^{-3})$, proving (1). This is a deterministic cost. It does not estimate a rare-event sampling complexity or replace the endpoint.

Take stationary time first at even $n$, $m=1/a\to\infty$ dyadic, $n/m^2\to\infty$, $L=n/m$, $j/m\sim C_*\log L$ at the unchanged [MC35 §4](matching35.md) crossing, including $b_m\to\infty$, $b_m=o(m)$ and its fixed filters, mark and $0<q<q_*$. On [MW47 (2)](matching47.md) one has $\liminf\beta_m/m>0$ and $\lambda_m=o(m^{3/4+\epsilon})$ for every $\epsilon>0$. Thus (1) improves the extensive coefficient by a power on these inputs. It still permits a diverging right side even in [PC46 (2)](compact46.md) at $s_0\asymp m$ and $j_0\asymp m$. It does not yield [GA30.5](activation30.md), a matched construction or any estimate of contraction on the full orthogonal complement after all waits.

For the nonzero free Bose modes $2\pi k/L$ the cube $0<|k|_\infty\le L/(12T)$ at $T=C_*\log L$ gives log heat at least $c(L/T)^3$. An upper of that order follows by summing the expansion $\sum_{r\ge1}r^{-1}\sum_{k\ne0}e^{-2\pi rT |k|/L}$ via geometric sums. This gapless control fits (1). With mass $\mu>0$, $\sqrt{\mu^2+|p|^2}\ge(\mu+|p|)/2$ gives log heat at most $C(1+L/T)^3 e^{-\mu T/2}$ even including the zero mode for large $T$. Either allows an extra independent reversible two-state factor of energy $e^{-L^2}$ at any positive stationary weights. Its heat costs at most a factor two. Its centered eigenvector retains squared norm ratio $\exp(-2\tau e^{-L^2})$ over every fixed physical increment $\tau$ after every wait. This is a hidden-direction test outside Wilson, irrespective of the stationary mass. Next replace the raw packet comparison (11) by a scale-dependent corrected frame and test whether the fourth-power shell estimate survives $K_0$ of order $m/M$. Even then (2) needs further terms removed to reach physical size.

## Outside techniques and checks

Somak Laha and Morgane Austern, [A Novel Transport Divergence](https://arxiv.org/pdf/2612.04286), §2.3 (2.2), Theorem 2.11 and Appendix B (B.2). The second score there uses a second-order Stein kernel and independent Gaussian noise. Against a smooth test two integrations transfer its second derivative onto the noise, producing $Z^2-1$. Their quantile coupling bound additionally uses the stated zero third moment and bounded or conditionally sub-Gaussian martingale increments for both kernels. I have no such assumptions here. I used the two transfers in (3), keeping the derivative of the affine field and the non-Gaussian Hessian, and again tested the same deterministic annulus twice. A direct first-order score route fails to provide the needed fourth power at the actual shortest period by the estimate preceding (10).

Also screened Alberto Francescato, [hexagon:2612.00919v2](https://hexagonmath.org/pdf/2612.00919v2), §§1,3 Lemma 3.3 and [hexagon:2612.01028v1](https://hexagonmath.org/pdf/2612.01028v1), pp. 1–2. The first concerns three-dimensional SU(2), a small cubic doubling defect as seed, and explicit certificates in a bounded coupling interval. The second poses large-coupling inputs. Their seed is not furnished by (1). No numerical results used. Main code and open PR searches for “Wilson pressure quasi factorization entropy” and “Wilson doubling defect” returned no matches. “Wilson transfer heat” returned recovery PR #10172 and no main code match. Compared the branch texts linked above, in particular the smaller-shell order and determinant of OU48. [Finite diagnostics](outside49.py) and [output](OUTSIDE49.txt) test algebra and adverse cases only. They do not test Wilson convergence.
