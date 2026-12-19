## Repo search

Row 2050, Codex. Research text at `258824ea9`. The dedicated prior note
is absent. The lead's November 8 search covered main and PRs 10114, 10133,
10134 and 10141. I checked its soft-route hit on PR 10114 at `f76f6c649c`.
`MASS_GAP_LOCAL_BLOCK_ASTRA.md` 106–149 gives a lower bound on a stationary
one-step plaquette correlation. The digest predates the marked-current test.
A filename search on main and those PR refs, including PR 10144, found
no note named for that test. The registry search found no competing owner.
[Lead's search record](prior/repo-search-2026-11-08.md)

**CITED.** These are the closest local results.

| Row | What it supplies |
|---|---|
| [2005](gap-crux-after-bn-fable.md) | The orbit bridge and a recursion for powers of the transfer. |
| [2009](gap-gbn-astra62.md) | A round free-base bound from a worst-pair bridge estimate. |
| [2028](gap-gbn-core-astra62.md) | A worst-pair counterexample at one step and large coupling in the round metric. |
| [2033](gap-direction-1201-fable.md) | The metric recursion MET and the two budgets in Corollary PUR. |
| [2039](gap-drift-astra62.md) | The velocity identity (1), local test (5) and late-time factor (13). Its explicit Wilson current grows with the volume. |
| [2042](gap-drift-guide-astra62.md) | Lower tests for two weights. All nine guide pairs remain unresolved. |
| [1912](gap-irx-dobrushin-astra62.md), [check 1916](gap-irx-dobrushin-astra62-check-opus.md) | A bound on the earlier trace for period-compatible actions at strong coupling. |

The Lean tree fixes the transfer, centre projection and trace conventions.
See lines 547–555 and 584–589 of Transfer, 69–73 of Stage0, and 20–32 of
Purity. [Transfer](../lean/gapchain/GapChain/Transfer.lean) ·
[Stage0](../lean/gapchain/GapChain/Stage0.lean) ·
[Purity](../lean/gapchain/GapChain/Purity.lean)

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text,
give the vertex projection in GL8 and the conditional layer density in GL14.
The outline at `31a47c543775`, lines 2313–2335 and 2475–2503, gives both
in detail. Lines 31871–31882 distinguish polynomial clustering from a gap.
CA-I 2697–2712 lists “uniqueness of $\Omega$ and clustering” and a mass
gap among the clauses it leaves open. The locators are SA-index chunks 02
and 29, the obligations list, and the CA-I scope statement. The 4.12–4.19 index
concerns the RG construction. Credit Tadeusz Bałaban for the underlying RG
papers. The marked-current estimates below are derived directly.
[Outline, GL8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2313-L2335) ·
[Outline, GL14](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2475-L2503) ·
[CA-I, scope](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L2697-L2712)

## Choice of attack

The first case is the **bare** isotropic Wilson weight at $\beta=1/4$.
Use four time steps per transfer. Keep the vertex spins at each pin. At
fixed centre signs this gives local conditional laws on unit quaternions.
Theorem V and Corollary V1 of row 785 bound the single-site chord
response by one quarter of the change of the staple. At this coupling a
shared Wilson factor therefore costs at most $1/16$. That leaves a
contracting comparison on the pinned four-step slab.
Lemma DC in the same row bounds the effect of changing distant conditionals.
[Row 785](gap-vmf-lip.md) · [Check 790](gap-vmf-lip-check-opus.md)

The new step is to turn that comparison into a pointwise current on the
marked middle link. Resample the **pin score**, then transport each resampling
difference on one sphere. The response must cross three time layers to reach
the middle. Finally put back the centre signs, including the derivative of
their probabilities. The target includes the neutral projection on the cubes
used in row 2039 (13).

## Bare Wilson slab

**PROVED by hand, author only.** Take the unit round metric on each positive
spatial link of $(\mathbb Z/n\mathbb Z)^3$, with even $n\ge2048$. Take
$\beta=1/4,\ N=4,\ h=1$. Project onto vertex gauges and all eight spatial
centre translations. For the two-end bridge there are linear velocities
$J_{ji}:T_{x_i}S^3\to T_{w_j}S^3$ and a nonnegative array $H_{ji}$
independent of all fields such that

```math
 \|J_{ji}(x,z;w)\|\le H_{ji},\qquad
 \max\{\max_i\sum_jH_{ji},\ \max_j\sum_iH_{ji}\}<1/4.                 \tag{1}
```

The same array works with the pins reversed and for the one-end base.
Here the bridge law $b_{xz}$ conditions on both end orbits. For every
smooth invariant $f$ and marked tangent $\xi$, the velocity satisfies
$d_{x_i}(b_{xz}f)[\xi]=b_{xz}(\sum_j d_j f[J_{ji}\xi])$.
Bound (1) holds at every middle field. For the unit weight, row 2039 (5) has
$A=B=1/4$, and the base has $d_1\le1/4$. For the guide's plaquette
weight with $\eta=1$, take $A=B=\sqrt3/4,\ d_1\le\sqrt3/4$.
With vertex projection alone, the bounds hold on every rectangular
spatial torus of even periods at least four.

### The current from a resampled score

Identify $SU(2)$ with unit quaternions. Its Haar probability is the
round probability on $S^3$, since quaternion translations are isometries
and act transitively. Write $\delta_a s$ for the Lipschitz seminorm in
coordinate $a$, using Euclidean **chord** distance with all other
coordinates fixed. The current takes values in the **round** tangent space.

Use the shortest-arc construction of row 2039 (6) on one link, with
both arc ends drawn from its conditional law. Let $y$ have density
$p(y)=e^{F\cdot y}/Z(F)$ against Haar. For a chord-Lipschitz score $s$,
construct a field $V_s$ such that
$\operatorname{Cov}_p(f,s)=p(df[V_s])$. Let $h$ have Haar law, let
$\ell=\log h=\theta e$ be its shortest logarithm, and set
$h^t=\exp(t\ell)$. The antipode has measure zero. Put $a=yh^{-t}$
and $b=yh^{1-t}$. Define

```math
 V_s(y)=\frac12\int_0^1\!\!\int
     \frac{p(a)p(b)}{p(y)}(s(b)-s(a))\, y\ell\,dh\,dt .             \tag{2}
```

Indeed, write covariance as half the mean product of two differences
under independent $p$ draws. In Haar variables the endpoints are
$a,ah$, with density $p(a)p(ah)$. Integrate the derivative of $f$
on their shortest arc and change variables from $a$ to $y=ah^t$.
This gives (2), including its sign and factor.

Write $r=|F|$. The arc midpoint $m$ satisfies
$a+b=2\cos(\theta/2)m$ and $m\cdot y\ge\cos(\theta/2)$. Hence
$|a+b-y|^2\le1$. Thus $p(a)p(b)/p(y)\le e^r/Z(F)$.
The polar surface element is proportional to $\sin^2\theta\,d\theta$
times round area on the unit two-sphere of axes. It follows by taking
the metric in the coordinates $(\cos\theta,\sin\theta\,e)$.
In particular $E\theta=\pi/2$, by reflection. For any fixed unit
axis $v$, $E|v\cdot e|=1/2$, by integrating its uniform height
on $[-1,1]$. Test (2) in the unit direction $yv$, and use
$|s(b)-s(a)|\le2\delta s$. This proves

```math
 \|V_s\|_\infty\le K(r)\,\delta s,\qquad
 K(r)=\frac{\pi e^r}{4Z(F)}\le\frac{144}{41}<4\quad(0\le r\le3/2).
                                                                         \tag{3}
```

For the last bound, $Z(F)\ge1+r^2/8$ by the even exponential series
and $E y_1^2=1/4$ by symmetry. The derivative of
$e^r/(1+r^2/8)$ is positive since $8+r^2-2r>0$.
Also $\pi/4=\int_0^1(1+t^2)^{-1}dt<1$. To bound $e^{3/2}$, sum
terms of degrees zero through five. Majorize the tail starting at degree
six by its first term times $1/(1-3/14)$. This gives $e^{3/2}<9/2$.
The finite rational comparisons have a kernel certificate below.

Now let $\mu$ be a smooth positive law on a finite product of $D$
spheres. Let $P_a$ integrate coordinate $a$ in its conditional law.
Assume those laws have the preceding form. A symmetric nonnegative
matrix $C$, with zero diagonal and row sums at most $\alpha<1$,
bounds their chord responses. In detail, changing only $b$ changes
the conditional mean of any one-site chord-Lipschitz test by at most
$C_{ab}|\Delta y_b|$ times its seminorm. Use the random update
$P=D^{-1}\sum_a P_a$ and $R=(1-1/D)I+C/D$.
Row 785, Lemma DC (9)–(11), gives
$\delta(Ps)\le R^T\delta(s)$. Changing the test and its conditional
law in separate terms proves that inequality. The iterates $P^ks$ converge
uniformly to the constant $\mu(s)$. Their oscillation is at most
$2[1-(1-\alpha)/D]^k\sum_a\delta_a s$, and their mean is fixed.

Telescope $s-\mu(s)=\sum_{k\ge0}(I-P)P^ks$ against $f$.
The summand for $a$ is the conditional covariance of $f,P^ks$
at site $a$, averaged under $\mu$ and divided by $D$.
Apply (2) there and sum the fields. If the tilt at site $j$ has
$K(r)\le K_j$, this constructs a current $V_j[s]$ with

```math
 \operatorname{Cov}_\mu(f,s)=\mu\!\left(\sum_j d_j f[V_j[s]]\right),
 \qquad
 \|V_j[s]\|_\infty\le K_j[(I-C)^{-1}\delta(s)]_j.                    \tag{4}
```

Here $D^{-1}\sum_{k\ge0}(R^T)^k=(I-C)^{-1}$ by symmetry and the
geometric series. Each series of fields converges uniformly on a fixed
product, by the same bound. The construction is linear in the score.
For a test of a visible slice only, keep just the components on that
slice. Condition them on the visible field. Positive smooth densities
give this conditional integral at every field. Its pointwise envelope
is the one in (4).

### The slab with fixed centre signs

Write $S(Y)=\sum_p\operatorname{Re}(Y_p)$, one term per spatial square.
The omitted Wilson constants cancel in each probability. For a centre
translation, put a sign on the links crossing each selected coordinate
cut. A spatial plaquette has an even number of crossings. The one-step
kernel before projection has spatial factors $e^{\beta S/2}$ and hopping
factor $e^{\beta\sum_e x_e\cdot y_e}$. Both commute with simultaneous
vertex gauges and simultaneous centre translations. Integrating the
temporal links inserts the vertex projection, as in GL8 and the Lean
kernel cited above. A projection commuting with a transfer can be placed
at one end of any power, since its square equals itself.

The hopping kernel is positive semidefinite. In the exponential series
each power of the scalar product is the Gram kernel of a tensor power.
The series converges uniformly on each fixed finite product. The two
spatial factors multiply both sides of this positive operator by the
same positive function. Its commuting orthogonal projection stays
positive. The projected kernels are smooth and strictly positive
pointwise by their compact Haar integrals. These facts verify the
transfer assumptions of row 2039.

At fixed signs $c=(c_L,c_R)$, the reference measure is product Haar
on the interior links and one spin at each vertex of each pin.
Set $Y_0=g_L(c_Lx)$ and $Y_8=g_R(c_Rz)$,
where $(gX)_{ab}=g_aX_{ab}g_b^{-1}$.
The variables are these spins and the seven interior slices. Their
density is proportional to

```math
 \exp\left(\beta\sum_{t=1}^7 S(Y_t)+
             \beta\sum_{t=0}^7\sum_e Y_{t,e}\cdot Y_{t+1,e}\right).   \tag{5}
```

The middle is $W=Y_4$. Expanding the two four-step kernels gives (5)
by Haar integration. The spatial factors of the pins cancel. For a unit
tangent $\xi$ at end link $i=ab$, differentiation gives the score

```math
 s_i=\beta\,Y_{1,i}\cdot[g_{L,a}(c_{L,i}\xi)g_{L,b}^{-1}].
```

The derivative of an expectation is its covariance with this score.
It has magnitude at most $\beta$. Its chord seminorm is at most $\beta$
on each of $Y_{1,i},g_{L,a},g_{L,b}$, and zero elsewhere. Unit quaternion
multiplication and inversion preserve chord lengths.

Every one-site exponent in (5) is linear in its quaternion. Each shared
factor changes its staple vector by at most $\beta$ times the changed
neighbour's chord distance. This follows by removing the tested
quaternion from its trace and using the same isometries. Each variable
occurs at most once in a factor since the spatial periods are at least
four. Row 785, Corollary V1 (checked in row 790), therefore gives
$C_{ab}=1/16$ times the number of factors shared by distinct sites
$a,b$. Use zero on the diagonal. A spatial link meets four plaquettes
with three other links each. At $t=1,7$ it also sees one temporal
neighbour and two pin spins. At other times it sees two temporal neighbours.
A pin spin sees six incident hoppings, each with one other spin and one
spatial link. Thus $\alpha=15/16$ works. For a middle quaternion its
tilt has length at most $6\beta=3/2$. Freezing additional coordinates
deletes their columns and rows from this upper bound.

Let $B_{ai}=\beta$ on the three sites of score $i$, and zero otherwise.
Restrict $G=(I-C)^{-1}B$ to middle output links. By (4),
$(144/41)G_{ji}$ bounds the block velocity at fixed signs.
Its row sums use just nine site types, in order
$g_L,Y_1,Y_2,Y_3,Y_4,Y_5,Y_6,Y_7,g_R$.
Write $v=(I-C)^{-1}B{\bf1}$ in this order. Its defining equations are

```math
\begin{aligned}
10v_0-6v_1&=24, &4v_1-2v_0-v_2&=4,\\
4v_t-v_{t-1}-v_{t+1}&=0\quad(2\le t\le6),\\
4v_7-v_6-2v_8&=0, &10v_8-6v_7&=0 .
\end{aligned}                                                         \tag{6}
```

Indeed $B{\bf1}$ equals $6\beta$ at each left spin and $\beta$
on layer one. Multiply the equations by 16 and count the neighbours
just listed. The positive inverse is unique by the geometric series.
The numerator vector for denominator 31255 is

```math
 (140187,\ 108625,\ 29106,\ 7799,\ 2090,\ 561,\ 154,\ 55,\ 33).
```

Substitution in (6) gives $v_4=22/329$. All column sums of the
restricted $G$ have this value too. Indeed $(I-C)^{-1}{\bf1}_{Y_4}$
is constant on each of the nine types, by the same counts.
Multiplication by $B^T$ then gives a constant on end links.
There are equally many end and middle links. Summing all entries proves
the claimed equality, also on rectangular tori.

For the free base, keep $g_L,Y_1,\ldots,Y_4$. The last spatial action
has half weight. All its comparison entries are bounded by the
corresponding entries above. The source matrix stays the same.
Termwise comparison of the nonnegative matrix powers gives the same
$G_{ji}$ upper bound. Reversing time treats the other pin.

### Restoring both centre projections

Let $p_c(w)$ be the normalized middle density in (5), and $Z_c$ its
full partition function including the spin integrals. The true middle
density is $p=\sum_c a_c p_c$, where $a_c=Z_c/\sum_d Z_d$.
There are $8^2$ sign pairs. Their uniform prior cancels in this formula.
Fix a reference pair $*$. Put

```math
 \alpha=15/16,\qquad d=n/2-2,\qquad t_n=16\alpha^d .
```

For each middle link $j$, all sign pairs satisfy

```math
  \|\nabla_{w_j}\log(p_c/p_*)\|_\infty\le t_n,\qquad
  M^{-1}\le p_c/p_*\le M,\quad M=\exp(192 n^3\alpha^d).                \tag{7}
```

To prove the first bound, freeze $W=w$. In the log-density ratio the
middle spatial score cancels. In a unit direction $\zeta$ the remaining
derivative is the difference of the two conditional means of
$\beta (Y_{3,j}+Y_{5,j})\cdot\zeta$. Its total chord seminorm is
$2\beta$. We can move each cut before comparing the conditionals.
Two parallel cut assignments differ by the vertex signs on the strip
between them. Multiplying a link by the signs at both ends changes
exactly the two strip faces in its direction. Multiplying the pin
spins by these signs preserves their Haar law. This works separately
at each pin, also after fixing $W$.

For each active direction place its cut with crossing links based half
a period away from the base coordinate of $j$. Use these cuts for both
pairs. The changed factors touch only the crossing links at layers one
or seven and their two pin spins. Their base coordinates in the cut
direction lie at the cut or one lattice step past it. Assign every link
its base site and every spin its vertex site. Two variables in one factor
differ by at most one in each cyclic spatial coordinate. Thus every
comparison path from the test to a changed conditional has at least
$d$ steps. This remains true in the graph with $Y_4$ frozen.
Lemma DC of row 785 bounds the difference of the means by
$2(2\beta)\alpha^d/(1-\alpha)=t_n$. In that estimate only the tail
$\sum_{k\ge d}C^k$ can reach the changed conditionals, and each row
sum is at most $\alpha^k$ at power $k$.

Change the $3n^3$ middle links one at a time. Each spherical arc has
length at most $\pi<4$. The oscillation of the log ratio in (7) is
therefore at most $192n^3\alpha^d$. The normalized ratio has mean
one under $p_*$. Its log takes values on both sides of zero or vanishes
identically. This proves (7).

For even $n\ge2048$,

```math
 n^3(15/16)^{n/2-2}\le 2^{-30},\qquad M\le2 .                          \tag{8}
```

At $n=2048$ use $n^3=2^{33}$, $d=1022\ge16\cdot63$ and
$(15/16)^{16}<1/2$. The ratio of the left side at $n+2$ to its
value at $n$ is at most $(1+2/2048)^3(15/16)<1$.
The exponent in $M$ is at most $192/2^{30}<1/2$.
The power series gives $e^x\le(1-x)^{-1}$ for $0\le x<1$.
This proves the second bound. The finite comparisons are in the replay.

Differentiate a sign probability in the chosen unit end direction. With
$m_c=\mu_c(s_i)$ for the joint fixed-sign law, one has
$a'_c=a_c(m_c-\sum_d a_dm_d)$. In particular
$\sum_c a'_c=0$ and $\sum_c|a'_c|\le2\beta$. The terms with the
signs held fixed give the posterior average of their currents at $w$.
It has the block envelope $(144/41)G_{ji}$.

There is a second current. On the reference law use the score

```math
                        b(w)=\sum_c a'_c\,p_c(w)/p_*(w).
```

It has reference mean zero, and $p_*b=\sum_c a'_c p_c$ pointwise.
A spherical arc subtending angle $\theta\le\pi$ has chord at least
$2\theta/\pi$, by concavity of sine on $[0,\pi/2]$.
By (7), the chord seminorms of $b$ on middle links are at most
$(2\beta)(\pi/2)M t_n\le M t_n$. Its other seminorms are zero.
Use (4) on the reference joint law, then condition on $W=w$.
The row sums of the inverse are at most $1/(1-\alpha)=16$, so each
middle component has norm at most $4\cdot16 M t_n$. Multiply it by
$p_*/p\le M$ to express the integral against the true bridge.
The resulting block has norm at most $4096\alpha^d$, by $M\le2$.
It represents exactly the derivative of the sign probabilities.
Both parts are linear in the marked tangent. Adding them gives the
velocity identity of row 2039 (1), even for arbitrary smooth middle
tests. For the free base all sign sectors have the same partition
function for every $x$. Translating all integrated slices by the same
centre element gives this identity. The second current there is zero.

The array in (1) satisfies

```math
 H_{ji}=(144/41)G_{ji}+4096(15/16)^{n/2-2},\qquad
 \max\{\text{row sums},\text{column sums}\}
 \le\frac{144}{41}\frac{22}{329}+\frac{12288}{2^{30}}<\frac14 .        \tag{9}
```

Its first term is a sum of local walks. Each power of $C$ has the
range of that many graph steps. The second term covers the remote cuts.
For vertex gauges alone take only the first term. This proves the
rectangular assertion. For the centre projection on a rectangle with
spatial volume $V$ and shortest period $b$, the same proof applies
whenever $V(15/16)^{b/2-2}\le2^{-30}$.

### The marked test and the rate

Put $p_{ij}=4H_{ji}$ in the notation of row 2039 (5).
The sum over $j$ is at most one for every marked pin link $i$.
Use $L_{ij}=H_{ji}/4$, since $\|J_{ji}\|^2/p_{ij}\le H_{ji}/4$.
Set this term to zero at zero entries. The sum over end links is at
most $1/16$ at every middle field and every pair of pins. Thus both
expectations in (5) obey the same bound for **every** free-tail length
$m$. This also bounds every choice of local patches. The free-base
field satisfies the same pointwise inequality. In detail, apply
Cauchy–Schwarz with the $p_{ij}$ to each adjoint block sum. Then apply
Jensen to the average of the free-base field against the gradient of
the test. This gives $\Gamma Q_1 f\le(1/16)Q_1\Gamma f$.

For the second weight use
$u_i=(1+\beta\sum_{p\ni i}(1-\operatorname{Re}Y_p))^{-1}$.
There are four such plaquettes and each defect belongs to $[0,2]$.
Hence $1/3\le u_i\le1$. In both tests the end weight is at most one
and $1\le3u_j(w)$. This gives $A^2=B^2=d_1^2=3/16$ as admissible
upper bounds. If equivariant velocities are desired, average the
transported field over the independent pin, other-pin and middle actions
as in row 2039 §1. These are linkwise isometries. They preserve (9) and
the velocity identity on invariant tests.

**CITED implication, row 2039 (3), (12), (13), unchecked mid-chain.**
In the unit weight $q=2-\sqrt3,\ q_+=2+\sqrt3$. In the plaquette
weight $q=1/\sqrt3,\ q_+=\sqrt3$. Both free bases lie below $q_+$.
The unit weight therefore gives, per original lattice time,

```math
 |\operatorname{Cov}_{\rm cyl}(F(X_0),G(X_t))|
 \le (2-\sqrt3)^{|t|/4}
       \sqrt{\operatorname{Var}F\,\operatorname{Var}G}.               \tag{10}
```

Take neutral slice tests. The vertex-only version gives (10) for all
vertex-invariant tests on the stated rectangles, including their neutral
tests. The same bound passes to the spatial limits of
cylinders in the order stated in row 2039. On the cube let $s_n(a)$
sum the $a$-th powers of excited neutral eigenvalue ratios with
multiplicity. For integers $u>u_0\ge2$ the late-time factor is

```math
                   s_n(u)\le(2-\sqrt3)^{(u-u_0)/4}s_n(u_0).           \tag{11}
```

### Fitting the neutral trace budget at this coupling

**CITED and applied.** Row 1912 (17), (19), checked in row 1916, already
gives the early trace estimate for period-compatible bare Wilson actions.
Here is its application to (11). Let $T$ have the same Wilson additive
constants at every time period. Closing its kernel with a centre
translation inserts that twist at the time cut. Integrating the closing
slice gives the twisted trace. For powers $a\ge2$, one may split the
power into two Hilbert–Schmidt factors and integrate their two kernels
to obtain this trace identity. Averaging over the eight twists therefore
gives $Z_0^{\rm av}(a)=\lambda_0^a(1+s_n(a))$. At fixed $n$ the
excited ratios are below one and their squares are summable, by row 2039
§6. Dominated convergence gives $p_n=\lim_{t\to\infty}t^{-1} \log Z_0^{\rm av}(t)=\log\lambda_0$.

For clarity, the compatibility hypotheses in check 1916 hold here.
All polymer terms vanish. Every plaquette lifts from the same local
action, including its additive constant. Translating the time cut and
multiplying every intermediate spatial slice by the centre translation
moves the twist back. On each plaquette away from the two cut positions
the signs cancel. This is Haar preserving and works for every multiple
$\theta\beta$, $0\le\theta\le1$.

Use the row 1912 square of eight by eight spatial vertices and distance
weight $s=3/2$. Its two plane periods must be at least ten, and the
other two at least six. They meet these bounds for $n\ge2048,\ a\ge48$.
With zero remainder, its (17) has $\rho_s=\omega=0,\ K(0)=1/4$ and
$s\theta\beta/4\le 3/32<11/100$. Thus $\tau=1$, and its comparison
constant is at most $83/85$, uniformly in $\theta$. In its (19)
take one spatial plane, $g=1,\ n_-\ge1$. The chord diameter $D$ of
the block is at most $2048$. There are at most eight incident links
per vertex, each with weight at most $17/10$ and diameter two.
Since $\log(3/2)\ge1/3$ by integration, the constant in (19) is at
most $2^{22}$. Its exponential factor is $2^{-1/16}$, since
$(3/2)^2>2$. With these choices, (19) gives

```math
           \log(1+s_n(a))\le 2^{22}n^3a\,2^{-a/16}.                   \tag{12}
```

In particular let $1024\mid n,\ n\ge2^{21}$, $u=n/512$, and
$a=u_0=2\lfloor n/2048\rfloor$. Then $a\ge2048$, $n\le2048a$,
and $u-a\ge a$. The right side of (12) is at most
$2^{55}a^4\,2^{-a/16}\le 2^{-29}$. Indeed its log derivative in $a$
is $4/a-(\log2)/16<0$, using $\log2\ge1/2$, and the endpoint is
in the certificate. The exponential series gives $s_n(a)\le1$.
Equation (11), with $2-\sqrt3<1/2$ and $(u-a)/4\ge3$, now gives
$s_n(u)\le1/8<1/6$. Hence the bare cubes satisfy row 2039 (13),
including its passing bound $\mathrm{purity}(u)\ge36/49\ge457/625$.
The earlier trace here comes from row 1912. Its applicability to the
calibrated effective actions is a separate open assumption in check 1916.

## Verification and summary

**PROVED by exact arithmetic.** From the lane folder run
`sh ym4d-driftv/replay.sh`. The replay passed on Lean 4.36.0,
commit `611c117b`, with one thread. Both files import Init only.
All six new arithmetic declarations use `decide +kernel`. The layer
profile reports `propext` alone. The other five report `propext`,
`Classical.choice` and `Quot.sound`. The replay also checks the six
declarations in row 1912's strip certificate. They report no axioms.
The trusted computation is Lean's kernel reduction of these closed
integer and rational statements. No compiled evaluator or sampling
enters the proof. The current identities and measure estimates are
written proofs. [Certificate](../ym4d-driftv/MarkedVelocity.lean) ·
[Replay](../ym4d-driftv/replay.sh)

**PROVED.** Resampling the pin score gives a marked current on the middle
slice of (5). The centre-probability derivative is a
second, explicitly bounded current. Together they give row 2039 (5)
at every patch for the bare four-step slab. All inequalities also hold
for $0<\beta\le1/4$ since the staple, comparison matrix, score and
weight ratios obey the same upper bounds throughout. The result is an author proof.
The analytic construction and its use of row 2039 await cross-provider
checking under rule 12(b).

**ARGUED.** The single-site comparison loses information at the guide
couplings. At $51/50$, the twelve terms from spatial neighbours alone
give row sum $12(51/50)/4>1$ in this particular majorant. This leaves
the actual marked response undetermined.

**GUESSED.** Averaging a block that includes the pin spins could lower
that comparison cost. The present proof supplies no bound for such
a block at $51/50$. All nine guide pairs and the calibrated drift
remain open.

RESULT: PROVED the marked bridge velocity bound for the bare Wilson slab at $\beta=1/4,\ N=4$, including both guide weights and the neutral centre projection on even cubes of side at least 2048. The unit weight gives the late-time factor $(2-\sqrt3)^{(u-u_0)/4}$. With row 1912's early trace, (13) passes for $1024\mid n,\ n\ge2^{21}$ at this fixed coupling. The calibrated case remains open. Research text only.
