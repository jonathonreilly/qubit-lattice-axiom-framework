# BW159i. Common mass after deleting a time strip at each change of gluing

22 December 2026 UTC. OpenAI Codex. Working argument. Compare [SG159i](seam159i.md) for visible crossing links and [TC146](ten146.md) for visible nearest rows. Here we integrate whole strips in the time comparison of [145 (1)](sources145.md). A bound uniform over all strip widths comes from a positive kernel on pairs of rows and a six-variable integral.

## 1. Finite comparison

Use the ordinary Wilson transfer $R$ on the $s^3$ spatial torus divided by its top eigenvalue, and write $Z(t)=\operatorname{Tr}R^t$, $g(t)=\log Z(t)$. The two spatial half weights and vertex projection are included. Use $r=\lfloor s/B\rfloor\ge3$, $n=rB$, $v=2n-B$ and the lengths of 145. Given integer $1\le w\le B/2$, shorten the three common intervals to lengths
$$
                      l_1=B-w,\quad l_2=n-B-w,\quad l_3=n-w .
$$
Lengths count steps. Retain their first and last spatial rows $x_i,y_i$. Use a hidden strip of exactly $w$ steps to join $y_i$ to $x_{\sigma(i)}$ at each closing. The denominator has $\sigma=(12)(3)$, the numerator $(1)(23)$. Let $p_0,p_1$ be probability densities of the six rows in these two laws. The two normalizers in Perron units are $Z(n)^2,Z(B)Z(v)$. Write
$$
             M=\int\min(p_0,p_1),\qquad H=\int\sqrt{p_0p_1}.
$$
These are unchanged if all three common interiors are also observed, using the same conditional bridges. Likewise one can pass to gauge orbits. For every finite cutoff,
$$
 \boxed{\displaystyle
 \frac{g(n)+g(v)}2\ \le\ -\log H\ \le\ -\log M\
                       \le g(w)+90\big(g(w)-g(n)\big).}              \tag{1}
$$
Only the positivity and semigroup properties of the transfer in [WS158i §2](spectrum158i.md) are used. These include pointwise positivity of integer powers and operator positivity. Trace class at step one follows from [TM138](tails138.md) or the continuous kernel square expansion.

**Upper on affinity.** Keep just one row from each interval, in the same position in each law. In law zero rows 1 and 2 are on one circle and row 3 is independent. In law one rows 2 and 3 are on one circle and row 1 is independent. On a circle of length $a+b$, the two-row density is $R^a(x,y)R^b(x,y)/Z(a+b)$ relative to product row Haar. The operator with kernel $\sqrt{R^a(x,y)R^b(x,y)}$ has norm at most one. For two nonnegative test vectors apply Cauchy to the two integrals with kernels $R^a,R^b$, then use their norms. Absolute values reduce arbitrary vectors to these. The three-row affinity is a product of two such operators between unit vectors given by the square roots of the two single-row densities, divided by $\sqrt{Z(n)Z(v)}$. Integrating out observations increases affinity by conditional Cauchy. This proves the first inequality.

## 2. A common portion of the two densities

Let $D(x)=R^w(x,x)>0$, $d\nu(x)=D(x)\,dx$ with $dx$ row Haar, $Z=Z(w)$ and
$$
                   L_t(x,y)=R^t(x,y)/\sqrt{D(x)D(y)} .
$$
These kernels compose in $\nu$, whose mass is $Z$. Their operators are unitarily equivalent to $R^t$. For $t\ge w$ they are between zero and one, by positivity, $R^t\preceq R^w$ and the kernel Cauchy inequality. Kernel diagonal inequalities follow by approximating points with shrinking averages. All six-point unnormalized densities relative to $\nu^6$ are products of the $L$ kernels for the three interior and three closing steps, with the **same** two normalizers as before. Each vertex occurs twice.

Form the pointwise product
$$
                   B_0(x,y)=L_w(x,y)\prod_{i=1}^3 L_{l_i}(x,y).
$$
For either wiring its unnormalized density dominates
$\prod_{i,j=1}^3 B_0(x_i,y_j)$.
Every required factor occurs, even for a self closing and even at coincident lengths, and all extra factors are at most one. We will not integrate this product against independent **normalized** rows directly. That would lose the large multiplicity of slow levels.

Put $a=n/2$, an integer. For any center $z$ and nonnegative $f$,
$$
 \iint f(x) B_0(x,y) f(y)\,d\nu(x)d\nu(y)
                 \ge \left(\int f(x)L_a(x,z)^4\,d\nu(x)\right)^2.     \tag{2}
$$
Indeed $L_t$ is a Gram kernel with vector at $x$ given by $R^{t/2}(x,\cdot)/\sqrt{D(x)}$ in row second norm. At $z$ use the vector $R^{(2a-t)/2}(z,\cdot)/\sqrt{D(z)}$. Their inner product is $L_a(x,z)$ and the second vector has norm at most one since $2a-t\ge w$ for all four factors. Tensor the four representations and apply Cauchy. For odd powers one can define the vectors by the eigenfunction expansion, with squared norm given by the continuous diagonal sum. Alternatively start with the Gram space of the step-one kernel and apply nonnegative half powers to its vectors. No pointwise sign of a fractional power enters.

Insert the weight $\prod_{i=1}^3 f_z(x_i) f_z(y_i)$, $f_z(x)=L_a(x,z)^2$, and integrate $z$ in $\nu$. The inserted integral is at most one since a single factor integrates to $L_{2a}(x,x)\le1$. Let $m_z=\int f_z\,d\nu\le1$. With six independent variables of law $f_z\,d\nu/m_z$, the expectation of the nine factors of $B_0$ is at least the ninth power of the single pair expectation. Indeed condition on the three $x$ values and apply Jensen to the cube of the one-$y$ integral, then integrate the $x$ variables and use Jensen on the other cube. By (2), after restoring $m_z^6$ the lower bound is
$$
       m_z^{-12}\left(\int L_a(x,z)^6\,d\nu(x)\right)^{18}
             \ \ge\ \left(\int L_a(x,z)^6\,d\nu(x)\right)^{18}.
$$
Therefore the integral of the smaller unnormalized density is at least
$$
 Z\left(\frac1Z\iint L_a(x,z)^6\,d\nu(x)d\nu(z)\right)^{18}
                   \ge Z\left(\frac{Z(n)}Z\right)^{90}.              \tag{3}
$$
For the last step, $\iint L_a^2=Z(2a)=Z(n)$ while $\iint L_a\le Z$ by the operator norm on the constant function. Interpolate powers one and six by Hölder, $2=(4/5)1+(1/5)6$. Both normalizers are at most $Z^2$. Divide (3) by that upper to obtain the last inequality of (1).

A finite control is the completely static transfer on $q$ equiprobable labels. It has $Z(t)=q$. One wiring has labels 1 and 2 equal, the other 2 and 3 equal. Intersection requires all three equal, giving $H=M=1/q$ exactly although the pressure ratio is one. The same values follow as limits for the strictly positive family $(1-\delta)I+\delta\Pi$ as $\delta\downarrow0$, with $\Pi$ uniform averaging. It checks the coefficient of the term surviving at equal traces.

## 3. Estimates on the Wilson meshes

For $\beta\to\infty$, $\beta\ge s^{3+\epsilon}$, $s/B$ bounded, and $w/B$ bounded below by a fixed positive number,
$$
                -\log M,\ -\log H
                      =\tfrac32\log\beta+\log\log\beta+O(1)           \tag{4}
$$
for each of the two quantities. Indeed the Perron comparison of WS §2 applies with [BP159i (1)](bulk159i.md). The extra term $\kappa s^3 t/\beta$ adds exactly $\kappa s^3/\beta$ in the bracket for the log top. Use the two longer lengths $u=\lceil s(\log\beta)^4\rceil,2u$ with a smaller power margin. This gives WS (2) at all the indicated fixed aspects, and (1) yields (4). The growth in (4) occurs even though the signed pressure ratio stays bounded at fixed aspect. Neither enlargement of the buffer to $B/2$ nor the cancellation of the extensive correction removes it.

There is also a uniform estimate **without** $\beta\ge s^{3+\epsilon}$. With $w=B/2$ and every $\delta>0$, at large $\beta$,
$$
 \begin{aligned}
 -\log H\le-\log M &\le C_\delta\big(\log\beta+(s/B)^3+s^3\beta^{-1+\delta}\big),\\
 0\le \log A &\le C_\delta\big(1+(s/B)^3+s^3\beta^{-1+\delta}\big),\\
 0\le \log G &\le C_\delta\big(1+s^3\beta^{-1+\delta}\big).
 \end{aligned}                                                   \tag{5}
$$
Here $G$ is the **signed shape ratio** of 145. For details take $J=\log\beta$ and $b=\lfloor\beta^{1/3-e}\rfloor$ for $0<e<\min(1/12,\delta/4)$. By the sixteen corners in [AX158i §§2–4](extend158i.md), now using BP (1) and the common shift in pressure per site, $g_s(b)\le C s^3 J/b^3$ for $s\ge b$. Thus for $w\ge b$ use monotonicity in (1) and $\log A\le g_s(B)$. For $h=s/2\ge b$ use $\log G\le4g_s(h)$ by the spatial trace power bound of AX §4. For $h<b$ apply the fixed-aspect subtraction of [BR158i §2](ratios158i.md) with BP, including the bounded finite sides by the finite determinant formula.

For $w<b$ let $M_0=\lceil B J^3\rceil$. If $s\ge M_0$ use AX (6) with BP on its corners, again with a smaller power margin. This gives $g_s(w),g_s(B)\le C(s/B)^3$ by $I(t)\le C t^{-3}$ there. For $s<M_0$ apply WS §2 as above to $w,B,n,v$, with $s$ times a sufficiently large fixed log power in its Perron bracket. The resulting common term $\tfrac32 J+\log J$ cancels in $\log A$. The remaining terms are bounded by $C(1+(s/B)^3)$ by summing the nonzero frequencies with $\omega_s(p)\ge c|p|/s$ in least representatives. This proves (5) in the remaining cases with constants independent of the mesh.

At logarithmic running in the inverse spacing $m$, $s=mL$, $B$ of order $m\log L$, the last terms of (5) still diverge as the mesh is refined at fixed $L$. Integrating the strips has reduced the guaranteed loss of overlap from an area cost to $o(s^3)$ when $B,\beta\to\infty$ and $\log\beta=o(s^3)$. The signed uppers in (5) improve the coupling power but remain cubic in $s$ at fixed cutoff. Neither a relative second moment upper for direct switching nor the physical estimates of 145 (2) follow.
