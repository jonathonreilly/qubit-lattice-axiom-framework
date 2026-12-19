# WD78. Spatial range of prediction from a second Wilson plane

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof. Independent verification open.

Use [SY77](symbols77.md) and [LC77](local77.md) at fixed $0<\beta<\infty$. The law is any translation-invariant infinite isotropic Wilson SU(2) Gibbs probability on the four-dimensional lattice. We use [OpenAI's two-slab draft][two] (708), (721)–(723), (747), (1070)–(1074), [BX71](box71.md), [ZP72](profile72.md) and [PL75](plane75.md) as argued inputs. No assumption that $s=J(\infty)$ vanishes or is positive.

## 1. The two limits

Write $X=X_0$, with $X_i$ here denoting the entire spatial plane at time $i$. At time zero observe the outgoing spatial triple at each base independently with probability $p$. Write $O_p$ for the mask and readings and $C_p$ for the intersection over finite boxes of $O_p$ joined with the clean spatial exterior. For a spatial region $D$ set
$$
 \mathcal R(D,j)=\sigma(O_p|_D,B_j|_D).
$$
The second reading is the raw plane at time $j$, or its independent noisy version as in LC77 with noise parameter $\rho$. Denote the strip $[-R,R]\times\mathbb Z^2$ by $S_R$ and the cube $[-R,R]^3$ by $Q_R$, using integer sites. Any coordinate can be first. Use the unrestricted mask for the following result.

For almost every $0<p<1$, for **every** fixed $Z\in L^2(X,\text{mask})$, as $|j|\to\infty$,
$$
 \boxed{\begin{array}{ll}
 E(Z\mid\mathcal R(S_R,j))\ \longrightarrow\ E(Z\mid O_p)
    & R\to\infty,\quad R/|j|\to0,\\
 E(Z\mid\mathcal R(Q_R,j))\ \longrightarrow\ E(Z\mid C_p)
    & R/|j|\to\infty,\quad \rho\to0 .
 \end{array}}                                                     \tag{1}
$$
Convergence is in mean square. The first assertion allows the entire clean second strip, with no bound in the two transverse directions. Independent processing of that strip cannot increase its advantage. In the second, erasure, hidden Haar replacement and link heat are allowed. Neither assertion grants starting measurements beyond the prescribed region. One can disclose the full independent mask in both.

For every nonconstant relative-tail symbol in the sense $Z\in C_p$ with $E\operatorname{Var}(Z\mid O_p)>0$, this is a scale bound on optimal mean square error. For any fixed positive tolerance below that variance the least common cube radius attaining it is between $c|j|$ and $C|j|$ eventually, for constants depending on the symbol, tolerance, state and $p$, along every specified $\rho\to0$. Indeed failure on either side would supply a subsequence of ratios tending to zero or infinity, contradicting (1) and projection monotonicity. A bounded radius on the small side may first be enlarged to a growing sublinear one. Apply the same reasoning to indicator vectors and the maximum of the posterior probabilities for the classification error of a finite symbol. For a field of [LC77 (5)](local77.md) when $s>0$, even the one-site error with $O_p$ alone is strictly positive by the positive conditional entropy rate. Thus linear reach is necessary in **each** axis for these symbols and sufficient at fixed accuracy. No particular optimal multiplier is asserted.

## 2. A finite ordered sum and its two inequalities

In this section force a missing origin, let $W$ be the triple there and set
$$
 h(p)=H(W\mid O_p),\quad k(p)=H(W\mid C_p),\quad
 a_j(p)=H(W\mid O_p,X_j),\quad b_{D,j}(p)=H(W\mid\mathcal R(D,j)).
$$
Use negative divergence relative to probability Haar and average over the mask. Conditional densities of a missing triple are between $e^{-36\beta}$ and $e^{36\beta}$ by the finite Gibbs rule. All four functions are nonincreasing by nested priorities. Put $h_*=\int h$, the ordinary plane entropy per base, and integrate over $p\in[0,1]$ throughout. By (1072)–(1073) and the priority chain,
$$
 a_j\le k\le h\ \text{ a.e.},\qquad \int(h-k)=s,\quad
 \int(k-a_j)=d_j:=J(|j|)-s\to0.
$$
Also $b_{D,j}\ge a_j$ by enlargement and removal of independent noise.

For a finite rectangle $D$, $V=|D|$, let $h^0_{D-i}$ denote the entropy with only the starting observation in $D-i$. An exact identity is
$$
 V^{-1}I(X|_D; B_j|_D)=
    V^{-1}\sum_{i\in D}\int(h^0_{D-i}-b_{D-i,j}).                 \tag{2}
$$
Expand the two entropies of the clean starting rectangle, without and with the second reading, in increasing order of independent uniform priorities. Conditional on the priority $p$ at $i$, the earlier sites have just the omitted-site law translated to $i$. Priorities beyond their mask supply no extra field information. This proves (2) and the analogous two separate entropy formulas.

For any common reading region $E$ centered at the origin, count the sites $i$ with $i+E\subset D$. At such sites $b_{D-i,j}\le b_{E,j}$ and $h^0_{D-i}\ge h$. At the others the actual gain is nonnegative. Consequently, with $\theta$ the fraction counted,
$$
 \theta\int(h-b_{E,j})\le V^{-1}I(X|_D;B_j|_D).
                                                                    \tag{3}
$$
The integrand on the left can be **negative**. Conversely, when $E$ contains $D-i$ for every $i\in D$, the second entropy formula gives
$$
 \int b_{E,j}\le V^{-1}\{H(X|_D)-I(X|_D;B_j|_D)\}.                \tag{4}
$$
The two geometric inclusions have opposite directions. Neither inequality assumes monotonicity of a conditional mutual information in its conditioning list.

## 3. Narrow in one direction

Use the raw second plane. Write
$$
 m(w,j)=\lim_{M\to\infty}
   \frac{I(X|_D;X_j|_D)}{w M^2},\qquad D=[0,w)\times[0,M)^2 .
$$
Existence at fixed $w,j$ follows by tiling in the transverse directions separately for the two single and one joint entropies. With $\alpha=\log_2(3/2)$ and fixed $u\ge1$,
$$
       \limsup_{w\to\infty,\ |j|/w\to u}m(w,j)\le C_* s u^{-\alpha}.
                                                                    \tag{5}
$$
Here one must justify using [ZP72 (1)](profile72.md) with **infinite** transverse lengths. At fixed $w,j$ the excess of joint entropy per transverse area at finite $M$ above its limit is bounded by the corresponding excess for the closed four-box of dimensions $w,|j|,M,M$. In fact tile an enlarged transverse square by $M$-squares, use disjoint lists by assigning transverse bases on half-open intervals, and project total correlation from the full lists to the joint readings. In the two other axes keep both ends of the box and only internal links. The chosen triples project exactly. Replacing half-open transverse lists by closed boxes changes the entropy per area by at most $C_\beta(w+1)(|j|+1)/M$, including any links leaving the outermost sites. For the infinite-area limit there is no change.

The infinite-area closed-box entropy per area is at least
$$
                 h_4 w|j|+h_t w+h_x |j|-C_\beta .
$$
Indeed use the decreasing increments of closed boxes as in BX71 §2 first in time and then in $x$ on the limiting slope, with both transverse limits already taken. At time length zero the transverse entropy per area of the spatial face of width $w$ is at least $h_t w-O_\beta(1)$ by dropping the extra end and using subadditivity. On the time slope at zero $x$-length the remaining three-dimensional rate is $h_x$. The final slope is the bulk entropy $h_4$. Thus by BX71 (2), with $M$ a fixed large multiple $K$ of $|j|$, the excess divided by $w$ is at most $C_\beta/K+o_{u,K}(1)$. This follows also by keeping the two other surface terms, each $O_\beta(w|j|/M)$ per transverse area. Both single entropies have nonnegative excess, so the **upper** bound on the joint excess suffices to upper bound $m$ by the finite normalized information plus this error. The change at the rims of the two plane records costs $o(1)$ in these units. Apply ZP72 at fixed $K,u$ and then increase $K$. Its constant does not depend on the transverse proportions. This proves (5).

In (3) use first $E=[-R,R]\times[-n,n]^2$, $w>2R$. Send $M$ to infinity and then $n$ to infinity, with $w,j,R$ fixed. Increasing conditional projections and the bounded densities give
$$
            (1-2R/w)\int(h-b_{S_R,j})\le m(w,j).
$$
Take $R=\lfloor\epsilon |j|\rfloor$ and $w=4R+1$ with $0<\epsilon<1/4$. The negative part of $h-b_{S_R,j}$ is bounded by $h^0_{S_R}-h$, tending to zero in integral. We have proved
$$
 \limsup_{|j|\to\infty}\int |h-b_{S_R,j}|\le 2 C_*s(4\epsilon)^\alpha .
                                                                    \tag{6}
$$
For any growing $R=o(|j|)$, enlarge to each such strip at fixed $\epsilon$ before sending $\epsilon$ to zero. This bounds the positive part, while the preceding bound controls the negative part on the original strip. This order avoids any uniform convergence assumption at growing aspect. Data processing gives the same conclusion with a noisy second strip.

## 4. Large in all directions

Use $D=[0,R)^3$, $E=Q_R$, $j\ne0$. The two-slab strip estimate (747) at separation $2|j|$ gives
$$
 I(X|_D;X_{2j}|_D)\ge V(J(2|j|)+e_R)-C_\beta |j| R^2,
 \qquad e_R=V^{-1}H(X|_D)-h_*.
$$
The middle reading $B_j|_D$ retains this lower bound up to $C_\beta(|j|R^2+V\rho^2)$ by [PL75 (1)–(3)](plane75.md), using the **finite** information chain there. For disclosed erasures fill the holes independently to get the hidden channel first. Use $R\ge4$ and the small noise ranges of LC77. From (4), cancelling $e_R$, we obtain
$$
 0\le\int(b_{Q_R,j}-a_j)
       \le J(|j|)-J(2|j|)+C_\beta(|j|/R+\rho^2).
                                                                    \tag{7}
$$
In particular $\int |b_{Q_R,j}-k|\le 2d_j+C_\beta(|j|/R+\rho^2)$. With a clean second plane use (747) directly at $|j|\ge2$ to omit the difference of the $J$'s in (7).

## 5. From one entropy to all fixed targets

Monotonicity in $p$ turns the integral convergence into convergence at **every continuity point** of the limiting entropy by averaging to the right and left. Thus in the narrow case $b\to h$ and in the wide case $b\to k$, also $a_j\to k$ in the latter. Take the common full-measure set with (1072) and these continuity properties. It does not depend on the sequences of radii or noise levels.

For a single missing site in the narrow case the mean divergence from its posterior with the two strip readings to the one with just the starting strip is $h^0_{S_R}-b_{S_R,j}\to0$. The starting prediction tends to the one from $O_p$ by increasing projection. In the wide case the mean divergence from the full clean posterior given $(O_p,X_j)$ to the restricted posterior is $b_{Q_R,j}-a_j\to0$. Add independent noise coins to the full data to make the fields nested. The mean divergence from this same clean posterior to the one given $C_p$ is $k-a_j\to0$ by (1072). These comparisons give convergence in mean squared total variation by Pinsker and the triangle inequality.

For a fixed finite list of triples, first fix any pattern of observed and missing entries there. At $0<p<1$ every pattern has positive probability, so all the nonnegative single-site error bounds still vanish after such conditioning. Expand the joint conditional density of the missing tuple in a fixed order, adjoining each previous entry as observed. The mask with these finite additions has the law of the corresponding prescribed pattern on the list. The target field on the wide side changes to $C_p$ joined with just these previous entries by (1074). For the narrow side it is simply the enlarged $O_p$. All comparisons can thus be applied at each site, translating centered boxes by its fixed offset. Sandwich the translated regions by radii differing by a fixed constant to justify the same entropy limits. In the chain expansion the expected TV distance of the tuple is at most the sum of the expected kernel distances evaluated on the true preceding tuple. This follows by telescoping products with the first law on the prefix and the second on the suffix, and averaging the prefix under the first posterior. Hence this distance tends to zero, also in mean square since it is bounded by one. Observed entries eventually belong to both readings.

This proves (1) for bounded tests of finitely many entries and mask bits. Cylinder approximation and contraction prove it for every stated $Z$. In particular, merely increasing the number of readings in directions transverse to a thin common strip cannot repair the loss. This does not decide what an unlimited **single** plane can supply or rule out positive $s$.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
