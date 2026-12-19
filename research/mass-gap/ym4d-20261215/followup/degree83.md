# DG83. A clean endpoint bound at all polynomial degrees

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent review open.

## 1. Simultaneous clean predictors

Use the unrestricted ordinary isotropic SU(2) Wilson tori of [AR83](area83.md) at any $\beta>0$, with $N=3s^3$ starting links, period $4d=2B$. Use [PS83](past83.md) and take
$$
 r=D\log T_{\rm W}^{d}(X,Y)-D\log T_{\rm W}^{d}(X,W),
 \qquad N^{-1}E|r|^2=j(0)/\beta .
$$
All arguments here evaluate predictors on **clean** links. Coefficients can be arbitrary functions of the three entire other rows $Y,Z,W$. Fix a subset $S$ of starting links, possibly using those other rows, and allow arbitrary dependence on $X_{S^c}$ too. Charge the coordinates of $r_S$. Take all vector polynomials on $X_S$ with those coefficients whose individual product terms with link degrees $k_i$ satisfy
$$
       \sum_{i\in S}\omega(k_i)\le L,\qquad
       \omega(k)=12k+k(k+2)/\beta .
$$
Degrees refer to quaternion coordinates. Use the closed span in the actual second norm, and denote its orthogonal projection by $\Pi_L$. Every component can involve every active link. There is no order, range, count of terms or separate charge for the number of translates.

With $\delta_-=I(X;Y\mid C,Z)/N$ as in PS83, the following estimates have absolute constants:
$$
 \boxed{\quad
 \sum_{l\ge0}\frac{\|\Pi_{2^l-1} r_S\|_2^2}{2^l N}
     \le C_1\delta_- ,\qquad
 \frac{\|\Pi_L r_S\|_2^2}{N}\le C_2(1+L)\delta_-\quad(L\ge0).
 \quad}                                                          \tag{1}
$$
Here and below a norm squared includes the sum over all vector entries. With $S$ the entire row, for polynomials of total degree at most $k$ one can take $L=12k+k(k+2)/\beta$. Multiaffine terms of this degree need only $L=(12+3/\beta)k$. For example arbitrary linear combinations of products of at most $k$ distinct link coordinates, with arbitrary simultaneous spatial supports and arbitrary positions chosen using the other rows, cost $O(1+k)$ times the information density at $\beta\ge1$.

Both inequalities hold with $r_S$ replaced by $p_S$ of AR83 and coefficients and the choice of $S$ allowed the data $\mathcal B,\mathcal D$ of PS83. For $p_S$ using the whole forward arc $\mathcal F$ of AR83 instead, they hold with $\delta$ in place of $\delta_-$. Each statement uses its own projection. These are degree bounds on dependence on the **starting** row alone.

## 2. Lifting a predictor through the display

Keep the additional data of the version under consideration fixed when acting on $X_S$. Let $G$ be any allowed polynomial at threshold $L$ with bounded coefficients. On this finite polynomial space set $G_t=\exp(-t\mathscr L)G$, with $\mathscr L$ the sum of sphere Laplacians on $S$ divided by $\beta$. This operation is defined on the space because each link Laplacian preserves every degree ceiling. Thus
$$
 E[G_t(X(t))\mid \text{original configuration}]=G(X),\qquad
             E|G_t(X(t))|^2\le e^{12Lt} E|G(X)|^2 .              \tag{2}
$$
Only the active links are heated. To prove the norm assertion, write $F(t)$ for its left side. Differentiating the display semigroup and both inverse factors gives
$$
                  F'(t)=2E|D_S G_t(X(t))|^2 .
$$
The right side is at most $12 L F(t)$ for every $t$. Here are the details, since a uniform comparison of the row density with Haar would be too expensive.

Condition in the **original** configuration on all links except one color of active spatial links. Use six colors, by orientation and the parity of the sum of the two transverse coordinates, on the even torus. No spatial face has two links of one color and each temporal face sees just one starting link. Condition also on the independent group multipliers realizing the heat on all active links, by invariance of the Laplacian. None of the coefficient data depend on the still free links as functions of the original raw coordinates. This includes the selection of $S$. The rotated free links are independent with densities proportional to $\exp(h_i\cdot x_i)$ with $|h_i|\le6\beta$, by counting the four spatial and two temporal faces.

Apply the one-link form [GR29 (GR4)–(GR5)](gram29.md) in this conditional product. To recall the estimate, in the transverse harmonic sector of degree $j$ use the orthogonal latitude polynomial of order $a$ with weight $(1-u^2)^{j+1/2}e^{|h|u}$ on $[-1,1]$. The energy matrix has diagonal Laplace term $k(k+2)$ for $k=j+a$. Its remaining form divided by $|h|$ is bounded by the diagonal $a+k$ in GR29, using the contraction of compressed multiplication by $u$. Hence scaled energy is at most diagonal $\omega(k)$, including at $h=0$. Triangular expansion of each product term in these bases can only lower the degrees. Summing on the product therefore costs at most $L$ times its squared norm for the **whole** conditional polynomial, including cancellations between terms. Sum the six color bounds and integrate to obtain (2).

Condition on the noisy data in PS83 (3), using its subset version. By (2) and Cauchy,
$$
 |E(r_S\cdot G)|^2
   \le N J_{4,S}(t) e^{12Lt}\|G\|_2^2,\qquad
 J_{4,S}(t)=N^{-1}E|E(r_S\mid X(t),Y,Z,W)|^2 .
$$
Taking the supremum gives the squared norm of the projection because bounded-coefficient tests are dense by construction (truncate coefficients jointly on the data). For $L=2^l-1$ use the disjoint intervals $c2^{-l-1}<t\le c2^{-l}$, so that the exponential is uniformly bounded. Integrate on each and sum by PS83 (3). This proves the first bound of (1). Round $1+L$ up to a dyadic for the second. Use PS83 (1) or AR83 (1) in the same argument for the other versions.

## 3. What remains at zero noise

For $S$ the full row put $R_0=\Pi_0 r$ and $R_l=(\Pi_{2^l-1}-\Pi_{2^{l-1}-1})r$ for $l\ge1$. Polynomials are dense on the compact product and the coefficient data include all other pins, so
$$
 \frac{j(0)}{\beta}=\sum_{l\ge0}\frac{\|R_l\|_2^2}{N},\qquad
 \sum_{l\ge0}2^{-l}\frac{\|R_l\|_2^2}{N}\le C_1\delta_-/2 .         \tag{3}
$$
Orthogonality is for nested spaces in the **actual** law. The factor $1/2$ follows by exchanging the nonnegative sums in (1). In particular for any $0<a<1$, at fixed coupling and $L=d^a$ the actual clean force projected up to threshold $L$ has energy density $O_\beta(d^{a-1})$, uniformly in spatial volume, by PS83 (2). At $L=d$ it has a summable upper over dyadic periods at any one side by the heat decreases in that equation, also for upper spatial limits if all fixed-period trace densities converge. The same statements hold with $d^a$ or $d$ bounding **the weight**, not necessarily the total polynomial degree.

Thus the estimate gives linear information cost at bounded degree and covers growing degrees without a tile multiplier. It does not control the unweighted high-degree sum in (3). For example, for a small abstract cost $\epsilon$ one shell near $2^l=\epsilon^{-1/2}$ can hold energy density $\sqrt\epsilon$ within this weighted bound. This is arithmetic, not a Wilson example. It leaves open a linear estimate up to logarithms for the entire force, as well as exponential decay in the physical period and the construction.
