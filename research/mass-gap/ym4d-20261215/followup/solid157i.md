# SD157i. Deletion of complete growing cubes on the full low band

22 December 2026 UTC. OpenAI Codex. Working proof combining [RH157i](rim157i.md), [CF155i (1)](fold155i.md), [RC155i](replica155i.md), [HP155i §2](power155i.md), [EP155i (1)](endpoint155i.md) and the predictor of [HD155i §§2–3](delete155i.md). Here the conditional comparison releases a four-dimensional interior on **both** sides of the missing disk. Keeping the adjacent rows fixed would charge a mismatch of individual links.

## 1. Quantifiers

Use the stationary isotropic Wilson SU(2) cylinder at infinite time, periodic spatial side $s>300U$, $U=\lceil\beta^{1/3}\rceil$, $D=100U$, $R=\lceil8\beta^{1/4}\rceil$. Let $P$ be the normalized reversible row transition and $d(f)=\langle f,(1-P)f\rangle$. Choose $K\ge1$ centers on row zero, either with mutual maximum distance at least $8U$, or on a translated grid of pitch $128R$ with $128R\mid s$. A single center needs no divisibility. Delete every spatial link contained in each closed cube of integer radius $h$ about those centers. Retain only the other row links $S$.

For each fixed $0<p<4$ there are $c_0,c,C>0$ such that for large $\beta$, $1\le h\le c_0 R$, $x\ge1$ and **every** square-integrable row reading,
$$
 E\operatorname{Var}(f\mid S)
 \le C\exp(C[K\beta(h/R)^p+x])\,d(f)
            +C(e^{-cx}+K e^{-c\beta})\|f\|_2^2 .                   \tag{1}
$$
In particular, at inverse spacing $j$ with $\beta\to\infty$, $\liminf(\log j)/\beta>0$, for fixed finite $H\ge0$ and a sufficiently small fixed $\kappa>0$,
$$
 K(h/R)^p\le\kappa,\quad P\ge e^{-H/j}\ \text{on the band}
 \quad\Longrightarrow\quad
 \sup_{\text{band},\ \|f\|_2=1} E\operatorname{Var}(f\mid S)
                                     \le C e^{-c'\beta}.          \tag{2}
$$
Indeed choose $x$ a sufficiently small positive multiple of $\beta$, use $d(f)\le H/j$ and $K\le C R^p$. Take $\kappa\le c_0^p$. A prescribed **solid** hole of radius a small fixed multiple of $\beta^{1/4}$ is included. For fixed holes the count in [HX156i](halves156i.md) is larger and the placement there allows closer centers. This result is about the sizes, joint cost and exponential accuracy. Additional retained links can only improve prediction.

## 2. Joint action tails under one distant pin

Use the paths $A,B$ of RC, conditionally independent given $S$, and pin $A_D$ only. We claim
$$
 \Pr\left\{\beta\sum_i(H_{4h}^A(i)+H_{4h}^B(i))
       >C[K\beta(h/R)^p+x]\ \middle|\ A_D\right\}
                       \le C(e^{-cx}+K e^{-c\beta}).                 \tag{3}
$$
Here $H_n(i)$ sums the unscaled action on the four-cube of radius $n$ at center $i$. All fixed constants below may depend on $p$. No averaging of locations will be used.

Use radii $n_l=J^l Fh$, $l\ge0$. First choose the integer $J\ge10$ large in terms of the leading absolute constant in RH (1) so a fixed multiple of $J^{-4}$ is at most $J^{-p}/16$. Choose $\xi$ small there, then the fixed integer $F\ge100$ large so the two additional linear coefficients, after squaring with constants, fit the same allowance. Choose the allowed small action threshold small enough to absorb the quadratic error. Use a sufficiently small fixed $\zeta>0$ in HP (4) below. Choose $\gamma>0$ small and take the top $n_L$ to be the largest radius at most $\gamma R$. Decrease $c_0$ to ensure $n_L$ exists. Thus $\gamma/J<n_L/R\le\gamma$.

At each center RC (1) applies at $m=n_L$ for the **single** center, all missing links being singletons. For spacing $8U$ the cuts through $2U$ miss all other holes. On the grid the distances between centers are multiples of $128R$ in periodic maximum norm. For $n_L\le n<64R$ all radii in $(n,2n]$ except possibly the last $h+1$ near $128R$ are clear of the other holes. At $n\ge64R$ omitting the bands of width $2h+3$ around multiples of $128R$ still leaves a fixed positive fraction by interval counting. The central hole is strictly inside every cut. Thus the density constant is uniform. The RC parameter $(R/n_L)^3$ is bounded in terms of $J,\gamma$. By choosing $\gamma$ small, the unscaled actions at $n_L$ of both paths at all centers are below the required threshold outside probability $C K e^{-c\beta}$ under the pin. Indeed RC bounds the exponential moment with deterministic offset $C(n_L/R)^a$ for an absolute $a>0$, before fixing $\gamma$. This event guarantees smallness at all the inner radii.

At each radius $n=n_l\le n_L$, EP under the distant pin bounds $\beta H_n^A$ by $C(n^4+y)$ with tail $Ce^{-cy}$ also conditionally outside its $12R$ enlargement. The enlargements at distinct centers are separated. The exponential moment bounds at a small fixed argument multiply by successive conditioning. Thus, except with probability $C e^{-c(x+l)}$,
$$
                    \beta\sum_i H_n^A(i)\le C(K n^4+x+l).
$$
For $B$, condition on the whole $A$ and the exterior of the disjoint cubes, keeping $S$. The disk constraints respect each cube. With $\mathcal D_n(i)$ the excess above the minimum in RH, HP (3)–(4) gives
$$
 \beta\sum_i\mathcal D_n(i)\le \zeta\beta\sum_i H_n^B(i)
                   +C_\zeta[K(n^4+n^3\log\beta)+x+l]                \tag{4}
$$
with the same type of tail. Indeed the integrals on the disjoint interiors factor, using the $O(n^3)$ possible disk variables separately in each lower bound. Alternatively use the individual exponential tails for the positive excess after subtraction and multiply their moments. Only the proof of HP (4) is used, with no fixed-hole constant. Integrate the uniform bound and sum the exceptional probabilities in $l$.

For $l\ge1$ use RH (1) at $n=n_l$ with smaller radius $n/J$. There is just one hole in each such disk. Writing $T_l=\beta\sum_i H^B_{n_l}(i)$, squaring and using (4) gives
$$
 T_{l-1}\le \tfrac12 J^{-p} T_l
                       + C[K(n_l^4+n_l^3\log\beta)+x+l] .           \tag{5}
$$
The $e(A)$ and $e(A)^2$ contributions use the first-path bound. The order of choices above puts all terms proportional to $T_l$ inside the indicated coefficient. Uniformly for $1\le n\le R$,
$n^4+n^3\log\beta\le C_p\beta(n/R)^p$, by checking both endpoints for the second term. Iterate (5) using $T_L\le CK\beta$ and $n_L>\gamma R/J$. The factor $1/2$ sums the volume terms and geometric summation absorbs $x+l$. This proves (3), also when $L=0$ by enlarging the constant.

## 3. Change the disk through the surrounding four-cube

Put $B_*=K\beta(h/R)^p+x$, and call a path successful on $G$ if $\beta\sum_i H_{4h}(i)\le C_1 B_*$, using (3). For a given $S$ admitting a successful completion, choose fields $W_i$ on the $4h$ cubes, with the same retained disk links and $\beta\sum_i H_{4h}(W_i)\le 2 C_1 B_*$. Use the first success at this relaxed threshold in countable dense free coordinates, with a default when none exists. Continuity and the strict slack suffice. Define $c_S$ as the mean of $f$ keeping the retained links and using independent Haar caps of radius $\beta^{-1/2}$ at the deleted values of the $W_i$.

For every actual successful path choose $2h<r_i\le4h$ so
$$
 r_i[Y_{r_i}(W_i)+Y_{r_i}(A)]\le
                         C[H_{4h}(W_i)+H_{4h}^A(i)] .
$$
Such radii exist by averaging. The disk rim is retained, so CF (1) supplies fillings matching each actual outer surface and the entire trial disk within it, with total action $\le C B_*/\beta$. For each **fixed** vector of radii condition on $Z$, the outside and tangential surfaces of these four-cubes together with $S$. Given this information the missing row coordinates have a marginal integrating all other free links of the cubes. When the chosen comparison applies, the product cap law defining $c_S$ is dominated by
$$
               \exp(C[B_*+K(h^4+h^3\log\beta)])\le e^{C'B_*}
$$
times this marginal. To check the inequality, use the vertical forest of RC §2 fixing the disk and surface. If $k$ variables off the disk remain, the normalizer is at most $(C\beta^{-3/2})^k$ even integrating the missing links, by the triangular faces conditional on the entire disk. For every point in the proposed disk caps the integral over the other variables is at least $(c\beta^{-3/2})^k\exp(-C B_*-C K h^4)$ by caps at the forest-gauged fillings. There are $k=O(Kh^4)$ other variables and $O(Kh^3)$ deleted ones. This proves the domination including the disk cap normalization. Releasing the other variables is essential for this count.

For each fixed vector, $u_Z=E[f\mid Z]$ satisfies $|u_Z-c_S|^2\le e^{C B_*}\operatorname{Var}(f\mid Z)$ wherever the comparison applies. The deterministic domination is a statement about the fixed data whenever a successful path with these radii exists. The squared error integrated on paths using this vector is therefore at most $C e^{C B_*} E\operatorname{Var}(f\mid Z)$. Row $4h+1$ is known to $Z$, so the latter variance is at most $2(4h+1)d(f)$ by stationarity and the positive contraction. Sum over at most $(2h)^K$ vectors. Their log count and $\log(4h+1)$ fit $C B_*$, giving
$$
                      E[1_G|f-c_S|^2]\le C e^{C B_*}d(f).           \tag{6}
$$
There is no conditioning on the selected vector in the product integral.

## 4. No success flag

Put $q(S)=\Pr(G^c\mid S)$. For $W=1_{G^c}$ on $A$ or $W=q(S)$, (3) gives $E[W\mid A_D]\le C(e^{-cx}+K e^{-c\beta})$. For the second assertion use $B$ given $S$ under the pin on $A$ only. Comparing $f(A_0)$ to $f(A_D)$ bounds $E[W|f(A_0)|^2]$ by $4D d(f)+C(e^{-cx}+K e^{-c\beta})\|f\|_2^2$. Use $c_S$ if $q(S)\le1/2$ and zero otherwise. On the former records, $|c_S|^2\le4E[1_G(|f|^2+|f-c_S|^2)\mid S]$, and on the latter $1\le2q(S)$. The squared triangle inequality, (6) and these two weighted estimates give (1), absorbing $\log D$ in $C B_*$. One can start with bounded functions and pass by second-norm continuity. No invariance of $f$ or amplitude hypothesis is required.

These costs do not cover extensive deletion on a physical torus. The remaining row may carry all the slow information. In particular this comparison gives neither a physical heat upper nor a lower bound on a positive continuum energy.
