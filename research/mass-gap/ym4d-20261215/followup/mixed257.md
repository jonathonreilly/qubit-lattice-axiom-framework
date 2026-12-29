# MX257. A mixed ratio for ordinary contraction or seven slow windings

29 December 2026 UTC. Working proof continuing [SE257](seed257.md), [the two orientations](orientation141.md) and [CP142](period142.md). [Exact checks](mixed257.py). Both positive orientation averages enter. The test can succeed when the long-orientation purity is below $1/2$.

## 1. A linear bound from transverse Fourier positivity

Use the four-dimensional pure isotropic SU(2) Wilson model and ordinary Perron normalization of SE257, including the same coupling at every size. Take integers $k\ge12$, $t\ge4$, $M=kt$, $n=2M$ with $M\ge1024$ sufficiently large for [DP256](drift256.md). Set $d=1/256$, $z=d^{1/k}$. On the same $t\times n^3$ torus let $B_t,C_t$ be the raw averages of the eight electric twists using respectively the short axis and one fixed long axis $i$. On the cube $B_n=C_n$. Then
$$
       R=\frac{B_t+C_t/4}{B_n^{1/(2k)}}\le
          (5/4)^{1/(2k)}(2z)^{1-1/(2k)}
       \quad\Longrightarrow\quad \min(O,A)-1\le 8d.                   \tag{1}
$$
Here $O,A$ are the ordinary and all-positive magnetic-neutral heats at $M$ in SE257. Thus its dichotomy (2), including the separation by one twist and both large-volume conclusions, follows by SE257 §3, which needs no lower on $k$ given this conclusion.

Write $o=B_t/\lambda^t$, $c=C_t/\lambda^t$. Use short-time labels $F_b(q)=Z_b(q;t)$, $I=\{v:v_i=0\}$ on three bits. Put $X=F_0(q)$ for one electric singleton, $Y=F_b(0)$ for one magnetic singleton. Then
$$
                        X+Y\le o+c/4.                               \tag{2}
$$
Indeed $F_0(q)$ is positive definite in $q$ since its Fourier transform is a positive twist table. On $I$, $F_b(0)$ is also positive definite in $b$. Fix the two electric signs other than $e_i$ and average $e_i$. In the $i$-time reading this projects onto even parity in the short direction. The two varying magnetic bits in $I$ are incident to $i$, so Fourier transformation in them gives nonnegative traces of commuting projections. Averaging the frozen signs preserves this. For either function its deficit from the value at zero is subadditive, since $1-ab\le(1-a)+(1-b)$ for signs. By [CR142 (3)](critic142.md), for $b,q\in I$,
$$
 F_b(q)\ge F_0(q)+F_b(0)-o
          \ge o-|q|(o-X)-|b|(o-Y)
$$
with Hamming weights. Sum over all sixteen pairs. Each weight averages to one and the sum on the left equals $4c$ by [CP142 (3)](period142.md), proving (2).

Put $D=o+c/4$. Both $o,c$ dominate $B_n/\lambda^n$ by the short and crossed power sums. Thus $R\ge (5/4)^{1/(2k)}D^{1-1/(2k)}$. Hence $D\le2z$, so $o-1\le2z-1\le z$ and $\min(X,Y)\le z$. Power each list on the same spatial box to $M$. The neutral excess and one of the singleton sums are at most $d$ each. The two singleton upper bounds [SE257 (3)](seed257.md) prove (1). No count of retained levels is needed. At $k=12$ the threshold already exceeds the zero-coupling value $5/4$.

## 2. A bounded reading and the replication price

For even $t$, draw $r=2k$ independent marked circles at the smaller geometry, with short and long prior weights $1,1/4$ before Wilson weighting and uniform prior twists in that orientation. Return zero unless all labels are short. Then retain antipodes $(a_j,b_j)$, with joint density $\prod K(a_j,b_j)^2/B_t^r$ where $K=P_0T_0^{t/2}$ uses the short-time neutral projection. The projection can be split over both arcs by idempotence. Set
$$
 L_h=\prod_{j\bmod r}K(a_j,b_{j+h}),\qquad
 V=\frac{\sum_h L_h L_{h+1}}{\sum_h L_h^2}.
$$
Return $V$ on this event. It lies in $[0,1]$ by Cauchy. Average the integral over cyclic shifts of the list of $b$'s. This replaces $L_0^2 V$ by $\sum_h L_h L_{h+1}/r$. Every summand integrates to $\operatorname{Tr}K^{2r}=B_n$ by the single cycle. Consequently the unconditional mean is $R^{-r}$ and the sufficient lower threshold is $(4/5)(2z)^{1-2k}$. The log cost of all short labels per independent copy is $\log(1+C_t/(4B_t))$. The threshold decays exponentially with $k$. For additive accuracy $\epsilon$ outside probability $\zeta$, $\lceil\log(2/\zeta)/(2\epsilon^2)\rceil$ independent trials suffice by Hoeffding, assuming exact draws and marginalized kernels. Reusing fields changes the mean. Sampling gives no uniform inequality.

## 3. Different tests at the initial geometry

For $k=49$ take $y=.7$, $x^{2k}=(1-y^{2k})/(1+y^{2k})$, $x>0$, and the abstract six-bit table at times $pt$
$$
 W_p(e,b)=(1+x^p)^{3-|e|}(1-x^p)^{|e|} y^{p|b|}.
$$
Its short Fourier coefficients are single powers $(x^{|q|}y^{|b|})^p$. All orientations have nonnegative electric coefficients by the product formula. At $p=2k$ the six sign ratios coincide, giving cube symmetry. Now $o=1$, $c=(1+x)^2(1+y)^2/4$, so $R\le1.7225$ passes (1). But $C_{2t}/C_t^2<.27$. Conversely the constant table $1+(.89)^p$ passes [SE257 (1)](seed257.md) but gives $R>2$. These are algebraic controls, without a claim of Wilson realization. Adding a neutral sign with stride eigenvalue tending to one to the trivial table fails (1) at fixed $k$, even for vanishing stationary mass. For example take the sign with physical energy $2\pi/L$ at fixed physical stride and $L\to\infty$.

## 4. Returning from a seed at a different size

At fixed $\beta$ existence of a successful test, allowing any admissible size, is equivalent for (1), SE257 (1) and an ordinary or all-positive DP256 seed. Either seed gives **strict** success of both tests for each fixed admissible $k$ and all sufficiently large $t$. The two branches are mutually exclusive by SE257 §3. This does not classify Gibbs phases.

Indeed let $M'$ be the seed time. Apply DP256 §§2–3 with the same successful partition $F$ throughout, using the extension to $W^+$ proved in SE257 §3. From some $\tau_0\le C M'$ of the form $8j$ the excess at $\tau=2^a\tau_0$ and spatial side $7\tau/4$ is at most $2^{-2^a}/1600$. Given $\tau\le t<2\tau$, enlarge the three sides to $2kt$ by [CR141 (5)](critic141.md) at $x=\tau$, then increase time. This gives
$$
 0\le\log[F(t;(2kt)^3)/\lambda^t]
       \le ((16k-4)/3)^3\,2^{-2^a}/1600 .                          \tag{3}
$$
Both $B_t,C_t$ are at most $F(t;(2kt)^3)$ by deletion for the ordinary choice and termwise inclusion for $W^+$. Also $B_n\ge\lambda^n$ and $C_{2t}\ge\lambda^{2t}$ by CP142 (3) and monotonicity of the power sum towards $2k$. Thus $R$ is at most $5/4$ times the exponential of the right side of (3), while the long purity is at least the exponential of minus twice that side. The thresholds are separated from $5/4$ and one respectively. For fixed $k$ this costs only a fixed enlargement of $M'$ independent of coupling. This preserves bounded physical time but cannot turn a seed time diverging in physical units into a physical gap.

**Decision.** Test (1) and the elementary twist selector at the same cube on a common nontrivial tuning. The long-only test can lose to a magnetic block even when the mixed test succeeds. The interacting upper, matching and independent review remain open. Sources as in SE257, CP142 and [DT257](sources257d.md). No arithmetic or empirical premise.
