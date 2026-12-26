# FC204. A finite free end misses even the low-energy space

26 December 2026 UTC. OpenAI Codex. Working proof, no external check. The model is ordinary isotropic four-dimensional pure SU(2) Wilson theory, probability Haar, exponent $\beta\sum_p\operatorname{Tr}U_p/2$ up to a constant, $\beta>0$. No empirical or framework premise.

## 1. Statement in the physical transfer space

Let $s$ be the spatial period in each direction and $V=s^3$. Identify a link with a unit quaternion, so $x\cdot y=\operatorname{Tr}(xy^{-1})/2$. On a spatial row let $u>0$ be the unit vector proportional to $\exp(\beta\sum_{p\ {\rm spatial}}\operatorname{Tr}U_p/4)$. For a set $S$ of positive-direction links use the product convolution
$$
 C_S(x,y)=\prod_{e\in S} e^{\beta x_e\cdot y_e}/b,\qquad
 b=\int e^{\beta x_e\cdot y}\,dy ,
$$
where the division by $b$ is per link. Write $C$ for the full row convolution. The physical transfer, up to a positive scalar, is
$$
 T=M_u C M_u\big|_{\rm invariant},\quad
 \lambda=\|T\|,\quad R=T/\lambda,\quad
 m_i=\langle u,T^iu\rangle,\quad v_j=T^ju/\sqrt{m_{2j}}.
$$
Indeed the temporal links average a gauge transformation of the next row. On invariant inputs this integration disappears by change of variables. The two multipliers and $C$ commute with simultaneous spatial gauge transformations. Thus for the open integral $m_i$ we can use temporal gauge throughout, with full spatial weights on **every** row including both ends. On a circle keep the physical projection in the trace. The scalar choices cancel from normalized overlaps. $C$ is positive semidefinite by expansion of the exponential in inner products. The strictly positive continuous kernel before projection has a positive simple top eigenfunction, necessarily invariant by uniqueness. For example replacing a changing-sign real top eigenfunction by its modulus would strictly increase its Rayleigh quotient. Compactness gives the top and strict positivity gives positivity everywhere.

There is a numerical $A>1$ independent of $\beta,s,j$ such that for integers $j\ge0$, $s\ge A(j+2)$, with $b_* = 1+\beta+\log_+(1/\beta)$,
$$
 \boxed{\quad \langle v_j,Rv_j\rangle
 \le \langle v_j,v_{j+1}\rangle
 =\frac{m_{2j+1}}{\sqrt{m_{2j}m_{2j+2}}}
 \le \exp[-V\exp(-A^{j+1} b_*)].\quad}                                 \tag{1}
$$
The first inequality is $\|Tv_j\|\le\lambda$. In particular the squared projection of $v_j$ onto all of $-\log R\le E$ is at most $e^E$ times the last bound. This includes the vacuum. At fixed cutoff even $j\le c\log\log V$ for sufficiently small absolute $c>0$ gives an exponent $-V^{1-o(1)}$. At fixed $j$ the loss is exponential in volume. There is no claim at $j$ of order $\log V$.

## 2. How much information survives one convolution?

All densities below use product probability Haar. Suppose $p,q$ on $M\ge1$ links are mixtures of normalized densities proportional to $e^H$, where $H$ is a real polynomial of total degree at most four in quaternion coordinates, $|H|\le B=5\beta M$. Haar is allowed. If $\|p-q\|_1\ge e^{-D}$ with $D\ge0$, then
$$
 \|C_S(p-q)\|_1\ge \exp[-C_0(D+1+\beta M^2+\log_+(1/\beta))] .           \tag{2}
$$
Here and below the constants $C_i$ are absolute. In particular the cost multiplying $D$ is independent of the size of the set.

To prove this let $N$ be the least positive integer $\ge e^2 B$ with
$N\log(N/(eB))\ge D+2B+\log 4$.
Taylor polynomials through $N-1$ approximate each normalized density uniformly within $e^{2B}(eB/N)^N$, using the original normalizing integral. Hence for $h=p-q$ the orthogonal projection onto total harmonic degree $\le 4N$ has second norm at least $e^{-D}/2$, since $\|h\|_2\ge\|h\|_1$. A coordinate polynomial of degree $d$ uses only harmonics through degree $d$ by the homogeneous harmonic decomposition on each sphere.

For clarity the one-link scalar on degree $l$ is
$$
 \eta_l=\frac1b\sum_{k\ge0}
          \frac{(\beta/2)^{l+2k}}{k!(l+k+1)!}
 \ge e^{-\beta}\frac{(\beta/2)^l}{(l+1)!}.
$$
For a homogeneous harmonic $Y_l$ integrate $e^{t x\cdot G}Y_l(G)$ against a standard four-dimensional Gaussian. Completing the square gives $e^{t^2/2}t^lY_l(x)$ for $|x|=1$ by the harmonic mean-value property. Comparing series using $\mathbb E|G|^{2(l+k)}=2^{l+k}(l+k+1)!$ gives the formula. Thus on the indicated projection the eigenvalue is at least $\exp(-B)[1+2(4N+1)/\beta]^{-4N}$, using $(l+1)!\le(l+1)^l$. Positivity elsewhere and
$\langle h,C_Sh\rangle\le 2e^{2B}\|C_Sh\|_1$
prove (2) once the log cost is bounded.

Indeed $N\log(N/B)\le C_1(D+B+1+\log_+(1/B))$. At $N=\lceil e^2B\rceil$ this follows separately for $B\ge e^{-2}$ and smaller $B$. Otherwise use minimality at $N-1$, $\log((N-1)/B)\ge2$ and $N\le2(N-1)$. Also
$\log M=\log(N/B)+\log(MB/N)\le\log(N/B)+MB/N$.
Since $N/\beta=5MN/B$, the extra $N\log M$ in the cost is covered by the same bound plus $MB$. This proves (2).

## 3. Conditional separation even with arbitrary side data

Let $S_0$ consist of a link $e$ and the other links of the four spatial faces incident on it. Obtain $S_{i+1}$ by adjoining all links sharing a spatial face with $S_i$. These sets have at most $C_2(i+2)^3$ links. Use boxes large enough that all these neighborhoods through $S_{j+1}$ embed. On a cross section $S$ consider a tube with rows $0,\ldots,r$, with **no incoming or outgoing time bond**, all spatial faces meeting $S$ on each row, arbitrary fixed exterior spatial links and the time bonds $C_S$ between rows. Allow arbitrary probability mixtures of the resulting normalized row-zero laws. Exterior data may differ in the two laws being compared. Each such law satisfies the mixture hypothesis of (2) by conditioning the other rows. At most $4|S|$ spatial terms and $|S|$ forward bonds touch the row.

First, on $S_0$ the row with $r=0$ stays at distance at least $\beta e^{-10|S_0|\beta}/4$ in first norm from Haar. Write the incident spatial sum of half traces as $y_e\cdot H_e$, with $H_e$ the sum of the four oriented staples. Test by $y_e\cdot H_e/4$. Its Haar mean is zero. At fixed other links the numerator from integrating $y_e$ before division by four is at least $\beta |H_e|^2/4$, by pairing antipodes and using $t\sinh(\beta t)\ge\beta t^2$. The Haar integral of $|H_e|^2$ over the other links is four, since the distinct three-link paths have independent Haar products. Lower bound the other Boltzmann factors and upper bound the normalization by the respective range estimates. This gives the stated separation with the same sign for every exterior, hence for mixtures.

Next compare the row-zero laws on $S_{r+1}$ of lengths $r$ and $r+1$ bonds. Condition on its outer ring $S_{r+1}\setminus S_r$ in row zero. On $I=S_r$ the two conditional densities are normalized versions of
$$
               w(x) C_I p(x),\qquad w(x) C_I q(x).                    \tag{3}
$$
Here $w$ is the **same** spatial weight from faces touching $I$, now fully specified except for $x$. For $r=0$, $p$ is Haar and $q$ a zero-bond law on $S_0$. Otherwise $p,q$ are mixtures of the above tube laws on $I$ with $r-1,r$ bonds respectively. To see this, remove the bonds from $x$ to row one and keep all outer links fixed in the remaining rows. Every factor involving a remaining inner variable belongs to its tube. All other positive factors and the tube normalizers go into the mixing measure. They are independent of $x$. Reinserting the removed bonds gives precisely the convolution. This step does not assume independence of exterior variables in the original law.

For probabilities the map $p\mapsto wp/\int wp$ has first-norm Lipschitz constant at most $2\max w/\min w$ by subtracting the numerators and then the masses. Apply this to its inverse with $1/w$. Passing from uniform conditional separation to joint separation loses at most another factor two. Indeed the first-marginal-weighted average of conditional first distances is at most the joint distance plus the marginal distance by the triangle inequality. Thus (2)–(3), with $\max w/\min w\le e^{8\beta |I|}$, iterate. Starting with the Haar comparison at $D_{-1}\le C_3 b_*$, one may take
$$
 D_r=C_4\left(D_{r-1}+(r+2)^6 b_*\right),\qquad
 \|p_{r}-q_{r+1}\|_1\ge e^{-D_r}
$$
for any such pair on $S_{r+1}$. The recurrence gives $D_r\le C_5^{r+1}b_*$. A common tilt at the first row by a single pinned past row changes only the absolute constant, by the same inverse bound with ratio at most $e^{2\beta |S_{r+1}|}$.

## 4. From a star to the full transfer

Take the normalized open path measures defining $m_{2j}$ and $m_{2j+1}$. Keep the rows from zero through $j$, integrating all later ones. Reveal the common past through $j-1$, then all of row $j$ outside at least $c_0 V/(j+2)^3$ translated disjoint copies of $S_{j+1}$, then each copy in turn. Such a packing follows by placing bounding cubes on a grid. At each reveal of a copy, condition on identical values of all previous reveals. For each path law conditioning further on all exterior links of its future tube and unrevealed row exterior gives the tube of §3 with a common tilt from the past, absent for $j=0$. Averaging those further conditionings gives precisely the allowed mixtures. Hence each conditional first distance is at least $\delta=\exp(-C_6^{j+1} b_*)$, independently of all previous reveals.

The affinity $\int\sqrt{dP\,dQ}$ of the retained paths is at most $(1-\delta^2/8)^{c_0 V/(j+2)^3}$. Indeed $\|p-q\|_1^2\le8(1-\int\sqrt{pq})$ by Cauchy. Integrate conditional square roots from the last reveal back to the first. This bound concerns paths with the past included, which is important for its direction.

Let $F=(T^{j+1}u)/(T^ju)$ on the last retained row. The likelihood ratio of the longer to the shorter retained path is $F/\mathbb EF$, with expectation under the shorter one. In fact their last-row densities are $(T^ju)^2/m_{2j}$ and $(T^ju)(T^{j+1}u)/m_{2j+1}$, with identical past conditionals. Consequently
$$
 \langle v_j,v_{j+1}\rangle
 =\frac{\mathbb EF}{\sqrt{\mathbb EF^2}}
 \le\frac{\mathbb E\sqrt F}{\sqrt{\mathbb EF}},
$$
by Hölder on $F=(\sqrt F)^{2/3}(F^2)^{1/3}$. The right side is the path affinity just bounded. Absorb the packing factor into $A$ to obtain (1).

## 5. Scope and checks to request

* At $\beta=0$ convolution is projection onto constants and the bound would be false. At fixed $s$ taking $j\to\infty$ also returns the top. The order of limits in (1) matters.
* The strict separation is measured on the **gauge-invariant** vectors themselves. No relative gauge choice between two measured configurations appears in the final ratio. A failure to identify the two cap laws on full path space with the displayed endpoint ratio would invalidate the argument.
* This proves extensive strict log convexity of the open partition at every fixed even length in the displayed forward second difference. The physical log heat is a **periodic** difference. A lower on this open cost gives no lower on that periodic quantity. Check the exterior mixtures, the preservation of a uniform distance through (2) and the exponent in (1) before reuse.
