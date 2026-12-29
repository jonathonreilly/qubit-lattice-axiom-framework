# GE272. An upper bound for the part of the scalar pressure lost under grid updates

29 December 2026 UTC. Same-family working argument from b5bad2dc, OpenAI GPT-6.3 Astra at max. Uses the Wilson normalization and finite-volume comparison of [FS270 §§1,4](probe270.md) and the reflection and conditional integration argument of [FZ271 §§1–3](match271.md). [Exact checks](match272.py). No mean expansion, choice of phase, independent verification or empirical input.

## 1. An estimate at the prescribed tilt

Use four-dimensional isotropic Wilson SU(2) on the ordinary periodic cube, probability Haar, $A=\sum_p\beta(1-\operatorname{Tr} U_p/2)$ with each positive face counted once. Take $m\to\infty$, $\beta\asymp\log m$, including the very sequence of [UV235 §1](outside235.md). Use
$$
 n=\lfloor m\rfloor,\quad u=n^{-2},\quad s=8\lceil n^5/8\rceil,\quad V=s^4,
 \quad L=\lfloor\beta^{1/24}\rfloor,\quad c=9/2.
$$
Write $P_x$ for the ordinary normalized law with weight $e^{-(1-x)A}$, $|x|\le u$. The pressure $C_n(1)$ in FS270 uses raw partitions with no extra Perron division. Any application to FS270 keeps its unselected stationary-time limit with both spatial halves, integrated temporal links and each spatial cylinder's own Perron divisor, then a spatial limit through sides divisible by eight at each cutoff. Put
$$
 b_h=\frac{3(3h+1)(h-1)^3}{2h^4}
     =c-12/h+9/h^2-3/(2h^4),\qquad
 w_u(x)=(u-|x|)_+/u^2 .
$$

Use FZ271's fine record $\mathcal F$ with $L$ in place of $k$. Retain the links outside the closed cells and those tangent to their boundaries. For $r=0,1,2,3$ take the coarser record $\mathcal G_r$ consisting of links tangent to planes at coordinates
$$
       (4j+r)L,\qquad 0\le j<\lfloor(s-1)/(4L)\rfloor
$$
in any of the four directions. Include the gap around the circle in each partition. Every record uses $O(V/L)$ links. Each $\mathcal G_r$ is a subset of $\mathcal F$. No link belongs to all four since only three coordinates are transverse to it and each can mark at most one $r$.

On $L^2(P_x)$ write $F,T_r$ for conditional expectations given $\mathcal F,\mathcal G_r$, and put
$$
 X=A-E_x A,\quad Y=FX,\quad D=\tfrac14\sum_{r=0}^3 T_r .
$$
An update redraws all links outside its record from their joint conditional law. Given the record these are independent cell interiors. $D$ is the positive self-adjoint contraction for a uniformly chosen update. Its time parameter counts configuration redraws. The physical transfer matrix is a separate operator. All operators and both centered variables use $x$.

For every such $x$ and $r$ we obtain
$$
 \frac{\|X-Y\|^2}V=\frac{b_L}{(1-x)^2}+o(L^{-1}),\qquad
 \frac{\|(1-T_r)Y\|^2}V=\frac{9+o(1)}{L}.                        \tag{1}
$$
In particular the whole contribution of the fine record from spectral ratios $\le1-\eta$ satisfies the upper
$$
 \boxed{\displaystyle
   \frac1V\|\mathbf1_{[0,1-\eta]}(D)Y\|^2
                 \le \frac{9+o(1)}{L\eta}\qquad(0<\eta<1).}        \tag{2}
$$
The errors in (1) and the numerator of (2) are uniform. This is an absolute estimate even when $\operatorname{Var}_x A/V$ diverges. The exact unit eigenspace is constant. For each $0<\eta<1$ define
$$
 H_\eta=\int_{-u}^u w_u(x)
       \frac{\|\mathbf1_{(1-\eta,1)}(D)X\|^2}{V}\,dx .
$$
Then
$$
 \begin{aligned}
 \frac{-2\log\operatorname{Aff}(P_u^{\mathcal F},P_{-u}^{\mathcal F})}{Vu^2}
 &= C_n(1)-b_L\,\frac{-\log(1-u^2)}{u^2}+o(L^{-1}) \\
 &= \int_{-u}^u w_u(x)\frac{\|Y\|^2}{V}\,dx+o(L^{-1}),\\
 0&\le \int_{-u}^u w_u(x)\frac{\|Y\|^2}{V}\,dx-H_\eta
                       \le\frac{9+o(1)}{L\eta}.                    \end{aligned}\tag{3}
$$
Thus $\eta=L^{-1/2}$ discards all but a vanishing interval below one at cost $O(L^{-1/2})$. At each finite volume the integrand of $H_\eta$ is measurable in the interpolation variable. For instance, conjugate all operators into product Haar second norm by the square root density. The density and each record marginal depend continuously on $x$ in supremum norm and are bounded away from zero at fixed volume, so the conjugated projections are norm continuous by the conditional integral formula. Approximate the indicator of the open interval increasingly by continuous functions.

There is a sharper reading of **the original** FZ271 (9). Write $Q(\mathcal R)=-2\log\operatorname{Aff}(P_u^{\mathcal R},P_{-u}^{\mathcal R})/(Vu^2)$, with affinity the integral of the geometric mean of the two densities, and let $\mathcal B$ be that original record at $k=\lfloor\beta^{1/200}\rfloor$. Then
$$
 \begin{aligned}
 Q(\mathcal B)-Q(\mathcal F)
        &=(b_L-b_k)\,\frac{-\log(1-u^2)}{u^2}+o(L^{-1}),\\
 Q(\mathcal F)-Q(\mathcal G_r)&=(9+o(1))/L .                       \end{aligned}\tag{3a}
$$
The first line keeps every term of $b_k$, even though the two grids need not be nested. Only the second line is a loss under direct restriction.

There is also a deterministic order estimate for every list $r_1,\ldots,r_j$, $j\ge1$, allowing repetitions. With $R=T_{r_j}\cdots T_{r_1}$,
$$
 0\le \frac{\|Y\|^2-\langle X,RX\rangle}{V}
           \le(18+o(1))j/L .                                        \tag{4}
$$
In particular the pressure excess persists to $o(1)$ through any $j=o(L)$ updates, even if every link is redrawn. The obstruction has to survive this test. No assertion that it is present follows.

## 2. A larger cell from centering the variance before comparison

We give the cell estimate because the powers in FZ271 (6) do not directly cover $L$. Use $h=k,L$ or $4L$, $\lambda=1-x$ and $J=\log(2\beta)$. On a regular cell of side $h$, condition on the boundary, and call its incident action $H$ as in FZ271. Call a boundary good if some filling has every closed-cell face action $\le KJ$, with a sufficiently large absolute $K$ fixed below. This is a closed condition. Uniformly for such boundaries and $|x|\le u$,
$$
      \operatorname{Var}_{\lambda}H
          = \frac{3(3h+1)(h-1)^3}{2\lambda^2}+o(h^4/L).             \tag{5}
$$
Here the weight is $e^{-\lambda H}$ and $H$ includes the original $\beta$.

Use an admissible filling to set a boundary frame. Take ordered coordinate paths on the bottom three-dimensional face, then vertical paths through the entire height. In the associated gauge all vertical links of that filling are identity, including on the sides. The horizontal links have angles $\le C h\sqrt{J/\beta}$. Indeed on the bottom commute the appended step past at most $3h$ other steps. At greater heights compare by at most $h$ more squares. Each exchange costs at most $C\sqrt{J/\beta}$ by the angle metric and $1-\cos t\ge 2t^2/\pi^2$ for $0\le t\le\pi$. Only the boundary frame is kept. This is a pointwise integral estimate.

Gauge fix the actual integral on interior columns by setting the first $h-1$ vertical links to identity, leaving the last one free. Conditional on the tree links, the other free links are Haar translated, and the tree integrations have mass one. In unit quaternion coordinates write the remaining links as $\exp(a/\sqrt\beta)$ with $a\in\mathbb R^3$ in the principal ball, also using scaled logarithms on the boundary. There are $d=3(3h+1)(h-1)^3$ free real coordinates by the count $3[4h(h-1)^3-(h-1)^4]$. Let $Q=\tfrac12\sum_{\rm incident}|(da)_p|^2$ where $(da)_p$ denotes the signed linear curl, including the fixed links. Its free linear part has full column rank. With zero boundary and zero curl the vertical strips give zero horizontal coordinates, then the top squares give zero last vertical coordinates by walking to the side.

For fixed large $K_1$ use the **union** of the two sublevel sets $H\le K_1 h^4J$ or $Q\le K_1 h^4J$. On this union all scaled coordinates have size $\le C h^3\sqrt J$. For $H$, the scaled angle costs on any set of distinct incident squares have sum of squares $\le C h^4J$. A free horizontal link at height below the top is controlled by its bottom link and a strip of length $\le h$, costing $O(h^{5/2}\sqrt J)$ by Cauchy. For a last vertical link walk in a fixed horizontal direction to the side in at most $h$ steps. Charge the top and penultimate horizontal links, and the top squares. The penultimate links use disjoint vertical strips along this walk, so the sum of their strip costs is at most $C h(h^4J)^{1/2}$. The bottom and top horizontal links together cost $O(h^2\sqrt J)$ and the last side vertical link is identity. If a horizontal link is already fixed use its boundary bound. This proves the claim. The same additive comparisons apply to $Q$ over its full Euclidean domain. Thus the union fits the charts eventually.

For a quaternion product $q_p$, $H_p=\beta |1-q_p|^2/2$. The Euclidean difference between $\sqrt\beta(q_p-1)$ and the imaginary linear curl is at most $C h^6 J/\sqrt\beta$ by Taylor's formula on the union. Summing squares of these errors, then taking a square root, gives
$$
 |\sqrt{2H}-\sqrt{2Q}|\le C h^8J/\sqrt\beta,\qquad
 |H-Q|\le C h^{10}J^{3/2}/\sqrt\beta .
$$
The first estimate uses $O(h^4)$ squares and the second uses the bound on the smaller norm. After removing its constant, the log Haar density costs $O(h^{10}J/\beta)$ by the factor $(\sin t/t)^2$ per link. The total pointwise error is $\delta=O(L^{-2}J^{3/2})=o(1/L)$.

For the actual integral, restricting each free link to within angle $\beta^{-1/2}$ of its value in the chosen filling bounds the normalizer below by $\exp(-C h^4J)$. The tree links of that filling have the required fixed values. The Haar ball mass is at least $c_0\beta^{-3/2}$ and each incident cost is $O(J)$ there. For the Gaussian integral on all free Euclidean coordinates $Q=q_*+\chi^2_d/(2\lambda)$ after orthogonal projection. The filling has $Q=O(h^4J)$ directly by the same product Taylor estimate with coordinates $O(h\sqrt J)$, so $q_*=\min Q\le C h^4J$. Choose $K_1$ after these constants. The actual and Gaussian normalized masses and moments through order two of their own energies outside the union are exponentially small in $h^4J$ by the normalizer lower and the chi-square exponential moment, respectively.

On the union the normalized restrictions differ by a density factor $1+O(\delta)$. Center both energies at the full Gaussian mean $\bar Q$. The Gaussian first absolute centered moment is $O(h^2)$ and the centered second moment is $O(h^4)$. Replacing $Q$ by $H$ costs at most $\delta$ pointwise. Thus the actual mean relative to $\bar Q$ is $O(\delta h^2)$ up to negligible tails and its second moment about $\bar Q$ differs from $d/(2\lambda^2)$ by $O(\delta h^4)$ up to those tails. Subtracting the squared mean proves (5). The error used here is $O(\delta h^4)=o(h^4/L)$ even at $h=k$. Comparing uncentered second moments by the same density bound would lose the required power at $h=4L$.

## 3. From the cells to the actual pressure

For any of the partitions, including the original FZ271 one, let $N$ count its bad regular cells. For $K$ sufficiently large, uniformly in $|x|\le u$,
$$
 E_x N\le V\beta^{-50},\qquad
 \log E_x e^{vN}\le V\beta^{-50}(e^v-1)\quad(v\ge0).              \tag{6}
$$
Mark a unit cube when some closed face costs more than $KJ$. Every bad cell contains a mark in its disjoint set of unit cubes. All cubes marked forces $A\ge KJV/4$. Restricting all links to angle $\beta^{-1/2}$ gives a raw normalizer $\ge e^{-C VJ}$, so the all-marked probability is $\le\beta^{-50V}$ by the choice of $K$. The even-torus two-plane reflection argument of FZ271 §2 applies unchanged. Maximizing the probability of a set of marks times $\beta^{50}$ per mark and minimizing disagreements among maximizers forces a constant pattern by reflected Cauchy. Expanding the product over marked cubes gives (6).

Conditioning on each grid separates all active interiors. A bad regular cell contributes at most $C\beta^2L^8$ to the conditional variance by its action range. In the coarse grids the last cyclic interval has length at most $8L$ and the number of cells involving one such interval is $O((s/L)^3)$. The same crude variance bound works on those rectangles. Their contribution per site is $O(\beta^2 L^5/s)=o(1/L)$. The fine record freezes its leftover entirely. The regular counts times $h^4/V$ equal $1+O(L/s)$ on each grid. Therefore (5)–(6) give
$$
 V^{-1}\|(1-P)X\|^2=b_h/\lambda^2+o(1/L),
 \quad (P,h)=(F,L)\ \text{or}\ (T_r,4L).
$$
Nested orthogonal projection and $b_{4L}-b_L=9/L+O(L^{-2})$ give (1).

For the first identity of (3) put $B=E_0[A\mid\mathcal F]$ and $D_t=\log E_0[e^{t A}\mid\mathcal F]-tB$. Integrate the conditional variance twice from zero to either $t=\pm u$. On every record
$$
 |D_t-V b_L[-\log(1-t)-t]|
     \le o(Vt^2/L)+C\beta^2L^8 t^2 N .
$$
The affinity on the fine record divided by the full affinity is $E_0\exp[(D_u+D_{-u})/2]$ by the two densities. The log effect of the random error is $o(Vu^2/L)$ by Jensen below and (6) above, since $\beta^2 L^8u^2=o(1)$. The full negative twice log affinity divided by $Vu^2$ equals the periodic second difference. Its difference from $C_n(1)$ is at most $96\beta/(su^2)=o(1/L)$ by FS270 §4. Also this periodic second difference equals $\int w_u(x)\|X\|^2\,dx/V$ by finite differentiation. Integrate (1) and use $\int w_u(x)/(1-x)^2\,dx=-\log(1-u^2)/u^2$.

For $\mathcal B$ the same calculation replaces $b_L$ by $b_k$ with error still $o(1/L)$ by (5), and the discarded fraction $O(k/s)$ is negligible. For $\mathcal G_r$ use $b_{4L}$ instead. The entire last-interval contribution to the conditional log transform after subtraction of its linear term is deterministically bounded by $CVt^2\beta^2 L^5/s$ by the same variance range bound as above, including at both signs. Thus the three estimates use the **same** full affinity and have errors $o(1/L)$. Subtraction gives (3a).

## 4. The loss on repeated updates

The average of the four squared errors in (1) equals $\langle Y,(1-D)Y\rangle$. Spectral projection gives (2). A fixed vector $f$ of $D$ has all four projection errors zero by the same identity for $\langle f,(1-D)f\rangle$. On this finite torus the Wilson density is strictly positive with bounded inverse relative to product Haar. A common measurable function of the four records in Wilson second norm is also one under product Haar. The Haar conditional expectations commute and their product retains the empty intersection only. Hence there is no centered unit eigenvector. Since $DF=FD=D$, the spectral projections on $(1-\eta,1)$ agree on $X$ and $Y$. This proves (3), including the case where there is spectral weight arbitrarily close to one as the cutoff changes.

For (4) put $y_0=Y$, $y_i=T_{r_i}y_{i-1}$, $e_i=y_{i-1}-y_i$ and $S=\sum_i\|(1-T_{r_i})Y\|^2$. Then
$$
 \begin{aligned}
 B_*&=\|Y\|^2-\langle Y,y_j\rangle
       =\sum_i\langle(1-T_{r_i})Y,e_i\rangle
       \le\sqrt{S(\|Y\|^2-\|y_j\|^2)},\\
 0&\le\|Y\|^2-\|y_j\|^2\le2B_*.
 \end{aligned}
$$
The first line uses the telescoping sum of squared projection losses. Thus $B_*\le2S$. The initial and final $F$ may be inserted around $R$ without changing it. Apply (1). This proof keeps the same initial vector even for overlapping records and a long sequence of updates.

## 5. A common slow signal despite empty intersection and small individual overlaps

Here is a bounded product comparison outside Wilson theory. Set $a=\lfloor n^{1/4}\rfloor$, $M=\lfloor V/a^2\rfloor$, $N=\lfloor V/(4L)\rfloor$. Use $V$ independent fair signs $Z_i$, four disjoint groups of $N$ independent fair signs $W_{r,i}$, and $M$ independent pairs of fair signs $U_i,V_i$ with correlations
$$
 \rho_i=1-\frac{1+i/(M+1)}{L^2},\qquad S_i=(U_i+V_i)/2 .
$$
Use independence between groups. Let $d$ be fixed and take
$$
 A_*=(c+d/\beta)V+\sqrt{b_L}\sum_i Z_i
          +\sqrt{(c-b_L)V/(4N)}\sum_{r,i}W_{r,i}
          +a\sum_i S_i .
$$
This is positive and bounded by $C V$ for large $n$ since the last two random terms per site are bounded by $O(1/L+1/a)$. Use the actual tilts $e^{xA_*}$. The fine record retains all $W$ and all pairs. Coarse record $r$ retains group $r$ and every $U_i$ for even $r$, every $V_i$ for odd $r$. The size of each record is $O(V/L)$. The four have empty common intersection and the law has full support.

At $x=0$ the fine conditional variance per site is $b_L$. Removing three $W$ groups costs $3(c-b_L)/4=9/L+O(L^{-2})$ more. For the pairs conditioned on one coordinate the extra cost is $a^2\sum_i(1-\rho_i^2)/(4V)=O(L^{-2})$. Throughout $|x|\le u$ the changes in these quantities are $O(ua)$ or smaller by the bounded single-factor likelihood ratios and minimization of mean square error. Thus (1) holds. Also $\operatorname{Var}_x A_*/V=c+1+o(1)$ uniformly there by independence and the same likelihood bounds. The full symmetric pressure difference converges to $c+1$ and the normalized fine affinity cost to one. Even on $|x|\le2/\beta$ the tilted mean per site equals
$$
 \frac c{1-x}+\frac{d/\beta}{(1-x)^2}+O(\beta^{-2}+a^{-1}).
$$
Indeed the bounded independent sign terms contribute $cx+O(x^3)$ by expansion of the hyperbolic tangent and the pairs contribute at most $1/a$. These are claims about the local tilted family.

In the centered single-pair span the sum direction has $D$ ratio $(1+\rho_i)/2$ at zero, by conditioning on either coordinate with equal probability. The ratios are distinct and the squared overlap with $X/\sqrt V$ in each such direction is $a^2(1+\rho_i)/(2V)=o(1)$. Their sum tends to one. At any $|x|\le u$, symmetry still gives equal means and variances for the two coordinates. With $p=(1+\rho_i)/2$, the tilted correlation is
$$
 \frac{p^2-(1-p)^2}{p^2+2p(1-p)\cosh(ax)+(1-p)^2}
$$
by the two-by-two table with entries proportional to $p e^{ax},1-p,1-p,p e^{-ax}$. The ratio of the centered sum is again half of one plus this correlation. It is $1-O(L^{-2})$ uniformly. The mass in this band survives the triangular integration. A bound on each overlap separately would miss it. This example asserts no local gauge realization.

For the independent physical-time control, tensor the measured system with a stationary fair sign of one-step ratio $e^{-b/m}$. The record misses the sign completely, while a raw unit in that direction retains squared fraction tending to $e^{-2bT}$ over $\lfloor Tm\rfloor$ steps. For $T>0$ the choices $b=1$ and $b=0$ respectively give a gapped extra factor and an additional vacuum. Taking independent signs $b=1/j$ for all $j\ge1$ gives a simple vacuum and zero edge on the finite-product completion by the orthogonal products of signs. A sign added with coefficient $\epsilon$ to independent unit noise has squared linear overlap $\epsilon^2/(1+\epsilon^2)$ in the normalized reading but supplies a unit after separate isolation and normalization.

## 6. Methods and decision

The projection estimate uses the telescoping Cauchy argument of Ryan O’Donnell and Ramgopal Venkateswaran, [The Quantum Union Bound made easy, v2, Theorem 1.3, Lemma 2.1 and proof, pp. 1–2](https://arxiv.org/pdf/2103.07827#page=2), following Jingliang Gao. Their proof charges the first unsuccessful measurement against the error on the original state. Section 4 works directly with real unnormalized vectors, preserving the signed inner product. The Wilson estimate required first is the **difference** of the nested conditional variances.

Following [the prior OpenAI and Alpöge readings](sources271.md), inspected these source steps.

* OpenAI, [Arithmetic tensor geometry, lines 2030–2148](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2148). The auxiliary wires constrain every pair in one system before the pointed limit. Repeating a probe charges its loss repeatedly. The modular theorem assumes a spectral flat. Here one fine record serves all four projections simultaneously and the loss is paid on every occurrence in (4).
* OpenAI, [Dedekind zeta application, lines 6120–6224](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6120-L6224). The pressure increment uses one sector across places, subtracts matched pressures before differentiation and retains the earlier sensor cost. Here the common subtraction is $b_L$ at the same interpolation law and the earlier cost survives as $9/L$.
* Levent Alpöge, [November outline, pp. 1, 4, items 8–10, 12, 14–16](https://alpo.ge/remark.pdf#page=4). Chaining lifts at square-root depth is accompanied by norm and divisibility costs. In the separate December work the [unofficial mirror of M62381, lines 107–183](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L107-L183) bounds individual shares by the total and uses $1/2-\delta$ to absorb logarithms. Here $L^{-2}J^{3/2}=o(L^{-1})$ is needed before steps are repeated. No archive comparison, formal replay, arithmetic theorem, divisibility or tensor height input.

Targeted searches on main and open PRs for Wilson block erasure pressure, conditional heat bath pressure, projection union bound scalar and cell variance vertical gauge returned no hits. Literature searches included Wilson weak-coupling specific heat, concavity and sequential projection losses. No concavity premise is used.

**Decision.** For the actual tuning bound $H_{L^{-1/2}}$ by $o(1)$, keeping the whole action spectral measure and the tilt integral. A sufficient alternative is $\int w_u(x)\langle Y,RY\rangle\,dx\le(1-\epsilon)\int w_u(x)\|Y\|^2\,dx$ for fixed $\epsilon>0$ through one prescribed list of $j=o(L)$ updates, since (4) would then give $\int w_u(x)\|Y\|^2\,dx/V=O(j/L)$. The example rules out obtaining this from the cell variances or empty common record alone. The pressure upper in FS270, the interacting total match, unselected vacuum simplicity and physical edge remain open.
