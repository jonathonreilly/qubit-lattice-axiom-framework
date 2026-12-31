# TC310. Two cuts of one pair of Wilson rectangles test the unselected invariant part

31 December 2026 UTC. Working implication on [CV309](collision309.md), [VP263 §3](vac263.md), [VI263 §3](vac263extra.md), [VM263 §§2–4](median263.md) and [VG264 §§1–4](vacuum264.md), with all their geometric, conditional Gibbs (DLR), pressure and limit inputs. Same-family argument with [exact algebra and controls](twocut310.py). No empirical premise, independent review or formal verification.

## 1. Two readings

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face and a common $0<\beta<\infty$ at all compared volumes per cutoff. Use both spatial half actions, integrated temporal links and the actual Perron divisor on every cylinder. At a sufficiently large dyadic $n$ write $\mathcal W$ for the unnormalized periodic partition, with lengths in lattice steps. Put
$$
 W=\mathcal W(n/2,n,n,n),\quad I=\mathcal W(n,n,n,n),\quad
 J=\mathcal W(n/2,2n,n,n),\quad
 \alpha=I/W^2,\quad \rho=J/W^2.
$$
A sufficient test is
$$
                (12\alpha-\rho)/11\ge 1/2+\epsilon .             \tag{1}
$$
For fixed $\epsilon>0$ this gives, for every stationary Wilson Gibbs law, joint invariant projection $\Pi$ and raw square-integrable reading $f$ on a dyadic even $\ell$-cube with $\ell\le n$,
$$
           \operatorname{Var}(\Pi f)\le C_\epsilon(\ell/n)^2
                         \operatorname{Var}(f).                         \tag{2}
$$
This implies a simple vacuum on the unselected total positive-buffer match with bounded raw second norms of VG264 §3 at inverse spacing $m=o(n)$. Use the same tuning throughout. One may alternatively assume just $\alpha\ge21/40$ with no second reading.

Draw two independent ordinary $W$ fields. Cut along the short axis at opposite slices and apply [L29 §1](lift29.md) to the two pairs of fully marginalized half-period transitions. Repeat with the same fields cut along a long axis. Each time, if $r$ denotes the crossed product divided by the direct product, use $2r/(1+r^2)$. The first mean is $\alpha$, the second $\rho$, by the inversion and composition in CV309 §3. The long cut uses spatial lengths $(n/2,n,n)$ and time $n$. The two reads need no independence from each other. The initially proposed negative control $2r/(1+r)$ also has the correct mean since its inversion average with weight $r^2$ equals $r$. The runner instead rejects $2r^2/(1+r^2)$. The score is linear and lies in $[-1/11,12/11]$ pointwise.

## 2. Keep the leading transfer norm even without stationary concentration

At spatial side $n$ put $P_n=n^{-3}\log\lambda_n$, $Z_t=\operatorname{Tr}R^t$ with $R=T_n/\lambda_n$ for the ordinary Perron value $\lambda_n$, and $C_n=n^4(P_n-P_\infty)$. Under either test $Z_{n/2}\le1/\alpha\le 24/11$ since $Z_n\le Z_{n/2}$ and $\rho\ge0$. The following construction only needs bounded half-period heat. The stationary law on the auxiliary cylinder need not select a single plateau.

Suppose the first bounded-reading conclusion of VM263 (1) fails on a sequence. Then $N=n/\ell\to\infty$ with some real gauge-invariant $|F|\le1$ for which $N\|\Pi F-EF\|_\infty\to\infty$. Reverse sign as needed, choose $h>0$ with $Nh\to\infty$ and condition on each of the two positive-probability events
$$
                 \Pi F>EF+5h,\qquad \Pi F\le EF .
$$
Both conditional laws are stationary Gibbs laws as in VG264 §3. Take the VM263 §2 smoothed averages $Y_\sigma$ in a $w=n/64$ cell, with $\sigma$ ranging over all signed coordinate permutations about its center. Write $Y$ for their arithmetic mean. Here $EF$ continues to denote the original, unconditioned mean. By VM263 (4), $Y_{\rm id}$ differs from $\Pi F$ in conditional second norm by $O(1/N)$ under each law. By VG264 §1 the conditional laws themselves have all these symmetries, so the same two **tail probabilities** apply to every $Y_\sigma$. Taking the fixed union, the first law has $Y>EF+4h$ with probability $1-o(1)$ and the second has $Y<EF+h$ with probability $1-o(1)$.

On the ordinary $n^4$ torus the second norm of the difference of $Y$ between neighboring cells is $O(1/N)$ by VM263 (2) and CV309 §1. The underlying punctured-cube estimate uses just bounded heat. Average the indicator disagreement over thresholds in $[EF+2h,EF+3h]$. Its mean is at most that second norm divided by $h$. Sum over the fixed grid and take a deterministic threshold for which the event $Y$ above threshold has agreeing cell indicators except on a torus event of probability $o(1)$.

This agreement holds on **any fixed number** of consecutive $w$-slabs of the stationary cylinder of spatial side $n$, simultaneously at all spatial cells. For each neighbor disagreement $G$, position the pair inside a half-circle. The VM263 §3 half-circle Cauchy estimate gives $(E_{\rm st}G)^2\le Z_n E_{\rm ord}(G^2)=o(1)$. Use spatial periodicity and stationary time to take the finite union. Choose $U$ to be the less probable of the two indicator values at one stationary cell. It is symmetric with strict cell margins. One of the two conditioned laws, denoted $\nu$, has $\nu(U^c)=o(1)$.

Let $A$ be the one-slab transfer prohibiting $U$ at every spatial cell, in ordinary Perron units. In stationary coordinates, for every fixed positive integer $b$,
$$
   1\ge\|A\|^b\ge\langle1,A^b1\rangle
    =\Pr_{\rm st}(\text{no }U\text{ in }b\text{ slabs})\ge 1/2-o(1).
$$
The upper uses domination by $R^w$ on absolute values. Send the cutoff along the sequence, then $b\to\infty$. Thus $\|A\|\to1$ even though stationarity alone need not make $U$ rare. At finite penalty against $U$ the kernel lies between $A$ and $R^w$ pointwise, hence has the same norm limit.

## 3. Pressure at the second cut

Take subsequential limits $C_n\to C$, $a=e^{-C/2}$ and $j=\lim J e^{-n^4P_n}$. These are finite by the half-period bound, the pressure comparison in [TV195 (1)](thermal195.md) as in VP263 §2 and $\rho\le1$. Put $x=\lim(\operatorname{Tr}A^{32}-1)$ and $q=\lim(Z_{n/2}-\operatorname{Tr}A^{32})$, passing to further subsequences. The CV309 §2 argument at length $32w$ gives
$$
 x\ge0,\qquad x+q\le 13/11,\qquad q\ge a\ge(1+x)^{-7},
 \qquad \lim Z_n\le 1+x^2+q^2.                                      \tag{3}
$$
Indeed $\|A\|\to1$ by §2, the forced column from VI263 (2)–(3) gives $q\ge a$ and the three VP263 pressure secants give $C\le14\log(1+x)$. Every mixed quartic trace for $A^{16}$ and $R^{16w}-A^{16}$ contains both cell types on the $n^4$ torus. Its unnormalized mass in Perron units vanishes by agreement. The pure fourth powers give the last bound via their second moments with one top entry kept in the first list.

The new lower is
$$
                         j\ge a^{-2/7}+a^2 .                           \tag{4}
$$
For fixed $t>0$ write $J_-$ for $J$ with factor $e^{-t1_U}$ in every cell, and $J_+$ for the opposite factor $e^{-t1_{U^c}}$. Let $Q_i$ be the minus pressure at $1+i$ infinite sides and $3-i$ sides $n$, and $B=n^{-4}\log J_-$. Then $n^4(Q_0-P_n)=o(1)$ by §2 at fixed $t$, and $Q_3\le P_\infty$. In each of the three reciprocal-length secants shorten the changing side to $n/2$ or extend it to infinity. The shortened pressure is at most $B$ since **one spectator is already infinite** and can be shortened to $2n$. The others can be shortened to $n$. Reflection symmetry in every cell face and even cell counts give exactly the monotonicity and convexity of VP263 §3. Thus $Q_i\le(B+Q_{i+1})/2$ and $Q_0-Q_3\le7(B-Q_0)$. This proves
$$
           \liminf J_-e^{-n^4P_n}\ge e^{C/7}.
$$
For the other term [VI263 (2)](vac263extra.md) bounds the bulk plus pressure below by $P_\infty-t\nu(U^c)/w^4$, taking the thermodynamic limit at fixed cutoff first. The finite plus pressure is at least this bulk value. Hence $\liminf J_+e^{-n^4P_n}\ge e^{-C}$ since $n^4/w^4=64^4$ is fixed. The two integrands relative to the ordinary one sum to $e^{-tk}+e^{-t(64^4-k)}\le1+e^{-t64^4}$ where $k$ counts the marked cells. Send the cutoff along the subsequence before $t\to\infty$. This proves (4) without preferring a phase in the matched law.

## 4. A uniform scalar comparison

First suppose $x,q\le1$. Then
$$
 12(1+x^2+q^2)-a^{-2/7}-a^2\le\tfrac{11}2(1+x+q)^2 .                 \tag{5}
$$
Fix $a$ and put $y=a^{-1/7}-1$. The difference of the two sides is convex in $(x,q)$ since its Hessian has eigenvalues $2,24$. It suffices to check the four vertices of $[y,1]\times[a,1]$. At the vertex $(y,a)$ twice the difference times $(1+y)^{14}$ is
$$
 f(y)=[11(1-y)^2-4y](1+y)^{14}-22(1+y)^8+11.
$$
On $[0,1/3]$ and $[1/3,1]$, respectively, every coefficient of $[3(1+z)]^{16}f((l+rz)/(3(1+z)))$ is nonpositive for $(l,r)=(0,1),(1,3)$ by the accompanying integer binomial expansion. At $(y,1)$ the difference is $1-24y+11y^2/2-(1+y)^{-14}\le-10y+11y^2/2\le0$. At $(1,1)$ it is negative. At $(1,a)$ it is $2-22a+11a^2/2-a^{-2/7}$. For $a\le1/16$ use $a^{-2/7}\ge2$. Otherwise $22a-11a^2/2\ge(33/2)a\ge33/32$ and $a^{-2/7}\ge1$. This proves (5) on the square.

If $x\ge1$ or $q\ge1$, put $s=x+q-1\in[0,2/11]$. Now use $\lim Z_n\le 2+s^2$ instead of $1+x^2+q^2$. In fact the ordinary weights at period $n/2$ are each at most one with sum tending to $2+s$. For any finite list with entries in $[0,1]$, moving mass from a smaller to a larger until one is zero or one increases the sum of squares. The bound by the integer part of the sum plus its squared fractional part passes to countable lists and the limit by continuity. Consequently
$$
 12\lim Z_n-\tfrac{11}2(1+x+q)^2\le 2-22s+13s^2/2.
$$
For $q\ge1$ this is at most $2-14s\le 1+(1+x)^{-14}\le j$ since $x\le s$. For $x\ge1$ we have $a\le q\le s$. If $s\le1/16$ use $j\ge a^{-2/7}\ge2$. Otherwise $22s-13s^2/2\ge(22-13/11)s>1$ and $j\ge1$. This treats the full range without extrapolating (5) beyond the square.

Divide by $(1+x+q)^2$ and use (3)–(4). The limiting $12\alpha-\rho$ is at most $11/2$, contradicting (1). The one-reading alternative gives $x+q\le 40/21-1<1$ and follows separately from (3). At fixed $x$ the expression $40(1+x^2+q^2)-21(1+x+q)^2$ decreases strictly in $q$ on the triangle. Substitute $q=(1+x)^{-7}$ and multiply by $(1+x)^{14}$. The result
$$
        (19-42x+19x^2)(1+x)^{14}-42(1+x)^8+19
$$
has **strictly negative** transformed coefficients on the same two intervals. Thus the limiting $\alpha$ is strictly below $21/40$. This rules out the same violation, including at the stated endpoint.

VM263's bounded assertion follows, including arbitrarily rare violating phases. VG264 §§3–4 then give (2) and the mixture comparison. In passing to the continuum take stationary time, then a local spatial limit at fixed cutoff. Use the same fixed positive delays in the matched Grams and the bound $C(\ell E/m)^2$ on the positive band, then let the delay grow. The estimate on exact cutoff atoms alone does not exclude collapsing positive energies.

## 5. Discrimination and sources

* At $x=2/7$, $q=a=(1+x)^{-7}$, with the last bound of (3) and (4) saturated, $\alpha>1/2$ and the altered score $\alpha+(\alpha-\rho)/12$ would accept the point. This refutes that scalar inference only. For a comparison going the other way, two equal excited weights $(11/12)^{16}$ at half period give $\alpha>1/2$ but the $15n/32$ collision mean is below $1/2$. Taking the second read equal to the first passes (1). The old point $x=1/3$, $q=(1+x)^{-7}$ with saturated numerator has $131/250<\alpha<21/40$. These are spectral and scalar controls, without Wilson realizability claims.
* An extra independent frozen sign halves both reads and attains equality on a trivial base. Finitely many uniformly gapped levels give $\alpha\to1$ at $n/m\to\infty$ and pass (1) whatever $\rho\le1$. A level of energy $2\log(2)/\sqrt{n/m}$ also passes. Its one-unit retention tends to one and it can dominate an initially nonzero but arbitrarily small overlap after a sufficiently long normalized wait.
* For independent two-level modes of physical energies $20\log(2)|k|_\infty/L$ on the nonzero integer grid $|k|_\infty\le L=n/m$, the half-period log heat is bounded by $\sum_{h\ge1}(24h^2+2)2^{-10h}<1/32$. This suffices for (1) since $\alpha\ge e^{-1/16}$ and $\rho\le1$. At $C_*\log L$ physical time, order $(L/\log L)^3$ modes still have bounded exponent and the early [GA30.5](activation30.md) test fails. This is a massless spectral control.

**Sources.** The branch search through [round 309](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round309.md), [LV257 §§4–6](critic257.md) and CV309 found the one-cut obstruction and earlier two-volume comparisons. Main and open PR queries for Wilson vacuum collision entropy pressure, reflection positive pressure modular bootstrap, and Yang Mills torus moment positivity partition spectrum returned no match. For a related spectral boundary calculation see Li-Yuan Chiang, Tzu-Chen Huang, Yu-tin Huang, Wei Li, Laurentiu Rodina and He-Chen Weng, [§§5–5.1, (5.1)–(5.4), (5.10)–(5.11)](https://arxiv.org/pdf/2308.11692v3#page=26). They retain integral degeneracies before extremizing successive sums of character curves. The extra condition here is the upper bound of one on each entry of the ordinary list. For example $x=0$, $q=13/11$, $a=1$ violates (5) outside the square, while the ordinary integer-part bound rules out the violation. In the OpenAI [simultaneous adelic comparison, proof at lines 959–990](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L959-L990), alternative bounds at different endpoints reduce a mixed coefficient, and [the Dedekind argument, lines 6080–6118, 6132–6140](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6080-L6140) compares shifted pressure envelopes using a common original sector. The transferable step here is to keep one base normalization and one event through both penalty signs, charging the second cut against the first through one linear score. No modular, arithmetic or tensor theorem is assumed.

**Decision.** Test (1) on the same ordinary tuning as the positive-time construction. Keep a distinct early heat estimate for positive energies and test full loss after arbitrary waits. Neither a Wilson upper giving (1), a nontrivial interacting total identification, unconditional vacuum simplicity nor a physical lower edge follows here.

## 6. A separate matching test by a product of scalar readings

Assume [SF309 §§1–3](six309.md) and [UV235 §§1–3](outside235.md), on the unselected law with their construction and limits, independently of (1). Use the same six normalized marks $Y_A$ and the same positive-time completion. In units of $\ell_j$ put
$$
 S(t)=\frac1{\sqrt6}\sum_A Y_A(te_0),\quad
 D(t)=\frac1{\sqrt6}\sum_A \sigma_A Y_A(te_0),\qquad
 \sigma_A=(-1)^{1_{\{0\in A\}}}.
$$
Take $\delta=1/j$, $t_\pm=(1\pm\delta)/2$, and the reflected vectors
$$
 B=\delta^4[S(t_+)S(t_-)-\mathbb E(S(t_+)S(t_-))],\qquad V=[D(1/2)].
$$
After enlarging the finite lists **before** choosing the run, one has
$$
 \|B-\tfrac23 V\|^2=\tfrac53\delta^4+O(\delta^6),\qquad
 \frac{\langle B_I,|p|^2 E^{-2}B_I\rangle}{\|B_I\|^2}
       =\frac79+O(j^{-3/2}),\qquad B_I=1_I(E)B .                      \tag{6}
$$
Use $E=\ell_j H$, $p=\ell_j P$ and all intervals of length at least $1/j$ in $[1,2]$ as in SF309.

At each $j$ include all mixed moments up to order four at the distinct sites of these reflected Grams, and their sublists, to absolute error at most $j^{-30}$ against the separated Wick formula. First take $k_j$ divisible by the denominators and sufficiently large for disjoint enlarged neighborhoods and the symbol and determinant errors. Then impose the GL143i thresholds via UV235, select the run, take the prescribed volumes at fixed cutoff and the common depth subsequence. All separations are fixed at each stage. Even the centering product of two moments of size $O(j^8)$ costs $O(j^{-22})$ in absolute error. This comparison uses the mixed orientation determinant expansion from SF309 §2 and UV235 (4). Along the time axis it amounts to eighteen centered squares with coefficient $1/6$ for $S$ and $\sigma_A/6$ for $D$, three colors per face. Pair legs at different sites with the same face and color only, each edge carrying $\sigma_A |t-u|^{-4}$.

Write $L=(1-\delta^2)^{-4}$ and $M=(1-\delta^2/4)^{-4}$. Up to $O(j^{-22})$,
$$
 \|V\|^2=1,\qquad \langle B,V\rangle=2M/3,\qquad
 \|B\|^2=\tfrac29(1+L)+\delta^8(1+L^2+\tfrac29 L).
$$
Indeed the eight triangle pairings with one $D$ give $8\cdot18/6^3$ since its sign cancels the three edge signs. The three unoriented four-cycles each have coefficient $16\cdot18/6^4$. Two include both short edges and the third includes only crossing edges. The two disconnected crossing pairs contribute $\delta^8(1+L^2)$ and centering cancels the third pairing. Hence the squared difference has leading expression $2(3+L-4M)/9$, giving (6) by Taylor expansion. The two-point cone bounds the band multiplier by three. SF309 (1) gives $\|1_I(E)V\|\ge c j^{-1/2}$ and the ratio $7/9+O(j^{-2})$ since $\sum_iD_i=4$. The projected error of norm $O(j^{-2})$ therefore costs $O(j^{-3/2})$ after normalization.

For a further rescaled wait $0\le\tau\le j^2$ apply $e^{-\tau E}$ to both projected vectors. With $u=\inf I$ the error in norm is $O(e^{-\tau u}j^{-2})$, while SF309 §3 gives norm at least $c e^{-\tau u}/\sqrt{j+\tau}$ on the $V$ side. The ratio error in (6) is then $O(\sqrt{j+\tau}/j^2+(j+\tau)/j^3)$. This uses only the prescribed shrinking relative bands. The physical wait $\tau\ell_j$ may shrink.

In particular a product in the scalar family recovers the signed six-face direction at this scale. A Gaussian scalar hierarchy with the same two-point limit would have only the disconnected crossing terms and lose the order-one return. Free curvature squares already realize the entire leading computation. This gives neither interaction nor an identification with a native stress tensor. It controls no arbitrary further wait. Main and open PR searches for Wilson trace point splitting and stress-tensor products found no matching proof in the returned results. Compare Markus B. Fröb and Jan Holland, [Theorem 1 (1.1.1)–(1.1.3) and Proposition 22 (5.24)–(5.25)](https://arxiv.org/pdf/1603.08012#page=45), who treat asymptotic operator products at fixed perturbative order. Their theorem is not used here.
