# OS204b. High exterior orders on many selected stars

26 December 2026 UTC. Same-lineage working estimate on the ordinary isotropic Wilson SU(2) law in [RJ204b §§1–3](jets204b.md), with its even tori, probability Haar, two spatial halves, integrated time links and true Perron normalization. We remove a part of the high-order remainder by absolute estimates. This includes terms with order $q=k$ and $k$ distinct selected stars. The number of independent exterior draws in a logarithm term matters.

## 1. Joint exponential bound at arbitrary positions

For any set $P$ of distinct faces of the torus at $r\ge0$,
$$
 E\exp\Big(\frac r6\sum_{p\in P}(1-\operatorname{Re}P_p)\Big)
       \le C^{|P|}.                                                    \tag{1}
$$
Here real part is the fundamental half trace. First suppose all faces contain one axis, taken as time with length $n$. Use the action with its additive constants. Halve the coupling on the prescribed faces, keeping both spatial halves unchanged. On seam $i$ the modified transfer $T_i$ satisfies $0\le T_i\le C^{d_i}T$ in operator order, where $d_i$ of the prescribed faces cross this seam. Indeed tensor [UT188i §1](uniform188i.md)'s spherical kernel comparison $L_{r/2}\le C L_r$ on those transverse links and use the common sandwich. Each transverse kernel respects simultaneous endpoint gauges on the two rows, so the usual gauge projection commutes and may be applied on each seam. The operators are positive trace class by the spherical expansion and bounded sandwich. Min-max and trace Hölder give
$$
 \left|\operatorname{Tr}\prod_{i=1}^n T_i\right|
 \le \prod_i (\operatorname{Tr}T_i^n)^{1/n}
 \le C^{\sum_i d_i}\operatorname{Tr}T^n .
$$
This proves (1) with $r/2$ in this case, even when the seams differ. Assign every face to one of the first three axes it contains. Ordinary Hölder on these three groups proves (1).

For a selected star $e$ let $u_e(z)$ be its summand in RJ204b's $U(z,Y)$, $r=r(x)$, $\Delta r=r(x+z)-r$. Fix $\rho=4/3$. With $v_e=u_e-E_\nu u_e$ we have for every set $D$ of distinct selected stars
$$
 E_\nu \exp\Big(c\sum_{e\in D}\sup_{|z|\le\rho}|v_e(z)|\Big)\le C^{|D|}. \tag{2}
$$
In fact $u_e-a_e\Delta r$ has real part bounded above by an absolute constant on a slightly larger disk of radius $\rho'<\pi/2$. Write $f(t)=e^{-t}\phi(t)$, so the bound follows by taking the log of $f(a_e\operatorname{Re}r(x+z))/f(a_e r)$, since $f(t)\asymp(1+t)^{-3/2}$ for $t\ge0$, $a_e\le6$ and $\operatorname{Re}r(x+z)\ge c_{\rho'} r-C_{\rho'}$. The analytic branch is justified in RJ204b §3. Schwarz as there bounds the full modulus on the smaller disk. Thus
$$
 \sup|u_e-6\Delta r|\le C[1+r(6-a_e)].
$$
On every full field, $6-a_e\le \sum_{p\ni e}(1-\operatorname{Re}P_p)$ by maximizing over the selected link. These six-face sets are disjoint. Apply (1) and then the single-star expectation bound to center, proving (2).

## 2. Cost of one term

For $q\ge2$ centering does not change $L_{t,k,q}$. Expand the logarithm using $\ell$ ordered nonempty factors of $E_\nu\exp(w\sum_e v_e)-1$. Index a term by a matrix $n_{ie}\ge0$ of total sum $q$, with $\ell$ rows, $d$ distinct active star columns $D$, and $b$ nonzero cells. Its contribution is
$$
 \frac{(-1)^{\ell-1}}\ell [z^k]
       \prod_{i=1}^{\ell} E_\nu\prod_{e\in D}
                          \frac{v_e(z)^{n_{ie}}}{n_{ie}!}.
$$
Use a common exterior in each row and independent ones between rows. Row sums of one give zero. By (2) each row of sum $j$ costs at most $C^j$, by the exponential series on its active columns. Cauchy bounds the term by $\rho^{-k} C^q$. For fixed $D,q,\ell,b$ there are at most $\binom{d\ell}b\binom{q-1}{b-1}$ matrices.

Put $M=M_t=Vt$. On the torus of star bases use periodic max distance. Set
$$
 S(D)=\min_{\mathcal F}\left((g-1)\log M+
     5\sum_{uv\in\mathcal F}\log(1+\operatorname{dist}(u,v))\right)
$$
over spanning forests on $D$ with $g$ components, allowing singletons. Then
$\sum_{|D|=d}e^{-S(D)}\le M C^d$.
Indeed enumerate plane rooted forests with $d$ vertices by attaching an extra root, at most $4^d$ shapes by the contour traversal. Sum over the $g$ root positions and then each child. The root factor gives $M^g M^{1-g}=M$. Each child costs a constant by summability of the fifth power in four dimensions. Dropping collisions and retaining all labellings bounds the maximizing weight from above.

After discarding the low orders of RJ204b, remove also all remaining terms with $q\ge2$ satisfying
$$
 S(D)+\log\binom{d\ell}b+q\log C_0
                      \le k\log(A\sqrt{\rho}),                         \tag{3}
$$
for a sufficiently large absolute $C_0$. Write $R_k'$ for what remains with the original signs and normalization. The new deletion costs
$$
 |R_k-R_k'|\le C B k^4\rho^{-k/2}.                                    \tag{4}
$$
Indeed use the bound on each term, absorb $2^q$ and the forest constants into $C_0^q$, then sum by $q,d,\ell,b\le k$ and divide by $VA^k$. This works for either pressure difference in RJ204b.

## 3. Scope

For $A=\log m/(2e X)$ at logarithmic running, $A\to\infty$ and $b(X)=4B/\sqrt m$ in RJ204b's notation. All orders through $k$, including $d=q=k$, satisfy (3) whenever the stars have at most $1+\lfloor k/\log M\rfloor$ nearest-neighbor components and $\min(d,\ell)\le c A$, for sufficiently small absolute $c$. Indeed $S\le k+5k\log2$ and $\binom{d\ell}b\le(e d\ell/b)^b\le(e\min(d,\ell))^k$, since $\max(d,\ell)\le b\le k$. Arbitrary placements qualify when $d\le cA$ at sufficiently large fixed cutoffs and then sufficiently large sides, since $k/\log M\gtrsim_{C_*}\sqrt m$. For $A=1$ (3) still removes growing orders, for example $d=q$ a sufficiently small fixed fraction of $k$, connected and $\ell=1$.

At each fixed cutoff with $b(X)\ge4B/m$, $B\sim C_*m\log L$ and $L\to\infty$, (4) adds at most $O_{m,\beta}(B^6\rho^{-(b(X)-1)/2})$ to the moving integral in RJ204b (6), exponentially small in $B/m$. Thus the same sufficient estimate may be tested on $R_k'$ for $0<\gamma<\min(4,3/C_*)$. The massless lower in RJ204b §5 still defeats that estimate on its stated diagonal using $A=\log m/(eX)$, since the extra cost before the prefactor is at most $C D X B^6\rho^{-(4B/m-1)/2}$ there and $\log L\sim(\log m)^2$.

The restriction on the number of rows cannot simply be dropped using (2). Take all $v_e=z\sigma$ for one common unbiased sign. For a given connected set of $d=q=k$ stars the signed sum over all rows equals $k![z^k]\log\cosh z$. For $k=2\bmod4$ this is positive and asymptotic to $2(k-1)!(2/\pi)^k$, by factoring out $1+4z^2/\pi^2$ and using analyticity of the remaining logarithm to radius $3\pi/2$. Even all signs combined exceed any fixed exponential. The example satisfies (2) and is not a Wilson identification.

**Comparison.** V. Féray, [Weighted dependency graphs, Definition 4.5 and Lemma 4.10](https://arxiv.org/pdf/1605.03836#page=14), assumes a multiset cumulant estimate with a maximum spanning-tree weight and uses the weighted graph to sum cumulants. Here the reciprocal distance weights count supports in a restricted sum. We prove no tree decay of Wilson cumulants. [Finite checks](outside204b.py) only. Retain both the many-row terms and the geometrically dispersed terms outside (3), with their signs. No interacting upper on the entire heat, nontrivial total match or physical gap follows.
