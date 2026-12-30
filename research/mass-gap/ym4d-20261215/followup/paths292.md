# LP292. Correcting long-path curvature and suppressing mixed interactions

30 December 2026 UTC. Working derivation on the true Wilson law. [Finite checks](paths292.py). Same-family reading only. No empirical premise.

## 1. Correction

Immediately after [WA115 (13)](area115.md#5-a-lower-for-many-long-products-together-with-a-small-graph) the curvature inference is reversed. For density $f$ relative to Riemannian volume the tensor is $\mathrm{Ric}-\nabla^2\log f$. A **lower** bound on $\nabla^2\log f$ gives an upper bound there. In particular the positive conditional variance term in (13) works against this curvature test. Withdraw the removal of arbitrarily many products with just $24\beta$ private links each in (10) and the long part of (14). This leaves the Wilson statement itself undecided. The cap argument of §2 uses the upper estimate it needs, while (11)–(12) use lower supports. Here is a replacement with the dependence on path lengths and multiplicity, plus an estimate directly at a physical wait.

## 2. The true row

Use [FT291 §1](finite291.md) at $\beta\ge2$, spatial period $s\ge4$, isotropic four-dimensional pure SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face. On invariant rows let $P$ be the stationary probability transform of $R=T/\|T\|$ with both spatial halves and time-link integrals. Its measure is $\Omega^2$ against Haar using the positive unit top. On raw rows keep the time-link integrals, giving the same predictions on invariants.

Read the links of a graph $D$ and products $V_i$ along a finite list of oriented paths in the present row $X$. In path $i$ mark $\ell_i$ occurrences of links outside $D$ appearing **exactly once in the whole list**, counting inverses. The remaining steps may repeat or be shared. Move paths with insufficient marks into $D$ by retaining their raw links. Write $F=\sigma(X_D,V)$.

Choose $r_i$ private links per remaining path with **no two selected links in any one face**, across all paths. Always possible with $r_i=\lfloor\ell_i/128\rfloor$, and one may use better choices. Assume $r_i\ge25\beta$ and set
$$
 q_i=e^{-r_i/(5\beta)},\qquad \delta_i=8q_i,\qquad
 B=\sum_i\delta_i^2/(1-\delta_i).
$$
Use true stationary orthogonal projections $E_F,E_D$ onto the readings and graph. For **every** invariant unit $u$ and $j\ge1$,
$$
 \boxed{\ \|(E_F-E_D)P^j u\|^2\le 1-e^{-B}.\ }                       \tag{1}
$$
For every $F$-measurable square integrable $f$ and next row $Y$,
$$
 E\operatorname{Var}(f\mid X_D)
 \le e^B E\operatorname{Var}(f\mid Y).                               \tag{2}
$$
Take $u=P^w u_0/\|P^w u_0\|$ for any wait $w$ and any centered invariant $u_0$ with nonzero denominator. If $Q=\|P^M u\|^2\ge1/2$, the **normalized** output at the physical interval $M$ has squared projection in (1) at most $2(1-e^{-B})$. On [UV235](outside235.md) with $M/m\to A>0$ this is $o(1)$ uniformly on any collection of sides $s\ge2M$ and lists with $\sum_i e^{-2 r_i/(5\beta)}=o(1)$. For example $r_i\ge 12\beta\log s$ eventually suffices since there are at most $3s^3$ paths. This includes normalized rare events. The projection onto $D$ can still be large.

## 3. Conditioning and square cost

The conflict graph of the marks has degree at most 18. Group marks within each path in blocks of 128, discarding incomplete blocks. Select independently one uniform link per block. Each conflict edge across two blocks is chosen with probability $p=128^{-2}$ and shares random variables with at most $d=2\cdot128\cdot18$ other conflict events. The elementary local lemma applies since $p\le x(1-x)^d$ at $x=1/(d+1)$ by $(1-x)^d\ge e^{-1}$. Indeed each event given avoidance of any other sublist has probability at most $x$ by induction on its size. First condition on avoidance of nonneighbors, leaving probability $p$, then pay at most $(1-x)^{-d}$ to avoid neighbors by the shorter conditionings. This also gives positivity of all avoidance probabilities by the chain rule.

Condition on all remaining raw links $W$ of the stationary path, including both neighboring rows and time links. This contains $Y,X_D$. The disintegration follows directly by writing the two transfers on either side of $X$, with their Perron ends. The two halves give the whole spatial action at $X$. Thus each selected link is independent of all other selected links at fixed $W$, with density proportional to $e^{h\cdot z}$ on unit quaternions, $|h|\le6\beta$. This holds also in the ordinary circle of WA115. The conditional law of $V$ relative to product Haar $H$ is
$$
 L_W=\prod_i (1+d_{i,W}(V_i)),\qquad
 \int d_{i,W}=0,\qquad \|d_{i,W}\|_\infty\le\delta_i .               \tag{3}
$$

As in [CR291 §2](critic291.md), the normalized degree-$a$ matrix mean at field length $z$ has norm $I_{a+1}(z)/I_1(z)$. Translations and inverses preserve this bound. For $j\ge1$ the ratio $b_j=I_{j+1}/I_j$ is the mean of $t$ under density proportional to $e^{zt}(1-t^2)^{j-1/2}$ on $[-1,1]$, by the power series and integration by parts. Thus $b'_j\ge0$ and integrating the derivative of $e^{zt}(1-t^2)^{j+1/2}$ gives
$$
 b_j^2+(2j+1)b_j/z\le1,\qquad
 b_j\le e^{-\operatorname{arsinh}((2j+1)/(2z))}\le e^{-1/(5\beta)}
$$
for $0<z\le6\beta$. Use $\operatorname{arsinh}(1/(4\beta))\ge1/(5\beta)$ and the zero-field limit. Independence gives norm at most $q_i^a$ for degree $a$ on the product even with the fixed intervening factors. The absolute Fourier inversion sum for nonconstant terms and the bound for two derivatives along any unit geodesic are each at most
$$
 \sum_{a\ge1}(a+1)^2 a^2 q_i^a\le8 q_i .
$$
Indeed a unit generator on the symmetric $a$-th power has norm at most $a$, and the ratio of successive summands is at most $9q_i<9/128$. This proves (3) and the second derivative estimate needed below.

For each $W$ we have
$$
 \int L_W^{-1}\,dH
 =\prod_i\left(1+\int d_{i,W}^2/(1+d_{i,W})\right)\le e^B.
$$
At fixed $X_D$ compare the $L_W$-mean of $f$ to its **one common Haar mean**. By Cauchy after centering at the $L_W$-mean their squared difference is at most $(e^B-1)\operatorname{Var}_{L_W} f$. Thus the variance of the conditional means given $X_D$ is bounded by the average of that expression. Total variance proves (2), first with $W$ on the right. For $E_D f=0$ we get $\|E[f\mid Y]\|^2\le(1-e^{-B})\|f\|^2$. Pair this with $(P^{j-1}u)(Y)$ to get (1). No independence is asserted after forgetting $W$.

## 4. Interactions of bounded order

Take fixed graphs and lists at each cutoff. Choices based on the unobserved pivots are not allowed. At fixed graph let $\bar L=E[L_W\mid X_D]$ as a function of $V$. In true row $L^2$ let $\mathcal A_k$ be the closed span of
$$
 a(X_D,V_I)/\bar L(X_D,V),\qquad |I|\le k                            \tag{4}
$$
over bounded measurable functions. **The common divisor matters.** For every input as in (1),
$$
 \boxed{\operatorname{dist}(E_F P^j u,\mathcal A_k)\le 2^{-k}e^{9B/2}.}  \tag{5}
$$
At fixed $W$ form $L(z)=\prod_i(1+z d_{i,W})$. Expanding about $1$ gives
$$
 \int |L(z)|^2/L(1)\,dH
 =\prod_i\left(1+|z-1|^2\int d_{i,W}^2/(1+d_{i,W})\right)
 \le e^{9B}\qquad (|z|=2).
$$
Cauchy's coefficient formula and a geometric sum in this single weighted Hilbert norm bound the tail of degrees above $k$ evaluated at $1$ by $2^{-k}e^{9B/2}$. For $F$-measurable $f\perp\mathcal A_k$ all Haar marginals of $f$ on at most $k$ products vanish at almost every graph by (4). At fixed cutoff densities and reciprocals are bounded. Thus the Haar pairing with each retained coefficient vanishes for almost all $W$. Cauchy bounds $|E[f\mid W]|$ by the tail norm times $(E[|f|^2\mid W])^{1/2}$. Integrate and pair as in (1). This permits arbitrary mixed dependence on $D$. At $k=\lceil7B+b\rceil$, $b\ge0$, the bound is at most $2^{-b}$.

## 5. Corrected boundary estimate

For the WA115 ordinary circle and graph conditions, use the above $r_i$ condition. The replacement for (10) is
$$
 \operatorname{Per}(E)\ge c_b\sqrt\beta\,\exp[-C_b(A+B)].             \tag{6}
$$
Here $b$ is the balance and $A$ is unchanged. At fixed $W$ the density in (3) is a product and its log Hessian is **at most** $\max_i\delta_i/(1-\delta_i)<1$ by the derivative estimate. Thus the weighted Ricci lower is at least one. WA115 §2 gives a uniform first-norm inequality on each component. Any two laws at a common graph have overlap at least $\kappa=\tfrac12 e^{-C B}$. The affinity of each pair of factors is at least $1-2\delta_i^2$ by the triangle inequality for square roots through Haar, affinities multiply, and squared affinity is at most twice the overlap by Cauchy. The absolute difference of any two component means of a smooth reading times $\kappa$ is bounded by the sum of their mean absolute deviations by integration against the common part. Averaging over two conditional copies of $W$ gives a first-norm inequality for the mixture with constant $C/\kappa$. On a smooth ramp the norm of the gradient in selected raw links is at least $\sqrt{\min r_i}$ times that on products by isometry and privacy. Passing to the regular indicator bounds the error of the best graph predictor by $C e^{CB}\operatorname{Per}(E)/\sqrt\beta$. Insert in WA115 (11) to get (6). With no long paths use (11) directly. The same reasoning works with the short products of (14) as fixed data, keeping its short-variable lower support. Count as short any path failing the new condition.

## 6. What the square cost can hide

Give a fair hidden sign $\sigma$ to $p$ products in a non-Wilson model. Given it, make all $\ell$ links per product independent with sphere tilt of length $6\beta$ toward $1$ except for the first per path, tilted toward $\sigma$. The scalar part of each product has conditional mean $\sigma d$ with $d=(I_2(6\beta)/I_1(6\beta))^\ell>0$. At fixed $\beta,\ell$ even if $\ell\ge3200\beta$, the sign is recovered with squared error in mean at most $4/(pd^2)$ by thresholding the average, by Chebyshev. That average has variance at least $d^2$ while its squared gradient in product coordinates is at most $1/p$. The log-density Hessian still has the WA115 lower bound. Distribute a rotation equally along each path by the prefix change in (13), paying at most $6\beta/\ell$ in the second derivative in each component, then mix, which adds positive score covariance. Neither (13) nor independence at fixed exterior implies the claimed curvature.

Include the latent sign in the state and give it reversible dynamics of ratio $e^{-a_m/m}$, resampling paths each step given the sign. At $M/m\to A>0$ the centered sign loses $1-e^{-2Aa_m+o(1)}$ in squared norm for bounded $a_m$, after every wait. This stays positive at $a_m=1$ and vanishes at $a_m=1/m$. Either sign can be approximated arbitrarily well by increasing $p$. The massless Bose control in [GA30](activation30.md#limits-and-discrimination) fails the physical heat test, while one extra slow sign changes log heat by at most $\log 2$.

Sourav Chatterjee, [Lemma 12.3 and proof, pp. 32–33](https://arxiv.org/pdf/2006.16229#page=32), conditions outside one long side, multiplies independent matrix means and uses Lemma 12.2 for a fixed representation in an infinite-volume Gibbs law. Here (3) uses the same independence with all representations at once on finite Wilson rows.

**Decision.** Use (1) for long paths at small $B$ and (5) otherwise. Test the graph and low interactions with the true common normalization. Arbitrary functions of short overlapping cycles are not eliminated. Uniform physical loss on this remainder, a total nontrivial continuum match and a unique vacuum remain open.
