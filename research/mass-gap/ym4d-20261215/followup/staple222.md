# ST222. What one known plaquette buys in the actual ordered experiment

27 December 2026 UTC. Working Wilson estimate. Use the ordinary isotropic pure SU(2) circle in [CT222 (7)](cycle222.md), all sides at least eight, $\beta\ge1$. Take the limit in space at fixed coupling and lag when dropping terms divided by the spatial volume. There is no restriction to a perturbative sector.

## 1. Prefix, label and exact channel

Use the three-dimensional order of [PL220x §5](critic220x-length.md) in the spatial row $Y=X_1$. First reveal the spanning tree, then the three axis wraps through the origin, then the other links by the triangular plaquette order. For clarity the tree takes direction $i$ at bases with later coordinates zero and $x_i<s-1$. In increasing direction order process the remaining wraps with later coordinates zero by increasing sum of earlier coordinates, using the square one step back along the last positive earlier coordinate. The parallel wrap is earlier and the transverse links are tree or processed. Next process links with a positive later coordinate by increasing sum of the later coordinates, using the last such coordinate for the backward square. Both transverse links are tree and the parallel link is earlier. Thus **one** spatial staple of each of the last $2V-2$ links is known. The tree has the same product Haar law for both conditional measures by vertex gauge invariance at $Y$ with temporal links integrated. In fact the independent vertex transformations act transitively on tree configurations and preserve Haar. The three handle links together cost at most $72\beta$ in KL by CT222.

Fix one of the remaining links, its prefix and the actual start and late rows $x,z$. In this context choose a fresh fair binary label $L$. For $L=+1$ take the conditional field with the late row pinned. For $L=-1$ use the field without the late pin, keeping the same $x$ and prefix. In both experiments retain the incident temporal links. Given the complement of the tested link, write the six unit quaternion staples $v_j$ with the orientations making the six half traces $v_j\cdot U$ at link value $U$. Let $v=v_1$ be the known one and $C=\beta\sum_j v_j$. The link output channel given $C$ in either experiment is
$$
       q_C(w)=e^{C\cdot w}/Z(C),\quad w\in S^3,\quad
       Z(C)=\int e^{C\cdot w}\,dw.                                 \tag{1}
$$
Here $dw$ is probability Haar. Thus $L\to C\to U$ is Markov within context. With $r(C)=E(L\mid C)$ there, average also over the real contexts and a uniform index among the $2V-2$ links and put
$$
     S=E r(C)^2,\qquad B=E[E(L\mid U)^2].
$$
All inner conditionals include their context. Given it, the link contribution to $B$ equals
$\tfrac12\int(f-g)^2/(f+g)$ for the normalized densities of CT222. It is between $J$ and $2J$ since $1\le(\sqrt f+\sqrt g)^2/(f+g)\le2$. In particular
$$
       (2-2/V)B\le Q_{1,u}/V
           \le 2(2+24\beta)(2-2/V)B+72\beta/V                     \tag{2}
$$
by [OL222 (1)](link222.md). A direction carried by a bounded number of links can evade this density.

## 2. Two explicit lower bounds for the information dissipated locally

There are positive absolute constants with
$$
 \boxed{\quad S-B\ \ge\ c\max\{(1+\beta)^{-1/2}e^{-5\beta}S,\ S^{81}\} .\quad}       \tag{3}
$$
Use independent conditional draws $C,C'$ in the **same** context. For their channel overlap $A(C,C')=\int\min(q_C,q_{C'})$,
$$
 S-B=E(r(C)-E[L\mid U])^2
   \ge \tfrac14 E\big[(r(C)-r(C'))^2 A(C,C')\big].                  \tag{4}
$$
Indeed average the risks for the two draws, bound both densities below by their minimum and minimize the sum of squares at each output. The expected squared difference alone is $2S$ by the fair label. This argument does not sample two coherent copies of the same completion.

For $a=|C|$ the density is comparable, with absolute constants, to
$(1+a)^{3/2}\exp[-a+C\cdot w]$. Integrate over angle $\phi$ from the maximum with density proportional to $\sin^2\phi$, using $1-\cos\phi\asymp\phi^2$ and restricting for the lower to $\phi\le(1+a)^{-1/2}$.

**Uniform overlap.** For any $C,C'$ there is a unit vector $w_0$ in a two-plane containing both with
$$
 \max\{|C|-C\cdot w_0,|C'|-C'\cdot w_0\}\le |C-C'|/2\le5\beta .
$$
To see this first minimize the maximum on the unit disk in this plane. The value is the maximum over $0\le t\le1$ of
$t|C|+(1-t)|C'|-|tC+(1-t)C'|$, by separating the convex set of pairs of costs from a strictly smaller lower quadrant. The triangle inequality bounds this by $2t(1-t)|C-C'|$. If a minimizer is interior, move on a ray having nonnegative inner products with both vectors to reach the circumference. The known staple cancels in the difference.

If both lengths exceed $2\beta$, thicken $w_0$ on the sphere by tangent coordinates of size $c/\beta$ in the plane and $c/\sqrt\beta$ in each of the two orthogonal directions, normalizing to unit length. The linear losses in the latter directions vanish. Both costs grow by at most a constant since lengths are at most $6\beta$. The measure is at least $c\beta^{-2}$ by the tangent chart. Including the density factors gives $A\ge c\beta^{-1/2}e^{-5\beta}$. If the smaller length is at most $2\beta$, use a cap of radius $1/\sqrt\beta$ at the other maximum. Its measure is at least $c\beta^{-3/2}$, the shorter cost at most $4\beta$ everywhere, and the longer bounded on the cap. This suffices as well.

**An averaged overlap without the cutoff exponent.** Put $D=6\beta-C\cdot v$. On a cap of radius $1/\sqrt\beta$ around $v$,
$$
 |C|-C\cdot w
   =\tfrac{\beta}{2}\sum_j |v_j-w|^2-(6\beta-|C|)
   \le 2D+6-(6\beta-|C|).
$$
Since $(1+a)^{3/2}e^{6\beta-a}\ge c\beta^{3/2}$ on $0\le a\le6\beta$, integration gives $A\ge c\exp[-2\max(D,D')]$. For the actual unconditioned field with face costs $W_j=\beta(1-v_j\cdot U)$ one has
$$
 D\le 2\sum_{j=2}^6 W_j+10 W_1,\qquad E e^{D/40}\le C_0 .
$$
Use squared chord triangle and Hölder with [PL220x (1)](critic220x-length.md), whose single-face exponent is $1/2$. The second estimate holds for the mixture averaged over contexts. Each label separately regenerates the actual field on averaging, since the ignored pin is then integrated out. This is essential and gives no uniform assertion at an arbitrarily chosen pinned context. The primed draw has the same marginal. For $S>0$ take $t=40\log(8C_0/S)$. On $\max(D,D')>t$ the contribution to the expected squared difference is at most $8C_0e^{-t/40}=S$. On the remainder insert $A\ge c e^{-2t}$ in (4). This proves (3), including $S=0$ trivially.

## 3. Replication and failure of an iteration

Given the context draw one output $U$ from the mixture, then draw two **independent** posterior labels given that output. Their product has mean $B$ after averaging. To draw a posterior label, repeatedly sample a fresh label and its conditional completion as above and accept with probability $q_C(U)/M_\beta$ where $M_\beta=C_1(1+\beta)^{3/2}$ bounds (1). The acceptance probability at a given $U$ is $(f(U)+g(U))/(2M_\beta)$. The averaged proposal count is exactly $M_\beta$ for each posterior draw after integrating against the output mixture. Reusing the same accepted label gives one identically. The mean of $n$ independent products has variance at most $1/n$. This excludes the possibly large cost of exact conditional completions and of evaluating (1). It need not resolve exponentially small signals cheaply.

The coefficient in (3) compares to the **unrevealed staples at the same lag**, not to an earlier value of $B$. The latter comparison would be an additional major estimate. Even independent noisy links supplied by one common bit can retain nearly all its information jointly. For a fair input bit and $n$ independent binary symmetric channels of fixed error $p<1/2$, each squared posterior ratio is $(1-2p)^2$, while majority error is at most $(2\sqrt{p(1-p)})^n$ by exponential Markov. The joint squared posterior tends to one by the mean-square optimality of that posterior. This is an obstruction to iterating single-link loss by counting links.

In time, take independent stationary signs per site with one-step ratio $\rho\in(0,1)$. With starting sign and late pin as in (2), use the two adjacent signs as input to the interior one-link conditional and retain the first as known. It is a strictly positive channel, so (4) gives strict linear loss. Nevertheless varying the ratio across independent coordinates with $\rho_k=e^{-1/(km)}$ leaves no common physical edge. To keep even the local noise uniform one can observe a hidden slow sign through the same fixed binary noise each time. Its observed return at nonzero time is $(1-2p)^2\rho_k^t$ regardless of this noise. The observed process alone need not be Markov. These controls concern proposed implications of channel loss, with no assertion that they are Wilson laws. The massless Gaussian test of the actual target remains [CT222 §5](cycle222.md).

**Decision.** Keep the same-prefix statistic but retire unqualified products of losses over links. In the space-first order one sufficient next estimate is a comparison of the mean staple score $S(u)$ with $B(u-h)$ for $h\asymp m$ giving a strictly contracting product with (3), uniformly for arbitrarily late lags at $\beta_m\asymp\log m$. A factor diverging with the volume or charging the same slow input at many links would defeat this step. The nonlinear term alone tends to zero relative to small signals. Neither (3) nor the scalar returns establish this comparison, unselected vacuum uniqueness or nontrivial total continuum matching.

[Checks](staple222.py) test the overlap geometry, posterior conditioning and independent-label calculation. The initial discrete check used probability masses in place of densities for rejection. The two-point Haar factor in the script restores the stated proposal count. Same-family working proof only.
