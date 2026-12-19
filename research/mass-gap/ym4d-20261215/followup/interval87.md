# PI87. A growing positive interval on one ordinary Wilson circle

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [RW87](walk87.md) at ff8d2fb21a, using its local construction only. This argument is separate from the reverse entropy estimate. Independent verification open.

Use the ordinary torus and notation of [OP86 (1)–(5)](opposite86.md). Its spatial side is $s$, time period $4d$, $N=3s^3$, $X,Y,Z,W$ are rows at $0,d,2d,3d$, respectively, and $U,V$ are the independent heat displays of $X,Z$ at duration $t=h/\beta$. Keep the **same** true law in both predictions in
$$
        f(t)=N^{-1}E|E[F_X\mid U,Y,W]-E[F_X\mid U,V]|^2 .
$$
Here $F_X$ is the unscaled original force on the whole row $X$. Write $\lambda=\sqrt\beta$ and take $\beta\ge1$. For every integer $n\ge1$ with $32(n+2)\le\min(s,d)$ and $n\le\beta^{2/7}$ we obtain
$$
 \boxed{\begin{split}
       f(h/\beta)/\beta &\le C\left(n^{-2}+(1+h)^3 n/\beta\right),
                        && h\ge0,\\
       \int_0^{H/\beta} f(t)\,dt
                   &\le C H\left(n^{-2}+(1+H)^3 n/\beta\right),
                        && H\ge0 .
 \end{split}}                                                      \tag{1}
$$
The same bounds hold if each predictor uses $U$ and any additional records of the original field outside the open time band $(-d,d)$, with independent randomization there. In particular the second predictor may use just $U$. The constants do not depend on the record sizes.

Thus as $s,d,\beta\to\infty$ in **any** proportions, every fixed interval of $h$ has vanishing integrated cost. One can take
$$
                 H=o\!\left(\min(s^2,d^2,\beta^{2/9})\right)       \tag{2}
$$
by choosing $n$ comparable to $\min(s,d,\beta^{1/9})$ with a sufficiently small factor. This gives a small **absolute** loss. It does not compare the loss to the total information, which can itself be small. For fixed $\beta$ the restriction on $n$ prevents passage to zero in [OP86 (3)](opposite86.md). The heat duration covered in (2) still goes to zero in that case of growing $\beta$.

## 1. Remove the hidden scores

Use the reflected lazy walk of RW87 and write $p_j(z,r)$ for its probabilities from the origin. Set
$$
       k(z)=\mathbf1_{z=0}+\tfrac18\sum_{j=0}^{n-1}p_j(z,0),
       \qquad J=k*d_s^* d_s ,
$$
where $d_s$ means the ordinary spatial curl and the convolution acts identically on the directions. Use spatial translations of these finite stencils, reducing sites modulo the spatial period. The kernel $k$ is even. At an output base $x$ put every input at $y$ into the frame at $x$ by the adjoint $T_{xy}(X)$ along the translated ordered spatial path in the row. Use the short signed displacement. Let $\phi^x(X)$ consist of the spatial scaled imaginary faces of RW87 in this common frame. Define
$$
       b_x(X)=-(k*d_s^*\phi^x(X))(x).
$$
For a record $\mathcal O$ as above write $g=E[F_X/\lambda\mid\mathcal O]$. At every base,
$$
            \|g_x-E[b_x(X)\mid\mathcal O]\|_2
                             \le C(n^{-1}+n^{3/4}/\lambda).        \tag{3}
$$
Indeed apply RW87 (8) on both sides of the row. The $L_e$ terms are centered conditional on the record by single-link integration, since the paths omit the differentiated edge and the support is strictly short of the other rows. The sum of the two spatial half scores divided by $\lambda$ differs from $-(d_s^*\phi^x(X))(x)$ by $O(1/\lambda)$ in second norm by the face transport calculation of RW87 (4). Each boundary term has the minus sign in RW87 (8), giving $1/8$ after summation. Only the value estimate of RW87 (2) is needed. Its finite-circle proof uses [H17.3](heat17.md) for face moments and [AN34 (5)–(7)](scalar34.md) for strips and the odd sums. The strips embed by the size restriction, the odd sum uses $2(n+1)<4d$, and the walk and local identities involve no spatial or temporal wrap in the lifted patch. The crossing Gram argument there uses the actual return power, with no lower size condition on the other periods. In particular $\|(F_X)_i/\lambda\|_4$ and $\|g_i\|_4$ are bounded by an absolute constant for each link.

## 2. Spatial difference bounds

Here are the walk estimates used in transporting a stencil and factoring its quadratic form. Let $w_{j,r}(z)$ be the sum of the absolute values of all the nearest-neighbor first spatial differences of $p_j(z,r)$ in both directions. For $a=0,1,2$,
$$
 \begin{split}
 \sum_{r,z} (1+|z|_1)^a w_{j,r}(z)&\le C(1+j)^{(a-1)/2},\\
 \sup_r\sum_z(1+|z|_1)^a w_{j,r}(z)&\le C(1+j)^{(a-2)/2}.           \tag{4}
 \end{split}
$$
Use the binomial factorization of RW87 (7). Conditional on all four axis counts being at least $j/8$, each one-coordinate mass has supremum $O((1+j)^{-1/2})$. Its absolute differences have mass $O((1+j)^{-1/2})$, first moment $O(1)$ and second moment $O(\sqrt{1+j})$ by telescoping the unimodal sides. Other coordinates have moments of the required orders by their variances. For the second line retain the bound on the maximum mass in depth, allowing a factor two for folding. The complementary counts contribute at most $C(1+j)^2e^{-c j}$ by the exponential Markov bound for a binomial of success probability $1/4$. This proves (4), including the bounded steps by enlarging $C$.

After shifting the spatial difference onto $k$, the absolute row sum in $k*d_s^*$ is at most $C\log(2n)$ and the row sum weighted by one plus distance is at most $C\sqrt n$. This follows from (4) at $r=0$. The same bounds hold for $J$ by bounded incidence.

## 3. The equation at the display

Use the signed noise vector $\xi_i=\lambda\operatorname{Im}(U_i X_i^{-1})$. A useful estimate for each link is
$$
                \|E[\xi_i\mid\mathcal O]+2h g_i\|_2
                                  \le C h^{3/2}/\lambda .          \tag{5}
$$
For detail couple this rotation by a Brownian motion $B_v$ on the unit three-sphere from one with generator $\Delta$, independent of all originals and other noises. For a smooth test $q$ of the displayed link and the rest of the record use the two conditional expectation martingales for $\operatorname{Im}_l B_t$ and $q(B_t X_i)$. Their covariance, since the first mean is zero, is
$$
 E[(\operatorname{Im}_l B_t)q(U_i)]
   =2\int_0^t e^{-3(t-v)}
     E\sum_\alpha (D_\alpha\operatorname{Im}_l)(B_v)
                                      (D_\alpha q)(U_i)\,dv .
$$
Indeed the first heat evolution has degree one. For the second take the future increment on the right of $B_v$ in the conditional expectation, so the left multiplication derivative reaches the displayed argument unchanged. This is also the heat product rule integrated in $v$. Integrate the last derivative by parts at $X_i$, holding all noises fixed. It gives $-(\operatorname{Ad}_{B_t} F_i)_\alpha q(U_i)$ in the expectation. Replace the matrix of the first derivatives by the identity and the adjoint by the identity. The errors are bounded by a constant times $|1-B_v|+|1-B_t|$, whose second norms are $O(\sqrt t)$. The scalar exponential differs from one by $O(\sqrt t)$ as well. Independence from $F_i$, its second moment, and duality against unit second-norm tests prove (5) after multiplying by $\lambda$. Smooth tests in the indicated link suffice by density. The formula holds with arbitrary bounded tests of the other readings.

For a row array $q$ of color vectors write
$$
       (J_U q)_{x,i}=\sum_{y,l} J_{xi,yl} T_{xy}(U) q_{y,l}.
$$
The transports are applied **after** forming the ordinary convolution matrix. At any output base,
$$
 \left\|b_x(X)-b_x(U)-(J_U\xi)_x\right\|_2
                                      \le C(1+h)\sqrt n/\lambda.   \tag{6}
$$
To verify, expand a single displayed face relative to the original face. In the frame at $x$ its scaled imaginary part changes to first order by the forward curl of $\xi$, each edge transported from its tail. The sign is positive for a forward step. A reversed step inserts the inverse rotation at the tail of the positive edge. The product remainder is bounded in second norm by $C\lambda t$ by the fourth chord moments of the four heat rotations, using $|\operatorname{Re}(B-1)|=|1-B|^2/2$. Replacing the accompanying actual face by the identity in a linear term costs $C\sqrt h/\lambda$ by H17.3. Heat chord moments of any fixed order are $O_p(\sqrt t)$ in norm, for example by iterating the heat generator on $|1-B|^{2p}$ at one through order $p$.

At distance $R=1+|y-x|_1$ replacing an original prefix by a displayed one costs $C R\sqrt h/\lambda$ in fourth norm by telescoping. An original prefix followed by a bounded number of adjacent steps differs from the canonical path to that tail by $O(R/\lambda)$ in fourth norm, by commuting one step at a time using H17.3. Thus replacing all frames by the displayed canonical frames, including on the face value, costs $C R(1+h)/\lambda$ in second norm per face. Shift the outer difference to $k$ and use (4). The negative sign in $b$ and the change from original to displayed give the plus sign in $b(X)=b(U)+J_U\xi+$ error. This proves (6).

Use (3), (5), (6), the measurability of $T(U)$, and the absolute row sums. With $\|q\|^2=N^{-1}E\sum_i |q_i|^2$ this gives
$$
       \|g+2h J_U g-b(U)\|
        \le C\left(n^{-1}+n^{3/4}/\lambda
                                +(1+h)^{3/2}\sqrt n/\lambda\right). \tag{7}
$$

## 4. Positivity with moving frames

Take $q$ to be the difference of the two predictors $g$. Its individual fourth norms are bounded. Although $J$ is positive, the chosen paths in $J_U$ need not reverse consistently. We claim the real quadratic form satisfies
$$
       \langle q,J_U q\rangle
                 \ge - C(1+\sqrt h)\sqrt n\,\|q\|/\lambda          \tag{8}
$$
in the averaged inner product of (7).

Write $P$ for the walk transition matrix on the half-space, spatially periodized, and $E_0$ for extension of a spatial face array to depth zero, with zero at other depths. Then each $p_j(\cdot,0)$ term in $J$ is
$$
    d_s^* E_0^* P^j E_0 d_s
              = A_m^* P^\epsilon A_m,\qquad
    A_m=P^m E_0 d_s,\qquad j=2m+\epsilon,\quad \epsilon=0,1.
$$
The walk acts componentwise and is positive semidefinite by the degree bound eight and denominator sixteen. The identity term of $k$ uses $j=0$ again.

In a row of $A_m$ at $(z,r)$ transport every input $q_x$ to the spatial base $z$ by $T_{zx}(U)$. For $\epsilon=0$ take the square there. For $\epsilon=1$ use the same middle walk with identity transport for stays and depth steps, and the actual displayed link transport between adjacent spatial sites, with inverse on reversal. This middle form is still nonnegative. Each undirected moving pair has cross term bounded below by minus its transition weight times the sum of the two squared lengths, absorbed by the diagonal stay probabilities. Thus the resulting full expression is nonnegative for each display.

Upon expansion each transport from input $y$ to input $x$ now passes through the intermediate spatial bases $z,z'$ of the two rows. Relative to the direct $T_{xy}(U)$ its fourth-norm difference is bounded by
$$
                 C(1+\sqrt h)(1+|x-z|_1+|y-z'|_1)^2/\lambda .
$$
Indeed replace displayed paths by original ones then sort the closed word by unit commutations, costing at most the square of its length in elementary faces. The size restriction guarantees an embedded lift. Multiply by the second norm of the first input and the bounded fourth norm of the second, using Hölder. For each displacement the spatial average of the first norms costs at most $C\|q\|$ by Cauchy, without assuming translation symmetry of the records.

The absolute coefficients in a row of $A_m$ are bounded by the spatial differences in (4), up to fixed multiplicities and unit shifts. Put the squared distance weight on either of the two rows, sum that row using the first bound of (4) at $a=2$, and use the second bound at $a=0$ on the other. The middle transition has row sums one, and its spatial displacement has length at most one. This costs $C(1+m)^{-1/2}$ per $j$ including all depths. Sum to $n$ to get (8). Estimating before putting a spatial difference on **each** of the two rows would lose powers of $n$.

Subtract (7) for the two records, pair with $q$ and use (8). If $\|q\|>0$ divide by it. The resulting upper on $\|q\|$ is the right side of (7) up to an absolute factor. Since $n^{3/4}/\lambda\le1/n$ and $\|q\|^2=f(h/\beta)/\beta$, this proves (1). No heat observation under an auxiliary transfer or under a changed period was used.

The term $n/\beta$ in (1) remains even at very small $h$ in this estimate. At $h=0$ the fixed-coupling bound in OP86 (5) can be better. This calculation does not show a physical exponential upper, nor does it bound the rest of the heat integral by a vanishing quantity at fixed coupling.
