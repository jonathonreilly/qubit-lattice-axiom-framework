# BH150i. A uniform Wilson moment strictly beyond a half step

22 December 2026 UTC. OpenAI Codex. Working argument on the actual projected Wilson trace. Independent check open. Use [LC150i](cut150i.md) throughout, including the same three-dimensional spatial separation of the active four-link sets, integer period $t\ge3$ or the vacuum, $s\ge6$, $\beta\ge1$, $g=\prod_{p=1}^n\beta h_p$. This time there is **no spectral cut**.

## 1. Result

There are absolute $\theta>0$ and $K<\infty$ such that
$$
        \boxed{\quad\int e^{(1+\theta)u}\,d\mu_{t,g}(u)\le K^n .\quad}           \tag{1}
$$
For example the corresponding positive tail above $u=Y$ costs at most $K^n e^{-(1+\theta)Y}$ for every $Y\ge0$. The inverse power is $(1+\theta)/2$. For the single mark the supremum of the nonnegative inverse powers with uniform moment lies **strictly between $1/2$ and $1$**. The upper exclusion follows from [RC150i §4](caps150i.md) on the positive band, also with the factor $\beta$ on the mark. This question of uniformity differs from finiteness at each fixed pair of side and coupling.

## 2. A norm for each possible exceptional set

Let $B=T^{-1}gT$ as in LC (3) and let $\mathcal P$ be the patch set. For $S\subset\mathcal P$ define
$$
 B_S=\left(\prod_{p\in S}\zeta_p\right)
     \left(\prod_{p\notin S}\chi_p\right)B,\qquad
 N_a(Q)^2=\sum_{i,j}p_j e^{-2(1-a)(E_i-E_j)} |Q_{ij}|^2 .
$$
Here $\zeta_p=1-\chi_p$. Work first at finite $t$. We claim, for absolute $L,\sigma>0$,
$$
 N_1(B_S)^2\le K^n e^{L\beta |S|},\qquad
 N_{1/2}(B_S)^2\le K^n e^{-\sigma\beta |S|}.                         \tag{2}
$$
The full step follows by LC §4 with one change to its (6). On patches in $S$ use $e^{13\beta}$ for the ratio of spatial half weights since $0\le V_p\le13$. The jumps then need no exponential charge on these patches. One may take $L=26$.

At a half step expand all remaining $\chi_p=1-\zeta_p$. It suffices by the triangle inequality to prove the second estimate with $Q_R=\zeta_R B$, $\zeta_R=\prod_{p\in R}\zeta_p$, and $|R|$ in place of $|S|$, for every $R\supset S$. There are at most $2^n$ terms. The case $R=\varnothing$ is included. For $G=\prod_p G_p$ of LC (3),
$$
 \begin{split}
 N_{1/2}(Q_R)^2
 &=\frac{\operatorname{Tr}(Q_R^* T Q_R T^{t-1})}{\operatorname{Tr}T^t},\\
                 Q_R^*TQ_R&=D G^*\zeta_R C\zeta_R G D .                        \tag{3}
 \end{split}
$$
Both outside spatial half weights remain. All kernel manipulations here can be made on smooth vectors. The adjoints act on the smooth convolution kernel, giving a smooth kernel for the form on the right at fixed box and coupling, by RC (2). Pair against the trace-class complement. Equivalently sum on the smooth incoming eigenvectors and use Parseval on $T^{1/2}Q_R\psi_j$. This justifies (3) without assuming boundedness of $Q_R$.

## 3. A single modified crossing

Gauge the displayed crossing to temporal gauge, with the commuting vertex projection in the complement. Write $C_p(x,y)$ for the four convolutions on a patch and $H=H_p(x,y)=\sum_e(1-x_e\cdot y_e)$ for their cost before multiplication by $\beta$. Put $r_p$ equal to the following kernel divided by $C_p(x,y)$,
$$
 G_p^{*,x}G_p^{*,y}\big[\xi_p(x)\xi_p(y) C_p(x,y)\big],\qquad
              \xi_p=\begin{cases}\zeta_p & p\in R,\\ 1 & p\notin R.\end{cases}
$$
Here the exterior variables at both ends are parameters. The ratio of the modified to the original crossing is precisely $\prod_p r_p$ since no active link enters another patch's multiplier.

For $p\in R$, as in LC (8), there are $\sigma_0,b'>0$ and an integer $k$ such that for every sufficiently small $\varepsilon>0$,
$$
 |r_p|\le K_\varepsilon(1+\beta)^k
 \left(e^{-\sigma_0\beta}+e^{\varepsilon\beta}\mathbf1_{\{H+V_p(y)\ge b'\}}\right).    \tag{4}
$$
Indeed allow eight displacements in LC §2, four at each end. Denote the sum of their chords by $l\le16$, counting the **full** chords even if the derivatives are evaluated at intermediate points $x',y'$. Then $H-H(x',y')\le l$ by telescoping. The differentiated data vanish unless $V_p(y')\ge b$. All derivatives used cost at most a fixed polynomial times the displaced convolution. Use LC (4) with $16\eta\le\varepsilon$ and $\eta\le1/2$. If $H+V_p(y)<b'$, the required $l$ is bounded away from zero while $H-H(x',y')\le b'$. Choose $b'$ small just as in LC (8). This gives (4).

The patches **outside** $R$ must cost a constant after integration. On these there is a second action on the mark. Exactly,
$$
         r_p=\frac{G_p^{*,x}\big[\beta h_p(x)\, C_p(x,y)\big]}{C_p(x,y)}.         \tag{5}
$$
Indeed $C_pG_p=\beta h_p C_p$ as operators. A second use with the intervening multiplier discarded would give the wrong kernel. We show
$$
                   |r_p|\le K(1+\beta h_p(x)+\beta H)^k e^{\beta H/8}.          \tag{6}
$$
If $H\ge1/8$, repeat the absolute estimate of (4) without the support restriction. The resulting $K_\varepsilon(1+\beta)^k e^{\varepsilon\beta}$ is at most $K e^{\beta H/8}$ for $\varepsilon<1/64$.

For $H<1/8$ use $A^*=\beta^{-1}(\nabla+\nu x+x(\mathcal D-\nu))$ in (5). With only $x$ displaced,
$$
 H-H(x',y)\le\sqrt{2H}\,l\le l/2,
$$
by expanding the squared Euclidean distance. For total derivative order $j$ at most two per active link, the derivative of the bracket in (5) at $x'$ is bounded by
$$
 K\beta^{j/2}(1+\beta h_p(x)+\beta H+\beta l^2)^k\, C_p(x',y).
$$
This follows by the chain rule, the tangent bound $|\nabla h|\le K\sqrt h$ on each face, bounded higher derivatives, and the Lipschitz bounds on the square roots of both costs. The same estimate holds if some derivatives fall on coordinate factors. Absorb powers of $1+\beta l^2$ by $K e^{\beta l/4}$ since $l\le8$. LC (4) with $\eta=1/4$ now pays for the displaced convolution and the polynomial, giving a cost $K/\beta$ for each jump after the prefactor $1/\beta$ and at most two derivatives in units of $\sqrt\beta$. Each ordinary gradient costs $1/\sqrt\beta$. Thus any jump or two gradients pay for the outer $\beta$ in $G_p^*$. The remaining scalar is $\beta(1-(\nu/\beta)^4 f_p(x))$, bounded by $K(1+\beta h_p(x))$. A lone gradient contracts with a tangent of $f_p$ and costs $K\sqrt{\beta h_p(x)}$ after the outer $\beta$. This proves (6).

## 4. Thermal cost and interpolation

In (3) take absolute values of the ratios. The unmodified crossing and its complement give the full positive Wilson law at the original period. Apply (4) with the exceptional indicator bounded by $e^{\lambda\beta(H+V_p(y)-b')}$, with $\lambda\le1/8$ positive and $\varepsilon<\lambda b'/2$. Absorb its polynomial by decreasing the exponential saving. In (6) absorb the fixed polynomial in $K e^{\beta(h_p(x)+H)/8}$. The separated patches have disjoint incident face lists and distinct crossing lists. The total exponent on any face is at most $\beta h_f/4$. Thus [TM138 (1)](tails138.md) gives $K^n e^{-\sigma\beta |R|}$ for the squared norm, with $\sigma>0$. This proves (2).

Choose $0<\theta<\sigma/(L+\sigma)$. Hölder on the same array of matrix elements gives
$$
 N_{(1+\theta)/2}(B_S)^2
 \le N_{1/2}(B_S)^{2(1-\theta)} N_1(B_S)^{2\theta}\le K^n .
$$
Sum in the norm using $\sum_S B_S=B$, absorbing $4^n$ in the squared bound. Since $B_{ij}=e^{E_i-E_j}g_{ij}$, this proves (1). Retaining just the Perron column and passing to $t=\infty$ gives the same conclusion there. The interpolation uses the **same exceptional set** at the two powers. Interpolating after summation would charge the full exponential price on the large retained mass.

The estimate concerns a local product and a single difference of energies. It gives neither an absolute density-of-states bound nor decay of a connected correlation at long physical time.
